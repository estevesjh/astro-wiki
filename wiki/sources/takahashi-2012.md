---
type: Source
title: "Revising the Halofit Model for the Nonlinear Matter Power Spectrum"
description: "Recalibrates the Smith et al. (2003) halofit fitting formula for the nonlinear matter power spectrum up to k <= 30 h Mpc^-1 and 0 <= z <= 10 using high-resolution N-body simulations across 16 WMAP and Coyote Universe cosmological models."
tags: ["large-scale-structure", "halo-model", "nonlinear-power-spectrum"]
aliases: ["2012ApJ...761..152T", "1208.2701"]
bibcode: "2012ApJ...761..152T"
arxiv: "1208.2701"
doi: "10.1088/0004-637X/761/2/152"
year: 2012
first_author: "Takahashi, Ryuichi"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012ApJ...761..152T"
sources:
  - id: "raw"
    resource: "../../raw/2012ApJ...761..152T"
    title: "Revising the Halofit Model for the Nonlinear Matter Power Spectrum"
    author: "human:takahashi"
    last_modified: "2012-01-01T00:00:00Z"
---

# Takahashi (2012): Revising the Halofit Model for the Nonlinear Matter Power Spectrum

## Summary
This paper revisits and recalibrates the [Halofit](../entities/halofit.md) fitting formula of Smith et al. (2003; S03) for the nonlinear matter power spectrum $P(k)$ using a suite of high-resolution collisionless $N$-body simulations.[^raw] Because the original S03 formula was calibrated on lower-resolution simulations and pure cold dark matter models without baryons, it underestimates small-scale nonlinear power at $k \gtrsim 0.1\,h\,{\rm Mpc}^{-1}$, which degrades cosmological parameter inference for upcoming weak-lensing surveys.[^raw]

Using [Gadget-2](../entities/gadget-2.md) with [2LPT](../entities/2lptic.md) initial conditions generated from [CAMB](../entities/camb.md) linear power spectra, the authors simulate 16 flat cosmological models: 6 around [WMAP](../entities/wmap.md) 1-, 3-, 5-, and 7-year best-fit parameters (including constant dark energy equation-of-state variations $w = -0.8$ and $-1.2$) and 10 models (`m00`–`m09`) from the **Coyote Universe** (`entities/coyote-universe`, candidate) suite.[^raw] Combining nested box sizes ($L = 2000, 800, 320\,h^{-1}\,{\rm Mpc}$ for WMAP models and $1000, 320\,h^{-1}\,{\rm Mpc}$ for Coyote models) with particle-position folding, they expand the halofit parameterization from $30$ to $35$ parameters and add explicit $\Omega_{\rm w}(z)(1+w)$ terms.[^raw] The revised model achieves $5\%$ precision for $k \leq 1\,h\,{\rm Mpc}^{-1}$ at $0 \leq z \leq 10$ and $10\%$ precision for $1 \leq k \leq 10\,h\,{\rm Mpc}^{-1}$ at $0 \leq z \leq 3$, and improves agreement with ray-tracing weak-lensing simulations and lensed CMB temperature power spectra.[^raw]

## Key Claims & Measurements
- **Fitting-formula precision and range:** The revised halofit formula reproduces the simulated nonlinear matter power spectrum over $k \leq 30\,h\,{\rm Mpc}^{-1}$ and $0 \leq z \leq 10$, achieving $5\%$ precision for $k \leq 1\,h\,{\rm Mpc}^{-1}$ at $0 \leq z \leq 10$ and $10\%$ precision for $1 \leq k \leq 10\,h\,{\rm Mpc}^{-1}$ at $0 \leq z \leq 3$.[^raw]
- **Parameter expansion:** The number of fitting parameters is increased from $30$ in the original S03 halofit model to $35$, including dark energy $w \neq -1$ correction terms in $\log_{10} a_{\rm n}$ and $\log_{10} b_{\rm n}$, and taking the absolute value of $\alpha_{\rm n}$ to prevent divergence in the two-halo term.[^raw]
- **Simulation convergence and Cosmic Emulator cross-check:** The $N$-body power spectra agree with higher-resolution runs within $2\%$ ($6\%$) for $k < 10$ ($30$) $h\,{\rm Mpc}^{-1}$, and agree with the **Cosmic Emulator** (`entities/cosmic-emulator`, candidate) within $3\%$ for $0.1 < k < 3\,h\,{\rm Mpc}^{-1}$ at $0 \leq z \leq 1$.[^raw]
- **Impact on weak lensing and CMB lensing:** Compared to the original S03 halofit, the revised model matches **RAYTRIX** (`entities/raytrix`, candidate) ray-tracing convergence power spectra and correlation functions at $z_s = 0.8$ and $1.5$ significantly better, and enhances the lensed CMB temperature power spectrum at $\ell > 4000$ by $\sim 10\%$.[^raw]
- **Public implementation:** The revised halofit model was implemented in [CAMB](../entities/camb.md) (Oct. 2012 release).[^raw]

## Key Equations & Formalism
- **Total dimensionless nonlinear power spectrum** decomposed into two-halo ($\Delta_{\rm Q}^2$) and one-halo ($\Delta_{\rm H}^2$) terms:
  $$\Delta^2(k) = \frac{k^3 P(k)}{2\pi^2} = \Delta_{\rm Q}^2(k) + \Delta_{\rm H}^2(k)$$
  where $\Delta_{\rm Q}^2(k)$ dominates on quasi-linear/large scales and $\Delta_{\rm H}^2(k)$ dominates on small/nonlinear scales.[^raw]
- **Two-halo term** expressed in terms of the linear dimensionless power spectrum $\Delta_{\rm L}^2(k) = k^3 P_{\rm L}(k)/(2\pi^2)$ and dimensionless wavenumber $y = k/k_\sigma$:
  $$\Delta_{\rm Q}^2(k) = \Delta_{\rm L}^2(k) \left[\frac{\left\{ 1+ \Delta_{\rm L}^2(k) \right\}^{\beta_{\rm n}}}{1+\alpha_{\rm n} \Delta_{\rm L}^2(k)} \right] e^{-f(y)}$$
  where $f(y) = y/4 + y^2/8$ and $\alpha_{\rm n}, \beta_{\rm n}$ are polynomials in the effective spectral index $n_{\rm eff}$ and curvature $C$.[^raw]
- **One-halo term** with revised polynomial coefficients ($a_{\rm n}, b_{\rm n}, c_{\rm n}, \gamma_{\rm n}, \mu_{\rm n}, \nu_{\rm n}$) and $\mu_{\rm n} = 0$:
  $$\Delta_{\rm H}^2(k) = \frac{\Delta_{\rm H}^{\prime 2}(k)}{1 + \mu_{\rm n} y^{-1} +\nu_{\rm n} y^{-2}}, \qquad \Delta_{\rm H}^{\prime 2}(k) = \frac{a_{\rm n} y^{3 f_1(\Omega_{\rm m})}}{1+ b_{\rm n} y^{f_2(\Omega_{\rm m})}+ \left[ c_{\rm n} f_3(\Omega_{\rm m}) y \right]^{3-\gamma_{\rm n}}}$$
  where $f_1(\Omega_{\rm m}) = \Omega_{\rm m}^{-0.0307}$, $f_2(\Omega_{\rm m}) = \Omega_{\rm m}^{-0.0585}$, and $f_3(\Omega_{\rm m}) = \Omega_{\rm m}^{0.0743}$ depend on the matter density parameter $\Omega_{\rm m}$ at redshift $z$.[^raw]
- **Nonlinear scale and spectral shape parameters** defined via Gaussian-filtered linear variance $\sigma^2(R)$:
  $$\sigma^2(k_\sigma^{-1}) = 1 \quad \text{with} \quad \sigma^2(R) = \int d\ln k\,\Delta_{\rm L}^2(k) e^{-k^2 R^2}, \qquad n_{\rm eff} + 3 = -\left.\frac{d\ln\sigma^2(R)}{d\ln R}\right|_{\sigma=1}, \qquad C = -\left.\frac{d^2\ln\sigma^2(R)}{d\ln R^2}\right|_{\sigma=1}$$
  evaluated at the nonlinear scale $R = k_\sigma^{-1}$.[^raw]
- **Weak-lensing convergence power spectrum** in the Limber projection:
  $$C_\ell = \int_0^{z_s} dz\, W(z, z_s) P\left(k = \frac{\ell}{\chi(z)}; z\right)$$
  where $W(z, z_s)$ is the radial lensing weight function for source redshift $z_s$ and $\chi(z)$ is the comoving distance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(k)$ | Nonlinear matter power spectrum | $h^{-3}\,{\rm Mpc}^3$ |
| $P_{\rm L}(k)$ | Linear matter power spectrum | $h^{-3}\,{\rm Mpc}^3$ |
| $\Delta^2(k)$ | Dimensionless nonlinear power spectrum, $k^3 P(k)/(2\pi^2)$ | dimensionless |
| $\Delta_{\rm Q}^2(k), \Delta_{\rm H}^2(k)$ | Two-halo (quasi-linear) and one-halo terms | dimensionless |
| $k_\sigma$ | Nonlinear transition wavenumber where $\sigma(k_\sigma^{-1}) = 1$ | $h\,{\rm Mpc}^{-1}$ |
| $y$ | Dimensionless wavenumber, $k/k_\sigma$ | dimensionless |
| $n_{\rm eff}$ | Effective spectral index of $\sigma^2(R)$ at $\sigma = 1$ | dimensionless |
| $C$ | Spectral curvature, $-d^2\ln\sigma^2(R)/d\ln R^2$ at $\sigma = 1$ | dimensionless |
| $\Omega_{\rm m}, \Omega_{\rm b}, \Omega_{\rm w}$ | Matter, baryon, and dark energy density parameters | dimensionless |
| $w$ | Constant dark energy equation-of-state parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,{\rm Mpc}$ | dimensionless |
| $C_\ell$ | Weak-lensing convergence or lensed CMB angular power spectrum | dimensionless |

## Data, Mocks & Tools Used
- [Gadget-2](../entities/gadget-2.md) — Tree-PM $N$-body code with a $2048^3$ PM grid used to evolve $1024^3$ dark matter particles across 16 cosmological models.[^raw]
- [2LPT](../entities/2lptic.md) — Second-order Lagrangian perturbation theory code used to generate simulation initial conditions at $z_{\rm in} = 99$.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute initial linear matter power spectra and unlensed/lensed CMB power spectra, and hosting the public Oct. 2012 implementation of the revised halofit.[^raw]
- [Halofit](../entities/halofit.md) — Baseline Smith et al. (2003) nonlinear matter power spectrum model recalibrated in this work.[^raw]
- **Coyote Universe** (`entities/coyote-universe`, candidate) & **Cosmic Emulator** (`entities/cosmic-emulator`, candidate) — 10 cosmological models (`m00`–`m09`) simulated for parameter-dependence checks and cross-checked against the Cosmic Emulator.[^raw]
- **RAYTRIX** (`entities/raytrix`, candidate) — Ray-tracing weak-lensing simulation suite ($1000$ realizations of $5 \times 5\,{\rm deg}^2$) used to validate the revised convergence power spectra and correlation functions.[^raw]

## Entities Mentioned
- [Halofit](../entities/halofit.md) — Nonlinear matter power spectrum fitting model revised from 30 to 35 parameters.
- [Gadget-2](../entities/gadget-2.md) — $N$-body tree-PM simulation code used for all new runs.
- [2LPT](../entities/2lptic.md) — Initial-condition generator at $z_{\rm in} = 99$.
- [CAMB](../entities/camb.md) — Linear power spectrum and CMB lensing code; hosts the revised halofit implementation.
- [WMAP](../entities/wmap.md) — Source of 1-, 3-, 5-, and 7-year best-fit cosmological parameter sets.
- [CFHTLS](../entities/cfhtls.md) — Current cosmic shear survey motivating accurate $P(k)$.
- [SDSS](../entities/sdss.md) — Current cosmic shear survey motivating accurate $P(k)$.
- [COSMOS](../entities/cosmos.md) — Current cosmic shear survey motivating accurate $P(k)$.
- [Subaru HSC](../entities/hsc.md) — Upcoming wide-field weak-lensing survey ($\sim 1500\,{\rm deg}^2$) requiring percent-level $P(k)$.
- [DES](../entities/des.md) — Upcoming weak-lensing survey requiring accurate $P(k)$ at $k < 10\,h\,{\rm Mpc}^{-1}$.
- [LSST](../entities/rubin-lsst.md) — Upcoming weak-lensing survey requiring accurate $P(k)$ at $k < 10\,h\,{\rm Mpc}^{-1}$.
- **Coyote Universe** (`entities/coyote-universe`, candidate) — 38-model simulation suite from which 10 models (`m00`–`m09`) are adopted.
- **Cosmic Emulator** (`entities/cosmic-emulator`, candidate) — Interpolated $P(k)$ emulator used for $3\%$ cross-validation at $0.1 < k < 3\,h\,{\rm Mpc}^{-1}$ and $0 \leq z \leq 1$.
- **RAYTRIX** (`entities/raytrix`, candidate) — Ray-tracing code used to generate 1000 weak-lensing convergence maps for validation.

## Concepts Covered
- **Nonlinear Matter Power Spectrum** (`concepts/nonlinear-matter-power-spectrum`, candidate) — Primary physical observable modeled and recalibrated up to $k \leq 30\,h\,{\rm Mpc}^{-1}$ and $0 \leq z \leq 10$.
- [Halo Model](../concepts/halo-model.md) — One-halo and two-halo decomposition underpinning the halofit functional form.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing convergence power spectra and correlation functions tested against ray-tracing simulations.
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing of CMB temperature anisotropies, showing $\sim 10\%$ enhancement at $\ell > 4000$.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constant $w \neq -1$ models ($w \in [-1.242, -0.7]$ across WMAP7a/b and Coyote) incorporated via $\Omega_{\rm w}(z)(1+w)$ terms.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed as a caveat: baryon cooling enhances and AGN feedback suppresses small-scale $P(k)$ by $> 10\%$ at $k > 1\,h\,{\rm Mpc}^{-1}$.

## Limitations & Caveats
- **Dark-matter-only calibration:** The fitting formula is calibrated solely on collisionless dark matter $N$-body simulations and does not include baryon cooling or AGN feedback, which can alter $P(k)$ by $> 10\%$ at $k > 1\,h\,{\rm Mpc}^{-1}$.[^raw]
- **Zero neutrino mass:** Massive neutrinos, which suppress small-scale power below the freestreaming scale ($k \simeq 0.1\,h\,{\rm Mpc}^{-1}$), are not included in the fitting formula.[^raw]
- **Constant $w$ and flat geometry:** The calibration assumes spatially flat cosmologies ($\Omega_{\rm w} = 1 - \Omega_{\rm m}$) and a redshift-independent dark energy equation of state $w$.[^raw]
- **Wavenumber and redshift bounds:** The formula is validated only up to $k \leq 30\,h\,{\rm Mpc}^{-1}$ and $0 \leq z \leq 10$, with maximum fitted $k_{\rm max}$ decreasing from $30\,h\,{\rm Mpc}^{-1}$ at $z = 0, 0.35$ to $2\,h\,{\rm Mpc}^{-1}$ at $z = 10$ due to shot-noise limits.[^raw]

## Key Figures
- `f1.eps` — Ratio of simulated $P(k)$ from $L = 2000, 800, 320\,h^{-1}\,{\rm Mpc}$ boxes (including $n=2$ folding) to the original S03 halofit for WMAP5 at $z = 0.35, 1, 3, 5, 10$, showing box-connection wavenumbers, shot-noise curves, and $k_{\rm max}$.[^raw]
- `f2.eps` — Ratio of $L = 1000\,h^{-1}\,{\rm Mpc}$ simulated $P(k)$ to the Cosmic Emulator across the 10 Coyote models at $z = 0$ and $z = 1$, demonstrating agreement within $3\%$.[^raw]
- `f3.eps` — Extracted in raw directory (caption omitted in truncated text excerpt).
- `f4.eps` — Extracted in raw directory (caption omitted in truncated text excerpt).
- `f5.eps` — Extracted in raw directory (caption omitted in truncated text excerpt).
- `f6.eps` — Extracted in raw directory (caption omitted in truncated text excerpt).
- `f7.eps` — Extracted in raw directory (caption omitted in truncated text excerpt).

[^raw]: Takahashi, Ryuichi (2012). "Revising the Halofit Model for the Nonlinear Matter Power Spectrum." 2012ApJ...761..152T.
