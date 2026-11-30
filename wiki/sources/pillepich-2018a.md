---
type: Source
title: "Simulating galaxy formation with the IllustrisTNG model"
description: "Presents the updated IllustrisTNG galaxy formation physics and moving-mesh magnetohydrodynamical framework in Arepo, featuring revised galactic winds, low-accretion kinetic black hole feedback, and MHD."
tags: ["galaxy-formation", "cosmological-simulations", "magnetohydrodynamics"]
aliases: ["2018MNRAS.473.4077P", "1703.02970"]
bibcode: "2018MNRAS.473.4077P"
arxiv: "1703.02970"
doi: "10.48550/arXiv.1703.02970"
year: 2018
first_author: "Pillepich, Annalisa"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.473.4077P"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.473.4077P"
    title: "Simulating galaxy formation with the IllustrisTNG model"
    author: "human:pillepich"
    last_modified: "2018-01-01T00:00:00Z"
---

# Pillepich (2018): Simulating galaxy formation with the IllustrisTNG model

## Summary
This paper introduces the IllustrisTNG (The Next Generation) physical and numerical model for simulating galaxy formation and evolution in cosmological gravity+magnetohydrodynamical (MHD) simulations using the moving-mesh code **Arepo**. Building upon the original Illustris framework, TNG retains subgrid prescriptions for stochastic star formation above a density threshold, stellar evolution and chemical enrichment tracking nine elements (H, He, C, N, O, Ne, Mg, Si, Fe), primordial and metal-line radiative gas cooling with a spatially uniform UV background, and supermassive black hole (SMBH) seeding, growth, and feedback.[^raw]

The TNG model incorporates three major categories of updates: (1) numerical improvements in **Arepo**, including ideal MHD with an HLLD Riemann solver and 8-wave Powell divergence cleaning, a least-squares fit (LSF) spatial gradient estimator replacing Green-Gauss, and a second-order Runge-Kutta (Heun) time integration scheme replacing MUSCL-Hancock; (2) a new kinetic BH-driven wind feedback mode at low accretion rates (introduced in Weinberger et al. 2017) alongside the high-accretion thermal quasar mode; and (3) a revised galactic wind prescription modifying wind directionality (isotropic rather than bipolar), velocity floor, metallicity-dependent energy, and Hubble-dependent velocity, together with updated stellar evolution and chemical yields.[^raw]

Using a suite of $(25\,\mathrm{Mpc}\,h^{-1})^3$ cosmological test boxes at fiducial resolution, the authors demonstrate that the combined TNG updates address five of the six major observational tensions identified in Illustris—including the too-mild decline in the cosmic star formation rate density (SFRD) at $z \lesssim 1$, excessive stellar mass functions at both low and high masses, underestimated gas fractions in $M_{500c} \sim 10^{13\text{--}14}\,M_\odot$ haloes, overly large low-mass galaxy sizes, and weak colour bimodality—while also revealing that self-consistently amplified magnetic fields significantly suppress stellar content in haloes $\gtrsim 10^{12}\,M_\odot$ via enhanced black hole growth.[^raw]

## Key Claims & Measurements
- **Test simulation suite:** Model variations and resolution convergence are evaluated using cosmological volumes of $(25\,\mathrm{Mpc}\,h^{-1})^3$ at fiducial TNG resolution.[^raw]
- **Low-mass galaxy sizes:** Galaxy stellar half-mass radii at $z=0$ in the TNG model are approximately a factor of two smaller than in the fiducial Illustris model for $M_{\rm stars} \lesssim 10^{10}\,M_\odot$, bringing them qualitatively in line with $z=0$ observations (whereas Illustris produced sizes a factor of a few too large for $M_{\rm stars} \lesssim 10^{10.7}\,M_\odot$).[^raw]
- **Coupled wind mechanism for galaxy sizes:** None of the four individual wind modifications (isotropic directionality, velocity floor, metallicity-dependent energy, Hubble-dependent velocity) alone reproduces the size reduction; only the combination of isotropic directionality with the other three changes produces the full improvement in the low-mass size–mass relation.[^raw]
- **Impact of magnetic fields (MHD):** Including a primordially seeded, self-consistently amplified magnetic field suppresses the $z=0$ stellar content of haloes $\gtrsim 10^{12}\,M_\odot$ by up to $30\text{--}80\%$, lowers the cosmic SFRD at $z \lesssim 3$, increases gas content in haloes below $10^{12}\,M_\odot$, and produces more massive black holes across all galaxy masses.[^raw]
- **Star formation & cooling thresholds:** Gas forms stars stochastically above $n_{\rm H} \simeq 0.1\,\mathrm{cm}^{-3}$ following the Kennicutt-Schmidt relation with a Chabrier (2003) IMF, and the ionizing UV background is instantaneously switched on at $z=6$.[^raw]
- **Resolution of Illustris tensions:** Combined with the low-accretion kinetic BH feedback from Weinberger et al. (2017), TNG resolves or alleviates five of the six main Illustris discrepancies (cosmic SFRD at $z \lesssim 1$, high- and low-mass ends of the $z<1$ stellar mass function, halo gas fractions within $R_{500c}$ for $M_{500c} \sim 10^{13\text{--}14}\,M_\odot$, low-mass galaxy sizes, and red/blue colour bimodality), while the sixth (excess star-forming rings) appears reduced in initial assessment.[^raw]

## Key Equations & Formalism
*(Note: The detailed galactic wind and chemical enrichment equations reside in the middle sections of the paper not included in the provided source excerpt; the formalism summarized below reflects the provided text.)*

- **Tree-PM + Moving-Mesh Ideal MHD:** Gravity is solved via a Tree-Particle-Mesh (Tree-PM) scheme splitting the Newtonian potential into short-range oct-tree and long-range FFT mesh forces, while ideal MHD is solved via a finite-volume Godunov scheme on an unstructured moving Voronoi tessellation using an HLLD Riemann solver, 8-wave Powell divergence cleaning, LSF spatial gradients, and Heun second-order Runge-Kutta time integration.[^raw]
- **Subgrid Star Formation & Two-Phase ISM:** Gas above $n_{\rm H} \simeq 0.1\,\mathrm{cm}^{-3}$ forms stars stochastically following the Kennicutt-Schmidt relation and a Chabrier (2003) IMF, with unresolved supernova pressurization modeled via a two-phase effective equation of state.[^raw]
- **Multi-Mode Black Hole & Galactic Wind Feedback:** SMBHs transition from a continuous thermal quasar mode at high accretion rates to a kinetic BH-driven wind mode at low accretion rates, while star-forming gas launches hydrodynamically decoupled kinetic wind particles whose velocity, energy scalings, thermal content, and isotropic directionality are updated relative to Illustris.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a$ | Cosmological scale factor | dimensionless |
| $z$ | Cosmological redshift | dimensionless |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $n_{\rm H}$ | Hydrogen number density (SF threshold $\simeq 0.1\,\mathrm{cm}^{-3}$) | $\mathrm{cm}^{-3}$ |
| $M_{\rm stars}$ | Galaxy stellar mass | $M_\odot$ |
| $M_{500c}$ | Total halo mass enclosed within $R_{500c}$ | $M_\odot$ |
| $R_{500c}$ | Halo radius enclosing $500\times$ critical density | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Arepo](../entities/arepo.md) — moving-mesh Tree-PM gravity and ideal MHD simulation code used to run all TNG and Illustris comparison boxes.[^raw]
- [Illustris](../entities/illustris.md) — baseline galaxy formation model and simulation used as the reference benchmark.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — updated galaxy formation model evaluated across a suite of $(25\,\mathrm{Mpc}\,h^{-1})^3$ test volumes.[^raw]

## Entities Mentioned
- [Arepo](../entities/arepo.md) — moving-mesh gravity and ideal MHD code
- [Illustris](../entities/illustris.md) — predecessor cosmological simulation and galaxy formation model
- [IllustrisTNG](../entities/illustristng.md) — next-generation galaxy formation framework introduced in this work
- [EAGLE](../entities/eagle.md) — cosmological hydrodynamical simulation project cited for context
- [Horizon-AGN](../entities/horizon-agn.md) — cosmological hydrodynamical simulation project cited for context
- [SDSS](../entities/sdss.md) — Sloan Digital Sky Survey cited for cosmic web and observational context
- [Planck](../entities/planck.md) — Planck Collaboration cited for $\Lambda$CDM cosmological parameters

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — stellar-driven galactic winds and dual-mode (thermal quasar + kinetic) SMBH feedback regulating star formation and gas fractions
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — $z<1$ galaxy stellar mass function used to diagnose overproduction at low and high masses in Illustris
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of star formation at $z \lesssim 1$ and emergence of red/blue colour bimodality
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — cluster SZ signal affected by underestimated halo gas fractions in Illustris
- [Halo Mass Function](../concepts/halo-mass-function.md) — halo mass regimes ($\sim 10^{10}\text{--}10^{14}\,M_\odot$) over which wind and BH feedback operate

## Limitations & Caveats
- Numerical resolution dependence of certain model predictions remains an open challenge in cosmological hydrodynamical simulations.[^raw]
- Subgrid model parameters are tied to their specific numerical implementation and multi-scale effective theory; they should not be over-interpreted as direct physical values in observations or other models.[^raw]
- Galactic wind properties are calibrated and characterized at injection, which differs from outflow phenomenology measured at several kpc or larger scales away from galaxy centres.[^raw]
- The $(25\,\mathrm{Mpc}\,h^{-1})^3$ test boxes provide only a preliminary assessment; larger cosmological volumes are required for statistical power on rare massive systems and galaxy-to-galaxy scatter.[^raw]
- Several physical mechanisms require deeper follow-up studies, including how MHD enhances BH accretion in $\gtrsim 10^{12}\,M_\odot$ haloes, how the four wind modifications couple to shrink low-mass galaxy sizes, and the resulting impact on metallicities and sub-galaxy disk structure.[^raw]

## Key Figures
- `TNG_method_paper_fiducial_galaxySizes_MassInRadType.pdf` — Galaxy stellar half-mass radii versus stellar mass at $z=0$ comparing fiducial TNG, fiducial Illustris, TNG without MHD, and wind-model perturbations.[^raw]
- `L25n512_xxxx_s.pdf` — Projections of gas column density, mass-weighted temperature, mass-weighted metallicity, and neutral hydrogen column density across the full $25\,\mathrm{Mpc}\,h^{-1}$ box for five model variations (fiducial TNG, fiducial Illustris, TNG without MHD, TNG without BHs, and TNG without galactic winds).[^raw]
- `L25n512_0000_s.pdf` — Additional $25\,\mathrm{Mpc}\,h^{-1}$ box projection snapshot.[^raw]
- `TNG_method_paper_fiducial_bhm2mass_MassInRadType.pdf` — Black hole mass versus galaxy mass relation in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_gasfraction.pdf` — Halo gas fractions in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_gsmf_30kpc_4.pdf` — Galaxy stellar mass function (within $30\,\mathrm{kpc}$) in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_sfrd_xlog0.pdf` — Cosmic star formation rate density evolution in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_sm2hm_ylog0_30kpc.pdf` — Stellar-to-halo mass relation (within $30\,\mathrm{kpc}$) in the fiducial TNG model.[^raw]
- `TNG_method_paper_misc_2_sm2hm_ylog0.pdf` — Stellar-to-halo mass relation across model variations.[^raw]
- `TNG_method_paper_fiducial_windMassLoadings_GFM_NotThermalWindMassLoading_paper.pdf` — Galactic wind mass loadings in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_windMassLoadingsVsRedshift_GFM_NotThermalWindMassLoading_paper.pdf` — Galactic wind mass loadings as a function of redshift.[^raw]
- `TNG_method_paper_fiducial_windVelocities_paper.pdf` — Galactic wind velocities in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_windVelocitiesVsRedshift_paper.pdf` — Galactic wind velocities as a function of redshift.[^raw]
- `TNG_method_paper_fiducial_yields.pdf` — Stellar chemical yields in the fiducial TNG model.[^raw]
- `TNG_method_paper_fiducial_yields_all.pdf` — Full set of stellar chemical yields across elements.[^raw]

[^raw]: Pillepich, Annalisa (2018). "Simulating galaxy formation with the IllustrisTNG model." 2018MNRAS.473.4077P.
