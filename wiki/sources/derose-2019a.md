---
type: Source
title: "The AEMULUS Project. I. Numerical Simulations for Precision Cosmology"
description: "Presents and validates the Aemulus suite of 75 (1.05 h^-1 Gpc)^3 dark-matter-only N-body simulations spanning 47 wCDM cosmologies for precision emulation of galaxy survey observables."
tags: ["cosmology", "n-body-simulations", "cosmic-emulation"]
aliases: ["2019ApJ...875...69D", "1804.05865"]
bibcode: "2019ApJ...875...69D"
arxiv: "1804.05865"
doi: "10.3847/1538-4357/ab1085"
year: 2019
first_author: "DeRose, Joseph"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:15:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...875...69D"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...875...69D"
    title: "The AEMULUS Project. I. Numerical Simulations for Precision Cosmology"
    author: "human:derose"
    last_modified: "2019-01-01T00:00:00Z"
---

# DeRose (2019): The AEMULUS Project. I. Numerical Simulations for Precision Cosmology

## Summary

This paper introduces and validates the **Aemulus Project** (`entities/aemulus`, candidate) suite of dark-matter-only (DMO) $N$-body simulations designed for precision emulation of galaxy survey observables.[^raw] The suite comprises 75 simulations of $(1.05\,h^{-1}\,\mathrm{Gpc})^3$ volume with $1400^3$ particles, yielding a mass resolution of $3.51 \times 10^{10} (\Omega_m / 0.3)\,h^{-1}\,M_\odot$ and a Plummer-equivalent force softening of $20\,h^{-1}\,\mathrm{kpc}$, run across 47 distinct $w$CDM cosmologies.[^raw] The cosmologies are split into 40 training boxes (`B00`–`B39`, one realization each with independent random seeds) and 7 test cosmologies (`T00`–`T06`, five realizations each with independent random seeds), sampled via an optimized 7-dimensional orthogonal Latin Hypercube spanning the $\pm 4\sigma$ eigenspace of combined WMAP9 and Planck 2013 CMB, BAO, and Type Ia Supernovae constraints.[^raw]

Using additional convergence test (`CT`) simulations—including runs in the Chinchilla cosmology $(\Omega_m, h, N_{\text{eff}}, n_s, \sigma_8, w) = (0.286, 0.7, 3.04, 0.96, 0.82, -1)$—the authors quantify convergence of six summary statistics: the matter power spectrum $P(k)$, 3D matter correlation function $\xi_{mm}(r)$, spherical overdensity halo mass function $N(M_{\rm 200b})$, 3D halo–halo correlation function $\xi_{hh}(r)$, projected galaxy–galaxy correlation function $w_p(r_p)$, and redshift-space galaxy correlation function multipoles $\xi_0(s)$ and $\xi_2(s)$.[^raw] They demonstrate $1\%$ convergence for halos with $>500$ particles and $2\%$ ($<2.5\%$) convergence for halos with $>200$ particles, on scales $r > 200\,h^{-1}\,\mathrm{kpc}$ in real space and $k \sim 3\,h\,\mathrm{Mpc}^{-1}$ in Fourier space at $z \le 1$, identifying particle loading as the dominant source of numerical uncertainty.[^raw]

## Key Claims & Measurements

- **Simulation Suite Design:** 75 $(1.05\,h^{-1}\,\mathrm{Gpc})^3$ DMO simulations with $N_{\rm part} = 1400^3$, mass resolution $3.51 \times 10^{10} (\Omega_m / 0.3)\,h^{-1}\,M_\odot$, Plummer-equivalent force softening $20\,h^{-1}\,\mathrm{kpc}$, maximum time step $\max(\Delta \ln a) = 0.025$, and 2LPT initial conditions at $a = 0.02$ ($\Omega_\nu = 0$), saving 10 snapshots at $z = \{3.0, 2.0, 1.0, 0.85, 0.7, 0.55, 0.4, 0.25, 0.1, 0.0\}$.[^raw]
- **Cosmological Parameter Space:** 40 training cosmologies and 7 test cosmologies (5 realizations each) span a 7-parameter $w$CDM space ($\Omega_b h^2$, $\Omega_c h^2$, $w_0$, $n_s$, $\ln 10^{10} A_s$, $H_0$, $N_{\text{eff}}$) mapped onto $[-4, 4]\times \sigma_i$ along the eigenvectors of combined WMAP9 and Planck 2013 + BAO + SNIa chains.[^raw]
- **Particle Loading & Mass Resolution Convergence:** Particle loading is the dominant source of systematic uncertainty; observables converge to $1\%$ for halos with $>500$ particles and to $2\%$ (better than $2.5\%$) for halos with $>200$ particles, while halos with $<200$ particles and scales $k \gtrsim 4\,h\,\mathrm{Mpc}^{-1}$ suffer large systematic errors.[^raw]
- **Force Softening & Time Stepping:** Observables are converged with respect to time stepping and force resolution choices; force softening causes deviations from $1\%$ convergence only at $r < 200\,h^{-1}\,\mathrm{kpc}$, while initial conditions introduce minor $>1\%$ deviations only for halos with $<200$ particles.[^raw]
- **Finite-Box Effects:** Comparing the 5 realizations of `T04` against larger-volume `CT7-T04` runs (after mass-resolution correction) shows no finite-box deviations in the halo mass function within sample variance at $z = 0$ and $z = 1$, with $z = 0$ sample variance $<1\%$ for $M_{\rm 200m} \lesssim 4 \times 10^{14}\,h^{-1}\,M_\odot$, and no deviations in $\xi_{mm}(r)$ for $r < 100\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- **Comparison with Halofit:** Across the 40 training boxes, measured $P(k)$ agrees with Takahashi et al. (2012) [Halofit](../entities/halofit.md) to better than $1\%$ in the mean for $k \lesssim 0.3\,h\,\mathrm{Mpc}^{-1}$ (with maximum deviations near $5\%$), reaching up to $12\%$ deviation at $k > 1\,h\,\mathrm{Mpc}^{-1}$ due to combined Halofit and simulation resolution limits.[^raw]

## Key Equations & Formalism

- **Simulation Particle Mass Resolution:**
  $$m_{\rm part} = 3.51 \times 10^{10} \left(\frac{\Omega_m}{0.3}\right)\,h^{-1}\,M_\odot$$
  where $\Omega_m$ is the total matter density parameter and $h = H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$, corresponding to $N_{\rm part} = 1400^3$ particles in a $(1.05\,h^{-1}\,\mathrm{Gpc})^3$ volume.[^raw]
- **Latin Hypercube Eigenspace Mapping:**
  $$x_i \in [0, 1] \;\mapsto\; [-4, 4] \times \sigma_i$$
  where each of the 7 Latin Hypercube dimensions maps linearly onto $\pm 4\sigma_i$ along the $i$-th eigenvector (with eigenvalue $\sigma_i$) of the combined WMAP9 and Planck 2013 CMB+BAO+SNIa covariance.[^raw]
- **Validated Summary Statistics:**
  $$\left\{ P(k),\; \xi_{mm}(r),\; N(M_{\rm 200b}),\; \xi_{hh}(r),\; w_p(r_p),\; \xi_0(s),\; \xi_2(s) \right\}$$
  representing the matter power spectrum, 3D matter correlation function, spherical overdensity ($\Delta = 200\text{b}$) halo mass function, 3D halo–halo correlation function, projected galaxy correlation function, and redshift-space galaxy correlation monopole and quadrupole.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_b h^2$ | Physical baryon density parameter | dimensionless |
| $\Omega_c h^2$ | Physical cold dark matter density parameter | dimensionless |
| $\Omega_m$ | Total matter density parameter | dimensionless |
| $w_0$ | Dark energy equation-of-state parameter | dimensionless |
| $n_s$ | Scalar spectral index | dimensionless |
| $\ln(10^{10} A_s)$ | Log amplitude of primordial scalar perturbations | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $N_{\text{eff}}$ | Effective number of relativistic species | dimensionless |
| $N_{\rm part}$ | Total simulation particle count ($1400^3$) | dimensionless |
| $M_{\rm 200b}$ | Spherical overdensity halo mass ($\Delta = 200\bar{\rho}_m$) | $h^{-1}\,M_\odot$ |
| $P(k)$ | Matter power spectrum | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $\xi_{mm}(r), \xi_{hh}(r)$ | 3D matter and halo–halo correlation functions | dimensionless |
| $w_p(r_p)$ | Projected galaxy–galaxy correlation function | $h^{-1}\,\mathrm{Mpc}$ |
| $\xi_0(s), \xi_2(s)$ | Redshift-space galaxy correlation monopole and quadrupole | dimensionless |

## Data, Mocks & Tools Used

- [Gadget-2](../entities/gadget-2.md) (`L-Gadget2`) — memory-efficient dark-matter-only $N$-body solver used to run all 75 training and test simulations plus convergence tests.[^raw]
- [2LPTIC](../entities/2lptic.md) — second-order Lagrangian perturbation theory initial conditions generator initialized at $a = 0.02$.[^raw]
- [CAMB](../entities/camb.md) and [CLASS](../entities/class.md) — Boltzmann solvers used for input linear power spectra and cosmological calculations.[^raw]
- [CCL](../entities/ccl.md) — Core Cosmology Library used in analysis software.[^raw]
- **nbodykit** (`entities/nbodykit`, candidate) and [Corrfunc](../entities/corrfunc.md) — Python/C libraries used to measure power spectra and correlation functions.[^raw]
- [Halofit](../entities/halofit.md) — nonlinear matter power spectrum fitting formula (Takahashi et al. 2012) used for external validation of $P(k)$.[^raw]

## Entities Mentioned

- **Aemulus Project** (`entities/aemulus`, candidate) — collaboration and simulation suite introduced in this paper.[^raw]
- [WMAP](../entities/wmap.md) (WMAP9) and [Planck](../entities/planck.md) (Planck 2013) — CMB datasets whose combined BAO+SNIa chains define the 7D parameter space.[^raw]
- [BOSS](../entities/boss.md) — galaxy redshift survey (DR11 BAO CosmoMC chains used for priors; DR12 RSD scale cuts referenced).[^raw]
- [DES](../entities/des.md) — Dark Energy Survey (Y1 $3\times 2$-pt scale cuts and cluster mass calibration context referenced).[^raw]
- **Mira-Titan Universe** (`entities/mira-titan`, candidate) — external emulator suite compared conceptually (excluded from direct comparison because it omits $N_{\text{eff}}$).[^raw]

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — $N(M_{\rm 200b})$ convergence with particle loading, force softening, and finite box size.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — convergence of $\xi_0(s)$ and $\xi_2(s)$ galaxy clustering multipoles.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — sensitivity of inferred HOD parameters to halo mass definition and secondary halo clustering.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — dependence of halo clustering at fixed mass on secondary halo properties.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — requirement that the halo mass definition in mass–observable relations matches that of the emulated HMF.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — external priors used to define the $w$CDM parameter space.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) and [Dark Energy](../concepts/dark-energy.md) — physical modeling context and $w_0$ parameter variation.[^raw]

## Limitations & Caveats

- **Mass Resolution & Particle Loading:** Halos with $<200$ particles and scales $k \gtrsim 4\,h\,\mathrm{Mpc}^{-1}$ exhibit significant systematic errors due to finite particle loading.[^raw]
- **Dark-Matter-Only & Massless Neutrinos:** All simulations are dark-matter-only with $\Omega_\nu = 0$, neglecting baryonic feedback, hydrodynamics, and massive neutrino effects.[^raw]
- **Finite-Box Sample Variance:** Finite-volume tests could not use matched initial conditions across different box sizes, limiting precision above sample variance for $M_{\rm 200m} \ge 4 \times 10^{14}\,M_\odot$ and $z > 0$.[^raw]
- **Fixed Halo Definition:** Halos are defined solely as $\Delta = 200\text{b}$ spherical overdensities; downstream cluster cosmology and HOD analyses must adopt the same definition to avoid biases.[^raw]

## Key Figures

- `allcontours.pdf` — $3\sigma$ CMB+BAO+SNIa contours showing the 40 training (`B00`–`B39`, black) and 7 test (`T00`–`T06`, red) cosmologies across the 7D parameter space.[^raw]
- `finite_box_effects_mass_fcn.pdf` — comparison of the mean halo mass function across the five `T04` realizations against `CT7-T04` (`CT72-T04`) testing finite-box effects.[^raw]
- `halofit_pk_comp.pdf` — comparison of the matter power spectra of the 40 training boxes against Takahashi et al. (2012) Halofit predictions.[^raw]
- `force_error_tolerance_mass_fcn_comp.pdf` — convergence comparison of the halo mass function under varying force error tolerance.[^raw]
- `force_error_tolerance_pk_comp.pdf` — convergence comparison of $P(k)$ under varying force error tolerance.[^raw]
- `force_error_tolerance_rsd_comp.pdf` — convergence comparison of redshift-space clustering multipoles under varying force error tolerance.[^raw]
- `force_error_tolerance_wp_comp.pdf` — convergence comparison of $w_p(r_p)$ under varying force error tolerance.[^raw]
- `force_error_tolerance_xi_hh_comp.pdf` — convergence comparison of $\xi_{hh}(r)$ under varying force error tolerance.[^raw]
- `force_error_tolerance_xi_mm_comp.pdf` — convergence comparison of $\xi_{mm}(r)$ under varying force error tolerance.[^raw]
- `force_softening_mass_fcn_comp.pdf` — convergence comparison of the halo mass function under varying force softening.[^raw]
- `force_softening_pk_comp.pdf` — convergence comparison of $P(k)$ under varying force softening.[^raw]
- `force_softening_rsd_comp.pdf` — convergence comparison of redshift-space clustering multipoles under varying force softening.[^raw]
- `force_softening_wp_comp.pdf` — convergence comparison of $w_p(r_p)$ under varying force softening.[^raw]
- `force_softening_xi_hh_comp.pdf` — convergence comparison of $\xi_{hh}(r)$ under varying force softening.[^raw]
- `force_softening_xi_mm_comp.pdf` — convergence comparison of $\xi_{mm}(r)$ under varying force softening.[^raw]

[^raw]: DeRose, Joseph (2019). "The AEMULUS Project. I. Numerical Simulations for Precision Cosmology." 2019ApJ...875...69D.
