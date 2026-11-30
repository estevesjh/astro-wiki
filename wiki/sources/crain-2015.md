---
type: Source
title: "The EAGLE simulations of galaxy formation: calibration of subgrid physics and model variations"
description: "Explores thirteen cosmological hydrodynamical simulations from the EAGLE project to motivate the density-dependent stellar feedback calibration of the reference model and quantify the sensitivity of galaxy properties to subgrid parameter variations."
tags: ["galaxy-formation", "cosmological-simulations", "baryonic-feedback"]
aliases: ["2015MNRAS.450.1937C", "1501.01311"]
bibcode: "2015MNRAS.450.1937C"
arxiv: "1501.01311"
doi: "10.48550/arXiv.1501.01311"
year: 2015
first_author: "Crain, Robert A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.450.1937C"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.450.1937C"
    title: "The EAGLE simulations of galaxy formation: calibration of subgrid physics and model variations"
    author: "human:crain"
    last_modified: "2015-01-01T00:00:00Z"
---

# Crain (2015): The EAGLE simulations of galaxy formation: calibration of subgrid physics and model variations

## Summary
Crain et al. (2015) present thirteen cosmological hydrodynamical simulations from the Evolution and Assembly of GaLaxies and their Environments (EAGLE) project to explain the physical and numerical motivation behind the EAGLE reference subgrid model and to test its sensitivity to individual parameter variations.[^raw] Because radiative losses and momentum cancellation occur on sub-parsec scales far below the resolution of cosmological volumes, EAGLE calibrates its subgrid feedback parameters against the observed $z=0.1$ galaxy stellar mass function (GSMF) and central black hole (BH) mass–stellar mass relation while requiring realistic galaxy sizes.[^raw]

Four $L=50\,\mathrm{cMpc}$ simulations compare distinct subgrid prescriptions for stellar feedback—FBconst, FB$\sigma$, FBZ, and the EAGLE reference model (Ref)—each calibrated to reproduce the $z=0.1$ GSMF.[^raw] Three of these models (FBconst, FB$\sigma$, and FBZ) produce disc galaxies that are too compact because numerical radiative losses reduce stellar feedback efficiency in high-density gas.[^raw] By increasing the subgrid feedback efficiency $f_{\rm th}$ with gas density at fixed metallicity, the EAGLE reference model suppresses excessive cooling in dense gas and reproduces both the observed galaxy size distribution and a broad set of low-redshift scaling relations.[^raw]

The remaining nine simulations vary a single subgrid parameter or physical process of the reference model at a time, including the interstellar medium (ISM) polytropic equation of state ($\gamma_{\rm eos}$), star formation threshold, stellar feedback efficiency ($f_{\rm th}$), subgrid accretion disc viscosity ($C_{\rm visc}$), and AGN heating temperature ($\Delta T_{\rm AGN}$).[^raw] These runs show that galaxies below the GSMF knee ($\lesssim M^\star$) are regulated primarily by star formation feedback, whereas more massive galaxies are governed by AGN feedback from central BH growth, and that both feedback channels must be efficient to match the observed galaxy population.[^raw]

## Key Claims & Measurements
- Thirteen intermediate-resolution EAGLE simulations are analyzed across periodic volumes of $L = 25$, $50$, and $100\,\mathrm{cMpc}$ ($2\times 376^3$, $2\times 752^3$, and $2\times 1504^3$ particles, respectively), with initial gas particle mass $m_{\rm g} = 1.81 \times 10^6\,M_\odot$, dark matter particle mass $m_{\rm dm} = 9.70 \times 10^6\,M_\odot$, and gravitational softening $2.66\,\mathrm{ckpc}$ until $z=2.8$ ($0.70\,\mathrm{pkpc}$ thereafter).[^raw]
- The simulations adopt Planck cosmological parameters: $\Omega_{\rm m} = 0.307$, $\Omega_\Lambda = 0.693$, $\Omega_{\rm b} = 0.04825$, $h = 0.6777$, and $\sigma_8 = 0.8288$.[^raw]
- Calibrating solely to the $z=0.1$ GSMF and BH mass–stellar mass relation does not yield a unique model: FBconst, FB$\sigma$, and FBZ match the $z=0.1$ GSMF yet fail to form extended disc galaxies due to numerical radiative losses above the critical density $n_{\mathrm{H},t_{\rm c}} \sim 10\,\mathrm{cm}^{-3}$.[^raw]
- Injecting higher stellar feedback energy in denser gas prevents the ISM from reaching densities where stochastic thermal heating suffers severe numerical overcooling, enabling the EAGLE reference model to match both the $z=0.1$ GSMF and the disc size–mass relation.[^raw]
- Across all star formation feedback events, the median subgrid feedback efficiency is $f_{\rm th} = 0.65$ in Ref-L050N0752 and $f_{\rm th} = 0.70$ in Ref-L100N1504, demonstrating that order-unity energy budgets suffice once numerical losses are controlled.[^raw]
- At $z=0.1$, galaxies with stellar mass $\lesssim M^\star$ are regulated primarily by star formation feedback, while more massive galaxies are regulated by AGN feedback; more efficient star formation feedback places galaxies of fixed stellar mass in more massive haloes, increases specific star formation rates, lowers passive fractions, and lowers central BH masses.[^raw]
- Galaxy properties are largely insensitive to the star formation density threshold and, in the star-formation-regulated regime, to the ISM equation of state; however, massive galaxies regulated by AGN feedback are sensitive to $\gamma_{\rm eos}$ because BH accretion depends on the local sound speed ($c_{\rm s}^2 \propto \rho^{\gamma_{\rm eos}-1}$).[^raw]
- Increasing the subgrid viscosity $C_{\rm visc}$ allows BHs to accrete efficiently at lower mass, boosting central BH masses at fixed stellar mass and producing more extended massive galaxies; increasing $\Delta T_{\rm AGN}$ similarly boosts AGN feedback efficiency despite making heating events more intermittent.[^raw]

## Key Equations & Formalism
- Kennicutt–Schmidt star formation law:
  $$\dot{\Sigma}_\star = A \left( \frac{\Sigma_{\rm g}}{1~M_\odot\,\mathrm{pc}^{-2}}\right)^n$$
  where $\dot{\Sigma}_\star$ is the star formation rate surface density, $\Sigma_{\rm g}$ is the gas surface density, and $A$ and $n$ are the normalization and power-law index.[^raw]
- Pressure-law star formation rate per gas particle (Schaye & Dalla Vecchia 2008):
  $$\dot{m}_\ast = m_{\rm g} A \left (1~M_\odot\,\mathrm{pc}^{-2}\right)^{-n} \left ({\frac{\gamma}{G}} f_{\rm g} P\right )^{(n-1)/2}$$
  where $m_{\rm g}$ is the gas particle mass, $\gamma=5/3$ is the ratio of specific heats, $G$ is the gravitational constant, $f_{\rm g}$ is the gas mass fraction, and $P$ is the total pressure.[^raw]
- Critical hydrogen number density scalings for efficient stochastic thermal feedback:
  $$n_{\mathrm{H},t_{\rm c}} \propto m_{\rm g}^{-1/2}, \qquad n_{\mathrm{H},t_{\rm c}} \propto T^{3/2}$$
  showing that higher mass resolution (lower $m_{\rm g}$) or higher heating temperature $T$ raises the critical density above which numerical radiative losses become severe.[^raw]
- Polytropic ISM sound speed scaling:
  $$c_{\rm s}^2 \propto \rho^{\gamma_{\rm eos}-1}$$
  where $c_{\rm s}$ is the local sound speed, $\rho$ is the gas density, and $\gamma_{\rm eos}$ is the polytropic index (fiducial $\gamma_{\rm eos}=4/3$, varied to $1$ and $5/3$), which directly impacts Bondi-like BH accretion rates.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Simulation box side length | $\mathrm{cMpc}$ |
| $m_{\rm g}$ | Initial gas particle mass | $M_\odot$ |
| $m_{\rm dm}$ | Dark matter particle mass | $M_\odot$ |
| $M_{200}$ | Spherical overdensity halo mass ($200\rho_{\rm c}$) | $M_\odot$ |
| $M^\star$ | Characteristic stellar mass at the GSMF knee | $M_\odot$ |
| $n_{\rm H}$ | Hydrogen number density | $\mathrm{cm}^{-3}$ |
| $n_{\mathrm{H},t_{\rm c}}$ | Critical density for efficient thermal feedback | $\mathrm{cm}^{-3}$ |
| $f_{\rm th}$ | Subgrid star formation feedback energy efficiency | dimensionless |
| $\gamma_{\rm eos}$ | Polytropic equation of state index for the ISM | dimensionless |
| $T_{\rm eos}$ | ISM temperature floor ($8000\,\mathrm{K}$ at $n_{\rm H}=0.1\,\mathrm{cm}^{-3}$) | $\mathrm{K}$ |
| $C_{\rm visc}$ | Subgrid BH accretion disc viscosity parameter | dimensionless |
| $\Delta T_{\rm AGN}$ | AGN stochastic thermal heating temperature increment | $\mathrm{K}$ |
| $\epsilon_{\rm f}$ | Subgrid AGN feedback radiative coupling efficiency | dimensionless |
| $c_{\rm s}$ | Local gas sound speed | $\mathrm{km\,s^{-1}}$ |

## Data, Mocks & Tools Used
- [EAGLE](../entities/eagle.md) — cosmological hydrodynamical simulation suite (Ref, FBconst, FB$\sigma$, FBZ, and nine single-parameter variation runs) analyzed in this work.[^raw]
- [GADGET-3](../entities/gadget-3.md) — modified $N$-body TreePM SPH code (with the **Anarchy** (`entities/anarchy`, candidate) hydrodynamics scheme) used to evolve the simulations.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute the linear transfer function for initial conditions.[^raw]
- **Panphasia** (`entities/panphasia`, candidate) — Gaussian white noise field used with $2^{\rm nd}$-order Lagrangian perturbation theory to generate initial conditions.[^raw]
- [Cloudy](../entities/cloudy.md) — photoionization code (version 07.02) used to tabulate element-by-element radiative cooling and heating rates for 11 species.[^raw]
- [SUBFIND](../entities/subfind.md) — substructure finder run on friends-of-friends ($b=0.2$) haloes to identify self-bound galaxies and subhaloes.[^raw]

## Entities Mentioned
- [EAGLE](../entities/eagle.md) — primary simulation suite whose calibration and parameter variations are studied.[^raw]
- [OWLS](../entities/owls.md) — predecessor simulation project whose subgrid routines and parameter-variation methodology EAGLE extends.[^raw]
- **GIMIC** (`entities/gimic`, candidate) — earlier simulation suite contributing to the subgrid physics lineage.[^raw]
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — sibling simulation suite sharing subgrid heritage.[^raw]
- [Planck](../entities/planck.md) — source of the cosmological parameters adopted by EAGLE.[^raw]
- [CAMB](../entities/camb.md) — used to generate the initial conditions transfer function.[^raw]
- [GADGET-3](../entities/gadget-3.md) — underlying TreePM-SPH simulation code.[^raw]
- [SUBFIND](../entities/subfind.md) — subhalo identification algorithm.[^raw]

## Concepts Covered
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — $z=0.1$ galaxy stellar mass function used as the primary calibration diagnostic.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — stellar and AGN thermal feedback prescriptions, numerical radiative losses, and self-regulation.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — passive fractions and specific star formation rates as a function of feedback efficiency.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — cited among gravitational-collapse observational tests of $\Lambda$CDM.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — cited among large-scale structure tests of $\Lambda$CDM.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — cited among large-scale structure tests of $\Lambda$CDM.[^raw]

## Limitations & Caveats
- Sub-parsec radiative and conductive losses and momentum cancellation in the multiphase ISM cannot be resolved in cosmological volumes, requiring phenomenological subgrid calibration rather than *ab initio* prediction of stellar and BH masses.[^raw]
- Because the $z=0.1$ GSMF and BH mass–stellar mass relation are used to calibrate the subgrid parameters, they cannot be claimed as independent predictions of the model.[^raw]
- The simulations lack the resolution to model a cold ($T \ll 10^4\,\mathrm{K}$) molecular ISM phase and therefore impose a polytropic temperature floor ($T_{\rm eos} = 8000\,\mathrm{K}$ at $n_{\rm H} = 0.1\,\mathrm{cm}^{-3}$) and an $8000\,\mathrm{K}$ floor above $n_{\rm H} = 10^{-5}\,\mathrm{cm}^{-3}$.[^raw]
- At intermediate resolution, stochastic thermal feedback with fixed efficiency suffers numerical radiative losses above $n_{\mathrm{H},t_{\rm c}} \sim 10\,\mathrm{cm}^{-3}$, motivating the density-dependent $f_{\rm th}$ prescription as a resolution-dependent remedy.[^raw]

## Key Figures
- `3band_temp.pdf` — multi-band visualization / temperature-related diagnostic from the simulations.[^raw]
- `birth_conditions_evol.pdf` — redshift evolution of star-forming gas birth conditions.[^raw]
- `eta_mstar_eos.pdf` — dependence of galaxy properties on stellar mass and the ISM equation of state $\gamma_{\rm eos}$.[^raw]
- `fth_curve.pdf` — subgrid stellar feedback efficiency $f_{\rm th}$ as a function of local gas density and metallicity.[^raw]
- `mf_calibrated.pdf` — $z=0.1$ galaxy stellar mass functions for the four calibrated models (FBconst, FB$\sigma$, FBZ, and Ref).[^raw]
- `mf_ref_convergence.pdf` — numerical convergence of the galaxy stellar mass function in the EAGLE reference model.[^raw]
- `panel3_agn_agndt.pdf` — three-panel comparison of varying the AGN heating temperature $\Delta T_{\rm AGN}$.[^raw]
- `panel3_agn_visc.pdf` — three-panel comparison of varying the subgrid BH accretion viscosity $C_{\rm visc}$.[^raw]
- `panel9_fth.pdf` — nine-panel comparison illustrating the impact of varying the stellar feedback efficiency $f_{\rm th}$.[^raw]
- `radial_birth_pressure.pdf` — radial distribution of stellar birth pressures.[^raw]
- `rhostar_calibrated.pdf` — stellar mass density evolution in the calibrated simulations.[^raw]
- `size50_ns_LT_2p5.pdf` — galaxy size–mass relation in the $L=50\,\mathrm{cMpc}$ calibrated simulations.[^raw]
- `ssfr_calibrated_gil.pdf` — specific star formation rates of galaxies in the calibrated simulations.[^raw]

[^raw]: Crain, Robert A. (2015). "The EAGLE simulations of galaxy formation: calibration of subgrid physics and model variations." 2015MNRAS.450.1937C.
