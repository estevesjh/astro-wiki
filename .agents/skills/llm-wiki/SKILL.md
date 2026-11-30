---
name: llm-wiki
description: Build and maintain the Astro LLM Wiki — a Karpathy-style Open Knowledge Format (OKF v0.2) astrophysics knowledge base and Obsidian vault compiled from a raw library built with estevesjh/mcp-ads-arxiv (`https://github.com/estevesjh/mcp-ads-arxiv`) and optional `$DEV_NOTES_PAPERS`, powered by `agy` (Gemini 4 Hydrogen). Includes a Master Table of Notations and schema-validated `wiki/tables/paper_tables.csv`.
compatibility: Python 3.10+, Antigravity CLI (`agy`) on PATH.
---

# Astro LLM Wiki

**`wiki/` is an OKF v0.2 astrophysics knowledge base and Obsidian vault.** Each file under `wiki/sources/`, `wiki/entities/`, `wiki/concepts/`, `wiki/relationships/`, and `wiki/overviews/` is one concept or summary page with YAML frontmatter (`type` first), relative Markdown links inside `wiki/`, and `[^source-id]` citations.

## Rules

1. **Read `wiki/SCHEMA.md` and `wiki/tables/SCHEMA.md` first.**
2. **`raw/` is strictly immutable.** Never modify `raw/` or `$DEV_NOTES_PAPERS`.
3. **Run workflows through `wiki.py`:**

| Task | Command |
|---|---|
| Build paper manifest (`--pilot` or `--all`) | `python3 .agents/skills/llm-wiki/scripts/wiki.py manifest --pilot` |
| Parallel ingest into `wiki/sources/` & `paper_tables.csv` | `python3 .agents/skills/llm-wiki/scripts/wiki.py ingest --pilot --workers 10` |
| Parallel synthesis (`entities`, `concepts`, `relationships`, `overviews`, `notation-table.md`) | `python3 .agents/skills/llm-wiki/scripts/wiki.py synthesize --workers 10` |
| Upgrade promoted `(candidate)` links in `sources/` | `python3 .agents/skills/llm-wiki/scripts/wiki.py relink` |
| Regenerate `wiki/index.md` & append `wiki/log.md` | `python3 .agents/skills/llm-wiki/scripts/wiki.py index` |
| Validate OKF v0.2 + links + CSV schema | `python3 .agents/skills/llm-wiki/scripts/wiki.py lint` |
| Ask a cited question | `python3 .agents/skills/llm-wiki/scripts/wiki.py query "<question>"` |
