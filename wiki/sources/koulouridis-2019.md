---
type: Source
title: "High density of active galactic nuclei in the outskirts of distant galaxy clusters"
description: "Detects a statistically significant (99.9% confidence) excess of X-ray-selected AGN in the outskirts (2–2.5 R_500) of five massive (M_500^SZ > 5e14 M_sun), z ~ 1 Planck and SPT galaxy clusters."
tags: ["cluster-galaxies", "agn", "x-ray"]
aliases: ["2019A&A...623L..10K", "1903.02919"]
bibcode: "2019A&A...623L..10K"
arxiv: "1903.02919"
doi: "10.48550/arXiv.1903.02919"
year: 2019
first_author: "Koulouridis, E."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:15:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019A&A...623L..10K"
sources:
  - id: "raw"
    resource: "../../raw/2019A&A...623L..10K"
    title: "High density of active galactic nuclei in the outskirts of distant galaxy clusters"
    author: "human:koulouridis"
    last_modified: "2019-01-01T00:00:00Z"
---

# Koulouridis (2019): High density of active galactic nuclei in the outskirts of distant galaxy clusters

## Summary
This paper investigates the spatial distribution of X-ray-detected active galactic nuclei (AGN) across five of the most massive ($M_{500}^{SZ} \ge 5 \times 10^{14}\,M_{\odot}$) and distant ($z > 0.9$) galaxy clusters selected from the [Planck](../entities/planck.md) and [South Pole Telescope (SPT)](../entities/spt-sz.md) Sunyaev-Zel'dovich (SZ) surveys. Using deep [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) observations previously analyzed to determine cluster spatial and thermodynamic properties with high precision, the authors anchor their radial binning to each cluster's $R_{500}^{Y_{\textrm x}}$ radius.[^raw]

X-ray point-like sources detected above $3\sigma$ in Chandra observations are counted in eight concentric $\frac{1}{2}R_{500}^{Y_{\textrm x}}$ annuli out to $4R_{500}^{Y_{\textrm x}}$ around each cluster's X-ray peak. The expected field contamination is subtracted statistically using cluster-specific flux-limit maps and effective area curves folded through the $\log N\text{--}\log S$ relation, and the excess counts are normalized by an empirical optical galaxy surface density profile. The stacked profile reveals a statistically significant excess of X-ray point sources in the cluster outskirts between $2R_{500}^{Y_{\textrm x}}$ and $2.5R_{500}^{Y_{\textrm x}}$ at the $99.9\%$ confidence level.[^raw]

The authors interpret this localized outskirts peak as strong observational evidence for AGN triggering in infalling galaxy populations at high redshift, arguing that the combination of enhanced galaxy density and still-moderate relative velocities in the outskirts increases the galaxy merging rate before ram-pressure stripping in the denser cluster core suppresses AGN fueling.[^raw]

## Key Claims & Measurements
- **Cluster Sample:** Five massive SZ-selected clusters at $z = 0.933\text{--}1.132$ with $M_{500}^{SZ} = 5.1\text{--}8.5 \times 10^{14}\,M_{\odot}$: SPT-CLJ2146-4633 ($z=0.933$, $M_{500}^{SZ} = 5.5 \pm 0.9 \times 10^{14}\,M_{\odot}$), PLCKG266.6-27.3 / SPT-CLJ0615-5746 ($z=0.972$, $8.5 \pm 0.7 \times 10^{14}\,M_{\odot}$), SPT-CLJ2341-5119 ($z=1.003$, $5.6 \pm 0.9 \times 10^{14}\,M_{\odot}$), SPT-CLJ0546-5345 ($z=1.066$, $5.1 \pm 0.8 \times 10^{14}\,M_{\odot}$), and SPT-CLJ2106-5844 ($z=1.132$, $7.0 \pm 0.4 \times 10^{14}\,M_{\odot}$).[^raw]
- **Chandra Point-Source Flux Limits:** Detection limits across the five fields span $8.9 \times 10^{-16}$ to $3 \times 10^{-15}\;\mathrm{erg\,s^{-1}\,cm^{-2}}$ in the $[0.5\text{--}2]\;\mathrm{keV}$ band and $2.9 \times 10^{-15}$ to $9.9 \times 10^{-15}\;\mathrm{erg\,s^{-1}\,cm^{-2}}$ in the $[2\text{--}8]\;\mathrm{keV}$ band; at cluster redshifts, all detected point sources correspond to $L_{\rm X [0.5-8]\,keV} > 3 \times 10^{42}\;\mathrm{erg\,s^{-1}}$ if located in the clusters.[^raw]
- **Stacked Outskirts Excess:** A significant excess of X-ray point sources is detected in the fifth annulus ($2\text{--}2.5\,R_{500}^{Y_{\textrm x}}$) at the $99.9\%$ confidence level (using Gehrels small-number statistics), both before and after normalizing by the optical galaxy surface density profile.[^raw]
- **Per-Cluster Consistency:** Four of the five clusters individually show a statistically significant excess in the $2\text{--}2.5\,R_{500}^{Y_{\textrm x}}$ annulus: $99.9\%$ confidence in SPT-CLJ2146-4633, PLCKG266.6-27.3, and SPT-CLJ2341-5119, and $99\%$ confidence in SPT-CLJ0546-5345 (which also shows an extended excess across $0.5\text{--}2.5\,R_{500}^{Y_{\textrm x}}$); only the highest-redshift cluster, SPT-CLJ2106-5844, lacks a statistically significant excess in the fifth annulus.[^raw]
- **Inner-Region Excess:** A small excess of point-like X-ray sources is also detected within $2\,R_{500}^{Y_{\textrm x}}$, consistent with previous findings that AGN density in $z > 1$ clusters equals or exceeds the field density (in contrast to low-redshift suppression).[^raw]
- **Cosmology Adopted:** Flat $\Lambda$CDM with $H_0 = 70\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.3$, and $\Omega_{\Lambda} = 0.7$.[^raw]

## Key Equations & Formalism
- **Stacked, galaxy-weighted X-ray point-source excess surface density** in radial annulus $i$:
  $$\Sigma_i = \sum_{j=1}^{5} \frac{X_{ij} - F_{ij}}{w_i A_{ij}}$$
  where $X_{ij}$ is the number of detected X-ray point sources, $F_{ij}$ is the expected number of field sources in annulus $i$ of cluster $j$, $A_{ij}$ is the annulus area in $\mathrm{Mpc}^2$, and $w_i$ is the optical galaxy density weight.[^raw]
- **Optical galaxy surface density weighting factor:**
  $$w_i = \frac{G_i}{G_f}$$
  where $G_i$ is the average surface density of optical galaxies in annulus $i$ and $G_f$ is the corresponding field galaxy surface density, adopted from the average optical profile of 42 clusters at $z=0.2\text{--}0.7$ and assumed to reach the background ($w_i = 1$) above $3R_{500}$.[^raw]
- **Excess X-ray point-source count over field expectation:**
  $$N = X - F$$
  computed in eight $\frac{1}{2}R_{500}^{Y_{\textrm x}}$ concentric annuli up to $4R_{500}^{Y_{\textrm x}}$ centred on the $[0.5\text{--}2.5]\;\mathrm{keV}$ Chandra X-ray peak.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}^{SZ}$ | Cluster mass within $R_{500}$ from the SZ catalog | $10^{14}\,M_{\odot}$ |
| $R_{500}^{Y_{\textrm x}}$ | Cluster radius enclosing $500\,\rho_c(z)$ from X-ray $Y_{\mathrm{X}}$ | $\mathrm{Mpc}$ |
| $X_{ij}$ | Number of $>3\sigma$ X-ray point sources in annulus $i$, cluster $j$ | counts |
| $F_{ij}$ | Expected field X-ray point sources in annulus $i$, cluster $j$ | counts |
| $N$ | Excess X-ray point-source counts ($X - F$) | counts |
| $w_i$ | Optical galaxy surface density weight ($G_i / G_f$) | dimensionless |
| $G_i, G_f$ | Average optical galaxy surface density in annulus $i$ and field | surface density |
| $A_{ij}$ | Area of annulus $i$ in cluster $j$ | $\mathrm{Mpc}^2$ |
| $\Sigma_i$ | Stacked galaxy-weighted excess X-ray source surface density | $\mathrm{Mpc}^{-2}$ |
| $L_{\rm X [0.5-8]\,keV}$ | X-ray luminosity in the $0.5\text{--}8\;\mathrm{keV}$ band | $\mathrm{erg\,s^{-1}}$ |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS imaging observations (merged datasets for point-source detection; longest single Obs. ID for flux measurement)[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — EPIC observations combined with Chandra in prior work to measure cluster $R_{500}^{Y_{\textrm x}}$ and thermodynamic properties[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — SZ cluster catalog source for PLCKG266.6-27.3[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — SZ cluster catalog source for the sample ($M_{500}^{SZ}$)[^raw]
- [CIAO](../entities/ciao.md) — Version 4.9 (CALDB 4.7.3) with `wavdetect`, `srcflux`, and `arfcorr` for X-ray data reduction, detection, and flux estimation[^raw]
- **MARX** (`entities/marx`, candidate) — Version 5.3.2 used to simulate the Chandra PSF for refined elliptical aperture photometry[^raw]
- **LAB Survey** (`entities/lab-survey`, candidate) — Galactic HI column density values for the WABS absorption model[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — primary X-ray point-source detection and flux measurement dataset[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — joint X-ray dataset used for cluster $R_{500}^{Y_{\textrm x}}$ determination[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — SZ survey providing massive high-$z$ cluster detections[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — SZ survey providing cluster detections and $M_{500}^{SZ}$ masses[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reduction and point-source analysis software[^raw]
- **MARX** (`entities/marx`, candidate) — Chandra PSF ray-tracing simulator[^raw]
- [XXL Survey](../entities/xxl.md) — prior X-ray cluster survey ($z \le 0.5$) used for comparison of outskirts AGN excess[^raw]
- [Millennium Simulation](../entities/millennium.md) — cosmological simulation cited for hierarchical group pre-processing up to $z=1.5$[^raw]

## Concepts Covered
- **AGN Triggering in Cluster Outskirts** (`concepts/agn-triggering`, candidate) — central observational result showing a $99.9\%$ excess at $2\text{--}2.5\,R_{500}^{Y_{\textrm x}}$, attributed to enhanced galaxy merging[^raw]
- [Ram-pressure stripping](../concepts/ram-pressure-stripping.md) — competing environmental mechanism in the dense ICM that strips cold gas and suppresses (or briefly triggers) AGN fueling[^raw]
- [Galaxy quenching](../concepts/galaxy-quenching.md) — suppression of cold-gas fueling and AGN activity in dense cluster cores compared to the field[^raw]
- [NFW profile](../concepts/nfw-profile.md) — radial galaxy distribution model consistent with the empirical optical profile used for $w_i$[^raw]
- [Sunyaev-Zel'dovich effect](../concepts/sunyaev-zeldovich-effect.md) — redshift-independent cluster selection and $M_{500}^{SZ}$ mass proxy[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — alternative cluster center definition tested in prior work and found consistent with the X-ray peak[^raw]
- [Projection effects](../concepts/projection-effects.md) — cited as being much weaker in X-ray cluster observations than in optical surveys[^raw]
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — combining SZ selection with deep Chandra + XMM-Newton X-ray characterization of $R_{500}^{Y_{\textrm x}}$[^raw]

## Limitations & Caveats
- **Small Sample Size:** The analysis is restricted to five very massive ($M_{500}^{SZ} \ge 5 \times 10^{14}\,M_{\odot}$), high-redshift ($z > 0.9$) clusters, requiring Poisson small-number confidence intervals.[^raw]
- **Lack of Spectroscopic Redshifts for X-ray Sources:** Individual X-ray point sources do not yet have follow-up optical spectroscopy to confirm cluster membership; field contamination is subtracted statistically via the $\log N\text{--}\log S$ relation.[^raw]
- **Optical Galaxy Profile Extrapolation:** The optical galaxy weighting $w_i$ is adopted from an average profile of 42 clusters at lower redshift ($z = 0.2\text{--}0.7$) assuming self-similar evolution, and is only measured out to $2.5\,R_{500}$ (interpolated in the sixth annulus and set to background above $3\,R_{500}$).[^raw]
- **Detector Coverage Incompleteness:** Nearly one-third of the eighth annulus and a small portion of the seventh annulus fall outside the Chandra detector footprint for PLCKG266.6-27.3 and SPT-CLJ2106-5844, requiring area-incompleteness weighting.[^raw]

## Key Figures
- `over2.eps` — Figure 1: Stacked radial distribution of excess X-ray point sources ($N = X - F$, top) and galaxy-weighted excess surface density ($\Sigma$, bottom) in $0.5\,R_{500}^{Y_{\textrm x}}$ annuli out to $4\,R_{500}^{Y_{\textrm x}}$, highlighting the $99.9\%$ confidence excess at $2\text{--}2.5\,R_{500}^{Y_{\textrm x}}$.[^raw]
- `over.eps` — Figure 2: Individual cluster radial profiles of galaxy-weighted X-ray point-source surface density for each of the five clusters, with the $2\text{--}2.5\,R_{500}^{Y_{\textrm x}}$ annulus highlighted.[^raw]
- `ring_white_cut.eps` — Figure 3: Chandra $0.5\text{--}2.0\;\mathrm{keV}$ X-ray image of PLCKG266.6-27.3 ($z = 0.972$) showing the boundaries of the fifth annulus ($2\text{--}2.5\,R_{500}^{Y_{\textrm x}}$) and the detected point sources within it.[^raw]
- `lum.eps` — Additional figure in raw directory (corresponds to Appendix Fig. A.1 testing different X-ray luminosity thresholds, referenced in Section 3).[^raw]
- `over_supp.eps` — Additional figure in raw directory (corresponds to Appendix Fig. A.2 showing per-cluster X-ray point-source distributions, referenced in Section 3).[^raw]

[^raw]: Koulouridis, E. (2019). "High density of active galactic nuclei in the outskirts of distant galaxy clusters." 2019A&A...623L..10K.
