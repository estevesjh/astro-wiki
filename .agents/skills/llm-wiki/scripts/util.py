"""Deterministic helpers for Astro LLM Wiki: NakedSun DB, TeX/table extraction, slugs, relinking, index, log, and lint."""

from __future__ import annotations

import csv
import datetime as _dt
import gzip
import io
import json
import os
import re
import shutil
import sqlite3
import tarfile
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

WIKI_DIR = "wiki"
SCHEMA_REL = "wiki/SCHEMA.md"
TABLES_CSV_REL = "wiki/tables/paper_tables.csv"
TABLES_SCHEMA_REL = "wiki/tables/paper_tables.schema.json"

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


def _load_dotenv() -> None:
    env_path = os.path.join(_REPO_ROOT, ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("\"'"))


_load_dotenv()


def resolve_storage_paths(root: str | None = None) -> tuple[str, str]:
    """Return (db_path, lib_dir) honoring explicit --root, LIT_CACHE_DIR, NAKEDSUN_DB/LIB, or repo root."""
    if root and os.path.abspath(root) != _REPO_ROOT:
        abs_root = os.path.abspath(root)
        return (os.path.join(abs_root, ".lit_cache.db"), os.path.join(abs_root, "library"))
    lit_env = os.environ.get("LIT_CACHE_DIR", "").strip()
    base = os.path.expanduser(lit_env) if lit_env else (os.path.abspath(root) if root else _REPO_ROOT)
    db_env = os.environ.get("NAKEDSUN_DB", "").strip()
    lib_env = os.environ.get("NAKEDSUN_LIB", "").strip()
    db_path = os.path.expanduser(db_env) if db_env else os.path.join(base, ".lit_cache.db")
    lib_dir = os.path.expanduser(lib_env) if lib_env else os.path.join(base, "library")
    return (db_path, lib_dir)


NAKEDSUN_DB, NAKEDSUN_LIB = resolve_storage_paths(_REPO_ROOT)
ARXIV_CACHE_DIR = os.path.expanduser(os.environ.get("ARXIV_CACHE_DIR", "~/.cache/arxiv-to-prompt"))
DEV_NOTES_PAPERS = os.path.expanduser(os.environ.get("DEV_NOTES_PAPERS", ""))

RESERVED = {"index.md", "log.md", "SCHEMA.md"}
PAGE_DIRS = ("sources", "entities", "concepts", "relationships", "overviews")

PILOT_BIBCODES = [
    # Group A: Matched in NakedSun + Dev/Notes/papers/
    "2014MNRAS.441.3562E",
    "2019MNRAS.482..490C",
    "2019MNRAS.482.1352M",
    "2019MNRAS.487.2578Z",
    "2019ApJ...878...55B",
    "2020MNRAS.496.4468S",
    "2020PhRvD.102b3509A",
    "2021PhRvD.103d3522C",
    "2022MNRAS.515.4471W",
    "2024MNRAS.533..572K",
    # Group B: Diverse NakedSun-only + requested 2026 Euclid CosmoPostProcess
    "2006astro.ph..9591A",
    "2008ApJ...688..709T",
    "2015ApJ...810...36M",
    "2016ApJ...825...39M",
    "2019ApJ...873..111I",
    "2019ApJS..242....2C",
    "2023PASP..135k5003E",
    "2024A&A...688A.210K",
    "2024A&A...689A.298G",
    "2025A&A...695A.216K",
    "2026A&A...713A.256E",
]

TABLE_COLUMNS = [
    "source_id",
    "bibcode",
    "year",
    "table_id",
    "table_title",
    "table_category",
    "row_label",
    "column_name",
    "value",
    "err_plus",
    "err_minus",
    "units",
    "notes",
]

VALID_TABLE_CATEGORIES = {
    "cosmology_constraints",
    "scaling_relation",
    "sample_summary",
    "systematic_budget",
    "simulation_specs",
    "survey_specs",
    "model_parameters",
    "comparison",
    "other",
}

_CID_RE = re.compile(r"(?:entities|concepts)/[a-z0-9][a-z0-9-]*")
_REL_LINK_RE = re.compile(r"\]\(([^)#]+)\)")
_FOOTNOTE_USE_RE = re.compile(r"\[\^([a-z0-9][a-z0-9-]*)\](?!:)")
_FOOTNOTE_DEF_RE = re.compile(r"^\[\^([a-z0-9][a-z0-9-]*)\]:", re.MULTILINE)
_ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})$")


def now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_text(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def write_text(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content if content.endswith("\n") else content + "\n")


def slugify(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-z0-9]+", "-", norm.lower().strip())
    return cleaned.strip("-") or "untitled"


def first_author_surname(authors_json: str | None) -> tuple[str, str]:
    """Return (display_first_author, ascii_surname_slug)."""
    if not authors_json:
        return ("Unknown", "unknown")
    try:
        authors = json.loads(authors_json)
    except Exception:
        authors = [authors_json]
    if not authors:
        return ("Unknown", "unknown")
    first = str(authors[0]).strip()
    if "," in first:
        surname = first.split(",")[0].strip()
    elif first.lower().endswith("collaboration") and len(first.split()) >= 2:
        surname = first.split()[0].strip()
    else:
        surname = first.split()[-1].strip()
    return (first, slugify(surname))


def journal_from_bibcode(bibcode: str) -> str:
    if not bibcode or len(bibcode) < 9:
        return "Unknown"
    code = bibcode[4:9].replace(".", "")
    mapping = {
        "ApJ": "ApJ",
        "ApJL": "ApJL",
        "ApJS": "ApJS",
        "MNRAS": "MNRAS",
        "PhRvD": "Phys. Rev. D",
        "PhRvL": "Phys. Rev. L",
        "A&A": "A&A",
        "AJ": "AJ",
        "PASP": "PASP",
        "PhR": "Phys. Rep.",
        "JCAP": "JCAP",
        "arXiv": "arXiv",
        "astro": "arXiv",
    }
    return mapping.get(code, code or "Unknown")


def map_dev_notes() -> tuple[dict[str, str], dict[str, str], dict[tuple[str, int], list[str]]]:
    """Return (by_bibcode, by_arxiv, by_author_year) lookups from Dev/Notes/papers."""
    by_bib: dict[str, str] = {}
    by_arx: dict[str, str] = {}
    by_ay: dict[tuple[str, int], list[str]] = {}
    if not os.path.isdir(DEV_NOTES_PAPERS):
        return (by_bib, by_arx, by_ay)
    for fname in sorted(os.listdir(DEV_NOTES_PAPERS)):
        if not fname.endswith(".md") or fname == "AAA_LIST.md":
            continue
        p = os.path.join(DEV_NOTES_PAPERS, fname)
        head = read_text(p)[:3000]
        m_bib = re.search(r'bibcode:\s*"?([^"\n]+)"?', head)
        if m_bib:
            by_bib[m_bib.group(1).strip()] = p
        m_arx = re.search(r'arxiv:\s*"?([^"\n]+)"?', head)
        if m_arx:
            arx = m_arx.group(1).strip().replace("arXiv:", "")
            if arx:
                by_arx[arx] = p
        m_fn = re.match(r"([A-Za-z]+)(\d{4})", fname)
        if m_fn:
            by_ay.setdefault((m_fn.group(1).lower(), int(m_fn.group(2))), []).append(p)
    return (by_bib, by_arx, by_ay)


def _existing_source_locks(existing_wiki_dir: str | None) -> tuple[dict[str, str], set[str]]:
    """Scan existing wiki/sources/*.md for locked {bibcode: source_id} and used source_ids."""
    locked_by_bib: dict[str, str] = {}
    used_sids: set[str] = set()
    if not existing_wiki_dir:
        return (locked_by_bib, used_sids)
    for cid in list_pages(existing_wiki_dir, "sources"):
        sid = cid.split("/", 1)[1]
        used_sids.add(sid)
        txt = read_text(os.path.join(existing_wiki_dir, f"{cid}.md"))
        bib = frontmatter_field(txt, "bibcode")
        if bib:
            locked_by_bib[bib] = sid
    return (locked_by_bib, used_sids)


def _find_main_tex(raw_dir: str) -> str | None:
    """Return path to source.tex if present, else the largest main .tex file in raw_dir."""
    if not os.path.isdir(raw_dir):
        return None
    src = os.path.join(raw_dir, "source.tex")
    if os.path.exists(src):
        return src
    tex_files = [
        f for f in os.listdir(raw_dir)
        if f.endswith(".tex") and os.path.isfile(os.path.join(raw_dir, f))
    ]
    if not tex_files:
        return None
    non_boiler = [
        f for f in tex_files
        if "author" not in f.lower() and "psfig" not in f.lower() and not f.lower().startswith("mytab")
    ]
    pool = non_boiler or tex_files
    best = max(pool, key=lambda f: os.path.getsize(os.path.join(raw_dir, f)))
    return os.path.join(raw_dir, best)


def _resolve_paper_tex(paper: dict) -> str | None:
    """Resolve main .tex path, falling back to ARXIV_CACHE_DIR if source.tex is macro-only."""
    tex_path = _find_main_tex(paper["raw_dir"])
    if tex_path and os.path.exists(tex_path):
        txt = read_text(tex_path)
        if "\\begin{document}" in txt or "\\section" in txt:
            return tex_path
    arx = (paper.get("arxiv") or "").strip()
    if arx:
        cache_dir = os.path.join(ARXIV_CACHE_DIR, arx)
        cand = _find_main_tex(cache_dir)
        if cand and os.path.exists(cand):
            return cand
    return tex_path


def _author_from_tex(raw_dir: str) -> tuple[str, str]:
    """Extract first author (display, surname_slug) from LaTeX \\author{...} if DB lacked authors."""
    tex_path = _find_main_tex(raw_dir)
    if not tex_path or not os.path.exists(tex_path):
        return ("Unknown", "unknown")
    head = _strip_tex_comments(read_text(tex_path)[:12000])
    arg = _extract_brace_arg(head, "\\author")
    if not arg:
        return ("Unknown", "unknown")
    # Remove common affiliation/footnote macros inside \author{...}
    for drop in ("\\thanks", "\\altaffilmark", "\\altaffiltext", "\\affil", "\\email", "\\orcid"):
        while True:
            pos = arg.find(drop)
            if pos == -1:
                break
            after = pos + len(drop)
            while after < len(arg) and arg[after] in " \t":
                after += 1
            if after < len(arg) and arg[after] == "{":
                sub = _extract_brace_arg(arg[pos:], drop)
                brace_end = arg.find("{", pos + len(drop)) + 1 + len(sub) + 1
                arg = arg[:pos] + arg[brace_end:]
            else:
                break
    arg = re.sub(r"\^\{[^}]*\}|\^[0-9a-zA-Z,*†]+", "", arg)
    cleaned = _clean_tex_cell(arg)
    first_chunk = re.split(r"\band\b|,|;|\\\\", cleaned)[0].strip()
    if not first_chunk:
        return ("Unknown", "unknown")
    if first_chunk.lower().endswith("collaboration") and len(first_chunk.split()) >= 2:
        return (first_chunk, slugify(first_chunk.split()[0]))
    words = [w for w in first_chunk.replace(".", " ").split() if len(w) > 1]
    surname = words[-1] if words else first_chunk.split()[-1]
    return (first_chunk, slugify(surname))


def _is_preprint_bibcode(bib: str) -> bool:
    b = (bib or "").lower()
    if "arxiv" in b or "astro.ph" in b:
        return True
    return bool(re.match(r"^\d{4}\.\d{4,5}$", b))


def _deduplicate_papers(papers: list[dict], locked_by_bib: dict[str, str]) -> list[dict]:
    """Deduplicate papers sharing an arXiv ID or normalized title, preferring published/locked versions."""
    parent = list(range(len(papers)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i: int, j: int) -> None:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[rj] = ri

    by_arx: dict[str, int] = {}
    by_title: dict[str, int] = {}
    for idx, p in enumerate(papers):
        arx = (p.get("arxiv") or "").strip().lower()
        if arx:
            if arx in by_arx:
                union(by_arx[arx], idx)
            else:
                by_arx[arx] = idx
        norm_t = re.sub(r"[^a-z0-9]+", "", (p.get("title") or "").lower())
        if len(norm_t) >= 25:
            if norm_t in by_title:
                union(by_title[norm_t], idx)
            else:
                by_title[norm_t] = idx

    groups: dict[int, list[dict]] = {}
    for idx, p in enumerate(papers):
        groups.setdefault(find(idx), []).append(p)

    def rank(p: dict) -> tuple:
        return (
            1 if p["bibcode"] in locked_by_bib else 0,
            0 if _is_preprint_bibcode(p["bibcode"]) else 1,
            1 if p.get("note_path") else 0,
            1 if p.get("data_tier") == "full-tex" else 0,
            1 if p.get("first_author_slug") != "unknown" else 0,
            p.get("year") or 0,
            p["bibcode"],
        )

    deduped: list[dict] = []
    for grp in groups.values():
        grp.sort(key=rank, reverse=True)
        winner = dict(grp[0])
        for loser in grp[1:]:
            if not winner.get("note_path") and loser.get("note_path"):
                winner["note_path"] = loser["note_path"]
            if not winner.get("authors_list") and loser.get("authors_list"):
                winner["authors_list"] = loser["authors_list"]
                winner["first_author"] = loser["first_author"]
                winner["first_author_slug"] = loser["first_author_slug"]
                winner["base_slug"] = loser["base_slug"]
            if not winner.get("arxiv") and loser.get("arxiv"):
                winner["arxiv"] = loser["arxiv"]
        deduped.append(winner)

    deduped.sort(key=lambda p: (p["year"], p["bibcode"]))
    return deduped


def build_manifest(pilot: bool = False, existing_wiki_dir: str | None = None) -> list[dict]:
    """Build deterministic ordered list of papers with unique citation-key slugs."""
    if not os.path.exists(NAKEDSUN_DB):
        return []
    conn = sqlite3.connect(NAKEDSUN_DB)
    rows = conn.execute(
        "SELECT key, bibcode, arxiv_id, doi, title, abstract, keywords, authors, year, state "
        "FROM papers ORDER BY year ASC, key ASC"
    ).fetchall()
    conn.close()

    notes_by_bib, notes_by_arx, notes_by_ay = map_dev_notes()
    locked_by_bib, used_sids = _existing_source_locks(existing_wiki_dir)
    pilot_set = set(PILOT_BIBCODES)

    selected = []
    for row in rows:
        key, bibcode, arxiv_id, doi, title, abstract, keywords, authors, year, state = row
        if pilot and key not in pilot_set:
            continue
        pdir = os.path.join(NAKEDSUN_LIB, key)
        has_tex = False
        has_md = False
        has_passages = False
        if os.path.isdir(pdir):
            files = set(os.listdir(pdir))
            has_tex = _find_main_tex(pdir) is not None
            has_md = "paper.md" in files
            has_passages = "passages.json" in files
        if not (has_tex or has_md or has_passages) and arxiv_id:
            cache_dir = os.path.join(ARXIV_CACHE_DIR, arxiv_id.strip())
            if _find_main_tex(cache_dir) is not None:
                pdir = cache_dir
                has_tex = True
        if not (has_tex or has_md or has_passages):
            continue
        if has_tex:
            data_tier = "full-tex"
        elif has_md:
            data_tier = "full-md"
        else:
            data_tier = "passages-only"

        fa_display, fa_slug = first_author_surname(authors)
        if fa_slug == "unknown":
            tx_disp, tx_slug = _author_from_tex(pdir)
            if tx_slug != "unknown":
                fa_display, fa_slug = tx_disp, tx_slug
        yr = int(year) if year else 0
        note_path = notes_by_bib.get(key)
        if not note_path and arxiv_id:
            note_path = notes_by_arx.get(arxiv_id.strip())
        if not note_path and yr:
            ay_cands = notes_by_ay.get((fa_slug, yr), [])
            if len(ay_cands) == 1:
                note_path = ay_cands[0]
        if note_path and data_tier != "full-tex":
            data_tier = "notes-seeded"

        try:
            authors_list = json.loads(authors) if authors else []
        except Exception:
            authors_list = [authors] if authors else []

        base_slug = f"{fa_slug}-{yr}" if yr else slugify(key)
        raw_resource = (
            f"../../raw/{key}"
            if pdir.startswith(NAKEDSUN_LIB)
            else f"https://arxiv.org/abs/{arxiv_id.strip()}"
        )
        selected.append(
            {
                "key": key,
                "bibcode": bibcode or key,
                "arxiv": arxiv_id or "",
                "doi": doi or "",
                "title": (title or key).replace('"', "'").replace("\n", " ").strip(),
                "abstract": (abstract or "").strip(),
                "keywords": json.loads(keywords) if keywords else [],
                "authors_list": authors_list,
                "first_author": fa_display,
                "first_author_slug": fa_slug,
                "year": yr or 2026,
                "journal": journal_from_bibcode(bibcode or key),
                "data_tier": data_tier,
                "base_slug": base_slug,
                "raw_dir": pdir,
                "raw_resource": raw_resource,
                "note_path": note_path or "",
            }
        )

    if not pilot:
        selected = _deduplicate_papers(selected, locked_by_bib)

    # First lock any existing wiki/sources slugs verbatim
    taken_sids = set(used_sids)
    for item in selected:
        if item["bibcode"] in locked_by_bib:
            item["source_id"] = locked_by_bib[item["bibcode"]]
            taken_sids.add(item["source_id"])

    # Disambiguate remaining base_slugs without ever colliding with taken_sids
    counts: dict[str, int] = {}
    for item in selected:
        counts[item["base_slug"]] = counts.get(item["base_slug"], 0) + 1
    for item in selected:
        if "source_id" in item:
            pass
        else:
            b = item["base_slug"]
            if counts[b] == 1 and b not in taken_sids:
                sid = b
            else:
                idx = 0
                while True:
                    suffix = chr(ord("a") + idx) if idx < 26 else f"-{idx+1}"
                    cand = f"{b}{suffix}"
                    if cand not in taken_sids:
                        sid = cand
                        break
                    idx += 1
            item["source_id"] = sid
            taken_sids.add(sid)

        aliases = [item["bibcode"]]
        if item["arxiv"]:
            aliases.append(item["arxiv"])
        if item["note_path"]:
            aliases.insert(0, os.path.splitext(os.path.basename(item["note_path"]))[0])
        item["aliases"] = list(dict.fromkeys(aliases))
    return selected


def clean_tex_for_llm(tex: str, max_chars: int = 36000) -> str:
    """Strip TeX comments and bibliography boilerplate while keeping abstract, equations, and sections."""
    lines = []
    for line in tex.splitlines():
        s = line.lstrip()
        if s.startswith("%"):
            continue
        # Remove inline unescaped % comments safely without complex regexes
        out_chars = []
        escaped = False
        for ch in line:
            if escaped:
                out_chars.append(ch)
                escaped = False
            elif ch == "\\":
                out_chars.append(ch)
                escaped = True
            elif ch == "%":
                break
            else:
                out_chars.append(ch)
        lines.append("".join(out_chars))
    cleaned = "\n".join(lines)
    # Trim after \begin{thebibliography} or \bibliography{
    for marker in ("\\begin{thebibliography}", "\\bibliography{"):
        pos = cleaned.find(marker)
        if pos != -1:
            cleaned = cleaned[:pos]
    # Jump to \begin{document} if present
    doc_pos = cleaned.find("\\begin{document}")
    if doc_pos != -1:
        cleaned = cleaned[doc_pos + len("\\begin{document}") :]
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    if len(cleaned) <= max_chars:
        return cleaned
    head_len = int(max_chars * 0.65)
    tail_len = max_chars - head_len - 80
    return cleaned[:head_len] + "\n\n[... middle sections truncated for length ...]\n\n" + cleaned[-tail_len:]


def _strip_tex_comments(text: str) -> str:
    lines = []
    for line in text.splitlines():
        out_chars = []
        escaped = False
        for ch in line:
            if escaped:
                out_chars.append(ch)
                escaped = False
            elif ch == "\\":
                out_chars.append(ch)
                escaped = True
            elif ch == "%":
                break
            else:
                out_chars.append(ch)
        lines.append("".join(out_chars))
    return "\n".join(lines)


def _extract_brace_arg(text: str, cmd: str) -> str:
    """Linear-time extraction of the first `{...}` argument of `\\cmd` (skipping optional `[...]`)."""
    idx = text.find(cmd)
    if idx == -1:
        return ""
    i = idx + len(cmd)
    n = len(text)
    while i < n and text[i] in " \t\r\n":
        i += 1
    if i < n and text[i] == "[":
        depth = 0
        while i < n:
            if text[i] == "[":
                depth += 1
            elif text[i] == "]":
                depth -= 1
                if depth == 0:
                    i += 1
                    break
            i += 1
        while i < n and text[i] in " \t\r\n":
            i += 1
    if i >= n or text[i] != "{":
        return ""
    depth = 0
    start = i + 1
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start:i]
        i += 1
    return ""


def _clean_tex_cell(text: str) -> str:
    """Strip LaTeX formatting commands into clean plain ASCII/text."""
    s = text.strip()
    # Strip spacing commands completely
    for drop_cmd in ("\\vspace", "\\hspace", "\\tablenotemark"):
        while True:
            pos = s.find(drop_cmd)
            if pos == -1:
                break
            after = pos + len(drop_cmd)
            while after < len(s) and s[after] in " \t":
                after += 1
            if after < len(s) and s[after] == "{":
                arg = _extract_brace_arg(s[pos:], drop_cmd)
                brace_end = s.find("{", pos + len(drop_cmd)) + 1 + len(arg) + 1
                s = s[:pos] + s[brace_end:]
            else:
                break

    # Unwrap common formatting commands linearly (allowing optional space before '{')
    for cmd in (
        "\\mathrm", "\\textrm", "\\textbf", "\\textit", "\\text", "\\rm",
        "\\bf", "\\it", "\\colhead", "\\mathbf", "\\mathcal",
    ):
        while True:
            pos = s.find(cmd)
            if pos == -1:
                break
            after = pos + len(cmd)
            if after < len(s) and s[after].isalpha():
                # Avoid matching prefix of a longer command (e.g. \rm inside \rmfamily)
                break
            while after < len(s) and s[after] in " \t":
                after += 1
            if after >= len(s) or s[after] != "{":
                break
            arg = _extract_brace_arg(s[pos:], cmd)
            brace_end = after + 1 + len(arg) + 1
            s = s[:pos] + arg + s[brace_end:]

    # Unwrap \multicolumn{N}{align}{content}
    while "\\multicolumn" in s:
        pos = s.find("\\multicolumn")
        i = pos + len("\\multicolumn")
        ok = True
        args = []
        for _ in range(3):
            while i < len(s) and s[i] in " \t\r\n":
                i += 1
            if i >= len(s) or s[i] != "{":
                ok = False
                break
            depth = 0
            st = i + 1
            while i < len(s):
                if s[i] == "\\" and i + 1 < len(s):
                    i += 2
                    continue
                if s[i] == "{":
                    depth += 1
                elif s[i] == "}":
                    depth -= 1
                    if depth == 0:
                        args.append(s[st:i])
                        i += 1
                        break
                i += 1
            else:
                ok = False
                break
        if ok and len(args) == 3:
            s = s[:pos] + args[2] + s[i:]
        else:
            break

    s = s.replace("$", "")
    s = s.replace("\\,", " ").replace("~", " ").replace("\\ ", " ")
    s = s.replace("\\rm ", "").replace("\\bf ", "").replace("\\scriptsize", "").replace("\\footnotesize", "")
    s = s.replace("\\nodata", "---").replace("\\ldots", "...")
    s = s.replace("\\%", "%").replace("\\_", "_")
    s = s.replace("\\lesssim", "<=").replace("\\gtrsim", ">=").replace("\\sim", "~")
    s = s.replace("\\times", "x").replace("\\cdot", "*")
    s = " ".join(s.split())
    return s.strip()


def _split_unescaped_amp(line: str) -> list[str]:
    cells = []
    cur = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "\\" and i + 1 < n and line[i + 1] == "&":
            cur.append("&")
            i += 2
        elif line[i] == "&":
            cells.append("".join(cur))
            cur = []
            i += 1
        else:
            cur.append(line[i])
            i += 1
    cells.append("".join(cur))
    return cells


def _split_tex_rows(body: str) -> list[str]:
    """Split a tabular/deluxetable body on `\\\\` (handling optional `[...]` spacing)."""
    rows = []
    cur = []
    i = 0
    n = len(body)
    while i < n:
        if body[i] == "\\" and i + 1 < n and body[i + 1] == "\\":
            rows.append("".join(cur))
            cur = []
            i += 2
            while i < n and body[i] in " \t":
                i += 1
            if i < n and body[i] == "[":
                end_br = body.find("]", i)
                if end_br != -1 and end_br - i < 25:
                    i = end_br + 1
        else:
            cur.append(body[i])
            i += 1
    if "".join(cur).strip():
        rows.append("".join(cur))
    return rows


def parse_cell_value(raw_cell: str) -> tuple[str, str, str]:
    """Return (value, err_plus, err_minus) from a LaTeX or Markdown table cell."""
    s = raw_cell.strip()
    # Check asymmetric errors before stripping braces/dollars: val^{+ep}_{-em} or val_{-em}^{+ep}
    m_asym1 = re.search(r"\^\{?\s*\+?([^}\s]+)\s*\}?\s*_\{?\s*-?([^}\s]+)\s*\}?", s)
    m_asym2 = re.search(r"_\{?\s*-?([^}\s]+)\s*\}?\s*\^\{?\s*\+?([^}\s]+)\s*\}?", s)
    if m_asym1:
        val = _clean_tex_cell(s[: m_asym1.start()] + s[m_asym1.end() :])
        return (val or "---", _clean_tex_cell(m_asym1.group(1)), _clean_tex_cell(m_asym1.group(2)))
    if m_asym2:
        val = _clean_tex_cell(s[: m_asym2.start()] + s[m_asym2.end() :])
        return (val or "---", _clean_tex_cell(m_asym2.group(2)), _clean_tex_cell(m_asym2.group(1)))

    # Symmetric errors: val \pm err or val ± err
    cleaned = _clean_tex_cell(s)
    for sep in ("\\pm", "±"):
        if sep in cleaned:
            parts = cleaned.split(sep, 1)
            v = parts[0].strip()
            e = parts[1].strip()
            if v and e:
                return (v, e, e)
    return (cleaned, "", "")


def _parse_tabular_block(tab_body: str) -> tuple[list[str], list[list[str]]]:
    """Parse one `\\begin{tabular}{cols} ... \\end{tabular}` body into (headers, rows)."""
    s = tab_body.strip()
    # Skip column spec `{...}`
    if s.startswith("{"):
        depth = 0
        i = 0
        while i < len(s):
            if s[i] == "{":
                depth += 1
            elif s[i] == "}":
                depth -= 1
                if depth == 0:
                    s = s[i + 1 :]
                    break
            i += 1

    raw_rows = _split_tex_rows(s)
    parsed_rows: list[list[str]] = []
    headers: list[str] = []
    seen_header_rule = False

    for rr in raw_rows:
        line = rr.strip()
        if not line:
            continue
        has_rule = any(r in line for r in ("\\hline", "\\toprule", "\\midrule", "\\bottomrule", "\\tableline"))
        # Strip rule commands
        for cmd in ("\\hline", "\\toprule", "\\midrule", "\\bottomrule", "\\tableline", "\\noalign{\\smallskip}", "\\noalign{\\medskip}"):
            line = line.replace(cmd, "")
        line = re.sub(r"\\cline\{[^}]*\}", "", line)
        line = re.sub(r"\\cmidrule(?:\([^)]*\))?\{[^}]*\}", "", line)
        line = line.strip()
        if not line:
            if parsed_rows and not headers:
                headers = parsed_rows.pop(0)
                seen_header_rule = True
            continue
        if "&" not in line and not headers and not has_rule:
            continue
        cells = [_clean_tex_cell(c) for c in _split_unescaped_amp(line)]
        if not any(cells):
            continue
        if not headers and not seen_header_rule and not parsed_rows:
            headers = cells
            if has_rule:
                seen_header_rule = True
        else:
            parsed_rows.append(cells)

    if not headers and parsed_rows:
        headers = parsed_rows.pop(0)
    return (headers, parsed_rows)


def _parse_deluxetable_block(block: str) -> tuple[list[str], list[list[str]]]:
    """Parse `\\begin{deluxetable}...\\end{deluxetable}` into (headers, rows)."""
    head_raw = _extract_brace_arg(block, "\\tablehead")
    headers: list[str] = []
    if head_raw:
        # Take the last \\ row in \tablehead if multi-row
        head_rows = [r for r in _split_tex_rows(head_raw) if r.strip()]
        if head_rows:
            headers = [_clean_tex_cell(c) for c in _split_unescaped_amp(head_rows[-1])]

    sd = block.find("\\startdata")
    ed = block.find("\\enddata")
    data_str = block[sd + len("\\startdata") : ed] if (sd != -1 and ed != -1 and ed > sd) else ""
    raw_rows = _split_tex_rows(data_str)
    rows: list[list[str]] = []
    section_prefix = ""
    for rr in raw_rows:
        line = rr.strip()
        if not line:
            continue
        if "\\cutinhead{" in line or "\\sidehead{" in line:
            cmd = "\\cutinhead" if "\\cutinhead{" in line else "\\sidehead"
            section_prefix = _clean_tex_cell(_extract_brace_arg(line, cmd))
            continue
        if "\\tablebreak" in line:
            line = line.replace("\\tablebreak", "").strip()
        if not line or "&" not in line:
            continue
        cells = [_clean_tex_cell(c) for c in _split_unescaped_amp(line)]
        if not any(cells):
            continue
        if section_prefix and cells[0]:
            cells[0] = f"{section_prefix}: {cells[0]}"
        rows.append(cells)

    if not headers and rows:
        headers = rows.pop(0)
    return (headers, rows)


def _collect_tex_table_spans(tex: str) -> list[tuple[int, str, str]]:
    """Find (start_pos, kind, block_text) for table/deluxetable and standalone tabular blocks."""
    spans: list[tuple[int, int, str, str]] = []
    for env in ("deluxetable*", "deluxetable", "table*", "table"):
        st_tag = f"\\begin{{{env}}}"
        en_tag = f"\\end{{{env}}}"
        pos = 0
        while True:
            s = tex.find(st_tag, pos)
            if s == -1:
                break
            e = tex.find(en_tag, s)
            if e == -1:
                break
            end_pos = e + len(en_tag)
            # Avoid matching \begin{table} prefix inside \begin{table*}
            if not env.endswith("*") and tex[s : s + len(st_tag) + 1].endswith("*"):
                pos = s + len(st_tag)
                continue
            spans.append((s, end_pos, env, tex[s:end_pos]))
            pos = end_pos

    # Standalone \begin{tabular} not inside any outer table span
    pos = 0
    while True:
        s = tex.find("\\begin{tabular}", pos)
        if s == -1:
            break
        e = tex.find("\\end{tabular}", s)
        if e == -1:
            break
        end_pos = e + len("\\end{tabular}")
        inside = any(a <= s and end_pos <= b for a, b, _, _ in spans)
        if not inside:
            spans.append((s, end_pos, "tabular", tex[s:end_pos]))
        pos = end_pos

    spans.sort(key=lambda x: x[0])
    return [(s, kind, blk) for s, _, kind, blk in spans]


def parse_paper_tables(paper: dict) -> list[dict]:
    """Deterministically parse all scientific tables from a paper into structured dicts."""
    raw_dir = paper["raw_dir"]
    tex_path = _resolve_paper_tex(paper)
    md_path = os.path.join(raw_dir, "paper.md")
    out: list[dict] = []

    if tex_path and os.path.exists(tex_path):
        tex = _strip_tex_comments(read_text(tex_path))
        # Inline simple \input{...} table files in the same directory if referenced
        tex_dir = os.path.dirname(tex_path)
        for m_in in re.findall(r"\\input\{([^}]+)\}", tex):
            cand_name = m_in if m_in.endswith(".tex") else f"{m_in}.tex"
            cand_path = os.path.join(tex_dir, cand_name)
            if os.path.exists(cand_path):
                tex += "\n" + _strip_tex_comments(read_text(cand_path))
        app_pos = tex.find("\\appendix")
        spans = _collect_tex_table_spans(tex)
        main_idx = 0
        app_idx = 0

        for pos, kind, block in spans:
            if app_pos != -1 and pos > app_pos:
                app_idx += 1
                tid = f"Table A{app_idx}"
            else:
                main_idx += 1
                tid = f"Table {main_idx}"

            caption = _clean_tex_cell(
                _extract_brace_arg(block, "\\tablecaption") or _extract_brace_arg(block, "\\caption")
            )

            if kind.startswith("deluxetable"):
                headers, rows = _parse_deluxetable_block(block)
            elif kind == "tabular":
                inner = block[len("\\begin{tabular}") : -len("\\end{tabular}")]
                headers, rows = _parse_tabular_block(inner)
            else:
                # Extract all \begin{tabular}...\end{tabular} inside table/table*
                tab_blocks: list[tuple[list[str], list[list[str]]]] = []
                tpos = 0
                while True:
                    ts = block.find("\\begin{tabular}", tpos)
                    if ts == -1:
                        break
                    te = block.find("\\end{tabular}", ts)
                    if te == -1:
                        break
                    inner = block[ts + len("\\begin{tabular}") : te]
                    h, r = _parse_tabular_block(inner)
                    if h or r:
                        tab_blocks.append((h, r))
                    tpos = te + len("\\end{tabular}")
                if not tab_blocks:
                    continue
                if len(tab_blocks) == 1:
                    headers, rows = tab_blocks[0]
                elif all(len(tb[1]) == len(tab_blocks[0][1]) for tb in tab_blocks) and len(tab_blocks[0][1]) > 0:
                    # Horizontally split tabulars (e.g. kelly-2024 Table 3/4)
                    headers = []
                    for h, _ in tab_blocks:
                        headers.extend(h)
                    rows = []
                    for ridx in range(len(tab_blocks[0][1])):
                        merged = []
                        for _, rlist in tab_blocks:
                            merged.extend(rlist[ridx])
                        rows.append(merged)
                else:
                    # Vertically stacked subtables: keep first as primary or merge compatible
                    headers = tab_blocks[0][0]
                    rows = []
                    for _, rlist in tab_blocks:
                        rows.extend(rlist)

            if not headers and not rows:
                continue
            if len(headers) <= 1 and all(len(r) <= 1 for r in rows):
                continue
            out.append(
                {
                    "index": len(out),
                    "table_id": tid,
                    "caption": caption or f"{tid} ({paper['title'][:80]})",
                    "headers": headers,
                    "rows": rows,
                }
            )
    elif os.path.exists(md_path):
        lines = read_text(md_path).splitlines()
        i = 0
        t_idx = 0
        while i < len(lines):
            if lines[i].lstrip().startswith("|") and "|" in lines[i][1:]:
                caption = ""
                if i > 0 and lines[i - 1].strip():
                    caption = lines[i - 1].strip("#* ")
                tbl_lines = []
                while i < len(lines) and lines[i].lstrip().startswith("|"):
                    tbl_lines.append(lines[i])
                    i += 1
                if len(tbl_lines) >= 3:
                    t_idx += 1
                    headers = [c.strip() for c in tbl_lines[0].strip().strip("|").split("|")]
                    rows = []
                    for tl in tbl_lines[2:]:
                        cells = [c.strip() for c in tl.strip().strip("|").split("|")]
                        if any(cells):
                            rows.append(cells)
                    out.append(
                        {
                            "index": len(out),
                            "table_id": f"Table {t_idx}",
                            "caption": caption or f"Table {t_idx}",
                            "headers": headers,
                            "rows": rows,
                        }
                    )
            else:
                i += 1

    return out


def extract_table_blocks(paper: dict, max_chars: int = 24000) -> str:
    """Return a compact text digest of parsed tables for lightweight metadata classification."""
    tables = parse_paper_tables(paper)
    if not tables:
        return ""
    parts = []
    for t in tables:
        sample_rows = "\n".join("  | " + " | ".join(r[:10]) for r in t["rows"][:2])
        parts.append(
            f"[{t['index']}] {t['table_id']} ({len(t['rows'])} rows x {len(t['headers'])} cols)\n"
            f"Caption: {t['caption'][:300]}\n"
            f"Headers: {t['headers']}\n"
            f"Sample rows:\n{sample_rows}"
        )
    joined = "\n\n".join(parts)
    return joined[:max_chars]


def extract_paper_payload(paper: dict) -> dict:
    """Gather source text, matched Dev/Notes text, table blocks, and figure list."""
    raw_dir = paper["raw_dir"]
    tex_path = _resolve_paper_tex(paper)
    md_path = os.path.join(raw_dir, "paper.md")
    passages_path = os.path.join(raw_dir, "passages.json")

    body_text = ""
    if tex_path and os.path.exists(tex_path):
        body_text = clean_tex_for_llm(read_text(tex_path))
    elif os.path.exists(md_path):
        txt = read_text(md_path)
        body_text = txt[:36000] if len(txt) > 36000 else txt
    elif os.path.exists(passages_path):
        try:
            data = json.loads(read_text(passages_path))
            chunks = [p.get("text", "") for p in data if isinstance(p, dict)]
            body_text = "\n\n".join(chunks)[:36000]
        except Exception:
            body_text = read_text(passages_path)[:36000]

    note_text = ""
    if paper.get("note_path") and os.path.exists(paper["note_path"]):
        note_text = read_text(paper["note_path"])[:12000]

    figs = []
    fig_dir = os.path.join(raw_dir, "figures")
    if os.path.isdir(fig_dir):
        figs = sorted(
            f for f in os.listdir(fig_dir)
            if not f.startswith(".") and os.path.isfile(os.path.join(fig_dir, f))
        )[:15]

    return {
        "body_text": body_text,
        "note_text": note_text,
        "table_blocks": extract_table_blocks(paper),
        "figures": figs,
    }


def frontmatter_and_body(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return ("", text)
    end = text.find("\n---", 3)
    if end == -1:
        return ("", text)
    return (text[3:end].strip(), text[end + 4 :].strip())


def frontmatter_field(text: str, key: str) -> str:
    fm, _ = frontmatter_and_body(text)
    m = re.search(rf"^{re.escape(key)}\s*:\s*[\"']?(.*?)[\"']?\s*$", fm, re.MULTILINE)
    return m.group(1).strip() if m else ""


def list_pages(wiki: str, kind: str) -> list[str]:
    d = os.path.join(wiki, kind)
    if not os.path.isdir(d):
        return []
    return sorted(f"{kind}/{n[:-3]}" for n in os.listdir(d) if n.endswith(".md") and n not in RESERVED)


def page_exists(wiki: str, cid: str) -> bool:
    return os.path.exists(os.path.join(wiki, f"{cid}.md"))


def section_text(text: str, heading: str) -> str:
    m = re.search(rf"(?ms)^##\s+{re.escape(heading)}\s*\n(.*?)(?=^##\s|\Z)", text)
    return m.group(1).strip() if m else ""


def scan_mentions(wiki: str) -> dict[str, dict]:
    """Count distinct source citations per entity/concept ID."""
    out: dict[str, dict] = {}
    for cid in list_pages(wiki, "sources"):
        sid = cid.split("/", 1)[1]
        text = read_text(os.path.join(wiki, f"{cid}.md"))
        seen: set[str] = set()
        for sec in ("Data, Mocks & Tools Used", "Entities Mentioned", "Concepts Covered"):
            for ref in _CID_RE.findall(section_text(text, sec)):
                if ref not in seen:
                    seen.add(ref)
                    rec = out.setdefault(ref, {"count": 0, "sources": set()})
                    rec["count"] += 1
                    rec["sources"].add(sid)
    for cid in list_pages(wiki, "relationships"):
        text = read_text(os.path.join(wiki, f"{cid}.md"))
        between = frontmatter_field(text, "between")
        for ref in _CID_RE.findall(between):
            out.setdefault(ref, {"count": 0, "sources": set()})
    return out


def parse_source_notations(wiki: str) -> list[dict]:
    """Extract rows from ## Table of Notations across all wiki/sources/*.md."""
    rows: list[dict] = []
    for cid in list_pages(wiki, "sources"):
        sid = cid.split("/", 1)[1]
        sec = section_text(read_text(os.path.join(wiki, f"{cid}.md")), "Table of Notations")
        if not sec:
            continue
        for line in sec.splitlines():
            s = line.strip()
            if not s.startswith("|"):
                continue
            parts = [p.strip() for p in s.strip("|").split("|")]
            if len(parts) < 3:
                continue
            if parts[0].lower() in ("symbol", "---", ":---") or set(parts[0]) <= {"-", ":"}:
                continue
            rows.append(
                {
                    "source_id": sid,
                    "symbol": parts[0],
                    "meaning": parts[1],
                    "units": parts[2],
                }
            )
    return rows


def relink_candidates(wiki: str) -> int:
    """Upgrade candidate markers in source pages to live relative links when target pages exist."""
    existing = set()
    for kind in ("entities", "concepts"):
        existing.update(list_pages(wiki, kind))
    changed = 0
    cand_pat = re.compile(r"\*\*([^*]+)\*\*\s*\(`((?:entities|concepts)/[a-z0-9-]+)`[^)]*\)")
    for cid in list_pages(wiki, "sources"):
        path = os.path.join(wiki, f"{cid}.md")
        text = read_text(path)

        def _repl(m: re.Match) -> str:
            label, target = m.group(1).strip(), m.group(2).strip()
            if target in existing:
                return f"[{label}](../{target}.md)"
            return m.group(0)

        new_text = cand_pat.sub(_repl, text)
        if new_text != text:
            write_text(path, new_text)
            changed += 1
    return changed


def write_paper_tables_csv(root: str, rows: list[dict]) -> str:
    csv_path = os.path.join(root, TABLES_CSV_REL)
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=TABLE_COLUMNS)
        writer.writeheader()
        for r in rows:
            clean = {}
            for col in TABLE_COLUMNS:
                val = "" if r.get(col) is None else str(r.get(col))
                clean[col] = " ".join(val.splitlines()).strip()
            writer.writerow(clean)
    return csv_path


def load_author_selection_config(path: str) -> dict:
    """Parse author_selection.yaml (selection_files, authors, include_dev_notes, include_pilot, papers, exclude) without PyYAML."""
    cfg: dict = {
        "selection_files": [],
        "authors": [],
        "include_dev_notes": False,
        "include_pilot": False,
        "papers": [],
        "exclude": [],
    }
    if not os.path.exists(path):
        return cfg

    current_list: str | None = None
    for raw in read_text(path).splitlines():
        line = raw.split("#", 1)[0].rstrip()
        if not line.strip():
            continue
        stripped = line.strip()
        if stripped.startswith("- ") and current_list is not None:
            val = stripped[2:].strip().strip('"').strip("'")
            if val:
                cfg[current_list].append(val)
            continue
        if ":" in stripped and not line.startswith((" ", "\t")):
            key, val = stripped.split(":", 1)
            key = key.strip()
            val = val.strip()
            current_list = None
            if key in ("selection_files", "authors", "papers", "exclude"):
                if val.startswith("[") and val.endswith("]"):
                    items = [x.strip().strip('"').strip("'") for x in val[1:-1].split(",")]
                    cfg[key] = [x for x in items if x]
                elif val == "":
                    current_list = key
                else:
                    cfg[key] = [val.strip('"').strip("'")]
            elif key in ("include_dev_notes", "include_pilot"):
                cfg[key] = val.lower() in ("true", "yes", "1")
    return cfg


_SELECTION_TABLE_SID_RE = re.compile(r"^\|\s*`([a-z0-9][a-z0-9-]*)`\s*\|", re.MULTILINE)


def load_selection_file_sids(path: str) -> set[str]:
    """Extract source_ids from a selection Markdown report (e.g. selection_200.md) or JSON manifest."""
    if not os.path.exists(path):
        return set()
    if path.endswith(".json"):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        return {str(item["source_id"]) for item in data if isinstance(item, dict) and item.get("source_id")}
    return set(_SELECTION_TABLE_SID_RE.findall(read_text(path)))


def set_author_selection_flag(md_path: str, enabled: bool) -> bool:
    """Idempotently set or clear `author_selection: true` and `author-selection` tag in a Source page."""
    text = read_text(md_path)
    fm, body = frontmatter_and_body(text)
    if not fm:
        return False

    fm_lines = fm.splitlines()
    new_lines: list[str] = []
    tags_done = False

    for line in fm_lines:
        if line.startswith("author_selection:"):
            continue
        if line.startswith("tags:"):
            raw_val = line.split(":", 1)[1].strip()
            tags_list: list[str] = []
            try:
                parsed = json.loads(raw_val)
                if isinstance(parsed, list):
                    tags_list = [str(x) for x in parsed]
            except Exception:
                if raw_val.startswith("[") and raw_val.endswith("]"):
                    tags_list = [x.strip().strip('"').strip("'") for x in raw_val[1:-1].split(",") if x.strip()]
            if enabled:
                if "author-selection" not in tags_list:
                    tags_list.append("author-selection")
            else:
                tags_list = [t for t in tags_list if t != "author-selection"]
            new_lines.append(f"tags: {json.dumps(tags_list)}")
            if enabled:
                new_lines.append("author_selection: true")
            tags_done = True
        else:
            new_lines.append(line)

    if enabled and not tags_done:
        new_lines.append('tags: ["author-selection"]')
        new_lines.append("author_selection: true")

    updated = "---\n" + "\n".join(new_lines) + "\n---\n\n" + body.lstrip() + "\n"
    if updated == text:
        return False
    write_text(md_path, updated)
    return True


def build_index(wiki: str, min_entity: int = 5, min_concept: int = 8) -> str:
    counts = scan_mentions(wiki)
    lines = [
        "# Astro LLM Wiki Index",
        "",
        f"_Catalog of compiled astrophysics papers, entities, concepts, relationships, and overviews. Promotion thresholds: entities >= {min_entity}, concepts >= {min_concept}._",
        "",
        "## Overviews",
    ]
    ovs = list_pages(wiki, "overviews")
    lines += [f"- [`{cid}`]({cid}.md) — {frontmatter_field(read_text(os.path.join(wiki, f'{cid}.md')), 'description')}" for cid in ovs] or ["_None yet._"]
    lines.append("")

    srcs = list_pages(wiki, "sources")
    preferred: list[str] = []
    for cid in srcs:
        p = os.path.join(wiki, f"{cid}.md")
        txt = read_text(p)
        if frontmatter_field(txt, "author_selection").lower() == "true":
            title = frontmatter_field(txt, "title")
            yr = frontmatter_field(txt, "year")
            bib = frontmatter_field(txt, "bibcode")
            preferred.append(f"- [`{cid}`]({cid}.md) ({yr}, `{bib}`) — {title}")
    if preferred:
        lines.append(f"## Author Selection ({len(preferred)} papers)")
        lines.extend(preferred)
        lines.append("")

    lines.append("## Tables")
    lines.append("- [`tables/paper_tables.csv`](tables/paper_tables.csv) — Unified tidy CSV of extracted paper tables ([schema](tables/SCHEMA.md))")
    lines.append("")

    for kind, label in (("entities", "Entities"), ("concepts", "Concepts")):
        lines.append(f"## {label}")
        pages = list_pages(wiki, kind)
        if pages:
            for cid in pages:
                desc = frontmatter_field(read_text(os.path.join(wiki, f"{cid}.md")), "description")
                lines.append(f"- [`{cid}`]({cid}.md) — {desc}")
        else:
            lines.append("_Pages:_ none yet.")
        cands = sorted(
            c for c, r in counts.items()
            if c.startswith(f"{kind}/") and not page_exists(wiki, c)
        )
        if cands:
            lines.append("")
            lines.append("_Candidates (mentions):_")
            for c in cands:
                lines.append(f"- `{c}` ({counts[c]['count']})")
        lines.append("")

    lines.append("## Relationships")
    rels = list_pages(wiki, "relationships")
    if rels:
        for cid in rels:
            desc = frontmatter_field(read_text(os.path.join(wiki, f"{cid}.md")), "description")
            lines.append(f"- [`{cid}`]({cid}.md) — {desc}")
    else:
        lines.append("_None yet._")
    lines.append("")

    lines.append("## Sources")
    srcs = list_pages(wiki, "sources")
    if srcs:
        for cid in srcs:
            p = os.path.join(wiki, f"{cid}.md")
            txt = read_text(p)
            title = frontmatter_field(txt, "title")
            yr = frontmatter_field(txt, "year")
            bib = frontmatter_field(txt, "bibcode")
            lines.append(f"- [`{cid}`]({cid}.md) ({yr}, `{bib}`) — {title}")
    else:
        lines.append("_None yet._")
    lines.append("")
    return "\n".join(lines)


def write_index(root: str, min_entity: int = 5, min_concept: int = 8) -> None:
    wiki = os.path.join(root, WIKI_DIR)
    write_text(os.path.join(wiki, "index.md"), build_index(wiki, min_entity, min_concept))


def append_log(root: str, entries: list[str], date: str | None = None) -> None:
    wiki = os.path.join(root, WIKI_DIR)
    path = os.path.join(wiki, "log.md")
    date = date or now_iso()[:10]
    body = read_text(path) if os.path.exists(path) else "# Astro LLM Wiki Log\n"
    bullet = "\n".join(f"- {e}" for e in entries)
    heading = f"## {date}"
    if heading in body:
        body = body.replace(heading, f"{heading}\n{bullet}", 1)
    else:
        body = body.rstrip() + f"\n\n{heading}\n{bullet}\n"
    write_text(path, body)


def lint_wiki(root: str) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) across all wiki pages and paper_tables.csv."""
    wiki = os.path.join(root, WIKI_DIR)
    errors: list[str] = []
    warnings: list[str] = []

    all_pages: list[str] = []
    inbound: dict[str, int] = {}
    for kind in PAGE_DIRS:
        for cid in list_pages(wiki, kind):
            all_pages.append(cid)
            inbound[cid] = 0

    for cid in all_pages:
        path = os.path.join(wiki, f"{cid}.md")
        text = read_text(path)
        fm, body = frontmatter_and_body(text)
        if not fm:
            errors.append(f"{cid}: missing YAML frontmatter")
            continue
        first_line = fm.splitlines()[0].strip() if fm.splitlines() else ""
        if not first_line.startswith("type:"):
            errors.append(f"{cid}: frontmatter 'type' must be the first field (got {first_line!r})")
        for req in ("type", "title", "description", "tags", "generated", "sources"):
            if not re.search(rf"^{req}\s*:", fm, re.MULTILINE):
                errors.append(f"{cid}: missing required frontmatter key '{req}'")
        m_at = re.search(r"\bat\s*:\s*(\S+)", fm)
        if not m_at or not _ISO_UTC_RE.match(m_at.group(1).strip().rstrip("}")):
            errors.append(f"{cid}: generated.at must be ISO-8601 UTC timestamp")

        # Check relative Markdown links stay inside wiki/ and resolve
        for m in _REL_LINK_RE.finditer(body):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            rel_to_wiki = os.path.relpath(resolved, wiki)
            if rel_to_wiki.startswith(".."):
                errors.append(f"{cid}: body link leaves wiki/ -> {target}")
                continue
            if not os.path.exists(resolved):
                errors.append(f"{cid}: broken link -> {target}")
                continue
            if rel_to_wiki.endswith(".md"):
                target_cid = rel_to_wiki[:-3].replace(os.sep, "/")
                if target_cid in inbound and target_cid != cid:
                    inbound[target_cid] += 1

        # Footnote check
        used = set(_FOOTNOTE_USE_RE.findall(body))
        defs = set(_FOOTNOTE_DEF_RE.findall(body))
        missing_defs = used - defs
        if missing_defs:
            errors.append(f"{cid}: footnotes used without definition: {sorted(missing_defs)}")
        if not used:
            warnings.append(f"{cid}: no footnote citations found in body")

        if cid.startswith("sources/"):
            not_sec = section_text(text, "Table of Notations")
            if not not_sec:
                errors.append(f"{cid}: missing '## Table of Notations' section")
            elif re.search(r"`\$[^`\n]+\$`", not_sec):
                errors.append(f"{cid}: backtick-wrapped math in Table of Notations (use bare $...$ for Obsidian KaTeX)")

        if cid == "overviews/notation-table" and re.search(r"`\$[^`\n]+\$`", body):
            errors.append(f"{cid}: backtick-wrapped math in notation-table (use bare $...$ for Obsidian KaTeX)")

    # Orphan check (entities, concepts, relationships should have >=1 inbound link)
    for cid in all_pages:
        if cid.startswith(("entities/", "concepts/", "relationships/")) and inbound.get(cid, 0) == 0:
            warnings.append(f"{cid}: orphan page (0 inbound links from other pages)")

    # Validate paper_tables.csv against paper_tables.schema.json
    csv_path = os.path.join(root, TABLES_CSV_REL)
    if not os.path.exists(csv_path):
        errors.append(f"Missing {TABLES_CSV_REL}")
    else:
        source_ids = {cid.split("/", 1)[1] for cid in list_pages(wiki, "sources")}
        with open(csv_path, encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if reader.fieldnames != TABLE_COLUMNS:
                errors.append(f"{TABLES_CSV_REL}: header mismatch {reader.fieldnames!r} != {TABLE_COLUMNS!r}")
            else:
                for idx, row in enumerate(reader, start=2):
                    sid = row.get("source_id", "").strip()
                    if sid not in source_ids:
                        errors.append(f"{TABLES_CSV_REL} line {idx}: unknown source_id {sid!r}")
                    try:
                        yr = int(row.get("year", ""))
                        if not (1900 <= yr <= 2100):
                            errors.append(f"{TABLES_CSV_REL} line {idx}: year out of range {yr}")
                    except ValueError:
                        errors.append(f"{TABLES_CSV_REL} line {idx}: non-integer year {row.get('year')!r}")
                    cat = row.get("table_category", "").strip()
                    if cat not in VALID_TABLE_CATEGORIES:
                        errors.append(f"{TABLES_CSV_REL} line {idx}: invalid table_category {cat!r}")
                    for req_col in ("bibcode", "table_id", "table_title", "row_label", "column_name", "value", "units"):
                        if not row.get(req_col, "").strip():
                            errors.append(f"{TABLES_CSV_REL} line {idx}: empty required field '{req_col}'")

    return (errors, warnings)


# ----------------------------------------------------------------------------- zero-key arXiv fetcher


_ARXIV_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}


def _init_lit_cache_db(db_path: str) -> sqlite3.Connection:
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS papers (
            key       TEXT PRIMARY KEY,
            bibcode   TEXT,
            arxiv_id  TEXT,
            doi       TEXT,
            title     TEXT,
            abstract  TEXT,
            keywords  TEXT,
            authors   TEXT,
            year      INTEGER,
            state     TEXT NOT NULL DEFAULT 'metadata',
            tex_path  TEXT,
            md_path   TEXT,
            pdf_path  TEXT,
            ara_path  TEXT
        )
        """
    )
    conn.commit()
    return conn


def _clean_arxiv_id(raw_id: str) -> str:
    s = raw_id.strip()
    if "/abs/" in s:
        s = s.split("/abs/", 1)[1]
    if s.lower().startswith("arxiv:"):
        s = s.split(":", 1)[1]
    return re.sub(r"v\d+$", "", s)


def fetch_arxiv_papers(
    arxiv_ids: list[str] | None = None,
    *,
    query: str | None = None,
    max_results: int = 10,
    db_path: str | None = None,
    lib_dir: str | None = None,
) -> list[dict]:
    """Fetch arXiv metadata + LaTeX source into mcp-ads-arxiv layout with zero API keys."""
    db_file = db_path or NAKEDSUN_DB
    lib_root = lib_dir or NAKEDSUN_LIB
    os.makedirs(lib_root, exist_ok=True)

    params: dict[str, str] = {"max_results": str(max_results)}
    if arxiv_ids:
        cleaned = [_clean_arxiv_id(i) for i in arxiv_ids if i.strip()]
        params["id_list"] = ",".join(cleaned)
        params["max_results"] = str(len(cleaned))
    elif query:
        params["search_query"] = f"all:{query}"
        params["sortBy"] = "relevance"
    else:
        raise ValueError("Provide either arxiv_ids or query")

    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "astro-wiki/1.0 (mailto:astro-wiki@localhost)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        xml_bytes = resp.read()

    root_el = ET.fromstring(xml_bytes)
    conn = _init_lit_cache_db(db_file)
    fetched: list[dict] = []

    for entry in root_el.findall("atom:entry", _ARXIV_NS):
        id_url = entry.findtext("atom:id", default="", namespaces=_ARXIV_NS)
        arx_id = _clean_arxiv_id(id_url)
        if not arx_id:
            continue
        title = " ".join((entry.findtext("atom:title", default="", namespaces=_ARXIV_NS) or "").split())
        abstract = " ".join((entry.findtext("atom:summary", default="", namespaces=_ARXIV_NS) or "").split())
        published = entry.findtext("atom:published", default="", namespaces=_ARXIV_NS)
        year = int(published[:4]) if len(published) >= 4 and published[:4].isdigit() else 2026
        authors = [
            " ".join((a.findtext("atom:name", default="", namespaces=_ARXIV_NS) or "").split())
            for a in entry.findall("atom:author", _ARXIV_NS)
        ]
        cats = [c.attrib.get("term", "") for c in entry.findall("atom:category", _ARXIV_NS) if c.attrib.get("term")]
        doi = entry.findtext("arxiv:doi", default="", namespaces=_ARXIV_NS) or ""

        paper_dir = os.path.join(lib_root, arx_id)
        fig_dir = os.path.join(paper_dir, "figures")
        os.makedirs(fig_dir, exist_ok=True)
        tex_dest = os.path.join(paper_dir, "source.tex")
        pdf_dest = os.path.join(paper_dir, "original.pdf")

        # Download e-print source tarball or single gzipped .tex
        eprint_url = f"https://arxiv.org/e-print/{arx_id}"
        e_req = urllib.request.Request(eprint_url, headers={"User-Agent": "astro-wiki/1.0"})
        state = "metadata"
        saved_tex = None
        saved_pdf = None
        try:
            with urllib.request.urlopen(e_req, timeout=60) as eresp:
                payload = eresp.read()
            if payload.startswith(b"%PDF"):
                with open(pdf_dest, "wb") as pf:
                    pf.write(payload)
                saved_pdf = pdf_dest
                state = "pdf"
            else:
                try:
                    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:*") as tf:
                        tex_candidates = []
                        for member in tf.getmembers():
                            if not member.isfile():
                                continue
                            base = os.path.basename(member.name)
                            if not base or base.startswith("."):
                                continue
                            raw_f = tf.extractfile(member)
                            if raw_f is None:
                                continue
                            data = raw_f.read()
                            low = base.lower()
                            if low.endswith(".tex"):
                                tex_candidates.append((base, data))
                            elif low.endswith((".png", ".jpg", ".jpeg", ".pdf", ".eps")):
                                with open(os.path.join(fig_dir, base), "wb") as ff:
                                    ff.write(data)
                        if tex_candidates:
                            # Pick main .tex containing \begin{document}, else largest non-author .tex
                            doc_cands = [t for t in tex_candidates if b"\\begin{document}" in t[1]]
                            pool = doc_cands or [t for t in tex_candidates if "author" not in t[0].lower()] or tex_candidates
                            main_name, main_bytes = max(pool, key=lambda t: len(t[1]))
                            with open(tex_dest, "wb") as tf_out:
                                tf_out.write(main_bytes)
                            saved_tex = tex_dest
                            state = "tex"
                except tarfile.TarError:
                    # Single gzipped .tex file
                    try:
                        decompressed = gzip.decompress(payload)
                    except Exception:
                        decompressed = payload
                    with open(tex_dest, "wb") as tf_out:
                        tf_out.write(decompressed)
                    saved_tex = tex_dest
                    state = "tex"
        except Exception as exc:
            print(f"[WARN] e-print fetch failed for {arx_id}: {exc}")

        conn.execute(
            """
            INSERT INTO papers (key, bibcode, arxiv_id, doi, title, abstract, keywords, authors, year, state, tex_path, md_path, pdf_path, ara_path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(key) DO UPDATE SET
                title=excluded.title,
                abstract=excluded.abstract,
                authors=excluded.authors,
                year=excluded.year,
                state=excluded.state,
                tex_path=COALESCE(excluded.tex_path, papers.tex_path),
                pdf_path=COALESCE(excluded.pdf_path, papers.pdf_path)
            """,
            (
                arx_id,
                arx_id,
                arx_id,
                doi,
                title,
                abstract,
                json.dumps(cats),
                json.dumps(authors),
                year,
                state,
                saved_tex,
                None,
                saved_pdf,
                None,
            ),
        )
        conn.commit()
        fetched.append({"arxiv_id": arx_id, "year": year, "state": state, "title": title})

    conn.close()
    return fetched
