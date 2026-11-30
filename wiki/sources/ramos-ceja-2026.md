---
type: Source
title: "The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere"
description: "Constraints on the L_X-T, L_X-M_gas, L_X-Y_X, and M_gas-T X-ray scaling relations, their redshift evolution, and intrinsic scatter for 3061 high-purity galaxy groups and clusters from eRASS1."
tags: ["cluster-cosmology", "xray-scaling-relations", "erosita"]
aliases: ["2026A&A...714A.389R", "2511.14356"]
bibcode: "2026A&A...714A.389R"
arxiv: "2511.14356"
doi: "10.1051/0004-6361/202557632"
year: 2026
first_author: "Ramos-Ceja, M. E."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...714A.389R"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...714A.389R"
    title: "The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere"
    author: "human:ramos-ceja"
    last_modified: "2026-01-01T00:00:00Z"
---

# Ramos-Ceja (2026): The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere

## Summary

This paper presents an analysis of the X-ray scaling relations between intracluster and intragroup medium (ICM and IGrM) observables—specifically soft-band X-ray luminosity ($L_{\mathrm{X}}$), temperature ($T$), gas mass ($M_{\mathrm{gas}}$), and the low-scatter mass proxy $Y_{\mathrm{X}}$—for galaxy groups and clusters detected in the first [SRG/eROSITA](../entities/erosita.md) All-Sky Survey (eRASS1) in the western Galactic hemisphere.[^raw] Starting from the primary eRASS1 cluster catalog of $12,247$ systems, the authors construct a high-purity ($\sim 98\%$) sample of $3061$ galaxy groups and clusters spanning $0.05 < z < 1.07$ and $1.1 \times 10^{13} < M_{500}/M_{\odot} < 1.6 \times 10^{15}$, including $219$ galaxy groups ($M_{500} < 10^{14}~M_{\odot}$), making it the largest sample used in a scaling-relation analysis to date.[^raw]

The modeling framework accounts for the sky-position-dependent eRASS1 selection function derived from digital-twin simulations, the full joint posterior distributions of individual observables from **MBProj2D** (`entities/mbproj2d`, candidate) multi-band imaging fits, and the underlying cosmological cluster abundance via a [Halo Mass Function](../concepts/halo-mass-function.md) convolved with weak-lensing-calibrated mass–observable relations.[^raw] Across the $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$, and $M_{\mathrm{gas}}$–$T$ relations, the inferred slopes deviate significantly from self-similar expectations, supporting the role of nongravitational processes such as AGN feedback, while the redshift evolution remains broadly consistent with self-similar predictions out to $z \sim 1.2$.[^raw] Comparison of the $L_{\mathrm{X}}$–$T$ relation with the [FLAMINGO simulations](../entities/flamingo.md) favors strong or stronger AGN feedback models at $kT > 3$~keV and disfavors the fiducial, weak, and strongest feedback prescriptions.[^raw]

## Key Claims & Measurements

- **Sample construction and purity:** Applying extent likelihood $\mathcal{L}_{\mathrm{ext}} > 12$ ($3414$ systems), $z > 0.05$ (removing $146$), $M_{500} > 1 \times 10^{13}~M_{\odot}$ (removing $4$), and `IN_ZVLIM == TRUE` (excluding $203$) yields $3061$ clusters and groups with $\sim 98\%$ purity, median redshift $z = 0.25$, redshift range $0.05 < z < 1.07$, and mass range $1.1 \times 10^{13} < M_{500}/M_{\odot} < 1.6 \times 10^{15}$ (including $219$ groups below $1 \times 10^{14}~M_{\odot}$).[^raw]
- **Observable constraints:** Within the $3061$-system sample, $1396$ clusters have constrained temperatures, $1663$ have lower limits, and $2$ have upper limits; for $L_{\mathrm{X}}$ and $M_{\mathrm{gas}}$, only $17$ systems have upper-limit estimates while the remainder are constrained.[^raw]
- **Deviations from self-similarity:** The best-fit slopes of $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$, and $M_{\mathrm{gas}}$–$T$ significantly deviate from self-similar predictions (e.g., $3/2$ for $L_{\mathrm{X}}$–$T$ and $1$ for $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$), whereas the redshift evolution exponent $C$ remains consistent with self-similar expectations at the $1$–$3\sigma$ level out to $z \sim 1.2$ (fixing $C$ to its self-similar value shifts slopes by $< 1\sigma$).[^raw]
- **Intrinsic scatter of $L_{\mathrm{X}}$–$T$:** The inferred log-normal intrinsic scatter of $L_{\mathrm{X}}$ at fixed $T$ is $\sim 57\%$, consistent with previous observational studies that include cluster cores.[^raw]
- **Halo mass function sensitivity:** Repeating the $L_{\mathrm{X}}$–$T$ fit using the Despali et al. (2016) halo mass function instead of Tinker et al. (2008) yields $A = 0.42^{+0.02}_{-0.02}$, $B = 2.50^{+0.04}_{-0.04}$, $C = 1.91^{+0.37}_{-0.36}$, and $\sigma_{L_{\mathrm{X}}|T} = 0.57^{+0.03}_{-0.03}$, consistent with the baseline fit.[^raw]
- **External mass-calibration systematics:** Marginalizing over the normalization of the Chiu et al. (2022) $M_{\mathrm{gas}}$–$M$ relation in a robustness test yields $A = 1.006^{+0.006}_{-0.006}$, $B = 1.304^{+0.008}_{-0.008}$, $C = 2.33^{+0.07}_{-0.07}$, and scatter $0.208^{+0.006}_{-0.005}$, shifting the slope $B$ by $\sim 7\sigma$ and $C$ by $<2\sigma$, demonstrating sensitivity to external weak-lensing mass calibration.[^raw]
- **AGN feedback constraints:** For clusters with $kT > 3$~keV, the inferred $L_{\mathrm{X}}$–$T$ relation agrees with the strong and stronger AGN feedback models in [FLAMINGO simulations](../entities/flamingo.md) and disfavors the fiducial, weak, and strongest feedback models, though no model reproduces the relation at lower temperatures.[^raw]

## Key Equations & Formalism

- **Power-law scaling relation with redshift evolution:**
  $$\frac{Y}{Y_{\mathrm{piv}}} = A \left(\frac{X}{X_{\mathrm{piv}}}\right)^{B} \left(\frac{E(z)}{E(z_{\mathrm{piv}})}\right)^{C}$$
  where $Y_{\mathrm{piv}}$, $X_{\mathrm{piv}}$, and $z_{\mathrm{piv}}$ are the pivot values, $A$ is the normalization, $B$ is the slope with respect to $X$, $C$ is the redshift-evolution exponent, and $E(z) = H(z)/H_0$ is the dimensionless Hubble parameter, with log-normal intrinsic scatter $\sigma_{Y|X}$ in natural logarithm.[^raw]

- **Marginalized cluster likelihood incorporating selection and sky position:**
  $$P(\hat{Y}, \hat{X}, I \mid \theta, z, S) = \iint_{Y,X} P(I \mid Y, z, S) \, P(\hat{Y}, \hat{X} \mid Y, X) \, P(Y \mid X, \theta, z) \, P(X \mid z) \, \mathrm{d}Y \, \mathrm{d}X$$
  where $P(I \mid Y, z, S)$ is the simulation-calibrated selection function at sky position $S$, $P(\hat{Y}, \hat{X} \mid Y, X)$ captures correlated measurement uncertainties from the full MBProj2D posteriors, $P(Y \mid X, \theta, z)$ is the log-normal scaling relation with parameters $\theta = (A, B, C, \sigma_{Y|X})$, and $P(X \mid z)$ is the cosmological distribution of $X$ derived from the halo mass function and weak-lensing mass-observable relations.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{\mathrm{X}}$ | Soft-band X-ray luminosity ($0.5$–$2.0~\mathrm{keV}$) within $R_{500}$ | $\mathrm{erg\,s^{-1}}$ |
| $T$, $kT$ | Isothermal ICM/IGrM temperature | $\mathrm{keV}$ |
| $M_{\mathrm{gas}}$ | Gas mass within $R_{500}$ | $M_{\odot}$ |
| $Y_{\mathrm{X}}$ | Low-scatter X-ray mass proxy ($M_{\mathrm{gas}} T$) | $M_{\odot}\,\mathrm{keV}$ |
| $M_{500}$ | Total mass enclosed within $R_{500}$ | $M_{\odot}$ |
| $R_{500}$ | Radius enclosing a mean density of $500\,\rho_{\mathrm{crit}}(z)$ | $\mathrm{Mpc}$ |
| $\mathcal{L}_{\mathrm{ext}}$ | eROSITA X-ray extent likelihood | dimensionless |
| $A$ | Power-law scaling relation normalization at pivot values | dimensionless |
| $B$ | Power-law scaling relation slope with respect to $X$ | dimensionless |
| $C$ | Redshift evolution exponent with $E(z)$ | dimensionless |
| $\sigma_{Y\|X}$ | Log-normal intrinsic scatter of $Y$ at fixed $X$ | natural log (dimensionless) |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used

- [SRG/eROSITA](../entities/erosita.md) — First all-sky survey (eRASS1) western Galactic hemisphere catalog of $3061$ galaxy groups and clusters.[^raw]
- [eSASS](../entities/esass.md) — eROSITA Science Analysis Software System (pipeline version 010, `evtool`, `expmap`) used for event-file reduction, images, and exposure maps.[^raw]
- **MBProj2D** (`entities/mbproj2d`, candidate) — MultiBand Projector 2D forward-modeling MCMC tool used across seven energy bands ($0.3$–$7$~keV) to extract $L_{\mathrm{X}}$, $T$, and $M_{\mathrm{gas}}$ posteriors.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md), [Kilo-Degree Survey (KiDS)](../entities/kids.md), and [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak-lensing shear profiles used to calibrate the $M_{500}$–count-rate scaling relation.[^raw]
- [FLAMINGO simulations](../entities/flamingo.md) — Hydrodynamical simulations with varying AGN feedback prescriptions compared against the inferred $L_{\mathrm{X}}$–$T$ relation.[^raw]
- [Colossus](../entities/colossus.md) and [ChainConsumer](../entities/chainconsumer.md) — Cosmological calculation and MCMC chain visualization packages used in the analysis.[^raw]

## Entities Mentioned

- [SRG/eROSITA](../entities/erosita.md) — Primary X-ray survey instrument and eRASS1/eFEDS datasets.[^raw]
- [eSASS](../entities/esass.md) — X-ray data reduction pipeline.[^raw]
- [Planck Collaboration](../entities/planck.md) — Source of the adopted flat $\Lambda$CDM cosmological parameters ($\Omega_{\mathrm{m}} = 0.3089$, $\sigma_8 = 0.8147$, $H_0 = 67.74~\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $n_{\mathrm{s}} = 0.9667$).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Weak-lensing mass calibration.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Weak-lensing mass calibration.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak-lensing mass calibration.[^raw]
- [FLAMINGO simulations](../entities/flamingo.md) — AGN feedback model comparison for $L_{\mathrm{X}}$–$T$.[^raw]
- [Colossus](../entities/colossus.md) — Python cosmology toolkit.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Use of X-ray scaling relations and low-scatter mass proxies for cosmological inference.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) and Despali et al. (2016) mass functions used to construct $P(X \mid z)$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback and nongravitational processes driving departures from self-similar slopes.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Weak-lensing shear calibration of X-ray count-rate and gas-mass scaling relations.[^raw]
- **X-ray Scaling Relations** (`concepts/xray-scaling-relations`, candidate) — Power-law $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$, and $M_{\mathrm{gas}}$–$T$ relations and their redshift evolution.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Hierarchical likelihood marginalizing over selection effects and correlated MBProj2D posteriors.[^raw]

## Limitations & Caveats

- **Shallow eRASS1 photon counts for temperatures:** Due to shallow exposure, $1663$ of $3061$ systems have only lower limits on $T$ and $2$ have upper limits, requiring full posterior marginalization rather than point estimates; isothermal models and fixed $0.3~Z_{\odot}$ metallicity are assumed in MBProj2D.[^raw]
- **Inability to excise cool cores:** Excluding the central $0.15 R_{500}$ core region—known to drive much of the $\sim 57\%$ intrinsic scatter in $L_{\mathrm{X}}$–$T$—is not possible with the current eRASS1 data quality.[^raw]
- **Fixed cosmology and external calibration systematics:** The likelihood assumes fixed Planck 2016 cosmology (recomputing digital-twin selection functions across cosmologies is computationally prohibitive) and does not propagate uncertainties in the slope of the external Chiu et al. (2022) $M_{\mathrm{gas}}$–$M$ calibration, even though normalization variations can shift $B$ by $\sim 7\sigma$.[^raw]
- **Low-temperature / group regime:** Relative to eFEDS (Bahar et al. 2022), eRASS1 contains fewer low-mass, low-luminosity groups, limiting the ability to uniquely distinguish AGN feedback models below $kT \sim 3$~keV.[^raw]

## Key Figures

- `Mass_distribution_August2025.png` — Distribution of $M_{500}$ masses for the $3061$ eRASS1 clusters and groups, with the median mass indicated.[^raw]
- `Lx_z_distribution.png` — Soft-band X-ray luminosity ($L_{\mathrm{X}}$) versus redshift ($z$) distribution of the eRASS1 sample.[^raw]
- `Lx_vs_T_fit.png`, `Lx_vs_Mgas_fit.png`, `Lx_vs_Yx_fit.png` — Best-fit scaling relations for $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, and $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$ across the eRASS1 sample.[^raw]
- `Lx_vs_T_comparison_literature.png`, `Lx_vs_Mgas_comparison_literature.png`, `Lx_vs_Yx_comparison_literature.png` — Comparisons of the eRASS1 $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, and $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$ relations against prior observational studies.[^raw]
- `Lx_vs_T_comparison_simulations.png` — Comparison of the eRASS1 $L_{\mathrm{X}}$–$T$ scaling relation against FLAMINGO hydrodynamical simulations with different AGN feedback models.[^raw]
- `Lx_T_eRASS1_vs_ALL_B.png`, `Lx_Mgas_eRASS1_vs_ALL_B.png`, `Lx_Yx_eRASS1_vs_ALL_B.png` — Comparison of best-fit power-law slopes $B$ with literature values for $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, and $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$.[^raw]
- `Lx_T_eRASS1_vs_ALL_Sigma.png`, `Lx_Mgas_eRASS1_vs_ALL_Sigma.png`, `Lx_Yx_eRASS1_vs_ALL_Sigma.png` — Comparison of intrinsic scatter $\sigma$ with literature values for $L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, and $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$.[^raw]

[^raw]: Ramos-Ceja, M. E. (2026). "The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere." 2026A&A...714A.389R.
