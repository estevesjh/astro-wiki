---
type: Source
title: "Modelling projection effects in optically selected cluster catalogues"
description: "Empirical and N-body-calibrated probabilistic framework for modelling line-of-sight projection effects and background noise in redMaPPer cluster richness estimates."
tags: ["cluster-cosmology", "projection-effects", "optical-selection-bias", "author-selection"]
author_selection: true
aliases: ["Costanzi2019a", "2019MNRAS.482..490C", "1807.07072"]
bibcode: "2019MNRAS.482..490C"
arxiv: "1807.07072"
doi: "10.48550/arXiv.1807.07072"
year: 2019
first_author: "Costanzi, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.482..490C"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.482..490C"
    title: "Modelling projection effects in optically selected cluster catalogues"
    author: "human:costanzi"
    last_modified: "2019-01-01T00:00:00Z"
---

# Costanzi (2019): Modelling projection effects in optically selected cluster catalogues

## Summary

Costanzi et al. (2019) develop a data-driven probabilistic framework to characterize and model line-of-sight projection effects in optically selected galaxy cluster catalogues, focusing on the [redMaPPer cluster finder](../entities/redmapper.md) applied to [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 and [Dark Energy Survey (DES)](../entities/des.md) data.[^raw] Because photometric red-sequence cluster finders have finite line-of-sight resolution, galaxies in foreground or background structures are assigned non-zero membership probabilities, perturbing the observed richness $\lambda^{\rm ob}$ relative to the true intrinsic richness $\lambda^{\rm tr}$ and biasing cluster abundance and mass calibration studies.[^raw]

To disentangle observational noise from correlated large-scale structure without relying on uncertain galaxy color-assignment prescriptions in full mock galaxy catalogues, the authors decompose the richness perturbation into an uncorrelated background/photometric noise term $\Delta^{\rm bkg}$ and a halo-projection term $\Delta^{\rm prj}$.[^raw] They calibrate observational noise and uncorrelated projections empirically by injecting synthetic clusters at $10{,}000$ random positions in the SDSS footprint, calibrate a redshift projection kernel $w(\Delta z, z)$ and geometric overlap factor $f^A_{ij}$ to analytically project halos in $N$-body light-cone simulations, validate the simulation projection model against the random-point data, and finally measure $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ including correlated large-scale structure.[^raw]

## Key Claims & Measurements

- Modelling projection effects is required for cluster abundance analyses aiming for $\approx 5\%$ mass calibration uncertainties, such as the [DES Year 1](../entities/des-y1.md) sample.[^raw]
- Ignoring projection effects in the observable–mass relation (i.e., marginalizing over a log-normal scatter model only) biases the inferred cluster normalization parameter $S_8 \equiv \sigma_8 (\Omega_{\rm m}/0.3)^{1/2}$ by $\Delta S_8 = 0.05$, which is more than twice the posterior uncertainty for such an analysis.[^raw]
- Previous simulation studies cited in the paper indicate that $99\%$ of [redMaPPer cluster finder](../entities/redmapper.md) detections with $\lambda \geq 20$ map to a unique dark matter halo, while $1\%$ map to halos already assigned to a richer system.[^raw]
- Observational noise and uncorrelated projections are calibrated by injecting synthetic clusters at $10{,}000$ random locations uniformly sampling the SDSS survey mask using the empirically calibrated red-sequence model and depth maps.[^raw]
- On random mock catalogues, an analytic Poisson projection model reproduces the mean richness shift $\bar{\Delta}^{\rm prj}$ with only a slight positive bias, while underpredicting ${\rm Var}(\Delta^{\rm prj})$ by $\sim 10\% - 20\%$ due to line-of-sight clustering of projected halos; randomizing all cluster angular positions in the mock reduces the discrepancy to the $5\%$ level.[^raw]
- Extending the analytic projection model with a two-halo correlation boost $(1 + b(M,z) b(\langle M(\lambda^{\rm tr})\rangle, z^{\rm tr}) \xi_{\rm NL})$ still underestimates both $\bar{\Delta}^{\rm prj}$ and ${\rm Var}(\Delta^{\rm prj})$ in correlated mock data by more than $50\%$, because higher-order (3-point and 4-point) clustering is neglected.[^raw]
- Along the mock cosmological degeneracy direction $\sigma_8 (\Omega_m / 0.3)^{0.58} = 0.80$ relative to a fiducial cosmology ($\sigma_8 = 0.82$, $\Omega_m = 0.286$), the cosmology-induced shifts in the projection parameters $\tau$ and $f^{\rm prj}$ are nearly independent of input richness and show modest variation with redshift.[^raw]

## Key Equations & Formalism

- Convolution of intrinsic richness–mass scatter with the projection/observational perturbation kernel:
  $$P(\lambda^{\rm ob} \mid M, z) = \int_0^{\infty} {\rm d}\lambda^{\rm tr}\, P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)\, P(\lambda^{\rm tr} \mid M, z)$$
  where $n(M, z)$ is the halo mass function, $P(\lambda^{\rm tr} \mid M, z)$ is the intrinsic richness–mass relation, and $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ captures observational noise and projection effects (assuming $\lambda^{\rm ob}$ is independent of $M$ at fixed $\lambda^{\rm tr}$ and $z$).[^raw]

- Additive decomposition of observed richness:
  $$\lambda^{\rm ob} = \lambda^{\rm tr} + \Delta^{\rm bkg} + \Delta^{\rm prj}$$
  where $\lambda^{\rm tr}$ is the true richness in the absence of projection and observational errors, $\Delta^{\rm bkg}$ is photometric and background-subtraction noise present even in an unstructured background, and $\Delta^{\rm prj}$ is the richness contribution from member galaxies of other halos projected along the line of sight.[^raw]

- Analytic projection perturbation applied to simulated halo light cones:
  $$\Delta^{\rm prj}_i = \sum_{j \neq i}^{N} f^A_{ij}\, w(\Delta z_{ij}, z_j)\, \lambda^{\rm tr}_j$$
  where the sum runs over all other halos $j$ in the catalogue, $w(\Delta z_{ij}, z_j)$ is the calibrated redshift projection kernel ($w = 1$ at $\Delta z = 0$ and $w \to 0$ at large $|\Delta z|$), and $f^A_{ij}$ is the fractional overlapping area between parent and projected halos.[^raw]

- Analytic mean fraction of overlapping area in the flat-sky approximation:
  $$\bar{f}(\lambda^{\rm tr}, z^{\rm tr}, \lambda, z) = \left(1 + \frac{\vartheta(\lambda, z)}{\vartheta(\lambda^{\rm tr}, z^{\rm tr})}\right)^{-2}$$
  where $\vartheta(\lambda, z) = R(\lambda)/D_A(z)$ is the cluster angular radius and $D_A(z)$ is the angular diameter distance.[^raw]

- Moments of the projection distribution $P(\Delta^{\rm prj})$ parameterized by projection fraction $f^{\rm prj}$ and exponential rate $\tau$:
  $$\bar{\Delta}^{\rm prj} = \frac{f^{\rm prj}}{\tau}, \qquad {\rm Var}(\Delta^{\rm prj}) = \frac{f^{\rm prj}(2 - f^{\rm prj})}{\tau^2}$$
  which invert to express $f^{\rm prj}$ and $\tau$ directly in terms of $\bar{\Delta}^{\rm prj}$ and ${\rm Var}(\Delta^{\rm prj})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda^{\rm ob}$ | Observed optical cluster richness | dimensionless |
| $\lambda^{\rm tr}$ | True intrinsic cluster richness without projections or noise | dimensionless |
| $\Delta^{\rm bkg}$ | Richness perturbation from photometric noise and background subtraction | dimensionless |
| $\Delta^{\rm prj}$ | Richness perturbation from line-of-sight halo projections | dimensionless |
| $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ | Conditional probability distribution of observed given true richness | dimensionless |
| $w(\Delta z, z)$ | Redshift projection filter kernel | dimensionless ($w(0,z)=1$) |
| $f^A_{ij}$ | Geometric fractional overlapping area between halos $i$ and $j$ | dimensionless ($[0,1]$) |
| $f^{\rm prj}$ | Fraction of clusters affected by projection in analytic parameterization | dimensionless |
| $\tau$ | Exponential decay rate parameter of projection perturbation PDF | dimensionless |
| $n(M, z)$ | Halo mass function | ${\rm Mpc}^{-3}\, M_\odot^{-1}$ or $h^3\,{\rm Mpc}^{-3}\,M_\odot^{-1}$ |
| $\vartheta(\lambda, z)$ | Angular cluster radius $R(\lambda)/D_A(z)$ | radians |
| $S_8$ | Cluster normalization parameter $\sigma_8 (\Omega_{\rm m}/0.3)^{1/2}$ | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR8 photometry, survey mask, and depth maps used to inject synthetic clusters at $10{,}000$ random positions and calibrate $\Delta^{\rm bkg}$ and uncorrelated projections.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Matched-filter red-sequence cluster finder used to measure $\lambda^{\rm ob}$ on both real SDSS data and synthetic cluster injections.[^raw]
- **$N$-body light-cone halo catalogues** — Simulated dark matter halo light cones populated with true richnesses $\lambda^{\rm tr}$ and analytically projected using $w(\Delta z, z)$ and $f^A_{ij}$ to model both random-position (RND) and correlated large-scale structure (LSS) projections.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR8) used for calibrating and validating the projection model.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target wide-field photometric survey for which the projection framework was developed.[^raw]
- [DES Year 1](../entities/des-y1.md) — Specific survey sample motivating the $\approx 5\%$ mass calibration accuracy requirement.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Cluster finding algorithm and richness estimator modeled throughout the paper.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited in the introduction as an upcoming wide-area photometric cluster survey.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Cited in the introduction for cluster cosmological mass-observable modeling context.[^raw]

## Concepts Covered

- [Projection Effects](../concepts/projection-effects.md) — Core subject of the paper: decomposing and parameterizing uncorrelated and correlated LSS contamination in $\lambda^{\rm ob}$.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Eddington-like up-scattering and scatter inflation in richness-selected cluster samples.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Operational definition and decomposition of $\lambda^{\rm ob}$ into $\lambda^{\rm tr}$, $\Delta^{\rm bkg}$, and $\Delta^{\rm prj}$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Separating intrinsic $P(\lambda^{\rm tr} \mid M, z)$ from observational/projection convolution $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Impact of projection modelling on cluster number counts $\langle n(\lambda^{\rm ob}, z)\rangle$ and cosmological parameter inference.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Steep mass-function kernel $n(M, z)$ that amplifies richness up-scattering into cosmological biases.[^raw]
- [Miscentering](../concepts/miscentering.md) — Noted as a separate optical systematic corrected in the data vectors rather than forward-modelled alongside projections in this work.[^raw]
- [Halo Model](../concepts/halo-model.md) — Used in the analytic extension incorporating halo bias $b(M, z)$ and the non-linear matter correlation function $\xi_{\rm NL}$.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Demonstrates a $\Delta S_8 = 0.05$ bias in $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{1/2}$ when projection effects are ignored.[^raw]

## Limitations & Caveats

- Cluster miscentering—and any potential correlation between miscentering and projection effects—is not forward-modelled in $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$, as the companion SDSS/DES analyses correct data vectors for miscentering separately.[^raw]
- Catalogue detection noise (stochasticity in galaxy detections) is not included in the synthetic cluster injection procedure and is instead absorbed into the intrinsic richness–mass scatter.[^raw]
- The model assumes $\lambda^{\rm ob}$ is independent of halo mass $M$ at fixed $\lambda^{\rm tr}$ and $z$, which is validated a posteriori on the mock catalogues.[^raw]
- Blue galaxies are not inserted into synthetic clusters because they carry zero weight in the [redMaPPer cluster finder](../entities/redmapper.md) richness estimator.[^raw]
- Rather than running [redMaPPer cluster finder](../entities/redmapper.md) directly on mock galaxy catalogues populated with synthetic colors, the simulation calibration relies on analytical halo projection; the analytic halo-model extension for correlated LSS underestimates $\bar{\Delta}^{\rm prj}$ and ${\rm Var}(\Delta^{\rm prj})$ by $>50\%$ due to neglected 3-point and 4-point clustering.[^raw]

## Key Figures

- `z_kernel_L04_paper_v4_lowres.png` — Line-of-sight redshift selection kernel $w(\Delta z, z)$ characterizing the red-sequence projection window for $L \ge 0.4 L_\star$ galaxies.[^raw]
- `data_vs_mock_RND_v7_LogLog_lowres.png` — Comparison of random-point projection distributions between SDSS data and mock catalogues on log-log axes.[^raw]
- `data_vs_mock_RND_v9_LogLog_lowres.png` — Updated comparison of random-point projection PDFs $P_{\rm rnd}(\Delta\lambda)$ in SDSS data versus synthetic mocks on log-log axes.[^raw]
- `PDF_RND_systematics_v2.png` — Systematic uncertainty budget on the random projection PDF $P_{\rm rnd}(\Delta\lambda)$.[^raw]
- `PDF_RND_vs_cosmology_v6.png` — Sensitivity of $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ to cosmological parameter variations sampled along the $(\sigma_8, \Omega_m)$ posterior.[^raw]
- `Delta_prj_Var_prj_MOCK_vs_THEO_v3.png` — Comparison of analytic theoretical predictions for $\bar{\Delta}^{\rm prj}$ (upper panel) and ${\rm Var}(\Delta^{\rm prj})$ (lower panel) against values recovered from the random mock catalogue.[^raw]
- `tau_vs_taufid_cosmology_v3.png` — Predicted fractional shifts in $\tau$ and $f^{\rm prj}$ relative to the fiducial cosmology along $\sigma_8 (\Omega_m / 0.3)^{0.58} = 0.80$ across richness and redshift bins.[^raw]
- `P_loltr_LSS_v6_LogLog_lores.png` — Conditional projection distribution $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ including correlated large-scale structure (LSS) on log-log axes.[^raw]
- `prj_eff_params_RND_SDSS.png` — Calibrated projection-effect model parameters for random (uncorrelated) positions in SDSS.[^raw]
- `prj_eff_params_LSS_SDSS_v4.png` — Calibrated projection-effect model parameters including correlated LSS in SDSS.[^raw]
- `SDSSMock_73_vs_95_106_109_v2.png` — Comparison across SDSS mock realizations/configurations.[^raw]
- `syst_comparison_mock_v2.png` — Systematic comparison across mock catalogue tests.[^raw]

[^raw]: Costanzi, M. (2019). "Modelling projection effects in optically selected cluster catalogues." 2019MNRAS.482..490C.
