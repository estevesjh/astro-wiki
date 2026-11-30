---
type: Source
title: "An optically-selected cluster catalog at redshift 0.1 &lt; z &lt; 1.1 from the Hyper Suprime-Cam Subaru Strategic Program S16A data"
description: "Constructs and validates a catalog of 1921 optically-selected galaxy clusters at 0.1 < z < 1.1 with richness N_mem > 15 over ~232 deg^2 of HSC Wide S16A imaging using an updated CAMIRA algorithm."
tags: ["cluster-cosmology", "cluster-catalog", "optical-surveys"]
aliases: ["2018PASJ...70S..20O", "1701.00818"]
bibcode: "2018PASJ...70S..20O"
arxiv: "1701.00818"
doi: "10.1093/pasj/psx042"
year: 2018
first_author: "Oguri, Masamune"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S..20O"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S..20O"
    title: "An optically-selected cluster catalog at redshift 0.1 &lt; z &lt; 1.1 from the Hyper Suprime-Cam Subaru Strategic Program S16A data"
    author: "human:oguri"
    last_modified: "2018-01-01T00:00:00Z"
---

# Oguri (2018): An optically-selected cluster catalog at redshift 0.1 &lt; z &lt; 1.1 from the Hyper Suprime-Cam Subaru Strategic Program S16A data

## Summary

This paper presents an optically-selected galaxy cluster catalog constructed from the S16A internal data release of the Hyper Suprime-Cam (HSC) Subaru Strategic Program Wide layer.[^raw] Leveraging deep five-band ($grizy$) imaging capable of detecting cluster member galaxies down to stellar masses $M_* \sim 10^{10.2}\,M_\odot$ even at $z \sim 1$, the authors apply an updated version of the CAMIRA red-sequence cluster-finding algorithm to $\sim 232\text{ deg}^2$ of HSC Wide data.[^raw] To avoid photometry failures from deblending in crowded cluster cores, galaxy colors are measured using PSF-matched ($1\farcs 1$) aperture photometry on undeblended parent images anchored to total $z$-band `cmodel` magnitudes.[^raw]

The resulting catalog contains 1921 clusters across $0.1 < z < 1.1$ with richness $\hat{N}_{\rm mem} > 15$ (roughly corresponding to $M_{\rm 200m} \gtrsim 10^{14}\,h^{-1}M_\odot$).[^raw] The authors calibrate the stellar population synthesis (SPS) red-sequence model against 62,998 spectroscopic red-sequence galaxies compiled from overlapping surveys, and validate the catalog against spectroscopic redshifts, SDSS CAMIRA clusters, X-ray cluster catalogs from XXL and XMM-LSS, and mock galaxy catalogs built from $N$-body lightcones populated with real HSC cluster and field galaxies.[^raw]

## Key Claims & Measurements

- **Catalog size and footprint:** 1921 clusters detected over $\sim 232\text{ deg}^2$ ($174\text{ deg}^2$ at full depth in all five $grizy$ bands, $>200\text{ deg}^2$ including non-full-depth five-band coverage) in $0.1 < z < 1.1$ with richness $\hat{N}_{\rm mem} > 15$ ($M_{\rm 200m} \gtrsim 10^{14}\,h^{-1}M_\odot$).[^raw]
- **Input galaxy catalog:** 19,060,802 galaxies selected with $z < 24$ (`cmodel`), magnitude error $< 0.1$, $i$-band `classification_extendedness = 1`, `countinputs >= 2` ($gr$) and `>= 4` ($izy$), $r < 26.5$, and $i < 26$.[^raw]
- **Spectroscopic red-sequence calibration:** Out of 171,255 matched spectroscopic galaxies ($0.01 < z_{\rm spec} < 1.4$, error $< 0.01$), color cuts select 62,998 red-sequence galaxies; 90% are used for calibration and 10% for validation.[^raw]
- **Individual galaxy photo-$z$ accuracy:** For spectroscopic red-sequence galaxies with $\chi^2 < 20$ (4 dof), the residual $(z_{\rm photo}-z_{\rm spec})/(1+z_{\rm spec})$ has bias $-0.0017$ and scatter $0.021$ on the calibration set, and bias $-0.0020$ and scatter $0.021$ on the reserved 10% validation set.[^raw]
- **Cluster photo-$z$ accuracy:** Bias and scatter in $\Delta z/(1+z)$ are better than $0.005$ and $0.01$, respectively, over most of the $0.1 < z < 1.1$ redshift range.[^raw]
- **Completeness and purity:** Mock galaxy catalog tests confirm completeness and purity $> 0.9$ for high-mass clusters.[^raw]
- **X-ray comparison and miscentering:** Richness correlates well with X-ray properties in XXL and XMM-LSS, and the optical-to-X-ray center offset distribution constrains the miscentering effect.[^raw]
- **Assumed fiducial cosmology:** Flat $\Lambda$CDM with $\Omega_M = 0.28$, $\Omega_\Lambda = 0.72$, $h = 0.7$, $\Omega_b = 0.044$, $n_s = 0.96$, and $\sigma_8 = 0.82$.[^raw]

## Key Equations & Formalism

- **Redshift-dependent central wavelength for SPS residual fitting:**
  $$\lambda_0(z) = \lambda_{0,z=0} + \gamma z$$
  where $\lambda_{0,z=0} = 6400\text{ \AA}$ and $\gamma = -2850\text{ \AA}$, accounting for the shift in rest-frame wavelength coverage of the HSC filters from $z = 0$ to $z \sim 1$.[^raw]

- **CAMIRA stellar-mass and compensated spatial filters:**
  $$F_M(M_*) \propto \exp\!\left[-\left(\frac{M_*}{10^{13}M_\odot}\right)^4 - \left(\frac{10^{10.2}M_\odot}{M_*}\right)^4\right]$$
  $$F_R(R) \propto \Gamma\!\left[4, \left(\frac{R}{R_0}\right)^2\right] - \left(\frac{R}{R_0}\right)^4 \exp\!\left[-\left(\frac{R}{R_0}\right)^2\right]$$
  where $R_0 = 0.8\,h^{-1}\text{Mpc}$ in physical units, and $F_R(R)$ is a compensated filter that automatically subtracts the background galaxy density when computing richness.[^raw]

- **Mock halo occupation number–mass relation:**
  $$N(M,z) = A \left(\frac{M_{\rm 200c}}{10^{14}M_\odot}\right)^b (1+z)^c$$
  with $A = 47$, $b = 0.85$, and $c = -0.1$ for cluster galaxies brighter than $M^\star(z) + 4$ in $z$-band.[^raw]

- **Mock cluster red-galaxy fraction:**
  $$f_{\rm red}(N,z) = g(z)\,\mathrm{erf}\!\left[\log N - \log h(z)\right] + 0.69$$
  where $g(z) = 0.206 - 0.371z$ and $h(z) = -3.6 + 25.8z$ (extrapolated from $0.1 \le z \le 0.3$ up to $z = 1.2$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\hat{N}_{\rm mem}$ | CAMIRA cluster optical richness | dimensionless |
| $z_{\rm cl}$ | Cluster photometric redshift | dimensionless |
| $z_{\rm spec}$ | Galaxy spectroscopic redshift | dimensionless |
| $z_{\rm photo}$ | Individual galaxy photometric redshift | dimensionless |
| $M_{\rm 200m}$ | Halo mass within $200\times$ mean matter density | $h^{-1}M_\odot$ |
| $M_{\rm 200c}$ | Halo mass within $200\times$ critical density | $M_\odot$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $R_0$ | Characteristic scale of CAMIRA spatial filter | $0.8\,h^{-1}\text{Mpc}$ (physical) |
| $\sigma_R$ | CAMIRA centering scale parameter | $0.12\,h^{-1}\text{Mpc}$ |
| $\lambda_0(z)$ | Central wavelength for SPS residual fitting | $\text{\AA}$ |
| $\sigma_{\rm resi}$ | Redshift-dependent SPS model color scatter | mag |
| $f_{\rm red}$ | Cluster red-sequence galaxy fraction | dimensionless |
| $c$ | NFW halo concentration parameter | dimensionless ($c=5$ in mocks) |

## Data, Mocks & Tools Used

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — S16A Wide-layer $grizy$ imaging ($\sim 232\text{ deg}^2$) and COSMOS Ultradeep data for mock field galaxies.[^raw]
- [CAMIRA](../entities/camira.md) — Red-sequence cluster-finding algorithm updated for $0.1 < z < 1.1$ HSC Wide data.[^raw]
- [hscPipe](../entities/hscpipe.md) — Data reduction pipeline based on the LSST software stack, with photometric/astrometric calibration tied to [Pan-STARRS1](../entities/pan-starrs.md).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR12 spectroscopy for red-sequence calibration and SDSS CAMIRA catalog comparison.[^raw]
- [XXL](../entities/xxl.md) and **XMM-LSS** (`entities/xmm-lss`, candidate) — X-ray cluster catalogs used to check richness–X-ray scaling and miscentering.[^raw]
- **MICE** (`entities/mice`, candidate) and **EAZY** (`entities/eazy`, candidate) — Used in mock construction for initial $\tilde{R}_{\rm 200c}$ estimates and blue-galaxy photo-$z$ selection, respectively.[^raw]

## Entities Mentioned

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary optical imaging survey (S16A Wide and COSMOS Ultradeep).
- [Subaru](../entities/subaru.md) — 8.2-meter telescope hosting HSC.
- [CAMIRA](../entities/camira.md) — Cluster finder applied to construct the catalog.
- [Pan-STARRS1](../entities/pan-starrs.md) — Astrometric and photometric calibration reference.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Software pipeline basis for hscPipe.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic calibration (DR12) and cluster comparison.
- [Dark Energy Survey (DES)](../entities/des.md) — Prior optical cluster survey context.
- [CFHTLS](../entities/cfhtls.md) — Prior optical cluster survey context.
- [DEEP2](../entities/deep2.md), [GAMA](../entities/gama.md), [zCOSMOS](../entities/zcosmos.md) — Overlapping spectroscopic surveys used for red-sequence calibration.
- [COSMOS](../entities/cosmos.md) — Extragalactic field providing the mock field-galaxy population.
- [XXL](../entities/xxl.md), [XMM Cluster Survey (XCS)](../entities/xcs.md), [XMM-Newton](../entities/xmm-newton.md) — X-ray surveys/clusters used for cross-comparison and mock test sets.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for building a $z \sim 1$ cluster sample.
- [Cluster Richness](../concepts/cluster-richness.md) — Compensated spatial and stellar-mass filtered richness $\hat{N}_{\rm mem}$.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — SPS-calibrated galaxy and cluster photo-$z$ performance.
- [Miscentering](../concepts/miscentering.md) — Optical vs. X-ray center offsets and updated $\sigma_R = 0.12\,h^{-1}\text{Mpc}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Correspondence between $\hat{N}_{\rm mem} > 15$ and $M_{\rm 200m} \gtrsim 10^{14}\,h^{-1}M_\odot$, plus X-ray correlations.
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Iterative BCG identification near richness peaks.
- [NFW Profile](../concepts/nfw-profile.md) — Radial distribution ($c=5$) used to populate mock cluster halos.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — $N(M,z)$ and $f_{\rm red}(N,z)$ prescriptions in mock catalogs.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Completeness, purity, and optical vs. X-ray cluster selection in mocks.
- [Projection Effects](../concepts/projection-effects.md) — Blue-cloud contamination and surrounding filamentary halos in mocks.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Multiwavelength cluster detection context.

## Limitations & Caveats

- **Bright star mask issue at low redshift:** The default catalog omits the S16A bright star mask because the current mask version adversely affects cluster finding at low redshifts ($z \lesssim 0.4$); an alternative masked catalog is provided for high-redshift ($z \gtrsim 0.4$) studies.[^raw]
- **Deblending in crowded cluster cores:** `hscPipe` deblended magnitudes can suffer significant offsets in crowded cluster centers, requiring the hybrid PSF-matched undeblended aperture-color + $z$-band `cmodel` magnitude workaround.[^raw]
- **Mock red-fraction extrapolation:** The mock completeness and purity estimates extrapolate the \citet{hansen09} red-fraction relation from $0.1 \le z \le 0.3$ up to $z = 1.2$, and populate halos from the richest CAMIRA clusters (which may overestimate the bright end of low-mass cluster luminosity functions).[^raw]
- **Mock field repetition and gaps:** Repeating the COSMOS field footprint in mock patches does not fully capture cosmic variance of large-scale structure, and vertical mask stripes in the COSMOS field make mock completeness estimates conservative.[^raw]
- **Partial text availability:** Middle sections of the manuscript (Sections 3.2–6 and Appendices 1–2) were truncated in the provided source extract, limiting detailed quantitative extraction from those sections.

## Key Figures

- `fig1.eps` — Redshift distribution of all spectroscopic galaxies and the red-sequence subsample after color cuts.[^raw]
- `fig2.eps` — Colors ($g-r$, $r-i$, $i-z$, $z-y$) of a 5% subsample of spectroscopic galaxies versus redshift with the color-cut boundaries.[^raw]
- `fig3.eps` — Sky distribution of the HSC Wide S16A clusters, planned HSC Wide footprint, and X-ray comparison clusters.[^raw]
- `fig4.eps` — Distribution of the 1921 HSC Wide S16A clusters in the $\hat{N}_{\rm mem}$–$z_{\rm cl}$ plane ($0.1 < z_{\rm cl} < 1.1$, $\hat{N}_{\rm mem} > 15$).[^raw]
- `fig5.eps` — Present in raw directory (caption truncated in provided text).
- `fig6.eps` — Present in raw directory (caption truncated in provided text).
- `fig10.eps` — Present in raw directory (caption truncated in provided text).
- `fig11.eps` — Present in raw directory (caption truncated in provided text).
- `fig12.eps` — Present in raw directory (caption truncated in provided text).
- `fig13.eps` — Present in raw directory (caption truncated in provided text).
- `fig14.eps` — Present in raw directory (caption truncated in provided text).
- `fig15.eps` — Comparison of cluster photometric redshifts $z_{\rm cl}$ between catalogs with and without the bright star mask.[^raw]
- `fig16.eps` — Comparison of richness $\hat{N}_{\rm mem}$ between catalogs with and without the bright star mask.[^raw]
- `fig17.eps` — Comparison of clusters used to populate mock halos between the default CAMIRA set (35 clusters) and the X-ray-matched test set (25 clusters).[^raw]
- `fig18.eps` — Spatial distribution of field and cluster galaxies in an example mock galaxy catalog across three redshift slices.[^raw]

[^raw]: Oguri, Masamune (2018). "An optically-selected cluster catalog at redshift 0.1 &lt; z &lt; 1.1 from the Hyper Suprime-Cam Subaru Strategic Program S16A data." 2018PASJ...70S..20O.
