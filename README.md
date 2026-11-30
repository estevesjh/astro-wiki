# Astro-Wiki — Astrophysics LLM Wiki (OKF v0.2)

![Astro-Wiki Obsidian demo](demos/demo.gif)
_Live Obsidian vault in action — 5-group Graph View, Master Table of Notations (KaTeX), source paper equations, and concept synthesis (full library: **875 papers** across 10 astrophysics topics)._

An **Open Knowledge Format (OKF v0.2)** astrophysics knowledge base, Master Table of Notations, structured parameter database (`paper_tables.csv`), and Obsidian vault compiled from original LaTeX sources (`raw/`) using [`mcp-ads-arxiv`](https://github.com/estevesjh/mcp-ads-arxiv) and parallel Antigravity CLI (`agy`) workers.

```
NASA ADS / arXiv ──(mcp-ads-arxiv or wiki.py fetch)──▶ raw/ + .lit_cache.db ──(astro-wiki + agy)──▶ wiki/
                     [Stage 1: fetch .tex, figures, metadata]                  [Stage 2: OKF v0.2 + Obsidian Graph + paper_tables.csv]
```

---

## Quick Start (One Command, Zero API Keys Required)

```bash
git clone https://github.com/estevesjh/astro-wiki.git
cd astro-wiki
./install.sh --yes
```

What you get immediately with **zero API keys**:
- **Browse the pre-compiled 875-paper, 10-topic wiki** right away in **Obsidian** (`./install.sh` registers the vault with Graph View, backlinks, and KaTeX enabled) — **1,145 curated pages** (`875` sources, `171` entities, `41` concepts, `46` relationships, `12` overviews including `wiki/overviews/notation-table.md`) and `wiki/tables/paper_tables.csv` (`134,897` rows).
- **10 Covered Astrophysics Topics:** Optical Cluster Selection & Projection, Weak Lensing Mass Calibration, Cluster Cosmology & Abundances, Multiwavelength X-Ray & SZ, Halo Model & Simulations, Galaxy Evolution / BCGs / Intracluster Light, Large-Scale Structure / BAO / Cosmic Shear / 3x2pt, Baryonic Feedback / CMB Lensing / Hydro Simulations, Statistical Inference / Photo-z / ML Methods, and Rubin/LSST & Euclid Instrumentation.
- **Fetch new arXiv papers with zero API keys:** Use either the built-in zero-dependency fetcher (`wiki.py fetch 1807.07072`) or [`mcp-ads-arxiv`](https://github.com/estevesjh/mcp-ads-arxiv) in arXiv-fallback mode. **`ADS_API_TOKEN` is completely optional** (only needed if you later want NASA ADS citation graphs).

---

## Credits & Upstream Reference

This repository builds upon and connects two core projects:

- **[AI-Maker-Space/LLM_Wiki_Lightning_Lesson](https://github.com/AI-Maker-Space/LLM_Wiki_Lightning_Lesson)** — The foundational LLM Wiki methodology, OKF v0.2 bundle architecture (`wiki/SCHEMA.md`, `index.md`, `log.md`, `sources/`, `entities/`, `concepts/`, `relationships/`, `overviews/`), page templates, `check-filenames.sh`, and stateless Markdown-as-source-of-truth pipeline that this project adapts and extends for astrophysics.
- **[estevesjh/mcp-ads-arxiv](https://github.com/estevesjh/mcp-ads-arxiv)** — **Stage 1 raw-source builder & fetcher.** Searches NASA ADS (or falls back to the free arXiv API when `ADS_API_TOKEN` is unset) and downloads original arXiv LaTeX (`source.tex`), figures, and docling `paper.md` fallbacks into `library/<bibcode>/` + `.lit_cache.db`, preserving exact equations (`$w_0$`, `$\Delta\Sigma$`) and LaTeX tables without PDF OCR garbling.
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
5. **Native Antigravity (`agy`) Parallel Pipeline & Stratified Selection:** `start-agy.sh` and `LLM_PROVIDER=agy` run 10 concurrent Hydrogen workers (`wiki.py fetch`, `select`, `ingest`, `synthesize`, `relink`, `index`, `lint`, `query`) with budgeted evidence synthesis for large hub pages.
6. **Obsidian Vault & Graph View:** Pre-configured `.obsidian/` (`graph`, `backlink`, `outgoing-link`, `useMarkdownLinks: true`, and 5 color-coded node groups for Overviews, Concepts, Entities, Relationships, and Sources).

---

## Repository Layout

```
.
├── AGENTS.md                  # Agent instructions (reads SKILL.md + wiki/SCHEMA.md)
├── README.md
├── LICENSE                    # MIT
├── install.sh                 # One-command zero-API-key installer
├── .env.example               # Local DB/library/notes path configuration
├── start-agy.sh               # Launch Antigravity CLI (agy) inside this wiki
├── check-filenames.sh         # Windows/git-safe filename validator
├── author_selection.yaml      # Rules for flagging preferred papers in Graph View
├── selection_875.md           # Full 875-paper, 10-topic corpus breakdown
├── .obsidian/                 # Obsidian Graph View & Markdown link settings
├── .agents/skills/llm-wiki/   # Skill definition, templates, and wiki.py CLI
├── raw -> ...                 # (gitignored) Read-only symlink to library/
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

## Usage

### Option 1: Built-In Zero-Key arXiv Fetcher (Fastest, Zero Dependencies)

```bash
# Fetch specific papers by arXiv ID into raw/ + .lit_cache.db
python3 .agents/skills/llm-wiki/scripts/wiki.py fetch 1807.07072 2605.02723

# Or search arXiv by topic
python3 .agents/skills/llm-wiki/scripts/wiki.py fetch --query "galaxy cluster weak lensing selection bias" --max 5
```

### Option 2: Full `mcp-ads-arxiv` Integration (Optional ADS Token)

`./install.sh` installs [`estevesjh/mcp-ads-arxiv`](https://github.com/estevesjh/mcp-ads-arxiv) via Homebrew (`brew tap estevesjh/mcp && brew install mcp-ads-arxiv`) or `pip`. Without `ADS_API_TOKEN`, it still runs in free arXiv-discovery mode; set `ADS_API_TOKEN` in `.env` only if you want NASA ADS search & citation graphs. If you already have an existing `mcp-ads-arxiv` library, set `LIT_CACHE_DIR=/path/to/mcp-ads-arxiv` in `.env` and symlink `raw` to its `library/` directory.

### Compile & Query with `agy`

```bash
# Interactive Antigravity session
./start-agy.sh

# Build manifest, ingest & synthesize with 10 Hydrogen workers
python3 .agents/skills/llm-wiki/scripts/wiki.py manifest --all
python3 .agents/skills/llm-wiki/scripts/wiki.py ingest --workers 10 --model gemini-4-hydrogen-medium
python3 .agents/skills/llm-wiki/scripts/wiki.py synthesize --workers 10 --model gemini-4-hydrogen-high --min-entity-mentions 4 --min-concept-mentions 5
python3 .agents/skills/llm-wiki/scripts/wiki.py relink
python3 .agents/skills/llm-wiki/scripts/wiki.py index --min-entity-mentions 4 --min-concept-mentions 5
python3 .agents/skills/llm-wiki/scripts/wiki.py lint

# Ask the wiki a cited question
python3 .agents/skills/llm-wiki/scripts/wiki.py query "How do projection effects bias cluster weak lensing?"
```

### Highlighting Preferred Papers (`author-selection`)

With 875+ papers, your core papers stay visible in Emerald Green (`author_selection: true` + `#author-selection` tag, indexed under `## Author Selection` in `wiki/index.md`):

```bash
# Edit author_selection.yaml (authors, include_dev_notes, include_pilot, papers, exclude) and sync:
python3 .agents/skills/llm-wiki/scripts/wiki.py flag --sync

# Quick CLI flagging & listing:
python3 .agents/skills/llm-wiki/scripts/wiki.py flag --list
python3 .agents/skills/llm-wiki/scripts/wiki.py flag --add costanzi-2026 wu-2022
python3 .agents/skills/llm-wiki/scripts/wiki.py flag --authors Esteves Rozo
```

Useful **Obsidian Graph View** Search filter queries:
- Preferred papers only: `tag:#author-selection`
- Preferred papers + concepts, entities, and overviews: `tag:#author-selection OR path:wiki/concepts/ OR path:wiki/entities/ OR path:wiki/overviews/`
