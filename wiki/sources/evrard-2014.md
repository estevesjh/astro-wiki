---
type: Source
title: "A model for multiproperty galaxy cluster statistics"
description: "Derives closed-form analytic expressions for multi-property galaxy cluster space densities and conditional observable moments by convolving multivariate log-normal scaling relations with first-, second-, and third-order log-polynomial approximations to the halo mass function."
tags: ["cluster-cosmology", "scaling-relations", "selection-bias", "author-selection"]
author_selection: true
aliases: ["Evrard2014", "2014MNRAS.441.3562E", "1403.1456"]
bibcode: "2014MNRAS.441.3562E"
arxiv: "1403.1456"
doi: "10.48550/arXiv.1403.1456"
year: 2014
first_author: "Evrard, August E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.441.3562E"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.441.3562E"
    title: "A model for multiproperty galaxy cluster statistics"
    author: "human:evrard"
    last_modified: "2014-01-01T00:00:00Z"
---

# Evrard (2014): A model for multiproperty galaxy cluster statistics

## Summary
Evrard et al. (2014) develop an analytic statistical framework for modeling the joint distribution of multiple galaxy cluster observables—such as X-ray luminosity ($L_X$), thermal Sunyaev-Zel'dovich (SZ) flux ($Y_{\rm SZ}$), and optical richness ($N_{\rm gal}$ or $\lambda$)—as a function of halo mass and redshift.[^raw] Extending the local power-law mass function model of Rozo et al. (2014), the authors approximate the cosmic halo mass function in log-mass space using quadratic and cubic polynomials and convolve it with a multivariate log-normal distribution of cluster properties at fixed mass.[^raw]

This convolution yields closed-form expressions for the multi-observable cluster space density $n(\mathbf{s}, z)$, the posterior halo mass distribution $P(\mu \mid \mathbf{s})$, and the conditional mean, variance, and mass-observable correlation of a secondary observable $s_b$ in a sample selected by a primary observable $s_a$.[^raw] The formalism explicitly captures both Eddington bias in mass inference and cross-property selection bias induced by intrinsic covariance $r_{ab}$ at fixed halo mass.[^raw]

Compared against direct numerical convolution of the Tinker (2008) halo mass function in a WMAP7 $\Lambda$CDM cosmology, the third-order (cubic) analytic model achieves $10\%$ accuracy or better across nearly the full dynamic range of current X-ray, SZ, and optical cluster observations up to $z = 1.5$.[^raw]

## Key Claims & Measurements
- **Third-order analytic accuracy:** The cubic log-polynomial mass function model reproduces direct numerical convolution of the Tinker (2008) mass function to within $10\%$ or better over nearly the entire observable range of current surveys and for redshifts extending to $z = 1.5$.[^raw]
- **WMAP7 $\Lambda$CDM mass function expansion parameters:** Using $M_{500c}$ and a Tinker mass function with $h = 0.704$, $\Omega_{\rm b} = 0.0455$, $\Omega_{\rm c} = 0.226$, $\Omega_{\rm DE} = 0.728$, $n_s = 0.967$, and $\sigma_8 = 0.81$, the log-polynomial coefficients are $A = 1.944 \times 10^{-6}\,{\rm Mpc}^{-3}$, $\beta_1 = 1.97$, $\beta_2 = 0.70$, $\beta_3 = 0.40$ at $z = 0.23$ ($M_p = 2.0 \times 10^{14}\, M_\odot$), and $A = 0.293 \times 10^{-6}\,{\rm Mpc}^{-3}$, $\beta_1 = 3.07$, $\beta_2 = 1.20$, $\beta_3 = 0.73$ at $z = 1.5$ ($M_p = 1.0 \times 10^{14}\, M_\odot$).[^raw]
- **Fiducial scaling parameters at $z = 0.23$ ($M_p = 2 \times 10^{14}\, M_\odot$):** Adopting Rozo et al. scalings, $L_X$ ($[0.1, 2.4]\,{\rm keV}$ in $10^{44}\,{\rm erg\,s^{-1}}$) has $e^{\pi_s} = 0.61$, $\alpha_s = 1.55$, $\sigma_{\ln S} = 0.39$ ($\sigma_{\mu|s} = 0.252$); $D_A^2 Y_{\rm SZ}$ (in $10^{-5}\,{\rm Mpc}^2$) has $e^{\pi_s} = 0.62$, $\alpha_s = 1.71$, $\sigma_{\ln S} = 0.15$ ($\sigma_{\mu|s} = 0.088$); and $N_{\rm gal}$ has $e^{\pi_s} = 37$, $\alpha_s = 0.94$, $\sigma_{\ln S} = 0.42$ ($\sigma_{\mu|s} = 0.45$), improving to $\sigma_{\ln S} = 0.21$ ($\sigma_{\mu|s} = 0.23$) for the multi-color richness $\lambda$.[^raw]
- **Cross-property selection sensitivity for $P(N_{\rm gal} \mid L_X)$:** For clusters at $z = 0.23$ selected at $L_X = 2.5 \times 10^{44}\,{\rm erg\,s^{-1}}$ ($M_{500} \simeq 5 \times 10^{14}\, M_\odot$), varying the intrinsic correlation coefficient $r$ from $-0.5$ to $0.5$ shifts the mean expected $\ln N_{\rm gal}$ by roughly $30\%$, increases the modal $N_{\rm gal}$ from $62$ to $86$, reduces the scatter in $\ln N_{\rm gal}$ from $0.60$ to $0.38$, and shifts the $2.5\sigma$ lower limit from $14$ to $33$.[^raw]
- **Impact of low-scatter proxies on $P(\lambda \mid Y_{\rm SZ})$:** Selecting at $D_A^2 Y_{\rm SZ} = 3 \times 10^{-5}\,{\rm Mpc}^2$ ($z = 0.23$) with $23\%$ mass scatter in $\lambda$ and $8.8\%$ mass scatter in $Y_{\rm SZ}$ reduces the conditional richness scatter by more than a factor of two compared to $P(N_{\rm gal} \mid L_X)$ and weakens sensitivity to $r$.[^raw]

## Key Equations & Formalism
- **Mean observable–mass scaling relation:**
  $$\langle \mathbf{s} \mid \mu \rangle = \boldsymbol{\pi} + \boldsymbol{\alpha} \mu$$
  where $\mu \equiv \ln(M / M_p)$ is the log halo mass relative to pivot $M_p$, $\mathbf{s}$ is the vector of log-observables $s_a \equiv \ln(S_a)$, $\boldsymbol{\pi}(z)$ is the redshift-dependent normalization vector, and $\boldsymbol{\alpha}$ is the vector of mass slopes.[^raw]
- **Second-order log-polynomial halo mass function:**
  $$n_2(\mu) = A e^{-\beta_1 \mu - \frac{1}{2} \beta_2 \mu^2}$$
  where $A$ is the local amplitude, $\beta_1$ is the negative first logarithmic derivative, and $\beta_2$ is the negative second logarithmic derivative evaluated at $\mu = 0$ (extended to third order via $n_3(\mu) \simeq n_2(\mu)(1 - \frac{1}{6}\beta_3 \mu^3)$).[^raw]
- **First-order posterior log-mass mean and variance:**
  $$\langle \mu \mid \mathbf{s} \rangle_1 = \left[ \boldsymbol{\alpha}^T \mathbf{C}^{-1} (\mathbf{s} - \boldsymbol{\pi}) - \beta_1 \right] \sigma_{\mu \mid \mathbf{s}, 1}^2, \qquad \sigma_{\mu \mid \mathbf{s}, 1}^2 = \left(\boldsymbol{\alpha}^T \mathbf{C}^{-1} \boldsymbol{\alpha}\right)^{-1}$$
  where $\mathbf{C}$ is the intrinsic property covariance matrix at fixed mass, with $C_{aa} = \sigma_a^2$ and $C_{ab} = r_{ab}\sigma_a\sigma_b$.[^raw]
- **Second-order posterior log-mass compression:**
  $$\langle \mu \mid \mathbf{s} \rangle_2 = x_{\mathbf{s}} \langle \mu \mid \mathbf{s} \rangle_1, \qquad \sigma_{\mu \mid \mathbf{s}, 2}^2 = x_{\mathbf{s}} \sigma_{\mu \mid \mathbf{s}, 1}^2$$
  where $x_{\mathbf{s}} \equiv (1 + \beta_2 \sigma_{\mu \mid \mathbf{s}, 1}^2)^{-1} < 1$ is the curvature compression factor reducing the weight of lower-mass halos scattering upward.[^raw]
- **First-order conditional mean of observable $s_b$ given $s_a$:**
  $$\langle s_b \mid s_a \rangle_1 = \pi_b + \alpha_b \left[ \langle \mu \mid s_a \rangle_1 + \beta_1 r_{ab} \sigma_{\mu \mid a, 1} \sigma_{\mu \mid b, 1} \right]$$
  showing the cross-property selection shift proportional to $\beta_1 r_{ab}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500c}$ | Spherical halo mass within $500\rho_c(z)$ | $M_\odot$ |
| $M_p$ | Pivot halo mass scale | $10^{14}\, M_\odot$ |
| $\mu$ | Natural log halo mass relative to pivot, $\ln(M/M_p)$ | dimensionless |
| $S_a$ | Bulk cluster observable property ($L_X, Y_{\rm SZ}, N_{\rm gal}, \lambda$) | property-dependent |
| $s_a$ | Natural logarithm of observable, $\ln(S_a)$ | dimensionless |
| $\boldsymbol{\pi}(z)$ | Redshift-dependent scaling relation normalization vector | dimensionless |
| $\boldsymbol{\alpha}$ | Power-law mass slope vector of log-observables | dimensionless |
| $\mathbf{C}$ | Intrinsic covariance matrix of $\mathbf{s}$ at fixed mass | dimensionless |
| $r_{ab}$ | Intrinsic Pearson correlation coefficient between $s_a$ and $s_b$ at fixed mass | $[-1, 1]$ |
| $A, \beta_1, \beta_2, \beta_3$ | Log-polynomial expansion coefficients of the halo mass function | $A$ in $10^{-6}\,{\rm Mpc}^{-3}$; $\beta_i$ dimensionless |
| $x_{\mathbf{s}}$ | Second-order mass-variance compression factor, $(1 + \beta_2 \sigma_{\mu \mid \mathbf{s}, 1}^2)^{-1}$ | dimensionless |
| $\sigma_{\mu \mid s}$ | Mass scatter of a single observable proxy, $\sigma_s / \alpha_s$ | dimensionless (natural log) |

## Data, Mocks & Tools Used
- **hmf** (`entities/hmf`, candidate) — Used to compute the Tinker (2008) halo mass function and its numerical derivatives at the pivot masses.[^raw]
- [CAMB](../entities/camb.md) — Provided the linear matter transfer function for the WMAP7 $\Lambda$CDM cosmology.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of the maxBCG and SDSS DR-8 optical cluster samples used for the $N_{\rm gal}$ and $\lambda$ scaling relations.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Motivated the multi-wavelength mass-calibration re-examination via Planck thermal SZ measurements of maxBCG clusters.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey providing the DR-8 and maxBCG cluster samples.
- [Planck Collaboration / CMB](../entities/planck.md) — SZ measurements of optically selected clusters motivating cross-property bias modeling.
- [redMaPPer cluster finder](../entities/redmapper.md) — Multi-color photometric cluster finder and $\lambda$ richness estimator referenced for reduced mass scatter.

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Derives analytic cluster number densities $n(\mathbf{s}, z)$ for survey forecasts and mass-proxy calibration.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Approximates the Tinker (2008) mass function with local quadratic and cubic log-polynomials.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Formulates multivariate log-normal scaling relations conditional on halo mass.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Compares high-scatter $N_{\rm gal}$ with lower-scatter multi-color richness $\lambda$ in conditional likelihoods.
- [Optical cluster selection bias (b_sel / DeltaSigma boost)](../concepts/optical-selection-bias.md) — Quantifies Eddington bias and cross-property selection bias in observable-selected samples.
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Evaluates conditional likelihoods across $L_X$, $Y_{\rm SZ}$, and optical richness.
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Discussed as an observational systematic beyond intrinsic halo covariance.

## Limitations & Caveats
- **Break-down at extreme high mass:** Because the third-order model relies on the Taylor expansion $e^{-\beta_3 \mu^3 / 6} \simeq 1 - \beta_3 \mu^3 / 6$, it breaks down as $\mu^3 \to 6/\beta_3$ (corresponding to rare systems with $M_{500} \gtrsim 10^{15}\, M_\odot$ for the chosen pivots) and can yield negative densities above this limit.[^raw]
- **Constant slope and covariance assumptions:** The fiducial equations assume mass- and redshift-independent scaling slopes $\boldsymbol{\alpha}$ and intrinsic covariance $\mathbf{C}$, though explicit redshift dependence can be introduced.[^raw]
- **Unmodeled projection and detection systematics:** The covariance matrix $\mathbf{C}$ represents intrinsic halo properties, whereas observed cluster signals also include projection effects and detection/characterization noise, especially for optical and SZ signatures.[^raw]
- **Poorly constrained off-diagonal covariances:** Empirical constraints on the intrinsic correlation coefficients $r_{ab}$ between different observables (e.g., between optical richness and hot gas properties) remain limited.[^raw]

## Key Figures
- `nSdiff_z023_new.pdf` — Differential cluster space density $n(s)$ at $z = 0.23$ comparing first-, second-, and third-order analytic approximations against direct numerical convolution of the Tinker mass function.[^raw]
- `nSdiff_z150_new.pdf` — Differential cluster space density $n(s)$ at $z = 1.50$, illustrating the steeper and more strongly curved mass function at high redshift.[^raw]
- `nLx_z023Mp2e14_z150Mp1e14.pdf` — Differential cluster space density as a function of X-ray luminosity $n(L_X)$ at $z = 0.23$ ($M_p = 2 \times 10^{14}\, M_\odot$) and $z = 1.50$ ($M_p = 1 \times 10^{14}\, M_\odot$).[^raw]
- `conditional_NgalGivenLx025_Ysz03_z023_new.pdf` — Conditional likelihood of optical richness at $z = 0.23$ for $L_X = 2.5 \times 10^{44}\,{\rm erg\,s^{-1}}$ (top, $N_{\rm gal}$) and $D_A^2 Y_{\rm SZ} = 3 \times 10^{-5}\,{\rm Mpc}^2$ (bottom, $\lambda$) for $r = -0.5, 0, 0.5$.[^raw]
- `conditional_YszGivenLx10_z023.pdf` — Conditional likelihood of $Y_{\rm SZ}$ given fixed $L_X$ at $z = 0.23$ across correlation coefficients.[^raw]

[^raw]: Evrard, August E. (2014). "A model for multiproperty galaxy cluster statistics." 2014MNRAS.441.3562E.
