---
type: Source
title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
description: "Introduces a parameter-free forward analytical model linking line-of-sight richness projection boosts to scale-dependent optical cluster bias and two-halo weak-lensing density profile distortions."
tags: ["cluster-cosmology", "optical-selection-bias", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["Costanzi2026", "2026PhRvD.113j3508C", "2604.05833"]
bibcode: "2026PhRvD.113j3508C"
arxiv: "2604.05833"
doi: "10.48550/arXiv.2604.05833"
year: 2026
first_author: "Costanzi, M."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026PhRvD.113j3508C"
sources:
  - id: "raw"
    resource: "../../raw/2026PhRvD.113j3508C"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi"
    last_modified: "2026-01-01T00:00:00Z"
---

# Costanzi (2026): Forward analytical model for the optical selection bias on galaxy cluster lensing profiles

## Summary

Optically selected galaxy cluster catalogs rely on observed richness $\lambda^{\rm ob}$ as a mass proxy, which is contaminated by foreground and background structures along the line of sight.[^raw] Because the same projected structures that boost $\lambda^{\rm ob}$ also add mass to the projected surface mass density profile $\Sigma(R)$, richness-selected samples preferentially trace overdense lines of sight, biasing cluster weak-lensing profiles high by $10\text{--}20\%$ on scales relevant for mass calibration.[^raw]

Costanzi et al. (2026) present a predictive, free-parameter-free forward analytical framework that self-consistently models this optical selection bias from the underlying cosmology, halo occupation distribution, cluster finder, and survey specifications.[^raw] Building on the richness-projection formalism of Costanzi et al. (2019), the authors express the projection boost $\Delta^{\rm prj} = \lambda^{\rm ob} - \lambda^{\rm tr}$ as a line-of-sight integral over the cluster-halo cross-correlation, introduce a scale-dependent sigmoid parameterization for the optical cluster bias $b_{\lambda^{\rm ob}}(\theta)$ with an exact closed-form inversion for its small-scale amplitude $b^0_{\lambda^{\rm ob}}$, and compute the resulting two-halo density profile $\langle \Sigma^{\rm prj}(R) \rangle$ by integrating off-axis miscentered halo profiles $\Sigma_{\rm mis}$ along the line of sight.[^raw]

Validated against a synthetic [DES Year 3](../entities/des-y3.md)-like cluster catalog constructed from [Buzzard mock galaxy catalogs](../entities/buzzard.md), the model accurately reproduces the dependence of the two-halo profile on $\Delta^{\rm prj}$, the bell-shaped total lensing profile bias peaking near $R \sim 1\,h^{-1}\mathrm{Mpc}$, and its evolution across richness and redshift bins.[^raw] To enable efficient marginalization in cosmological likelihood analyses, the authors also provide a calibrated double power-law approximation to the selection bias profile.[^raw]

## Key Claims & Measurements

- Line-of-sight projection effects bias the stacked density profiles of optically selected clusters high by $10\text{--}20\%$ on scales relevant for weak-lensing mass calibration.[^raw]
- For clusters with $\lambda^{\rm ob} = 20$ at $z^{\rm ob} = 0.5$, the predicted mean optical cluster bias $b_{\lambda^{\rm ob}}$ at $R = 0$ is $2.1$ times larger than the effective mass-weighted bias $b_{\rm eff}$ of a randomly selected sample with the same mass distribution, and remains boosted by $5\%$ on large scales.[^raw]
- The sigmoid transition parameters for $b_{\lambda^{\rm ob}}(\theta)$ are calibrated to $\theta_0 = \theta_\lambda / 2$ and $k = 2.5 / \theta_\lambda$, where $\theta_\lambda = R_\lambda / D_A(z^{\rm ob})$ and $R_\lambda = (\lambda^{\rm ob} / 100)^{0.2}\,h^{-1}\mathrm{Mpc}$.[^raw]
- On large scales, the asymptotic optical cluster bias scales linearly with the fractional projection excess $\delta^{\rm prj}$ as $b^\infty_{\lambda^{\rm ob}} = b_{\rm eff}(\lambda^{\rm ob}, z^{\rm ob}) [1 + 0.13\,\delta^{\rm prj}]$.[^raw]
- Evaluated across the DES Y1/Y3 binning ($\lambda^{\rm ob} > 20$ in $\Delta \lambda^{\rm ob} = [20, 30, 45, 60, \infty]$ and $z^{\rm ob} \in [0.2, 0.65]$ in $\Delta z^{\rm ob} = [0.20, 0.35, 0.50, 0.65]$), the selection distortion is strongest at small projected radii, persists out to $R \simeq 10\,h^{-1}\mathrm{Mpc}$, and produces a bell-shaped total density-profile bias peaking around $R \sim 1\,h^{-1}\mathrm{Mpc}$ (the one-halo to two-halo transition scale).[^raw]
- While both $b_{\lambda^{\rm ob}}$ and $\langle \Sigma^{\rm prj} \rangle$ exhibit mild evolution with richness and redshift (driven by photo-$z$ uncertainty growth with redshift and denser environments around richer systems), the total selection bias ratio shows no clear trend with richness or redshift because two-halo evolution is compensated by one-halo evolution.[^raw]

## Key Equations & Formalism

- **Projection richness boost integral**:
  $$\Delta^{\rm prj}(\lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob}) = \lambda^{\rm ob}-\lambda^{\rm tr} = 2\pi \int dz \frac{dV}{dz\,d\Omega} \int_0^\pi d\theta \sin\theta \int d\lambda \, \rho^{\rm prj}(\lambda,z,\theta \mid \lambda^{\rm ob},z^{\rm ob}) \, n^{\rm prj}(\lambda,z,\theta \mid \lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob})$$
  where $\rho^{\rm prj} = w_z(z, z^{\rm ob}) f_A(\lambda, z, \theta, \lambda^{\rm ob}, z^{\rm ob}) \lambda$ is the richness contamination per projected halo and $n^{\rm prj}$ is the mean projected halo number density.[^raw]

- **Sigmoid optical cluster bias**:
  $$b_{\lambda^{\rm ob}}(\lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob},\theta) = b^0_{\lambda^{\rm ob}}(\lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob}) + \frac{b^\infty_{\lambda^{\rm ob}}(\lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob}) - b^0_{\lambda^{\rm ob}}(\lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob})}{1 + e^{-k(\theta-\theta_0)}}$$
  where $k = 2.5/\theta_\lambda$ and $\theta_0 = \theta_\lambda/2$ control the transition between small-scale ($b^0_{\lambda^{\rm ob}}$) and large-scale ($b^\infty_{\lambda^{\rm ob}}$) bias.[^raw]

- **Closed-form inversion for small-scale bias**:
  $$b^0_{\lambda^{\rm ob}}(\lambda^{\rm ob},\lambda^{\rm tr},z^{\rm ob}) = \frac{(\lambda^{\rm ob}-\lambda^{\rm tr}) - \langle \Delta^{\rm prj}_{\rm bkg} \rangle - b^\infty_{\lambda^{\rm ob}} I_1}{I_2 - I_1}$$
  where $\langle \Delta^{\rm prj}_{\rm bkg} \rangle = \mathcal{P}[1]$, $I_1 = \mathcal{P}[b(M,z)\xi_{\rm NL}(1 + e^{-k(\theta-\theta_0)})^{-1}]$, and $I_2 = \mathcal{P}[b(M,z)\xi_{\rm NL}]$ are projection-weighted line-of-sight integrals.[^raw]

- **Two-halo projected surface mass density profile**:
  $$\langle \Sigma^{\rm prj}(R \mid \lambda^{\rm ob}, z^{\rm ob}) \rangle = \int d\theta \sin\theta \int dz \frac{dV}{dz\,d\Omega} \int dM \, n(M,z) \left[ 1 + b(M,z) b_{\lambda^{\rm ob}}(\lambda^{\rm ob}, z^{\rm ob}, \theta) \xi_{\rm NL}(z, z^{\rm ob}, \theta) \right] \Sigma_{\rm mis}(R \mid M, z, \theta, z^{\rm ob})$$
  where $\Sigma_{\rm mis}$ is the surface mass density contributed at projected radius $R$ by a halo at redshift $z$ and off-axis angular separation $\theta$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda^{\rm ob}$ | Observed optical cluster richness | dimensionless |
| $\lambda^{\rm tr}$ | Intrinsic (true) cluster richness | dimensionless |
| $\Delta^{\rm prj}$ | Projection-induced richness boost ($\lambda^{\rm ob} - \lambda^{\rm tr}$) | dimensionless |
| $z^{\rm ob}$ | Observed cluster redshift | dimensionless |
| $\theta$ | Projected angular separation from target cluster center | rad |
| $R_\lambda$ | Optical cluster radius $(\lambda^{\rm ob}/100)^{0.2}$ | $h^{-1}\mathrm{Mpc}$ |
| $\rho^{\rm prj}$ | Mean richness contamination from a projected halo | dimensionless |
| $w_z(z, z^{\rm ob})$ | Photometric redshift projection kernel | dimensionless |
| $f_A$ | Geometric overlapping aperture area fraction | dimensionless |
| $b_{\lambda^{\rm ob}}$ | Scale-dependent optical cluster clustering bias | dimensionless |
| $b^0_{\lambda^{\rm ob}}, b^\infty_{\lambda^{\rm ob}}$ | Small-scale and large-scale asymptotic optical cluster bias | dimensionless |
| $\delta^{\rm prj}$ | Fractional projection excess relative to a random-selected sample | dimensionless |
| $\langle \Sigma^{\rm prj}(R) \rangle$ | Mean two-halo projected surface mass density profile | $M_\odot\,\mathrm{pc}^{-2}$ |
| $\Sigma_{\rm mis}$ | Miscentered surface mass density of an off-axis projected halo | $M_\odot\,\mathrm{pc}^{-2}$ |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Target survey configuration, richness/redshift binning ($\lambda^{\rm ob} > 20$, $z^{\rm ob} \in [0.2, 0.65]$), and photo-$z$ specifications.[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Synthetic DES Y3-like cluster catalog used to validate $b_{\lambda^{\rm ob}}(\theta)$, $\langle \Sigma^{\rm prj}(R) \rangle$, and total selection bias profiles.[^raw]
- [redMaPPer](../entities/redmapper.md) — Reference optical cluster finder defining $R_\lambda$, percolation, and richness estimation.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute linear and non-linear matter power spectra.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical imaging survey motivating the case study.
- [DES Year 1](../entities/des-y1.md) — Prior cluster cosmology analysis impacted by optical selection bias.
- [DES Year 3](../entities/des-y3.md) — Primary case-study survey configuration and cluster binning.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey used in prior literature to measure large-scale lensing boosts.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation photometric survey subject to projection-induced selection bias.
- [Euclid](../entities/euclid.md) — Space-based photometric survey referenced in the context of cluster cosmology.
- [redMaPPer](../entities/redmapper.md) — Optical cluster-finding algorithm modeled in the case study.
- [WaZP](../entities/wazp.md) — Alternative optical cluster finder using $N_{\rm gals}$ richness.
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — $N$-body simulation mocks used for validation.
- [CAMB](../entities/camb.md) — Cosmological Boltzmann code used for matter power spectra.

## Concepts Covered

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Core subject: forward analytical model for selection bias on cluster lensing profiles.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight interlopers simultaneously boosting $\lambda^{\rm ob}$ and $\Sigma(R)$.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked cluster lensing observable biased by projected structures.
- [Cluster Richness](../concepts/cluster-richness.md) — Decomposition $\lambda^{\rm ob} = \lambda^{\rm tr} + \Delta^{\rm prj}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Convolution $P(\lambda^{\rm ob} \mid M, z)$ linking intrinsic scatter and projection noise.
- [Halo Model](../concepts/halo-model.md) — One-halo plus two-halo decomposition using off-axis projected halo profiles.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Mass weighting $n(M, z)$ in line-of-sight projection integrals.
- [Percolation](../concepts/percolation.md) — Enforces $\rho^{\rm prj} = 0$ for $\lambda \ge \lambda^{\rm ob}$ and $\theta \gtrsim 2\theta_\lambda$.
- [Cluster Miscentering](../concepts/miscentering.md) — Off-axis halo surface density $\Sigma_{\rm mis}$ integrated over projected angles $\theta$.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter inference motivating the double power-law bias template.
- [S_8 Tension](../concepts/s8-tension.md) — Mass calibration bias from unmodeled selection effects distorting $S_8$ constraints.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — External calibration path for $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$.

## Limitations & Caveats

- The analytical model neglects cluster orientation and triaxiality bias as well as concentration bias.[^raw]
- Cluster photometric redshift uncertainties are neglected ($z^{\rm ob} = z^{\rm tr}$), though they can be restored by marginalizing over $P(z^{\rm ob} \mid z^{\rm tr})$.[^raw]
- Cluster miscentering of the target halo itself is neglected in the baseline formulation.[^raw]
- Direct numerical evaluation of the nested projection integrals is computationally expensive for MCMC pipelines, requiring the calibrated double power-law approximation in Appendix B for cosmological inference.[^raw]
- The large-scale bias prescription $b^\infty_{\lambda^{\rm ob}}$ has not been tested across varying cosmologies and may require refinement for precision clustering analyses.[^raw]

## Key Figures

- `Projection_effect_modeling_V2.pdf` — Schematic illustration of how line-of-sight halos contribute both richness $\rho^{\rm prj}_i$ and projected surface mass density $\Sigma(R)$ as a function of redshift and off-axis angle $\theta_i$.[^raw]
- `bsel_lob_ltr_sketch_v2.pdf` — Scale-dependent optical cluster bias $b_{\lambda^{\rm ob}}(R)$ for $\lambda^{\rm ob} = 20, z^{\rm ob} = 0.5$ across $\lambda^{\rm tr}$ values compared to the mean bias and $b_{\rm eff}$.[^raw]
- `large_scale_sel_bias_vs_DBKG_v2.pdf` — Calibration of the large-scale asymptotic optical bias $b^\infty_{\lambda^{\rm ob}}$ as a linear function of the fractional projection excess $\delta^{\rm prj}$.[^raw]
- `SigmaPRJ_profile_lob20_z05_v2.pdf` — Comparison of model predictions and mock measurements for $\langle \Sigma^{\rm prj}(R) \rangle$ across $\lambda^{\rm tr}$ values, richness-selected vs. random-selected samples, and total profile ratios at $\lambda^{\rm ob} = 20, z^{\rm ob} = 0.5$.[^raw]
- `Sigma_profile_lob20_z05.pdf` — Total projected density profile comparison at $\lambda^{\rm ob} = 20, z^{\rm ob} = 0.5$.[^raw]
- `sel_bias_profile_SigmaPRJ_lob_z_bins_v2.pdf` — Richness and redshift evolution of the two-halo component $\langle \Sigma^{\rm prj} \rangle$ and $b_{\lambda^{\rm ob}}/b_{\rm eff}$ relative to a random-selected sample.[^raw]
- `sel_bias_profile_lob_z_bins_v2.pdf` — Optical selection bias on total cluster lensing profiles across DES Y3 richness and redshift bins compared against mock measurements.[^raw]
- `sel_bias_profile_lob_z_bins_vs_powlawfit_small.pdf` — Comparison of the full analytical selection bias profiles with the double power-law fitting function across richness and redshift bins.[^raw]
- `B_sel_wch_wcm_mock_data_v4.pdf` — Mock measurement diagnostics of the scale-dependent optical cluster bias.[^raw]
- `mock_richness_mass_distribution_sketch_v2.pdf` — Illustration of the mock richness-mass distribution and projection scatter.[^raw]

[^raw]: Costanzi, M. (2026). "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles." 2026PhRvD.113j3508C.
