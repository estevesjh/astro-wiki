---
type: Source
title: "Optical and X-ray profiles in the REXCESS sample of galaxy clusters*"
description: "Compares optical galaxy number density profiles out to R200, XMM-Newton ICM electron density profiles, and NFW dark matter profiles, and measures the R-band mass-to-light ratio relation in 14 REXCESS galaxy clusters."
tags: ["galaxy-clusters", "x-ray-profiles", "optical-profiles", "environmental-quenching"]
aliases: ["2015MNRAS.448.2644H", "1501.04286"]
bibcode: "2015MNRAS.448.2644H"
arxiv: "1501.04286"
doi: "10.1093/mnras/stv097"
year: 2015
first_author: "Holland, John G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.448.2644H"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.448.2644H"
    title: "Optical and X-ray profiles in the REXCESS sample of galaxy clusters*"
    author: "human:holland"
    last_modified: "2015-01-01T00:00:00Z"
---

# Holland (2015): Optical and X-ray profiles in the REXCESS sample of galaxy clusters*

## Summary

This paper investigates the radial distribution of member galaxies, hot intracluster medium (ICM) gas, and dark matter in 14 X-ray luminosity-selected galaxy clusters from the REXCESS sample ($0.0564 \le z \le 0.1644$ in the analysed subset; full REXCESS spans $0.055 \le z \le 0.183$ and $M_{200} = 1.36 \times 10^{14}$ to $10.8 \times 10^{14}\,M_\odot$).[^raw] Optical $B$, $V$, and $R$ imaging from the Wide Field Imager (WFI) on the 2.2m MPG/ESO telescope is used to construct galaxy number density profiles out to $R_{200}$, which are compared against non-parametric deprojected [XMM-Newton](../entities/xmm-newton.md) ICM electron density profiles and [NFW Profile](../concepts/nfw-profile.md) dark matter distributions inferred from X-ray scaling relations.[^raw]

Outside cluster cores ($r > 0.15\,R_{500}$), stacked bright red-sequence galaxies closely trace the dark matter profile with an NFW outer slope $\beta_{\mathrm{gal}} = 2.78 \pm 0.16$, consistent with $\beta = 3$.[^raw] By contrast, the bright blue galaxy population exhibits a substantially shallower outer slope ($\beta_{\mathrm{gal}} = 1.79 \pm 0.26$), while the ICM electron density has a mean outer slope $\beta_{\mathrm{el}} = 2.936 \pm 0.026$ and diverges from the dark matter profile in the central regions.[^raw]

Faint blue galaxies are suppressed in the centres of massive and regular clusters, faint red galaxies are suppressed in the centres of massive clusters, and both bright and faint blue galaxies are heavily suppressed in cool-core centres while faint red galaxies remain unaffected—pointing to [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) in dense ICM regions and tidal galaxy harassment in high-galaxy-density cores.[^raw] No significant difference is found in galaxy density profile slopes or luminosity functions between X-ray disturbed and regular clusters, and the $R$-band mass-to-light ratio within $R_{200}$ has a normalisation of $3.0(4) \times 10^2\,h\,M_\odot\,L_\odot^{-1}$ at $10^{15}\,M_\odot$ with logarithmic slope $0.16 \pm 0.14$.[^raw]

## Key Claims & Measurements

- **Sample scope:** 14 REXCESS clusters (roughly half the full sample, selected by right ascension for scheduling ease) with $R_{500}$ from $688.4$ to $1283.2\,\mathrm{kpc}$, $M_{500}$ from $1.04 \times 10^{14}$ to $8.23 \times 10^{14}\,M_\odot$ (median $M_{500} = 2.95 \times 10^{14}\,M_\odot$ for the full REXCESS sample), and $L_X$ from $0.411 \times 10^{37}$ to $7.139 \times 10^{37}\,\mathrm{W}$ in the $0.1$–$2.4\,\mathrm{keV}$ band.[^raw]
- **Red-sequence profile slope:** Outside $r > 0.15\,R_{500}$, the stacked bright red-sequence galaxy density profile yields an NFW outer slope $\beta_{\mathrm{gal}} = 2.78 \pm 0.16$, consistent with $\beta = 3$ dark matter.[^raw]
- **Blue-galaxy profile slope:** The stacked bright blue galaxy density profile is significantly shallower, with $\beta_{\mathrm{gal}} = 1.79 \pm 0.26$.[^raw]
- **ICM gas profile slope:** The mean outer slope of the [XMM-Newton](../entities/xmm-newton.md) electron density profiles across the 14 clusters is $\beta_{\mathrm{el}} = 2.936 \pm 0.026$, with gas and dark matter profiles diverging in the centres.[^raw]
- **Core galaxy suppression:** Faint blue galaxies are suppressed in the centres of massive and regular clusters, faint red galaxies are suppressed in the centres of massive clusters, and both bright and faint blue galaxies are heavily suppressed in cool-core centres while faint red galaxies are unaffected.[^raw]
- **Disturbed vs. regular morphology:** No significant difference is detected in either the galaxy count density slope $\beta_{\mathrm{gal}}$ or the luminosity functions between clusters with disturbed vs. regular X-ray morphology.[^raw]
- **$R$-band mass-to-light ratio within $R_{200}$:** For all galaxies, the normalisation at $10^{15}\,M_\odot$ is $3.0(4) \times 10^2\,h\,M_\odot\,L_\odot^{-1}$ with logarithmic slope $0.16 \pm 0.14$, in fair agreement with $0.33 \pm 0.02$ in the $i$ band and in agreement with Gunn $r$-band normalisations.[^raw]

## Key Equations & Formalism

- **Overdensity radius scaling ($c_{500} = 3.2$):**
  $$R_{200} = 1.51\,R_{500}$$
  where $R_{\Delta}$ is the radius within which the mean cluster density is $\Delta$ times the critical density of the Universe, and the region outside $1.5\,R_{500} \sim R_{200}$ is used for optical background estimation.[^raw]
- **Ram-pressure stripping scaling:**
  $$P \propto \rho v^2$$
  where $\rho$ is the ICM density and $v$ is the galaxy velocity through the ICM (with infall velocity scaling as $v^2 \propto M$ for cluster mass $M$).[^raw]
- **Fiducial cosmology:**
  $$H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad h = 0.7, \quad \Omega_m = 0.3, \quad \Omega_\Lambda = 0.7$$
  adopted for all derived physical radii and masses.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\Delta}$ | Halo overdensity radius (e.g., $R_{500}$, $R_{200}$) | $\mathrm{kpc}$ or scaled to $R_{500}$ ($\Delta \times \rho_{\mathrm{crit}}$) |
| $M_{\Delta}$ | Cluster mass within $R_{\Delta}$ (e.g., $M_{500}$, $M_{200}$) | $M_\odot$ |
| $L_X$ | Cluster X-ray luminosity ($0.1$–$2.4\,\mathrm{keV}$ band) | $10^{37}\,\mathrm{W}$ or $\mathrm{erg\,s^{-1}}$ |
| $c_{500}$ | NFW halo concentration at $\Delta = 500$ | dimensionless ($c_{500} = 3.2$ adopted) |
| $\beta_{\mathrm{gal}}$ | Outer slope of the NFW-fitted galaxy number density profile | dimensionless |
| $\beta_{\mathrm{el}}$ | Outer slope of the ICM electron density profile | dimensionless |
| $\rho$ | Intracluster medium (ICM) gas density | mass or number density |
| $P$ | Ram pressure acting on infalling galaxies ($P \propto \rho v^2$) | pressure |
| $z$ | Cluster redshift | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | dimensionless ($h = 0.7$ adopted) |

## Data, Mocks & Tools Used

- [XMM-Newton](../entities/xmm-newton.md) — MOS1, MOS2, and PN X-ray observations (cleaned mean exposures $1.4\pm 0.7 \times 10^4\,\mathrm{s}$ for PN, $2.1\pm 0.9 \times 10^4\,\mathrm{s}$ for MOS) used for cluster centres, $R_{500}$, and non-parametric deprojected electron density profiles.[^raw]
- **Wide Field Imager (WFI) / MPG/ESO 2.2m Telescope** (`entities/mpg-eso-wfi`, candidate) — $B$, $V$, $R$ optical imaging at La Silla ($34' \times 33'$ FoV, $0.238''\,\mathrm{px}^{-1}$) covering each cluster beyond $R_{200}$.[^raw]
- [REXCESS](../entities/rexcess.md) — X-ray luminosity-selected cluster sample providing the 14 analysed clusters.[^raw]
- [SExtractor](../entities/sextractor.md) — source extraction (v2.8.6), FWHM seeing measurement, and star-galaxy separation on un-convolved images.[^raw]
- **IRAF** (`entities/iraf`, candidate) — image alignment (`wregister`) and PSF matching (`psfmatch`) across $B$, $V$, $R$ bands.[^raw]
- [Astropy / SciPy / Matplotlib](../entities/astropy.md) — Python analysis and figure generation.[^raw]

## Entities Mentioned

- [XMM-Newton](../entities/xmm-newton.md) — primary X-ray observatory providing REXCESS ICM density profiles and cluster centres.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — cited for X-ray temperature and ICM density measurement limits ($\lesssim R_{500}$).[^raw]
- [ROSAT](../entities/rosat.md) — cited for lower-resolution X-ray outskirts reach to $R_{200}$ and RASS-SDSS cluster comparisons.[^raw]
- [SDSS](../entities/sdss.md) — cited for literature mass-to-light ratio and intracluster light (ICL) stacking comparisons.[^raw]
- [HST](../entities/hst.md) — cited for distant ($z \sim 0.4$) cluster galaxy morphology studies.[^raw]
- [SExtractor](../entities/sextractor.md) — optical photometry extraction and star-galaxy classification tool.[^raw]
- [REXCESS](../entities/rexcess.md) — Representative XMM-Newton Cluster Structure Survey.[^raw]
- **Suzaku** (`entities/suzaku`, candidate) — cited for X-ray cluster outskirts measurements out to $R_{200}$.[^raw]
- **WINGS** (`entities/wings`, candidate) — cited for local X-ray-selected cluster red-sequence comparison.[^raw]

## Concepts Covered

- [NFW Profile](../concepts/nfw-profile.md) — total dark matter density baseline ($\beta = 3$ outer slope) and fitted form for galaxy number density profiles.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — ICM-driven gas ablation ($P \propto \rho v^2$) suppressing star formation in blue galaxies, strongest in cool-core centres and massive clusters.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — environmental suppression of star formation transforming blue galaxies into red-sequence galaxies via ram-pressure stripping and strangulation.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — diffuse stellar remnants from harassed/disrupted galaxies, discussed as a potential $\sim 10\%$ systematic in mass-to-light normalisation.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — central cD/BCG galaxies involved in galactic cannibalism and potentially absorbing central ICL.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — radial and environmental dependence of red/blue and bright/faint galaxy populations in clusters.[^raw]
- **Mass-to-Light Ratio** (`concepts/mass-to-light-ratio`, candidate) — scaling of cluster total mass-to-optical-light ratio within $R_{200}$ with cluster mass and morphology.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — X-ray PSF deconvolution in gas deprojection and optical seeing/PSF matching across bands.[^raw]

## Limitations & Caveats

- **Small subsample size:** Only 14 clusters (roughly half of REXCESS, selected by RA) are analysed, spanning one order of magnitude at the high-mass end and limiting statistical power in cool-core and mass-to-light slope comparisons.[^raw]
- **X-ray selection bias:** REXCESS is X-ray luminosity-selected, preferentially sampling evolved clusters with deep potential wells and high ICM densities, which may enhance ICM-driven ram-pressure stripping relative to optically selected samples.[^raw]
- **Spherical symmetry and scaling-relation masses:** Gas deprojection assumes spherical symmetry, and $R_{500}$/$R_{200}$/$M_{500}$ rely on X-ray scaling relations ($R_{500}$–$Y_X$) and an adopted $c_{500} = 3.2$ NFW concentration rather than direct lensing masses.[^raw]
- **Unaccounted intracluster light (ICL):** Diffuse ICL is not explicitly modelled; a $\sim 10\%$ ICL light fraction would overestimate the mass-to-light normalisation by $\sim 1.1\times$, though part of the ICL may already be included in the measured BCG luminosity.[^raw]
- **Field contamination at higher redshift:** Increasing field-galaxy counts in colour-magnitude space at $z > 0$ make it difficult to separate intrinsic red-sequence evolution from measurement uncertainties.[^raw]

## Key Figures

- `fig_1.pdf`, `fig_2a.pdf`, `fig_2b.pdf`, `fig_3.pdf`, `fig_4.pdf`, `fig_5.pdf`, `fig_10.pdf`, `fig_11a.pdf`, `fig_11b.pdf`, `fig_11c.pdf`, `fig_11d.pdf`, `fig_12a.pdf`, `fig_12b.pdf`, `fig_13.pdf`, `fig_14.pdf` — extracted figures in the raw source directory (captions not included in the provided text excerpt).[^raw]

[^raw]: Holland, John G. (2015). "Optical and X-ray profiles in the REXCESS sample of galaxy clusters*." 2015MNRAS.448.2644H.
