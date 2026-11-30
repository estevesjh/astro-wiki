---
type: Source
title: "ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation"
description: "Introduces ULULA, a pure-Python 2D hydrodynamics and gravity code in under 800 active lines implementing a modular MUSCL-Hancock finite-volume solver for teaching and numerical experimentation."
tags: ["computational-astrophysics", "hydrodynamics", "numerical-methods"]
aliases: ["2025arXiv250520399D", "2505.20399"]
bibcode: "2025arXiv250520399D"
arxiv: "2505.20399"
doi: "10.48550/arXiv.2505.20399"
year: 2025
first_author: "Diemer, Benedikt"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025arXiv250520399D"
sources:
  - id: "raw"
    resource: "../../raw/2025arXiv250520399D"
    title: "ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation"
    author: "human:diemer"
    last_modified: "2025-01-01T00:00:00Z"
---

# Diemer (2025): ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation

## Summary
**ULULA** (`entities/ulula`, candidate) is an open-source, pure-Python 2D (and 1D) hydrodynamics and gravity code designed specifically for classroom instruction and rapid numerical experimentation.[^raw] Production astrophysical hydrodynamics codes often obscure the underlying physics behind adaptive mesh refinement, parallelization, compiled C/Fortran dependencies, and complex I/O, while simple finite-differencing schemes fail to maintain positivity or conserve mass.[^raw] **ULULA** (`entities/ulula`, candidate) bridges this gap by fitting its entire solver framework into a single Python file of fewer than $800$ active lines, relying solely on [NumPy](../entities/numpy.md) without requiring compilation or libraries such as `jax` or `numba`.[^raw]

The code solves the compressible, inviscid Euler equations with optional self-gravity (via the Poisson equation) or user-defined fixed gravitational potentials on uniform Cartesian grids.[^raw] It implements a dimensionally split Godunov finite-volume scheme using Strang ($x$-$y$-$y$-$x$) sweeps, with interchangeable components including HLL and HLLC Riemann solvers, constant or piecewise-linear spatial reconstruction (MinMod, van Leer, and MC slope limiters), first-order Euler or second-order MUSCL-Hancock time integration (in both conserved and primitive formulations), and ideal gas or isothermal (barotropic) equations of state.[^raw] Pre-implemented 2D test problems—including 2D advection, Kelvin-Helmholtz instability, cloud crushing, Sedov-Taylor blast waves, the Gresho vortex, Rayleigh-Taylor instability, tidal disruption, a Keplerian disk, and self-gravitating mergers—demonstrate nearly second-order convergence and linear scaling with cell count on a standard laptop.[^raw]

## Key Claims & Measurements
- The entire **ULULA** (`entities/ulula`, candidate) hydrodynamics solver framework fits into a single pure-Python file with fewer than $800$ active lines of code.[^raw]
- Conservation of mass, momentum, and energy is obeyed to machine precision in setups without gravity (excluding outflow boundaries, which violate all conservation laws, and wall boundaries, which violate momentum conservation).[^raw]
- In convergence tests (Gresho vortex, 1D sine wave advection, and free-fall, normalized at $N_{\rm cells} = 64$), **ULULA** (`entities/ulula`, candidate) achieves a convergence rate in the $L_1$ fractional density error slightly shallower than $N^{-2}$, approaching second-order accuracy even with gravitational source terms.[^raw]
- In a 2D advection test ($v_x = 0.5$, $v_y = 0.4$ over $\sim 550$ timesteps), combining the HLLC Riemann solver with the MC slope limiter and Hancock time interpolation restores stability and yields the sharpest preservation of a dense gas blob compared to diffusive first-order HLL/Euler schemes.[^raw]
- Benchmarked on a 2025 MacBook Pro, **ULULA** (`entities/ulula`, candidate) exhibits a Python framework overhead of $\sim 2 \times 10^{-4}\ \mathrm{s}$ per timestep in 2D ($\sim 5000$ timesteps per second) and scales linearly at $\sim 4 \times 10^{-7}\ \mathrm{s}$ per cell ($\sim 0.4\ \mathrm{s}$ per million cells) in 2D and $\sim 2 \times 10^{-7}\ \mathrm{s}$ per cell in 1D.[^raw]

## Key Equations & Formalism
- **Compressible Euler equations with gravity** (conservation of mass, momentum, and total energy):
  $$\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho \mathbf{v}) = 0, \qquad \frac{\partial (\rho \mathbf{v})}{\partial t} + \nabla \cdot \left( \rho \mathbf{v} \otimes \mathbf{v} + \mathbf{I} P \right) = -\rho \nabla \Phi, \qquad \frac{\partial E}{\partial t} + \nabla \cdot \left([E + P] \mathbf{v} \right) = \rho \frac{\partial \Phi}{\partial t}$$
  where $\rho$ is mass density, $\mathbf{v} = (v_x, v_y)$ is the 2D velocity vector, $P$ is thermal pressure, $E = \rho(\mathbf{v}^2 / 2 + \varepsilon + \Phi)$ is total energy per unit volume, $\varepsilon$ is internal energy per unit mass, and $\Phi$ is the gravitational potential.[^raw]
- **Ideal gas equation of state and sound speed**:
  $$P = n k_{\rm B} T = \frac{\rho k_{\rm B} T}{\mu m_{\rm p}} = \rho \varepsilon (\gamma - 1), \qquad c_{\rm s} = \sqrt{\frac{\gamma P}{\rho}}$$
  where $n$ is number density, $k_{\rm B}$ is the Boltzmann constant, $T$ is temperature, $\mu$ is mean particle mass in proton masses $m_{\rm p}$, and $\gamma$ is the adiabatic index (for an isothermal gas, $c_{\rm s} = \sqrt{P/\rho}$).[^raw]
- **Poisson equation for self-gravity**:
  $$\nabla^2 \Phi = 4 \pi G \rho$$
  where $G$ is the gravitational constant.[^raw]
- **Discretized 2D Godunov update and CFL timestep**:
  $$\mathbf{U}_{ij}^{n+1} = \mathbf{U}_{ij}^n + \frac{\Delta t}{\Delta x} \left( \mathbf{F}_{i-1/2}^{n+1/2} - \mathbf{F}_{i+1/2}^{n+1/2} \right) + \frac{\Delta t}{\Delta x} \left( \mathbf{F}_{j-1/2}^{n+1/2} - \mathbf{F}_{j+1/2}^{n+1/2} \right) + \Delta t\,\mathbf{S}_{ij}^{n+1/2}, \qquad \Delta t = \alpha_{\rm CFL} \frac{\Delta x}{c_{\rm max}}$$
  where $\mathbf{U}_{ij}$ is the vector of conserved quantities, $\mathbf{F}$ are interface fluxes, $\mathbf{S}_{ij}^{n+1/2} \approx \frac{1}{2}(\mathbf{S}_{ij}^n + \mathbf{S}_{ij}^{n+1})$ are time-centered source terms, $\Delta x$ is cell width, $0 \le \alpha_{\rm CFL} \le 1$ is the CFL number, and $c_{\rm max} \equiv \max(|v_x| + c_{\rm s}, |v_y| + c_{\rm s})$.[^raw]
- **HLL approximate Riemann flux**:
  $$\mathbf{F}_{i\pm1/2}^{\rm HLL} = \begin{cases} \mathbf{F}_{\rm L} & S_{\rm L} \ge 0 \\ \dfrac{S_{\rm R} \mathbf{F}_{\rm L} - S_{\rm L} \mathbf{F}_{\rm R} + S_{\rm L} S_{\rm R} (\mathbf{U}_{\rm R} - \mathbf{U}_{\rm L})}{S_{\rm R} - S_{\rm L}} & \text{otherwise} \\ \mathbf{F}_{\rm R} & S_{\rm R} \le 0 \end{cases}$$
  where $\mathbf{F}_{\rm L} \equiv \mathbf{F}(\mathbf{U}_{\rm L})$, $\mathbf{F}_{\rm R} \equiv \mathbf{F}(\mathbf{U}_{\rm R})$, $S_{\rm L} \equiv v_{\rm L} - c_{\rm s}$, and $S_{\rm R} \equiv v_{\rm R} + c_{\rm s}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho$ | Fluid mass density | mass $\times$ length$^{-3}$ (code units) |
| $\mathbf{v} = (v_x, v_y)$ | 2D fluid velocity vector | length $\times$ time$^{-1}$ |
| $P$ | Thermal gas pressure | force $\times$ length$^{-2}$ |
| $\varepsilon$ | Specific internal energy per unit mass | energy $\times$ mass$^{-1}$ |
| $E$ | Total energy density, $\rho(\mathbf{v}^2/2 + \varepsilon + \Phi)$ | energy $\times$ volume$^{-1}$ |
| $\Phi$ | Gravitational potential | energy $\times$ mass$^{-1}$ |
| $\gamma$ | Adiabatic index of an ideal gas | dimensionless |
| $c_{\rm s}$ | Adiabatic ($\sqrt{\gamma P/\rho}$) or isothermal ($\sqrt{P/\rho}$) sound speed | length $\times$ time$^{-1}$ |
| $\mathbf{U}, \mathbf{V}$ | Vectors of conserved and primitive fluid variables | mixed code units |
| $\mathbf{F}(\mathbf{U}), \mathbf{S}$ | Hydrodynamic flux vector and gravitational source vector | mixed code units |
| $\Delta x, \Delta t$ | Uniform grid cell size and integration timestep | length, time |
| $\alpha_{\rm CFL}$ | Courant-Friedrichs-Lewy (CFL) stability number ($0 \le \alpha_{\rm CFL} \le 1$) | dimensionless |

## Data, Mocks & Tools Used
- **ULULA** (`entities/ulula`, candidate) — Core 2D pure-Python hydrodynamics and gravity solver introduced and benchmarked in this paper.[^raw]
- [NumPy](../entities/numpy.md) — Sole runtime dependency for vectorized C-backed array operations.[^raw]
- [SciPy](../entities/scipy.md) — Scientific Python library used in supporting routines.[^raw]
- **Matplotlib** (`entities/matplotlib`, candidate) — Plotting library used for visualizing simulation outputs and diagnostic figures.[^raw]
- **Gandalf** (`entities/gandalf`, candidate) — Source from which the exact analytical Sedov-Taylor explosion solution was adapted.[^raw]

## Entities Mentioned
- **ULULA** (`entities/ulula`, candidate) — Ultra-lightweight 2D hydrodynamics and gravity code presented in this work.[^raw]
- **Pyro** (`entities/pyro`, candidate) — Pedagogical Python hydrodynamics code with a broader set of problem-specific solvers and JIT acceleration, contrasted with **ULULA** (`entities/ulula`, candidate).[^raw]
- **PySPH** (`entities/pysph`, candidate) — Production-level compiled Python smoothed-particle hydrodynamics code.[^raw]
- **Dedalus** (`entities/dedalus`, candidate) — Production-level compiled Python spectral PDE solver.[^raw]
- **Gandalf** (`entities/gandalf`, candidate) — Hydrodynamics code providing the adapted exact Sedov-Taylor solution.[^raw]
- [NumPy](../entities/numpy.md) — Array computing library underlying **ULULA** (`entities/ulula`, candidate).[^raw]
- [SciPy](../entities/scipy.md) — Supporting scientific Python library.[^raw]
- **Matplotlib** (`entities/matplotlib`, candidate) — Visualization library used by **ULULA** (`entities/ulula`, candidate).[^raw]

## Concepts Covered
- **Hydrodynamics** (`concepts/hydrodynamics`, candidate) — Numerical solution of compressible, inviscid fluid dynamics for teaching and experimentation.[^raw]
- **Euler Equations** (`concepts/euler-equations`, candidate) — Conservation laws for mass, momentum, and total energy with gravitational source terms.[^raw]
- **Godunov Finite-Volume Scheme** (`concepts/godunov-scheme`, candidate) — Conservative cell-interface flux-differencing method using dimensionally split Strang sweeps.[^raw]
- **MUSCL-Hancock Scheme** (`concepts/muscl-hancock-scheme`, candidate) — Second-order spatial reconstruction (MinMod, van Leer, MC limiters) paired with half-step time interpolation.[^raw]
- **Riemann Solver** (`concepts/riemann-solver`, candidate) — Approximate HLL and HLLC solvers for computing fluxes across cell-interface discontinuities.[^raw]
- **Courant-Friedrichs-Lewy (CFL) Condition** (`concepts/cfl-condition`, candidate) — Causal timestep constraint $\Delta t = \alpha_{\rm CFL} \Delta x / c_{\rm max}$ with retry logic for split sweeps.[^raw]
- **Kelvin-Helmholtz Instability** (`concepts/kelvin-helmholtz-instability`, candidate) — Implemented 2D shear-layer instability benchmark.[^raw]
- **Rayleigh-Taylor Instability** (`concepts/rayleigh-taylor-instability`, candidate) — Implemented 2D buoyancy-driven instability benchmark.[^raw]

## Limitations & Caveats
- Restricted to 1D and 2D uniform Cartesian grids; spherical, cylindrical, and 3D geometries are not implemented.[^raw]
- Neglects physical viscosity, radiative cooling, magnetohydrodynamics (MHD), and 3D turbulence (MHD and turbulence are noted as behaving intrinsically differently in 3D).[^raw]
- Runs on a single CPU without MPI or multi-node parallelization, limiting execution speed to [NumPy](../entities/numpy.md) array performance.[^raw]
- Maximum order of accuracy is second-order (MUSCL-Hancock); higher-order schemes such as piecewise-parabolic method (PPM) or Runge-Kutta integrators are left for future extension.[^raw]
- Strict conservation laws are violated in setups with gravity (due to source terms), outflow boundaries (mass, momentum, energy), or wall boundaries (momentum).[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Diemer, Benedikt (2025). "ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation." 2025arXiv250520399D.
