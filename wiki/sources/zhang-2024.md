---
type: Source
title: "Dark Energy Survey Year 6 results: Intra-cluster light from redshift 0.2 to 0.5"
description: "High signal-to-noise stacking analysis of central galaxy and intra-cluster light radial profiles, mass dependence, color gradients, and redshift evolution across over 4,000 DES redMaPPer clusters from z = 0.2 to 0.5."
tags: ["galaxy-evolution", "intracluster-light", "des-y6"]
aliases: ["2024MNRAS.531..510Z", "2309.00671"]
bibcode: "2024MNRAS.531..510Z"
arxiv: "2309.00671"
doi: "10.1093/mnras/stae1165"
year: 2024
first_author: "Zhang, Yuanyuan"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.531..510Z"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.531..510Z"
    title: "Dark Energy Survey Year 6 results: Intra-cluster light from redshift 0.2 to 0.5"
    author: "human:zhang"
    last_modified: "2024-01-01T00:00:00Z"
---

# Zhang (2024): Dark Energy Survey Year 6 results: Intra-cluster light from redshift 0.2 to 0.5

## Summary

This study measures the radial surface brightness, luminosity, and color profiles of galaxy cluster central galaxies (CGs) and intra-cluster light (ICL) out to $1\,\mathrm{Mpc}$ using the full six years of imaging from the Dark Energy Survey (DES) DR2 release (`_nobkg` coadds without local short-scale background subtraction) combined with the DES Year 3 `redMaPPer` (v6.4.22+2) cluster catalog.[^raw] Applying an image-stacking and random-point background-subtraction method to $4,082$ clusters in the redshift range $0.2 \le z \le 0.5$ ($\lambda > 20$), the authors separate the diffuse light into CG ($R < 30\,\mathrm{kpc}$) and ICL ($R > 30\,\mathrm{kpc}$) components while masking galaxies brighter than a redshift-dependent $0.2\,L^*$ threshold in the $z$-band.[^raw]

The measurements reveal that ICL surface brightness and luminosity depend strongly on cluster richness ($\lambda$), with the mass dependence strengthening outside $50\,\mathrm{kpc}$; when scaled by the cluster radius $R_{200\lambda}$, the radial profiles appear self-similar, and the ICL fraction of total cluster stellar luminosity is richness-independent and decreases with radius.[^raw] While diffuse light within $80\,\mathrm{kpc}$ shows some evidence of luminosity growth toward lower redshift, no additional redshift evolution beyond cluster mass dependence is detected outside $80\,\mathrm{kpc}$, in agreement with IllustrisTNG predictions and indicating that large-radius ICL growth is driven primarily by host halo mass growth.[^raw] Furthermore, the CG+ICL color exhibits a negative radial gradient (becoming bluer at larger radii) and is bluer in lower-richness clusters, consistent with ICL formation via stellar stripping and tidal disruption of satellite galaxies.[^raw]

## Key Claims & Measurements

- **Cluster sample:** $4,082$ `redMaPPer` v6.4.22+2 clusters ($\lambda > 20$, corresponding to $M \gtrsim 10^{14.1}\,M_\odot$) pass depth and foreground cuts across $0.2 \le z \le 0.5$: $1,169$ in $0.2\text{--}0.3$, $1,556$ in $0.3\text{--}0.4$, and $1,357$ in $0.4\text{--}0.5$.[^raw]
- **Radial extent:** Diffuse light (CG+ICL) is detected out to $1\,\mathrm{Mpc}$ from the cluster center across $0.2 \le z \le 0.5$.[^raw]
- **Mass/richness dependence:** Diffuse light surface brightness and luminosity correlate strongly with richness $\lambda$, with a steeper dependence outside $50\,\mathrm{kpc}$; profiles scale self-similarly with $R_{200\lambda}$, and the ICL fraction of total cluster stellar light is richness-independent while declining at larger radii.[^raw]
- **Redshift evolution:** Within $80\,\mathrm{kpc}$ (the CG and CG-to-ICL transition region), diffuse light luminosity shows some evidence of growth toward lower redshift, whereas outside $80\,\mathrm{kpc}$ there is no evidence of redshift evolution beyond the cluster mass/richness dependence over $0.2 \le z \le 0.5$.[^raw]
- **Color gradients:** The diffuse light color profile becomes bluer with increasing cluster-centric radius and is bluer in less rich (lower-mass) clusters.[^raw]
- **Masking completeness:** Masking galaxies above $0.2\,L^*$ (with $z$-band `mag_auto` limits of $20.67$, $21.38$, and $21.87\,\mathrm{mag}$ for $z = 0.2\text{--}0.3$, $0.3\text{--}0.4$, and $0.4\text{--}0.5$, respectively) removes $82\%$ of cluster galaxy light assuming a faint-end luminosity function slope of $-1$; $67\%$ of `redMaPPer` clusters in $0.4 < z < 0.5$ meet the $21.9\,\mathrm{mag}$ $10\sigma$ $z$-band depth cut across a $0.15\,\mathrm{deg}$ radius, compared to only $\sim 1\%$ at $0.5 < z < 0.6$ ($22.32\,\mathrm{mag}$).[^raw]

## Key Equations & Formalism

*(Note: Explicit display equations from the middle analysis sections were not present in the truncated source excerpt; the following definitions are taken directly from the provided text.)*

- **Physical aperture separation of CG and ICL:**
  $$R_{\mathrm{CG}} < 30\,\mathrm{kpc}, \qquad R_{\mathrm{ICL}} > 30\,\mathrm{kpc}$$
  where $R$ is the projected physical distance from the `redMaPPer` most-likely CG center, with the CG+ICL transition region lying within $80\,\mathrm{kpc}$ and diffuse light measured out to $1\,\mathrm{Mpc}$.[^raw]
- **Cluster galaxy masking luminosity threshold:**
  $$L_{\mathrm{mask}} = 0.2\,L^*$$
  where $L^*$ is the characteristic luminosity of the cluster red-galaxy luminosity function; assuming a faint-end slope of $-1$, masking objects brighter than $0.2\,L^*$ removes $82\%$ of the light from cluster galaxies.[^raw]
- **Fiducial cosmology:**
  $$\Omega_m = 0.3, \qquad h = 0.70 \quad (\text{flat }\Lambda\mathrm{CDM})$$
  used throughout to convert angular separations and fluxes to physical radii and luminosities.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $\lambda$ | `redMaPPer` optical richness | dimensionless ($\lambda > 20$) |
| $R_\lambda$ | `redMaPPer` cluster radius | $\mathrm{Mpc}/h$ ($1.03\text{--}1.80$ across bins) |
| $R_{200\lambda}$ | Cluster radius used for self-similar profile scaling | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $R$ | Projected radial distance from CG center | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $L^*$ | Characteristic luminosity of cluster red-galaxy luminosity function | $L_\odot$ |
| $\Omega_m$ | Cosmic matter density parameter | dimensionless ($0.3$) |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}) = 0.70$ |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 6](../entities/des-y6.md) — Full 6-year DR2 `_nobkg` coadd imaging ($4,913\,\mathrm{deg}^2$ in $g, r, i, z, Y$; $95\%$ completeness at $z = 23.7\,\mathrm{mag}$, $10\sigma$ limit $23.1\,\mathrm{mag}$) reduced by DESDM.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the Gold object catalog and `redMaPPer` v6.4.22+2 cluster catalog used for richness consistency with [DES Year 1](../entities/des-y1.md).[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field imaging camera providing the raw DES exposures.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm providing richness $\lambda$, photometric redshifts, random-point catalogs, and most-likely CG candidates ($\sim 80\%$ centering accuracy).[^raw]
- [Source Extractor](../entities/sextractor.md) — Object detection, deblending, and `mag_auto` Kron-aperture masking limits.[^raw]
- [ngmix](../entities/ngmix.md) — Multi-epoch single-object fitting (SOF) photometry used to build the `redMaPPer` cluster catalog.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamic simulation benchmark showing little redshift evolution of diffuse light stellar mass at fixed halo mass.[^raw]
- [2MASS](../entities/2mass.md) & [HEALPix](../entities/healpix.md) — Foreground star ($J < 8$) and bright-object masking within $0.2\,\mathrm{deg}$ of cluster centers and random points.[^raw]
- [Astropy](../entities/astropy.md) & [emcee](../entities/emcee.md) — Python analysis and MCMC fitting packages used in the pipeline (alongside `NumPy` and `SciPy`).[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Primary wide-field optical imaging survey.
- [DES Year 6](../entities/des-y6.md) — DR2 imaging dataset analyzed in this work.
- [DES Year 3](../entities/des-y3.md) — `redMaPPer` cluster catalog and Gold SOF dataset.
- [DES Year 1](../entities/des-y1.md) — Source of the richness-mass calibration relation referenced for $\lambda$.
- [redMaPPer](../entities/redmapper.md) — Cluster catalog, CG selection, and random-point footprint.
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamic simulation compared against observed ICL redshift evolution.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ-selected cluster sample from prior ICL comparison work.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Imaging survey used in comparative X-ray-selected ICL studies.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep survey expected to improve faint-galaxy masking.
- [Euclid](../entities/euclid.md) & [Nancy Grace Roman Space Telescope](../entities/roman.md) — Future space-based surveys with reduced sky-background systematics.

## Concepts Covered

- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Diffuse stellar component beyond $30\,\mathrm{kpc}$ out to $1\,\mathrm{Mpc}$, its mass/richness scaling, color gradient, and redshift evolution.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central galaxies (CGs, $R < 30\,\mathrm{kpc}$) and their co-evolution with ICL within $80\,\mathrm{kpc}$.
- [Cluster Richness](../concepts/cluster-richness.md) — `redMaPPer` richness $\lambda$ as a cluster mass proxy and driver of ICL surface brightness scaling.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Link between $\lambda > 20$ and $M \gtrsim 10^{14.1}\,M_\odot$ enabling mass-controlled evolution tests.
- [Cluster Miscentering](../concepts/miscentering.md) — CG identification accuracy ($\sim 80\%$ for the most-likely `redMaPPer` candidate).
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF resolution limiting measurements at $10\text{--}30\,\mathrm{kpc}$ and full-focal-plane background subtraction.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Potential of ICL as a low-scatter mass proxy and cluster-finding aid.

## Limitations & Caveats

- **Masking depth limit:** Undetected cluster galaxies fainter than the $0.2\,L^*$ masking threshold blend into the stacked diffuse light; while luminosity-function arguments and deeper-limit tests indicate this does not alter the $0.2 \le z \le 0.5$ evolution conclusions, the $0.5 < z < 0.6$ bin is incomplete ($\sim 1\%$ passing the depth cut) and excluded from quantitative evolution fits.[^raw]
- **PSF resolution:** Ground-based DES PSF resolution limits the ability to probe the innermost $10\text{--}30\,\mathrm{kpc}$ radial range.[^raw]
- **Stacking averages:** Averaging over richness-redshift bins precludes measuring how ICL properties vary with individual cluster ellipticity, dynamical state, or CG properties.[^raw]
- **Aperture vs. surface-brightness definitions:** Fixed physical aperture definitions ($R > 30\,\mathrm{kpc}$) are not directly comparable to studies using surface-brightness thresholds, $R_{500}$ apertures, or local background "divot" corrections.[^raw]

## Key Figures

- `Figure_color.png` — Radial and richness-dependent color profile of the stacked CG+ICL diffuse light.[^raw]
- `Figure_color_ab.png` — Absolute/rest-frame color comparison of the diffuse light profiles.[^raw]
- `Figure_frac_v4.png` — Fraction of ICL in total cluster stellar luminosity as a function of radius and richness.[^raw]
- `Lum_Illustris.png` — Comparison of observed DES diffuse light luminosity against IllustrisTNG simulation predictions.[^raw]
- `Lum_aper_richness_all_v3.png` — Aperture diffuse light luminosity as a function of cluster richness $\lambda$.[^raw]
- `Lum_aper_vol_v4.png` — Evolution of aperture diffuse light luminosity across redshift bins.[^raw]
- `Lum_redshift_sub_scaleR_v2.png` — Redshift evolution of diffuse light luminosity within apertures scaled by cluster radius.[^raw]
- `Lum_redshift_sub_v2.png` — Redshift evolution of diffuse light luminosity in physical radial apertures.[^raw]
- `SB_bkg.png` — Background surface brightness profile measured around random points.[^raw]
- `SB_redshift_scaledR_sub.png` — Stacked surface brightness profiles across redshift scaled by cluster radius $R_{200\lambda}$.[^raw]
- `SB_redshift_sub.png` — Stacked surface brightness profiles across redshift bins in physical units.[^raw]
- `SB_richness_LlimV2.png` — Surface brightness profiles across richness bins testing masking luminosity limits.[^raw]
- `SB_richness_sub.png` — Stacked surface brightness profiles across richness ($\lambda$) bins.[^raw]
- `background_sub_Y6CoaddSE.png` — Validation of sky background subtraction on DES Y6 coadd and single-epoch images.[^raw]
- `psf_effect_redshift.png` — Assessment of PSF smoothing effects on inner radial profiles across redshift.[^raw]

[^raw]: Zhang, Yuanyuan (2024). "Dark Energy Survey Year 6 results: Intra-cluster light from redshift 0.2 to 0.5." 2024MNRAS.531..510Z.
