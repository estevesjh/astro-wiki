---
type: Source
title: "Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear"
description: "DES Year 1 cosmic shear analysis of 26 million galaxies over 1321 deg^2, constraining S_8 = 0.782^{+0.027}_{-0.027} in flat LCDM and w = -0.95^{+0.33}_{-0.39} in wCDM."
tags: ["weak-lensing", "cosmic-shear", "cosmology"]
aliases: ["2018PhRvD..98d3528T", "1708.01538"]
bibcode: "2018PhRvD..98d3528T"
arxiv: "1708.01538"
doi: "10.1103/PhysRevD.98.043528"
year: 2018
first_author: "Troxel, M. A."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PhRvD..98d3528T"
sources:
  - id: "raw"
    resource: "../../raw/2018PhRvD..98d3528T"
    title: "Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear"
    author: "human:troxel"
    last_modified: "2018-01-01T00:00:00Z"
---

# Troxel (2018): Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear

## Summary
Troxel et al. (2018) present the [DES Year 1](../entities/des-y1.md) [Cosmic Shear](../concepts/cosmic-shear.md) cosmology analysis using 26 million galaxies over $1321\ \mathrm{deg}^2$ of the southern sky, achieving the most significant cosmic shear measurement in a galaxy survey to date.[^raw] The analysis constrains cosmological parameters in both flat $\Lambda$CDM and $w$CDM models while also varying the neutrino mass density.[^raw]

To ensure robustness against systematic uncertainties, the authors cross-check their results using two independent shape measurement and calibration pipelines ([METACALIBRATION](../entities/metacalibration.md) and **IM3SHAPE** (`entities/im3shape`, candidate)), two independent [Photometric Redshifts](../concepts/photometric-redshifts.md) calibration methods (including clustering cross-correlations), and two independently developed parameter inference pipelines ([CosmoSIS](../entities/cosmosis.md) and [CosmoLike](../entities/cosmolike.md)).[^raw] They also validate covariance matrix components using ray-traced $N$-body mock catalogs, lognormal simulations, and jackknife measurements on the data.[^raw]

The DES Y1 cosmic shear constraints agree well with previous cosmic shear measurements from KiDS-450 ([Kilo-Degree Survey (KiDS)](../entities/kids.md)) and DES Science Verification (SV), and show no evidence of disagreement with [Planck](../entities/planck.md) CMB data or preference for $w \ne -1$ from cosmic shear alone.[^raw] The analysis also constrains [Intrinsic Alignments](../concepts/intrinsic-alignments.md), finding evidence for tidal alignment in the fiducial model and a tentative indication of quadratic tidal torquing alignment in an extended mixed-alignment model.[^raw]

## Key Claims & Measurements
- **Galaxy sample & footprint:** 26 million source galaxies across $1321\ \mathrm{deg}^2$ of the southern sky in DES Y1.[^raw]
- **Flat $\Lambda$CDM constraint:** $S_8 = 0.782^{+0.027}_{-0.027}$ at 68% CL, corresponding to a 3.5% fractional uncertainty and a factor of 3 improvement in constraining power over DES SV.[^raw]
- **$w$CDM constraint:** $S_8 = 0.777^{+0.036}_{-0.038}$ (4.8% fractional uncertainty) and dark energy equation-of-state parameter $w = -0.95^{+0.33}_{-0.39}$ at 68% CL, with no evidence preferring $w \ne -1$ from cosmic shear alone.[^raw]
- **Neutrino mass density:** Varying the neutrino mass density yields no constraint beyond the assumed prior.[^raw]
- **Consistency across probes:** Constraints are consistent with KiDS-450 and DES SV cosmic shear results, and show no disagreement with Planck CMB data.[^raw]
- **Intrinsic alignment (fiducial & extended models):** The measured fiducial tidal alignment amplitude agrees with the extrapolated prediction $A \approx 0.5$ at $z_{\rm piv} = 0.62$.[^raw] In the extended mixed-alignment model, the tidal torque amplitude is $A_2 = -0.9$ (nonzero at 84% CL) with power-law redshift index $\eta_2 = 0.4$ (consistent with zero at $1\sigma$), while the tidal alignment component $A_1$ is nonzero at 79% CL in the quoted model comparison.[^raw]

## Key Equations & Formalism
*Note: The middle sections of the paper containing the explicit displayed equations were not included in the provided text excerpt; only the mathematical formalism and parameters explicitly present in the available text are summarized below.*[^raw]

- **Intrinsic alignment parameterization:** The fiducial model parameterizes intrinsic alignments via an overall tidal alignment amplitude $A$ (or $A_1$ in the mixed-alignment model) and redshift-evolution power-law index $\eta$ around pivot redshift $z_{\rm piv} = 0.62$, or via per-redshift-bin amplitudes $A_i$.[^raw]
- **Mixed alignment (TA + TT) model:** Extends the linear tidal alignment (TA) amplitude $A_1$ with a quadratic tidal torquing (TT) amplitude $A_2$ and power-law redshift evolution $\eta_2$, using the sign convention where positive $A_1, A_2$ correspond to galaxy alignment toward overdense regions and a negative GI term.[^raw]
- **Cosmological parameterization:** Constrains the clustering amplitude parameter $S_8$ and dark energy equation of state $w$ in flat $\Lambda$CDM ($w = -1$) and $w$CDM models with varying neutrino mass density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Weak-lensing clustering amplitude parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $A$ | Fiducial intrinsic alignment amplitude | dimensionless |
| $A_1$ | Tidal alignment (TA) intrinsic alignment amplitude | dimensionless |
| $A_2$ | Tidal torquing (TT) intrinsic alignment amplitude | dimensionless |
| $A_i$ | Per-redshift-bin intrinsic alignment amplitude | dimensionless |
| $\eta$ | Power-law redshift evolution index for fiducial IA | dimensionless |
| $\eta_2$ | Power-law redshift evolution index for tidal torquing ($A_2$) | dimensionless |
| $z_{\rm piv}$ | Pivot redshift for intrinsic alignment scaling ($z_{\rm piv} = 0.62$) | dimensionless |
| $n(z)$ | Source galaxy redshift distribution | $\mathrm{redshift}^{-1}$ (normalized) |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — source shape catalogs covering 26 million galaxies over $1321\ \mathrm{deg}^2$.[^raw]
- [METACALIBRATION](../entities/metacalibration.md) — primary shape measurement and shear calibration method.[^raw]
- **IM3SHAPE** (`entities/im3shape`, candidate) — second independent shape measurement and calibration method used for robustness checks.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — parameter inference pipeline.[^raw]
- [CosmoLike](../entities/cosmolike.md) — second independent parameter inference pipeline validated against CosmoSIS.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — external cosmic shear dataset (KiDS-450) processed with [THELI](../entities/theli.md), **Astro-WISE** (`entities/astro-wise`, candidate), and [lensfit](../entities/lensfit.md), used for comparison.[^raw]
- [Planck](../entities/planck.md) — CMB dataset compared against DES Y1 cosmic shear constraints.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent survey and collaboration (including DES SV comparison).[^raw]
- [DES Year 1](../entities/des-y1.md) — primary survey data release analyzed in this work.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — external weak-lensing survey (KiDS-450) used for consistency checks.[^raw]
- [Planck](../entities/planck.md) — CMB experiment compared for cosmological parameter consistency.[^raw]
- [METACALIBRATION](../entities/metacalibration.md) — shear measurement and calibration pipeline.[^raw]
- **IM3SHAPE** (`entities/im3shape`, candidate) — independent shear measurement pipeline.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — cosmological parameter inference pipeline.[^raw]
- [CosmoLike](../entities/cosmolike.md) — independent cosmological parameter inference pipeline.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary cosmological observable measured from 26 million DES Y1 galaxies.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — comparison of DES Y1 and KiDS-450 $S_8$ constraints with Planck CMB predictions, finding no disagreement.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$CDM constraint $w = -0.95^{+0.33}_{-0.39}$ from cosmic shear alone.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — modeling and constraints on tidal alignment ($A_1$) and quadratic tidal torquing ($A_2$).[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — source $n(z)$ calibration using two independent methods, including clustering cross-correlations, and degeneracy with IA redshift evolution $\eta$.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — validation of covariance matrix components via $N$-body ray-traced mocks, lognormal simulations, and data jackknife measurements.[^raw]

## Limitations & Caveats
- Cosmic shear alone places no constraint on the neutrino mass density beyond the assumed prior and shows no preference for $w \ne -1$.[^raw]
- The inferred IA redshift-evolution parameters ($\eta$ or $A_i$) capture both true redshift evolution and redshift-dependent luminosity and galaxy-type evolution of the source sample.[^raw]
- IA redshift evolution $\eta$ is partially degenerate with the assumed source redshift distribution $n(z)$ and can absorb systematics in $n(z)$.[^raw]
- Hydrodynamic simulations disagree on the sign/behavior of spiral galaxy intrinsic alignments (radial vs. tangential alignment), making the tentative $A_2$ detection sensitive to future modeling and data improvements.[^raw]
- Covariance validation relies on a limited number of $N$-body mock catalogs with ray-traced shear supplemented by lognormal simulations and jackknife tests.[^raw]

## Key Figures
- `ia_alpha.pdf` — constraints on the intrinsic alignment amplitude $A$ ($A_1$ for tidal alignment across four models, and $A_2$ for tidal torquing in the mixed alignment model) as a function of redshift.[^raw]
- `all_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `cov2.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `fiducial_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `fiducial_wcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `footprint.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `ia_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `nofz.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `nosys_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `pz_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `scales_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `shearpipeline_lcdm.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `table_1d.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `table_fig.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]
- `v02_ep.pdf` — figure in raw archive (caption not included in the provided text excerpt).[^raw]

[^raw]: Troxel, M. A. (2018). "Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear." 2018PhRvD..98d3528T.
