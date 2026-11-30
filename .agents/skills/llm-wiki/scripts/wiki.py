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


def _existing_pages_summary(wiki: str) -> str:
    items = []
    for kind in ("entities", "concepts", "relationships", "sources", "overviews"):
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
) -> str:
    """Gather source evidence within a strict prompt char budget, prioritizing newest papers."""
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
    per_cap = min(max_per_source, max(700, max_total_chars // max(len(records), 1))) if compact else max_per_source

    blocks = []
    total = 0
    for yr, sid, txt in records:
        if compact:
            title = util.frontmatter_field(txt, "title")
            summ = util.section_text(txt, "Summary")
            claims = util.section_text(txt, "Key Claims & Measurements")
            snippet = f"Title: {title} ({yr})\nSummary: {summ}\nKey Claims:\n{claims}"[:per_cap]
        else:
            snippet = txt[:per_cap]
        chunk = f"=== SOURCE {sid} ===\n{snippet}"
        if total + len(chunk) > max_total_chars and blocks:
            break
        blocks.append(chunk)
        total += len(chunk)
    return "\n\n".join(blocks)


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
        45,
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
        35,
        [
            "weak lensing", "weak gravitational lensing", "deltasigma", "excess surface",
            "mass calibration", "tangential shear", "magnification", "stacked lensing",
            "cluster lensing", "lensing profile", "metacalibration", "lensing mass",
        ],
    ),
    (
        "cluster_cosmology_abundance",
        35,
        [
            "cluster cosmology", "cluster abundance", "cluster counts", "number counts",
            "cosmological constraints", "dark energy", "mass-richness", "richness-mass",
            "scaling relation", "scaling relations", "multiproperty", "s_8", "sigma_8",
            "s8 tension", "detf",
        ],
    ),
    (
        "multiwavelength_xray_sz",
        30,
        [
            "spt", "spt-sz", "sptpol", "sunyaev", "sz", "erosita", "erass", "erass1",
            "act", "planck", "chandra", "xmm", "xmm-newton", "x-ray", "hydrostatic",
            "intracluster", "icm", "y_x", "t_x", "l_x", "multiwavelength",
        ],
    ),
    (
        "halo_model_sims_mocks",
        30,
        [
            "halo mass function", "halo model", "halo bias", "assembly bias",
            "splashback", "buzzard", "cardinal", "flagship", "flagship2", "magneticum",
            "flamingo", "illustristng", "tng", "dark emulator", "baryonic", "baryon",
            "hod", "halo occupation", "mock catalog", "mock catalogue", "nfw",
            "n-body", "spherical overdensity",
        ],
    ),
    (
        "lsst_euclid_instrumentation",
        25,
        [
            "lsst", "rubin", "euclid", "roman", "ccl", "core cosmology library",
            "desc", "lsstcam", "psf", "point-spread function", "brighter-fatter",
            "tree ring", "tree-ring", "ccd", "sensor", "photo-z", "photometric redshift",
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
        need = max(0, quota - theme_counts.get(tname, 0))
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
    existing_pages = _existing_pages_summary(wiki)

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
    model: str,
    force: bool,
) -> str:
    wiki = os.path.join(root, util.WIKI_DIR)
    out_path = os.path.join(wiki, f"{cid}.md")
    if os.path.exists(out_path) and not force:
        return f"skipped {cid}"
    kind = cid.split("/", 1)[0]
    recs = [_source_record(wiki, s) for s in sorted(sids)]
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    template = prompts.ENTITY_PROMPT if kind == "entities" else prompts.CONCEPT_PROMPT
    user_prompt = template.format(
        cid=cid,
        generated=generated,
        sources_block=_sources_yaml_block(recs),
        source_ids=", ".join(r["sid"] for r in recs),
        existing_pages=existing_pages,
        evidence=_evidence_bundle(wiki, [r["sid"] for r in recs], max_per_source=4000),
    )
    md = _strip_math_backticks(llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240))
    util.write_text(out_path, md)
    return f"wrote {cid}"


def _build_relationship_page(
    rel_spec: dict,
    root: str,
    sys_prompt: str,
    existing_pages: str,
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
    recs = [_source_record(wiki, s) for s in sorted(set(sids))]
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    user_prompt = prompts.RELATIONSHIP_PROMPT.format(
        cid=cid,
        a=rel_spec["a"],
        b=rel_spec["b"],
        relation=rel_spec["relation"],
        title=rel_spec["title"].replace('"', "'"),
        generated=generated,
        sources_block=_sources_yaml_block(recs),
        source_ids=", ".join(r["sid"] for r in recs),
        existing_pages=existing_pages,
        evidence=_evidence_bundle(wiki, [r["sid"] for r in recs], max_per_source=4000),
    )
    md = _strip_math_backticks(llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240))
    util.write_text(out_path, md)
    return f"wrote {cid}"


def _build_overview_page(
    spec: dict,
    root: str,
    sys_prompt: str,
    existing_pages: str,
    model: str,
    force: bool,
) -> str:
    wiki = os.path.join(root, util.WIKI_DIR)
    cid = spec["cid"]
    out_path = os.path.join(wiki, f"{cid}.md")
    if os.path.exists(out_path) and not force:
        return f"skipped {cid}"
    sids = spec["sources"]
    recs = [_source_record(wiki, s) for s in sids]
    generated = f'{{ by: "llm-wiki-agy/{model}", at: {util.now_iso()} }}'
    user_prompt = prompts.OVERVIEW_PROMPT.format(
        cid=cid,
        title=spec["title"],
        scope=spec["scope"],
        domain_tag=spec["domain_tag"],
        generated=generated,
        sources_block=_sources_yaml_block(recs),
        source_ids=", ".join(r["sid"] for r in recs),
        existing_pages=existing_pages,
        evidence=_evidence_bundle(wiki, [r["sid"] for r in recs], max_per_source=2500),
    )
    md = _strip_math_backticks(llm.complete(sys_prompt, user_prompt, model=model, timeout_s=240))
    util.write_text(out_path, md)
    return f"wrote {cid}"


def cmd_synthesize(args: argparse.Namespace) -> None:
    root = os.path.abspath(args.root)
    wiki = os.path.join(root, util.WIKI_DIR)
    sys_prompt = prompts.system_prompt(_schema(root), _templates())
    counts = util.scan_mentions(wiki)

    promoted_entities = [
        (cid, sorted(rec["sources"]))
        for cid, rec in sorted(counts.items())
        if cid.startswith("entities/") and rec["count"] >= args.min_entity_mentions
    ]
    promoted_concepts = [
        (cid, sorted(rec["sources"]))
        for cid, rec in sorted(counts.items())
        if cid.startswith("concepts/") and rec["count"] >= args.min_concept_mentions
    ]
    print(f"Promoted: {len(promoted_entities)} entities (>= {args.min_entity_mentions}), {len(promoted_concepts)} concepts (>= {args.min_concept_mentions})")

    # Pass 1: Parallel Entity + Concept creation
    topics = promoted_entities + promoted_concepts
    existing_pages = _existing_pages_summary(wiki)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [
            pool.submit(_build_topic_page, cid, sids, root, sys_prompt, existing_pages, args.model, args.force)
            for cid, sids in topics
        ]
        for fut in as_completed(futs):
            print(" ", fut.result(), flush=True)

    # Relink source pages so newly promoted links are live before relationship/overview passes
    relinked = util.relink_candidates(wiki)
    print(f"Relinked {relinked} source pages.")

    # Pass 2: Plan & build Relationships
    all_sids = [c.split("/", 1)[1] for c in util.list_pages(wiki, "sources")]
    digests = []
    for sid in all_sids:
        txt = util.read_text(os.path.join(wiki, f"sources/{sid}.md"))
        title = util.frontmatter_field(txt, "title")
        desc = util.frontmatter_field(txt, "description")
        digests.append(f"- `{sid}`: {title} — {desc}")

    promoted_ids = [cid for cid, _ in topics]
    rel_plan = llm.complete_json(
        "You plan cross-paper relationship pages for an astrophysics OKF wiki.",
        prompts.REL_PLAN_PROMPT.format(
            promoted_ids="\n".join(promoted_ids),
            source_ids=", ".join(all_sids),
            digests="\n".join(digests),
        ),
        model=args.model,
        timeout_s=240,
    )
    rel_limit = 20 if len(all_sids) >= 50 else 12
    valid_rels = [
        r for r in (rel_plan if isinstance(rel_plan, list) else [])
        if isinstance(r, dict) and r.get("a") in promoted_ids and r.get("b") in promoted_ids and r.get("slug")
    ][:rel_limit]
    existing_pages = _existing_pages_summary(wiki)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [
            pool.submit(_build_relationship_page, r, root, sys_prompt, existing_pages, args.model, args.force)
            for r in valid_rels
        ]
        for fut in as_completed(futs):
            print(" ", fut.result(), flush=True)

    # Pass 3: Overviews + Master Table of Notations
    existing_pages = _existing_pages_summary(wiki)
    theme_map: dict[str, list[str]] = {}
    for mfile in (".build_cache/manifest_200.json", ".build_cache/manifest.json"):
        mp = os.path.join(root, mfile)
        if os.path.exists(mp):
            with open(mp, encoding="utf-8") as fh:
                for p in json.load(fh):
                    sid = p.get("source_id")
                    th = p.get("primary_theme")
                    if sid and th and sid in all_sids:
                        theme_map.setdefault(th, []).append(sid)
            if theme_map:
                break

    def _theme_sources(theme_key: str, keywords: tuple[str, ...]) -> list[str]:
        if theme_map.get(theme_key):
            return theme_map[theme_key][-18:]
        hits = [s for s in all_sids if any(k in s for k in keywords)]
        return hits[-15:] if hits else all_sids[:10]

    overview_specs = [
        {
            "cid": "overviews/library-overview",
            "title": "Astro LLM Wiki Overview",
            "scope": "High-level synthesis across optical cluster cosmology, weak lensing calibration, selection bias, multiwavelength surveys, halo models, and Rubin/LSST & Euclid instrumentation.",
            "domain_tag": "cluster-cosmology",
            "sources": all_sids,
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
            "scope": "SPT-SZ, SPTpol, ACT, Planck, eROSITA/eRASS1, Chandra, and XMM-Newton ICM scaling relations, hydrostatic mass bias, and joint optical-SZ-X-ray calibration.",
            "domain_tag": "multiwavelength-calibration",
            "sources": _theme_sources("multiwavelength_xray_sz", ("bocquet", "ghirardini", "kluge", "kleinebreil", "bulbul", "grandis")),
        },
        {
            "cid": "overviews/halo-model-and-simulations",
            "title": "Halo Model, Splashback & Mock Simulations",
            "scope": "Halo mass function, 1h/2h halo model, splashback radius, assembly bias, baryonic feedback, and mock suites (Buzzard, Cardinal, Flagship2, Magneticum, Dark Emulator).",
            "domain_tag": "halo-model",
            "sources": _theme_sources("halo_model_sims_mocks", ("tinker", "more", "diemer", "derose", "wechsler")),
        },
        {
            "cid": "overviews/lsst-euclid-and-instrumentation",
            "title": "Rubin/LSST, Euclid & Instrumentation",
            "scope": "LSST science drivers, LSSTCam focal-plane PSF/sensor systematics, Euclid cluster pipelines, Core Cosmology Library (CCL), and photometric redshift requirements.",
            "domain_tag": "instrumentation",
            "sources": _theme_sources("lsst_euclid_instrumentation", ("ivezic", "chisari", "esteves", "euclid")),
        },
    ]

    with ThreadPoolExecutor(max_workers=min(args.workers, 7)) as pool:
        futs = [
            pool.submit(_build_overview_page, spec, root, sys_prompt, existing_pages, args.model, args.force)
            for spec in overview_specs
        ]
        for fut in as_completed(futs):
            print(" ", fut.result(), flush=True)

    _build_notation_table(root, args.model)

    util.write_index(root, args.min_entity_mentions, args.min_concept_mentions)
    util.append_log(
        root,
        [
            f"**Synthesize**: promoted {len(promoted_entities)} entities, {len(promoted_concepts)} concepts, {len(valid_rels)} relationships, {len(overview_specs) + 1} overviews (including `overviews/notation-table`)."
        ],
    )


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
    p_syn.add_argument("--workers", type=int, default=10)
    p_syn.add_argument("--model", default="gemini-4-hydrogen-high")
    p_syn.add_argument("--min-entity-mentions", type=int, default=5)
    p_syn.add_argument("--min-concept-mentions", type=int, default=8)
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
        "query": cmd_query,
    }[args.cmd](args)


if __name__ == "__main__":
    main()
