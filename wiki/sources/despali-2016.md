---
type: Source
title: "The universality of the virial halo mass function and models for non-universality of other halo definitions"
description: "Uses the Le SBARBINE N-body simulation suite to show that the spherical-overdensity halo mass function is nearly universal across redshift and cosmology when haloes are defined at the virial overdensity and parametrized by $\\nu$, while other overdensity definitions exhibit non-universality that can be modeled via halo density profiles."
tags: ["cosmology", "halo-mass-function", "n-body-simulations", "author-selection"]
author_selection: true
aliases: ["2016MNRAS.456.2486D", "1507.05627"]
bibcode: "2016MNRAS.456.2486D"
arxiv: "1507.05627"
doi: "10.48550/arXiv.1507.05627"
year: 2016
first_author: "Giulia Despali"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.456.2486D"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.456.2486D"
    title: "The universality of the virial halo mass function and models for non-universality of other halo definitions"
    author: "human:despali"
    last_modified: "2016-01-01T00:00:00Z"
---

# Giulia Despali (2016): The universality of the virial halo mass function and models for non-universality of other halo definitions

## Summary
This paper investigates whether the dark matter [Halo Mass Function](../concepts/halo-mass-function.md) is universal across redshift and cosmological models, and to what extent apparent departures from universality arise from how haloes are defined. Using the dark-matter-only **Le SBARBINE simulations** (`entities/le-sbarbine`, candidate) run with [Planck Collaboration / CMB](../entities/planck.md) 2013 cosmological parameters—supplemented by a lower-resolution suite spanning five additional cosmologies—the authors identify haloes with a Spherical Overdensity (SO) algorithm across six density thresholds: the redshift- and cosmology-dependent virial overdensity, $2000\rho_c$, $1000\rho_c$, $500\rho_c$, $200\rho_c$, and $200\rho_b$.[^raw]

When expressed in terms of the rescaled peak-height variable $\nu \equiv \delta_c^2(z)/\sigma^2(M)$, the SO mass function for virial haloes is nearly universal (to within a few percent) across redshifts and cosmologies, whereas fixed critical or background overdensity thresholds show clear non-universality. The authors show that this non-universality can be predicted by combining the universal virial mass function with the enclosed dark matter density profile of haloes, and they calibrate fitting functions for the mass function parameters as a function of overdensity. They also evaluate systematic effects from finite simulation box size, initial-condition random seeds, Zel'dovich Approximation (ZA) versus second-order Lagrangian Perturbation Theory (2LPT) initial conditions, and fitting the high-mass cluster tail versus the full halo mass range.[^raw]

## Key Claims & Measurements
- **Main simulation suite (Le SBARBINE):** Six $1024^3$-particle dark-matter-only simulations (`Ada`, `Bice`, `Cloe`, `Dora`, `Emma`, `Flora`) spanning box sizes from $62.5$ to $2000\,h^{-1}{\rm Mpc}$ and particle masses from $1.94 \times 10^7$ to $6.35 \times 10^{11}\,M_\odot h^{-1}$ in a Planck13 cosmology ($\Omega_m = 0.307$, $\Omega_\Lambda = 0.693$, $\sigma_8 = 0.829$, $h = 0.677$), resolving haloes with $>300$ particles.[^raw]
- **Secondary cosmology suite:** Ten $512^3$-particle simulations in $150$ and $1000\,h^{-1}{\rm Mpc}$ boxes (`Tea`, `Tina`, `Vera`, `Viola` with $h=0.6777$, and `Wanda`/WMAP7 with $\Omega_m = 0.272$, $\Omega_\Lambda = 0.728$, $\sigma_8 = 0.81$, $h=0.704$) test universality across $\Omega_m \in [0.2, 0.4]$ and $\sigma_8 \in [0.7, 0.9]$.[^raw]
- **Virial overdensity vs. fixed thresholds:** In the Planck13 cosmology at $z=0$, $\Delta_{\rm vir}(z=0) \simeq 319\rho_b$ (compared to $200\rho_b \simeq 98\rho_c$), and at high redshifts both $200\rho_b$ and $200\rho_c$ converge toward the virial definition from below and above, respectively.[^raw]
- **Universal virial HMF fit:** Fitting the Sheth & Tormen (1999) mass function to bins with at least 30 haloes at $z \le 1.25$ yields $A_0 = 0.3295$, $p = 0.2536$, and $a = 0.7689$.[^raw]
- **ZA vs. 2LPT initial conditions:** Differences between ZA (`N-GenIC`) and 2LPT (`2LPTic`) initial conditions are $<5\%$ at small and intermediate masses and $<10\%$ in the high-$\nu$ tail; refitting with Reed et al. (2013) rescaled points gives $a = 0.7603$, $p = 0.2549$, and $A_0 = 0.330$, agreeing at the per-mil level with the ZA calibration.[^raw]
- **Cluster Mass Function (CMF) vs. full HMF:** Restricting the fit to cluster-scale haloes with $M_{\rm vir} \ge 3 \times 10^{13}\,h^{-1}M_\odot$ gives $A_0 = 0.8199$, $a = 0.3141$, and $p = 0$. Integrating over $M_{\rm vir} > 3 \times 10^{13}\,h^{-1}M_\odot$ yields a $\sim 4\%$ relative difference in cluster counts per square degree between the CMF and HMF fits in the Planck13 cosmology, rising to $\sim 10\%$ at small $\Omega_m$ and $\sigma_8$.[^raw]

## Key Equations & Formalism
- **Mass fraction in haloes:**
  $$f(M)\,{\rm d}M = \frac{M}{\rho_b}\,\frac{{\rm d}n}{{\rm d}\ln M}\,{\rm d}\ln M$$
  where ${\rm d}n/{\rm d}\ln M$ is the comoving number density of haloes per logarithmic mass interval and $\rho_b = \rho_c(0)\Omega_m(0)$ is the comoving background density.[^raw]
- **Linear mass variance:**
  $$\sigma^2(M,z) \equiv \int \frac{{\rm d}k}{k}\,\frac{k^3 P_{\rm lin}(k,z)}{2\pi^2}\,W^2[kR(M)]$$
  where $P_{\rm lin}(k,z)$ is the linearly extrapolated power spectrum, $W(x) \equiv 3 j_1(x)/x$ is the spherical top-hat window function, and $M = (4\pi/3)\rho_b R^3$.[^raw]
- **Peak-height variable and spherical collapse threshold:**
  $$\nu \equiv \frac{\delta_c^2(z)}{\sigma^2(M)}, \qquad \delta_{\rm lin}(z) \approx \frac{3}{20}(12\pi)^{2/3}[1 + 0.0123\,\lg\Omega(z)]$$
  where $\delta_c(z)$ is the critical linear overdensity $\delta_{\rm lin}(z)$ divided by the growth factor.[^raw]
- **Finite box-size correction to the mass variance:**
  $$s \rightarrow s\left(1 - \frac{S_x^2}{s\,S_{\rm Box}}\right), \qquad S_x(M) = \int \frac{{\rm d}k}{k}\,\frac{k^3 P_{\rm lin}(k,z)}{2\pi^2}\,W[kR(M)]\,W[kR_{\rm box}]$$
  where $s \equiv \sigma^2(M)$, $S_{\rm Box}$ is the variance on the box scale $R_{\rm Box} = L_{\rm Box}[3/(4\pi)]^{1/3}$, and $S_x(M)$ is the cross-correlation variance between the halo Lagrangian scale and the box scale.[^raw]
- **ZA-to-2LPT mass function ratio:**
  $${\rm d}n_{\rm ZA}/{\rm d}n_{\rm 2LPT} = e^{-0.12\,(a_i/a_f)\,\nu_1^{2.5}}$$
  where $\nu_1 \equiv \sqrt{\nu} = \delta_c(z)/\sigma(M,z)$ and $a_i/a_f$ is the ratio of initial to final scale factors.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Halo mass | $h^{-1}M_\odot$ |
| $M_{\rm vir}$ | Virial halo mass | $h^{-1}M_\odot$ |
| $\rho_b$ | Comoving background matter density | $h^{-1}M_\odot\,h^3{\rm Mpc}^{-3}$ |
| $\rho_c(z)$ | Critical density of the Universe at redshift $z$ | $h^{-1}M_\odot\,h^3{\rm Mpc}^{-3}$ |
| $\Delta_{\rm vir}$ | Virial overdensity threshold | $\rho_b$ (approx. $319\rho_b$ at $z=0$ in Planck13) |
| $\sigma^2(M,z)$ | Linearly extrapolated mass variance on scale $R(M)$ | dimensionless |
| $\delta_c(z)$ | Critical linear overdensity for spherical collapse divided by growth factor | dimensionless |
| $\nu$ | Peak-height parameter, $\delta_c^2(z)/\sigma^2(M)$ | dimensionless |
| $\nu_1$ | Square-root peak height, $\delta_c(z)/\sigma(M,z)$ | dimensionless |
| $A_0, a, p$ | Sheth & Tormen (1999) halo mass function fit parameters | dimensionless |
| $P_{\rm lin}(k,z)$ | Linear matter power spectrum | $h^{-3}{\rm Mpc}^3$ |
| $S_x(M)$ | Cross-correlation variance between halo scale $R(M)$ and box scale $R_{\rm Box}$ | dimensionless |

## Data, Mocks & Tools Used
- **Le SBARBINE simulations** (`entities/le-sbarbine`, candidate) — Primary $1024^3$-particle suite (`Ada`, `Bice`, `Cloe`, `Dora`, `Emma`, `Flora`) and secondary $512^3$-particle cosmology suite (`Tea`, `Tina`, `Vera`, `Viola`, `Wanda`).[^raw]
- [GADGET-2](../entities/gadget-2.md) — $N$-body tree-PM code used to run all dark-matter-only simulations.[^raw]
- [CAMB](../entities/camb.md) — Used to generate the linear initial matter power spectrum.[^raw]
- **N-GenIC** (`entities/n-genic`, candidate) — Used to generate Zel'dovich Approximation initial conditions from a glass distribution.[^raw]
- [2LPTic](../entities/2lptic.md) — Used to generate second-order Lagrangian Perturbation Theory initial conditions for convergence tests (`Bice` and `WMAP7` copies).[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the fiducial Planck13 cosmological parameters used in the main simulation suite.
- [CAMB](../entities/camb.md) — Boltzmann code used to compute the input linear power spectrum.
- **Le SBARBINE simulations** (`entities/le-sbarbine`, candidate) — Simulation suite analyzed in this work.
- [GADGET-2](../entities/gadget-2.md) — Cosmological $N$-body simulation code.
- **N-GenIC** (`entities/n-genic`, candidate) — Initial-conditions generator using the Zel'dovich Approximation.
- [2LPTic](../entities/2lptic.md) — Initial-conditions generator using 2LPT.
- **WMAP7** (`entities/wmap7`, candidate) — Cosmological parameter set used in the `Wanda` secondary runs.

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Core observable studied across six SO overdensity thresholds, redshifts, and cosmologies.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Application of the calibrated HMF and high-mass CMF to cluster counts in the $\Omega_m$–$\sigma_8$ plane.
- [Halo Model](../concepts/halo-model.md) — Connection between the virial halo mass function and halo density profiles used to model non-universality.

## Limitations & Caveats
- **Resolution cut:** Only haloes resolved with at least 300 particles are included in the mass function analysis to avoid mass and force resolution biases, restricting high-redshift measurements to the high-mass tail.[^raw]
- **Initial random seed scatter:** Even when computing $\sigma(M)$ from each box's actual realization of $P(k)$, different random seeds introduce few-percent scatter in the high-mass tail of the mass function.[^raw]
- **Finite box-size effects:** In smaller boxes such as `Ada` ($62.5\,h^{-1}{\rm Mpc}$), failing to account for finite-volume mode truncation in $\sigma^2(M)$ induces non-negligible bias at small masses and large scatter at large masses.[^raw]
- **Dark-matter-only scope:** All simulations are dark-matter-only and do not include baryonic physics, neutrinos, or dark energy–dark matter couplings.[^raw]
- **HMF vs. CMF parameter degeneracy:** Fitting the full halo mass range rather than $M_{\rm vir} \ge 3 \times 10^{13}\,h^{-1}M_\odot$ induces $\sim 4\%$ (Planck13) up to $\sim 10\%$ (low $\Omega_m$, $\sigma_8$) differences in predicted cluster counts.[^raw]

## Key Figures
- `fig1.pdf` — Schematic illustration of SO halo identification at $z=0$ across overdensities from $2000\rho_c$ down to $200\rho_b$, paired with example halo density profiles.[^raw]
- `adaflora_pk.pdf` — Comparison of mass variance prescriptions accounting for finite box size in `Ada` and `Flora`, and the resulting $z=0$ mass function residuals.[^raw]
- `2lpt_new.pdf` — Logarithmic residuals between ZA (`N-GenIC`) and 2LPT (`2LPTic`) halo mass functions across four redshifts compared against the Reed et al. (2013) relation.[^raw]
- `fitTOclustersMF.pdf` — Comparison of the full HMF fit (bins with $\ge 30$ haloes) and the cluster-only CMF fit ($M_{\rm vir} > 3 \times 10^{13}\,M_\odot/h$) across all cosmologies and redshifts.[^raw]
- `Clusters-All_RelativeClCounts.png` — Relative difference in cluster counts per square degree ($M_{\rm vir} > 3 \times 10^{13}\,M_\odot/h$) in the $\Omega_m$–$\sigma_8$ plane between the CMF and HMF fits.[^raw]
- `figure_3C.png` — Relative cosmological constraints in the $\Omega_m$–$\sigma_8$ plane comparing the CMF and HMF fits for $M_{\rm vir} > 3 \times 10^{13}\,M_\odot/h$.[^raw]

[^raw]: Giulia Despali (2016). "The universality of the virial halo mass function and models for non-universality of other halo definitions." 2016MNRAS.456.2486D.
