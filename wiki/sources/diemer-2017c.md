---
type: Source
title: "The Splashback Radius of Halos from Particle Dynamics. I. The SPARTA Algorithm"
description: "Introduces the parallel SPARTA code to track individual particle orbits in cosmological N-body simulations and measure halo splashback radii to better than 5% convergence above 1000 particles."
tags: ["cosmology", "dark-matter-halos", "numerical-methods", "splashback-radius"]
aliases: ["2017ApJS..231....5D", "1703.09712"]
bibcode: "2017ApJS..231....5D"
arxiv: "1703.09712"
doi: "10.3847/1538-4365/aa799c"
year: 2017
first_author: "Diemer, Benedikt"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJS..231....5D"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJS..231....5D"
    title: "The Splashback Radius of Halos from Particle Dynamics. I. The SPARTA Algorithm"
    author: "human:diemer"
    last_modified: "2017-01-01T00:00:00Z"
---

# Diemer (2017): The Splashback Radius of Halos from Particle Dynamics. I. The SPARTA Algorithm

## Summary

This paper introduces **SPARTA** (Subhalo and PARticle Trajectory Analysis), an MPI-parallelized C framework designed to track the orbits of all dark matter (DM) particles and subhalos in host halos across cosmological $N$-body simulations.[^raw] Motivated by the proposal of the [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp}$) as a physically motivated halo boundary separating infalling matter from orbiting matter, the author develops an algorithm within SPARTA that identifies the infall, pericenter, and first apocenter (splashback) of individual particle trajectories in a time-forward manner using only four stored time bins in memory.[^raw]

Because subhalo orbits suffer from dynamical friction and numerical over-merging, SPARTA relies on particle trajectories—excluding particles bound to large subhalos with subhalo mass ratio $\mathrm{SMR} \geq 0.01$—and smooths the resulting particle apocenter distribution in time with a Gaussian filter to define the halo's $R_{\rm sp}$ and enclosed splashback mass $M_{\rm sp}$.[^raw] Applied to a suite of seven $1024^3$-particle $\Lambda$CDM simulations and three time-resolution test runs, the algorithm reliably measures $R_{\rm sp}$ for $95\%$ of host halos resolved with at least $1000$ particles within $R_{\rm 200m}$, achieving better than $5\%$ convergence with respect to mass resolution, snapshot spacing, and free parameters.[^raw]

## Key Claims & Measurements

- **Completeness:** SPARTA measures $R_{\rm sp}$ for $95\%$ of all host halos with more than $1000$ particles within $R_{\rm 200m}$; the remaining $\sim 5\%$ are backsplash halos that only recently became host halos again.[^raw]
- **Convergence:** Average halo splashback radii and masses are converged to better than $5\%$ for halos with $\geq 1000$ particles in simulations with $\gtrsim 100$ snapshots, with convergence extending up to roughly the 85th percentile of the particle apocenter distribution.[^raw]
- **Subhalo Mass Ratio Cut:** Particles belonging to subhalos with mass ratio $\mathrm{SMR} \geq 0.01$ exhibit lowered splashback radii due to dynamical friction and are excluded before computing $R_{\rm sp}$.[^raw]
- **Comparison with SHELLFISH:** Comparing SPARTA against the **SHELLFISH** code yields the best agreement when defining $R_{\rm sp}$ as the 87th percentile of the particle apocenter distribution ($R_{\rm sp}^{87\%}$), matching to within a few percent on average with $\sim 15\%$ halo-by-halo scatter.[^raw]
- **Orbital Parameter Dependence:** Individual particle splashback radius $r_{\rm sp}$ is primarily governed by total kinetic energy (velocity) at infall, whereas infall circularity has a smaller effect and pericentric distance $r_{\rm peri}$ correlates weakly (remaining within $5\%$ of the mean across all $r_{\rm peri}$).[^raw]
- **Baryonic & Inner-Resolution Insensitivity:** Because $r_{\rm sp}$ depends mainly on infall kinetic energy rather than detailed inner-halo trajectories, baryonic effects and central two-body/force-resolution inaccuracies are argued not to significantly bias average $R_{\rm sp}$ as long as energy is conserved.[^raw]
- **Extreme Mass Accretion Rates:** Negative $\Gamma_{\rm dyn}$ values almost always reflect merger-induced disruptions of $R_{\rm 200m}$, whereas high $\Gamma_{\rm dyn}$ values reflect large subhalo accretions without disrupting the host, causing $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ to flatten physically.[^raw]

## Key Equations & Formalism

- **Spherical overdensity mass and radius** (defined with respect to mean matter density $\rho_{\rm m}$ or critical density $\rho_{\rm c}$):
  $$M_{\Delta{\rm m}} = M(<R_{\Delta{\rm m}}) = \frac{4\pi}{3}\Delta\,\rho_{\rm m}(z)\,R_{\Delta{\rm m}}^3$$
  where $\Delta$ is the overdensity contrast (fiducially $\Delta = 200$ with respect to $\rho_{\rm m}$).[^raw]

- **Peak height:**
  $$\nu \equiv \nu_{\rm 200m} \equiv \frac{\delta_{\rm c}}{\sigma(M_{\rm 200m}, z)} = \frac{\delta_{\rm c}}{\sigma(M_{\rm 200m}, z=0)\,D_+(z)}$$
  where $\delta_{\rm c} = 1.686$ is the top-hat collapse threshold and $D_+(z)$ is the linear growth factor normalized to unity at $z = 0$.[^raw]

- **Halo dynamical (crossing) time:**
  $$t_{\rm dyn}(z) \equiv t_{\rm cross}(z) = \frac{2 R_\Delta}{v_\Delta} = 2^{3/2} t_{\rm H}(z) \left(\frac{\rho_\Delta(z)}{\rho_{\rm c}(z)}\right)^{-1/2}$$
  where $v_\Delta \equiv \sqrt{G M_\Delta / R_\Delta}$ is the circular velocity at $R_\Delta$ and $t_{\rm H}(z) \equiv 1/H(z)$ is the Hubble time.[^raw]

- **Mass accretion rate over one dynamical time:**
  $$\Gamma_{\rm dyn}(t) \equiv \frac{\log[M(t)] - \log[M(t - t_{\rm dyn})]}{\log[a(t)] - \log[a(t - t_{\rm dyn})]}$$
  where $M = M_{\rm 200m}$ and $a(t)$ is the cosmic scale factor.[^raw]

- **Combined percentile splashback estimator** (tested against SHELLFISH):
  $$R_{\rm sp}^{\rm combined} = \sqrt{R_{\rm sp}^{\rm med} \times R_{\rm sp}^{99\%}}$$
  where $R_{\rm sp}^{\rm med}$ and $R_{\rm sp}^{99\%}$ are the median and 99th percentile of the particle apocenter distribution (ultimately disfavored relative to $R_{\rm sp}^{87\%}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r$ | Three-dimensional radial distance from halo center | $h^{-1}\mathrm{kpc}$ or $h^{-1}\mathrm{Mpc}$ |
| $R_{\Delta{\rm m}}, M_{\Delta{\rm m}}$ | Spherical overdensity radius and mass relative to $\rho_{\rm m}(z)$ | $h^{-1}\mathrm{Mpc}$, $h^{-1}M_\odot$ |
| $R_{\rm 200m}, M_{\rm 200m}$ | Fiducial halo radius and mass at $\Delta = 200$ relative to $\rho_{\rm m}$ | $h^{-1}\mathrm{Mpc}$, $h^{-1}M_\odot$ |
| $r_{\rm sp}, m_{\rm sp}$ | First-apocenter splashback radius and enclosed mass of an individual particle | $h^{-1}\mathrm{Mpc}$, $h^{-1}M_\odot$ |
| $R_{\rm sp}, M_{\rm sp}$ | Overall halo splashback radius and enclosed mass | $h^{-1}\mathrm{Mpc}$, $h^{-1}M_\odot$ |
| $R_{\rm sp}^{\rm mean}, R_{\rm sp}^{\rm med}, R_{\rm sp}^{87\%}$ | Mean, median, and 87th percentile of the particle $r_{\rm sp}$ distribution | $h^{-1}\mathrm{Mpc}$ |
| $\nu \equiv \nu_{\rm 200m}$ | Halo peak height $\delta_{\rm c}/\sigma(M_{\rm 200m}, z)$ | dimensionless |
| $t_{\rm dyn}, t_{\rm H}$ | Halo crossing (dynamical) time and Hubble time $1/H(z)$ | $\mathrm{Gyr}$ |
| $\Gamma_{\rm dyn}$ | Halo mass accretion rate measured over one dynamical time $t_{\rm dyn}$ | dimensionless |
| $r_{\rm peri}$ | Pericentric distance of a particle during its first orbit | $h^{-1}\mathrm{Mpc}$ |
| $N_{\rm 200m}$ | Number of simulation particles within $R_{\rm 200m}$ | dimensionless |
| $\epsilon$ | Gravitational force softening length | physical $h^{-1}\mathrm{kpc}$ |

## Data, Mocks & Tools Used

- [SPARTA](../entities/sparta.md) — MPI-parallelized C trajectory analysis framework introduced in this work to track particle orbits and measure $R_{\rm sp}$.[^raw]
- [Gadget-2](../entities/gadget-2.md) — $N$-body tree-PM code used to run the seven $1024^3$-particle main simulations (`L0031`–`L2000`) and three $256^3$-particle time-resolution test runs (`TestSim200`, `TestSim100`, `TestSim50`).[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to generate the initial linear matter power spectrum for the simulations.[^raw]
- [2LPTic](../entities/2lptic.md) — Second-order Lagrangian perturbation theory code used to generate initial conditions at $z_{\rm initial} = 49$.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder used to identify host halos and subhalos using $R_{\rm 200m}$ (bound particles for host/subhalo classification).[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Merger tree builder used to link halo progenitors and subhalo hierarchies across snapshots.[^raw]
- **SHELLFISH** (`entities/shellfish`, candidate) — Nonspherical splashback shell finder compared against SPARTA percentile definitions.[^raw]

## Entities Mentioned

- [SPARTA](../entities/sparta.md) — Primary particle/subhalo trajectory analysis code presented in this paper.[^raw]
- [Bolshoi](../entities/bolshoi.md) — Reference simulation whose flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.27$, $\Omega_{\rm b} = 0.0469$, $\sigma_8 = 0.82$, $n_{\rm s} = 0.95$) is adopted.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 cosmological parameter set consistent with the adopted simulation cosmology.[^raw]
- [CAMB](../entities/camb.md) — Initial power spectrum generator.[^raw]
- [2LPTic](../entities/2lptic.md) — Initial conditions generator.[^raw]
- [Gadget-2](../entities/gadget-2.md) — $N$-body simulation code.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Merger tree algorithm.[^raw]
- **SHELLFISH** (`entities/shellfish`, candidate) — Independent splashback-shell algorithm benchmarked against SPARTA.[^raw]
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation suite noted as a future target for testing baryonic effects on $R_{\rm sp}$.[^raw]
- **ORIGAMI** (`entities/origami`, candidate) — Phase-space caustic-finding method noted for future comparison.[^raw]

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — Core physical halo boundary defined and measured via the first apocenter of particle orbits after infall.[^raw]
- **Mass Accretion Rate** (`concepts/mass-accretion-rate`, candidate) — Defined over one dynamical time ($\Gamma_{\rm dyn}$) to characterize halo growth during a particle's orbit.[^raw]
- **Dynamical Friction** (`concepts/dynamical-friction`, candidate) — Physical mechanism lowering the splashback radii of particles bound to massive subhalos ($\mathrm{SMR} \geq 0.01$).[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed in terms of baryonic effects altering inner density profiles and angular momentum without strongly changing infall kinetic energy.[^raw]

## Limitations & Caveats

- Subhalo orbits are excluded from the $R_{\rm sp}$ measurement because they suffer from dynamical friction and numerical over-merging.[^raw]
- Completeness drops below $95\%$ for halos with fewer than $1000$ particles within $R_{\rm 200m}$ and in the smallest simulation boxes at low redshift.[^raw]
- Convergence degrades above roughly the 85th percentile of the particle apocenter distribution, making the highest percentiles less reliable.[^raw]
- Merger-tree construction with `Consistent-Trees` becomes unreliable below $\sim 100$ snapshots, limiting SPARTA's applicability to coarsely sampled simulations.[^raw]
- Merging halo pairs can produce negative $\Gamma_{\rm dyn}$ and ill-defined $R_{\rm 200m}$, while $M_{\rm sp}$ reacts instantaneously to mergers even before $R_{\rm sp}$ adjusts over a dynamical time.[^raw]

## Key Figures

- `circ_vtotv200m.pdf`, `circ_vtvtot.pdf`, `circ_rrm.pdf` — Dependence of individual particle $r_{\rm sp} / R_{\rm sp}^{\rm mean}$ in `TestSim100` on total infall velocity, infall orbital circularity, and first-orbit pericentric distance $r_{\rm peri}$, showing infall kinetic energy as the dominant driver.[^raw]
- `convergence_massres.pdf`, `convergence_timeres.pdf`, `convergence_corr_r_mean.pdf`, `convergence_sigmadyn_r_mean.pdf`, `convergence_smr_r_mean.pdf` — Convergence diagnostics of SPARTA splashback measurements across mass resolution, snapshot spacing, and algorithm parameters (present in raw directory).[^raw]
- `comp_Gamma_percentile87.pdf` — Comparison figure involving $\Gamma$ and the 87th-percentile splashback definition (present in raw directory).[^raw]
- `halo_94_m.pdf`, `halo_94_m_av.pdf`, `halo_94_m_inset.pdf`, `halo_94_m_av_inset.pdf`, `halo_139_r_stride2.pdf`, `halo_153_r_stride4.pdf` — Individual halo trajectory and mass/radius evolution diagnostic figures (present in raw directory).[^raw]

[^raw]: Diemer, Benedikt (2017). "The Splashback Radius of Halos from Particle Dynamics. I. The SPARTA Algorithm." 2017ApJS..231....5D.
