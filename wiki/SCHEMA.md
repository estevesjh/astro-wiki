# Astro LLM Wiki Schema (OKF v0.2)

_Conventions governing this Astrophysics LLM Wiki. The pipeline injects this file into every LLM prompt, and agents must read it before any wiki operation._

## Purpose and Scope

This wiki compiles **external astrophysics and cosmology literature** from an immutable [`mcp-ads-arxiv`](https://github.com/estevesjh/mcp-ads-arxiv) library (`raw/`)—enriched where available with existing curated summaries in `$DEV_NOTES_PAPERS`—into a browsable, citation-grounded Open Knowledge Format (**OKF v0.2**) Markdown bundle and Obsidian vault.

## Architecture

Karpathy's split between untouched sources and compiled knowledge, paired with `mcp-ads-arxiv` for Stage-1 LaTeX extraction:

1. **Raw sources (`raw/`)**: Populated by [`estevesjh/mcp-ads-arxiv`](https://github.com/estevesjh/mcp-ads-arxiv) (`$NAKEDSUN_LIB` + `$NAKEDSUN_DB`, preserving original arXiv `source.tex`, figures, and docling `paper.md`). Immutable. Agents read from `raw/` (and `$NAKEDSUN_DB` / `$DEV_NOTES_PAPERS`) and **never** edit, rename, or delete anything inside them.
2. **Compiled wiki (`wiki/`)**: LLM-compiled Markdown organized by OKF type, plus schema-validated structured table exports in `wiki/tables/`.
3. **This schema**: Governs structure, naming, promotion thresholds, notations, and workflows.

## Page Types

| `type` | Folder | Holds | Required Body Sections |
|---|---|---|---|
| `Source` | `sources` | One compiled summary per paper | Summary, Key Claims & Measurements, Key Equations & Formalism, Table of Notations, Data, Mocks & Tools Used, Entities Mentioned, Concepts Covered, Limitations & Caveats, Key Figures |
| `Entity` | `entities` | Surveys, telescopes, simulations, codes, catalogs, collaborations (`subtype` = first tag) | Overview, Key Facts, Relevance, Related, Source History |
| `Concept` | `concepts` | Physical effects, observables, methods, scaling relations, systematics, models (`subtype` = first tag) | Definition, Mathematical Formulation, How It Works, Key Points, Measurement & Model Evolution, Applications, Related Concepts, Source History |
| `Relationship` | `relationships` | Explicit scientific claims relating two entities or concepts | Summary, Key Differences (if `compares`), Evidence, Tradeoffs / Physical Mechanism, Related, Source History |
| `Overview` | `overviews` | High-level syntheses, subfield MOCs, and `notation-table.md` | Big Picture, Key Concepts, Key Entities, Relationships, Open Questions and Contradictions (or grouped domains for `notation-table.md`) |

**OKF rules:**
- One concept per file. The **concept ID** is its path inside `wiki/` without `.md` (e.g., `sources/costanzi-2019a`, `concepts/optical-selection-bias`, `entities/des-y3`).
- `index.md`, `log.md`, `SCHEMA.md`, and `tables/SCHEMA.md` are reserved structural files and never concept pages.
- **No individual author entity pages:** Keep authors in YAML `first_author` / `tags` / `sources` rather than creating `entities/` nodes for co-authors, so the Obsidian Graph View clusters around science concepts, surveys, simulations, and codes.

## Frontmatter (OKF v0.2 §4–§5)

Every wiki page begins with YAML frontmatter, with `type` **always first**:

```yaml
---
type: Source | Entity | Concept | Relationship | Overview
title: "<Display Title>"
description: "<One-sentence summary.>"
tags: ["<subtype-or-domain>", "<topic-tag>"]
generated: { by: "llm-wiki-agy/<model>", at: 2026-11-30T00:00:00Z }
sources:
  - id: "<source-slug>"
    resource: "../sources/<source-slug>.md"
    title: "<Source title>"
    author: "human:<author-slug>"
    last_modified: 2026-11-30T00:00:00Z
---
```

### Source-Specific Frontmatter
`Source` pages add:
- `aliases: ["<CamelCaseKey>", "<bibcode>", "<arxiv_id>"]`
- `bibcode`, `arxiv`, `doi`, `year`, `first_author`, `journal`
- `data_tier`: `full-tex` | `full-md` | `notes-seeded` | `passages-only`
- `resource`: canonical ADS URL (`https://ui.adsabs.harvard.edu/abs/<bibcode>`)
- Single `sources` entry (`id: "raw"`, `resource: "../../raw/<bibcode>"`).

### Entity Subtypes (First Tag)
`survey | telescope | simulation | code | catalog | collaboration`

### Concept Subtypes (First Tag)
`physical-effect | observable | method | scaling-relation | systematic | model`

### Relationship-Specific Frontmatter
`Relationship` pages add:
- `relation`: `compares | tensions-with | calibrates | biases | extends | supersedes | validates-on | cross-correlates`
- `between`: `["<id-a>", "<id-b>"]`

### Datetimes & Actors
- Every timestamp is ISO 8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`). Plain dates are not used in frontmatter timestamps.
- `generated.by` uses `<producer>/<model>` (e.g., `llm-wiki-agy/gemini-4-hydrogen-medium`).
- `sources[].author` uses `human:<first-author-slug>`.

## Naming & Slugs

- **All slugs:** lowercase, ASCII, hyphen-separated (`kebab-case`). Never put dates in `wiki/` filenames.
- **Source slugs:** `<first-author-surname>-<year>` (e.g., `costanzi-2019a`, `tinker-2008`, `des-collab-2020`). Disambiguate collisions chronologically with `a`, `b`, `c`.
- **Relationships:** `<a-slug>-vs-<b-slug>` for `compares`, `<a-slug>-<relation>-<b-slug>` otherwise.

## Links, Citations, and Tables

- **Links between pages:** Standard relative Markdown links inside `wiki/` (`[Optical Selection Bias](../concepts/optical-selection-bias.md)`). Never link outside `wiki/` in body links (raw directories are referenced via `sources[].resource` or `Key Figures` code/file references).
- **Citations:** Every factual or numerical claim ends with a footnote marker `[^<source-id>]` (`[^raw]` on `Source` pages), with matching `[^<source-id>]: ...` definitions at the bottom of the page.
- **Superseding facts:** When a newer paper revises a constraint or model parameter, keep both facts (newest first) and mark the older value *superseded by* the newer source.
- **Table of Notations:** Every `Source` page includes a `## Table of Notations` Markdown table (`| Symbol | Meaning | Units / Convention |`) covering key mathematical symbols used in that paper. These are compiled into `wiki/overviews/notation-table.md`.
- **Paper Tables CSV:** Quantitative tables extracted from papers are stored in `wiki/tables/paper_tables.csv`, strictly validated against `wiki/tables/SCHEMA.md` and `wiki/tables/paper_tables.schema.json`.

## Promotion Thresholds

- **Full corpus (~876–909 papers):** Create an `Entity` page at **≥ 5** source mentions and a `Concept` page at **≥ 8** source mentions. Below threshold, entities/concepts remain **candidates** listed in `wiki/index.md` (`**Name** (\`concepts/<slug>\`, candidate)`).
- **Pilot corpus (20 papers):** Use `--min-entity-mentions 2` and `--min-concept-mentions 3` so cross-paper structure is exercised and inspectable in Obsidian.
- **Update over create:** When an entity or concept page already exists, update it rather than creating duplicates.

## Log & Index

- `wiki/index.md` is deterministically regenerated by scanning `wiki/`.
- `wiki/log.md` records operations newest-first under `## YYYY-MM-DD` headings (`- **Ingest**: ...`, `- **Synthesize**: ...`, `- **Lint**: ...`, `- **Query**: ...`).
