---
type: Source
title: "COLOSSUS: A Python Toolkit for Cosmology, Large-scale Structure, and Dark Matter Halos"
description: "Introduces COLOSSUS, a pure-Python toolkit for cosmology, large-scale structure statistics, and dark matter halo properties powered by cached interpolation tables and over 40 literature fitting functions."
tags: ["cosmology", "large-scale-structure", "dark-matter-halos"]
aliases: ["2018ApJS..239...35D", "1712.04512"]
bibcode: "2018ApJS..239...35D"
arxiv: "1712.04512"
doi: "10.48550/arXiv.1712.04512"
year: 2018
first_author: "Diemer, Benedikt"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJS..239...35D"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJS..239...35D"
    title: "COLOSSUS: A Python Toolkit for Cosmology, Large-scale Structure, and Dark Matter Halos"
    author: "human:diemer"
    last_modified: "2018-01-01T00:00:00Z"
---

# Diemer (2018): COLOSSUS: A Python Toolkit for Cosmology, Large-scale Structure, and Dark Matter Halos

## Summary
This paper introduces [COLOSSUS](../entities/colossus.md) (COsmology, haLO, and large-Scale StrUcture toolS; version 1.2.4), a public, open-source, pure-Python package designed for fast, standardized calculations in cosmology, large-scale structure (LSS), and dark matter halo modeling.[^raw] Relying only on `numpy` and `scipy`, the toolkit provides an array-compatible interface with consistent physical units and approximately 90 unit tests, while accelerating slow numerical integrals through cubic-spline lookup tables cached on disk via an MD5 hash of the active cosmological parameters.[^raw]

The package is organized into three core modules: a cosmology module implementing Friedman–Lemaître–Robertson–Walker (FLRW) backgrounds (including curvature, relativistic species, and flexible dark energy equations of state) alongside linear matter power spectra, variance, and correlation functions; an LSS module covering Gaussian random field peak properties, halo bias, and the halo mass function; and a halo module handling spherical overdensity mass/radius conversions, density profiles (such as NFW and DK14 with 2-halo or power-law outer terms), concentration–mass relations, and the splashback radius.[^raw] Across these modules, [COLOSSUS](../entities/colossus.md) implements more than 40 fitting functions from the literature and documents the numerical and interpolation accuracy of each core routine.[^raw]

## Key Claims & Measurements
- **Package scope and performance:** [COLOSSUS](../entities/colossus.md) v1.2.4 implements $> 40$ literature fitting functions, includes $\sim 90$ unit tests, and builds all cosmological interpolation tables in $\approx 1.7\,{\rm s}$ on a 2015 MacBook Pro (Python 3.5), or $\approx 0.15\,{\rm s}$ when excluding the correlation function.[^raw]
- **Cosmology module ranges:** Core background and growth functions are tested over $-0.995 < z < 200$ (with angular diameter and luminosity distances defined over $0 < z < 200$), while the linear power spectrum is evaluable over $10^{-20} < k < 10^{20}\,h\,{\rm Mpc}^{-1}$, variance over $10^{-12} < R < 10^3\,{\rm Mpc}/h$, and correlation function over $10^{-3} < R < 5 \times 10^2\,{\rm Mpc}/h$.[^raw]
- **Background & distance accuracy:** $E(z)$ is computed to machine precision without interpolation; cosmic age and cosmological distances achieve $10^{-8}$ integration accuracy with maximum interpolation errors of $6 \times 10^{-5}$ (age), $9 \times 10^{-5}$ (angular diameter distance), and $6 \times 10^{-4}$ (luminosity distance).[^raw]
- **Growth, power spectrum, variance, and correlation accuracy:** The linear growth factor reaches $10^{-6}$ integration accuracy at low $z$ ($2 \times 10^{-4}$ interpolation error); the Eisenstein & Hu (1998) linear power spectrum reproduces [CAMB](../entities/camb.md) to better than $5\%$ ($3 \times 10^{-4}$ interpolation error); the variance $\sigma(R)$ matches numerical integration to better than $2\%$ ($3 \times 10^{-3}$ integration, $5 \times 10^{-3}$ interpolation); and the correlation function $\xi(R)$ has $10^{-5}$ integration and $10^{-2}$ interpolation accuracy.[^raw]
- **Default relativistic species:** Using $T_{\rm CMB,0} = 2.7255\,{\rm K}$ and $N_{\rm eff} = 3.046$, the `planck15` cosmology yields $\Omega_{\gamma,0} \approx 5.4 \times 10^{-5}$ and $\Omega_{\nu,0} \approx 0.69\,\Omega_{\gamma,0} \approx 3.7 \times 10^{-5}$.[^raw]
- **DK14 outer-steepening parameters:** For the DK14 halo density profile, Diemer & Kravtsov (2014) recommend $(\beta, \gamma) = (4, 8)$ or $(6, 4)$ depending on halo sample selection.[^raw]

## Key Equations & Formalism
- **Normalized Hubble parameter** in an FLRW cosmology with matter, curvature, relativistic species, and evolving dark energy:
  $$E(a) = \sqrt{\Omega_{\rm m,0} a^{-3} + \Omega_{\rm k,0} a^{-2} + \Omega_{\rm rel,0} a^{-4} + f(z) \Omega_{\rm de,0}}$$
  where $a = (1+z)^{-1}$ is the scale factor, $\Omega_{\rm m,0}$, $\Omega_{\rm k,0}$, $\Omega_{\rm rel,0}$, and $\Omega_{\rm de,0}$ are the present-day density parameters, and $f(z) = \exp\left(3 \int_0^{\ln(1+z)} [1 + w(z')] d\ln(1+z')\right)$ encodes dark energy evolution.[^raw]
- **Chevallier–Polarski–Linder dark energy equation of state:**
  $$w(z) = w_0 + w_{\rm a} \frac{z}{z + 1}$$
  where $w_0$ is the present-day equation-of-state parameter and $w_{\rm a}$ parameterizes its redshift evolution.[^raw]
- **NFW inner density profile:**
  $$\rho_{\rm NFW}(r) = \frac{\rho_{\rm s}}{\left( \frac{r}{r_{\rm s}} \right)\left( 1 + \frac{r}{r_{\rm s}} \right)^2}$$
  where $\rho_{\rm s}$ and $r_{\rm s}$ are the characteristic scale density and scale radius.[^raw]
- **DK14 density profile** combining an inner Einasto profile with an outer steepening term around the splashback radius:
  $$\rho_{\rm DK14}(r) = \rho_{\rm Einasto} \times \left[ 1 + \left( \frac{r}{r_{\rm t}}\right)^\beta \right]^{-\frac{\gamma}{\beta}}$$
  where $r_{\rm t}$ is the turnover radius, $\beta$ controls the sharpness of the transition, and $\gamma$ sets the limiting outer slope.[^raw]
- **Halo concentration and mass accretion rate:**
  $$c_{\Delta} \equiv \frac{R_{\Delta}}{r_{\rm s}}, \qquad \Gamma \equiv \frac{\Delta \ln(M)}{\Delta \ln(a)}$$
  where $R_{\Delta}$ is a spherical overdensity radius and $\Gamma$ measures halo mass growth over a dynamical-time interval.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $E(a), E(z)$ | Normalized Hubble parameter $H(z)/H_0$ | dimensionless |
| $h$ | Dimensionless Hubble constant $H_0 / (100\,{\rm km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $\Omega_{\rm m,0}, \Omega_{\rm b,0}, \Omega_{\rm de,0}, \Omega_{\rm k,0}$ | Present-day matter, baryon, dark energy, and curvature density parameters | dimensionless |
| $\Omega_{\gamma,0}, \Omega_{\nu,0}, \Omega_{\rm rel,0}$ | Present-day photon, neutrino, and total relativistic density parameters | dimensionless |
| $w_0, w_{\rm a}$ | Dark energy equation-of-state parameters | dimensionless |
| $\sigma_8$ | Linear matter density fluctuation amplitude on $8\,{\rm Mpc}/h$ scales | dimensionless |
| $n_{\rm s}$ | Primordial scalar power spectrum spectral index | dimensionless |
| $k$ | Comoving wavenumber | $h\,{\rm Mpc}^{-1}$ |
| $\xi(r, z)$ | Linear matter–matter correlation function | dimensionless |
| $\rho_{\rm s}, r_{\rm s}$ | Characteristic scale density and scale radius of halo profiles | mass density / ${\rm Mpc}\,h^{-1}$ |
| $c_{\Delta}$ | Halo concentration $R_{\Delta}/r_{\rm s}$ | dimensionless |
| $R_{\rm sp}$ | Splashback radius (dynamical halo boundary) | ${\rm Mpc}/h$ |
| $\Gamma$ | Finite-interval halo mass accretion rate $\Delta \ln(M)/\Delta \ln(a)$ | dimensionless |
| $b(\nu)$ | Halo bias as a function of peak height $\nu$ | dimensionless |

## Data, Mocks & Tools Used
- [COLOSSUS](../entities/colossus.md) — Python toolkit introduced and benchmarked in this work.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used as the numerical reference for the linear matter power spectrum in `ps_sigma_xi.pdf`.[^raw]
- [Planck](../entities/planck.md) — Provides `planck18`, `planck15`, and `planck13` pre-set cosmologies.[^raw]
- [WMAP](../entities/wmap.md) — Provides `WMAP9`, `WMAP7`, `WMAP5`, `WMAP3`, and `WMAP1` pre-set cosmologies.[^raw]
- [Illustris](../entities/illustris.md) — Provides the `illustris` pre-set simulation cosmology.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Simulation suite whose cosmology matches the `planck15` preset.[^raw]
- [Millennium](../entities/millennium.md) — Provides the `millennium` pre-set simulation cosmology.[^raw]

## Entities Mentioned
- [COLOSSUS](../entities/colossus.md) — Subject of the paper; pure-Python cosmology, LSS, and halo toolkit.[^raw]
- [CAMB](../entities/camb.md) — Reference numerical power spectrum code compared against Eisenstein & Hu (1998).[^raw]
- [Planck](../entities/planck.md) — Source of pre-set flat $\Lambda$CDM cosmological parameter sets (`planck13`, `planck15`, `planck18`).[^raw]
- [WMAP](../entities/wmap.md) — Source of pre-set flat $\Lambda$CDM cosmological parameter sets (`WMAP1` through `WMAP9`).[^raw]
- [Illustris](../entities/illustris.md) — Simulation cosmology preset included in Table 1.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Simulation suite sharing the `planck15` cosmology.[^raw]
- [Millennium](../entities/millennium.md) — Simulation cosmology preset included in Table 1.[^raw]

## Concepts Covered
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Supports $\Lambda$CDM, $w$CDM, CPL $w(z) = w_0 + w_{\rm a} z/(1+z)$, and arbitrary user functions.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Discussed in the context of the Eisenstein & Hu (1998) vs. zero-baryon power spectrum comparison.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Implemented in the LSS module alongside peak height and halo bias.[^raw]
- [Halo Model](../concepts/halo-model.md) — Outer halo density profiles combine inner profiles with the mean density, linear 2-halo term $\rho_{\rm 2h} = \rho_{\rm m}\xi b(\nu)$, or power-law infall.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Implemented as a core inner halo density profile and used for concentration–mass conversions.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Implemented in the halo module for semi-analytical and simulation-calibrated models of $R_{\rm sp}/R_{200\mathrm{m}}$ as a function of $\Gamma$ and $z$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Supports MCMC fitting (Goodman & Weare 2010) of halo density, enclosed mass, and surface density profiles with covariances.[^raw]

## Limitations & Caveats
- Accuracy is occasionally traded for speed: the default Eisenstein & Hu (1998) linear power spectrum neglects baryonic pressure, causing excessive power at $k \gtrsim 100\,h\,{\rm Mpc}^{-1}$ and up to $\sim 5\%$ errors elsewhere relative to [CAMB](../entities/camb.md).[^raw]
- Higher-order derivatives evaluated from cubic-spline interpolation tables are not guaranteed to be accurate and are susceptible to spline ringing.[^raw]
- Neutrino mass is fixed in the cosmology module, and the high-redshift linear growth factor relies on the Gnedin et al. (2011) fitting formula without a quantified error bound.[^raw]
- Automatic conversion between concentration definitions ($c_{200\mathrm{m}}$, $c_{200\mathrm{c}}$, $c_{\rm vir}$) assumes NFW or DK14 profiles, introducing slight inaccuracies because real halos deviate from idealized forms; simulation-specific fitting and binning effects are not modeled.[^raw]
- Model comparisons for $R_{\rm sp}$ are complicated by differing definitions of the mass accretion rate ($s$ vs. $\Gamma$) and varying time intervals across calibrations.[^raw]
- Functions evaluated outside the tested redshift range ($-0.995 < z < 200$) are unverified.[^raw]

## Key Figures
- `ps_sigma_xi.pdf` — Linear matter power spectrum, variance $\sigma(R)$, and correlation function $\xi(R)$ at $z = 0$ in `planck15`, comparing [CAMB](../entities/camb.md) against the Eisenstein & Hu (1998) and zero-baryon approximations and showing interpolation errors.[^raw]
- `concentration.pdf` — Halo concentration $c$ at $z = 0$ in the `bolshoi` (`WMAP7`) cosmology across the concentration–mass models implemented in [COLOSSUS](../entities/colossus.md).[^raw]
- `rsp_models.pdf` — Splashback radius predictions as a function of mass accretion rate for a $M_{200\mathrm{m}} = 10^{14}\,M_\odot/h$ halo at $z = 0$ in the `bolshoi` (`WMAP7`) cosmology.[^raw]
- `bias_models.pdf` — Comparison of halo bias models implemented in the LSS module.[^raw]
- `halo_profiles_inner.pdf` — Comparison of inner halo density profile parameterizations and their logarithmic slopes.[^raw]
- `halo_profiles_outer.pdf` — Comparison of outer halo density profile contributions (mean density, 2-halo term, and power-law infall).[^raw]
- `mass_function_200m.pdf` — Comparison of $M_{200\mathrm{m}}$ halo mass function models implemented in [COLOSSUS](../entities/colossus.md).[^raw]
- `mass_function_fof.pdf` — Comparison of friends-of-friends (FoF) halo mass function models implemented in [COLOSSUS](../entities/colossus.md).[^raw]

[^raw]: Diemer, Benedikt (2018). "COLOSSUS: A Python Toolkit for Cosmology, Large-scale Structure, and Dark Matter Halos." 2018ApJS..239...35D.
