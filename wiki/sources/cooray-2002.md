---
type: Source
title: "Halo models of large scale structure"
description: "Comprehensive review of the halo-based description of non-linear gravitational clustering and its applications to galaxy clustering, velocity/momentum fields, weak lensing, and secondary CMB anisotropies."
tags: ["cosmology", "halo-model", "large-scale-structure"]
aliases: ["2002PhR...372....1C", "astro-ph/0206508"]
bibcode: "2002PhR...372....1C"
arxiv: "astro-ph/0206508"
doi: "10.1016/S0370-1573(02)00276-4"
year: 2002
first_author: "Cooray, Asantha"
journal: "Phys. Rep."
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002PhR...372....1C"
sources:
  - id: "raw"
    resource: "../../raw/2002PhR...372....1C"
    title: "Halo models of large scale structure"
    author: "human:cooray"
    last_modified: "2002-01-01T00:00:00Z"
---

# Cooray (2002): Halo models of large scale structure

## Summary
This review develops the formalism and astrophysical applications of the halo-based description of non-linear gravitational clustering, building on the cluster-model framework of Neyman & Scott and the galaxy-formation paradigm of White & Rees.[^raw] In this approach, all mass in the Universe is associated with collapsed, virialized dark matter halos characterized by a halo mass function, a spatial halo bias relative to the linear density field, and an internal halo density profile.[^raw] By combining these ingredients—calibrated against analytical models and numerical $N$-body simulations—the halo model bridges the linear regime described by perturbation theory and the strongly non-linear regime on scales below a few Megaparsecs where perturbation theory breaks down.[^raw]

Beyond modeling the dark matter density field itself, the review applies the halo framework to biased tracers and derived physical fields by assuming halos are in virial equilibrium and relating baryonic or dynamical properties to halo mass.[^raw] Applications covered include the spatial distribution of galaxies as a function of galaxy type, non-linear velocity, momentum, and pressure fields, weak gravitational lensing, and secondary anisotropies in the cosmic microwave background (CMB) such as the thermal and kinematic Sunyaev-Zel'dovich effects and the non-linear Integrated Sachs-Wolfe (Rees-Sciama) effect.[^raw]

## Key Claims & Measurements
- The inverse Hubble distance today is $c H_0^{-1} = 2997.9\,h^{-1}\,\mathrm{Mpc}$ in adiabatic cold dark matter (CDM) models.[^raw]
- Linear and higher-order perturbation theory break down in the highly non-linear regime, typically on scales smaller than a few Megaparsecs, whereas the halo model bridges the linear and non-linear clustering regimes.[^raw]
- The analytical approximation for the linear growth factor, $G(z) \approx \frac{5}{2} \frac{\Omega_m(z)/(1+z)}{\Omega_m(z)^{4/7} - \Omega_\Lambda(z) + (1 - \Omega_m(z)/2)(1 + \Omega_\Lambda(z)/70)}$, is accurate to a few percent.[^raw]
- In the non-linear Integrated Sachs-Wolfe (Rees-Sciama) effect, assuming perfect correlation between density and momentum fields ($P_{\delta\dot{\delta}} \sim \sqrt{P_{\delta\delta} P_{\dot{\delta}\dot{\delta}}}$) produces a $10\%$ reduction in angular power at multipoles $100 \le l \le 1000$ relative to summing the linear and non-linear contributions independently.[^raw]
- The full non-linear ISW correction increases angular power by roughly two orders of magnitude at $l \sim 1000$ compared to linear theory, while replacing the linear density power spectrum with the halo-model non-linear density power spectrum changes power by at most an order of magnitude.[^raw]
- While statistically averaged clustering measurements are well reproduced by the halo model, individual configurations of higher-order correlations are only reproduced at the $20\%$ level due to simplifying assumptions such as spherical halos and neglecting substructure.[^raw]

## Key Equations & Formalism
- Cosmological expansion rate for adiabatic CDM models with curvature and a cosmological constant:
  $$H^2(z) = H_0^2 \left[ \Omega_m(1+z)^3 + \Omega_K (1+z)^2 + \Omega_\Lambda \right]$$
  where $\Omega_m = \Omega_c + \Omega_b$ is the matter density parameter, $\Omega_\Lambda$ is the cosmological constant contribution, and $\Omega_K = 1 - \sum_i \Omega_i$ is the spatial curvature contribution.[^raw]
- Variance of the smoothed matter density field on scale $R$:
  $$\sigma^2(R) = \int \frac{dk}{k}\,\frac{k^3\,P(k)}{2\pi^2}\, |W(kR)|^2$$
  where $P(k)$ is the matter power spectrum and $W(kR)$ is the Fourier transform of the smoothing window (e.g., real-space top-hat or Gaussian).[^raw]
- Linear density perturbation growth factor:
  $$G(r) \propto \frac{H(r)}{H_0} \int_{z(r)}^\infty dz'\,(1+z') \left[\frac{H_0}{H(z')}\right]^3$$
  where $r(z) = \int_0^z dz'/H(z')$ is the conformal distance (with $c=1$) and $G \propto a = (1+z)^{-1}$ as $\Omega_m \to 1$.[^raw]
- Power spectrum of time-evolving potential fluctuations for the full (linear plus non-linear) ISW effect in a flat universe ($\Omega_K = 0$):
  $$P_{\dot{\Phi}\dot{\Phi}}(k, r) = \frac{9}{4} \left(\frac{\Omega_m}{a}\right)^2 \left(\frac{H_0}{k}\right)^4 \left[\left(\frac{\dot{a}}{a}\right)^2 P_{\delta\delta}(k, r) - 2\frac{\dot{a}}{a} P_{\delta\dot{\delta}}(k, r) + P_{\dot{\delta}\dot{\delta}}(k, r)\right]$$
  where $a$ is the scale factor, $P_{\delta\delta}$ is the matter density power spectrum, $P_{\dot{\delta}\dot{\delta}}$ is the power spectrum of density time derivatives (sourced by the momentum divergence $\dot{\delta}(k) = i\mathbf{k}\cdot\mathbf{p}(\mathbf{k})$), and $P_{\delta\dot{\delta}}$ is their cross-power spectrum.[^raw]
- Limber approximation for the ISW angular power spectrum at high multipoles $l$:
  $$C_l^{\mathrm{ISW}} = \int dr\,\frac{\left[W^{\mathrm{ISW}}\right]^2}{d_A^2}\, P_{\dot{\Phi}\dot{\Phi}}\left(k = \frac{l}{d_A}, r\right)$$
  where $W^{\mathrm{ISW}}$ is the ISW window function and $d_A$ is the angular diameter distance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $H(z)$ | Hubble expansion rate at redshift $z$ | $c H_0^{-1} = 2997.9\,h^{-1}\,\mathrm{Mpc}$ today |
| $\Omega_m, \Omega_\Lambda, \Omega_K$ | Matter, cosmological constant, and curvature density parameters | dimensionless ($\rho_i/\rho_{\mathrm{crit}}$) |
| $r(z), d_A$ | Conformal distance (lookback time) and angular diameter distance | $h^{-1}\,\mathrm{Mpc}$ ($c=1$) |
| $\delta(\mathbf{x})$ | Matter density contrast, $\rho(\mathbf{x})/\bar{\rho} - 1$ | dimensionless |
| $P(k)$ | Matter two-point power spectrum | $\mathrm{Mpc}^3$ or $h^{-3}\,\mathrm{Mpc}^3$ |
| $\Delta(k)$ | Dimensionless logarithmic power spectrum, $k^3 P(k)/(2\pi^2)$ | dimensionless |
| $\sigma(R)$ | Root-mean-square density fluctuation smoothed on scale $R$ | dimensionless |
| $B, T$ | Matter bispectrum and connected trispectrum in Fourier space | Fourier 3- and 4-point spectra |
| $G(r)$ | Linear theory density growth factor | dimensionless ($G \propto a$ for $\Omega_m \to 1$) |
| $T(k)$ | Matter transfer function | dimensionless ($T(0) = 1$) |
| $\Phi(k)$ | Gravitational potential perturbation in Fourier space | dimensionless ($c=1$) |
| $C_l^{\mathrm{ISW}}$ | Angular power spectrum of the Integrated Sachs-Wolfe effect | dimensionless |

## Data, Mocks & Tools Used
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Cited as a wide-field galaxy redshift survey providing large-scale clustering constraints.[^raw]
- [Sloan Digital Sky Survey](../entities/sdss.md) — Cited as an imaging and redshift survey for large-scale structure and angular correlation function covariance applications.[^raw]
- **Hubble Volume Simulations** (`entities/hubble-volume`, candidate) — Large-volume $N$-body simulations of the Virgo consortium used to calibrate halo abundance and spatial distribution.[^raw]
- **GIF Simulations** (`entities/gif`, candidate) — Numerical simulations combined with semi-analytic galaxy formation models to illustrate galaxy versus dark matter evolution.[^raw]

## Entities Mentioned
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Wide-field galaxy redshift survey.
- [Sloan Digital Sky Survey](../entities/sdss.md) — Wide-field imaging and spectroscopic galaxy survey.
- **Hubble Volume Simulations** (`entities/hubble-volume`, candidate) — Large-volume dark matter $N$-body simulations.
- **GIF Simulations** (`entities/gif`, candidate) — Semi-analytic galaxy formation $N$-body simulation suite.

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Central subject of the review, modeling non-linear clustering via virialized dark matter halos.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Core ingredient specifying the number density of halos as a function of mass.
- [NFW Profile](../concepts/nfw-profile.md) — Internal radial density profile of dark matter within virialized halos.
- [Galaxy Bias](../concepts/galaxy-bias.md) — Modeling how different galaxy populations trace the underlying dark matter distribution.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing probe of the large-scale dark matter density field.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal and kinematic SZ secondary CMB anisotropies from cluster pressure and momentum fields.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Computing full covariance matrices for large-scale structure observables such as angular galaxy correlation functions.
- [Dark Energy](../concepts/dark-energy.md) — Cosmological constant $\Omega_\Lambda$ entering the expansion history, linear growth factor, and ISW effect.
- [CMB Lensing](../concepts/cmb-lensing.md) — Weak gravitational lensing of small-scale CMB temperature fluctuations.

## Limitations & Caveats
- Standard halo-model calculations assume spherical dark matter halos and ignore internal halo substructure, which limits the accuracy of individual higher-order correlation configurations to roughly the $20\%$ level.[^raw]
- The review restricts its scope to statistical clustering measures (two-point and higher-order correlations) and omits halo number-count cosmology and high-redshift reionization applications.[^raw]
- In the non-linear ISW (Rees-Sciama) calculation, the cross-correlation between density and density time-derivative fields ($P_{\delta\dot{\delta}} \sim \sqrt{P_{\delta\delta} P_{\dot{\delta}\dot{\delta}}}$) is an approximation that is exact on mildly linear scales and requires mass-independent halo peculiar velocities in the deeply non-linear regime.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Cooray, Asantha (2002). "Halo models of large scale structure." 2002PhR...372....1C.
