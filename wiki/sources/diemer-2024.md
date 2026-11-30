---
type: Source
title: "Haunted haloes: tracking the ghosts of subhaloes lost by halo finders"
description: "Presents a particle-tracking post-processing algorithm in SPARTA to follow subhalo 'ghosts' lost by phase-space halo finders, boosting the subhalo mass function by ~40-50% and small-scale halo clustering by up to a factor of two."
tags: ["simulations", "subhaloes", "halo-finders"]
aliases: ["2024MNRAS.533.3811D", "2305.00993"]
bibcode: "2024MNRAS.533.3811D"
arxiv: "2305.00993"
doi: "10.48550/arXiv.2305.00993"
year: 2024
first_author: "Diemer, Benedikt"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.533.3811D"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.533.3811D"
    title: "Haunted haloes: tracking the ghosts of subhaloes lost by halo finders"
    author: "human:diemer"
    last_modified: "2024-01-01T00:00:00Z"
---

# Diemer (2024): Haunted haloes: tracking the ghosts of subhaloes lost by halo finders

## Summary

Dark matter subhaloes in $N$-body simulations frequently disappear prematurely from halo catalogues due to two distinct issues: numerical disruption (the "over-merging problem") and halo finders failing to identify heavily stripped structures against the host background and dense, unbound tidal streams.[^raw] Focusing on the second problem using the phase-space friends-of-friends finder [Rockstar](../entities/rockstar.md) and [Consistent Trees](../entities/consistent-trees.md) as a benchmark, this paper demonstrates that subhalo loss is primarily driven by tidal distortion rather than low particle count, and persists across arbitrary particle numbers.[^raw]

To recover these lost structures, the author introduces a flexible, halo-finder-independent post-processing algorithm implemented in [SPARTA](../entities/sparta.md) that tracks all particles belonging to subhaloes over time, computes subhalo positions, velocities, and tracer masses directly from tracked particles without relying on gravitational unbinding, and progressively removes stripped matter.[^raw] When a subhalo is dropped by the halo finder, the algorithm continues following it as a "ghost" until fewer than $10$ particles remain within $R_{\rm 200m}$ or its centre overlaps the host centre for a significant fraction of a dynamical time, integrating the resulting ghosts back into public **MORIA** (`entities/moria`, candidate) catalogues and merger trees.[^raw]

Applied to seven [WMAP](../entities/wmap.md) $\Lambda$CDM simulations from the **Erebos** (`entities/erebos`, candidate) suite, restoring ghost subhaloes substantially alters fundamental large-scale structure predictions.[^raw] Including ghosts increases the subhalo mass function by roughly $40$–$50\%$ and boosts the halo auto-correlation function by up to a factor of two at megaparsec scales (and $\approx 75\%$ when selecting by stellar mass), reducing the need for ad-hoc orphan galaxy models.[^raw]

## Key Claims & Measurements

- At the low-mass end, roughly $30\%$ of haloes are subhaloes (depending on the host halo radius definition), making accurate subhalo tracking essential for galaxy clustering predictions.[^raw]
- Restoring ghost subhaloes increases the subhalo mass function by about $40$–$50\%$ (quoted as $\approx 50\%$ in the abstract and $\approx 40\%$ in the conclusions).[^raw]
- Adding ghosts increases the halo auto-correlation function more or less independently of halo mass, asymptoting to a small offset at large scales and ramping up to a factor of two at megaparsec scales.[^raw]
- When converting peak virial mass $M_{\rm vir}$ to stellar mass using a **UniverseMachine** (`entities/universemachine`, candidate)-based relation with $0.2\ \mathrm{dex}$ log-normal scatter, the small-scale correlation function increase persists and peaks at $\approx 75\%$.[^raw]
- Subhalo loss occurs across arbitrary particle counts; in the $256^3$ test simulation, a major-merger subhalo with $18{,}000$ particles at infall ($M_{\rm 200m} = 1.7 \times 10^{13}\ h^{-1} M_\odot$ falling into an $8.3 \times 10^{13}\ h^{-1} M_\odot$ host at $z \approx 2$, mass ratio $\mu = 0.2$) is abandoned by [Rockstar](../entities/rockstar.md) after one snapshot but tracked by [SPARTA](../entities/sparta.md) for about $12$ dynamical times until $z = 0.5$ with $\approx 10{,}000$ particles remaining.[^raw]
- A ghost is considered disrupted when fewer than $10$ tracked particles remain within $R_{\rm 200m}$ or when its centre overlaps the host centre for a significant fraction of a dynamical time.[^raw]
- Tracer masses computed solely from tracked particles yield values comparable to gravitationally bound masses $M_{\rm 200m,bnd}$, even though they can include formally unbound particles.[^raw]
- Tidal distortion near the host centre is a key driver of subhalo loss, though loss does not necessarily occur at orbital pericentre.[^raw]

## Key Equations & Formalism

- Dynamical crossing time across $R_{\rm 200m}$ (about $5\ \mathrm{Gyr}$ at $z = 0$ in the adopted cosmology):
  $$t_{\rm dyn} \equiv \frac{2 R_{\rm 200m}}{v_{\rm 200m}} = \frac{2 R_{\rm 200m}}{\sqrt{G M_{\rm 200m} / R_{\rm 200m}}} = \frac{t_{\rm H}(z)\,\Omega_{\rm m}(z)^{-1/2}}{5}$$
  where $R_{\rm 200m}$ and $M_{\rm 200m}$ are the spherical overdensity radius and mass enclosing $200$ times the mean matter density, $v_{\rm 200m}$ is the corresponding circular velocity, $t_{\rm H}(z)$ is the Hubble time, and $\Omega_{\rm m}(z)$ is the cosmic matter density parameter.[^raw]

- Major merger mass-ratio threshold used to classify strong dynamical-friction regimes:
  $$\mu > 0.1$$
  where $\mu$ is the subhalo-to-host mass ratio.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm 200m}$, $R_{\rm 200m,all}$ | Radius enclosing $200$ times mean matter density (all particles) | $h^{-1}\,\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $M_{\rm 200m}$, $M_{\rm 200m,all}$ | Enclosed mass within $R_{\rm 200m}$ (all particles) | $h^{-1}\,M_\odot$ |
| $R_{\rm 200m,bnd}$, $M_{\rm 200m,bnd}$ | Spherical overdensity radius and mass from bound particles only | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $R_{\rm 200c}$, $M_{\rm 200c}$ | Radius and mass enclosing $200$ times critical density | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $R_{\rm vir}$, $M_{\rm vir}$ | Virial spherical overdensity radius and mass (Bryan & Norman 1998) | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $v_{\rm 200m}$ | Circular velocity at $R_{\rm 200m}$ | $\mathrm{km\,s^{-1}}$ |
| $v_{\rm max}$ | Maximum circular velocity of a halo | $\mathrm{km\,s^{-1}}$ |
| $t_{\rm dyn}$ | Dynamical crossing time across $R_{\rm 200m}$ ($\approx 5\ \mathrm{Gyr}$ at $z=0$) | $\mathrm{Gyr}$ |
| $t_{\rm H}(z)$ | Hubble time at redshift $z$ | $\mathrm{Gyr}$ |
| $\Omega_{\rm m}$, $\Omega_{\rm b}$ | Matter and baryon density parameters ($0.27$, $0.0469$ at $z=0$) | dimensionless |
| $\sigma_8$, $n_{\rm s}$, $h$ | Fluctuation amplitude ($0.82$), spectral index ($0.95$), Hubble parameter ($0.7$) | dimensionless |
| $\mu$ | Subhalo-to-host mass ratio ($\mu > 0.1$ for major mergers) | dimensionless |

## Data, Mocks & Tools Used

- **Erebos** (`entities/erebos`, candidate) — Seven dissipationless $N$-body simulations ($1024^3$ particles each, box sizes $31.25$ to $2000\ h^{-1}\,\mathrm{Mpc}$, mass resolutions $2.1 \times 10^6$ to $5.6 \times 10^{11}\ h^{-1} M_\odot$, force resolutions $0.25$ to $65\ h^{-1}\,\mathrm{kpc}$) in a [WMAP](../entities/wmap.md) $\Lambda$CDM cosmology, plus a $256^3$-particle, $62.5\ h^{-1}\,\mathrm{Mpc}$ test box.[^raw]
- [GADGET-2](../entities/gadget-2.md) — $N$-body code used to run the **Erebos** (`entities/erebos`, candidate) simulations.[^raw]
- [2LPTic](../entities/2lptic.md) & [CAMB](../entities/camb.md) — Initial-condition generator and linear power spectrum solver.[^raw]
- [Rockstar](../entities/rockstar.md) & [Consistent Trees](../entities/consistent-trees.md) — Phase-space friends-of-friends halo finder and merger tree builder used as the benchmark catalogue.[^raw]
- [SPARTA](../entities/sparta.md) & **MORIA** (`entities/moria`, candidate) — Particle-tracking post-processing framework and HDF5/ASCII catalogue recombination tool implementing the ghost-tracking algorithm.[^raw]
- **CorrFunc** (`entities/corrfunc`, candidate) — Used to compute halo auto-correlation functions.[^raw]
- **UniverseMachine** (`entities/universemachine`, candidate) — Provides the stellar mass–halo mass relation used to translate peak $M_{\rm vir}$ to stellar mass.[^raw]
- [Colossus](../entities/colossus.md) — Python cosmology toolkit used in the analysis.[^raw]

## Entities Mentioned

- [Rockstar](../entities/rockstar.md) — Phase-space FoF halo finder benchmarked for subhalo loss.
- [SUBFIND](../entities/subfind.md) — Subhalo finder discussed in comparison regarding resolution-independent subhalo mass functions.
- **HBT+** (`entities/hbt-plus`, candidate) — Particle-tracking halo finder discussed for comparison (including particle reintegration).
- **GADGET-4** (`entities/gadget-4`, candidate) — Mentioned for its combined SubFind-HBT implementation.
- **Erebos** (`entities/erebos`, candidate) — Dissipationless $N$-body simulation suite analysed in this work.
- [Bolshoi](../entities/bolshoi.md) — Simulation sharing the same [WMAP](../entities/wmap.md) $\Lambda$CDM cosmology.
- [WMAP](../entities/wmap.md) — Source of the fiducial cosmological parameters ($\Omega_{\rm m} = 0.27$, $\Omega_{\rm b} = 0.0469$, $h = 0.7$, $\sigma_8 = 0.82$, $n_{\rm s} = 0.95$).
- [CAMB](../entities/camb.md) — Boltzmann solver used for initial power spectra.
- [Colossus](../entities/colossus.md) — Cosmological calculation package used in the analysis.
- [SPARTA](../entities/sparta.md) — Open-source particle-tracking framework hosting the ghost algorithm.
- **MORIA** (`entities/moria`, candidate) — Catalogue and merger-tree extension incorporating ghosts.
- [Consistent Trees](../entities/consistent-trees.md) — Merger tree code paired with [Rockstar](../entities/rockstar.md).
- [GADGET-2](../entities/gadget-2.md) — $N$-body simulation code.
- [2LPTic](../entities/2lptic.md) — Second-order Lagrangian perturbation theory initial-condition code.
- **CorrFunc** (`entities/corrfunc`, candidate) — Correlation function code.
- **UniverseMachine** (`entities/universemachine`, candidate) — Empirical galaxy–halo connection framework.

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Evaluates the impact of lost subhaloes and restored ghosts on the subhalo mass function.
- [Halo Model](../concepts/halo-model.md) — Examines small-scale clustering and the halo auto-correlation function with and without ghosts.
- [Splashback Radius](../concepts/splashback-radius.md) — Background capability of [SPARTA](../entities/sparta.md) for defining physical halo boundaries and orbiting particle profiles.
- **Subhalo Tracking** (`concepts/subhalo-tracking`, candidate) — Core particle-tracking methodology for following lost subhaloes as ghosts and measuring tracer masses.
- **Tidal Stripping** (`concepts/tidal-stripping`, candidate) — Physical mechanism causing tidal distortion and dense unbound streams that trigger halo-finder failure.
- **Dynamical Friction** (`concepts/dynamical-friction`, candidate) — Mechanism dragging massive subhaloes ($\mu > 0.1$) to the host centre within a few orbits.
- **Orphan Galaxies** (`concepts/orphan-galaxies`, candidate) — Ad-hoc single-particle or analytic orbit prescriptions whose need is reduced by ghost tracking.

## Limitations & Caveats

- Quantitative results (e.g., the $\approx 40$–$50\%$ subhalo mass function boost and factor-of-two clustering increase) are specific to [Rockstar](../entities/rockstar.md), [Consistent Trees](../entities/consistent-trees.md), and the chosen [SPARTA](../entities/sparta.md) parameter settings.[^raw]
- The simulations are dark-matter-only and omit baryonic physics (such as galactic discs and satellite stellar survival), which significantly alters subhalo abundances.[^raw]
- The algorithm does not resolve numerical over-merging (two-body relaxation heating) in $N$-body simulations.[^raw]
- Subhaloes are assumed to only lose particles and cannot reintegrate previously stripped or encountered particles, which may be inaccurate during major mergers or subhalo–subhalo encounters.[^raw]
- Ghost termination criteria (overlap with host centre over a fraction of $t_{\rm dyn}$ or $< 10$ particles within $R_{\rm 200m}$) introduce algorithmic uncertainty near host centres, and tracer masses are currently defined only for subhaloes, creating a discontinuity across the infall boundary.[^raw]

## Key Figures

- `ghost_00005160_snap056.pdf`, `ghost_00005160_snap067.pdf`, `ghost_00005160_snap072.pdf`, `ghost_00005160_snap074.pdf`, `ghost_00005160_snap076.pdf`, `ghost_00005160_snap085.pdf`, `ghost_00005160_snap086.pdf`, `ghost_00005160_snap088.pdf`, `ghost_00005160_snap090.pdf` — Panels from Fig. 2 showing a subhalo falling in at $z \approx 4$, sinking toward the host centre under strong dynamical friction, becoming a ghost in snapshot 86 when dropped by [Rockstar](../entities/rockstar.md), and continuing to be tracked by [SPARTA](../entities/sparta.md) near the host centre.[^raw]
- `ghost_00002021_snap048.png`, `ghost_00002021_snap049.png`, `ghost_00002021_snap054.png`, `ghost_00002021_snap058.png`, `ghost_00002021_snap063.png`, `ghost_00002021_snap075.png` — Snapshot visualizations of a tracked ghost subhalo evolution in the host frame.[^raw]

[^raw]: Diemer, Benedikt (2024). "Haunted haloes: tracking the ghosts of subhaloes lost by halo finders." 2024MNRAS.533.3811D.
