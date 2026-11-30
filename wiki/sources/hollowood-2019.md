---
type: Source
title: "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline"
description: "Introduces the parallelized MATCha pipeline for archival Chandra X-ray follow-up of 863 SDSS DR8 redMaPPer clusters, measuring T_X-lambda and L_X-lambda scaling relations and characterizing redMaPPer miscentering."
tags: ["cluster-cosmology", "x-ray-follow-up", "scaling-relations", "author-selection"]
author_selection: true
aliases: ["2019ApJS..244...22H", "1808.06637"]
bibcode: "2019ApJS..244...22H"
arxiv: "1808.06637"
doi: "10.48550/arXiv.1808.06637"
year: 2019
first_author: "Hollowood, Devon L."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJS..244...22H"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJS..244...22H"
    title: "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline"
    author: "human:hollowood"
    last_modified: "2019-01-01T00:00:00Z"
---

# Hollowood (2019): Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline

## Summary
To use optically selected galaxy clusters for cosmological constraints, surveys must calibrate both the mean observable-mass relation and its intrinsic scatter, as well as the centering accuracy of cluster finders for stacked weak-lensing mass calibration.[^raw] Hollowood et al. (2019) introduce the **M**ass **A**nalysis **T**ool for **Cha**ndra (MATCha), an automated, parallelized pipeline that reduces archival Chandra X-ray observations to measure cluster gas temperatures ($T_X$), X-ray luminosities ($L_X$), X-ray centroids, and X-ray peaks.[^raw]

The authors apply MATCha to the SDSS DR8 redMaPPer v6.3.1 catalog ($\lambda > 20$, containing 26,308 candidate clusters), identifying 863 clusters that fall within public archival Chandra pointings.[^raw] Using a shared `DataManager` and a worker-pool architecture to avoid redundant data downloads and cleaning, MATCha cleans ACIS-I and ACIS-S exposures in the 0.3–7.9 keV band, removes point sources, iteratively locates 500 kpc centroids, and extracts $T_X$ and $L_X$ within $r_{2500}$ and $r_{500}$ apertures (as well as core-excised $r_{500}$ and upper limits for undetected systems).[^raw]

From the resulting X-ray catalog, the paper constrains the $T_X$–$\lambda$, $L_X$–$\lambda$, $L_X$–$T_X$, and $T_X$–$L_X$ scaling relations and quantifies redMaPPer centering performance against X-ray centers.[^raw] Within $0.1 < z < 0.35$, the authors find that $68.3 \pm 6.5\%$ of clusters are well-centered, while identifying a broad tail of large miscentering offsets and diagnosing failure modes such as chip-edge proximity and mispercolated halos.[^raw]

## Key Claims & Measurements
- **Sample coverage:** Out of 26,308 candidate clusters in the SDSS DR8 redMaPPer v6.3.1 catalog ($\lambda > 20$), 863 fall within public archival Chandra observations.[^raw]
- **X-ray detections and temperatures:** MATCha detects 447 clusters ($\mathrm{SNR} \ge 5.0$ within 500 kpc) and determines 246 $r_{2500}$ X-ray temperatures ($T_X$) across all redshifts.[^raw]
- **Temperature-richness scaling ($0.1 < z < 0.35$):** The $r_{2500}$ $T_X$–$\lambda$ relation scales with fitted parameters $1.85 \pm 0.03$ and $0.52 \pm 0.05$ (`\txrelation{1.85 \pm 0.03}{0.52 \pm 0.05}`), with an intrinsic scatter of $0.27 \pm 0.02$ ($1\sigma$).[^raw]
- **redMaPPer centering fraction ($0.1 < z < 0.35$):** Comparing X-ray centers to redMaPPer optical centers shows that $68.3 \pm 6.5\%$ of clusters are well-centered, accompanied by a broad tail of large offsets.[^raw]
- **Systematic flags and outliers:** Restricting the scaling-relation analysis to $0.1 < z < 0.35$ removes $\lambda$ assignment outliers without biasing the fitted slope or scatter, whereas proximity to CCD chip edges leads to underestimated $T_X$ and mispercolation leads to underestimated $\lambda$.[^raw]
- **Cosmological baseline:** All derived distances and luminosities assume a flat $\Lambda$CDM cosmology with $\Omega_m = 0.3$ and $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^raw]

## Key Equations & Formalism
- **Dimensionless Hubble parameter $E(z)$** used to scale X-ray luminosities across redshift:
  $$E(z) \equiv \frac{H(z)}{H(0)} = \sqrt{\Omega_R (1 + z)^4 + \Omega_M (1 + z)^3 + \Omega_k (1 + z)^2 + \Omega_\Lambda}$$
  where $H(z)$ is the redshift-dependent Hubble parameter and $\Omega_R$, $\Omega_M$, $\Omega_k$, and $\Omega_\Lambda$ are the critical-density-normalized energy densities in radiation, matter, curvature, and a cosmological constant, respectively.[^raw]
- **redMaPPer richness-scaling radius $R_{\lambda}$** within which galaxy membership probabilities are summed to compute $\lambda$:
  $$R_{\lambda} = \left(1.0\,h^{-1}\,\mathrm{Mpc}\right)\left(\frac{\lambda}{100.0}\right)^{0.2}$$
  where $\lambda$ is the optical cluster richness and the 0.2 power-law scaling is empirically chosen to minimize scatter in the mass-richness relation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical cluster richness | dimensionless |
| $R_{\lambda}$ | Richness-scaling aperture radius | $h^{-1}\,\mathrm{Mpc}$ |
| $T_X$ | X-ray gas temperature from spectral fitting | $\mathrm{keV}$ |
| $L_X$ | X-ray luminosity (soft-band and bolometric) | $\mathrm{erg\,s^{-1}}$ |
| $r_{2500}$ | Overdensity radius at $2500\rho_{\mathrm{crit}}$ | $\mathrm{kpc}$ / $\mathrm{Mpc}$ |
| $r_{500}$ | Overdensity radius at $500\rho_{\mathrm{crit}}$ | $\mathrm{kpc}$ / $\mathrm{Mpc}$ |
| $z$ | Cluster redshift (from redMaPPer) | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H(0)$ | dimensionless |
| $\Omega_m$ | Matter density parameter ($\Omega_m = 0.3$ assumed) | dimensionless |
| $H_0$ | Hubble constant ($70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ assumed) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival ACIS-I and ACIS-S X-ray imaging and spectroscopy for 863 SDSS DR8 redMaPPer clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Data Release 8 (DR8) optical imaging catalog providing the parent cluster sample.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Version 6.3.1 catalog ($\lambda > 20$, 26,308 clusters) supplying positions, redshifts, richnesses, and candidate central galaxies.[^raw]
- **MATCha** (`entities/matcha`, candidate) — Custom parallelized Chandra reduction and analysis pipeline introduced in this work.[^raw]
- [CIAO](../entities/ciao.md) — Chandra Interactive Analysis of Observations v4.7 (CALDB v4.6.7), including `find_chandra_obsid`, `chandra_repro`, `deflare` (`lc_clean`, 259.28 s bins), `wavdetect`, and `dmstat`.[^raw]
- [XSPEC](../entities/xspec.md) — Version 12.9.0 used for X-ray spectral fitting of $T_X$ and $L_X$ (with HEASOFT v6.17).[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray archive analyzed by MATCha.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric survey underlying the redMaPPer catalog.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder whose richnesses and centering are calibrated.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming/in-progress optical survey motivating redMaPPer follow-up.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future optical survey cited for large-sample cluster cosmology.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used in the Arnaud et al. $T_X$–$r_{\delta}$ relation and cross-telescope temperature comparisons.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Optical imaging survey mentioned in the cosmological context.[^raw]
- [Euclid](../entities/euclid.md) — Space-based survey mentioned in the cosmological context.[^raw]
- **MATCha** (`entities/matcha`, candidate) — Parallelized Chandra X-ray analysis pipeline.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating framework requiring calibrated observable-mass scatter and centering for dark energy constraints.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical mass proxy ($\lambda$) defined within $R_{\lambda}$ and tested against $T_X$ and $L_X$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Investigated indirectly via the intrinsic scatter of $T_X$–$\lambda$ and $L_X$–$\lambda$ scaling relations.[^raw]
- [Miscentering](../concepts/miscentering.md) — Quantified by comparing redMaPPer optical centers with MATCha X-ray peaks and centroids ($68.3 \pm 6.5\%$ well-centered).[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Archival X-ray follow-up of optically selected clusters to constrain scatter and centering.[^raw]
- [Percolation](../concepts/percolation.md) — Probabilistic member removal in redMaPPer, including mispercolated halos that underestimate $\lambda$.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked weak-lensing mass calibration discussed as sensitive to cluster miscentering.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical observable linking cluster counts to cosmology.[^raw]

## Limitations & Caveats
- **Archival selection bias:** Clusters are drawn from public archival Chandra pointings rather than a blind X-ray survey; serendipitous (non-aimpoint) clusters preferentially populate the low-temperature, low-richness regime and are too few to fully characterize archival selection effects.[^raw]
- **Redshift range restriction:** Scaling relations are restricted to $0.1 < z < 0.35$ because Monte Carlo completeness corrections and redMaPPer richness assignments produce outliers outside this range.[^raw]
- **Core-excised $r_{500}$ noise:** Although MATCha computes core-excised $r_{500}$ values for $T_X$ and $L_X$, the measurements are too noisy for faint clusters and are omitted from the published scaling relations.[^raw]
- **Chip-edge and off-axis effects:** Clusters near CCD edges suffer from underestimated $T_X$ and unreliable centering and must be flagged (`Edge Exclusion`) and removed from scaling and centering analyses.[^raw]
- **Mispercolation:** A small subset of halos experience mispercolation in redMaPPer, leading to underestimated richnesses unless manually corrected or excluded.[^raw]
- **$T_X$–$r_{\delta}$ calibration offset:** Using the XMM-Newton core-cropped Arnaud et al. relation to estimate $r_{2500}$ and $r_{500}$ introduces a few-keV input temperature offset relative to Chandra, though the resulting apertures and fitted temperatures are insensitive to moderate radius shifts.[^raw]

## Key Figures
- `catalogue_1975_10785_I.pdf` — MATCha output image for relaxed cluster RM J162124.8+381008.9 (MEM_MATCH_ID 2573, $z = 0.48$, ObsID 10785, ACIS-I), showing the redMaPPer center, X-ray peak, 500 kpc, $r_{2500}$, and $r_{500}$ apertures, point sources, and CCD boundaries.[^raw]
- `flowchart.pdf` — Flowchart illustrating the end-to-end MATCha cluster analysis workflow.[^raw]
- `catalogue_12_11876_I.pdf` — Example MATCha cluster diagnostic image included in the raw directory.[^raw]
- `catalogue_741_7714_I.pdf` — Example MATCha cluster diagnostic image included in the raw directory.[^raw]
- `peak-seps-unfixed.pdf` — Centering offset diagnostic figure included in the raw directory.[^raw]

[^raw]: Hollowood, Devon L. (2019). "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline." 2019ApJS..244...22H.
