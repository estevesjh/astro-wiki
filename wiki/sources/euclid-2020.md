---
type: Source
title: "Euclid preparation. VII. Forecast validation for Euclid cosmological probes"
description: "Presents validated Fisher matrix cosmological forecasts, code-comparison benchmarks, and reference matrices for Euclid galaxy clustering, weak lensing, and their cross-correlation."
tags: ["cosmology", "forecasts", "weak-lensing", "galaxy-clustering", "author-selection"]
author_selection: true
aliases: ["2020A&A...642A.191E", "1910.09273"]
bibcode: "2020A&A...642A.191E"
arxiv: "1910.09273"
doi: "10.1051/0004-6361/202038071"
year: 2020
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020A&A...642A.191E"
sources:
  - id: "raw"
    resource: "../../raw/2020A&A...642A.191E"
    title: "Euclid preparation. VII. Forecast validation for Euclid cosmological probes"
    author: "human:euclid"
    last_modified: "2020-01-01T00:00:00Z"
---

# Euclid Collaboration (2020): Euclid preparation. VII. Forecast validation for Euclid cosmological probes

## Summary
The Euclid space telescope will measure galaxy shapes and redshifts to reconstruct both the expansion history of the Universe and the growth of cosmic structures.[^raw] Previously, expected performance estimates for Euclid relied on diverse individual methodologies and numerical implementations developed separately for different observational probes and their combinations.[^raw] This paper presents validated Fisher matrix forecasts that unify theoretical and observational ingredients across galaxy clustering, weak lensing, and their combination, providing the community with reliable numerical codes and validation benchmarks.[^raw]

To establish trustworthy forecasts, the authors estimate the required numerical accuracy for Euclid predictions, define a validation methodology, and systematically compare and refine multiple independent numerical implementations across different programming languages until uncertainties on predicted cosmological parameter errors fall below the required precision in all tested cases.[^raw] They also release details on validated implementations—some made publicly available—alongside a reference training set of input and output Fisher matrices for specific cosmological models so external users can validate their own codes.[^raw]

Using these validated pipelines, the paper presents updated Euclid cosmological forecasts under both optimistic and pessimistic analysis settings, exploring sensitivity to cosmological model freedom such as flat versus non-flat spatial geometries and different cuts at non-linear scales.[^raw] The results demonstrate that cross-correlations between galaxy clustering and weak lensing are especially important for models beyond a cosmological constant, increasing the dark energy figure of merit by at least a factor of three.[^raw]

## Key Claims & Measurements
- Including cross-correlations between galaxy clustering and weak lensing is particularly impactful for models beyond a cosmological constant and can increase the dark energy figure of merit by at least a factor of three.[^raw]
- Comparisons and improvements across multiple numerical Fisher matrix implementations reduced discrepancies on predicted cosmological parameter errors below the required precision threshold in all tested cases.[^raw]
- Forecast parameter constraints depend on the assumed cosmological model and remaining parameter freedom, including flat versus non-flat spatial cosmologies and different non-linear scale cuts, which are bracketed using optimistic and pessimistic settings.[^raw]
- Validated forecast implementations (including publicly available codes in multiple programming languages) and a reference training set of input and output matrices are provided for community verification.[^raw]

## Key Equations & Formalism
- No explicit mathematical equations appear in the provided LaTeX excerpt (which contains only the title, author metadata, and abstract); the formalism described is Fisher matrix forecasting applied to galaxy clustering, weak lensing, and their cross-correlation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| (none in provided excerpt) | No explicit mathematical symbols appear in the provided abstract-only text | — |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Space telescope mission whose galaxy shape and redshift observables form the basis of the validated cosmological forecasts.[^raw]
- Multiple independent Fisher matrix numerical implementations across different programming languages, benchmarked against a reference training set of input and output matrices.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Space telescope measuring galaxy shapes and redshifts to constrain cosmic expansion history and structure growth.[^raw]

## Concepts Covered
- **Fisher Matrix Forecasts** (`concepts/fisher-matrix-forecasts`, candidate) — Parameter constraint forecasting methodology validated across multiple numerical implementations.[^raw]
- **Galaxy Clustering** (`concepts/galaxy-clustering`, candidate) — Primary cosmological probe of large-scale structure and expansion history included in the Euclid forecast validation.[^raw]
- **Weak Lensing** (`concepts/weak-lensing`, candidate) — Primary cosmological probe of matter clustering and cosmic shear included in the Euclid forecast validation.[^raw]
- **Dark Energy Figure of Merit** (`concepts/dark-energy-figure-of-merit`, candidate) — Summary metric shown to increase by at least a factor of three when including probe cross-correlations beyond a cosmological constant.[^raw]

## Limitations & Caveats
- Forecast constraints depend on the assumed cosmological model (e.g., flat versus non-flat spatial geometry, extensions beyond a cosmological constant) and analysis choices such as cuts at non-linear scales, requiring optimistic and pessimistic bracketing.[^raw]
- The provided `<paper_text>` excerpt contains only the header metadata and abstract without section bodies, so detailed equations, numerical tables, and individual parameter constraints are not present in this compiled record.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Euclid Collaboration (2020). "Euclid preparation. VII. Forecast validation for Euclid cosmological probes." 2020A&A...642A.191E.
