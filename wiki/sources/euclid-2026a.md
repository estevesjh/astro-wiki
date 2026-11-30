---
type: Source
title: "Euclid Quick Data Release (Q1): I. Data release overview"
description: "Overview of the Euclid Quick Data Release (Q1) covering 63.1 deg^2 of the Euclid Deep Fields, its data processing caveats, and initial scientific results."
tags: ["survey-overview", "euclid", "data-release"]
aliases: ["2026A&A...711A...1E", "2503.15302"]
bibcode: "2026A&A...711A...1E"
arxiv: "2503.15302"
doi: "10.1051/0004-6361/202554610"
year: 2026
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:02Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...711A...1E"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...711A...1E"
    title: "Euclid Quick Data Release (Q1): I. Data release overview"
    author: "human:euclid"
    last_modified: "2026-01-01T00:00:00Z"
---

# Euclid Collaboration (2026): Euclid Quick Data Release (Q1): I. Data release overview

## Summary

The [Euclid](../entities/euclid.md) Quick Data Release (Q1) provides the first scientific batch of survey data processed by the Science Ground Segment (SGS), comprising approximately 7 days of observations over $63.1\,\mathrm{deg}^2$ of the [Euclid](../entities/euclid.md) Wide Survey (EWS) / Euclid Deep Fields (EDF) footprint and containing roughly 30 million detected sources including galaxies, stars, quasars, brown dwarfs, and Solar System objects.[^raw] Designed to give the astronomical community an early view of [Euclid](../entities/euclid.md) data types, quality, and scale ahead of the first cosmological data release (DR1, expected in late 2026 over $\sim 1900\,\mathrm{deg}^2$), Q1 also served to vet and refine the post-launch SGS data-processing pipeline.[^raw]

The accompanying Q1 scientific studies span strong gravitational lensing, galaxy clusters and high-redshift protoclusters, transients, active galactic nuclei (AGN), and galaxy morphology, with approximately half of the papers employing artificial intelligence and machine learning methods such as neural-network classifiers, generative models, simulation-based inference (e.g., **LEMON** (`entities/lemon`, candidate) for lens modeling), and multimodal foundation model benchmarks.[^raw] The release also documents key operational caveats regarding automated spectroscopic redshift reliability and low-surface-brightness filtering in MER image stacks.[^raw]

## Key Claims & Measurements

- **Survey footprint and source count:** Q1 covers $63\,\mathrm{deg}^2$ ($63.1\,\mathrm{deg}^2$) from about 7 days of observations, detecting approximately 30 million sources; DR1 is projected to cover 30 times the Q1 area, or about $1900\,\mathrm{deg}^2$ (about 1.5 orders of magnitude more objects per category).[^raw]
- **Spectroscopic extraction and redshift yield:** The SGS pipeline produces one spectrum for every MER catalogue source with $H_{\mathrm{E}} < 22.5$, yielding about 4.3 million spectra; however, only $\sim 100\,000$ sources ($\sim 2.5\%$) are expected to have $\mathrm{H}\alpha$ flux above the nominal EWS flux limit across $63.1\,\mathrm{deg}^2$, and the overall fraction of spectra yielding a reliable redshift measurement is below $10\%$.[^raw]
- **Strong gravitational lensing in clusters:** Visual inspection of over 1000 richness-selected known galaxy clusters in Q1 identified 83 strong gravitational lenses, including 14 with secure strong-lensing features (tangential/radial arcs and multiple images), implying a forecast of more than 6000 strong-lensing galaxy clusters in the full wide survey, consistent with $\Lambda\mathrm{CDM}$ simulations.[^raw]
- **High-redshift clusters and protoclusters:** SGS LE3 cluster-detection pipelines identified several hundred high-confidence clusters across $0.2 < z < 1.5$; combining [Euclid](../entities/euclid.md) with [Spitzer](../entities/spitzer.md) observations in EDF-N and EDF-F for $z > 1.3$ shows that $2\text{--}3\%$ of local projected surface densities of Spitzer-selected galaxies lie $3\,\sigma$ above the mean density.[^raw]
- **Double-source-plane lenses (DSPLs):** [Euclid](../entities/euclid.md) is expected to discover over 1000 DSPL systems, whose Einstein radius ratios constrain the dark energy equation of state.[^raw]
- **Serendipitous transients:** Photometry or upper limits in $I_{\mathrm{E}}$, $Y_{\mathrm{E}}$, $J_{\mathrm{E}}$, and $H_{\mathrm{E}}$ were measured for 161 previously known transients, including a Type Ia supernova 15 days prior to peak brightness and core-collapse supernova 2023aew at 435.9 days post-peak, as well as host-galaxy detections for previously hostless transients.[^raw]

## Key Equations & Formalism

As a data release overview paper, the provided text presents quantitative selection thresholds and survey scaling relations rather than theoretical derivations:

- **Spectroscopic extraction magnitude limit** (applied to MER catalogue sources to extract 1D spectra):
  $$H_{\mathrm{E}} < 22.5$$
  where $H_{\mathrm{E}}$ is the NISP $H$-band AB magnitude.[^raw]
- **Cluster and protocluster redshift regimes** probed by the SGS LE3 pipeline and [Spitzer](../entities/spitzer.md)-assisted overdensity searches:
  $$0.2 < z < 1.5, \qquad z > 1.3$$
  where $z$ is the cluster or protocluster redshift.[^raw]
- **Survey area scaling to DR1:**
  $$A_{\mathrm{DR1}} \approx 30\,A_{\mathrm{Q1}} \approx 1900\,\mathrm{deg}^2$$
  where $A_{\mathrm{Q1}} = 63.1\,\mathrm{deg}^2$ is the Q1 area and $A_{\mathrm{DR1}}$ is the planned DR1 footprint.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $I_{\mathrm{E}}$ | Euclid VIS broad-band optical magnitude | AB mag |
| $Y_{\mathrm{E}}$ | Euclid NISP $Y$-band magnitude | AB mag |
| $J_{\mathrm{E}}$ | Euclid NISP $J$-band magnitude | AB mag |
| $H_{\mathrm{E}}$ | Euclid NISP $H$-band magnitude | AB mag |
| $z$ | Redshift | dimensionless |
| $\mathrm{H}\alpha$ | Hydrogen-alpha emission line | spectral line |
| $\sigma$ | Significance / standard deviation of projected surface density | dimensionless |
| $\Lambda\mathrm{CDM}$ | Cosmological constant plus cold dark matter model | cosmological model |

## Data, Mocks & Tools Used

- [Euclid](../entities/euclid.md) — Space-based VIS optical ($I_{\mathrm{E}}$) and NISP near-infrared ($Y_{\mathrm{E}}$, $J_{\mathrm{E}}$, $H_{\mathrm{E}}$) imaging and slitless spectroscopy processed by the SGS pipelines (VIS-PF, NIR-PF, MER-PF, PHZ-PF, LE3).[^raw]
- [Spitzer](../entities/spitzer.md) — Ancillary infrared observations combined with [Euclid](../entities/euclid.md) in EDF-N and EDF-F to identify $z > 1.3$ cluster and protocluster candidates.[^raw]
- [HST](../entities/hst.md) — Euclidised HST lenses used to validate strong-lens modeling.[^raw]
- [Gaia](../entities/gaia.md) — Astrometric and photometric reference data used in external calibration and processing.[^raw]
- [DECam](../entities/decam.md) — Ground-based optical imaging on the Blanco 4-m telescope at CTIO used for external data.[^raw]
- **UNIONS** (`entities/unions`, candidate) — Ground-based optical survey combining [CFHT** (`entities/cfht`, candidate), [Pan-STARRS](../entities/pan-starrs.md), and [Subaru](../entities/subaru.md) data.[^raw]
- **LEMON** (`entities/lemon`, candidate) — Bayesian neural network for modeling gravitational lens mass and light profiles.[^raw]

## Entities Mentioned

- [Euclid](../entities/euclid.md) — Primary space mission and survey (EWS, EDS, EDF-N, EDF-F, EDF-S).[^raw]
- [Spitzer](../entities/spitzer.md) — Infrared space telescope providing ancillary data for high-$z$ protocluster selection.[^raw]
- [HST](../entities/hst.md) — Space telescope providing benchmark strong-lensing systems.[^raw]
- [Gaia](../entities/gaia.md) — ESA astrometry mission used as external reference data.[^raw]
- [DECam](../entities/decam.md) — Blanco 4-m wide-field camera providing ground-based external imaging.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Optical survey telescope contributing via UNIONS.[^raw]
- [Subaru](../entities/subaru.md) — Ground-based telescope contributing via UNIONS.[^raw]
- **CFHT** (`entities/cfht`, candidate) — Ground-based telescope contributing via UNIONS.[^raw]
- **UNIONS** (`entities/unions`, candidate) — Ultraviolet Near-Infrared Optical Northern Survey collaboration.[^raw]
- **LEMON** (`entities/lemon`, candidate) — Bayesian neural-network lens-modeling tool.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Detection of hundreds of $0.2 < z < 1.5$ galaxy clusters, $z > 1.3$ protoclusters, and strong-lensing cluster forecasts.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Richness-selected known galaxy clusters visually inspected for strong-lensing features.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constrained in principle by Einstein radius ratios in double-source-plane lenses.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Bayesian ensemble lens classification and simulation-based inference for lens characterization.[^raw]
- **Strong Gravitational Lensing** (`concepts/strong-gravitational-lensing`, candidate) — Discovery and neural-network modeling of galaxy-scale and cluster-scale strong lenses and DSPLs.[^raw]

## Limitations & Caveats

- **Automated redshift reliability:** The SGS pipeline outputs a redshift estimate for all $\sim 4.3$ million extracted spectra ($H_{\mathrm{E}} < 22.5$), even though fewer than $10\%$ of spectra allow a reliable redshift measurement; users are advised to restrict analyses to the highest-quality spectra and visually inspect 1D spectra for small samples.[^raw]
- **Low-surface-brightness (LSB) filtering:** Because the SGS pipeline is optimized for galaxies at $z > 0.5$ with arcsecond angular sizes, LSB features (such as intracluster medium, local galaxies, and Galactic cirrus) are largely filtered out at the MER stacking stage; alternative VIS/NIR calibrated-frame products are deferred to future releases via Euclid Datalabs.[^raw]
- **LDN 1641 field caveat:** The MER catalogue in the LDN 1641 region is not representative of typical EWS fields; users are advised to start from VIS and NIR Level-2 calibrated frames in that region.[^raw]
- **Pipeline maturity:** Q1 represents an early SGS processing stage prior to DR1 and DR3, with known improvements still under development and documented in release notes and the online explanatory supplement.[^raw]

## Key Figures

- `a2280.png` — Full VIS-resolution ($\ang{;;52}\times\ang{;;52}$) colour image of the strong-lensing galaxy cluster Abell 2280 in EDF-N combining VIS and NISP photometric bands.[^raw]
- `ldn1641_ysomap.png` — Extracted figure in raw directory (LDN 1641 region YSO map; field caveat noted in text).[^raw]
- `DPS_overview_Q1_cropped.pdf` — Extracted figure in raw directory (Q1 data-processing system overview).[^raw]
- `EDF-2panels.pdf` — Extracted figure in raw directory (Euclid Deep Fields panel figure).[^raw]
- `FORNAX_Coverage_VIS.pdf` — Extracted figure in raw directory (EDF-F VIS coverage).[^raw]
- `FORNAX_Depth_VIS.pdf` — Extracted figure in raw directory (EDF-F VIS depth).[^raw]
- `FORNAX_GalacticExtinction_VIS.pdf` — Extracted figure in raw directory (EDF-F Galactic extinction).[^raw]
- `FORNAX_PSF_VIS.pdf` — Extracted figure in raw directory (EDF-F VIS PSF).[^raw]
- `FORNAX_SAA_VIS.pdf` — Extracted figure in raw directory (EDF-F VIS Solar aspect angle).[^raw]
- `FORNAX_ZodiacalLight_NIR_Y.pdf` — Extracted figure in raw directory (EDF-F NIR $Y$-band zodiacal light).[^raw]
- `SEFphotometry.pdf` — Extracted figure in raw directory (single-epoch frame photometry).[^raw]
- `ext_stack_depth.png` — Extracted figure in raw directory (external data stack depth).[^raw]
- `hops_221.png` — Extracted figure in raw directory (HOPS 221).[^raw]
- `pipelineQ1_9.png` — Extracted figure in raw directory (Q1 pipeline diagram).[^raw]
- `q1_ext_gaia_synth_median_offset.png` — Extracted figure in raw directory (external data vs. Gaia synthetic median offset).[^raw]

[^raw]: Euclid Collaboration (2026). "Euclid Quick Data Release (Q1): I. Data release overview." 2026A&A...711A...1E.
