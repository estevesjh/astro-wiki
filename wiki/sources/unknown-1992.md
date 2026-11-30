---
type: Source
title: "Dark Halos Formed via Dissipationless Collapse. I. Shapes and Alignment of Angular Momentum"
description: "High-resolution parallel N-body simulations of dissipationless gravitational collapse show that dark matter halos are predominantly triaxial and nearly prolate, supported by anisotropic velocity dispersion with angular momentum tending to align with the minor axis."
tags: ["cosmology", "dark-matter-halos", "n-body-simulations"]
aliases: ["1992ApJ...399..405W"]
bibcode: "1992ApJ...399..405W"
arxiv: ""
doi: ""
year: 1992
first_author: "Unknown"
journal: "ApJ"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1992ApJ...399..405W"
sources:
  - id: "raw"
    resource: "../../raw/1992ApJ...399..405W"
    title: "Dark Halos Formed via Dissipationless Collapse. I. Shapes and Alignment of Angular Momentum"
    author: "human:unknown"
    last_modified: "1992-01-01T00:00:00Z"
---

# Unknown (1992): Dark Halos Formed via Dissipationless Collapse. I. Shapes and Alignment of Angular Momentum

## Summary

This paper investigates the three-dimensional shapes and angular momentum alignment of Galactic dark matter halos formed via dissipationless gravitational collapse in an Einstein-deSitter ($\Omega = 1$) universe.[^raw] Using a parallelized version of the Barnes-Hut hierarchical treecode on distributed-memory supercomputers, the authors evolve 10 cosmological simulations with $\approx 1.1 \times 10^6$ particles each inside an expanding spherical volume of comoving radius $5\ \mathrm{Mpc}$ ($400\ \mathrm{Mpc}^3$ slice, total mass $3.5 \times 10^{13}\ M_\odot$, assuming $h = 0.5$).[^raw] Initial conditions span scale-free Gaussian power laws $P(k) \propto k^n$ ($n = -2, -1, 0, 1$), low-pass filtered spectra, and a double power law, yielding a statistical sample of 781 relaxed, virialized halos ($\delta\rho/\rho \approx 180$) with $> 1000$ particles each (and $> 50{,}000$ particles in the largest halos).[^raw]

Halo shapes are measured independently at radii of $10$, $20$, and $40\ \mathrm{kpc}$ using an iterative ellipsoidal isodensity shell method based on the normalized inertia tensor, avoiding the artificial radial correlations and core-clump biases of enclosed-volume methods.[^raw] Across all initial power spectra, halos are typically triaxial spheroids that are more often prolate than oblate, with shapes supported by anisotropic velocity dispersion rather than rotation (spin parameter $\lambda \sim 0.05$).[^raw] Despite the low rotational support, the total angular momentum vector exhibits a significant tendency to align with the minor axis of the density distribution, and both halo shape and axis orientation remain coherent across the virialized region.[^raw]

## Key Claims & Measurements

- **Simulation suite & resolution:** 10 simulations with $\approx 1.1 \times 10^6$ particles each, physical Plummer softening $\epsilon = 5\ \mathrm{kpc}$ (with $\epsilon = 1\ \mathrm{kpc}$ also tested), and $600\text{--}900$ time steps (plus one $\sim 5000$-step run on the 512-processor Intel Delta), producing 781 relaxed halos with $> 1000$ particles (after rejecting $\sim 30\%$ of halos with companions $m > 6 \times 10^{11}\ M_\odot$ within $100\ \mathrm{kpc}$).[^raw]
- **Parallel code performance:** The modified Barnes-Hut treecode with face-distance tolerance $\theta_{fd} = 1.4$ (equivalent to $\theta \approx 0.65$) and quadrupole interactions achieves $\sim 15\%$ parallel overhead on 512 processors and sustained speeds of $300\text{--}900\ \mathrm{MFLOPS}$ ($4000\ \mathrm{MFLOPS}$ on the Intel Delta).[^raw]
- **Prolate triaxiality:** About $2/3$ of the halos lie below $\epsilon_1 = \epsilon_2$ (where $\epsilon_1 = 1 - b/a$ and $\epsilon_2 = 1 - c/b$), and the triaxiality parameter $T = (a^2 - b^2)/(a^2 - c^2)$ shows that halos are predominantly nearly prolate ($2/3 < T < 1$) with very few nearly oblate ($0 < T < 1/3$).[^raw]
- **Radial alignment coherence:** Ellipsoidal isodensity contours measured independently at $10$, $20$, and $40\ \mathrm{kpc}$ maintain their shape and orientation, with most halos having $\cos\phi > 0.95$ (axes aligned within $20^\circ$).[^raw]
- **Rotational support & alignment:** Halos have low spin ($\lambda \sim 0.05$) and are supported by anisotropic velocity dispersion, yet their total angular momentum vector preferentially aligns with the minor axis of the density distribution.[^raw]
- **Insensitivity to initial conditions & softening dependence:** Halo shapes show little or no dependence on the initial power spectrum $P(k)$, whereas reducing the softening length to $\epsilon = 1\ \mathrm{kpc}$ makes halos less prolate at small radii.[^raw]
- **Shape measurement accuracy:** On test isothermal halos, the iterative ellipsoidal shell method recovers axis orientations with high accuracy, while axial ratios have a systematic error of $\sim 10\%$ toward less extreme ratios.[^raw]

## Key Equations & Formalism

- **Initial power spectrum:**
  $$P(k) \propto k^n \quad \{n = -2, -1, 0, 1\}$$
  where $k$ is the comoving wavenumber and $n$ is the spectral index (supplemented by low-pass filtered $n = 0, 1$ spectra with $k > 16$ suppressed and a broken power law transitioning from $n = 1$ to $n = -2$ at $2\pi/k_b \approx 1.5\ \mathrm{Mpc}$).[^raw]
- **Plummer force-softening kernel:**
  $$\phi = \frac{G M m}{\sqrt{r^2 + \epsilon^2}}$$
  where $\epsilon$ is the physical softening length (typically $5\ \mathrm{kpc}$), $r$ is the particle separation, and $M, m$ are particle masses.[^raw]
- **Normalized inertia tensor for ellipsoidal shells:**
  $$M_{ij} = \sum m x_i x_j$$
  where $x_i$ are the components of the unit vector parallel to the particle radius vector, weighting each particle equally regardless of distance within the shell.[^raw]
- **Shell convergence criterion:**
  $$\sum m \left(\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2}\right) < \text{tol}$$
  where $a, b, c$ are the major, intermediate, and minor axes of the fixed-volume ellipsoid $V = (4\pi/3)abc$.[^raw]
- **Triaxiality parameter:**
  $$T = \frac{a^2 - b^2}{a^2 - c^2}$$
  where $T = 1$ denotes a purely prolate halo ($b = c$) and $T = 0$ denotes a purely oblate halo ($a = b$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N$ | Total number of simulation particles | dimensionless ($\approx 1.1 \times 10^6$) |
| $\epsilon$ | Plummer gravitational force softening length | $\mathrm{kpc}$ (physical coordinates, typically $5\ \mathrm{kpc}$) |
| $\theta_{fd}$ | Treecode face-distance cell-opening tolerance parameter | dimensionless ($\theta_{fd} = 1.4$) |
| $P(k)$ | Initial matter power spectrum | comoving ($\propto k^n$) |
| $n$ | Power-law spectral index of initial fluctuations | dimensionless ($-2, -1, 0, 1$) |
| $h$ | Dimensionless Hubble parameter | $H_0 = 100\,h\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ ($h = 0.5$) |
| $\delta\rho/\rho$ | Matter density contrast / overdensity | dimensionless (virial threshold $\approx 180$) |
| $M_{ij}$ | Normalized inertia tensor | mass-weighted unit-vector sum |
| $a, b, c$ | Major, intermediate, and minor ellipsoid axes | $\mathrm{kpc}$ ($a \ge b \ge c$) |
| $\epsilon_1, \epsilon_2$ | Principal-axis ellipticity ratios | $\epsilon_1 = 1 - b/a$, $\epsilon_2 = 1 - c/b$ |
| $T$ | Halo triaxiality parameter | $(a^2 - b^2)/(a^2 - c^2)$, dimensionless |
| $\phi$ | Angle between axis vectors at different radii | degrees / $\cos\phi$ |
| $\lambda$ | Dimensionless halo spin parameter | dimensionless ($\sim 0.05$) |

## Data, Mocks & Tools Used

- **Parallel Barnes-Hut Treecode** (`entities/barnes-hut-treecode`, candidate) — Modified hierarchical $N$-body treecode with face-distance opening criterion $\theta_{fd} = 1.4$ and irregular rectangular domain decomposition for load balancing.[^raw]
- **Distributed-Memory Parallel Supercomputers** (`entities/parallel-supercomputers`, candidate) — 64-processor Caltech/JPL Mark III hypercube, 1024-processor nCUBE/2 (Sandia), 64-processor Intel iPSC/860 (Caltech), and 512-processor Intel Delta.[^raw]
- **Acceleration-Sorted Halo Finder** (`entities/acceleration-halo-finder`, candidate) — Custom single-pass halo finder identifying density maxima via sorted particle accelerations and refining centers to the local potential minimum.[^raw]

## Entities Mentioned

- **Parallel Barnes-Hut Treecode** (`entities/barnes-hut-treecode`, candidate) — $O(N \log N)$ gravitational $N$-body solver used for all 10 simulations.[^raw]
- **nCUBE/2** (`entities/ncube-2`, candidate) — 1024-processor parallel supercomputer at Sandia National Laboratories used for production runs.[^raw]
- **Intel iPSC/860 & Intel Delta** (`entities/intel-delta`, candidate) — 64-processor (Caltech) and 512-processor parallel computers used for simulations and timing benchmarks.[^raw]
- **Caltech/JPL Mark III Hypercube** (`entities/mark-iii-hypercube`, candidate) — 64-processor hypercube used for treecode runs.[^raw]

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Empirical mass distribution of identified halos spanning $3 \times 10^9\ M_\odot$ (100 particles) to $\sim 10^5$ particles in the $n=-1$ runs.[^raw]
- **Dissipationless Gravitational Collapse** (`concepts/dissipationless-collapse`, candidate) — Collisionless dark matter structure formation from Gaussian initial perturbations without gas dynamics.[^raw]
- **Halo Triaxiality** (`concepts/halo-triaxiality`, candidate) — Three-dimensional ellipsoidal shapes ($a, b, c$ and $T$) of virialized dark matter halos.[^raw]
- **Halo Spin Parameter** (`concepts/halo-spin-parameter`, candidate) — Dimensionless angular momentum parameter ($\lambda \sim 0.05$) and its alignment with the halo minor axis.[^raw]
- **Velocity Dispersion Anisotropy** (`concepts/velocity-dispersion-anisotropy`, candidate) — Dynamical support mechanism maintaining triaxial halo shapes.[^raw]

## Limitations & Caveats

- **Dissipationless approximation:** The simulations neglect baryonic gas dynamics and cooling, serving as a collisionless baseline for future smoothed particle hydrodynamics (SPH) comparisons.[^raw]
- **Softening & discreteness:** Structures smaller than a few times $\epsilon$ ($5\ \mathrm{kpc}$) cannot be accurately resolved, limiting "soft core" measurements, while decreasing $\epsilon$ to $1\ \mathrm{kpc}$ alters inner halo prolateness and risks two-body discreteness diffusion.[^raw]
- **Boundary & companion cuts:** Vacuum boundary conditions require excluding an outer $\approx 1.5\ \mathrm{Mpc}$ buffer, and $\sim 30\%$ of halos are excluded from shape analysis due to massive companions ($m > 6 \times 10^{11}\ M_\odot$) within $100\ \mathrm{kpc}$, preventing fits beyond $40\ \mathrm{kpc}$.[^raw]
- **Shape-fitting bias:** The iterative ellipsoidal shell method exhibits a $\sim 10\%$ systematic error toward less extreme axial ratios on test isothermal halos.[^raw]

## Key Figures

- `fig_01.jpg` — Initial power spectra for the scale-free runs ($n = -2, -1, 0, 1$; left) and the low-pass and double power-law runs (right) across comoving wavenumbers $k = 2\text{--}64$.[^raw]
- `fig_02.jpg` — Halo-finding algorithm demonstrated on a $10\ \mathrm{Mpc} \times 10\ \mathrm{Mpc}$ projection of an $n=-1$ run, with circles indicating $\delta\rho/\rho \approx 100$.[^raw]
- `fig_03.jpg` — Halo mass distribution (in $10^{10}\ M_\odot$) for the three combined $n=-1$ simulations from 100 to $\sim 100{,}000$ particles.[^raw]
- `fig_04.jpg` — Example halo (Fig. 4a) showing particle projections at $50, 100, 200\ \mathrm{kpc}$ scales, 2D elliptical contours ($10\text{--}60\ \mathrm{kpc}$), 3D ellipsoidal fits, and angular momentum vectors in $10\ \mathrm{kpc}$ shells.[^raw]
- `fig_05.jpg` — Second example halo (Fig. 4b) showing multi-scale projections, ellipsoidal fits, and angular momentum alignment.[^raw]
- `fig_06.jpg` — Third example halo (Fig. 4c) showing multi-scale projections, ellipsoidal fits, and angular momentum alignment.[^raw]
- `fig_07.jpg` — Alignment of ellipsoidal isodensity axes ($\cos\phi$) between $10, 20,$ and $40\ \mathrm{kpc}$ (Fig. 5a).[^raw]
- `fig_08.jpg` — Companion panel for ellipsoidal axis alignment across radii (Fig. 5b).[^raw]
- `fig_09.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]
- `fig_10.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]
- `fig_11.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]
- `fig_12.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]
- `fig_13.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]
- `fig_14.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]
- `fig_15.jpg` — Additional extracted figure plate from the paper (corresponding to the shape, axial-ratio, or triaxiality distributions discussed in §3.1).[^raw]

[^raw]: Unknown (1992). "Dark Halos Formed via Dissipationless Collapse. I. Shapes and Alignment of Angular Momentum." 1992ApJ...399..405W.
