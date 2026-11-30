---
type: Source
title: "Brightest cluster galaxies trace weak lensing mass bias and halo triaxiality in the three hundred project"
description: "Metadata corresponds to a 2022 MNRAS paper (2022MNRAS.513.2178H), but the extracted full-tex source text is the MNRAS LaTeX author guide (mnras_guide.tex) detailing mnras.cls usage."
tags: ["documentation", "latex", "mnras-guide", "author-selection"]
author_selection: true
aliases: ["2022MNRAS.513.2178H", "2109.01673"]
bibcode: "2022MNRAS.513.2178H"
arxiv: "2109.01673"
doi: ""
year: 2022
first_author: "Keith T. Smith"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.513.2178H"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.513.2178H"
    title: "Brightest cluster galaxies trace weak lensing mass bias and halo triaxiality in the three hundred project"
    author: "human:smith"
    last_modified: "2022-01-01T00:00:00Z"
---

# Keith T. Smith (2022): Brightest cluster galaxies trace weak lensing mass bias and halo triaxiality in the three hundred project

## Summary
Although the record metadata (`2022MNRAS.513.2178H`, arXiv `2109.01673`) references a study on brightest cluster galaxies, weak lensing mass bias, and halo triaxiality in The Three Hundred project, the provided `full-tex` file in `raw/` is `mnras_guide.tex`, a technical guide for preparing papers for *Monthly Notices of the Royal Astronomical Society* (MNRAS) using the `mnras` LaTeX document class.[^raw]

The text documents how to obtain and install `mnras.cls` from CTAN or a TeX distribution, configure class options (such as `letters`, `onecolumn`, `usenatbib`, `usegraphicx`, `useAMS`, and `usedcolumn`), format title pages, running heads ($\le 45$ characters), author affiliations, abstracts, and permitted keywords.[^raw] It further specifies journal conventions for sectioning, lists (`enumerate` and `description`), numbered equations, astronomical and mathematical symbols, ionisation commands (`\ion{}{}`), figures, tables (including `figure*`, `table*`, `\contcaption{}`, and `landscape`), cross-referencing, and BibTeX bibliography management with `mnras.bst` and `natbib`.[^raw]

## Key Claims & Measurements
- Running heads passed to `\title[]{} ` must be $\le 45$ characters on a single line.[^raw]
- MNRAS requires all displayed equations to be numbered via the `equation` environment rather than unnumbered `\[...\]` or $$...$$ blocks.[^raw]
- Table captions must be placed above tables, whereas figure captions must be placed below figures; `[htbp]` float placement specifiers are intentionally disabled in `mnras.cls`.[^raw]
- Illustrative stellar values in the example tables list the Sun ($1.00\,M_{\sun}$, $1.00\,L_{\sun}$), $\alpha$~Cen~A ($1.10\,M_{\sun}$, $1.52\,L_{\sun}$), $\epsilon$~Eri ($0.82\,M_{\sun}$, $0.34\,L_{\sun}$), $\tau$~Cet ($0.78\,M_{\sun}$, $0.52\,L_{\sun}$), $\delta$~Pav ($0.99\,M_{\sun}$, $1.22\,L_{\sun}$), and $\sigma$~Dra ($0.87\,M_{\sun}$, $0.43\,L_{\sun}$).[^raw]
- No astrophysics measurements regarding brightest cluster galaxies, weak lensing mass bias, or halo triaxiality are present in the extracted `.tex` text.[^raw]

## Key Equations & Formalism
- Illustrative numbered equation demonstrating the `equation` environment:
  $$a^2 = b^2 + c^2$$
  where $a$, $b$, and $c$ are generic algebraic variables used solely to demonstrate equation numbering.[^raw]
- Illustrative inline mathematics example:
  $$1 + 1 = 2$$
  demonstrating $1+1=2$ running-text syntax.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\sun}$ | Solar mass unit in example stellar tables | solar masses |
| $L_{\sun}$ | Solar luminosity unit in example stellar tables | solar luminosities |
| $\upi$ | Upright pi symbol (`\upi` via `useAMS`) | dimensionless |
| $\umu$ | Upright mu symbol (`\umu` via `useAMS`) | dimensionless |
| $\upartial$ | Upright partial derivative (`\upartial` via `useAMS`) | differential operator |
| $\nabla$ | Del operator for gradients and divergence | differential operator |
| $\mathbfss{H}$ | Example matrix in bold sans-serif font (`\mathbfss{}`) | matrix notation |
| $a, b, c$ | Variables in the illustrative `equation` environment | dimensionless |

## Data, Mocks & Tools Used
- **mnras.cls / mnras.bst** (`entities/mnras-cls`, candidate) — LaTeX document class and BibTeX style file documented in the guide.[^raw]
- **natbib** (`entities/natbib`, candidate) — Citation management package enabled via the `usenatbib` option.[^raw]
- **NASA Astrophysics Data System (ADS)** (`entities/nasa-ads`, candidate) — Referenced as a source for BibTeX entries.[^raw]

## Entities Mentioned
- **Monthly Notices of the Royal Astronomical Society (MNRAS)** (`entities/mnras`, candidate) — Target journal for the LaTeX author guide.[^raw]
- **Comprehensive TeX Archive Network (CTAN)** (`entities/ctan`, candidate) — Distribution repository for `mnras.cls` and `natbib`.[^raw]
- **JabRef** (`entities/jabref`, candidate) — Recommended BibTeX reference manager.[^raw]
- No entities from the controlled cosmology/survey vocabulary are mentioned in the extracted text.[^raw]

## Concepts Covered
- No concepts from the controlled astrophysics vocabulary are covered in the extracted `mnras_guide.tex` text.[^raw]

## Limitations & Caveats
- **Source text mismatch:** The extracted `.tex` file in `raw/2022MNRAS.513.2178H` is `mnras_guide.tex` (the MNRAS LaTeX class documentation by Keith T. Smith) rather than the scientific paper on brightest cluster galaxies, weak lensing mass bias, and halo triaxiality in The Three Hundred project indicated by the bibcode and title.[^raw]
- The guide explicitly states it is not a general LaTeX tutorial and does not replace the MNRAS Instructions to Authors.[^raw]

## Key Figures
- `example.eps` — Placeholder example figure included via `\includegraphics[width=\columnwidth]{example}` in Section 8.1.[^raw]
- `example.png` — PNG counterpart of the placeholder example figure in the raw directory.[^raw]

[^raw]: Keith T. Smith (2022). "Brightest cluster galaxies trace weak lensing mass bias and halo triaxiality in the three hundred project." 2022MNRAS.513.2178H.
