# Structured Paper Tables Schema (`paper_tables.csv`)

This document governs `wiki/tables/paper_tables.csv` (with machine-readable validation in `wiki/tables/paper_tables.schema.json`). Every quantitative table extracted from `raw/` papers is normalized into a tidy, long-format relational CSV so downstream scripts, DuckDB/pandas notebooks, and agents can query cosmological constraints, scaling relations, and simulation/survey parameters uniformly across the entire library.

## Columns (13 required headers, exact order)

| # | Column | Type | Required | Description & Formatting Rules |
|---|---|---|---|---|
| 1 | `source_id` | `string` | Yes | Must match an existing `wiki/sources/<source_id>.md` slug (e.g., `costanzi-2021`). |
| 2 | `bibcode` | `string` | Yes | ADS bibcode of the paper (e.g., `2021PhRvD.103d3522C`). |
| 3 | `year` | `integer` | Yes | Four-digit publication year (`1900`–`2100`). |
| 4 | `table_id` | `string` | Yes | Paper table identifier (e.g., `Table 1`, `Table 2`, `Table A1`). |
| 5 | `table_title` | `string` | Yes | Concise single-line table caption or title (no raw newlines). |
| 6 | `table_category` | `enum` | Yes | One of: `cosmology_constraints`, `scaling_relation`, `sample_summary`, `systematic_budget`, `simulation_specs`, `survey_specs`, `model_parameters`, `comparison`, `other`. |
| 7 | `row_label` | `string` | Yes | Dataset, redshift/richness bin, model variant, or row key (e.g., `DES Y1 + SPT-SZ`, `0.20 < z < 0.35`). |
| 8 | `column_name` | `string` | Yes | Parameter or column header (e.g., `Omega_m`, `sigma_8`, `S_8`, `alpha`, `sigma_intr`). |
| 9 | `value` | `string` | Yes | Central value, limit, or categorical value as plain text (e.g., `0.291`, `< 0.05`, `1024^3`). Never leave empty. |
| 10 | `err_plus` | `string` | No | Positive uncertainty magnitude without `+` sign (e.g., `0.025`). Empty string if symmetric N/A or upper limit. |
| 11 | `err_minus` | `string` | No | Negative uncertainty magnitude without `-` sign (e.g., `0.023`; equals `err_plus` for symmetric `±` errors). Empty string if N/A. |
| 12 | `units` | `string` | Yes | Physical units (e.g., `M_sun / h`, `Mpc / h`, `deg^2`, `percent`, `km/s`, `dimensionless`, `text`). |
| 13 | `notes` | `string` | No | Confidence level (e.g., `68% CL`), prior, pivot scale, or selection cut. |

## Extraction Guidelines

1. **Tidy normalization:** One `(row_label, column_name)` cell per CSV row. Split `0.781^{+0.024}_{-0.028}` into `value="0.781"`, `err_plus="0.024"`, `err_minus="0.028"`. Split symmetric `0.291 ± 0.022` into `value="0.291"`, `err_plus="0.022"`, `err_minus="0.022"`.
2. **No LaTeX noise in values:** Strip `$`, `\pm`, `\mathrm{}`, and footnotes from numeric fields (`value`, `err_plus`, `err_minus`); preserve plain ASCII symbols like `<`, `>`, `~`.
3. **Catalog / long-list cap:** For papers with 50+ individual cluster rows (e.g., cluster catalogs), extract summary/aggregate rows or up to 20 representative rows per table and note truncation in `notes`.
4. **Validation:** `python3 .agents/skills/llm-wiki/scripts/wiki.py lint` validates every row of `wiki/tables/paper_tables.csv` against `wiki/tables/paper_tables.schema.json` and verifies `source_id` integrity against `wiki/sources/`.
