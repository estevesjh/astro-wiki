---
type: Source
title: "Measurement of the mean central optical depth of galaxy clusters via the pairwise kinematic Sunyaev-Zel'dovich effect with SPT-3G and DES"
description: "Detects the pairwise kinematic Sunyaev-Zel'dovich signal at 4.1 sigma using 24,580 DES Year-3 redMaPPer clusters and SPT-3G CMB maps, inferring a mean cluster optical depth consistent with tSZ-based estimates."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "multiwavelength"]
aliases: ["2023PhRvD.107d2004S", "2207.11937"]
bibcode: "2023PhRvD.107d2004S"
arxiv: "2207.11937"
doi: "10.48550/arXiv.2207.11937"
year: 2023
first_author: "Schiappucci, E."
journal: "Phys. Rev. D"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.107d2004S"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.107d2004S"
    title: "Measurement of the mean central optical depth of galaxy clusters via the pairwise kinematic Sunyaev-Zel'dovich effect with SPT-3G and DES"
    author: "human:schiappucci"
    last_modified: "2023-01-01T00:00:00Z"
---

# Schiappucci (2023): Measurement of the mean central optical depth of galaxy clusters via the pairwise kinematic Sunyaev-Zel'dovich effect with SPT-3G and DES

## Summary
This paper measures the mean central Thomson optical depth of optically selected galaxy clusters using the pairwise kinematic Sunyaev-Zel'dovich (pkSZ) effect by cross-correlating cosmic microwave background (CMB) temperature maps from two years (2019–2020) of SPT-3G observations with the Dark Energy Survey Year-3 (DES-Y3) redMaPPer cluster catalog.[^raw] Over the $\sim 1,400\,\mathrm{deg}^2$ overlap between the two surveys, the baseline sample comprises 24,580 clusters with raw richness $10 \le \tilde{\lambda} \le 60$ and photometric redshifts $z \le 0.8$.[^raw]

Cluster SZ temperatures are extracted using matched filters applied to the 95, 150, and 220 GHz SPT-3G maps assuming an isothermal $\beta = 1$ profile with core radius $\theta_c = 0.5'$, including a minimum-variance multi-frequency filter, a tSZ-nulled filter, and a single-frequency 150 GHz filter.[^raw] The pairwise kSZ signal is reconstructed across eight comoving separation bins from 40 to 300 Mpc and compared against linear-theory pairwise velocity predictions under a Planck 2018 $\Lambda$CDM cosmology, yielding a $4.1\sigma$ detection of the pkSZ effect.[^raw] As an independent cross-check, the mean optical depth is also derived from the thermal SZ (tSZ) signal via a simulation-calibrated $y$--$\tau$ scaling relation, showing agreement at $0.6\sigma$ and demonstrating how joint tSZ+kSZ measurements can break astrophysical degeneracies in kSZ cosmology.[^raw]

## Key Claims & Measurements
- **Pairwise kSZ detection significance:** The pkSZ signal between DES-Y3 redMaPPer cluster pairs is detected at $4.1\sigma$ in SPT-3G CMB temperature maps.[^raw]
- **kSZ-inferred mean optical depth:** The mean central optical depth of the baseline cluster sample inferred from the pairwise kSZ signal is $\bar{\tau}_e = (2.97 \pm 0.73) \times 10^{-3}$.[^raw]
- **tSZ-inferred mean optical depth:** Using a $y$--$\tau$ scaling relation calibrated on $N$-body simulations, the mean optical depth inferred from the tSZ signal is $\bar{\tau}_e = (2.51 \pm 0.55^{\mathrm{stat}} \pm 0.15^{\mathrm{syst}}) \times 10^{-3}$, agreeing with the kSZ measurement at $0.6\sigma$.[^raw]
- **Baseline cluster sample statistics:** After cuts ($z \le 0.8$, $10 \le \tilde{\lambda} \le 60$, $>1^\circ$ from survey edges, and $>10'$ from SPT-3G point sources $\ge 6\,\mathrm{mJy}$ at 150 GHz), the $\sim 1,400\,\mathrm{deg}^2$ overlap contains 24,580 clusters (5,797 in $20 < \tilde{\lambda} < 60$), corresponding to a surface density of $17.6\,\mathrm{clusters/deg}^2$, a mean redshift of $\bar{z} = 0.54$ ($0.52$ for $20 < \tilde{\lambda} < 60$), and typical photometric redshift uncertainty $\sigma_z \sim 0.01(1+z)$.[^raw]
- **SPT-3G map noise and beams:** Coadded 2019–2020 winter temperature maps at 95, 150, and 220 GHz achieve noise levels of $5.0$, $3.9$, and $14.0\,\mu\mathrm{K}\text{-arcmin}$ in $3000 < \ell < 5000$, with Gaussian beam FWHMs of $1.6'$, $1.2'$, and $1.0'$, respectively.[^raw]

## Key Equations & Formalism
- **Single-cluster kSZ temperature shift:**
  $$\frac{\Delta T}{T_{\mathrm{CMB}}}(\hat{\mathbf{r}}_i) = -\tau_{e,i} \frac{\hat{\mathbf{r}}_i \cdot \mathbf{v}_i}{c}$$
  where $\tau_{e,i}$ is the Thomson optical depth of cluster $i$ (valid in the single-scattering regime $\tau_{e,i} \lesssim 0.01$), $\mathbf{v}_i$ is its peculiar velocity, $\hat{\mathbf{r}}_i$ is the line-of-sight unit vector, and $c$ is the speed of light.[^raw]
- **Average pairwise kSZ amplitude:**
  $$T_{\mathrm{pkSZ}}(r) \equiv \bar{\tau}_e \frac{v_{12}(r)}{c} T_{\mathrm{CMB}}$$
  where $\bar{\tau}_e$ is the sample mean optical depth and $v_{12}(r)$ is the mean pairwise velocity of cluster pairs at comoving separation $r$ (negative when clusters fall toward each other).[^raw]
- **Linear-theory mean pairwise velocity:**
  $$v_{12}(r, a) \approx -\frac{2}{3} a H(a) f(a) r \frac{b \bar{\xi}(r)}{1 + b^2 \xi(r)}$$
  where $a$ is the scale factor, $H(a)$ is the Hubble parameter, $f(a) \equiv \mathrm{d}\ln D / \mathrm{d}\ln a$ is the linear growth rate, $b$ is the mass-averaged halo bias, $\xi(r)$ is the two-point matter correlation function, and $\bar{\xi}(r)$ is its average over a comoving sphere of radius $r$.[^raw]
- **Pairwise kSZ estimator:**
  $$\hat{T}_{\mathrm{pkSZ}}(r) = -\frac{\sum_{i<j, r} \left[T(\hat{\mathbf{n}}_i) - T(\hat{\mathbf{n}}_j)\right] c_{ij}}{\sum_{i<j, r} c_{ij}^2}$$
  where $T(\hat{\mathbf{n}}_i)$ is the matched-filtered CMB temperature at cluster $i$ and $c_{i j} = \hat{\mathbf{r}}_{ij} \cdot (\hat{\mathbf{r}}_i + \hat{\mathbf{r}}_j)/2$ projects the pair separation vector $\hat{\mathbf{r}}_{ij} = \hat{\mathbf{r}}_i - \hat{\mathbf{r}}_j$ onto the line of sight.[^raw]
- **Multi-frequency matched filter and projected cluster profile:**
  $$\boldsymbol{\Psi}(\nu, \mathbf{k}) = \sigma_{\boldsymbol{\Psi}}^2 \mathbf{N}^{-1}(\nu, \mathbf{k}) \cdot \mathbf{S}_{\mathrm{filt}}(\nu, \mathbf{k}), \qquad T(\theta) = T_0 \left(1 + \theta^2 / \theta_c^2\right)^{-1}$$
  where $\mathbf{N}(\nu, \mathbf{k})$ is the stationary $N_\nu \times N_\nu$ frequency noise covariance matrix, $\mathbf{S}_{\mathrm{filt}}(\nu, \mathbf{k})$ is the beam- and filter-convolved isothermal $\beta = 1$ profile with core radius $\theta_c = 0.5'$, and $\sigma_{\boldsymbol{\Psi}}^2$ is the variance of the filtered map.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\tau_{e,i}$, $\bar{\tau}_e$ | Thomson optical depth of cluster $i$ and sample mean central optical depth | dimensionless |
| $T_{\mathrm{pkSZ}}(r)$ | Mean pairwise kSZ temperature amplitude at comoving separation $r$ | $\mu\mathrm{K}$ |
| $\hat{T}_{\mathrm{pkSZ}}(r)$ | Pairwise kSZ estimator | $\mu\mathrm{K}$ |
| $v_{12}(r)$ | Mean pairwise velocity of cluster pairs (negative for infall) | $\mathrm{km\,s^{-1}}$ |
| $c_{ij}$ | Geometric projection factor $\hat{\mathbf{r}}_{ij} \cdot (\hat{\mathbf{r}}_i + \hat{\mathbf{r}}_j)/2$ | dimensionless |
| $\tilde{\lambda}$, $\lambda$ | Raw galaxy counts and richness ($\lambda = s\tilde{\lambda}$) | dimensionless |
| $\sigma_z$ | Typical cluster photometric redshift error $\sim 0.01(1+z)$ | dimensionless |
| $\boldsymbol{\Psi}(\nu, \mathbf{k})$ | Multi-frequency matched filter in Fourier space | $\mathrm{K}^{-1}$ / dimensionless weight |
| $\theta_c$ | Isothermal $\beta$-profile angular core radius ($\theta_c = 0.5'$) | arcmin |
| $b$ | Mass-averaged halo bias | dimensionless |
| $f(a)$ | Linear growth rate $\mathrm{d}\ln D / \mathrm{d}\ln a$ | dimensionless |
| $\xi(r)$, $\bar{\xi}(r)$ | Two-point matter correlation function and its sphere-averaged value | dimensionless |

## Data, Mocks & Tools Used
- [SPT-3G](../entities/spt-3g.md) — 2019–2020 winter CMB temperature maps at 95, 150, and 220 GHz over the $\sim 1,500\,\mathrm{deg}^2$ main survey field.[^raw]
- [DES Year 3](../entities/des-y3.md) — Flux-limited optical galaxy cluster catalog extracted over $\sim 5,000\,\mathrm{deg}^2$ using DECam observations.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster-finding algorithm providing cluster positions, photometric redshifts, and richness $\tilde{\lambda}$.[^raw]
- [DECam](../entities/decam.md) — Optical-to-near-infrared imager on the 4-meter Blanco telescope used for DES observations.[^raw]

## Entities Mentioned
- [SPT-3G](../entities/spt-3g.md) — Third-generation camera on the South Pole Telescope providing multi-frequency CMB maps.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical/near-infrared photometric survey overlapping SPT-3G over $\sim 1,400\,\mathrm{deg}^2$.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the flux-limited redMaPPer cluster catalog used in the baseline analysis.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm used to construct the DES-Y3 optical cluster catalog.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Predecessor SPT camera used with DES-Y1 in an earlier $4.2\sigma$ pkSZ detection.[^raw]
- [DES Year 1](../entities/des-y1.md) — Earlier DES cluster catalog used in the SPT-SZ + DES-Y1 pkSZ analysis.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB experiment referenced for the first pkSZ detection (with BOSS DR9) and later SDSS measurements.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy survey (DR9) used in the first pkSZ detection with ACT.[^raw]
- [SDSS](../entities/sdss.md) — Spectroscopic galaxy survey used in later ACT pkSZ measurements.[^raw]
- [Planck](../entities/planck.md) — Source of the fiducial 2018 $\Lambda$CDM cosmological parameters and prior pkSZ measurements with DESI.[^raw]
- [DESI](../entities/desi.md) — Survey whose Legacy Imaging catalog was combined with Planck for $>5\sigma$ pkSZ evidence.[^raw]

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Core physical mechanism probed via both the pairwise kSZ signal and tSZ-based optical depth inference.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical mass proxy $\tilde{\lambda}$ (and $\lambda = s\tilde{\lambda}$) used to define the baseline ($10 \le \tilde{\lambda} \le 60$) and high-richness ($20 < \tilde{\lambda} < 60$) samples.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Underlies using redMaPPer richness $\lambda$ as a low-scatter proxy for cluster mass.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster photo-$z$ uncertainties ($\sigma_z \sim 0.01(1+z)$) suppress the small-scale pkSZ signal and limit detection significance.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Jointly infers $\bar{\tau}_e$ from kSZ and a simulation-calibrated tSZ $y$--$\tau$ scaling relation to break astrophysical degeneracies.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Sensitivity of pkSZ to $f\sigma_8^2$, complementing redshift-space distortions ($f\sigma_8$) to test dark energy and modified gravity.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Contrasted with pkSZ for breaking the $f$--$\sigma_8$ degeneracy and noted as a non-linear contaminant below $r \lesssim 40\,\mathrm{Mpc}$.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmological parameter space targeted by future high-significance pkSZ velocity-field measurements.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Robustness of the pkSZ detection tested using multiple covariance estimation techniques.[^raw]

## Limitations & Caveats
- **Photometric redshift suppression:** Photometric redshift errors ($\sigma_z \sim 0.01(1+z)$) significantly suppress the pkSZ signal on small scales and limit the detection significance compared to spectroscopic samples, preventing substantial S/N gains over SPT-SZ + DES-Y1 despite lower SPT-3G map noise.[^raw]
- **Linear-regime modeling limit:** The analytical pairwise velocity template $v_{12}(r)$ is derived in linear theory, restricting the minimum comoving pair separation to $r \ge 40\,\mathrm{Mpc}$ to avoid non-linearities and redshift-space distortions.[^raw]
- **High-mass and high-redshift cuts:** Clusters with $\tilde{\lambda} > 60$ are excluded due to concern that matched filtering may not completely remove contaminating signals from the most massive clusters, and $z > 0.8$ clusters are excluded due to degrading completeness and photo-$z$ accuracy.[^raw]
- **Astrophysical assumptions in pkSZ modeling:** Relating $T_{\mathrm{pkSZ}}(r)$ to $\bar{\tau}_e v_{12}(r)$ assumes internal cluster gas motions introduce no bias and that individual cluster optical depths are not strongly correlated with their bulk velocities.[^raw]
- **Fixed profile core radius:** The matched filter assumes an isothermal $\beta = 1$ profile with fixed $\theta_c = 0.5'$, and sensitivity to $\theta_c$ was not re-tested on SPT-3G data.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Schiappucci, E. (2023). "Measurement of the mean central optical depth of galaxy clusters via the pairwise kinematic Sunyaev-Zel'dovich effect with SPT-3G and DES." 2023PhRvD.107d2004S.
