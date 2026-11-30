---
type: Source
title: "Growth of cosmic structure"
description: "Comprehensive review of the theoretical foundations, observational probes, and modified-gravity consistency tests of the temporal growth of cosmic structure."
tags: ["cosmology", "large-scale-structure", "dark-energy"]
aliases: ["2023A&ARv..31....2H", "2212.05003"]
bibcode: "2023A&ARv..31....2H"
arxiv: "2212.05003"
doi: "10.48550/arXiv.2212.05003"
year: 2023
first_author: "Huterer, Dragan"
journal: "A&ARv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023A&ARv..31....2H"
sources:
  - id: "raw"
    resource: "../../raw/2023A&ARv..31....2H"
    title: "Growth of cosmic structure"
    author: "human:huterer"
    last_modified: "2023-01-01T00:00:00Z"
---

# Huterer (2023): Growth of cosmic structure

## Summary
This review provides a pedagogical yet quantitative overview of the temporal growth of large-scale cosmic structure, bridging linear perturbation theory and modern cosmological observations.[^raw] Starting from inflation-seeded density perturbations ($\delta \simeq 10^{-5}$), it derives the linear growth equation in Fourier space under the assumptions of general relativity, adiabatic initial conditions, sub-horizon scales, scales above the Jeans length, and linear perturbations ($\lvert\delta\rvert \ll 1$).[^raw] The paper solves this equation in single-component universes (radiation-, matter-, and $\Lambda$-dominated) and introduces the dimensionless linear growth function $D(a)$ and growth suppression factor $g(a)$ to quantify how late-time dark energy suppresses structure formation relative to an Einstein-de Sitter universe.[^raw]

On the observational and phenomenological side, the review surveys how mature cosmological probes—galaxy clustering, weak gravitational lensing (cosmic shear), galaxy cluster abundance, peculiar velocities ($f\sigma_8$), and cosmic microwave background (CMB) lensing—constrain the growth of structure through $f\sigma_8(z)$ and the mass fluctuation amplitude $S_8$.[^raw] It then synthesizes statistical tests of $\Lambda$CDM and general relativity, including the growth index $\gamma$, the geometry-growth parameter split ($\Omega_{\rm M}^{\rm geom}$ vs. $\Omega_{\rm M}^{\rm grow}$ and $w^{\rm geom}$ vs. $w^{\rm grow}$), model-prediction falsification across early- and late-universe probes, and modified-gravity potential parameterizations $(\mu, \Sigma)$.[^raw]

## Key Claims & Measurements
- Primordial density perturbations seeded by inflation begin with amplitude $\delta \simeq 10^{-5}$ (observable in CMB temperature anisotropies) and grow via gravitational instability.[^raw]
- After recombination, the Jeans scale corresponds to a mass of order $10^5\,M_\odot$, well below galaxy-scale and larger structures ($\gtrsim 10^{12}\,M_\odot$).[^raw]
- The scale-independent linear growth ODE holds on scales $0.001\,h\,\mathrm{Mpc}^{-1} \lesssim k \lesssim 0.1\,h\,\mathrm{Mpc}^{-1}$; relativistic corrections appear near the horizon ($k \simeq H_0 \simeq 10^{-3}\,h\,\mathrm{Mpc}^{-1}$), while nonlinearities and baryonic effects affect $k \gtrsim 0.1\,h\,\mathrm{Mpc}^{-1}$ today.[^raw]
- In a flat matter-dominated (Einstein-de Sitter, $\Omega_{\rm M} = 1$) universe, the growing mode scales as $\delta(t) \propto a(t) \propto t^{2/3}$ over roughly $10$ billion years from matter-radiation equality ($\sim 50{,}000$ years after the Big Bang) until the onset of dark energy.[^raw]
- In a fiducial flat $\Lambda$CDM universe with $\Omega_{\rm M} = 1 - \Omega_\Lambda = 0.3$, dark energy suppresses late-time ($z \lesssim 1$) structure growth, yielding a present-day growth suppression factor $g(z=0) \simeq 0.78$ (compared to $g(z) = 1$ in Einstein-de Sitter).[^raw]
- General relativity predicts a growth index $\gamma \simeq 0.55$ and exact equality between geometry and growth parameters ($\Omega_{\rm M}^{\rm geom} = \Omega_{\rm M}^{\rm grow}$, $w^{\rm geom} = w^{\rm grow}$), as well as $\mu(a) = \Sigma(a) = 0$; some current dataset combinations show intriguing departures from the geometry-growth consistency relation and an $S_8$ tension between CMB predictions and cosmic-shear measurements.[^raw]
- Upcoming surveys aim to extend growth measurements to higher redshifts ($z \simeq 2\text{--}5$) to sharpen constraints on dark energy and modified gravity.[^raw]

## Key Equations & Formalism
- Linear growth equation for the matter overdensity $\delta$ (sub-horizon, adiabatic, above the Jeans scale, general relativity):
  $$\ddot{\delta} + 2H\dot{\delta} - 4\pi G\rho_{\rm M}\delta = 0$$
  where $H \equiv \dot{a}/a$ is the Hubble parameter and $\rho_{\rm M}$ is the mean matter density.[^raw]
- Dimensionless growth suppression equation for $g(a)$, where $D(a) \equiv \delta(a)/\delta(1) \equiv a g(a)/g(1)$:
  $$2\frac{d^2 g}{d\ln a^2} + \left[5 - 3w(a)\Omega_{\rm DE}(a)\right]\frac{dg}{d\ln a} + 3\left[1 - w(a)\right]\Omega_{\rm DE}(a)g = 0$$
  where $w(a)$ is the dark-energy equation of state and $\Omega_{\rm DE}(a)$ is the dark-energy density parameter.[^raw]
- Linear matter power spectrum scaling with the growth function:
  $$P(k, a) \propto D(a)^2 \propto [a g(a)]^2$$
  showing how clustering amplitude evolves with cosmic time in linear theory.[^raw]
- Modified-gravity parameterization of the scalar potentials $\Psi$ and $\Phi$ in conformal Newtonian gauge:
  $$k^2 \Psi = -4\pi G a^2 \left(1 + \mu(a)\right)\rho\delta, \qquad k^2(\Psi + \Phi) = -8\pi G a^2 \left(1 + \Sigma(a)\right)\rho\delta$$
  where $\mu(a)$ modifies matter clustering and $\Sigma(a)$ modifies gravitational lensing of massless particles ($\mu = \Sigma = 0$ in general relativity).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta(\mathbf{x}, t)$ | Matter density perturbation $\delta\rho / \bar{\rho}$ | dimensionless |
| $a$ | Cosmic scale factor $1/(1+z)$ | dimensionless ($a_0 = 1$) |
| $H$ | Hubble parameter $\dot{a}/a$ | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $D(a)$ | Linear growth function $\delta(a)/\delta(1)$ | dimensionless ($D(1) = 1$) |
| $g(a)$ | Growth suppression factor relative to Einstein-de Sitter | dimensionless ($g_{\rm EdS} = 1$) |
| $P(k, a)$ | Linear matter power spectrum | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $\Omega_{\rm M}$ | Matter density parameter relative to critical | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters | dimensionless |
| $f\sigma_8$ | Product of linear growth rate $f$ and $\sigma_8$ | dimensionless |
| $S_8$ | Mass fluctuation amplitude parameter | dimensionless |
| $\gamma$ | Growth index ($\simeq 0.55$ in GR) | dimensionless |
| $\mu(a), \Sigma(a)$ | Modified-gravity Poisson and lensing functions | dimensionless ($0$ in GR) |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — Cited for cosmic shear, galaxy clustering, and $(\mu, \Sigma)$ modified-gravity constraints (e.g., DES Y3).[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Cited for weak-lensing $S_8$ and scale-cut analyses removing strongly baryon-affected scales.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Cited for weak-lensing cosmic-shear measurements with baryon scale cuts.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Cited for CMB anisotropy predictions of $S_8$ and $(\mu, \Sigma)$ constraints.[^raw]
- [Euclid Mission](../entities/euclid.md) — Cited for nonlinear matter power spectrum modeling in $(w_0, w_a)$ cosmologies.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Weak-lensing and modified-gravity survey reference.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Cosmic-shear survey reference.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Cosmic-shear survey reference.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference for $S_8$ prediction and modified-gravity tests.[^raw]
- [Euclid Mission](../entities/euclid.md) — Reference for dark-energy nonlinear power spectrum modeling.[^raw]

## Concepts Covered
- [Dark Energy](../concepts/dark-energy.md) — Suppression of late-time linear structure growth by cosmic acceleration.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameterization via $(w_0, w_a)$ and geometry-growth split $(w^{\rm geom}, w^{\rm grow})$.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Line-of-sight weak-lensing probe of structure growth and $\Sigma(a)$.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Discrepancy between Planck CMB $\Lambda$CDM predictions of $S_8$ and lower late-time cosmic-shear measurements.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Abundance of galaxy clusters as a probe of structure growth.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing of CMB photons probing matter clustering.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Peculiar-velocity and $f\sigma_8(z)$ probe of growth.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale clustering modifications requiring scale cuts in weak-lensing surveys.[^raw]

## Limitations & Caveats
- The standard linear growth equation assumes general relativity, adiabatic initial conditions, sub-horizon scales ($k \gg H_0$), scales above the Jeans length ($k \ll k_{\rm Jeans}$), and linear perturbations ($\delta \ll 1$), all of which break down in specific physical regimes.[^raw]
- Scale-dependent growth arises in modified-gravity theories and in models with massive neutrinos, invalidating the simple $k$-independent $D(a)$ description.[^raw]
- Quasi-linear and nonlinear scales ($k \gtrsim 0.1\,h\,\mathrm{Mpc}^{-1}$) are affected by both gravitational nonlinearities and baryonic physics on megaparsec and smaller scales, forcing surveys such as KiDS, DES, and HSC to discard strongly baryon-contaminated scales.[^raw]
- Constraints on $S_8$ and $f\sigma_8(z)$ are model-dependent, and the implementation of a geometry-growth split can carry theoretical ambiguities in separating geometry from growth terms.[^raw]

## Key Figures
- `Dz_gz.pdf` — Linear growth function $D(z)$ and growth suppression factor $g(z)$ versus redshift $z$ in flat $\Lambda$CDM ($\Omega_{\rm M} = 0.3$) compared to Einstein-de Sitter ($\Omega_{\rm M} = 1$).[^raw]
- `LCDMsplit_om.pdf` — Marginalized constraints on $\Omega_{\rm M}^{\rm geom}$ versus $\Omega_{\rm M}^{\rm grow}$ in the split $w$CDM model from individual and combined probes, showing the $\Omega_{\rm M}^{\rm geom} = \Omega_{\rm M}^{\rm grow}$ consistency line.[^raw]
- `S8.pdf` — Compilation of $S_8$ measurements from late-time probes compared against the Planck CMB $\Lambda$CDM prediction band.[^raw]
- `DES_Y3_Secco_xipm_maglimbf_noias.pdf` — Cosmic-shear two-point correlation function illustration from DES Y3.[^raw]
- `RSD.pdf` — Redshift-space distortion illustration for probing $f\sigma_8$.[^raw]
- `fs8.pdf` — Compilation of $f\sigma_8(z)$ measurements as a function of redshift.[^raw]
- `massfun.pdf` — Halo mass function illustration for cluster abundance sensitivity to growth.[^raw]
- `number_clusters.pdf` — Galaxy cluster abundance versus redshift illustration.[^raw]
- `realy3dat.sig8z-base_bands_alldat.pdf` — Redshift-dependent $\sigma_8(z)$ constraints across datasets.[^raw]

[^raw]: Huterer, Dragan (2023). "Growth of cosmic structure." 2023A&ARv..31....2H.
