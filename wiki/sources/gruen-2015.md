---
type: Source
title: "Cosmic variance of the galaxy cluster weak lensing signal"
description: "Semi-analytical model of the intrinsic covariance of projected cluster density profiles at fixed mass, demonstrating that neglecting cosmic variance from halo concentration, ellipticity, and correlated structures underestimates weak lensing mass uncertainties and biases mass-observable relations."
tags: ["cluster-cosmology", "weak-lensing", "covariance-estimation"]
aliases: ["2015MNRAS.449.4264G", "1501.01632"]
bibcode: "2015MNRAS.449.4264G"
arxiv: "1501.01632"
doi: "10.48550/arXiv.1501.01632"
year: 2015
first_author: "Gruen, D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.449.4264G"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.449.4264G"
    title: "Cosmic variance of the galaxy cluster weak lensing signal"
    author: "human:gruen"
    last_modified: "2015-01-01T00:00:00Z"
---

# Gruen (2015): Cosmic variance of the galaxy cluster weak lensing signal

## Summary

Weak lensing mass measurements of galaxy clusters typically account for observational shape noise and uncorrelated large-scale structure (LSS) along the line of sight, but neglect intrinsic variations in the projected density profiles of clusters at fixed mass.[^raw] This paper introduces a semi-analytical model for the mass-dependent covariance matrix of cluster convergence profiles, combining analytical templates for scatter in halo concentration, halo ellipticity and orientation, and correlated secondary haloes.[^raw] The model's re-scaling parameters are calibrated against nearly 15,000 haloes ($0.95\times10^{14} \leq M_{200m} \leq 1.5\times10^{15}\,h^{-1}\,M_\odot$) at $z = 0.24533$ from the L1000W cosmological $N$-body simulation.[^raw]

Using Fisher forecasts and simulated weak lensing follow-up surveys, the author demonstrates that ignoring intrinsic profile variations leads to significantly underestimated mass uncertainties—particularly for high-mass clusters and deep observations—and biases both the intrinsic scatter and overall amplitude of calibrated mass-observable relations (MORs).[^raw] Including the full mass-dependent intrinsic covariance in the lensing likelihood recovers unbiased MOR parameters and accurate mass confidence intervals.[^raw]

## Key Claims & Measurements

- **Simulation calibration range:** Model parameters are calibrated at the 10 per cent level to match the empirical cosmic variance of cluster convergence profiles over $M_{200m} \approx 10^{14}\text{--}10^{15}\,h^{-1}\,M_\odot$ and $z = 0.25\text{--}0.5$ using nearly 15,000 haloes at $z = 0.24533$ in the L1000W simulation ($1\,h^{-1}\,\mathrm{Gpc}$ box, $1024^3$ particles of mass $6.98\times10^{10}\,h^{-1}\,M_\odot$).[^raw]
- **BMO truncation radius scaling:** Fitting the mean simulated convergence profiles in $3\text{--}15\ \mathrm{arcmin}$ yields a linear relation between the BMO truncation radius $\tau_{200m}$ and peak height $\nu \in [2.2, 3.7]$: $\tau_{200m} = 3.85 - 0.73\nu$ for $\nu \le 3.7$, and $\tau_{200m} = 1.15$ for $\nu > 3.7$.[^raw]
- **Irreducible lensing mass uncertainty:** At $M_{200m} \approx 10^{15}\,h^{-1}\,M_\odot$ and $z = 0.25$, cosmic variance from intrinsic profile variations and uncorrelated LSS produces an irreducible relative mass uncertainty of $\approx 20$ per cent—three times higher than the uncertainty from uncorrelated LSS alone.[^raw]
- **Diminishing returns of deep follow-up:** For massive clusters, improving survey depth from typical ground-based ($\mathfrak{n} = 10\ \mathrm{arcmin}^{-2}$) to noiseless measurements yields only a modest reduction in mass uncertainty once intrinsic profile covariance is included.[^raw]
- **Bias in mass-observable relations (MOR):** Neglecting intrinsic profile variations in the lensing likelihood of an observable-limited sample of $\sim 100$ clusters (selected above $Y_{\rm lim} = Y_0(M_{200m} = 4\times10^{14}\,h^{-1}\,M_\odot)$ at $z = 0.24533$ with $B = 5/3$, $\sigma_{\rm int} = 0.1$, $\sigma_{\rm obs} = 0.05$) overestimates $\sigma_{\rm int}$ and underestimates the MOR amplitude $A$ at the $\approx 15$ per cent level (and mildly underestimates the slope $B$) due to degeneracy between scatter and scale.[^raw]

## Key Equations & Formalism

- **Observed convergence profile residual:**
  $$\bm{K}=\bm{\kappa}(M)+\bm{E}$$
  where $\bm{K}$ is the observed convergence profile vector across radial bins, $\bm{\kappa}(M)$ is the mean convergence profile at fixed mass $M = M_{200m}$, and $\bm{E}$ is the residual vector.[^raw]

- **Semi-analytical covariance model:**
  $$C(M)=C^{\rm obs}+C^{\rm LSS}+c^{\rm conc}(\nu)C^{\rm conc}(M)+c^{\rm corr}(\nu)C^{\rm corr}(M)+c^{\rm ell}(\nu)C^{\rm ell}(M)$$
  where $C^{\rm obs}$ is observational noise (shape or magnification noise), $C^{\rm LSS}$ is uncorrelated LSS along the line of sight, and $C^{\rm conc}$, $C^{\rm corr}$, $C^{\rm ell}$ are analytical covariance templates for concentration scatter, correlated secondary haloes, and halo ellipticity/orientation, weighted by empirical peak-height-dependent factors $c^{\star}(\nu)$.[^raw]

- **Gaussian mass likelihood:**
  $$\mathcal{L}(\bm{K}|M)=\frac{1}{\sqrt{(2\pi)^n\det(C(M))}} \exp\left(-\frac{1}{2}\bm{E}^{\rm T}C^{-1}(M)\bm{E} \right)$$
  where $n$ is the number of radial bins and $C(M)$ is the mass-dependent covariance matrix.[^raw]

- **Mean projected density profile:**
  $$\Sigma(M)=\kappa(M)\Sigma_{\rm crit}=\Sigma_{\rm 1h, BMO}(M)+\Sigma_{\rm 2h, lin}(M)$$
  combining a smoothly truncated Baltz, Marshall & Oguri (BMO) one-halo NFW profile ($\beta = 2$, truncation $\tau_{200m}$) with a linear two-halo term proportional to the halo bias $b_{\rm h}(M, z)$.[^raw]

- **Fisher information with mass-dependent covariance:**
  $$\mathcal{F}(M)=\left(\frac{\mathrm{d}\bm{\kappa}}{\mathrm{d}M}\right)^T C^{-1} \left(\frac{\mathrm{d}\bm{\kappa}}{\mathrm{d}M}\right) + \frac{1}{2}\mathrm{tr}\left[\left(C^{-1}\frac{\mathrm{d}C}{\mathrm{d}M}\right)^2 \right]$$
  where the second term arises from the mass dependence of $C(M)$ and contributes at most at the per-cent level to $\mathcal{F}(M)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200m}$ | Halo mass within a sphere of overdensity $\Delta = 200$ times mean matter density $\rho_m$ | $h^{-1}\,M_\odot$ |
| $r_{200m}$ | Radius of the sphere enclosing mass $M_{200m}$ | $h^{-1}\,\mathrm{Mpc}$ |
| $\nu$ | Peak height $\delta_c / \sigma(M_{200m}, z)$ with $\delta_c = 1.686$ | dimensionless |
| $\bm{K}$ | Observed convergence profile vector in radial bins | dimensionless |
| $\bm{\kappa}(M)$ | Mean convergence profile of clusters at fixed mass $M$ | dimensionless |
| $\Sigma_{\rm crit}$ | Critical surface mass density ($4.22\times10^{15}\,h\,M_\odot\,\mathrm{Mpc}^{-2}$ at $z_s = 1$) | $h\,M_\odot\,\mathrm{Mpc}^{-2}$ |
| $C(M)$ | Covariance matrix of convergence profile residuals $\bm{E}$ | dimensionless |
| $c_{200m}$ | Halo concentration $r_{200m}/r_{\rm s}$ | dimensionless |
| $\tau_{200m}$ | BMO profile truncation radius in units of $r_{200m}$ | dimensionless |
| $b_{\rm h}(M, z)$ | Linear halo bias | dimensionless |
| $\mathcal{F}(M)$ | Fisher information for cluster mass $M$ | $(h^{-1}\,M_\odot)^{-2}$ |
| $Y, A, B, \sigma_{\rm int}$ | Cluster observable, MOR amplitude, slope, and log-normal intrinsic scatter | $Y$ survey-dependent; $A, B, \sigma_{\rm int}$ dimensionless |

## Data, Mocks & Tools Used

- **L1000W Simulation** (`entities/l1000w`, candidate) — $1\,h^{-1}\,\mathrm{Gpc}$, $1024^3$-particle dark matter simulation (30 $h^{-1}\,\mathrm{kpc}$ resolution) providing nearly 15,000 haloes at $z = 0.24533$ and Born-approximation convergence maps ($z_s = 1$, $\pm 200\,h^{-1}\,\mathrm{Mpc}$ LOS integration).[^raw]
- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — $N$-body code used to run the L1000W simulation.[^raw]
- [WMAP](../entities/wmap.md) — Flat WMAP 7-year cosmology $(\Omega_m, \Omega_b, \sigma_8, h, n) = (0.27, 0.044, 0.79, 0.7, 0.95)$ adopted to match the simulation.[^raw]
- **AMPLE** (`entities/ample`, candidate) — Code referenced for analytical projected BMO profile integration.[^raw]
- **NICAEA** (`entities/nicaea`, candidate) — Cosmological lensing software used in the analysis.[^raw]

## Entities Mentioned

- [WMAP](../entities/wmap.md) — Reference flat 7-year cosmological parameters.
- **L1000W Simulation** (`entities/l1000w`, candidate) — Primary $N$-body simulation and ray-traced/Born convergence map dataset.
- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — Simulation algorithm for L1000W.
- **AMPLE** (`entities/ample`, candidate) — Analytical BMO lensing profile code.
- **NICAEA** (`entities/nicaea`, candidate) — Weak lensing numerical software.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for unbiased cluster mass calibration and MOR constraints.
- [Weak Lensing Profile / Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Cluster convergence $\kappa$ and surface mass density $\Sigma$ profile modeling and likelihoods.
- [Mass-Observable / Mass-Richness Relation](../concepts/mass-richness-relation.md) — Power-law MOR calibration ($A, B, \sigma_{\rm int}$) with weak lensing follow-up and Malmquist/Eddington bias corrections.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Semi-analytical mass-dependent covariance matrix $C(M)$ and Fisher information forecasts.
- [Halo Model](../concepts/halo-model.md) — Superposition of a truncated BMO one-halo profile and a linear two-halo term.
- [NFW Profile](../concepts/nfw-profile.md) — Base dark matter halo density profile before BMO truncation.
- [Projection Effects](../concepts/projection-effects.md) — Uncorrelated LSS along the line of sight ($C^{\rm LSS}$) and correlated secondary haloes ($C^{\rm corr}$).
- [Halo Mass Function](../concepts/halo-mass-function.md) — Mass prior $\mathrm{d}n/\mathrm{d}M$ used in observable-limited survey simulations and Eddington bias correction.

## Limitations & Caveats

- **Small-radius profile discrepancy and resolution limit:** The simulation density maps are discarded inside $\theta \le 1'$ due to resolution effects, and the BMO + linear two-halo mean model moderately overestimates the simulated projected density at $r < 0.3\,r_{200m}$.[^raw]
- **Fixed cosmology and single calibration snapshot:** Model parameters are calibrated at a single snapshot ($z = 0.24533$) in a flat WMAP 7-year cosmology; applying $C(M)$ to other cosmologies assumes potential cosmology dependence of the empirical $c^{\star}(\nu)$ parameters is negligible.[^raw]
- **Constant $\tau_{200m}$ extrapolation:** Above the simulated peak-height range ($\nu > 3.7$), the BMO truncation radius is held constant at $\tau_{200m} = 1.15$.[^raw]
- **Gaussian residual approximation:** The mass likelihood models the convergence residuals $\bm{E}$ as a multivariate Gaussian with zero mean.[^raw]
- **External scatter degeneracy:** Biases in MOR amplitude $A$ and slope $B$ when ignoring intrinsic covariance arise from degeneracy with $\sigma_{\rm int}$ and can be mitigated if $\sigma_{\rm int}$ is tightly constrained externally.[^raw]

## Key Figures

- `fig1.eps` — Top panels illustrating the empirical intrinsic covariance matrix of $\kappa$ profiles ($1\text{--}30\ \mathrm{arcmin}$) for simulated clusters with $M_{200m} = 1.8\text{--}2.2\times10^{14}\,M_\odot$ compared against the semi-analytical model prediction.[^raw]
- `fig2.eps` — Bottom panels decomposing the predicted covariance into uncorrelated LSS ($C^{\rm LSS}$), concentration scatter ($c^{\rm conc}C^{\rm conc}$), correlated haloes ($c^{\rm corr}C^{\rm corr}$), and halo ellipticity and orientation ($c^{\rm ell}C^{\rm ell}$).[^raw]

[^raw]: Gruen, D. (2015). "Cosmic variance of the galaxy cluster weak lensing signal." 2015MNRAS.449.4264G.
