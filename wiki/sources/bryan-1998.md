---
type: Source
title: "Statistical Properties of X-Ray Clusters: Analytic and Numerical Comparisons"
description: "Compares Eulerian hydrodynamic simulations in CDM, CHDM, and OCDM cosmologies against analytic virial scaling relations and Press-Schechter mass, temperature, and resolution-corrected X-ray luminosity functions."
tags: ["cluster-cosmology", "x-ray-clusters", "hydrodynamic-simulations", "scaling-relations"]
aliases: ["1998ApJ...495...80B", "astro-ph/9710107"]
bibcode: "1998ApJ...495...80B"
arxiv: "astro-ph/9710107"
doi: "10.48550/arXiv.astro-ph/9710107"
year: 1998
first_author: "Bryan, Greg L."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1998ApJ...495...80B"
sources:
  - id: "raw"
    resource: "../../raw/1998ApJ...495...80B"
    title: "Statistical Properties of X-Ray Clusters: Analytic and Numerical Comparisons"
    author: "human:bryan"
    last_modified: "1998-01-01T00:00:00Z"
---

# Bryan (1998): Statistical Properties of X-Ray Clusters: Analytic and Numerical Comparisons

## Summary

Bryan & Norman (1998) compare Eulerian hydrodynamic simulations of galaxy cluster formation against analytic virial scaling relations and Press-Schechter distribution functions across multiple cosmological models (`CDM270`, `CHDM512`, `OCDM270`, and `CHDM256`) and redshifts ($z = 0, 0.3/0.5, 1$).[^raw] Using a piecewise parabolic method (PPM) for adiabatic gas dynamics coupled to a particle-mesh (PM) FFT gravity solver and a spherical overdensity cluster finder, they test the scaling relations among virial mass $M$, one-dimensional dark matter velocity dispersion $\sigma$, gas temperature $T$, and X-ray luminosity $L_{bol}$.[^raw]

They find that the analytic virial scaling relations accurately describe the slope and redshift evolution of the $M$-$\sigma$ and $M$-$T$ relations for well-resolved clusters, with normalizations $f_T \approx 0.8$ and $f_\sigma \sim 0.85\text{--}0.9$ relative to the isothermal sphere prediction.[^raw] While raw X-ray luminosities in fixed-grid Eulerian simulations are suppressed by finite spatial resolution $\Delta x$, modeling this smoothing with a Gaussian-filtered [NFW Profile](../concepts/nfw-profile.md) reproduces the empirical resolution scaling $L_{tot} \propto \Delta x^{-\alpha}$ ($\alpha = 1.17$) and brings the analytic $L'_{bol}$ relation and luminosity functions into agreement with the simulations.[^raw]

The authors also parameterize bandpass and metallicity line-emission effects ($Z/Z_\odot = 0.3$) using a Raymond-Smith plasma code, examine spherically averaged radial profiles of $T(r)$ and $\sigma(r)$, and calibrate Press-Schechter temperature distribution functions against observations.[^raw] Comparing the predicted temperature functions to observed X-ray cluster counts shows that the `CDM270` model ($\sigma_8 = 1.05$) overpredicts cluster abundance, whereas `CHDM512` and `OCDM270`/`OCDM256` are marginally consistent with observations.[^raw]

## Key Claims & Measurements

- Four Eulerian hydrodynamic + PM simulations are analyzed: `CDM270` ($\Omega_{\rm cold}=0.94, \Omega_{\rm baryon}=0.06, h=0.5, \sigma_8=1.05, 270^3\text{ cells}, 85\,h^{-1}\text{ Mpc}$), `CHDM512` ($\Omega_{\rm cold}=0.725, \Omega_{\rm hot}=0.2, \Omega_{\rm baryon}=0.075, h=0.5, m_\nu = 2 \times 2.3\text{ eV}, \sigma_8=0.7, 512^3\text{ cells}, 50\,h^{-1}\text{ Mpc}$), `OCDM270` ($\Omega_{\rm cold}=0.34, \Omega_{\rm baryon}=0.06, h=0.65, \sigma_8=0.75, 256^3\text{ cells}, 85\,h^{-1}\text{ Mpc}$), and `CHDM256` ($\Omega_{\rm cold}=0.6, \Omega_{\rm hot}=0.3, \Omega_{\rm baryon}=0.1, h=0.5, m_\nu=7.0\text{ eV}, \sigma_8=0.67, 256^3\text{ cells}, 85\,h^{-1}\text{ Mpc}$).[^raw]
- Spherical collapse virial overdensity $\Delta_c$ is fitted to $1\%$ accuracy over $\Omega(z) = 0.1\text{--}1$ (with $x = \Omega(z) - 1$) as $\Delta_c = 18\pi^2 + 82x - 39x^2$ for flat ($\Omega_R = 0$) models and $\Delta_c = 18\pi^2 + 60x - 32x^2$ for open ($\Omega_\Lambda = 0$) models.[^raw]
- Simulated clusters follow the virial $M$-$\sigma$ and $M$-$T$ scaling slopes and redshift evolution for massive, well-resolved halos ($\sigma > 600\text{ km/s}$), with normalization factors $f_T \approx 0.8$ and $f_\sigma \sim 0.85\text{--}0.9$, related to the velocity-to-gas temperature ratio via $\beta = f_\sigma^2 / f_T$.[^raw]
- Finite Eulerian grid resolution $\Delta x$ suppresses central gas density and bolometric X-ray luminosity as $L_{tot} \propto \Delta r^{-\alpha}$ with $\alpha = 1.17$ (consistent with Gaussian smoothing of an NFW profile with $c = 5$); incorporating this factor yields an analytic $L'_{bol}$ relation consistent with the simulations.[^raw]
- Metal line emission ($Z/Z_\odot = 0.3$) has negligible impact on X-ray emissivity for $kT > 2\text{ keV}$ (and above $\sim 10^{44}\text{ erg/s}$ in the $0.1\text{--}2.4\text{ keV}$ band), while below $2\text{ keV}$ it is approximated by a power-law enhancement with $\gamma = 0.6$ ($0.1\text{--}2.4\text{ keV}$), $0.9$ ($0.5\text{--}2.4\text{ keV}$), $0.0$ ($2\text{--}10\text{ keV}$), and $0.7$ (bolometric).[^raw]
- Spherically averaged profiles of the five most massive clusters at $z = 0$ show slowly declining gas temperatures out to $\sim 0.7\,r_{vir}$ followed by an $r^{-0.5}$ decline to $\sim 2\,r_{vir}$, whereas dark matter velocity dispersion profiles are nearly flat with a slight dip near $r_{vir}$.[^raw]
- Comparing Press-Schechter temperature distribution functions against Henry & Arnaud (1991) observations shows `CDM270` predicts too many clusters, while `CHDM512` and `OCDM256` are marginally in agreement; matching the observed abundance requires renormalizing to $\sigma_8 = 0.55$, $0.63$, and $0.85$ for `CDM270`, `CHDM512`, and `OCDM256`, respectively.[^raw]

## Key Equations & Formalism

- Virial velocity dispersion–mass scaling relation:
  $$\sigma = 476 f_\sigma \left(\frac{M}{10^{15} M_\odot}\right)^{1/3} \left(h^2 \Delta_c E^2\right)^{1/6} \text{ km/s}$$
  where $f_\sigma$ is the simulation-calibrated normalization factor and $E(z) = H(z)/(100\,h\text{ km/s/Mpc})$.[^raw]

- Gas temperature–mass scaling relation (for $\mu = 0.59$ and $\beta = \mu m_p \sigma^2 / kT$):
  $$kT = 1.39 f_T \left(\frac{M}{10^{15} M_\odot}\right)^{2/3} \left(h^2 \Delta_c E^2\right)^{1/3} \text{ keV}$$
  where $f_T$ is the simulation-calibrated temperature normalization factor.[^raw]

- Resolution-corrected bolometric X-ray luminosity–mass relation (normalized at $\Delta x = 100\text{ kpc}$ with $\alpha = 1.17$):
  $$L'_{bol} = 5.8 \times 10^{45} \left(\frac{M}{10^{15} M_\odot}\right)^{\frac{4+\alpha}{3}} \left(h^2 \Delta_c E(z)^2\right)^{\frac{7-2\alpha}{6}} \left(\frac{\Omega_b}{\Omega}\right)^2 \left(\frac{100\text{ kpc}}{\Delta x}\right)^{\alpha} (1+z)^{\alpha} \text{ erg/s}$$
  where $\Delta x$ is the comoving cell size and $\Omega_b/\Omega$ is the mean baryon fraction.[^raw]

- Bandpass and metallicity emissivity correction factor relative to metal-free bolometric emission ($L_{metal} = \epsilon(Z, T, \nu_1, \nu_2) L_{bol}$):
  $$\epsilon(Z, T, \nu_1, \nu_2) = \left[\exp\left(\frac{-h\nu_1}{kT}\right) - \exp\left(\frac{-h\nu_2}{kT}\right)\right] \times \begin{cases} (kT / 2\text{ keV})^{-\gamma \sqrt{Z / (0.3 Z_\odot)}} & kT < 2\text{ keV} \\ 1 & kT > 2\text{ keV} \end{cases}$$
  where $\nu_1, \nu_2$ define the energy bandpass and $\gamma$ parameterizes the bandpass-dependent line-emission boost.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Cluster virial mass within $r_{vir}$ | $M_\odot$ |
| $r_{vir}$ | Virial radius enclosing mean density $\Delta_c \rho_{crit}$ | Mpc |
| $\Delta_c$ | Virial overdensity relative to critical density $\rho_{crit}$ | dimensionless |
| $\sigma$ | One-dimensional dark matter velocity dispersion | $\text{km/s}$ |
| $kT$ | Cluster X-ray gas temperature | keV |
| $f_\sigma$ | Normalization factor of the $M$-$\sigma$ virial relation | dimensionless |
| $f_T$ | Normalization factor of the $M$-$T$ virial relation | dimensionless |
| $\beta$ | Ratio of collisionless velocity temperature to gas temperature ($f_\sigma^2 / f_T$) | dimensionless |
| $L_{bol}$ | Bolometric X-ray bremsstrahlung luminosity ($L'_{bol}$ when resolution-corrected) | $\text{erg/s}$ |
| $\Delta x$ | Comoving spatial grid resolution of Eulerian simulation | kpc |
| $\alpha$ | Power-law exponent of luminosity suppression with resolution ($\alpha = 1.17$) | dimensionless |
| $Z$ | Intracluster gas metallicity | $Z_\odot$ |

## Data, Mocks & Tools Used

- [ROSAT](../entities/rosat.md) — Referenced for X-ray cluster metallicity and luminosity observations.[^raw]
- [ASCA](../entities/asca.md) — X-ray satellite referenced for cluster metallicity ($Z/Z_\odot = 0.3$) and moderate-redshift temperature samples.[^raw]
- **Piecewise Parabolic Method (PPM)** (`entities/ppm`, candidate) — Eulerian hydrodynamic solver paired with a particle-mesh (PM) FFT gravity solver for the `CDM270`, `CHDM512`, `OCDM270`, and `CHDM256` simulations.[^raw]
- **Raymond-Smith Code** (`entities/raymond-smith`, candidate) — 1977 (1992 version) plasma emission code used to compute X-ray emissivities with heavy-element line emission.[^raw]

## Entities Mentioned

- [ROSAT](../entities/rosat.md) — X-ray observatory providing cluster metallicity and luminosity context.
- [ASCA](../entities/asca.md) — X-ray satellite providing spectroscopy and moderate-redshift temperature data.
- **Grand Challenge Cosmology Consortium** (`entities/gc3`, candidate) — Consortium supporting the numerical simulations.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\sigma_8$ and cosmological models from X-ray cluster temperature and luminosity functions.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Calibration of the Press-Schechter mass function against Eulerian simulations.
- [NFW Profile](../concepts/nfw-profile.md) — Baseline density profile ($c = 5$) used to model Gaussian smoothing and finite-resolution effects on X-ray luminosity.
- **Virial Scaling Relations** (`concepts/virial-scaling-relations`, candidate) — Analytic $M$-$\sigma$, $M$-$T$, and $L$-$T$ scaling relations and their simulation-calibrated normalizations ($f_\sigma$, $f_T$).
- **X-Ray Luminosity-Temperature Relation** (`concepts/xray-luminosity-temperature-relation`, candidate) — Bolometric and bandpass-limited $L$-$T$ scaling, resolution correction, and metallicity effects.

## Limitations & Caveats

- Radiative cooling and stellar feedback are excluded from the simulations because spatial resolution is insufficient to follow cooling structures, limiting applicability to small clusters and galaxy groups.[^raw]
- Bolometric X-ray luminosity in fixed-grid Eulerian simulations does not converge at the simulated resolutions and requires an empirical resolution correction ($L'_{bol} \propto \Delta x^{-1.17}$).[^raw]
- The analytic resolution-smoothing model assumes self-similar density profiles ($c = 5$), ignoring the mass dependence of halo concentration in which lower-mass halos form earlier with steeper profiles.[^raw]
- The metallicity-bandpass fitting formula ignores the temperature variation of the Gaunt factor and is accurate only to within about a factor of two.[^raw]
- The Press-Schechter prescription overpredicts the abundance of low-mass and low-luminosity clusters relative to the simulations.[^raw]
- Simulated gas temperature profiles decline slowly out to $\sim 0.7\,r_{vir}$ and as $r^{-0.5}$ out to $\sim 2\,r_{vir}$, departing from the strict isothermal assumption used in the analytic derivations.[^raw]

## Key Figures

- `profile_smooth_nfw.eps` — NFW density profile ($c = 5$) smoothed by a Gaussian filter for three smoothing radii.[^raw]
- `lumin_smooth_nfw.eps` — Relative bolometric bremsstrahlung luminosity of the smoothed NFW profile vs. smoothing radius compared with the AN96 $\alpha = 1.17$ scaling.[^raw]
- `sigma_mass.eps` — Virial mass vs. 1D dark matter velocity dispersion for `CDM270`, `CHDM512`, and `OCDM270` at $z = 0, 0.5\,(0.3),$ and $1$ with the fitted scaling relation.[^raw]
- `metallicity.eps` — Raymond-Smith X-ray emissivity vs. temperature for different metallicities and bandpasses, plus approximate analytic fits.[^raw]
- `nl_0.1_2.4.eps` — $0.1\text{--}2.4\text{ keV}$ luminosity distribution function with and without metallicity for `CDM270` at $z = 0$, compared with extended Press-Schechter predictions.[^raw]
- `radial_profiles.eps` — Spherically averaged gas temperature and 1D dark matter velocity dispersion profiles for the five most massive clusters in `CDM270` and `CHDM512` at $z = 0$.[^raw]
- `nt_observe.eps` — Press-Schechter temperature distribution functions at $z = 0$ with $95\%$ $\delta_c$ uncertainties for the three primary models compared against Henry & Arnaud (1991) observations.[^raw]
- `CDF_all_paper.eps`, `all_nl_bol_dcsp_side.eps`, `all_nm_dcsp_side.eps`, `all_nt_dcsp_side.eps`, `mass_lumin.eps`, `mass_nl.eps`, `max_likely_mass_paper.eps`, `scaling_fits.eps` — Additional scaling-relation, mass/luminosity/temperature distribution function, and fit figures present in the raw source bundle.[^raw]

[^raw]: Bryan, Greg L. (1998). "Statistical Properties of X-Ray Clusters: Analytic and Numerical Comparisons." 1998ApJ...495...80B.
