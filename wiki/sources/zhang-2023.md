---
type: Source
title: "Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses"
description: "Quantifies redMaPPer triaxiality orientation selection bias, richness boosting, and stacked weak-lensing mass bias (1-5%) in Buzzard simulations, confirming triaxiality alone does not resolve the DES Y1 low-richness tension."
tags: ["cluster-cosmology", "triaxiality", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2023MNRAS.523.1994Z", "2202.08211"]
bibcode: "2023MNRAS.523.1994Z"
arxiv: "2202.08211"
doi: "10.48550/arXiv.2202.08211"
year: 2023
first_author: "Zhang, Zhuowen"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.523.1994Z"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.523.1994Z"
    title: "Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses"
    author: "human:zhang"
    last_modified: "2023-01-01T00:00:00Z"
---

# Zhang (2023): Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses

## Summary
Using the [Buzzard mock galaxy catalogs](../entities/buzzard.md) and the [redMaPPer cluster finder](../entities/redmapper.md), this study quantifies how dark matter halo triaxiality introduces selection bias in optical cluster samples and propagates into stacked weak-lensing mass calibration.[^raw] By measuring halo shapes with an iterative reduced quadrupole moment tensor and adaptive ellipsoidal envelopes, the author shows that redMaPPer does not bias the intrinsic ellipticity or prolateness distribution of selected halos, but preferentially selects clusters whose major axes are aligned along the line of sight.[^raw]

This orientation bias boosts the observed redMaPPer richness $\lambda$ at fixed halo mass for line-of-sight-oriented clusters, while also altering individual halo excess surface mass density profiles $\Delta\Sigma(R)$ across the one-halo to two-halo transition regime in a "bottleneck" shape modeled with a Cauchy function.[^raw] Testing against miscentering and line-of-sight projection effects reveals a null correlation with orientation bias, demonstrating that triaxiality can be forward-modeled as an independent systematic.[^raw] Combining the richness-boosting and lensing-profile templates in a Fisher matrix forecast yields a $1\text{--}5\%$ positive mass bias that peaks at mid-to-high richness and weakens at low richness, confirming that triaxiality does not fully resolve the [DES Year 1](../entities/des-y1.md) low-richness ($\lambda = 20\text{--}30$) tension.[^raw]

## Key Claims & Measurements
- **Cluster-to-halo matching:** Out of 24,243 initial redMaPPer cluster candidates ($\lambda > 20$, $z < 0.90$) across 18 Buzzard catalogs, 23,658 (97%) are uniquely matched to ROCKSTAR halos ($M_{200b} > 5 \times 10^{13}~h^{-1}M_\odot$), with 63% centered directly on the halo central galaxy.[^raw]
- **Shape convergence and edge bias:** Adaptive ellipsoidal envelope shape measurements converge for 22,790 of the 23,658 matched clusters; fixed spherical envelopes systematically underestimate halo ellipticities (biasing axis ratios $q$ and $s$ high) due to edge bias.[^raw]
- **Orientation vs. ellipticity selection:** redMaPPer preferentially selects halos oriented with their major axis along the line of sight, whereas the prolateness distribution of redMaPPer-selected halos matches that of randomly selected halos overall.[^raw]
- **Richness boost significance:** Modeling the richness–mass relation as log-linear with Poissonian intrinsic scatter, the log-richness amplitude $\ln(A)$ is boosted from the lowest to the highest orientation bin ($\cos i$) at $14\sigma$ significance, while slope and intrinsic scatter show minimal orientation dependence.[^raw]
- **Independence from other systematics:** Triaxiality orientation bias exhibits a null correlation with both cluster miscentering and projection effects (verified in both Buzzard and C19 projection mocks).[^raw]
- **Weak-lensing profile distortion:** The ratio of $\Delta\Sigma(R)$ across orientation bins displays a "bottleneck" shape in the 1-halo to 2-halo transition regime, parameterized by redshift- and mass-dependent Cauchy function templates.[^raw]
- **Total lensing mass bias:** Propagating the triaxiality templates for $\lambda \in [20, 30)$, $[30, 50)$, and $[50, \infty)$ through a Fisher matrix forecast (using `Wu19` lensing covariance at $\{z_l = 0.5, z_s = 1.25\}$ for $M \ge 10^{14}~h^{-1}M_\odot$, removing 35% of clusters below this mass cut) produces a positive mass bias of $1\text{--}5\%$, largest at mid-to-high richness.[^raw]

## Key Equations & Formalism
- **Iterative reduced quadrupole moment tensor:**
  $$\mathcal{M}^{(k)}_{ij} = \frac{1}{N_P^{(k)}}\sum_{p=1}^{N_p^{(k)}} \frac{R_{p,i}^{(k)} R_{p,j}^{(k)}}{\big(R_p^{(k)}\big)^2}$$
  where $R_{p,i}^{(k)}$ and $R_{p,j}^{(k)}$ are the Cartesian coordinate distances of the $p$-th particle among $N_P^{(k)}$ particles inside the envelope at iteration $k$, and $R_p^{(k)}$ is the triaxial radius.[^raw]
- **Triaxial radius:**
  $$R_p^{(k)} = \sqrt{\Bigg(\frac{X_p}{q^{(k-1)}}\Bigg)^2 + \Bigg(\frac{Y_p}{s^{(k-1)}}\Bigg)^2 + Z_p^2}$$
  where $X_p$, $Y_p$, and $Z_p$ are particle distances along the minor ($c$), intermediate ($b$), and major ($a$) axes, with axis ratios $q \equiv c/a$ and $s \equiv b/a$.[^raw]
- **Total lensing mass bias (Fisher forecast):**
  $$\delta M_{\rm total} = \sum_{M,z} P(M,z | \lambda) \left[ \sum_{j,R} (F^{-1})_{ij}(R) \left(\delta\langle\Delta\Sigma\rangle {\rm Cov(\langle\Delta\Sigma\rangle)^{-1}} \frac{\partial \Delta\Sigma}{\partial p_j}\right)\right]$$
  where $P(M,z|\lambda)$ is the mass-redshift probability distribution in richness bin $\lambda$, $F_{ij}$ is the Fisher matrix, $\delta\langle\Delta\Sigma\rangle$ is the fractional lensing profile bias, and $p_j$ are the halo model parameters (mass and concentration).[^raw]
- **Mass–concentration relation:**
  $$c_{200b} = \frac{c_0}{1+z}\Big(\frac{M}{M_0}\Big)^{-\beta}$$
  with $c_0 = 4.6$ at $z = 0.22$ and $\beta = 0.13$ from Mandelbaum et al. (2008).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical richness | dimensionless |
| $M_{200b}$ | Halo mass within $200\times$ mean matter density | $h^{-1}M_\odot$ |
| $R_{\rm vir}$ | Halo virial radius | $h^{-1}\mathrm{Mpc}$ |
| $q, s$ | Minor-to-major ($c/a$) and intermediate-to-major ($b/a$) axis ratios | dimensionless |
| $\cos i$ | Cosine of halo major-axis inclination angle to the line of sight | dimensionless |
| $\mathcal{M}_{ij}^{(k)}$ | Reduced quadrupole moment tensor at iteration $k$ | dimensionless |
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $h~M_\odot~\mathrm{pc}^{-2}$ (projected) |
| $\delta\langle\Delta\Sigma\rangle$ | Bias in stacked excess surface mass density | fractional / profile difference |
| $\delta M_{\rm total}$ | Total inferred cluster mass bias | $h^{-1}M_\odot$ or fractional |
| $c_{200b}$ | Halo concentration parameter relative to $200\rho_m$ | dimensionless |
| $z_\lambda$ | redMaPPer cluster photometric redshift | dimensionless |

## Data, Mocks & Tools Used
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Suite of 18 N-body lightcone catalogs ($\Omega_m = 0.283$, $H_0 = 70~\mathrm{km~s^{-1}~Mpc^{-1}}$) across three resolution boxes ($z \in [0.0, 0.34)$, $[0.34, 0.90)$, $[0.90, 2.35)$) used to quantify redMaPPer selection and lensing biases.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical red-sequence cluster finder applied to Buzzard to construct the $\lambda > 20$, $z < 0.90$ cluster sample.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Halo finder defining $M_{200b}$ dark matter halos in Buzzard.[^raw]
- **ADDGALS** (`entities/addgals`, candidate) — Empirical galaxy-assignment algorithm populating Buzzard dark matter particles with galaxies.[^raw]
- **L-Gadget2** (`entities/l-gadget2`, candidate) — N-body simulation code used to evolve Buzzard dark matter particles.[^raw]
- **cluster_toolkit** (`entities/cluster-toolkit`, candidate) — Software package used to compute $\Delta\Sigma(R)$ model profiles and derivatives for the Fisher forecast.[^raw]
- **Aardvark simulations** (`entities/aardvark`, candidate) — Referenced simulation used in Farahi et al. (2016) to cross-check the halo-cluster matching algorithm.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — 5,000 $\mathrm{deg}^2$ optical imaging survey using the 4-m Blanco Telescope and DECam, motivating the cluster cosmology systematics study.
- [DES Year 1](../entities/des-y1.md) — First-year DES cluster cosmology and weak-lensing analysis whose low-richness ($\lambda = 20\text{--}30$) tension and 2% triaxiality systematic are directly tested.
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Primary DES-like mock catalog suite analyzed in this work.
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder whose orientation selection bias is modeled.
- **Aardvark simulations** (`entities/aardvark`, candidate) — Simulation suite used for prior matching validation.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation via halo mass function sensitivity to $\Omega_m$, $\sigma_8$, and $w$, and impact of triaxiality on DES Y1 tension.
- [Cluster Richness](../concepts/cluster-richness.md) — Orientation-dependent boosting of redMaPPer $\lambda$ ($\ln A$ boosted at $14\sigma$).
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Log-linear $P(\lambda|M,z)$ modeling with Poissonian intrinsic scatter across $\cos i$ bins.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Preferential selection of line-of-sight-oriented triaxial halos by redMaPPer.
- [Stacked Cluster Weak Lensing (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Cauchy-modeled bottleneck distortion of $\Delta\Sigma(R)$ and $1\text{--}5\%$ mass bias in stacked lensing.
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo surface mass density regimes affected by halo triaxiality.
- [Miscentering](../concepts/miscentering.md) — Tested for correlation with halo orientation bias and found to have null correlation (37% miscentered in Buzzard).
- [Projection Effects](../concepts/projection-effects.md) — Tested for correlation with halo orientation bias in Buzzard and C19 mocks, finding null correlation.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cosmological probe underpinning cluster abundance inference.

## Limitations & Caveats
- The analysis relies on a single mock suite (Buzzard), and redMaPPer selection effects depend on the fidelity of the ADDGALS galaxy–halo connection and red-sequence model relative to the real universe.[^raw]
- The `Wu19` lensing covariance matrix is only valid for $M \ge 10^{14}~h^{-1}M_\odot$, requiring the lowest mass bin $[5 \times 10^{13}, 10^{14})~h^{-1}M_\odot$ (35% of the redMaPPer sample) to be excluded from the Fisher mass-bias calculation.[^raw]
- Lensing covariance is evaluated at a single central redshift slice ($\{z_l = 0.5, z_s = 1.25\}$) rather than varying across redshift bins, assuming weak redshift dependence of the covariance.[^raw]
- Halos with fewer than 100 particles are excluded due to poor shape convergence, and 3.7% of matched clusters (868 of 23,658) fail iterative ellipsoidal shape convergence.[^raw]

## Key Figures
- `M_z_distribution.png` — 2D distribution of true $M_{200m}$ and $z$ for Buzzard halos ($M_{200m} > 5\times 10^{13}~h^{-1}M_\odot$, $z < 0.90$) before and after matching with redMaPPer clusters.[^raw]
- `lambda_distribution.png` — Probability density function of observed richness $\lambda_{\rm obs}$ before and after halo matching, demonstrating near-identical distributions due to the 97% match rate.[^raw]
- `edge_bias_060818.png` — Comparison of halo axis ratios $q$ and $s$ measured with fixed spherical vs. adaptive ellipsoidal envelopes, illustrating edge bias at low axis ratios.[^raw]
- `ellipticity_dist_060818.png` — Axis-ratio distributions for redMaPPer-matched clusters binned by orientation compared against randomly selected Buzzard halos.[^raw]
- `orientation_dist_060518.png` — Orientation ($\cos i$) distribution of redMaPPer-selected cluster halos showing preferential alignment along the line of sight.[^raw]
- `DeltaSigma_cosi_M1e14_M1.5e14_varyingthickness.png` — Excess surface mass density $\Delta\Sigma(R)$ profiles binned by $\cos i$ for halos in the $10^{14}\text{--}1.5\times10^{14}~h^{-1}M_\odot$ mass range.[^raw]
- `fit_cauchy_sqr_errorbar.pdf` — Cauchy function fit to the weak-lensing shear-profile ratios across orientation bins.[^raw]

[^raw]: Zhang, Zhuowen (2023). "Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses." 2023MNRAS.523.1994Z.
