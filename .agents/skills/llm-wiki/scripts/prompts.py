"""Prompts for the Astro LLM Wiki pipeline (`agy` Hydrogen workers)."""

from __future__ import annotations

ASTRO_VOCABULARY = """Canonical Entity IDs (use these exact slugs whenever applicable; never create author entities):
  entities/des            Dark Energy Survey (DES)
  entities/des-y1         DES Year 1
  entities/des-y3         DES Year 3
  entities/sdss           Sloan Digital Sky Survey (SDSS)
  entities/boss           BOSS / eBOSS
  entities/2df            2dF Galaxy Redshift Survey
  entities/desi           Dark Energy Spectroscopic Instrument (DESI)
  entities/euclid         Euclid Mission
  entities/rubin-lsst     Vera C. Rubin Observatory / LSST
  entities/lsstcam        LSST Camera (LSSTCam)
  entities/lsst-desc      LSST Dark Energy Science Collaboration (DESC)
  entities/hsc            Hyper Suprime-Cam (HSC)
  entities/kids           Kilo-Degree Survey (KiDS)
  entities/spt-sz         South Pole Telescope (SPT-SZ)
  entities/sptpol         SPTpol
  entities/act            Atacama Cosmology Telescope (ACT)
  entities/erosita        SRG/eROSITA (eRASS1)
  entities/rosat          ROSAT
  entities/chandra        Chandra X-ray Observatory
  entities/xmm-newton     XMM-Newton
  entities/hst            Hubble Space Telescope (HST)
  entities/planck         Planck Collaboration / CMB
  entities/redmapper      redMaPPer cluster finder
  entities/erompper       eROMaPPer
  entities/buzzard        Buzzard mock galaxy catalogs
  entities/cardinal       Cardinal mock galaxy catalogs
  entities/aardvark       Aardvark simulations
  entities/illustristng   IllustrisTNG simulations
  entities/eagle          EAGLE simulations
  entities/flamingo       FLAMINGO simulations
  entities/bahamas        BAHAMAS simulations
  entities/magneticum     Magneticum simulations
  entities/millennium     Millennium / Millennium-XXL simulations
  entities/dark-emulator  Dark Emulator
  entities/ccl            Core Cosmology Library (CCL)
  entities/camb           CAMB Boltzmann solver
  entities/emcee          emcee MCMC sampler
  entities/multinest      MultiNest nested sampler
  entities/detf           Dark Energy Task Force (DETF)

Canonical Concept IDs (use these exact slugs whenever applicable):
  concepts/cluster-cosmology             Cosmology from galaxy cluster counts and mass calibration
  concepts/cluster-richness              Optical richness estimator (lambda)
  concepts/weak-lensing-deltasigma       Stacked cluster weak lensing excess surface mass density (DeltaSigma)
  concepts/optical-selection-bias        Optical cluster selection bias (b_sel / DeltaSigma boost)
  concepts/projection-effects            Line-of-sight projection effects (uncorrelated + correlated LSS)
  concepts/miscentering                  Cluster miscentering offset P(R_mis) and f_cen
  concepts/mass-richness-relation        Mass-observable / richness-mass scaling relation P(lambda|M,z)
  concepts/halo-mass-function            Halo mass function dn/dM
  concepts/nfw-profile                   Navarro-Frenk-White (NFW) density profile
  concepts/splashback-radius             Splashback radius R_sp / physical halo boundary
  concepts/percolation                   Cluster finder percolation / masking and blending
  concepts/halo-model                    1-halo + 2-halo + halo-matter correlation model
  concepts/multiwavelength-calibration   Joint optical + SZ / X-ray mass calibration
  concepts/hydrostatic-mass-bias         X-ray / SZ hydrostatic equilibrium mass bias (1 - b)
  concepts/s8-tension                    S_8 / sigma_8 cosmological tension across probes
  concepts/assembly-bias                 Halo assembly bias
  concepts/galaxy-quenching              Environmental and satellite galaxy quenching in groups/clusters
  concepts/brightest-cluster-galaxy      Brightest Cluster Galaxies (BCGs) and central assembly
  concepts/intracluster-light            Intracluster light (ICL) and diffuse stellar component
  concepts/ram-pressure-stripping        Ram-pressure stripping of cluster galaxies
  concepts/morphology-density-relation   Galaxy morphology-density relation in clusters
  concepts/stellar-mass-function         Galaxy stellar mass function and luminosity function
  concepts/baryon-acoustic-oscillations  Baryon Acoustic Oscillations (BAO) standard ruler
  concepts/cosmic-shear                  Cosmic shear 2-point correlation and power spectra
  concepts/intrinsic-alignments          Intrinsic galaxy alignments in weak lensing
  concepts/redshift-space-distortions    Redshift-space distortions (RSD) and growth rate
  concepts/baryonic-feedback             AGN/supernova baryonic feedback on matter power & profiles
  concepts/cmb-lensing                   CMB gravitational lensing and cluster CMB-lensing mass
  concepts/dark-energy                   Dark energy equation of state (w0, wa) & cosmic acceleration
  concepts/photometric-redshifts         Photometric redshift estimation and calibration
  concepts/bayesian-inference            Bayesian hierarchical modeling, MCMC, and SBI
  concepts/covariance-estimation         Covariance estimation, Hartlap correction, and Fisher forecasts
  concepts/psf-and-sensor-effects        PSF, brighter-fatter effect, and focal-plane sensor systematics"""


def system_prompt(schema: str, templates: str) -> str:
    return f"""You compile an Astrophysics LLM Wiki in Open Knowledge Format (OKF v0.2).

<schema>
{schema}
</schema>

<templates>
{templates}
</templates>

<controlled_vocabulary>
{ASTRO_VOCABULARY}
</controlled_vocabulary>

Strict rules:
- Use ONLY the provided paper text, tables, figure filenames, and optional curated note. Never invent measurements, bibcodes, equations, or figure filenames.
- Write ONE complete Markdown document starting with `---` YAML frontmatter (`type:` MUST be first) and ending after the footnote definitions. No outer ```markdown fences, no preamble or postscript.
- Preserve the exact `generated:` and `sources:` YAML blocks provided in the user prompt verbatim.
- Every factual/numerical claim must end with a `[^<source-id>]` footnote (`[^raw]` on Source pages) and have a matching `[^<source-id>]: ...` definition at the bottom.
- Never put relative links that escape `wiki/` (never link to `../../raw/...` in the body; mention figure filenames in backticks under `## Key Figures`).
- For Entities/Concepts that do not yet exist as pages, format them as `**Display Name** (`entities/<slug>`, candidate)` or `**Display Name** (`concepts/<slug>`, candidate)`. When referencing an ID from `<controlled_vocabulary>` or `<existing_pages>`, write `**Display Name** (`entities/<slug>`, candidate)` unless it is listed in `<existing_pages>`, in which case write `[Display Name](../entities/<slug>.md)`."""


SOURCE_PROMPT = """Compile a complete OKF v0.2 `Source` page for this paper.

Required frontmatter (copy `generated:` and `sources:` verbatim; fill `description` and `tags` accurately):
---
type: Source
title: "{title}"
description: "<One crisp sentence summarizing the paper's main scientific contribution.>"
tags: ["<domain>", "<topic-1>", "<topic-2>"]
aliases: {aliases_json}
bibcode: "{bibcode}"
arxiv: "{arxiv}"
doi: "{doi}"
year: {year}
first_author: "{first_author}"
journal: "{journal}"
data_tier: "{data_tier}"
generated: {generated}
resource: "https://ui.adsabs.harvard.edu/abs/{bibcode}"
sources:
  - id: "raw"
    resource: "{raw_resource}"
    title: "{title}"
    author: "human:{first_author_slug}"
    last_modified: "{year}-01-01T00:00:00Z"
---

Required body sections (in this order):
1. `# {display_heading}`
2. `## Summary` (2-3 crisp paragraphs; cite claims with `[^raw]`)
3. `## Key Claims & Measurements` (bullet list with exact numerical results, uncertainties, and `[^raw]`)
4. `## Key Equations & Formalism` (2-5 key LaTeX equations `$$...$$` directly from the paper with concise variable notes; `[^raw]`)
5. `## Table of Notations` (Markdown table `| Symbol | Meaning | Units / Convention |` listing 6-14 core symbols used in this paper; write inline math directly with `$...$` and NEVER wrap `$...$` in backticks, e.g. `$\\lambda$`, `$\\Delta\\Sigma(R)$`, `$b_{{\\rm sel}}$`, so Obsidian renders KaTeX properly)
6. `## Data, Mocks & Tools Used` (bullets linking/referencing Entity IDs)
7. `## Entities Mentioned` (bullets using canonical `entities/<slug>` IDs from the controlled vocabulary — NO individual author entities)
8. `## Concepts Covered` (bullets using canonical `concepts/<slug>` IDs from the controlled vocabulary)
9. `## Limitations & Caveats` (bullets; `[^raw]`)
10. `## Key Figures` (bullets citing actual filenames from `<available_figures>` below; if none, write `- None extracted in raw directory.`)
11. Footnote definition `[^raw]: {first_author} ({year}). "{title}." {bibcode}.`

<existing_pages>
{existing_pages}
</existing_pages>

<available_figures>
{figures_list}
</available_figures>

<curated_note_context>
{note_text}
</curated_note_context>

<paper_text>
{body_text}
</paper_text>"""


TABLE_META_PROMPT = """Classify and annotate the parsed scientific tables from paper `{source_id}` ({bibcode}, {year}).

Return ONLY a valid JSON array `[...]` with one object per table index shown below (no markdown fences, no commentary).

Each object MUST have these exact keys:
- "index": integer matching `[index]` below
- "table_id": string (e.g. "Table 1", "Table A1")
- "table_title": string (concise single-line descriptive title from caption)
- "table_category": one of ["cosmology_constraints", "scaling_relation", "sample_summary", "systematic_budget", "simulation_specs", "survey_specs", "model_parameters", "comparison", "other"]
- "column_units": object mapping each header string to its physical unit string (e.g. "dimensionless", "M_sun / h", "Mpc / h", "deg^2", "percent", "keV", "erg/s", "text")
- "notes": string (brief qualifier such as "68% CL", pivot mass, redshift cut, or "")
- "is_object_catalog_excerpt": boolean (`true` ONLY if the table lists individual galaxy/cluster catalog objects with RA/Dec/ID rows where the full catalog is online; `false` for parameter/constraint/summary tables)

<parsed_table_digests>
{table_digests}
</parsed_table_digests>"""


ENTITY_PROMPT = """Create the OKF v0.2 `Entity` page `{cid}` using ONLY the supporting source summaries below.

Output frontmatter with ONLY these keys:
```
---
type: Entity
title: "<Display Title>"
description: "<One crisp sentence summarizing this entity.>"
tags: ["<survey|telescope|simulation|code|catalog|collaboration>", "<domain>"]
---
```
Do NOT output `sources:`, `generated:`, or bottom `[^id]: ...` footnote definition lines (Python injects all three deterministically).
Follow the Entity template (`Overview`, `Key Facts`, `Relevance`, `Related`, `Source History`).
Cite factual claims inline with `[^<id>]` using ONLY allowed source IDs: {source_ids}.

<existing_pages>
{existing_pages}
</existing_pages>

<supporting_sources>
{evidence}
</supporting_sources>"""


CONCEPT_PROMPT = """Create the OKF v0.2 `Concept` page `{cid}` using ONLY the supporting source summaries below.

Output frontmatter with ONLY these keys:
```
---
type: Concept
title: "<Display Title>"
description: "<One crisp sentence summarizing this concept.>"
tags: ["<physical-effect|observable|method|scaling-relation|systematic|model>", "<domain>"]
---
```
Do NOT output `sources:`, `generated:`, or bottom `[^id]: ...` footnote definition lines (Python injects all three deterministically).
Follow the Concept template (`Definition`, `Mathematical Formulation`, `How It Works`, `Key Points`, `Measurement & Model Evolution`, `Applications`, `Related Concepts`, `Source History`).
Write all inline math directly with `$...$` (never wrap `$...$` in backticks).
In `Measurement & Model Evolution`, order results newest-first and mark older constraints/models `*superseded by*` newer sources where applicable.
Cite factual claims inline with `[^<id>]` using ONLY allowed source IDs: {source_ids}.

<existing_pages>
{existing_pages}
</existing_pages>

<supporting_sources>
{evidence}
</supporting_sources>"""


REL_PLAN_PROMPT = """Given these ingested astrophysics source summaries and the promoted Entity/Concept IDs, propose 10 to 16 high-value `Relationship` pages capturing explicit scientific comparisons, tensions, calibration chains, bias mechanisms, or extensions across all covered astrophysics themes (cluster cosmology, optical selection, weak lensing, multiwavelength X-ray/SZ, galaxy evolution/BCG/ICL, LSS/BAO/cosmic shear, baryonic feedback/CMB lensing, and statistical inference/photo-z/ML).

Return ONLY a JSON array of objects:
[
  {{
    "a": "<existing entity/concept id>",
    "b": "<existing entity/concept id>",
    "relation": "compares|tensions-with|calibrates|biases|extends|supersedes|validates-on|cross-correlates",
    "title": "<Concise Display Title>",
    "slug": "<a-relation-b or a-vs-b>",
    "supporting_sources": ["<source-id-1>", "<source-id-2>"]
  }}
]

Only reference IDs in `<promoted_ids>` and source IDs in `<source_ids>`.

<promoted_ids>
{promoted_ids}
</promoted_ids>

<source_ids>
{source_ids}
</source_ids>

<source_digests>
{digests}
</source_digests>"""


RELATIONSHIP_PROMPT = """Create the OKF v0.2 `Relationship` page `{cid}` (`{a}` `{relation}` `{b}`) using ONLY the supporting source summaries below.

Output frontmatter with ONLY these keys:
```
---
type: Relationship
title: "{title}"
description: "<One crisp sentence summarizing this relationship.>"
tags: ["relationship", "{relation}"]
---
```
Do NOT output `sources:`, `generated:`, `relation:`, `between:`, or bottom `[^id]: ...` footnote definition lines (Python injects them deterministically).
Follow the Relationship template (`Summary`, `Key Differences`, `Evidence`, `Tradeoffs / Physical Mechanism`, `Related`, `Source History`).
Cite factual claims inline with `[^<id>]` using ONLY allowed source IDs: {source_ids}.

<existing_pages>
{existing_pages}
</existing_pages>

<supporting_sources>
{evidence}
</supporting_sources>"""


OVERVIEW_PROMPT = """Create the OKF v0.2 `Overview` page `{cid}` titled "{title}" focusing on: {scope}.

Output frontmatter with ONLY these keys:
```
---
type: Overview
title: "{title}"
description: "<One crisp sentence summarizing this overview.>"
tags: ["overview", "{domain_tag}"]
---
```
Do NOT output `sources:`, `generated:`, or bottom `[^id]: ...` footnote definition lines (Python injects all three deterministically).
Follow the Overview template (`Big Picture`, `Key Concepts`, `Key Entities`, `Relationships`, `Open Questions and Contradictions`).
Link generously to existing pages under `../concepts/`, `../entities/`, `../relationships/`, and `../sources/` using ONLY paths listed in `<existing_pages>`.
Cite factual claims inline with `[^<id>]` using ONLY allowed source IDs: {source_ids}.

<existing_pages>
{existing_pages}
</existing_pages>

<supporting_sources>
{evidence}
</supporting_sources>"""


NOTATION_OVERVIEW_PROMPT = """Compile the Master Table of Notations (`overviews/notation-table`) body across the ingested wiki.

Output ONLY the Markdown body starting with `# Master Table of Notations`.
Do NOT output YAML frontmatter (`---`) and do NOT output bottom `[^id]: ...` footnote definition lines (Python injects both deterministically).

Structure the body with:
1. `# Master Table of Notations`
2. `## Conventions & Cross-Paper Discrepancies` — concise bullets noting key notation splits (e.g., $\\lambda$ vs $\\lambda^{{\\rm ob}}$ vs $\\lambda^{{\\rm tr}}$, $M_{{200m}}$ vs $M_{{500c}}$, $h$-scaling in $\\Delta\\Sigma$ and $R_\\lambda$, IMF/stellar-mass conventions, BAO $\\alpha_\\parallel/\\alpha_\\perp$), cited with `[^<source-id>]` and linked to relevant `../concepts/*.md` pages.
3. Grouped Markdown tables (`| Symbol | Meaning | Units / Convention | Key Papers |`) under:
   - `## Cosmology & Background`
   - `## Cluster Richness, Projection & Selection Bias`
   - `## Weak Lensing & Halo Structure`
   - `## Multiwavelength (X-ray, SZ) & Scaling Relations`
   - `## Galaxy Evolution, Stellar Populations & ICM`
   - `## Large-Scale Structure, BAO, Cosmic Shear & Statistics`
   - `## Instrumentation, Surveys & PSF`
4. In `Key Papers`, link top papers as `[<sid>](../sources/<sid>.md)` and cite claims/rows with `[^<source-id>]` using ONLY valid IDs from `{source_ids}`.
5. Write every mathematical symbol directly as `$...$` with NO backticks around `$...$` (e.g., `$\\lambda$`, `$b_{{\\rm sel}}$`, NEVER `` `$b_{{\\rm sel}}$` ``), so Obsidian renders KaTeX properly.

<existing_pages>
{existing_pages}
</existing_pages>

<parsed_source_notations>
{notation_dump}
</parsed_source_notations>"""
