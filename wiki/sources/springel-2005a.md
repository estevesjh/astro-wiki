---
type: Source
title: "The cosmological simulation code GADGET-2"
description: "Presents the publicly released TreeSPH cosmological simulation code GADGET-2, detailing its TreePM gravity solver, entropy-conserving SPH formulation, quasi-symplectic time integration, space-filling-curve parallelisation, and scaling to over 10 billion particles."
tags: ["cosmology", "numerical-simulations", "sph"]
aliases: ["2005MNRAS.364.1105S", "astro-ph/0505010"]
bibcode: "2005MNRAS.364.1105S"
arxiv: "astro-ph/0505010"
doi: "10.48550/arXiv.astro-ph/0505010"
year: 2005
first_author: "Springel, Volker"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005MNRAS.364.1105S"
sources:
  - id: "raw"
    resource: "../../raw/2005MNRAS.364.1105S"
    title: "The cosmological simulation code GADGET-2"
    author: "human:springel"
    last_modified: "2005-01-01T00:00:00Z"
---

# Springel (2005): The cosmological simulation code GADGET-2

## Summary

GADGET-2 is a massively parallel TreeSPH cosmological simulation code designed to evolve both a collisionless component (dark matter and stars) via the N-body method and an ideal gas via smoothed particle hydrodynamics (SPH) in an expanding or Newtonian background.[^raw] Compared with the original public GADGET release, GADGET-2 is a complete algorithmic rewrite offering higher force and time-integration accuracy, substantially faster tree construction, domain decomposition, and neighbour search, lower memory consumption, and modular extensibility (such as 2-level zoom TreePM and 2D gas dynamics).[^raw]

For gravity, GADGET-2 computes forces via a hierarchical multipole expansion that can optionally operate in a hybrid TreePM mode, combining Fourier particle-mesh (PM) techniques for long-range forces with a tree algorithm for short-range interactions.[^raw] Time integration uses a quasi-symplectic scheme supporting separate timesteps for long-range and short-range forces as well as individual adaptive short-range timesteps, while parallelisation relies on a space-filling-curve domain decomposition that keeps tree force errors independent of domain boundaries.[^raw] For hydrodynamics, the code adopts an entropy-conserving SPH formulation that evolves the entropic function $A \equiv P/\rho^\gamma$ alongside fully adaptive smoothing lengths defined by constant mass inside the kernel volume, paired with a signal-velocity artificial viscosity.[^raw]

## Key Claims & Measurements

- **Millennium simulation scale:** GADGET-2 executed the first cosmological N-body simulation with more than $10^{10}$ dark matter particles ($2160^3 \simeq 1.0078 \times 10^{10}$ particles in a $500\,h^{-1}{\rm Mpc}$ periodic box), achieving a homogeneous spatial dynamic range of $10^5$ per dimension in slightly under $350{,}000$ wall-clock hours on $512$ processors.[^raw]
- **Large cosmological SPH runs:** The code has also been applied to cosmological SPH simulations with radiative cooling and star formation exceeding $250$ million total particles.[^raw]
- **Weak-scaling benchmark:** Across five $\Lambda$CDM dark matter simulations increasing particle number from $10^6$ to $10^8$ (in steps of $\sim\sqrt{10}$) while doubling processor count per step at fixed mass resolution $10^9\,h^{-1}{\rm M}_\odot$ and softening $\epsilon = 5\,h^{-1}{\rm kpc}$ on IBM p690 systems, wall-clock time follows a power law with slope $n = 0.52$ (versus an ideal $n = 1 - \log 4 \simeq 0.4$ neglecting $\log N_{\rm part}$ factors and a $23\%$ timestep increase from S4 to S64).[^raw]
- **Per-particle CPU cost:** On high-end hardware at publication, GADGET-2 reaches a total CPU cost of roughly $10\,{\rm ms}$ per dark matter particle for cosmological structure formation evolved from high redshift to $z = 0$.[^raw]
- **Memory footprint:** Standard single-precision TreePM mode uses $20$ variables ($80$ bytes) per dark matter particle, $21$ additional variables ($84$ bytes) per SPH particle, $\sim 42$ bytes per particle for tree nodes (at $\sim 0.65$ nodes per particle), and up to $16$ bytes ($32$ bytes double-precision) per PM mesh cell; a lean version used for the Millennium run reduces storage to $40$ bytes per particle plus $\sim 40$ bytes per particle for the tree, yielding $\sim 80$ bytes per particle peak memory (fitting within $1\,{\rm TB}$ total memory).[^raw]
- **Gravitational softening equivalence:** Using the SPH spline kernel $W(|\vec{x}|, 2.8\epsilon)$ yields a zero-lag point-mass Newtonian potential of $-Gm/\epsilon$, matching a Plummer sphere of scale $\epsilon$.[^raw]

## Key Equations & Formalism

- **Comoving N-body Hamiltonian:**
  $$H = \sum_i \frac{\vec{p}_i^2}{2 m_i a(t)^2} + \frac{1}{2}\sum_{ij}\frac{m_i m_j \varphi(\vec{x}_i - \vec{x}_j)}{a(t)}$$
  where $\vec{x}_i$ are comoving coordinates, $\vec{p}_i = a^2 m_i \dot{\vec{x}}_i$ are canonical momenta, $a(t)$ is the Friedman-Lemaitre scale factor, and $\varphi(\vec{x})$ is the periodic peculiar interaction potential satisfying $\nabla^2\varphi(\vec{x}) = 4\pi G\left[-L^{-3} + \sum_{\vec{n}}\tilde{\delta}(\vec{x}-\vec{n}L)\right]$.[^raw]

- **SPH density and constant-mass adaptive smoothing length:**
  $$\rho_i = \sum_{j=1}^N m_j W(|\vec{r}_{ij}|, h_i), \qquad \frac{4\pi}{3} h_i^3 \rho_i = N_{\rm sph}\overline{m}$$
  where $\vec{r}_{ij} \equiv \vec{r}_i - \vec{r}_j$, $W(r,h)$ is the spline kernel (vanishing for $r > h$), $N_{\rm sph}$ is the typical number of smoothing neighbours, and $\overline{m}$ is an average particle mass.[^raw]

- **Entropy-conserving SPH equation of motion:**
  $$\frac{\mathrm{d}\vec{v}_i}{\mathrm{d}t} = -\sum_{j=1}^N m_j \left[ f_i \frac{P_i}{\rho_i^2} \nabla_i W_{ij}(h_i) + f_j \frac{P_j}{\rho_j^2} \nabla_i W_{ij}(h_j) \right]$$
  where $P_i = A_i \rho_i^\gamma$ is the particle pressure, $A_i \equiv P_i/\rho_i^\gamma$ is the entropic function (constant in shock-free adiabatic flow), $W_{ij}(h) = W(|\vec{r}_i-\vec{r}_j|, h)$, and $f_i = \left[1 + \frac{h_i}{3\rho_i}\frac{\partial \rho_i}{\partial h_i}\right]^{-1}$.[^raw]

- **Signal-velocity artificial viscosity and Courant timestep:**
  $$\Pi_{ij} = -\frac{\alpha}{2} \frac{\left[c_i + c_j - 3w_{ij}\right] w_{ij}}{\rho_{ij}}, \qquad \Delta t_i^{(\mathrm{hyd})} = \frac{C_{\rm courant}\, h_i}{\max_j (c_i + c_j - 3w_{ij})}$$
  where $w_{ij} = \vec{v}_{ij}\cdot\vec{r}_{ij}/|\vec{r}_{ij}|$ for approaching particles ($\vec{v}_{ij}\cdot\vec{r}_{ij} < 0$, and $0$ otherwise), $c_i$ is sound speed, $\rho_{ij}$ is the mean density, and $\alpha \simeq 0.5\text{--}1.0$ regulates viscosity strength.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a(t)$ | Cosmological scale factor | dimensionless |
| $\vec{x}_i$ | Comoving coordinate vector of particle $i$ | comoving length |
| $\vec{p}_i$ | Canonical momentum ($\vec{p}_i = a^2 m_i \dot{\vec{x}}_i$) | $\mathrm{mass} \cdot \mathrm{comoving\ length} / \mathrm{time}$ |
| $\varphi(\vec{x})$ | Periodic single-particle interaction potential | $\mathrm{specific\ energy} / \mathrm{mass}$ |
| $\epsilon$ | Comoving gravitational softening scale (spline $h = 2.8\epsilon$) | comoving length |
| $W(r, h)$ | Spline smoothing kernel (zero for $r > h$) | $\mathrm{length}^{-3}$ |
| $A_i$ | Entropic function ($A_i \equiv P_i/\rho_i^\gamma$) | $P / \rho^\gamma$ |
| $h_i$ | Adaptive SPH smoothing length of particle $i$ | length |
| $N_{\rm sph}$ | Typical number of SPH smoothing neighbours | dimensionless |
| $\Pi_{ij}$ | Artificial viscosity factor between particles $i$ and $j$ | $\mathrm{velocity}^2 / \mathrm{density}$ |
| $v_{ij}^{\rm sig}$ | Signal velocity between approaching SPH particles | velocity |
| $\Delta t_i^{(\mathrm{hyd})}$ | Courant-like hydrodynamical timestep | time |

## Data, Mocks & Tools Used

- [GADGET-2](../entities/gadget-2.md) — The TreeSPH simulation code developed, benchmarked, and publicly released in this work.[^raw]
- [Millennium Simulation](../entities/millennium.md) — $2160^3$-particle $\Lambda$CDM run in a $500\,h^{-1}{\rm Mpc}$ box executed with the lean memory version of GADGET-2.[^raw]

## Entities Mentioned

- [GADGET-2](../entities/gadget-2.md) — Subject simulation code of the paper.[^raw]
- **GADGET** (`entities/gadget`, candidate) — Original public predecessor code compared against GADGET-2.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Largest cosmological N-body run performed with GADGET-2 at publication.[^raw]
- **Virgo Consortium** (`entities/virgo-consortium`, candidate) — Collaboration behind the Millennium simulation.[^raw]
- **GRAPE** (`entities/grape`, candidate) — Custom-made direct-summation hardware noted in the context of collisional N-body systems and hybrid tree/TreePM schemes.[^raw]

## Concepts Covered

- **Smoothed Particle Hydrodynamics (SPH)** (`concepts/smoothed-particle-hydrodynamics`, candidate) — Entropy-conserving Lagrangian hydrodynamics formulation with adaptive smoothing lengths and signal-velocity artificial viscosity.[^raw]
- **TreePM Gravity Solver** (`concepts/treepm-gravity-solver`, candidate) — Hybrid short-range tree multipole expansion and long-range Fourier particle-mesh gravity solver.[^raw]
- **N-body Simulation** (`concepts/n-body-simulation`, candidate) — Collisionless dark matter and stellar dynamics solved in comoving coordinates.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Cited as a foundational cosmological simulation result on dark matter halo density profiles.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cited as a fundamental theoretical result enabled by cosmological N-body simulations.[^raw]

## Limitations & Caveats

- **Shock broadening and artificial viscosity:** Like other SPH methods, GADGET-2 relies on an artificial viscosity to inject entropy in shocks, broadening shock fronts over the SPH smoothing scale rather than resolving them as true discontinuities.[^raw]
- **Small-problem parallel scaling:** For small problem sizes where timesteps last fractions of a second and particle load per processor is low, strong scaling degrades significantly as processor count increases.[^raw]
- **PM communication overhead and imbalance:** Communication-intensive PM FFTs can degrade parallel efficiency on clusters without fast interconnects (seen in the S64 p690 run), and work-load balancing across processors can cause larger-than-average memory usage on individual processors.[^raw]
- **Collisionless vs. collisional accuracy:** Approximating gravitational forces to $\sim 1\%$ random error is acceptable for collisionless dynamics, whereas collisional systems such as star clusters may require direct summation.[^raw]

## Key Figures

- `fig10a.eps`, `fig10b.eps`, `fig11a.eps`, `fig11b.eps`, `fig11c.eps`, `fig11d.eps`, `fig12.eps`, `fig13a.eps`, `fig13b.eps`, `fig14.eps`, `fig15a.eps`, `fig15b.eps`, `fig15c.eps`, `fig15d.eps`, `fig15e.eps` — Extracted figure files present in the raw directory (corresponding to the truncated middle test-problem sections of the manuscript).[^raw]

[^raw]: Springel, Volker (2005). "The cosmological simulation code GADGET-2." 2005MNRAS.364.1105S.
