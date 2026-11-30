---
type: Source
title: "The ROSAT Brightest Cluster Sample - I. The compilation of the sample and the cluster log N-log S distribution"
description: "Compiles the 90 per cent flux-complete ROSAT Brightest Cluster Sample (BCS) of 201 X-ray bright galaxy clusters in the northern extragalactic sky and measures its cumulative log N - log S distribution."
tags: ["cluster-cosmology", "xray-clusters", "rass"]
aliases: ["1998MNRAS.301..881E", "astro-ph/9812394"]
bibcode: "1998MNRAS.301..881E"
arxiv: "astro-ph/9812394"
doi: "10.48550/arXiv.astro-ph/9812394"
year: 1998
first_author: "Ebeling, H."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/1998MNRAS.301..881E"
sources:
  - id: "raw"
    resource: "../../raw/1998MNRAS.301..881E"
    title: "The ROSAT Brightest Cluster Sample - I. The compilation of the sample and the cluster log N-log S distribution"
    author: "human:ebeling"
    last_modified: "1998-01-01T00:00:00Z"
---

# Ebeling (1998): The ROSAT Brightest Cluster Sample - I. The compilation of the sample and the cluster log N-log S distribution

## Summary

Ebeling et al. (1998) present the ROSAT Brightest Cluster Sample (BCS), an X-ray flux-limited sample of 201 galaxy clusters in the northern extragalactic sky ($\delta \geq 0^{\circ}$, $|b| \geq 20^{\circ}$) with measured redshifts $z \leq 0.3$ and unabsorbed $0.1$–$2.4\ \mathrm{keV}$ fluxes above $4.4 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$.[^raw] Selected from the ROSAT All-Sky Survey (RASS), the BCS improves on earlier optical compilations and the Abell-only XBACs sample by combining cross-correlations against the Abell (ACO) and Zwicky catalogues with purely X-ray-selected systems, achieving 90 per cent flux completeness with fluxes accurate to better than 15 per cent (mean $1\sigma$ error).[^raw]

Because the initial RASS Standard Analysis Software System (SASS) was designed for point sources and systematically underestimates extended cluster emission (by a median factor of 0.64), the authors re-process RASS Photon Event Table (PET) fields around tentative candidates using the Voronoi Tessellation and Percolation (VTP) algorithm.[^raw] Residual incompleteness from the initial SASS count-rate cut ($> 0.1\ \mathrm{count\,s^{-1}}$) and partial VTP sky coverage is quantified using 95 clusters detected serendipitously by VTP, yielding a cumulative $\log N - \log S$ power-law slope of $\alpha = 1.31^{+0.06}_{-0.03}$ down to $2 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$—flatter than the Euclidean $-1.5$ value but consistent with a non-evolving cluster population once cosmological effects are included.[^raw]

## Key Claims & Measurements

- **Primary 90% complete BCS sample:** Contains 201 clusters at $\delta \geq 0^{\circ}$, $|b| \geq 20^{\circ}$, $z \leq 0.3$, and $S_{0.1-2.4\,\mathrm{keV}} > 4.4 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$ (plus 2 clusters at $z > 0.3$ and satellite/subcluster entries A 2151b and A 1758a/b listed for completeness), all with measured redshifts.[^raw]
- **Sample composition:** 71 per cent Abell (ACO) clusters, 10 per cent Zwicky clusters, and 19 per cent systems not contained in either optical catalogue.[^raw]
- **Extended 80% complete BCS subsample:** Reaches a limiting flux of $3.1 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$ and contains 276 clusters at $z \leq 0.3$ (counting subclusters separately).[^raw]
- **Flux precision:** VTP-derived X-ray fluxes in the $0.1$–$2.4\ \mathrm{keV}$ band are accurate to better than 15 per cent (mean $1\sigma$ error), and VTP source positions are typically accurate to $\sim 1\ \mathrm{arcmin}$.[^raw]
- **Cumulative $\log N - \log S$ distribution:** Follows a power law $\kappa\,S^{-\alpha}$ with $\alpha = 1.31^{+0.06}_{-0.03}$ (10th and 90th percentiles) down to $2 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$, consistent with a non-evolving cluster population in an expanding Universe despite formally disagreeing with the Euclidean slope of $-1.5$.[^raw]
- **SASS vs. VTP count-rate bias:** For clusters with $S > 2 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$, SASS count rates are too low by a median factor of $0.64$ (10th and 90th percentiles: $0.35$ and $0.84$).[^raw]
- **RASS sky coverage & detection floor:** At a minimum strip exposure of $150\ \mathrm{s}$, northern hemisphere RASS sky coverage exceeds 99 per cent (versus $< 89$ per cent in the south due to the South-Atlantic Anomaly), while the SASS master list of 49,441 sources becomes incomplete below $\sim 10$–$15$ photons ($\sim 0.04$–$0.05\ \mathrm{count\,s^{-1}}$).[^raw]
- **Purely X-ray-selected VTP performance:** Applying thresholds in both X-ray extent and spectral hardness yields $85$–$90$ per cent completeness with $\sim 55$ per cent point-source contamination (reducible to $\sim 35$ per cent with an improved VTP algorithm), whereas SASS-selected samples remain below 70 per cent completeness.[^raw]

## Key Equations & Formalism

- **Cumulative $\log N - \log S$ power law:**
  $$N(>S) = \kappa\,S^{-\alpha}$$
  where $N(>S)$ is the surface density of clusters brighter than $0.1$–$2.4\ \mathrm{keV}$ flux $S$, $\kappa$ is the normalization, and $\alpha = 1.31^{+0.06}_{-0.03}$ is the best-fitting power-law slope down to $S = 2 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$.[^raw]
- **PSPC count-rate to unabsorbed X-ray flux conversion:**
  $$S_{0.1-2.4\,\mathrm{keV}} = 1.2 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}} \times n_{\rm H}^{0.27} \left(\frac{\mathrm{CR}}{0.1\ \mathrm{count\,s^{-1}}}\right)$$
  where $\mathrm{CR}$ is the ROSAT PSPC broad-band count rate and $n_{\rm H}$ is the Galactic neutral hydrogen column density in units of $10^{20}\ \mathrm{cm^{-2}}$ (accurate to better than 10 per cent for $kT > 1.3\ \mathrm{keV}$ and 5 per cent for $kT > 2.2\ \mathrm{keV}$).[^raw]
- **Abell cross-correlation metric cutoff:**
  $$r_{\rm A} = 1.5\,h_{100}^{-1}\ \mathrm{Mpc}, \qquad r_{\rm max} = 0.407\,r_{\rm A}$$
  where $r_{\rm A}$ is the Abell radius and $r_{\rm max}$ is the projected metric separation cutoff used to extract a 96.5 per cent complete Abell–SASS cross-correlation sample.[^raw]
- **Equivalent VTP source radius:**
  $$r_{\rm VTP} = \sqrt{\frac{A_{\rm VTP}}{\pi}}$$
  where $A_{\rm VTP}$ is the angular area of the X-ray source detected by VTP.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S$ | Unabsorbed X-ray energy flux ($0.1$–$2.4\ \mathrm{keV}$) | $\mathrm{erg\,cm^{-2}\,s^{-1}}$ |
| $L_{\rm X}$ | Intrinsic rest-frame X-ray luminosity ($0.1$–$2.4\ \mathrm{keV}$) | $\mathrm{erg\,s^{-1}}$ |
| $z$ | Cluster redshift | dimensionless |
| $\delta,\, b$ | Declination and Galactic latitude | degrees ($\delta \geq 0^{\circ}$, $|b| \geq 20^{\circ}$) |
| $\kappa,\, \alpha$ | Normalization and slope of cumulative $\log N - \log S$ power law | $\alpha = 1.31^{+0.06}_{-0.03}$ |
| $n_{\rm H}$ | Galactic neutral hydrogen column density | $10^{20}\ \mathrm{cm^{-2}}$ |
| ${\rm k}T$ | Intracluster medium (ICM) gas temperature | $\mathrm{keV}$ |
| $r_{\rm A}$ | Abell radius | $1.5\,h_{100}^{-1}\ \mathrm{Mpc}$ |
| $m_{10}$ | Apparent magnitude of the tenth-ranked cluster galaxy | $\mathrm{mag}$ (used for ACO redshift estimates) |
| $A_{\rm VTP}$ | Angular area of a VTP-detected X-ray source | $\sqrt{A_{\rm VTP}/\pi}$ gives equivalent radius |
| $q_0,\, H_0$ | Deceleration parameter and Hubble constant | $q_0 = 0.5$, $H_0 = 50\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [ROSAT](../entities/rosat.md) — X-ray satellite carrying the Position Sensitive Proportional Counter (PSPC) used to conduct the survey.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey ($0.11$–$2.4\ \mathrm{keV}$) strip data, SASS master source list, and Photon Event Table (PET) fields.[^raw]
- **SASS (Standard Analysis Software System)** (`entities/sass`, candidate) — MPE pipeline used for initial point-source detection in 90 two-degree RASS strips (49,441 sources).[^raw]
- **VTP (Voronoi Tessellation and Percolation)** (`entities/vtp`, candidate) — Source detection algorithm tailored to low-surface-brightness, arbitrarily shaped extended X-ray emission in PET fields.[^raw]
- **Abell / ACO Cluster Catalogue** (`entities/abell-catalogue`, candidate) — Optical cluster catalogue cross-correlated with SASS X-ray sources.[^raw]
- **Zwicky Cluster Catalogue** (`entities/zwicky-catalogue`, candidate) — Optical cluster catalogue (8,528 clusters in the northern extragalactic sky) cross-correlated with SASS X-ray sources.[^raw]
- **POSS / UK Schmidt & DSS** (`entities/dss`, candidate) — Digitized optical plate images accessed via SkyView and STScI DSS to identify contaminating non-cluster sources.[^raw]
- **IDL (Interactive Data Language)** (`entities/idl`, candidate) — Data analysis environment (with the IDL Astronomy User's Library) used to build the BCS.[^raw]

## Entities Mentioned

- [ROSAT](../entities/rosat.md) — Mission providing the all-sky X-ray survey data.[^raw]
- [RASS](../entities/rass.md) — Primary X-ray survey dataset for the BCS compilation.[^raw]
- **XBACs** (`entities/xbacs`, candidate) — All-sky RASS X-ray flux-limited sample of Abell (ACO) clusters compiled by Ebeling et al. (1996) using similar methods.[^raw]
- **EMSS (Einstein Medium Sensitivity Survey)** (`entities/emss`, candidate) — Earlier X-ray cluster sample ($740\ \mathrm{deg}^2$, $z \lesssim 0.8$) contrasted with RASS wide-field coverage.[^raw]
- **Abell / ACO Cluster Catalogue** (`entities/abell-catalogue`, candidate) — Provides 71 per cent of the final BCS clusters.[^raw]
- **Zwicky Cluster Catalogue** (`entities/zwicky-catalogue`, candidate) — Provides 10 per cent of the final BCS clusters.[^raw]
- **NED & HEASARC** (`entities/ned`, candidate) — Archival databases used for redshifts and X-ray data services.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Uses X-ray-selected cluster counts ($\log N - \log S$) as tracers of large-scale structure and cluster evolution.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Explains why optical 2D galaxy selection suffers from line-of-sight superpositions whereas $n_{\rm e}^2$-weighted ICM X-ray emission is largely immune to them.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Discussed in the context of optical richness overestimation from projection and richness-dependent $m_{10}$ redshift estimates.[^raw]
- **X-ray Cluster Selection & $\log N - \log S$** (`concepts/xray-cluster-selection`, candidate) — Flux-limited X-ray selection, completeness corrections via serendipitous VTP detections, and number-count power-law fitting.[^raw]
- **X-ray Luminosity–Temperature ($L_{\rm X} - {\rm k}T$) Relation** (`concepts/xray-luminosity-temperature-relation`, candidate) — Used to estimate ICM gas temperatures when converting PSPC count rates to energy fluxes.[^raw]
- **Intracluster Medium (ICM)** (`concepts/intracluster-medium`, candidate) — Diffuse, gravitationally bound hot gas ($T \sim \text{few} \times 10^7\ \mathrm{K}$) whose bremsstrahlung/ion-electron emission traces 3D bound clusters.[^raw]

## Limitations & Caveats

- **SASS-I initial selection bias:** Starting from a SASS count-rate-limited list ($> 0.1\ \mathrm{count\,s^{-1}}$) and running VTP on only part of the study area leaves the raw sample incomplete even at $4 \times 10^{-12}\ \mathrm{erg\,cm^{-2}\,s^{-1}}$, requiring statistical correction from 95 serendipitous VTP detections.[^raw]
- **Redshift ceiling ($z \leq 0.3$):** Clusters at $z > 0.3$ cannot be reliably confirmed on existing optical plate material without additional follow-up, restricting the statistical sample to $z \leq 0.3$.[^raw]
- **Point-source contamination & substructure:** Some clusters have embedded point-source flux (`c` flag) or multi-component substructure (e.g., A 2151a/b, A 1758a/b), which can also degrade positional accuracy beyond the typical $\sim 1\ \mathrm{arcmin}$.[^raw]
- **Fixed cosmology:** All distances and luminosities assume an Einstein–de Sitter universe with $q_0 = 0.5$ and $H_0 = 50\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Ebeling, H. (1998). "The ROSAT Brightest Cluster Sample - I. The compilation of the sample and the cluster log N-log S distribution." 1998MNRAS.301..881E.
