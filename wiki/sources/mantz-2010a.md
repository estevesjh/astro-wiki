---
type: Source
title: "The observed growth of massive galaxy clusters - I. Statistical methods and cosmological constraints"
description: "Derives simultaneous constraints on cosmological parameters and X-ray scaling relations using a self-consistent statistical framework applied to 238 ROSAT All-Sky Survey clusters and 94 Chandra/ROSAT follow-up observations."
tags: ["cluster-cosmology", "x-ray-clusters", "dark-energy"]
aliases: ["2010MNRAS.406.1759M", "0909.3098"]
bibcode: "2010MNRAS.406.1759M"
arxiv: "0909.3098"
doi: "10.1111/j.1365-2966.2010.16992.x"
year: 2010
first_author: "Mantz, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010MNRAS.406.1759M"
sources:
  - id: "raw"
    resource: "../../raw/2010MNRAS.406.1759M"
    title: "The observed growth of massive galaxy clusters - I. Statistical methods and cosmological constraints"
    author: "human:mantz"
    last_modified: "2010-01-01T00:00:00Z"
---

# Mantz (2010): The observed growth of massive galaxy clusters - I. Statistical methods and cosmological constraints

## Summary
This paper is the first in a series presenting simultaneous constraints on cosmological parameters and X-ray cluster scaling relations from observations of the growth of massive, X-ray flux-selected galaxy clusters.[^raw] The authors develop and apply a unified, first-principles likelihood framework that jointly models the survey selection function, the dark matter halo mass function, and the multivariate scaling relations—capturing parameter covariances and accounting for Malmquist and Eddington biases across both survey and follow-up data.[^raw]

The cluster data set (referred to as the cluster X-ray Luminosity Function, XLF) comprises 238 X-ray luminous clusters at $z < 0.5$ drawn from three wide-area samples based on the [ROSAT All-Sky Survey (RASS)](../entities/rass.md) (BCS, REFLEX, and Bright MACS), combined with follow-up [Chandra X-ray Observatory](../entities/chandra.md) or [ROSAT](../entities/rosat.md) observations of 94 of these clusters.[^raw] Cluster total masses are calibrated using gas mass ($M_{\rm gas}$) within $r_{500}$ as a low-scatter mass proxy, anchored by the six lowest-redshift ($z < 0.15$) clusters from the gas mass fraction ($f_{\rm gas}$) analysis of Allen et al. (2008).[^raw]

Incorporating conservative systematic allowances and standard priors on $h$ and $\Omega_{\rm b} h^2$, the XLF data alone tightly constrain flat $\Lambda$CDM and constant-$w$ dark energy models, improving upon earlier results by a factor of 2–3.[^raw] When combined with full $f_{\rm gas}$ data, [WMAP](../entities/wmap.md) 5-year CMB anisotropies, Union Type Ia supernovae (SNIa), and [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) from [SDSS](../entities/sdss.md) and [2dF Galaxy Redshift Survey](../entities/2df.md), the joint analysis yields precision constraints on evolving dark energy models consistent with a cosmological constant ($w = -1$).[^raw]

## Key Claims & Measurements
- **Flat $\Lambda$CDM (XLF only):** $\Omega_{\rm m} = 0.23 \pm 0.04$ and $\sigma_8 = 0.82 \pm 0.05$, using Hubble Key Project ($h = 0.72 \pm 0.08$) and BBN ($\Omega_{\rm b} h^2 = 0.0214 \pm 0.002$) priors.[^raw]
- **Flat $\Lambda$CDM (XLF + WMAP5):** $\Omega_{\rm m} = 0.26 \pm 0.02$ and $\sigma_8 = 0.80 \pm 0.02$.[^raw]
- **Flat $\Lambda$CDM (All combined: XLF + $f_{\rm gas}$ + WMAP5 + SNIa + BAO):** $\Omega_{\rm m} = 0.257 \pm 0.015$ and $\sigma_8 = 0.80 \pm 0.02$.[^raw]
- **Constant $w$ (XLF only):** $\Omega_{\rm m} = 0.23 \pm 0.04$, $\sigma_8 = 0.82 \pm 0.05$, and $w = -1.01 \pm 0.20$.[^raw]
- **Constant $w$ (XLF + WMAP5):** $\Omega_{\rm m} = 0.27 \pm 0.04$, $\sigma_8 = 0.78 \pm 0.04$, and $w = -0.95 \pm 0.14$.[^raw]
- **Constant $w$ (XLF + $f_{\rm gas}$):** $\Omega_{\rm m} = 0.22 \pm 0.04$, $\sigma_8 = 0.83 \pm 0.05$, and $w = -1.06 \pm 0.15$.[^raw]
- **Constant $w$ (All combined):** $\Omega_{\rm m} = 0.272 \pm 0.016$, $\sigma_8 = 0.79 \pm 0.03$, and $w = -0.96 \pm 0.06$.[^raw]
- **Evolving $w$ ($w_0, w_a$ parametrization, All combined):** $\Omega_{\rm m} = 0.256 \pm 0.016$, $\sigma_8 = 0.80 \pm 0.03$, $w_0 = -0.93 \pm 0.16$, and $w_a = -0.13^{+0.47}_{-0.73}$ (with XLF + WMAP5 yielding $w_0 = -0.77 \pm 0.31$ and $w_a = -0.34^{+0.72}_{-1.42}$).[^raw]
- **Evolving $w$ ($w_0, w_{\rm et}$ parametrization, All combined, marginalizing over $0.5 < a_{\rm t} < 0.95$):** $\Omega_{\rm m} = 0.257 \pm 0.016$, $\sigma_8 = 0.80 \pm 0.03$, $w_0 = -0.88 \pm 0.21$, and $w_{\rm et} = -1.05^{+0.20}_{-0.36}$ (with XLF + WMAP5 yielding $w_0 = -0.73 \pm 0.40$ and $w_{\rm et} = -1.10^{+0.59}_{-0.39}$).[^raw]
- **Dark Energy Task Force Figure of Merit:** The combined data achieve a [DETF](../entities/detf.md) figure of merit $[\sigma(w_{\rm p})\sigma(w_a)]^{-1} = 15.5$, compared with $8.3$ from WMAP5 + SNIa + BAO alone.[^raw]
- **Mass Function Robustness:** Repeating the analysis with the Tinker et al. (2008) mass function at overdensity $1600\Omega_{\rm m}(z)$ (versus the fiducial $300\Omega_{\rm m}(z)$) or the Jenkins et al. (2001) mass function at $324\Omega_{\rm m}(z)$ produces virtually identical cosmological constraints.[^raw]
- **Chandra Calibration Update:** Incorporating the January 2009 Chandra ACIS soft-energy effective area update increases the inferred $f_{\rm gas}$ by $\sim 10\%$, shifting $\Omega_{\rm m}$ and $\sigma_8$ downward by $\approx 0.02$ while leaving $w$ unaffected.[^raw]

## Key Equations & Formalism
- **Chevallier-Polarski-Linder evolving dark energy equation of state:**
  $$w(a) = w_0 + w_a(1 - a)$$
  where $a = 1/(1+z)$ is the scale factor, $w_0$ is the present-day equation of state, and $w_0 + w_a$ is the high-redshift value.[^raw]
- **Generalized evolving dark energy equation of state (Rapetti et al. 2005):**
  $$w(z) = \frac{w_{\rm et} z + w_0 z_{\rm t}}{z + z_{\rm t}}$$
  where $w_{\rm et}$ is the early-time equation of state and $z_{\rm t}$ is the transition redshift (marginalized over transition scale factor $0.5 < a_{\rm t} < 0.95$).[^raw]
- **Universal halo mass function:**
  $$\frac{dn(M,z)}{dM} = \frac{\bar{\rho}_{\rm m}}{M} \frac{d\ln \sigma^{-1}}{dM} f(\sigma)$$
  where $\bar{\rho}_{\rm m}$ is the mean comoving matter density and $f(\sigma)$ is the Tinker et al. (2008) fitting function.[^raw]
- **Linearly evolved density variance:**
  $$\sigma^2(M,z) = \frac{1}{2\pi^2} \int_0^\infty k^2 P(k,z) |W_M(k)|^2 \, dk$$
  where $P(k,z)$ is the linear matter power spectrum at redshift $z$ and $W_M(k)$ is the Fourier transform of a spherical top-hat window enclosing mass $M = 4\pi \bar{\rho}_{\rm m} r^3 / 3$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_\Delta$ | Cluster radius within which mean density is $\Delta \rho_{\rm c}(z)$ | Mpc |
| $f_{\rm gas}$ | Cluster gas mass fraction ($M_{\rm gas}/M_{\rm tot}$) within $r_{500}$ | dimensionless |
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $\Omega_{\rm b} h^2$ | Physical baryon density parameter | dimensionless |
| $\sigma_8$ | Present-day linear rms density fluctuation at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 / 100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | dimensionless |
| $w, w_0, w_a, w_{\rm et}$ | Dark energy equation of state parameters | dimensionless |
| $a_{\rm t}, z_{\rm t}$ | Transition scale factor and redshift for evolving $w(z)$ | dimensionless |
| $\beta_0^{\ell m}, \beta_1^{\ell m}$ | Nominal X-ray luminosity–mass scaling relation parameters | dimensionless |
| $\beta_0^{tm}, \beta_1^{tm}$ | Nominal temperature–mass scaling relation parameters | dimensionless |
| $\sigma_{\ell m}, \sigma_{tm}, \rho_{\ell tm}$ | Marginal scatters and scatter correlation in scaling relations | dimensionless |
| $\eta_g, \eta_L$ | Logarithmic slopes of cluster gas mass and luminosity profiles | dimensionless |

## Data, Mocks & Tools Used
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — source of the 238 X-ray flux-selected galaxy clusters ($z < 0.5$) drawn from the BCS, REFLEX, and Bright MACS samples.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) and [ROSAT](../entities/rosat.md) — follow-up X-ray observations for 94 clusters to measure luminosity, temperature, and $M_{\rm gas}$ within $r_{500}$, plus 42 relaxed clusters ($z < 1.1$, or 6 clusters at $z < 0.15$ for XLF mass calibration) for the $f_{\rm gas}$ test.[^raw]
- [WMAP](../entities/wmap.md) — 5-year CMB anisotropy data and March 2008 likelihood code.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [2dF Galaxy Redshift Survey](../entities/2df.md) — BAO distance ratio constraints at $z = 0.25$ and $z = 0.35$.[^raw]
- Union SNIa compilation (307 Type Ia supernovae) — combined with XLF, $f_{\rm gas}$, WMAP5, and BAO data for dark energy constraints.[^raw]

## Entities Mentioned
- [ROSAT](../entities/rosat.md) — X-ray observatory providing RASS and follow-up observations.
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — parent survey for the 238-cluster XLF sample.
- [Chandra X-ray Observatory](../entities/chandra.md) — primary follow-up X-ray observatory for $M_{\rm gas}$, temperature, and $f_{\rm gas}$ calibration.
- [WMAP](../entities/wmap.md) — 5-year CMB data combined with XLF.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — galaxy survey contributing to BAO constraints.
- [2dF Galaxy Redshift Survey](../entities/2df.md) — galaxy survey contributing to BAO constraints.
- [Dark Energy Task Force (DETF)](../entities/detf.md) — figure-of-merit benchmark for dark energy constraints.
- [Planck](../entities/planck.md) — future SZ cluster survey noted for near-term improvements.
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — SZ cluster survey noted for near-term improvements.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ cluster survey noted for near-term improvements.
- [Dark Energy Survey (DES)](../entities/des.md) — optical/NIR cluster survey noted for near-term improvements.
- [Pan-STARS](../entities/pan-starrs.md) — optical/NIR cluster survey noted for near-term improvements.
- [eROSITA](../entities/erosita.md) — future X-ray cluster survey noted in conclusions.
- [Large Synoptic Survey Telescope (LSST)](../entities/rubin-lsst.md) — future optical cluster survey noted in conclusions.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — simultaneous cosmological and scaling-relation inference from X-ray cluster counts and growth of structure.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) and Jenkins et al. (2001) universal mass functions with systematic priors on shape and evolution.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — constraints on constant $w$, $(w_0, w_a)$, and $(w_0, w_{\rm et})$ models.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — external geometric probe combined with cluster XLF data.
- [Cosmic Shear](../concepts/cosmic-shear.md) — independent cosmological probe compared against cluster constraints.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — addressed via non-thermal pressure support and baryon depletion systematic allowances in the $f_{\rm gas}$ mass calibration.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray $M_{\rm gas}$ and $f_{\rm gas}$ calibration, with gravitational lensing noted as a complementary future mass-scale calibrator.
- [Bayesian Inference](../concepts/bayesian-inference.md) — self-consistent joint likelihood and MCMC parameter estimation with systematic marginalization.

## Limitations & Caveats
- **Systematic Uncertainties in $f_{\rm gas}$:** The dominant systematic limitation on $\Omega_{\rm m}$ is the 20% systematic allowance on baryon depletion in clusters relative to the cosmic mean, while $\sigma_8$ is limited by uncertainties in non-thermal pressure support and overall X-ray temperature calibration.[^raw]
- **Nonlinear Dark Energy Perturbations:** Numerical simulations of the halo mass function used in the model assume uniform dark energy even when $w \neq -1$; linear dark energy perturbations are propagated, but nonlinear effects on the mass function are not modeled, which may underestimate the data's discriminating power.[^raw]
- **Fixed Spectral Index:** In XLF-only fits (without CMB data), the scalar spectral index is fixed to $n_{\rm s} = 0.95$ because the cluster mass range spans a narrow range in spatial scale.[^raw]
- **Statistical Precision on Dark Energy:** XLF constraints on dark energy parameters remain statistically limited, motivating the incorporation of larger X-ray, SZ, and optical cluster surveys with well-understood selection functions.[^raw]

## Key Figures
- `fig1a.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig1b.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig2.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig3a.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig3b.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig4.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig5a.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig5b.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig6.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]
- `fig7.eps` — extracted in raw directory (caption not included in the provided text excerpt).[^raw]

[^raw]: Mantz, A. (2010). "The observed growth of massive galaxy clusters - I. Statistical methods and cosmological constraints." 2010MNRAS.406.1759M.
