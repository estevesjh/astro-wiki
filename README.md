# Astro-Wiki — Astrophysics LLM Wiki (OKF v0.2)

An **Open Knowledge Format (OKF v0.2)** astrophysics knowledge base, Master Table of Notations, structured parameter database (`paper_tables.csv`), and Obsidian vault compiled from a local LaTeX/PDF/figure astrophysics paper library (`raw/`) using parallel Antigravity CLI (`agy`) workers.

---

## Credits & Upstream Reference

This repository builds directly upon and adapts:

- **[AI-Maker-Space/LLM_Wiki_Lightning_Lesson](https://github.com/AI-Maker-Space/LLM_Wiki_Lightning_Lesson)** — The foundational LLM Wiki methodology, OKF v0.2 bundle architecture (`wiki/SCHEMA.md`, `index.md`, `log.md`, `sources/`, `entities/`, `concepts/`, `relationships/`, `overviews/`), page templates, `check-filenames.sh`, and stateless Markdown-as-source-of-truth pipeline that this project adapts and extends for astrophysics.
- **[Andrej Karpathy's LLM Wiki note](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** — The core separation between immutable `raw/` sources and LLM-compiled `wiki/` knowledge.
- **[Open Knowledge Format (OKF v0.2)](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)** — Portable YAML frontmatter, actor provenance, and citation conventions.

---

## Astrophysics Modifications (`astro-wiki` vs. Upstream)

1. **Citation-key slugs & ADS/arXiv metadata:** `sources/<first-author-year>.md` with `bibcode`, `arxiv`, `doi`, `year`, `journal`, `aliases`, and `data_tier` (`full-tex`, `full-md`, `notes-seeded`), plus optional enrichment from existing personal Markdown paper notes (`$DEV_NOTES_PAPERS`).
2. **Astrophysics Entity & Concept taxonomy:**
   - `entities/` subtypes: `survey | telescope | simulation | code | catalog | collaboration` (individual co-authors stay in frontmatter/tags rather than cluttering the Obsidian Graph View).
   - `concepts/` subtypes: `physical-effect | observable | method | scaling-relation | systematic | model` with `Mathematical Formulation` and chronological `Measurement & Model Evolution`.
   - `relationships/` relations: `compares | tensions-with | calibrates | biases | extends | supersedes | validates-on | cross-correlates`.
3. **Per-Paper & Master Table of Notations:** Every `Source` page includes a `## Table of Notations`, compiled across the corpus into `wiki/overviews/notation-table.md` with cross-paper convention splits (e.g., $\lambda^{\rm ob}$ vs. $\lambda_{\rm obs}$, $M_{200\mathrm{m}}$ vs. $M_{500c}$, $h$-scaling). Math is written as bare `$...$` (never backtick-wrapped) for native Obsidian KaTeX rendering.
4. **Schema-Validated `wiki/tables/paper_tables.csv`:** A hybrid deterministic LaTeX/Markdown table parser (`\begin{table}`, `\begin{deluxetable}`, standalone `\begin{tabular}`, splitting `a \pm b` and `a^{+b}_{-c}`) paired with a lightweight `gemini-4-hydrogen-low` metadata classifier produces a tidy 13-column CSV validated against `wiki/tables/paper_tables.schema.json` (see `wiki/tables/SCHEMA.md`).
5. **Native Antigravity (`agy`) Parallel Pipeline & Stratified Selection:** `start-agy.sh` and `LLM_PROVIDER=agy` run 10 concurrent Hydrogen workers (`wiki.py select`, `ingest`, `synthesize`, `relink`, `index`, `lint`, `query`) with budgeted evidence synthesis for large hub pages.
6. **Obsidian Vault & Graph View:** Pre-configured `.obsidian/` (`graph`, `backlink`, `outgoing-link`, `useMarkdownLinks: true`, and 5 color-coded node groups for Overviews, Concepts, Entities, Relationships, and Sources).

---

## Repository Layout

```
.
├── AGENTS.md                  # Agent instructions (reads SKILL.md + wiki/SCHEMA.md)
├── README.md
├── LICENSE                    # MIT
├── .env.example               # Local DB/library/notes path configuration
├── start-agy.sh               # Launch Antigravity CLI (agy) inside this wiki
├── check-filenames.sh         # Windows/git-safe filename validator
├── selection_200.md           # Stratified 200-paper corpus breakdown
├── .obsidian/                 # Obsidian Graph View & Markdown link settings
├── .agents/skills/llm-wiki/   # Skill definition, templates, and wiki.py CLI
├── raw -> ...                 # (gitignored) Read-only symlink to local paper library
└── wiki/                      # Compiled OKF v0.2 knowledge base
    ├── SCHEMA.md
    ├── index.md
    ├── log.md
    ├── sources/
    ├── entities/
    ├── concepts/
    ├── relationships/
    ├── overviews/             # Library + subfield overviews & notation-table.md
    └── tables/                # SCHEMA.md, paper_tables.schema.json, paper_tables.csv
```

---

## Setup & Usage

```bash
# 1. Configure local paths (optional if using defaults)
cp .env.example .env
ln -s /path/to/mcp-ads-arxiv/library raw

# 2. Interactive Antigravity session
./start-agy.sh

# 3. Select a stratified 200-paper subset, ingest & synthesize with 10 Hydrogen workers
python3 .agents/skills/llm-wiki/scripts/wiki.py select --n 200 --out .build_cache/manifest_200.json --report selection_200.md
python3 .agents/skills/llm-wiki/scripts/wiki.py ingest --manifest .build_cache/manifest_200.json --workers 10 --model gemini-4-hydrogen-medium
python3 .agents/skills/llm-wiki/scripts/wiki.py synthesize --workers 10 --model gemini-4-hydrogen-high --min-entity-mentions 4 --min-concept-mentions 5
python3 .agents/skills/llm-wiki/scripts/wiki.py relink
python3 .agents/skills/llm-wiki/scripts/wiki.py index --min-entity-mentions 4 --min-concept-mentions 5
python3 .agents/skills/llm-wiki/scripts/wiki.py lint

# 4. Ask the wiki a cited question
python3 .agents/skills/llm-wiki/scripts/wiki.py query "How do projection effects bias cluster weak lensing?"
```
