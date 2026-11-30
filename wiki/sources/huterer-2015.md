---
type: Source
title: "Growth of cosmic structure: Probing dark energy beyond expansion"
description: "Snowmass-2013 review of how cosmic structure growth probes (RSD, weak lensing, and cluster counts) complement expansion-history measurements to distinguish dark energy from modified gravity."
tags: ["cosmology", "dark-energy", "modified-gravity"]
aliases: ["2015APh....63...23H", "1309.5385"]
bibcode: "2015APh....63...23H"
arxiv: "1309.5385"
doi: "10.1016/j.astropartphys.2014.07.004"
year: 2015
first_author: "Huterer, Dragan"
journal: "APh"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015APh....63...23H"
sources:
  - id: "raw"
    resource: "../../raw/2015APh....63...23H"
    title: "Growth of cosmic structure: Probing dark energy beyond expansion"
    author: "human:huterer"
    last_modified: "2015-01-01T00:00:00Z"
---

# Huterer (2015): Growth of cosmic structure: Probing dark energy beyond expansion

## Summary

This Snowmass-2013 review synthesizes how observations of the growth of cosmic structure complement geometric distance-redshift measurements to uncover the physical mechanism behind cosmic acceleration.[^raw] While a smooth dark energy component parameterized by an equation of state $w(t)$ enforces a strict consistency relation between the expansion history $H(t)$ and linear perturbation growth $\delta(t)$ under General Relativity (GR), modified-gravity theories can mimic a $\Lambda$CDM expansion history while altering the Poisson equation, the growth rate, and the relationship between relativistic and non-relativistic gravitational potentials.[^raw]

The paper outlines the theoretical formalism of linear structure growth, the role of screening mechanisms (chameleon, Vainshtein, and symmetron) in reconciling large-scale modifications of gravity with Solar System and early-Universe constraints, and the primary cosmological probes of growth: galaxy clustering and redshift-space distortions (RSD), galaxy cluster number counts, and weak gravitational lensing.[^raw] It also emphasizes the complementary roles of wide-field imaging surveys, spectroscopic surveys (including photometric-redshift calibration), N-body and hydrodynamical simulations, and end-to-end synthetic sky and instrument simulators in controlling systematic errors for next-generation experiments.[^raw]

## Key Claims & Measurements

- Upcoming wide-field imaging and spectroscopic surveys—including [DES](../entities/des.md), [BOSS / eBOSS](../entities/boss.md), [DESI](../entities/desi.md), PFS, [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), and [WFIRST](../entities/wfirst.md)—will map more than a $1000\text{ cubic-billion-light-year}$ volume and measure the cosmic structure growth rate to $1\%$ precision over $0 < z < 2$ (the last $3/4$ of the age of the Universe).[^raw]
- Growth-of-structure probes span three orders of magnitude in length scale and one order of magnitude in scale factor, extending Solar System tests of General Relativity by ten orders of magnitude in length scale to $\mathrm{Mpc}$ scales and above.[^raw]
- Quasi-linear structure growth corresponds roughly to scales of $10\text{--}50\text{ Mpc}$, whereas strongly non-linear growth occurs at scales below $\sim 10\text{ Mpc}$, with baryonic departures from dark matter becoming significant below a few $\mathrm{Mpc}$.[^raw]
- In the $f(R)$ modified-gravity model ($c = 3$) evaluated for [DESI](../entities/desi.md)-like specifications, the expansion history mimics $\Lambda$CDM ($w$ within $1\%$ of $-1$), yet scale-dependent growth in $f(a)$ at $k = 0.02\,h\,\mathrm{Mpc}^{-1}$ and $k = 0.1\,h\,\mathrm{Mpc}^{-1}$ can be cleanly distinguished from $\Lambda$CDM.[^raw]
- Independent dark-matter N-body codes agree at the percent level on both the large-scale matter power spectrum and the virial velocity dispersion–mass scaling of dark matter halos.[^raw]
- [SDSS](../entities/sdss.md) achieved better than $2\%$ global photometric calibration after developing a focal-plane PSF model (three years after first light) and a global photometric solution (five years after first light), whereas [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) requires photometric, astrometric, and shape characterization accuracy $2\times$ to $100\times$ tighter than current surveys.[^raw]

## Key Equations & Formalism

- **Linear perturbation growth equation** (valid in GR on sub-horizon scales with $|\delta| \ll 1$):
  $$\ddot\delta + 2H\dot\delta - 4\pi G\rho_M \delta = 0$$
  where $\delta = \delta\rho_M/\rho_M$ is the matter density contrast, $H$ is the Hubble parameter, $\rho_M$ is the mean matter energy density, and dots denote derivatives with respect to cosmic time $t$.[^raw]

- **Linear growth function**:
  $$\delta(a) = D(a)\delta(a=1)$$
  where $a$ is the cosmic scale factor ($1 + z = 1/a$, normalized to $a = 1$ today) and $D(a)$ encodes the time evolution of linear density fluctuations.[^raw]

- **Variance of linear mass fluctuations**:
  $$\sigma^2_R(a) = \int_0^\infty \frac{k^3 P_{\rm linear}(k, a)}{2\pi^2}\, W^2(kR)\, d\ln k$$
  where $P_{\rm linear}(k, a)$ is the linear matter power spectrum, $W(x) = 3j_1(x)/x$ is the Fourier transform of the spherical top-hat window of radius $R$, and $\sigma_8 \equiv \sigma_{8\,h^{-1}{\rm Mpc}}(a=1)$ with $\sigma_8(a) = \sigma_8 D(a)$.[^raw]

- **Logarithmic growth rate** (probed by redshift-space distortions alongside $\sigma_8(a)$):
  $$f(a) \equiv \frac{d\ln D}{d\ln a}$$
  which becomes scale-dependent ($k$-dependent) in modified-gravity models such as $f(R)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta$ | Matter density contrast ($\delta\rho_M/\rho_M$) | dimensionless |
| $H$ | Hubble parameter | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\rho_M$ | Mean matter energy density | $\mathrm{M_\odot\,Mpc^{-3}}$ |
| $a$ | Cosmic scale factor ($a=1$ today) | dimensionless |
| $z$ | Cosmological redshift ($1+z = 1/a$) | dimensionless |
| $D(a)$ | Linear growth function normalized to $D(1)=1$ | dimensionless |
| $f(a)$ | Logarithmic linear growth rate ($d\ln D / d\ln a$) | dimensionless |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $P(k)$ | Matter power spectrum | $h^{-3}\,\mathrm{Mpc}^{3}$ |
| $\sigma_R(a)$ | RMS linear mass fluctuation amplitude on scale $R$ | dimensionless ($R$ in $h^{-1}\,\mathrm{Mpc}$) |
| $\sigma_8$ | Linear RMS mass fluctuation amplitude at $R = 8\,h^{-1}\,\mathrm{Mpc}$, $a=1$ | dimensionless |
| $w$ | Dark energy equation of state parameter ($p_{\rm DE}/\rho_{\rm DE}$) | dimensionless |

## Data, Mocks & Tools Used

- [DES](../entities/des.md) — wide-field ground imaging survey for growth and distance probes[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — next-generation ground imaging survey with $2\times$–$100\times$ tighter photometric, astrometric, and shape requirements[^raw]
- [DESI](../entities/desi.md) — spectroscopic survey used for projected RSD $f(a)$ error bars[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic clustering surveys, including synthetic-catalog covariance estimation[^raw]
- [SDSS](../entities/sdss.md) — precursor survey illustrating PSF modeling and $<2\%$ global photometric calibration[^raw]
- [Euclid](../entities/euclid.md) and [WFIRST](../entities/wfirst.md) — space-based dark energy imaging and spectroscopic missions[^raw]

## Entities Mentioned

- [DES](../entities/des.md) — ground-based wide-field imaging survey
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — deep wide-field ground-based imaging survey
- [DESI](../entities/desi.md) — wide-field spectroscopic redshift survey
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic galaxy clustering surveys
- [SDSS](../entities/sdss.md) — imaging and spectroscopic survey
- [Euclid](../entities/euclid.md) — space-based dark energy mission
- [WFIRST](../entities/wfirst.md) — space-based dark energy mission

## Concepts Covered

- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w(t)$ and expansion–growth consistency tests under GR
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — spectroscopic measurement of $f(a)$ and $f\sigma_8$ to test $\Lambda$CDM, DGP, and $f(R)$
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak gravitational lensing directly probing dark matter growth
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — galaxy cluster counts as a function of mass and redshift
- [Halo Mass Function](../concepts/halo-mass-function.md) — halo abundance sensitive to modified gravity, screening, and baryons
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — geometric distance-redshift probe complementary to growth
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — radiative cooling, star formation, and AGN feedback on small-scale power spectra and halo profiles
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — color-based redshift estimation calibrated by spectroscopy and sensitive to deblending
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — focal-plane PSF variations, scattered light, quantum efficiency, and detector defects
- [Covariance Estimation](../concepts/covariance-estimation.md) — synthetic galaxy catalogs used for clustering covariance matrices

## Limitations & Caveats

- Baryons do not trace dark matter on strongly non-linear scales ($<$ a few $\mathrm{Mpc}$), and small-scale signatures of modified gravity or dark energy can be degenerate with baryonic feedback processes such as star formation and AGN feedback.[^raw]
- Hydrodynamical simulations yield smaller halo volumes than dark-matter-only N-body runs, leaving predictions limited by sample variance and largely unexplored for modified-gravity and non-standard dark energy models.[^raw]
- Simple catalog-level transfer functions for synthetic skies may be inadequate for next-generation surveys, necessitating end-to-end photon-to-detector instrument simulations.[^raw]
- Testing GR on cosmological scales requires modeling non-linear screening mechanisms (chameleon, Vainshtein, symmetron) that suppress fifth forces in high-density environments.[^raw]

## Key Figures

- `Da_with_Virgo_sim.pdf` — Linear growth function $D(a)$ and Virgo consortium N-body simulation snapshots comparing $\Lambda$CDM and Einstein–de Sitter (EdS) structure growth.[^raw]
- `growth_killer.pdf` — Projected [DESI](../entities/desi.md)-like constraints on $f(a) \equiv d\ln D/d\ln a$ versus redshift comparing $\Lambda$CDM, DGP, and $f(R)$ ($k = 0.02, 0.1\,h\,\mathrm{Mpc}^{-1}$) models.[^raw]
- `Pkappa_2bins.pdf`, `TestsVsScale.pdf`, `butterfly_colour.pdf`, `mg_limits.pdf`, `test3.pdf`, `two_plus_three.pdf`, `wl_serr_ground.pdf`, `wl_serr_space.pdf` — additional figures present in the raw directory (from middle sections not included in the provided text excerpt).[^raw]

[^raw]: Huterer, Dragan (2015). "Growth of cosmic structure: Probing dark energy beyond expansion." 2015APh....63...23H.
