---
type: Source
title: "Effective halo model: Creating a physical and accurate model of the matter power spectrum and cluster counts"
description: "Formulates the Effective Halo Model combining smoothed non-linear density fields, one-loop Effective Field Theory, and halo exclusion to achieve percent-level matter power spectra and accurate joint cluster count covariances."
tags: ["cosmology", "halo-model", "perturbation-theory", "author-selection"]
author_selection: true
aliases: ["Philcox2020", "2020PhRvD.101l3520P", "2004.09515"]
bibcode: "2020PhRvD.101l3520P"
arxiv: "2004.09515"
doi: "10.48550/arXiv.2004.09515"
year: 2020
first_author: "Philcox, Oliver H. E."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020PhRvD.101l3520P"
sources:
  - id: "raw"
    resource: "../../raw/2020PhRvD.101l3520P"
    title: "Effective halo model: Creating a physical and accurate model of the matter power spectrum and cluster counts"
    author: "human:philcox"
    last_modified: "2020-01-01T00:00:00Z"
---

# Philcox (2020): Effective halo model: Creating a physical and accurate model of the matter power spectrum and cluster counts

## Summary
The standard halo model suffers from well-known inaccuracies in the transition between the one-halo and two-halo regimes ($k \sim 0.1\text{--}1\,h\,\mathrm{Mpc}^{-1}$), where it fails at the $\sim 20\%$ level due to missing non-linear physics and halo overlap, while purely perturbative approaches break down above $k \sim 0.5\,h\,\mathrm{Mpc}^{-1}$. Philcox, Spergel, and Villaescusa-Navarro introduce the Effective Halo Model (EHM), a physically motivated reformulation that replaces the linear-theory two-halo ansatz with the assumption that the halo number density depends on the *non-linear* matter overdensity smoothed on an unknown scale $R$, modeled via the one-loop Effective Field Theory of Large-Scale Structure (EFT) with infrared resummation and an ultraviolet counterterm parameterized by an effective squared sound speed $c_s^2$.[^raw]

Because the formalism is derived from a minimal set of physical assumptions, it extends naturally beyond the matter power spectrum to one-loop covariance matrices of cluster number counts $N(m)$ and their cross-covariance with the matter power spectrum $P(k)$. The covariance derivation incorporates both super-sample covariance (SSC) induced by long-wavelength background density modes $\delta_b$ and an approximate treatment of halo exclusion, which accounts for the finite spatial extent of dark matter halos. Tested against the **Quijote** (`entities/quijote`, candidate) and **Abacus** (`entities/abacus`, candidate) $N$-body simulation suites, the EHM reproduces the non-linear matter power spectrum to $1\%$ accuracy across $k = 0.02\text{--}1\,h\,\mathrm{Mpc}^{-1}$ and yields substantially improved cluster count covariances at low redshift.[^raw]

## Key Claims & Measurements
- **Matter power spectrum accuracy:** The Effective Halo Model achieves $1\%$ accuracy on all scales from $k = 0.02\,h\,\mathrm{Mpc}^{-1}$ to $k = 1\,h\,\mathrm{Mpc}^{-1}$ (and $1\text{--}2\%$ up to $k \sim 2\,h\,\mathrm{Mpc}^{-1}$ across $z \in [0, 2]$) with only two free parameters ($R$ and $c_s^2$), compared to $< 20\%$ accuracy in the standard halo model transition regime.[^raw]
- **Halo exclusion in covariances:** Accounting for the finite size of halos introduces a significant ($\sim 10\%$) exclusion contribution to the joint halo-count and power-spectrum covariance at low redshift ($z = 0$) that was absent from previous analytical models, and $\sim 15\%$ in the $N(m)$ autocovariance.[^raw]
- **Super-sample covariance dominance:** In finite-volume subbox tests at $z = 0$ (using mass bins of width $\Delta\log_{10}(M / h^{-1} M_\odot) = 0.2$ from $10^{13.2}\,h^{-1}M_\odot$ to $10^{14.4}\,h^{-1}M_\odot$), off-diagonal $N(m)$ correlation coefficients reach up to $70\%$ at low mass, dominated by SSC terms.[^raw]
- **Bias response bottleneck:** Replacing the analytic Peak-Background Split (PBS) number-count response $dN(m)/d\delta_b$ with the simulation-measured value $\mathrm{cov}(N(m), \delta_b)/\sigma^2(V)$ resolves residual low-mass amplitude underestimates in both the $N(m)$ autocovariance and the $N(m)\text{--}P(k)$ cross-covariance.[^raw]
- **Public implementation:** The power spectrum model is released as the open-source Python package **EffectiveHalos** (`entities/effectivehalos`, candidate).[^raw]

## Key Equations & Formalism
- **Effective Halo Model Matter Power Spectrum:**
  $$P_\mathrm{HM}(k) = P^{2h}(k) + P^{1h}(k), \quad P^{2h}(k) = \left[\int dm\,\frac{m}{\bar\rho}n(m)b_1(m)u(k|m)\right]^2 W^2(kR)\,P_\mathrm{EFT}(k; c_s^2), \quad P^{1h}(k) = \int dm\,\frac{m^2}{\bar\rho^2}n(m)u^2(k|m)$$
  where $n(m)$ is the halo mass function, $b_1(m)$ is the linear halo bias, $u(k|m)$ is the normalized halo density profile (typically NFW), $W(kR)$ is the Fourier-space smoothing window, and $P_\mathrm{EFT}(k; c_s^2)$ is the one-loop EFT matter power spectrum with effective squared sound speed $c_s^2$.[^raw]

- **Halo Matter Overdensity Field:**
  $$\hat{\delta}_\mathrm{HM}(\mathbf{r}) = \int d\mathbf{x}\,dm\,\frac{m}{\bar\rho}u(\mathbf{r}-\mathbf{x}|m)\,\delta\hat{n}(m|\mathbf{x})$$
  where $\bar\rho$ is the mean matter density and $\delta\hat{n}(m|\mathbf{x}) \equiv \hat{n}(m|\mathbf{x}) - n(m)$ is the fluctuation in the stochastic halo number density per unit mass.[^raw]

- **Non-Linear Bias Expansion in the Smoothed Field:**
  $$n(m|\mathbf{x}) = n(m)\left\{1 + b_1(m)\delta_R(\mathbf{x}) + \frac{1}{2!}b_2(m)\left[\delta_R^2(\mathbf{x})-\langle\delta_R^2\rangle\right] + \frac{1}{3!}b_3(m)\left[\delta_R^3(\mathbf{x})-\langle\delta_R^3\rangle\right] + \cdots\right\}$$
  where $\delta_R(\mathbf{x}) = \int d\mathbf{y}\,W_R(\mathbf{x}-\mathbf{y})\delta(\mathbf{y})$ is the non-linear matter overdensity convolved with a top-hat window of radius $R$, and $b_i(m)$ are Taylor expansion bias coefficients.[^raw]

- **Super-Sample Covariance of Cluster Counts:**
  $$\mathrm{Cov}_{\mathrm{SSC}}(N_i, N_j) = \left(\frac{\partial \bar{N}_i}{\partial \delta_b}\right) \left(\frac{\partial \bar{N}_j}{\partial \delta_b}\right) \sigma_b^2(V_s)$$
  where $\delta_b$ is the long-wavelength background overdensity and $\sigma_b^2(V_s)$ is the variance of $\delta_b$ across the survey volume $V_s$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_\mathrm{HM}(k)$ | Effective halo model matter power spectrum | $h^{-3}\,\mathrm{Mpc}^3$ |
| $P_\mathrm{EFT}(k; c_s^2)$ | One-loop EFT matter power spectrum | $h^{-3}\,\mathrm{Mpc}^3$ |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $R$ | Smoothing scale of the non-linear density field | $h^{-1}\,\mathrm{Mpc}$ |
| $c_s^2$ | Effective squared sound speed (EFT counterterm) | $(h^{-1}\,\mathrm{Mpc})^2$ (or dimensionless EFT convention) |
| $W(kR)$ | Fourier transform of top-hat smoothing window | dimensionless |
| $n(m)$ | Halo mass function (number density per unit mass) | $h^4\,\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $b_i(m)$ | $i$-th order Eulerian halo bias parameter | dimensionless |
| $u(k\|m)$ | Normalized Fourier-space halo density profile | dimensionless |
| $\bar\rho$ | Mean comoving matter density | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\delta_R(\mathbf{x})$ | Non-linear matter overdensity smoothed on scale $R$ | dimensionless |
| $N(m)$ | Halo number count in mass bin $m$ | dimensionless |
| $\delta_b$ | Long-wavelength background overdensity | dimensionless |

## Data, Mocks & Tools Used
- **Quijote** (`entities/quijote`, candidate) — $N$-body simulation suite (full-box, subbox, and separate-universe runs) used to test the EHM power spectrum, cosmology dependence, and $N(m)$ / $P(k)$ covariance matrices.[^raw]
- **Abacus** (`entities/abacus`, candidate) — $N$-body simulation suite used as an independent benchmark for the EHM matter power spectrum.[^raw]
- **EffectiveHalos** (`entities/effectivehalos`, candidate) — Publicly released Python package implementing the Effective Halo Model power spectrum and covariances.[^raw]

## Entities Mentioned
- **Quijote** (`entities/quijote`, candidate) — Primary $N$-body simulation benchmark across cosmologies and subbox/separate-universe volumes.[^raw]
- **Abacus** (`entities/abacus`, candidate) — Secondary $N$-body simulation suite for power spectrum validation.[^raw]
- **EffectiveHalos** (`entities/effectivehalos`, candidate) — Open-source Python software package released with this work.[^raw]
- [HMCode](../entities/hmcode.md) — Fitted halo-model emulator compared against EHM in the summary discussion.[^raw]
- [HaloFit](../entities/halofit.md) — Semi-analytic non-linear power spectrum fitting formula compared against EHM.[^raw]
- **CosmicEmu** (`entities/cosmicemu`, candidate) — Simulation-based power spectrum emulator compared against EHM.[^raw]

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Reformulated from a linear-theory 2-halo ansatz into a smoothed non-linear EFT halo model with halo exclusion.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Enters the 1-halo, 2-halo, and cluster count covariance integrals via $n(m)$ and its response $dN(m)/d\delta_b$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Target application for joint cluster count $N(m)$ and weak lensing / matter power spectrum likelihoods.[^raw]
- **Effective Field Theory of Large-Scale Structure** (`concepts/eft-lss`, candidate) — Provides the one-loop resummed two-halo continuum $P_\mathrm{EFT}(k; c_s^2)$.[^raw]
- **Halo Exclusion** (`concepts/halo-exclusion`, candidate) — Modeled via finite halo size effects in cluster count covariances, contributing $\sim 10\text{--}15\%$ at $z = 0$.[^raw]
- **Super-Sample Covariance** (`concepts/super-sample-covariance`, candidate) — Long-mode response covariance dominating off-diagonal $N(m)$ correlations at low mass in finite volumes.[^raw]

## Limitations & Caveats
- **Ultra-large scales ($k \lesssim 10^{-3}\,h\,\mathrm{Mpc}^{-1}$):** Because the one-halo term $P^{1h}(k)$ is left unmodified, it approaches a constant as $k \to 0$ rather than obeying the $k^4$ scaling required by mass and momentum conservation.[^raw]
- **Baryonic physics ($k \gtrsim 1\,h\,\mathrm{Mpc}^{-1}$):** Baryonic feedback is not included in the dark-matter-only derivation; extending the model to $k > 1\,h\,\mathrm{Mpc}^{-1}$ requires marginalizing over baryonic feedback parameters.[^raw]
- **Redshift-dependent free parameters:** Unlike emulator-based models, the free parameters $R$ and $c_s^2$ are redshift-dependent, making line-of-sight projection integrals (such as weak-lensing convergence spectra) non-trivial without an assumed redshift parameterization.[^raw]
- **Analytic bias & exclusion accuracy:** Cluster count covariance accuracy is limited by incomplete analytic knowledge of halo bias parameters (such as PBS predictions for $dN(m)/d\delta_b$) and the rudimentary treatment of halo exclusion.[^raw]

## Key Figures
- `Quijote_comparison_Pk.pdf` — Comparison of the Effective Halo Model matter power spectrum against **Quijote** $N$-body simulations.[^raw]
- `Abacus_comparison_Pk.pdf` — Comparison of the Effective Halo Model matter power spectrum against **Abacus** $N$-body simulations.[^raw]
- `all_cosmology_ratio.pdf` — Ratio of EHM to simulated matter power spectra across a broad range of cosmologies.[^raw]
- `Quijote_100_combined_fits.pdf` — Combined parameter fits for $R$ and $c_s^2$ across 100 **Quijote** realizations.[^raw]
- `Quijote_100_separate_fits.pdf` — Separate parameter fits across 100 **Quijote** realizations.[^raw]
- `Zel_PT_Pk.pdf` — Dependence of the EHM power spectrum on the choice of perturbation theory (Zel'dovich vs. EFT).[^raw]
- `cov_breakdown_z0.pdf` — Decomposition of the covariance matrix at $z = 0$ into Poisson, sample, and super-sample contributions.[^raw]
- `cov_breakdown_z0_v2.pdf` — Updated covariance matrix breakdown at $z = 0$.[^raw]
- `all_exclusion_cov.pdf` — Impact of halo exclusion on cluster count and power spectrum covariances.[^raw]
- `all_exclusion_cov_resub.pdf` — Resubmitted version of the halo exclusion covariance comparison.[^raw]
- `dNm_deriv.pdf` — Derivative response $dN(m)/d\delta_b$ of halo number counts to a long-wavelength overdensity.[^raw]
- `dPk_deriv.pdf` — Response of the matter power spectrum to a long-wavelength background overdensity.[^raw]
- `full_subbox_cov_model.pdf` — Full subbox covariance model compared against **Quijote** subbox simulations.[^raw]
- `full_subbox_cov_model_with_deriv.pdf` — Subbox covariance model using simulation-measured $dN(m)/d\delta_b$ derivatives.[^raw]
- `fullbox_Nm_cov_z0.pdf` — Full-box halo number count $N(m)$ autocovariance matrix at $z = 0$.[^raw]

[^raw]: Philcox, Oliver H. E. (2020). "Effective halo model: Creating a physical and accurate model of the matter power spectrum and cluster counts." 2020PhRvD.101l3520P.
