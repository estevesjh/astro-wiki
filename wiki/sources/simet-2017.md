---
type: Source
title: "Weak lensing measurement of the mass-richness relation of SDSS redMaPPer clusters"
description: "Weak lensing mass calibration of 5,570 SDSS DR8 redMaPPer galaxy clusters at 0.1 <= z <= 0.33, yielding a 7% normalization uncertainty and detailed systematics budget."
tags: ["cluster-cosmology", "weak-lensing", "mass-richness-relation", "author-selection"]
author_selection: true
aliases: ["2017MNRAS.466.3103S", "1603.06953"]
bibcode: "2017MNRAS.466.3103S"
arxiv: "1603.06953"
doi: "10.48550/arXiv.1603.06953"
year: 2017
first_author: "Simet, Melanie"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:35Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.466.3103S"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.466.3103S"
    title: "Weak lensing measurement of the mass-richness relation of SDSS redMaPPer clusters"
    author: "human:simet"
    last_modified: "2017-01-01T00:00:00Z"
---

# Simet (2017): Weak lensing measurement of the mass-richness relation of SDSS redMaPPer clusters

## Summary
This work measures the weak gravitational lensing mass–richness relation for 5,570 galaxy clusters from the Sloan Digital Sky Survey Data Release 8 (SDSS DR8) redMaPPer v5.10 catalogue spanning $0.1 \le z \le 0.33$ and richness $20 < \lambda < 140$, assuming a fiducial flat $\Lambda$CDM cosmology with $\Omega_m = 0.3$, $\sigma_8 = 0.8$, and $h_{100} = 1$.[^raw] The stacked excess surface mass density $\Delta\Sigma(R)$ is measured across four richness bins and two redshift bins (eight bins total) using 39 million background source galaxies from the SDSS re-Gaussianization shear catalogue with ZEBRA photometric redshifts.[^raw]

The authors model the lensing signal with a varying mass–concentration relation, scatter in the mass–richness and mass–concentration relations, and cluster miscentering, while testing the modeling framework on $N$-body simulations.[^raw] They characterize a broad suite of systematic uncertainties—including shear calibration errors, photometric redshift biases, member-galaxy dilution (corrected via a boost factor $C(R)$), source obscuration, magnification bias, mass profile assumptions, halo triaxiality, and projection effects—and perform a null test comparing lensing signals from two independently developed shear and photometric redshift catalogues.[^raw]

## Key Claims & Measurements
- **Sample:** 5,570 SDSS DR8 redMaPPer v5.10 clusters over $\sim 10,000\ \mathrm{deg}^2$ of BOSS imaging ($i < 21$), divided into 4 richness bins ($[20,30)$, $[30,40)$, $[40,55)$, $[55,140)$) and 2 redshift bins ($[0.1,0.2)$, $[0.2,0.33)$).[^raw]
- **Mass–richness normalization:** At pivot richness $\lambda = 40$, $\log_{10}[M_{200m}/(h^{-1} M_\odot)] = 14.344 \pm 0.021\ \mathrm{(statistical)} \pm 0.023\ \mathrm{(systematic)}$, corresponding to a 7% calibration uncertainty and $M = (2.21 \pm 0.15) \times 10^{14}\ h^{-1} M_\odot$.[^raw]
- **Mass–richness slope:** Power-law index $\alpha = 1.33^{+0.09}_{-0.10}$ ($1\sigma$).[^raw]
- **Cosmology scaling of normalization:** Near $\Omega_m = 0.3$, the normalization scales linearly as $\log_{10} M_0 = 14.344 - 0.706(\Omega_m - 0.3)$.[^raw]
- **Boost factor:** The multiplicative dilution correction $C(R)$ in the innermost fitted radial bin ranges from $1.2$–$1.4$ in the lower-redshift bins and $1.4$–$1.7$ in the higher-redshift bins.[^raw]
- **Miscentering:** Mean catalog centering probabilities $\Pcen$ range from $0.87$ to $0.90$ across the 8 bins; the lensing-weighted average $R_\lambda = 0.79$ gives a miscentering scale $R_{\mathrm{mis}} = 0.29 \pm 0.06\ h^{-1}\ \mathrm{Mpc}$ ($0.43 \pm 0.09\ h^{-1}\ \mathrm{Mpc}$ for $10^{14}\ M_\odot$ halos), and ignoring centering shifts the slope by $0.3\sigma$ toward higher values.[^raw]
- **Literature comparisons:** Consistent with previous SDSS weak lensing, velocity dispersion ($M_{200c} = (1.60 \pm 0.11) \times 10^{14}\ M_\odot$ at $\lambda = 30$ with $h=0.7$), and DES-SPT SZ calibrations ($M_{500c} = (2.2 \pm 0.15) \times 10^{14}\ h^{-1} M_\odot$ at $\lambda = 66.1$, $1.6\sigma$ agreement in amplitude and $2\sigma$ in slope).[^raw]

## Key Equations & Formalism
- **Tangential shear and critical surface mass density:**
  $$\gamma_t(R) = \frac{\bar{\Sigma}(<R) - \bar{\Sigma}(R)}{\Sigma_{\mathrm{cr}}(z_l,z)}, \qquad \Sigma_{\mathrm{cr}}(z_l, z) = \frac{c^2}{4\pi G} \frac{D_A(z)}{D_A(z_l)D_A(z_l,z)}$$
  where $R$ is the physical projected separation, $\bar{\Sigma}(<R)$ and $\bar{\Sigma}(R)$ are the mean interior and annular surface mass densities, $z_l$ and $z$ are the lens and source redshifts, and $D_A$ denotes angular diameter distance.[^raw]
- **Stacked excess surface mass density estimator:**
  $$\widehat{\Delta\Sigma}(R) = C(R) \frac{\sum_{i,j} w_{ij} \Sigma_{\mathrm{cr},ij}\gamma_{t,i}}{\sum_{i,j} w_{ij}}$$
  where $i$ indexes background source galaxies, $j$ indexes lens clusters, $C(R)$ is the boost factor, and $w_i = \Sigma_{\mathrm{cr}}^{-2} w_{i,\mathrm{shape}}$ with $w_{i,\mathrm{shape}} = 1/(\sigma_{\mathrm{int}}^2 + \sigma_i^2)$ combines geometric lensing efficiency and shape-noise weights.[^raw]
- **Boost factor for member-galaxy dilution:**
  $$C(R) = \frac{N_{\mathrm{rand}}}{N}\frac{\sum_{i,j} w_{ij}}{\sum_{k,l} w_{kl}}$$
  where $N$ is the number of lens clusters and $N_{\mathrm{rand}}$ is the number of random points ($N_{\mathrm{rand}}/N \sim 22$), with $k,l$ indexing sources around random points.[^raw]
- **Calibrated mass–richness scaling relation:**
  $$\langle M_{200m} | \lambda \rangle = 10^{14.344 \pm 0.021\ \mathrm{stat.}\pm 0.023\ \mathrm{sys.}} \left(\frac{\lambda}{40}\right)^{1.33^{+0.09}_{-0.10}}$$
  giving the mean cluster mass $M_{200m}$ at optical richness $\lambda$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical richness (summed membership probability) | dimensionless |
| $R$ | Projected physical separation from cluster center | $h^{-1}\ \mathrm{Mpc}$ (physical) |
| $\Delta\Sigma(R)$ | Excess surface mass density, $\bar{\Sigma}(<R) - \bar{\Sigma}(R)$ | $h\ M_\odot\ \mathrm{pc}^{-2}$ |
| $\Sigma_{\mathrm{cr}}(z_l, z)$ | Critical surface mass density for lens $z_l$ and source $z$ | $h\ M_\odot\ \mathrm{pc}^{-2}$ |
| $\gamma_t(R)$ | Tangential lensing shear | dimensionless |
| $C(R)$ | Boost factor correcting for cluster member dilution | dimensionless |
| $w_i$ | Optimal inverse-variance lensing weight, $\Sigma_{\mathrm{cr}}^{-2}(\sigma_{\mathrm{int}}^2 + \sigma_i^2)^{-1}$ | $(\Sigma_{\mathrm{cr}})^{-2}$ |
| $M_{200m}$ | Halo mass within radius enclosing $200\times$ mean matter density | $h^{-1}\ M_\odot$ |
| $M_0$ | Pivot mass normalization at $\lambda = 40$ | $h^{-1}\ M_\odot$ |
| $\alpha$ | Power-law slope of the mass–richness relation | dimensionless |
| $R_\lambda$ | Self-consistently computed cluster richness radius | $h^{-1}\ \mathrm{Mpc}$ |
| $\Pcen$ | Mean fraction of correctly centered clusters in a bin | dimensionless |
| $R_{\mathrm{mis}}$ | Characteristic cluster miscentering offset scale | $h^{-1}\ \mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 5-band ($ugriz$) imaging over $\sim 10,000\ \mathrm{deg}^2$ (BOSS footprint) for clusters and $\sim 9,000\ \mathrm{deg}^2$ (39 million galaxies) for weak lensing shapes.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — v5.10 optical cluster catalog and random point generator applied to SDSS DR8.[^raw]
- [re-Gaussianization / GalSim](../entities/galsim.md) — PSF-corrected shape measurement algorithm used to construct the SDSS DR8 shear catalogue ($e_{\mathrm{rms}} = 0.365$).[^raw]
- **ZEBRA** (`entities/zebra`, candidate) — Template-fitting photometric redshift code used for background source galaxies.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging, cluster, and weak lensing shear dataset (DR8).
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder whose mass–richness relation is calibrated.
- [Dark Energy Survey (DES)](../entities/des.md) — Science Verification redMaPPer comparison sample and future survey context.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster catalog used in the Saro et al. (2015) DES comparison.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming photometric survey context.
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Cited for cluster abundance cosmology motivation.

## Concepts Covered
- [Weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Stacked $\widehat{\Delta\Sigma}(R)$ estimator with boost factor $C(R)$ and random-point subtraction.
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Primary measurement of $\langle M_{200m} | \lambda \rangle$ normalization and slope.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — redMaPPer $\lambda$ definition and self-consistent radius $R_\lambda$.
- [Cluster miscentering](../concepts/miscentering.md) — Modeled with redMaPPer $\Pcen$ priors and Rayleigh offset distribution $R_{\mathrm{mis}}$.
- [Projection effects](../concepts/projection-effects.md) — Accounted for in the systematic error budget on the mass–richness calibration.
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivation and $\Omega_m$ dependence of the calibrated mass normalization.

## Limitations & Caveats
- The mass–concentration relation amplitude $c_0$ is allowed to float in the fit, but projection effects, halo triaxiality, and miscentering are not calibrated for $c_0$, so compact/triaxial selection can bias $c_0 > 1$.[^raw]
- Miscentering parameters are largely prior-dominated because weak lensing alone has limited constraining power due to degeneracies with other profile-shape parameters.[^raw]
- Comparing the SDSS mass–richness relation to DES-SPT assumes no systematic offset in $\lambda$ between SDSS and DES imaging, which is not directly testable within this analysis.[^raw]
- Background photometric redshift errors prevent achieving the theoretically optimal lensing weights, and $\sim 10\%$ of starburst-type galaxies had to be removed from the ZEBRA source catalog as unreliable.[^raw]

## Key Figures
- `fig-1.pdf` — Figure 1 from the source paper (caption not present in the extracted text excerpt).[^raw]
- `fig-2.pdf` — Figure 2 from the source paper (caption not present in the extracted text excerpt).[^raw]
- `fig-3.pdf` — Figure 3 from the source paper (caption not present in the extracted text excerpt).[^raw]
- `fig-4.pdf` — Figure 4 from the source paper (caption not present in the extracted text excerpt).[^raw]

[^raw]: Simet, Melanie (2017). "Weak lensing measurement of the mass-richness relation of SDSS redMaPPer clusters." 2017MNRAS.466.3103S.
