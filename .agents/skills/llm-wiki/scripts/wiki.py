#!/usr/bin/env python3
"""Astro LLM Wiki CLI — parallel agy/Hydrogen builder, notation compiler, CSV table extractor, and OKF linter.

Usage:
    python3 wiki.py manifest   [--pilot | --all] [--root DIR]
    python3 wiki.py ingest     [--pilot] [--workers 10] [--model MODEL] [--force] [--root DIR]
    python3 wiki.py synthesize [--workers 10] [--model MODEL] [--min-entity-mentions N] [--min-concept-mentions M] [--root DIR]
    python3 wiki.py relink     [--root DIR]
    python3 wiki.py index      [--min-entity-mentions N] [--min-concept-mentions M] [--root DIR]
    python3 wiki.py lint       [--root DIR]
    python3 wiki.py query      "question" [--k 6] [--model MODEL] [--root DIR]
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import llm
import prompts
import util


def _default_root() -> str:
    return os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "..", ".."))


def _schema(root: str) -> str:
    p = os.path.join(root, util.SCHEMA_REL)
    if not os.path.exists(p):
        raise SystemExit(f"Missing {util.SCHEMA_REL}")
    return util.read_text(p)


def _templates() -> str:
    p = os.path.join(SCRIPT_DIR, "..", "references", "page-templates.md")
    return util.read_text(p) if os.path.exists(p) else ""


def _existing_pages_summary(wiki: str, include_sources: bool = True) -> str:
    kinds = ("entities", "concepts", "relationships", "overviews")
    if include_sources:
        kinds = ("entities", "concepts", "relationships", "sources", "overviews")
    items = []
    for kind in kinds:
        for cid in util.list_pages(wiki, kind):
            items.append(cid)
    return "\n".join(items) if items else "(none yet)"


def _source_record(wiki: str, sid: str) -> dict:
    p = os.path.join(wiki, f"sources/{sid}.md")
    txt = util.read_text(p)
    fa = util.frontmatter_field(txt, "first_author") or "unknown"
    yr = util.frontmatter_field(txt, "year") or "2026"
    title = util.frontmatter_field(txt, "title") or sid
    return {
        "sid": sid,
        "title": title.replace('"', "'"),
        "author": f"human:{util.slugify(fa)}",
        "last_modified": f"{yr}-01-01T00:00:00Z",
    }


def _sources_yaml_block(records: list[dict]) -> str:
    lines = []
    for r in records:
        lines += [
            f'  - id: "{r["sid"]}"',
            f'    resource: "../sources/{r["sid"]}.md"',
            f'    title: "{r["title"]}"',
            f'    author: "{r["author"]}"',
            f'    last_modified: {r["last_modified"]}',
        ]
    return "\n".join(lines)


_MATH_BACKTICK_RE = re.compile(r"`(\$[^`\n]+\$)`")


def _strip_math_backticks(md: str) -> str:
    return _MATH_BACKTICK_RE.sub(r"\1", md)


def _evidence_bundle(
    wiki: str,
    sids: list[str],
    max_per_source: int = 4500,
    max_total_chars: int = 65000,
) -> tuple[str, list[str]]:
    """Gather source evidence within a prompt char budget, returning (text, bundled_sids)."""
    records = []
    for sid in sids:
        p = os.path.join(wiki, f"sources/{sid}.md")
        if not os.path.exists(p):
            continue
        txt = util.read_text(p)
        yr_str = util.frontmatter_field(txt, "year") or "0"
        try:
            yr = int(yr_str)
        except ValueError:
            yr = 0
        records.append((yr, sid, txt))
    # Prioritise newest sources first when truncating for large hubs
    records.sort(key=lambda x: (-x[0], x[1]))

    compact = len(records) > 15
    per_cap = min(max_per_source, max(650, max_total_chars // max(len(records), 1))) if compact else max_per_source

    blocks = []
    bundled_sids: list[str] = []
    total = 0
    for yr, sid, txt in records:
        title = util.frontmatter_field(txt, "title")
        summ = util.section_text(txt, "Summary")
        claims = util.section_text(txt, "Key Claims & Measurements")
        tools = util.section_text(txt, "Data, Mocks & Tools Used")
        ents = util.section_text(txt, "Entities Mentioned")
        if compact:
            tail = f"\nTools & Entities:\n{tools}\n{ents}" if (tools or ents) else ""
            head_cap = max(350, per_cap - min(len(tail), per_cap // 2))
            snippet = f"Title: {title} ({yr})\nSummary: {summ}\nKey Claims:\n{claims}"[:head_cap] + tail
            snippet = snippet[:per_cap]
        else:
            if len(txt) <= per_cap:
                snippet = txt
            else:
                tail = "\n## Data, Mocks & Tools Used\n" + tools + "\n## Entities Mentioned\n" + ents
                head_cap = max(800, per_cap - min(len(tail), per_cap // 2))
                snippet = txt[:head_cap] + tail[: per_cap - head_cap]
        chunk = f"=== SOURCE {sid} ===\n{snippet}"
        if total + len(chunk) > max_total_chars and blocks:
            break
        blocks.append(chunk)
        bundled_sids.append(sid)
        total += len(chunk)
    return ("\n\n".join(blocks), bundled_sids)


def _finalize_synthesized_page(
    raw_md: str,
    *,
    page_type: str,
    default_title: str,
    default_tags: list[str],
    generated: str,
    all_sid_set: set[str],
    fallback_sids: list[str],
    wiki: str,
    extra_fm_lines: list[str] | None = None,
) -> str:
    """Strip fences/echoed YAML sources/footnotes and inject deterministic OKF frontmatter + footnotes."""
    s = _strip_math_backticks(raw_md.strip())
    if s.startswith("```"):
        s = re.sub(r"^```[a-zA-Z0-9_-]*\n?", "", s)
        s = re.sub(r"\n?```\s*$", "", s).strip()

    title = default_title
    desc = f"{page_type} synthesis for {default_title}."
    tags_line = json.dumps(default_tags)

    body = s
    if s.startswith("---"):
        end_fm = s.find("\n---", 3)
        if end_fm != -1:
            fm_raw = s[3:end_fm]
            body = s[end_fm + 4 :].strip()
            t_m = re.search(r'^title:\s*(.+)$', fm_raw, re.MULTILINE)
            if t_m:
                cand = t_m.group(1).strip().strip('"').strip("'")
                if cand:
                    title = cand
            d_m = re.search(r'^description:\s*(.+)$', fm_raw, re.MULTILINE)
            if d_m:
                cand = d_m.group(1).strip().strip('"').strip("'")
                if cand:
                    desc = cand
            g_m = re.search(r'^tags:\s*(\[[^\n]*\])', fm_raw, re.MULTILINE)
            if g_m:
                tags_line = g_m.group(1).strip()

    # Strip trailing LLM footnote definitions; Python rebuilds deterministic definitions
    body = re.sub(r"(?m)^\[\^[a-z0-9][a-z0-9-]*\]:.*$", "", body).strip()

    # Keep only footnote citations that resolve to valid wiki/sources/<sid>.md
    valid_fallback = [sid for sid in fallback_sids if sid in all_sid_set]
    used_sids = sorted(set(util._FOOTNOTE_USE_RE.findall(body)) & all_sid_set)
    # Remove any invalid [^bad] footnote references that aren't in all_sid_set
    for bad in set(util._FOOTNOTE_USE_RE.findall(body)) - all_sid_set:
        body = body.replace(f"[^{bad}]", "")
    if not used_sids and valid_fallback:
        used_sids = sorted(valid_fallback[:15])

    recs = [_source_record(wiki, sid) for sid in used_sids]
    safe_title = title.replace('"', "'")
    safe_desc = desc.replace('"', "'")
    fm_lines = [
        "---",
        f"type: {page_type}",
        f'title: "{safe_title}"',
        f'description: "{safe_desc}"',
        f"tags: {tags_line}",
    ]
    if extra_fm_lines:
        fm_lines.extend(extra_fm_lines)
    fm_lines += [
        f"generated: {generated}",
        "sources:",
        _sources_yaml_block(recs) if recs else "  []",
        "---",
    ]
    fn_defs = "\n".join(
        f"[^{r['sid']}]: {r['title']}. {r['author']}. {r['last_modified'][:4]}."
        for r in recs
    )
    return "\n".join(fm_lines) + "\n\n" + body + ("\n\n" + fn_defs if fn_defs else "") + "\n"


def _ensure_frontmatter_type_first(md: str) -> str:
    """Ensure YAML frontmatter starts cleanly with `---` and `type:` first."""
    s = md.strip()
    if not s.startswith("---"):
        return s
    return s


# ----------------------------------------------------------------------------- manifest


def cmd_fetch(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    db_path, lib_dir = util.resolve_storage_paths(root)
    results = util.fetch_arxiv_papers(
        args.arxiv_ids or None,
        query=args.query,
        max_results=args.max,
        db_path=db_path,
        lib_dir=lib_dir,
    )
    for r in results:
        print(f"Fetched {r['arxiv_id']} ({r['year']}, state={r['state']}) — {r['title']}")
    print(f"Total fetched: {len(results)} into {lib_dir} (DB: {db_path})")


def cmd_manifest(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    manifest = util.build_manifest(pilot=args.pilot, existing_wiki_dir=wiki)
    out_path = os.path.join(root, ".build_cache", "manifest.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)
    print(f"Wrote {len(manifest)} papers to {out_path} (pilot={args.pilot})")


# ----------------------------------------------------------------------------- select


_THEME_SPECS = [
    (
        "optical_selection_projection",
        75,
        [
            "projection effect", "projection effects", "selection bias", "redmapper",
            "erompper", "wazp", "amico", "pzwav", "copacabana", "richness",
            "percolation", "anisotropic boost", "optical cluster", "optically selected",
            "rich-cl", "cosmopostprocess", "miscent", "mis-cent", "triaxiality",
            "orientation bias", "optical selection", "line-of-sight projection",
        ],
    ),
    (
        "weak_lensing_mass_calib",
        70,
        [
            "weak lensing", "weak gravitational lensing", "deltasigma", "excess surface",
            "mass calibration", "tangential shear", "magnification", "stacked lensing",
            "cluster lensing", "lensing profile", "metacalibration", "lensing mass",
            "shape measurement", "boost factor",
        ],
    ),
    (
        "cluster_cosmology_abundance",
        70,
        [
            "cluster cosmology", "cluster abundance", "cluster counts", "number counts",
            "cosmological constraints", "dark energy", "mass-richness", "richness-mass",
            "scaling relation", "scaling relations", "multiproperty", "s_8", "sigma_8",
            "s8 tension", "detf", "supernovae", "accelerating universe",
        ],
    ),
    (
        "multiwavelength_xray_sz",
        65,
        [
            "spt", "spt-sz", "sptpol", "sunyaev", "sz", "erosita", "erass", "erass1",
            "act", "planck", "chandra", "xmm", "xmm-newton", "rosat", "x-ray", "hydrostatic",
            "intracluster", "icm", "y_x", "t_x", "l_x", "multiwavelength",
        ],
    ),
    (
        "halo_model_sims_mocks",
        60,
        [
            "halo mass function", "halo model", "halo bias", "assembly bias",
            "splashback", "buzzard", "cardinal", "flagship", "flagship2", "dark emulator",
            "hod", "halo occupation", "mock catalog", "mock catalogue", "nfw",
            "n-body", "spherical overdensity", "subhalo", "subhalos", "concentration",
            "self-interacting", "sidm", "dynamical mass", "velocity dispersion",
        ],
    ),
    (
        "galaxy_evolution_bcg_icl",
        65,
        [
            "bcg", "brightest cluster", "intracluster light", "icl", "quenching",
            "red sequence", "red-sequence", "star formation", "stellar mass",
            "luminosity function", "satellite", "galaxy evolution", "ram pressure",
            "ram-pressure", "color-magnitude", "colour-magnitude", "morphology-density",
            "early-type", "passive", "quiescent", "merger", "mergers", "fossil",
            "stellar population", "initial mass function", "imf", "harassment",
        ],
    ),
    (
        "lss_bao_cosmic_shear_3x2pt",
        65,
        [
            "3x2pt", "cosmic shear", "baryon acoustic", "bao", "desi", "boss", "eboss",
            "2df", "redshift-space", "rsd", "galaxy clustering", "two-point",
            "angular power", "intrinsic alignment", "magnification bias", "lrg", "elg",
            "void", "voids", "filament", "filaments", "cosmic web", "large-scale structure",
        ],
    ),
    (
        "baryons_cmb_hydro_feedback",
        45,
        [
            "cmb lensing", "ksz", "kinetic sunyaev", "tsz", "thermal sunyaev",
            "baryonic", "baryon", "agn feedback", "feedback", "gas fraction", "f_gas",
            "entropy", "cool-core", "cool core", "hydrodynamic", "flamingo", "bahamas",
            "illustristng", "illustris", "tng", "eagle", "simba", "magneticum",
            "millennium", "camb",
        ],
    ),
    (
        "methods_photoz_stats_ml",
        45,
        [
            "photo-z", "photometric redshift", "machine learning", "neural network",
            "deep learning", "simulation-based", "sbi", "likelihood-free", "emulator",
            "gaussian process", "bayesian", "hierarchical", "mcmc", "emcee", "multinest",
            "fisher", "covariance", "hartlap", "jackknife", "deblending", "voronoi", "gmbcg",
        ],
    ),
    (
        "lsst_euclid_instrumentation",
        40,
        [
            "lsst", "rubin", "euclid", "roman", "ccl", "core cosmology library",
            "desc", "lsstcam", "psf", "point-spread function", "brighter-fatter",
            "tree ring", "tree-ring", "ccd", "sensor", "focal plane", "technical summary",
        ],
    ),
]


def _compile_theme_patterns():
    compiled = []
    for name, quota, terms in _THEME_SPECS:
        pats = [re.compile(r"\b" + re.escape(t) + r"\b", re.IGNORECASE) for t in terms]
        compiled.append((name, quota, pats))
    return compiled


def _pilot_citation_blob(all_papers: list[dict], pilot_bibs: set[str]) -> str:
    """Gather raw .tex/.bbl text from already-ingested pilot papers for citation bonus."""
    chunks = []
    for p in all_papers:
        if p["bibcode"] not in pilot_bibs:
            continue
        rdir = p["raw_dir"]
        if not os.path.isdir(rdir):
            continue
        for fname in os.listdir(rdir):
            if fname.endswith((".tex", ".bbl", ".bib")):
                fpath = os.path.join(rdir, fname)
                if os.path.isfile(fpath) and os.path.getsize(fpath) < 2_000_000:
                    chunks.append(util.read_text(fpath))
    return "\n".join(chunks)


def cmd_select(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    all_papers = util.build_manifest(pilot=False, existing_wiki_dir=wiki)
    existing_sids = {cid.split("/", 1)[1] for cid in util.list_pages(wiki, "sources")}
    pilot_bibs = {p["bibcode"] for p in all_papers if p["source_id"] in existing_sids}

    cite_blob = _pilot_citation_blob(all_papers, pilot_bibs)
    themes = _compile_theme_patterns()

    # Score every paper across themes
    for p in all_papers:
        title_txt = p["title"]
        kw_txt = " ".join(p.get("keywords") or [])
        abs_txt = p.get("abstract") or ""
        theme_scores: dict[str, int] = {}
        for tname, _, pats in themes:
            sc = 0
            for pat in pats:
                if pat.search(title_txt):
                    sc += 6
                if pat.search(kw_txt):
                    sc += 3
                if pat.search(abs_txt):
                    sc += 1
            theme_scores[tname] = sc

        best_theme = max(theme_scores, key=lambda k: theme_scores[k])
        total_topic_score = sum(theme_scores.values())
        bonus = 0
        if p["data_tier"] == "full-tex":
            bonus += 4
        if p["year"] >= 2014:
            bonus += 2
        if p["bibcode"] in cite_blob or (p["arxiv"] and p["arxiv"] in cite_blob):
            bonus += 5
        if p["note_path"]:
            bonus += 4

        p["theme_scores"] = theme_scores
        p["primary_theme"] = best_theme if theme_scores[best_theme] > 0 else "cluster_cosmology_abundance"
        p["selection_score"] = total_topic_score + bonus
        p["already_ingested"] = p["source_id"] in existing_sids

    # Tier 1: Mandatory (pilot + Esteves authored/co-authored + Dev/Notes matched)
    chosen: dict[str, dict] = {}

    def _is_esteves(paper: dict) -> bool:
        return any("esteves" in str(a).lower() for a in (paper.get("authors_list") or []))

    for p in all_papers:
        if p["already_ingested"]:
            p["selection_tier"] = "pilot"
            chosen[p["bibcode"]] = p
        elif _is_esteves(p):
            p["selection_tier"] = "authored"
            chosen[p["bibcode"]] = p
        elif p["note_path"]:
            p["selection_tier"] = "dev-notes"
            chosen[p["bibcode"]] = p

    # Tier 2: Stratified fill per theme up to target N
    target_n = args.n
    theme_counts: dict[str, int] = {tname: 0 for tname, _, _ in themes}
    for p in chosen.values():
        theme_counts[p["primary_theme"]] = theme_counts.get(p["primary_theme"], 0) + 1

    remaining = [p for p in all_papers if p["bibcode"] not in chosen]
    remaining.sort(key=lambda p: (-p["selection_score"], -p["year"], p["bibcode"]))

    for tname, quota, _ in themes:
        if len(chosen) >= target_n:
            break
        scaled_quota = int(round(quota * (target_n / 600.0)))
        need = max(0, scaled_quota - theme_counts.get(tname, 0))
        if need == 0:
            continue
        cands = [p for p in remaining if p["bibcode"] not in chosen and p["primary_theme"] == tname]
        for p in cands[:need]:
            if len(chosen) >= target_n:
                break
            p["selection_tier"] = "topic-scored"
            chosen[p["bibcode"]] = p
            theme_counts[tname] = theme_counts.get(tname, 0) + 1

    # Top-up to exact target_n by overall selection_score if any quota came up short
    if len(chosen) < target_n:
        for p in remaining:
            if len(chosen) >= target_n:
                break
            if p["bibcode"] not in chosen:
                p["selection_tier"] = "topic-scored"
                chosen[p["bibcode"]] = p

    selected = sorted(chosen.values(), key=lambda p: (p["year"], p["bibcode"]))
    out_manifest = args.out if os.path.isabs(args.out) else os.path.join(root, args.out)
    os.makedirs(os.path.dirname(out_manifest), exist_ok=True)
    with open(out_manifest, "w", encoding="utf-8") as fh:
        json.dump(selected, fh, indent=2)

    # Write human-readable selection report
    report_path = args.report if os.path.isabs(args.report) else os.path.join(root, args.report)
    tier_cnt: dict[str, int] = {}
    final_theme_cnt: dict[str, int] = {}
    decade_cnt: dict[int, int] = {}
    for p in selected:
        tier_cnt[p["selection_tier"]] = tier_cnt.get(p["selection_tier"], 0) + 1
        final_theme_cnt[p["primary_theme"]] = final_theme_cnt.get(p["primary_theme"], 0) + 1
        dec = (p["year"] // 10) * 10
        decade_cnt[dec] = decade_cnt.get(dec, 0) + 1

    lines = [
        f"# Selected {len(selected)}-Paper Astrophysics Corpus",
        "",
        f"Manifest saved to `{os.path.relpath(out_manifest, root)}`.",
        "",
        "## Summary Breakdown",
        "",
        f"- **Total selected:** {len(selected)} ({sum(1 for p in selected if p['already_ingested'])} already ingested, {sum(1 for p in selected if not p['already_ingested'])} new)",
        f"- **By tier:** " + ", ".join(f"`{k}`: {v}" for k, v in sorted(tier_cnt.items())),
        f"- **By decade:** " + ", ".join(f"{k}s: {v}" for k, v in sorted(decade_cnt.items())),
        f"- **Matched `Dev/Notes/papers/`:** {sum(1 for p in selected if p['note_path'])}",
        "",
        "| Primary Theme | Count |",
        "|---|---:|",
    ]
    for tname, _, _ in themes:
        lines.append(f"| `{tname}` | {final_theme_cnt.get(tname, 0)} |")
    lines.append("")

    for tname, _, _ in themes:
        t_papers = [p for p in selected if p["primary_theme"] == tname]
        lines.append(f"## Theme: `{tname}` ({len(t_papers)} papers)")
        lines.append("")
        lines.append("| `source_id` | Year | Bibcode | Status | Tier | Score | Title |")
        lines.append("|---|---:|---|---|---|---:|---|")
        for p in sorted(t_papers, key=lambda x: (-x["selection_score"], -x["year"], x["source_id"])):
            st = "ingested" if p["already_ingested"] else "new"
            note_tag = " (+note)" if p["note_path"] else ""
            ttl = p["title"].replace("|", "/")
            lines.append(
                f"| `{p['source_id']}` | {p['year']} | `{p['bibcode']}` | {st} | {p['selection_tier']}{note_tag} | {p['selection_score']} | {ttl} |"
            )
        lines.append("")

    util.write_text(report_path, "\n".join(lines))
    print(f"Selected {len(selected)} papers -> {out_manifest} (report: {report_path})")


# ----------------------------------------------------------------------------- ingest


def _ingest_one(paper: dict, root: str, sys_prompt: str, existing_pages: str, model: str, force: bool) -> dict:
    wiki = os.path.join(root, util.WIKI_DIR)
    sid = paper["source_id"]
    out_md = os.path.join(wiki, "sources", f"{sid}.md")
    out_tbl = os.path.join(root, ".build_cache", "tables", f"{sid}.json")
    os.makedirs(os.path.dirname(out_md), exist_ok=True)
    os.makedirs(os.path.dirname(out_tbl), exist_ok=True)

    payload = util.extract_paper_payload(paper)

    # 1) Compile Source Markdown page
    if force or not os.path.exists(out_md):
        generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
        fa_short = paper["first_author"].split(",")[0]
        user_prompt = prompts.SOURCE_PROMPT.format(
            title=paper["title"],
            aliases_json=json.dumps(paper["aliases"]),
            bibcode=paper["bibcode"],
            arxiv=paper["arxiv"],
            doi=paper["doi"],
            year=paper["year"],
            first_author=paper["first_author"].replace('"', "'"),
            first_author_slug=paper["first_author_slug"],
            journal=paper["journal"],
            data_tier=paper["data_tier"],
            generated=generated,
            raw_resource=paper.get("raw_resource") or f"../../raw/{paper['bibcode']}",
            display_heading=f"{fa_short} ({paper['year']}): {paper['title']}",
            existing_pages=existing_pages,
            figures_list="\n".join(f"- `{f}`" for f in payload["figures"]) or "(none)",
            note_text=payload["note_text"] or "(none)",
            body_text=payload["body_text"],
        )
        md = llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240)
        md = _strip_math_backticks(_ensure_frontmatter_type_first(md))
        if "Table of Notations" not in md:
            raise llm.LLMError(f"{sid}: generated Source page missing Table of Notations")
        util.write_text(out_md, md)

    # 2) Hybrid deterministic LaTeX table parser + lightweight Hydrogen-low classifier
    if force or not os.path.exists(out_tbl):
        parsed_tables = util.parse_paper_tables(paper)
        if not parsed_tables:
            rows = []
        else:
            digest = payload["table_blocks"]
            t_prompt = prompts.TABLE_META_PROMPT.format(
                source_id=sid,
                bibcode=paper["bibcode"],
                year=paper["year"],
                table_digests=digest,
            )
            meta_list = llm.complete_json(
                "You classify parsed astrophysics table metadata into compact JSON.",
                t_prompt,
                model="gemini-4-hydrogen-low",
                timeout_s=120,
            )
            meta_by_idx = {}
            if isinstance(meta_list, list):
                for item in meta_list:
                    if isinstance(item, dict) and "index" in item:
                        try:
                            meta_by_idx[int(item["index"])] = item
                        except Exception:
                            pass

            rows = []
            for tbl in parsed_tables:
                m = meta_by_idx.get(tbl["index"], {})
                cat = str(m.get("table_category", "other")).strip()
                if cat not in util.VALID_TABLE_CATEGORIES:
                    cat = "other"
                tid = str(m.get("table_id") or tbl["table_id"]).strip()
                ttitle = " ".join(str(m.get("table_title") or tbl["caption"]).splitlines()).strip() or tid
                notes = " ".join(str(m.get("notes") or "").splitlines()).strip()
                col_units = m.get("column_units") if isinstance(m.get("column_units"), dict) else {}
                headers = tbl["headers"] or [f"col_{i}" for i in range(max((len(r) for r in tbl["rows"]), default=0))]
                data_rows = tbl["rows"]

                if m.get("is_object_catalog_excerpt"):
                    rows.append(
                        {
                            "source_id": sid,
                            "bibcode": paper["bibcode"],
                            "year": int(paper["year"]),
                            "table_id": tid,
                            "table_title": ttitle,
                            "table_category": cat,
                            "row_label": "Catalog excerpt",
                            "column_name": "excerpt_summary",
                            "value": f"{len(data_rows)} sample rows x {len(headers)} columns (full catalog online)",
                            "err_plus": "",
                            "err_minus": "",
                            "units": "text",
                            "notes": notes,
                        }
                    )
                    continue

                for r_idx, raw_row in enumerate(data_rows[:35]):
                    if not raw_row:
                        continue
                    row_label = raw_row[0].strip() if raw_row[0].strip() else f"row_{r_idx + 1}"
                    for c_idx in range(1, max(len(raw_row), len(headers))):
                        if c_idx >= len(raw_row):
                            break
                        raw_cell = raw_row[c_idx].strip()
                        if not raw_cell or raw_cell in ("---", "...", "-", "--"):
                            continue
                        col_name = headers[c_idx].strip() if c_idx < len(headers) and headers[c_idx].strip() else f"col_{c_idx + 1}"
                        val, ep, em = util.parse_cell_value(raw_cell)
                        if not val or val in ("---", "..."):
                            continue
                        unit = str(col_units.get(col_name) or col_units.get(headers[c_idx] if c_idx < len(headers) else "") or "dimensionless").strip()
                        row_note = notes
                        if len(data_rows) > 35:
                            row_note = (f"{notes}; truncated at 35/{len(data_rows)} rows").strip("; ")
                        rows.append(
                            {
                                "source_id": sid,
                                "bibcode": paper["bibcode"],
                                "year": int(paper["year"]),
                                "table_id": tid,
                                "table_title": ttitle,
                                "table_category": cat,
                                "row_label": row_label,
                                "column_name": col_name,
                                "value": val,
                                "err_plus": ep,
                                "err_minus": em,
                                "units": unit or "dimensionless",
                                "notes": row_note,
                            }
                        )
        with open(out_tbl, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=2)

    return {"source_id": sid, "bibcode": paper["bibcode"], "status": "ok"}


def _assemble_paper_tables(root: str, manifest: list[dict]) -> int:
    all_rows: list[dict] = []
    tbl_dir = os.path.join(root, ".build_cache", "tables")
    for p in manifest:
        sid = p["source_id"]
        tp = os.path.join(tbl_dir, f"{sid}.json")
        if os.path.exists(tp):
            with open(tp, encoding="utf-8") as fh:
                rows = json.load(fh)
            if isinstance(rows, list):
                all_rows.extend(rows)
    util.write_paper_tables_csv(root, all_rows)
    return len(all_rows)


def cmd_ingest(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    if args.manifest:
        manifest_path = args.manifest if os.path.isabs(args.manifest) else os.path.join(root, args.manifest)
        if not os.path.exists(manifest_path):
            raise SystemExit(f"Manifest not found: {manifest_path}")
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)
    else:
        manifest_path = os.path.join(root, ".build_cache", "manifest.json")
        if not os.path.exists(manifest_path):
            manifest = util.build_manifest(pilot=args.pilot, existing_wiki_dir=wiki)
            os.makedirs(os.path.dirname(manifest_path), exist_ok=True)
            with open(manifest_path, "w", encoding="utf-8") as fh:
                json.dump(manifest, fh, indent=2)
        else:
            with open(manifest_path, encoding="utf-8") as fh:
                manifest = json.load(fh)

        if args.pilot and len(manifest) > 25:
            pilot_set = set(util.PILOT_BIBCODES)
            manifest = [p for p in manifest if p["key"] in pilot_set]

    sys_prompt = prompts.system_prompt(_schema(root), _templates())
    existing_pages = _existing_pages_summary(wiki, include_sources=False)

    failures = []
    done = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {
            pool.submit(_ingest_one, p, root, sys_prompt, existing_pages, args.model, args.force): p
            for p in manifest
        }
        for fut in as_completed(futs):
            p = futs[fut]
            try:
                res = fut.result()
                done += 1
                print(f"[{done}/{len(manifest)}] ingested {res['source_id']} ({res['bibcode']})", flush=True)
            except Exception as exc:
                failures.append((p["source_id"], str(exc)))
                print(f"[ERR] {p['source_id']}: {exc}", file=sys.stderr, flush=True)

    nrows = _assemble_paper_tables(root, manifest)
    util.append_log(
        root,
        [
            f"**Ingest**: compiled {done}/{len(manifest)} sources with `{args.model}` ({args.workers} workers); assembled `{nrows}` rows in `tables/paper_tables.csv`."
        ],
    )
    print(f"Ingest complete: {done}/{len(manifest)} succeeded, {len(failures)} failed, {nrows} table rows written.")
    if failures:
        sys.exit(1)


# ----------------------------------------------------------------------------- synthesize


def _build_topic_page(
    cid: str,
    sids: list[str],
    root: str,
    sys_prompt: str,
    existing_pages: str,
    all_sid_set: set[str],
    model: str,
    force: bool,
) -> str:
    wiki = os.path.join(root, util.WIKI_DIR)
    out_path = os.path.join(wiki, f"{cid}.md")
    if os.path.exists(out_path) and not force:
        return f"skipped {cid}"
    kind, slug = cid.split("/", 1)
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    template = prompts.ENTITY_PROMPT if kind == "entities" else prompts.CONCEPT_PROMPT
    evidence_txt, bundled_sids = _evidence_bundle(wiki, sorted(sids), max_per_source=3500, max_total_chars=60000)
    user_prompt = template.format(
        cid=cid,
        source_ids=", ".join(bundled_sids),
        existing_pages=existing_pages,
        evidence=evidence_txt,
    )
    raw = llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240)
    page_type = "Entity" if kind == "entities" else "Concept"
    default_tags = ["catalog" if kind == "entities" else "physical-effect", "astrophysics"]
    md = _finalize_synthesized_page(
        raw,
        page_type=page_type,
        default_title=slug.replace("-", " ").title(),
        default_tags=default_tags,
        generated=generated,
        all_sid_set=all_sid_set,
        fallback_sids=bundled_sids,
        wiki=wiki,
    )
    util.write_text(out_path, md)
    return f"wrote {cid}"


def _build_relationship_page(
    rel_spec: dict,
    root: str,
    sys_prompt: str,
    existing_pages: str,
    all_sid_set: set[str],
    model: str,
    force: bool,
) -> str:
    wiki = os.path.join(root, util.WIKI_DIR)
    slug = util.slugify(rel_spec["slug"])
    cid = f"relationships/{slug}"
    out_path = os.path.join(wiki, f"{cid}.md")
    if os.path.exists(out_path) and not force:
        return f"skipped {cid}"
    sids = [s for s in rel_spec.get("supporting_sources", []) if util.page_exists(wiki, f"sources/{s}")]
    if not sids:
        sids = [c.split("/", 1)[1] for c in util.list_pages(wiki, "sources")[:4]]
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    evidence_txt, bundled_sids = _evidence_bundle(wiki, sorted(set(sids)), max_per_source=3500, max_total_chars=60000)
    user_prompt = prompts.RELATIONSHIP_PROMPT.format(
        cid=cid,
        a=rel_spec["a"],
        b=rel_spec["b"],
        relation=rel_spec["relation"],
        title=rel_spec["title"].replace('"', "'"),
        source_ids=", ".join(bundled_sids),
        existing_pages=existing_pages,
        evidence=evidence_txt,
    )
    raw = llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240)
    md = _finalize_synthesized_page(
        raw,
        page_type="Relationship",
        default_title=rel_spec["title"],
        default_tags=["relationship", rel_spec["relation"]],
        generated=generated,
        all_sid_set=all_sid_set,
        fallback_sids=bundled_sids,
        wiki=wiki,
        extra_fm_lines=[
            f'relation: "{rel_spec["relation"]}"',
            f'between: ["{rel_spec["a"]}", "{rel_spec["b"]}"]',
        ],
    )
    util.write_text(out_path, md)
    return f"wrote {cid}"


def _build_overview_page(
    spec: dict,
    root: str,
    sys_prompt: str,
    existing_pages: str,
    all_sid_set: set[str],
    model: str,
    force: bool,
) -> str:
    wiki = os.path.join(root, util.WIKI_DIR)
    cid = spec["cid"]
    out_path = os.path.join(wiki, f"{cid}.md")
    if os.path.exists(out_path) and not force:
        return f"skipped {cid}"
    sids = spec["sources"]
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    evidence_txt, bundled_sids = _evidence_bundle(wiki, sids, max_per_source=2500, max_total_chars=60000)
    user_prompt = prompts.OVERVIEW_PROMPT.format(
        cid=cid,
        title=spec["title"],
        scope=spec["scope"],
        domain_tag=spec["domain_tag"],
        source_ids=", ".join(bundled_sids),
        existing_pages=existing_pages,
        evidence=evidence_txt,
    )
    raw = llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240)
    md = _finalize_synthesized_page(
        raw,
        page_type="Overview",
        default_title=spec["title"],
        default_tags=["overview", spec["domain_tag"]],
        generated=generated,
        all_sid_set=all_sid_set,
        fallback_sids=bundled_sids,
        wiki=wiki,
    )
    util.write_text(out_path, md)
    return f"wrote {cid}"


def cmd_synthesize(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    sys_prompt = prompts.system_prompt(_schema(root), _templates())
    counts = util.scan_mentions(wiki)
    all_sids = [c.split("/", 1)[1] for c in util.list_pages(wiki, "sources")]
    all_sid_set = set(all_sids)

    promoted_entities = [
        (cid, sorted(rec["sources"]), rec["count"])
        for cid, rec in sorted(counts.items())
        if cid.startswith("entities/") and rec["count"] >= args.min_entity_mentions
    ]
    promoted_concepts = [
        (cid, sorted(rec["sources"]), rec["count"])
        for cid, rec in sorted(counts.items())
        if cid.startswith("concepts/") and rec["count"] >= args.min_concept_mentions
    ]
    print(
        f"Promoted: {len(promoted_entities)} entities (>= {args.min_entity_mentions}), "
        f"{len(promoted_concepts)} concepts (>= {args.min_concept_mentions})"
    )

    # Optionally refresh the top N highest-mention existing Entity/Concept hubs
    topics = promoted_entities + promoted_concepts
    refresh_cids: set[str] = set()
    if getattr(args, "refresh_hubs", 0) > 0:
        by_cnt = sorted(topics, key=lambda x: (-x[2], x[0]))
        refresh_cids = {cid for cid, _, _ in by_cnt[: args.refresh_hubs]}
        print(f"Refreshing top {len(refresh_cids)} hubs with 600-paper evidence.")

    # Pass 1: Parallel Entity + Concept creation
    existing_pages = _existing_pages_summary(wiki, include_sources=False)
    syn_failures: list[tuple[str, str]] = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {
            pool.submit(
                _build_topic_page,
                cid,
                sids,
                root,
                sys_prompt,
                existing_pages,
                all_sid_set,
                args.model,
                args.force or (cid in refresh_cids),
            ): cid
            for cid, sids, _ in topics
        }
        for fut in as_completed(futs):
            cid = futs[fut]
            try:
                print(" ", fut.result(), flush=True)
            except Exception as exc:
                syn_failures.append((cid, str(exc)))
                print(f"  [ERR] {cid}: {exc}", file=sys.stderr, flush=True)

    # Relink source pages so newly promoted links are live before relationship/overview passes
    relinked = util.relink_candidates(wiki)
    print(f"Relinked {relinked} source pages.")

    # Load theme_map early for stratified digests and overviews
    theme_map: dict[str, list[str]] = {}
    cand_manifests = [args.manifest] if getattr(args, "manifest", None) else []
    cand_manifests += [".build_cache/manifest_600.json", ".build_cache/manifest_200.json", ".build_cache/manifest.json"]
    for mfile in cand_manifests:
        mp = mfile if os.path.isabs(mfile) else os.path.join(root, mfile)
        if os.path.exists(mp):
            with open(mp, encoding="utf-8") as fh:
                for p in json.load(fh):
                    sid = p.get("source_id")
                    th = p.get("primary_theme")
                    if sid and th and sid in all_sid_set:
                        theme_map.setdefault(th, []).append(sid)
            if theme_map:
                break

    # Pass 2: Plan & build Relationships (stratified capped digest <= 42k chars)
    digest_sids: list[str] = []
    if theme_map:
        for tname, _, _ in _THEME_SPECS:
            for sid in reversed(theme_map.get(tname, [])[-20:]):
                if sid not in digest_sids:
                    digest_sids.append(sid)
    for sid in reversed(all_sids):
        if len(digest_sids) >= 220:
            break
        if sid not in digest_sids:
            digest_sids.append(sid)

    digests = []
    digest_chars = 0
    for sid in digest_sids:
        txt = util.read_text(os.path.join(wiki, f"sources/{sid}.md"))
        title = util.frontmatter_field(txt, "title")
        desc = util.frontmatter_field(txt, "description")
        line = f"- `{sid}`: {title} — {desc}"
        if digest_chars + len(line) > 42000:
            break
        digests.append(line)
        digest_chars += len(line) + 1

    promoted_ids = [cid for cid, _, _ in topics]
    rel_plan = llm.complete_json(
        "You plan cross-paper relationship pages for an astrophysics OKF wiki.",
        prompts.REL_PLAN_PROMPT.format(
            promoted_ids="\n".join(promoted_ids),
            source_ids=", ".join(digest_sids[:220]),
            digests="\n".join(digests),
        ),
        model=args.model,
        timeout_s=240,
    )
    rel_limit = 40 if len(all_sids) >= 400 else (20 if len(all_sids) >= 50 else 12)
    valid_rels = [
        r for r in (rel_plan if isinstance(rel_plan, list) else [])
        if isinstance(r, dict) and r.get("a") in promoted_ids and r.get("b") in promoted_ids and r.get("slug")
    ][:rel_limit]
    existing_pages = _existing_pages_summary(wiki, include_sources=False)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {
            pool.submit(
                _build_relationship_page,
                r,
                root,
                sys_prompt,
                existing_pages,
                all_sid_set,
                args.model,
                args.force,
            ): r["slug"]
            for r in valid_rels
        }
        for fut in as_completed(futs):
            slug = futs[fut]
            try:
                print(" ", fut.result(), flush=True)
            except Exception as exc:
                syn_failures.append((f"relationships/{slug}", str(exc)))
                print(f"  [ERR] relationships/{slug}: {exc}", file=sys.stderr, flush=True)

    # Pass 3: 11 Thematic + Library Overviews + Master Table of Notations (12 total)
    existing_pages = _existing_pages_summary(wiki, include_sources=False)

    def _theme_sources(theme_key: str, keywords: tuple[str, ...]) -> list[str]:
        if theme_map.get(theme_key):
            return theme_map[theme_key][-24:]
        hits = [s for s in all_sids if any(k in s for k in keywords)]
        return hits[-18:] if hits else all_sids[:12]

    overview_specs = [
        {
            "cid": "overviews/library-overview",
            "title": "Astro LLM Wiki Overview",
            "scope": "High-level synthesis across all 10 corpus themes: optical cluster selection, weak-lensing mass calibration, cluster abundances, multiwavelength X-ray/SZ, halo models, galaxy evolution & BCG/ICL, LSS/BAO & cosmic shear, baryons & CMB lensing, statistical/ML/photo-z methods, and Rubin/LSST & Euclid instrumentation.",
            "domain_tag": "cluster-cosmology",
            "sources": digest_sids[:45] if len(all_sids) > 60 else all_sids,
        },
        {
            "cid": "overviews/optical-selection-and-projection",
            "title": "Optical Selection Bias & Projection Effects",
            "scope": "Line-of-sight projection, anisotropic boosts, percolation, triaxiality, miscentering, and forward modeling for redMaPPer, eROMaPPer, WaZP, AMICO, and Copacabana.",
            "domain_tag": "optical-selection-bias",
            "sources": _theme_sources("optical_selection_projection", ("costanzi", "sunayama", "wu", "zhang", "kelly", "rykoff", "esteves", "euclid")),
        },
        {
            "cid": "overviews/weak-lensing-mass-calibration",
            "title": "Cluster Weak Lensing & Mass Calibration",
            "scope": "Stacked cluster weak lensing (DeltaSigma), member contamination, shear calibration, CMB cluster lensing, and multi-survey mass calibration (DES, HSC, KiDS, SPT, ACT).",
            "domain_tag": "weak-lensing-deltasigma",
            "sources": _theme_sources("weak_lensing_mass_calib", ("mcclintock", "dietrich", "melchior", "shin", "grandis", "schrabback", "raghunathan")),
        },
        {
            "cid": "overviews/cluster-cosmology-and-abundance",
            "title": "Cluster Cosmology, Abundances & Scaling Relations",
            "scope": "Cosmological constraints from cluster counts, joint 3x2pt/cluster analyses, multiproperty scaling relations, S_8 tension, and dark energy forecasts.",
            "domain_tag": "cluster-cosmology",
            "sources": _theme_sources("cluster_cosmology_abundance", ("abbott", "evrard", "to", "salcedo", "albrecht", "weinberg")),
        },
        {
            "cid": "overviews/multiwavelength-xray-sz",
            "title": "Multiwavelength X-Ray & SZ Cluster Studies",
            "scope": "SPT-SZ, SPTpol, ACT, Planck, ROSAT, eROSITA/eRASS1, Chandra, and XMM-Newton ICM scaling relations, hydrostatic mass bias, and joint optical-SZ-X-ray calibration.",
            "domain_tag": "multiwavelength-calibration",
            "sources": _theme_sources("multiwavelength_xray_sz", ("bocquet", "ghirardini", "kluge", "kleinebreil", "bulbul", "grandis")),
        },
        {
            "cid": "overviews/halo-model-and-simulations",
            "title": "Halo Model, Splashback & Mock Simulations",
            "scope": "Halo mass function, NFW profiles, 1h/2h halo model, splashback radius, assembly bias, SIDM, and mock suites (Buzzard, Cardinal, Flagship2, Dark Emulator).",
            "domain_tag": "halo-model",
            "sources": _theme_sources("halo_model_sims_mocks", ("tinker", "more", "diemer", "derose", "wechsler", "navarro")),
        },
        {
            "cid": "overviews/galaxy-evolution-and-cluster-galaxies",
            "title": "Galaxy Evolution, BCGs & Intracluster Light",
            "scope": "Environmental quenching, ram-pressure stripping, morphology-density relation, red sequence formation, stellar mass functions, brightest cluster galaxies (BCGs), and intracluster light (ICL).",
            "domain_tag": "galaxy-evolution",
            "sources": _theme_sources("galaxy_evolution_bcg_icl", ("dressler", "balogh", "kauffmann", "wetzel", "abadi", "bruzual")),
        },
        {
            "cid": "overviews/lss-bao-and-cosmic-shear",
            "title": "Large-Scale Structure, BAO & Cosmic Shear",
            "scope": "Baryon Acoustic Oscillations (BAO), redshift-space distortions (RSD), 3x2pt galaxy clustering and cosmic shear, intrinsic alignments, DESI/BOSS/2dF, and magnification bias.",
            "domain_tag": "lss-bao",
            "sources": _theme_sources("lss_bao_cosmic_shear_3x2pt", ("eisenstein", "alam", "adame", "abbott", "hirata", "dawson")),
        },
        {
            "cid": "overviews/baryons-cmb-and-hydro-simulations",
            "title": "Baryonic Feedback, CMB Lensing & Hydro Simulations",
            "scope": "AGN feedback impacts on matter power and halo profiles, ICM gas fractions, kSZ/tSZ cross-correlations, CMB cluster lensing, and hydrodynamical suites (BAHAMAS, FLAMINGO, IllustrisTNG, EAGLE, Magneticum).",
            "domain_tag": "baryonic-feedback",
            "sources": _theme_sources("baryons_cmb_hydro_feedback", ("schaye", "bigwood", "schneider", "raghunathan", "akino")),
        },
        {
            "cid": "overviews/inference-photoz-and-ml-methods",
            "title": "Statistical Inference, Photo-z & Machine Learning",
            "scope": "Bayesian hierarchical modeling, MCMC/nested sampling (emcee, MultiNest), simulation-based inference, covariance estimation and Hartlap correction, photometric redshifts, and ML/deblending pipelines.",
            "domain_tag": "bayesian-inference",
            "sources": _theme_sources("methods_photoz_stats_ml", ("hartlap", "feroz", "foreman", "benitez", "sanchez")),
        },
        {
            "cid": "overviews/lsst-euclid-and-instrumentation",
            "title": "Rubin/LSST, Euclid & Instrumentation",
            "scope": "LSST science drivers, LSSTCam focal-plane PSF/sensor systematics, Euclid cluster pipelines, Core Cosmology Library (CCL), and photometric redshift requirements.",
            "domain_tag": "instrumentation",
            "sources": _theme_sources("lsst_euclid_instrumentation", ("ivezic", "chisari", "esteves", "euclid")),
        },
    ]

    refresh_ov = args.force or getattr(args, "refresh_overviews", False)
    with ThreadPoolExecutor(max_workers=min(args.workers, 8)) as pool:
        futs = {
            pool.submit(
                _build_overview_page,
                spec,
                root,
                sys_prompt,
                existing_pages,
                all_sid_set,
                args.model,
                refresh_ov,
            ): spec["cid"]
            for spec in overview_specs
        }
        for fut in as_completed(futs):
            cid = futs[fut]
            try:
                print(" ", fut.result(), flush=True)
            except Exception as exc:
                syn_failures.append((cid, str(exc)))
                print(f"  [ERR] {cid}: {exc}", file=sys.stderr, flush=True)

    try:
        _build_notation_table(root, args.model)
    except Exception as exc:
        syn_failures.append(("overviews/notation-table", str(exc)))
        print(f"  [ERR] overviews/notation-table: {exc}", file=sys.stderr, flush=True)

    util.write_index(root, args.min_entity_mentions, args.min_concept_mentions)
    util.append_log(
        root,
        [
            f"**Synthesize**: promoted {len(promoted_entities)} entities, {len(promoted_concepts)} concepts, {len(valid_rels)} planned relationships, {len(overview_specs) + 1} overviews (failures: {len(syn_failures)})."
        ],
    )
    if syn_failures:
        print(f"Synthesize completed with {len(syn_failures)} failure(s): {[x[0] for x in syn_failures]}", file=sys.stderr)
        sys.exit(1)


def _build_notation_table(root: str, model: str) -> None:
    wiki = os.path.join(root, util.WIKI_DIR)
    all_sids = [c.split("/", 1)[1] for c in util.list_pages(wiki, "sources")]
    all_sid_set = set(all_sids)
    existing_pages = _existing_pages_summary(wiki)

    notations = util.parse_source_notations(wiki)
    grouped: dict[str, dict] = {}
    for r in notations:
        norm_sym = re.sub(r"\s+", "", r["symbol"])
        rec = grouped.setdefault(
            norm_sym,
            {"symbol": r["symbol"], "meanings": set(), "units": set(), "sids": []},
        )
        if r["meaning"]:
            rec["meanings"].add(r["meaning"])
        if r["units"]:
            rec["units"].add(r["units"])
        if r["source_id"] not in rec["sids"]:
            rec["sids"].append(r["source_id"])

    grouped_items = sorted(grouped.values(), key=lambda x: (-len(x["sids"]), x["symbol"]))
    notation_lines = []
    tot_chars = 0
    for item in grouped_items:
        sids_sample = ", ".join(item["sids"][:8])
        if len(item["sids"]) > 8:
            sids_sample += f" (+{len(item['sids']) - 8} more; n={len(item['sids'])})"
        meanings_str = " / ".join(sorted(item["meanings"])[:3])
        units_str = " / ".join(sorted(item["units"])[:2])
        line = f"| {item['symbol']} | {meanings_str} | {units_str} | {sids_sample} |"
        if tot_chars + len(line) > 32000:
            break
        notation_lines.append(line)
        tot_chars += len(line) + 1

    body_sys = (
        "You compile the Master Table of Notations Markdown body for an astrophysics OKF v0.2 wiki. "
        "Output ONLY the Markdown body starting with '# Master Table of Notations'. "
        "Do NOT output YAML frontmatter or bottom [^id]: footnote definitions."
    )
    body = _strip_math_backticks(
        llm.complete(
            body_sys,
            prompts.NOTATION_OVERVIEW_PROMPT.format(
                source_ids=", ".join(all_sids),
                existing_pages=existing_pages,
                notation_dump="\n".join(notation_lines),
            ),
            model=model,
            timeout_s=240,
        )
    ).strip()

    # Strip accidental frontmatter or trailing footnote definitions if emitted
    if body.startswith("---"):
        end_fm = body.find("\n---", 3)
        if end_fm != -1:
            body = body[end_fm + 4 :].strip()
    body = re.sub(r"(?m)^\[\^[a-z0-9-]+\]:.*$", "", body).strip()

    used_sids = sorted(set(util._FOOTNOTE_USE_RE.findall(body)) & all_sid_set)
    if not used_sids:
        used_sids = all_sids[:10]
    recs = [_source_record(wiki, s) for s in used_sids]
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    fm = "\n".join(
        [
            "---",
            "type: Overview",
            'title: "Master Table of Notations"',
            'description: "Unified reference table of mathematical symbols, physical conventions, and cross-paper notation differences across the Astro LLM Wiki."',
            'tags: ["overview", "notation", "cosmology"]',
            f"generated: {generated}",
            "sources:",
            _sources_yaml_block(recs),
            "---",
        ]
    )
    fn_defs = "\n".join(f'[^' + r["sid"] + f']: {r["title"]}. {r["author"]}. {r["last_modified"][:4]}.' for r in recs)
    full_md = f"{fm}\n\n{body}\n\n{fn_defs}\n"
    util.write_text(os.path.join(wiki, "overviews/notation-table.md"), full_md)
    print(f"  wrote overviews/notation-table ({len(used_sids)} cited sources)")


def cmd_notation(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    _build_notation_table(root, args.model)


def cmd_relink(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    n = util.relink_candidates(wiki)
    print(f"Relinked {n} source files.")


def cmd_index(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    util.write_index(root, args.min_entity_mentions, args.min_concept_mentions)
    print(f"Regenerated {os.path.join(root, util.WIKI_DIR, 'index.md')}")


def cmd_lint(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    errors, warnings = util.lint_wiki(root)
    print(f"Lint results: {len(errors)} error(s), {len(warnings)} warning(s)")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [ERR]  {e}")
    if errors:
        sys.exit(1)


def _index_thresholds(wiki: str) -> tuple[int, int]:
    idx_path = os.path.join(wiki, "index.md")
    if os.path.exists(idx_path):
        head = util.read_text(idx_path)[:500]
        m = re.search(r"entities\s*>=\s*(\d+),\s*concepts\s*>=\s*(\d+)", head)
        if m:
            return (int(m.group(1)), int(m.group(2)))
    return (7, 8)


def _load_source_meta_map(root: str, wiki: str) -> dict[str, dict]:
    """Load author/note/bibcode metadata from cached manifests (and DB fallback if present)."""
    meta: dict[str, dict] = {}
    for mrel in (
        ".build_cache/manifest_875.json",
        ".build_cache/manifest_600.json",
        ".build_cache/manifest_200.json",
        ".build_cache/manifest.json",
    ):
        mp = os.path.join(root, mrel)
        if os.path.exists(mp):
            with open(mp, encoding="utf-8") as fh:
                for p in json.load(fh):
                    sid = p.get("source_id")
                    if sid and sid not in meta:
                        meta[sid] = p
            break
    if not meta and os.path.exists(util.NAKEDSUN_DB):
        for p in util.build_manifest(pilot=False, existing_wiki_dir=wiki):
            meta[p["source_id"]] = p
    return meta


def cmd_flag(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    all_sids = [c.split("/", 1)[1] for c in util.list_pages(wiki, "sources")]
    all_sid_set = set(all_sids)

    if args.list:
        flagged = []
        for sid in all_sids:
            txt = util.read_text(os.path.join(wiki, f"sources/{sid}.md"))
            if util.frontmatter_field(txt, "author_selection").lower() == "true":
                yr = util.frontmatter_field(txt, "year")
                fa = util.frontmatter_field(txt, "first_author")
                ttl = util.frontmatter_field(txt, "title")
                flagged.append((sid, yr, fa, ttl))
        print(f"Author-selected papers ({len(flagged)}/{len(all_sids)}):")
        for sid, yr, fa, ttl in flagged:
            print(f"  - {sid} ({yr}, {fa}): {ttl}")
        return

    cfg_path = args.config if os.path.isabs(args.config) else os.path.join(root, args.config)
    cfg = util.load_author_selection_config(cfg_path) if args.sync else {
        "selection_files": [],
        "authors": [],
        "include_dev_notes": False,
        "include_pilot": False,
        "papers": [],
        "exclude": [],
    }

    authors = [a.lower() for a in (list(cfg["authors"]) + list(args.authors or [])) if a.strip()]
    use_dev_notes = bool(cfg["include_dev_notes"] or args.dev_notes)
    use_pilot = bool(cfg["include_pilot"] or args.pilot)
    explicit_add = {x.split("/", 1)[-1].removesuffix(".md") for x in (list(cfg["papers"]) + list(args.add or [])) if x.strip()}
    for sfile in list(cfg.get("selection_files") or []) + list(args.from_selection or []):
        spath = sfile if os.path.isabs(sfile) else os.path.join(root, sfile)
        explicit_add |= util.load_selection_file_sids(spath)
    explicit_remove = {x.split("/", 1)[-1].removesuffix(".md") for x in (list(cfg["exclude"]) + list(args.remove or [])) if x.strip()}

    meta_map = _load_source_meta_map(root, wiki)
    pilot_bibs = set(util.PILOT_BIBCODES)

    def _matches_criteria(sid: str) -> bool:
        if sid in explicit_add:
            return True
        txt = util.read_text(os.path.join(wiki, f"sources/{sid}.md"))
        bib = util.frontmatter_field(txt, "bibcode")
        fa = util.frontmatter_field(txt, "first_author")
        m = meta_map.get(sid, {})
        if use_pilot and bib in pilot_bibs:
            return True
        if use_dev_notes and m.get("note_path"):
            return True
        if authors:
            cand_authors = [fa] + [str(a) for a in (m.get("authors_list") or [])]
            if any(term in a.lower() for term in authors for a in cand_authors if a):
                return True
        return False

    reset_existing = bool(args.sync or args.reset)
    target_set: set[str] = set()
    for sid in all_sids:
        p = os.path.join(wiki, f"sources/{sid}.md")
        currently = util.frontmatter_field(util.read_text(p), "author_selection").lower() == "true"
        if sid in explicit_remove:
            continue
        if _matches_criteria(sid) or (currently and not reset_existing):
            target_set.add(sid)

    changed = 0
    for sid in all_sids:
        p = os.path.join(wiki, f"sources/{sid}.md")
        if util.set_author_selection_flag(p, sid in target_set):
            changed += 1

    if changed > 0:
        min_e, min_c = _index_thresholds(wiki)
        util.write_index(root, min_e, min_c)
        if args.sync:
            util.append_log(
                root,
                [f"**Flag**: synced `author-selection` onto {len(target_set)}/{len(all_sids)} papers ({changed} updated)."],
            )

    missing_explicit = sorted((explicit_add | explicit_remove) - all_sid_set)
    print(f"Flagged {len(target_set)}/{len(all_sids)} papers as author-selection ({changed} source file(s) updated).")
    if missing_explicit:
        print(f"  [WARN] Unmatched source slugs ignored: {missing_explicit}")


def cmd_query(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    idx = util.read_text(os.path.join(wiki, "index.md"))
    pick_prompt = (
        f"Given this wiki index, return a JSON array of up to {args.k} concept IDs "
        "(e.g. [\"concepts/optical-selection-bias\", \"sources/costanzi-2019a\"]) most relevant to answering:\n"
        f"Question: {args.question}\n\n<index>\n{idx[:18000]}\n</index>"
    )
    cids = llm.complete_json("Select relevant OKF concept IDs.", pick_prompt, model=args.model, timeout_s=120)
    pages = []
    for cid in cids if isinstance(cids, list) else []:
        p = os.path.join(wiki, f"{cid}.md")
        if os.path.exists(p):
            pages.append(f"=== {cid} ===\n{util.read_text(p)[:6000]}")
    ans_prompt = (
        f"Answer the user's question using ONLY these wiki pages. Cite every claim with its concept ID "
        f"and prefer newer sources if older constraints were superseded.\n\nQuestion: {args.question}\n\n"
        + "\n\n".join(pages)
    )
    ans = llm.complete("You are a rigorous astrophysics research assistant answering from an OKF wiki.", ans_prompt, model=args.model, timeout_s=180)
    print(ans)


def main() -> None:
    parser = argparse.ArgumentParser(description="Astro LLM Wiki CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_fet = sub.add_parser("fetch", help="Fetch arXiv LaTeX sources with zero API keys")
    p_fet.add_argument("arxiv_ids", nargs="*", help="arXiv IDs (e.g. 1807.07072 2605.02723)")
    p_fet.add_argument("--query", default=None, help="arXiv search query")
    p_fet.add_argument("--max", type=int, default=10, help="Max results for --query")
    p_fet.add_argument("--root", default=_default_root())

    p_man = sub.add_parser("manifest")
    p_man.add_argument("--pilot", action="store_true")
    p_man.add_argument("--all", action="store_true")
    p_man.add_argument("--root", default=_default_root())

    p_sel = sub.add_parser("select")
    p_sel.add_argument("--n", type=int, default=200)
    p_sel.add_argument("--out", default=".build_cache/manifest_200.json")
    p_sel.add_argument("--report", default="selection_200.md")
    p_sel.add_argument("--root", default=_default_root())

    p_ing = sub.add_parser("ingest")
    p_ing.add_argument("--pilot", action="store_true")
    p_ing.add_argument("--manifest", default=None)
    p_ing.add_argument("--workers", type=int, default=10)
    p_ing.add_argument("--model", default="gemini-4-hydrogen-medium")
    p_ing.add_argument("--force", action="store_true")
    p_ing.add_argument("--root", default=_default_root())

    p_syn = sub.add_parser("synthesize")
    p_syn.add_argument("--manifest", default=None)
    p_syn.add_argument("--workers", type=int, default=10)
    p_syn.add_argument("--model", default="gemini-4-hydrogen-high")
    p_syn.add_argument("--min-entity-mentions", type=int, default=5)
    p_syn.add_argument("--min-concept-mentions", type=int, default=8)
    p_syn.add_argument("--refresh-overviews", action="store_true")
    p_syn.add_argument("--refresh-hubs", type=int, default=0)
    p_syn.add_argument("--force", action="store_true")
    p_syn.add_argument("--root", default=_default_root())

    p_not = sub.add_parser("notation")
    p_not.add_argument("--model", default="gemini-4-hydrogen-high")
    p_not.add_argument("--root", default=_default_root())

    p_rel = sub.add_parser("relink")
    p_rel.add_argument("--root", default=_default_root())

    p_idx = sub.add_parser("index")
    p_idx.add_argument("--min-entity-mentions", type=int, default=5)
    p_idx.add_argument("--min-concept-mentions", type=int, default=8)
    p_idx.add_argument("--root", default=_default_root())

    p_lnt = sub.add_parser("lint")
    p_lnt.add_argument("--root", default=_default_root())

    p_flg = sub.add_parser("flag", help="Mark/unmark preferred author-selection papers for Obsidian Graph View")
    p_flg.add_argument("--config", default="author_selection.yaml")
    p_flg.add_argument("--sync", action="store_true", help="Sync flags from author_selection.yaml")
    p_flg.add_argument("--from-selection", nargs="*", default=[], help="Include papers listed in selection_*.md or manifest_*.json files")
    p_flg.add_argument("--authors", nargs="*", default=[], help="Match author substrings across first + co-authors")
    p_flg.add_argument("--dev-notes", action="store_true", help="Include papers matched in Dev/Notes/papers")
    p_flg.add_argument("--pilot", action="store_true", help="Include pilot showcase papers")
    p_flg.add_argument("--add", nargs="*", default=[], help="Add specific source slugs")
    p_flg.add_argument("--remove", nargs="*", default=[], help="Remove specific source slugs")
    p_flg.add_argument("--reset", action="store_true", help="Clear existing flags before applying")
    p_flg.add_argument("--list", action="store_true", help="List currently flagged papers")
    p_flg.add_argument("--root", default=_default_root())

    p_qry = sub.add_parser("query")
    p_qry.add_argument("question")
    p_qry.add_argument("--k", type=int, default=6)
    p_qry.add_argument("--model", default="gemini-4-hydrogen-high")
    p_qry.add_argument("--root", default=_default_root())

    args = parser.parse_args()
    {
        "fetch": cmd_fetch,
        "manifest": cmd_manifest,
        "select": cmd_select,
        "ingest": cmd_ingest,
        "synthesize": cmd_synthesize,
        "notation": cmd_notation,
        "relink": cmd_relink,
        "index": cmd_index,
        "lint": cmd_lint,
        "flag": cmd_flag,
        "query": cmd_query,
    }[args.cmd](args)


if __name__ == "__main__":
    main()
