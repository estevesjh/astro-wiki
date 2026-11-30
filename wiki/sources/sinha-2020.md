---
type: Source
title: "CORRFUNC - a suite of blazing fast correlation functions on the CPU"
description: "Presents Corrfunc, an OpenMP-parallel, SIMD-vectorized C and Python software suite for computing 2-D and 3-D galaxy two-point correlation functions in simulation and on-sky coordinates."
tags: ["large-scale-structure", "numerical-methods", "correlation-functions"]
aliases: ["2020MNRAS.491.3022S", "1911.03545"]
bibcode: "2020MNRAS.491.3022S"
arxiv: "1911.03545"
doi: "10.48550/arXiv.1911.03545"
year: 2020
first_author: "Sinha, Manodeep"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.491.3022S"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.491.3022S"
    title: "CORRFUNC - a suite of blazing fast correlation functions on the CPU"
    author: "human:sinha"
    last_modified: "2020-01-01T00:00:00Z"
---

# Sinha (2020): CORRFUNC - a suite of blazing fast correlation functions on the CPU

## Summary
The two-point correlation function (2PCF) is a primary statistical tool for quantifying the spatial distribution of galaxies, encoding information on both cosmology and the galaxy-halo connection.[^raw] Because a brute-force pair count scales as $\mathcal{O}(N_{\mathrm{part}}^2)$, computing the 2PCF for modern and upcoming surveys containing millions to billions of galaxies—or running $\gtrsim 10^5$ realizations inside a Bayesian MCMC analysis—creates a severe computational bottleneck.[^raw]

To address this bottleneck, the author presents **Corrfunc** (`v2.0.0`, with notes on `v2.3.0`), an open-source, `ISO/IEC 9899:1999`-compliant C package with Python 2 and Python 3 wrappers and OpenMP shared-memory parallelization.[^raw] Corrfunc provides four routines for simulated galaxies in Cartesian coordinates (`theory`: $\xi(r)$, `DD(r)`, `DDrppi`, and $w_p(r_p)$) and two routines for observed or mock galaxies on the sky (`mocks`: `DDrppi_mocks` in $\mathrm{RA}, \mathrm{DEC}, cz$ and `DDtheta_mocks` in $\mathrm{RA}, \mathrm{DEC}$).[^raw]

Corrfunc achieves high performance by combining algorithmic domain partitioning with CPU hardware co-design.[^raw] It partitions the volume into 3-D spatial or angular cells so that pairs are only searched across neighboring cells within $r_{\max}$, stores particles contiguously and in sorted order within cells to enable trigonometric short-circuiting, uses explicit SIMD vector intrinsics to evaluate multiple pairs simultaneously, and avoids expensive `sqrt` or `arccos` calls and frequent sequential histogram updates.[^raw]

## Key Claims & Measurements
- Brute-force 2PCF pair counting scales as $\mathcal{O}(N_{\mathrm{part}}^2)$, requiring $10^{12}$ separation evaluations for $10^6$ galaxies; inside an MCMC requiring $\gtrsim 10^5$ iterations, even a 5-minute 2PCF evaluation would take $\gtrsim 1$ year.[^raw]
- Corrfunc can compute a typical projected two-point correlation function $w_p(r_p)$ for $\sim 1$ million galaxies within a few seconds on a single thread.[^raw]
- In multi-threaded benchmarks (24 threads) against `swot` (run in `auto_3D` mode with `-O3` and randoms reduced by a factor of 100), Corrfunc achieves a speed-up of $9.3$–$13000\times$ across tested particle counts.[^raw]
- In both single-threaded and 24-thread benchmarks, Corrfunc is faster than the other tested public correlation function codes across moderate to high particle loads, except at low particle numbers ($\lesssim 10^5$) where `mlpack` and `CUTE` can outperform Corrfunc in absolute runtimes of fractions of a second.[^raw]
- Corrfunc (`v2.0.0`) implements six core pair-counting/correlation routines (`DD`, `DDrppi`, `wp`, `xi` under `theory/`, and `DDrppi_mocks`, `DDtheta_mocks` under `mocks/`), each verified by automated tests against known-correct pair counts from brute-force or external codes.[^raw]

## Key Equations & Formalism
- Spatial and angular two-point correlation functions:
  $$dP = n_g(r)\left[1 + \xi(r)\right] dV, \qquad dP = \mathcal{N}_g(\theta)\left[1 + \omega(\theta)\right] d\Omega$$
  where $dP$ is the excess probability of finding a galaxy pair, $n_g(r)$ and $\mathcal{N}_g(\theta)$ are the mean galaxy densities at separation $r$ or $\theta$, and $dV$ and $d\Omega$ are the differential volume and solid angle elements.[^raw]
- Projected two-point correlation function $w_p(r_p)$:
  $$w_p(r_p) = \int_{-\infty}^{\infty} \xi(r_p, \pi)\,d\pi \approx 2 \int_{0}^{\pi_{\max}} \xi(r_p, \pi)\,d\pi$$
  where $\xi(r_p, \pi)$ is the 2-D correlation function in projected separation $r_p$ and line-of-sight separation $\pi$, and $\pi_{\max}$ (typically $40$–$80\,\mathrm{Mpc}$) is the finite integration limit chosen to remove peculiar velocity distortions while limiting survey edge effects.[^raw]
- Natural 2PCF estimator:
  $$1 + \xi(r) = \frac{DD(r)}{RR(r)}$$
  where $DD(r)$ and $RR(r)$ are the galaxy-galaxy and random-random pair counts in the separation bin $[r - dr/2, r + dr/2)$.[^raw]
- 3-D Euclidean pair separation metric:
  $$d_{ij}^2 = (x_i - x_j)^2 + (y_i - y_j)^2 + (z_i - z_j)^2$$
  used to map particle pairs to histogram bin indices without taking unnecessary square roots.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi(r)$ | Spatial two-point correlation function | dimensionless |
| $\omega(\theta)$ | Angular two-point correlation function | dimensionless |
| $\xi(r_p, \pi)$ | 2-D correlation function in projected and line-of-sight separation | dimensionless |
| $w_p(r_p)$ | Projected two-point correlation function | $\mathrm{Mpc}$ (integrated over $\pi$) |
| $r_p$ | Projected separation perpendicular to the line of sight | $\mathrm{Mpc}$ |
| $\pi$ | Line-of-sight separation | $\mathrm{Mpc}$ |
| $\pi_{\max}$ | Finite upper line-of-sight integration limit for $w_p(r_p)$ | $\mathrm{Mpc}$ ($40$–$80\,\mathrm{Mpc}$) |
| $\theta$ | Angular separation on the sky | degrees / radians |
| $n_g(r)$ | Mean spatial number density of galaxies | $\mathrm{volume}^{-1}$ |
| $\mathcal{N}_g(\theta)$ | Mean angular surface density of galaxies | $\mathrm{solid\ angle}^{-1}$ |
| $DD(r), RR(r)$ | Galaxy-galaxy and random-random pair counts in bin $[r - dr/2, r + dr/2)$ | dimensionless |
| $N_{\mathrm{part}}$ | Number of input galaxies/particles | dimensionless |
| $r_{\max}$ | Maximum pair separation scale searched | $\mathrm{Mpc}$ / separation units |
| $\mathcal{L}$ | Spatial extent of the dataset | $\mathrm{Mpc}$ / spatial units |

## Data, Mocks & Tools Used
- [Corrfunc](../entities/corrfunc.md) — The primary C/Python OpenMP-parallel correlation function package presented and benchmarked (`v2.0.0`, with notes on `v2.3.0`).[^raw]
- [TreeCorr](../entities/treecorr.md) — Public astronomical correlation function code referenced for context and code comparison.[^raw]
- **CUTE** (`entities/cute`, candidate) — Public astronomical correlation function code benchmarked against Corrfunc.[^raw]
- **swot** (`entities/swot`, candidate) — Public correlation function code benchmarked in 24-thread `auto_3D` mode against Corrfunc.[^raw]
- **mlpack** (`entities/mlpack`, candidate) — High-performance computing library benchmarked against Corrfunc.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Current galaxy survey with millions of galaxies motivating fast 2PCF tools.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Upcoming spectroscopic survey targeting tens of millions of galaxies.[^raw]
- [Euclid](../entities/euclid.md) — Upcoming space-based galaxy survey probing large volumes.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming survey (referred to as Large Synoptic Survey Telescope) targeting up to billions of galaxies.[^raw]
- [TreeCorr](../entities/treecorr.md) — Astronomical correlation function code.[^raw]
- [Corrfunc](../entities/corrfunc.md) — Subject software package.[^raw]
- **CUTE** (`entities/cute`, candidate) — Astronomical correlation function code.[^raw]
- **swot** (`entities/swot`, candidate) — Astronomical correlation function code.[^raw]
- **mlpack** (`entities/mlpack`, candidate) — HPC correlation/machine-learning library.[^raw]

## Concepts Covered
- **Two-Point Correlation Function (2PCF)** (`concepts/two-point-correlation-function`, candidate) — Core spatial $\xi(r)$ and angular $\omega(\theta)$ clustering statistics.[^raw]
- **Projected Two-Point Correlation Function** (`concepts/projected-correlation-function`, candidate) — Line-of-sight integrated statistic $w_p(r_p)$ mitigating peculiar velocity effects.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Line-of-sight smearing from galaxy peculiar velocities motivating $\xi(r_p, \pi)$ and $w_p(r_p)$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation requiring $\gtrsim 10^5$ 2PCF evaluations on simulated catalogs.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Cosmological application of the 2PCF cited in the introduction.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Halo clustering application of the 2PCF cited in the introduction.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Clustering-based redshift validation application cited in the introduction.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy-halo connection modeling probed by small- and large-scale 2PCFs.[^raw]

## Limitations & Caveats
- At low particle counts ($\lesssim 10^5$), Corrfunc is outperformed in runtime by `mlpack` and `CUTE`, though absolute runtimes in that regime are fractions of a second.[^raw]
- For `v2.0.0`, the 32-bit integer bitmask passed to `popcnt` only uses the bottom 4 bits (`float64`) or 8 bits (`float32`), leaving leading bits unused; processing 64-bit masks per bin for unweighted pair counts is noted as a future optimization.[^raw]
- Preliminary attempts at loop-blocking within the vector kernels caused significant slow-downs at low-to-moderate particle numbers due to existing late-entry and early-exit short-circuiting.[^raw]
- The codebase contains substantial boilerplate duplication across pair counters (domain partitioning, cell-pair association, SIMD kernel dispatch, and thread reduction), motivating future migration to an auto-generated codebase.[^raw]
- Finite $\pi_{\max}$ limits in $w_p(r_p)$ introduce trade-offs between residual peculiar velocity effects and survey boundary artifacts.[^raw]

## Key Figures
- `codes_scaling_numpart_thicklines.pdf` — Single-threaded runtime comparison of Corrfunc versus other public correlation function codes as a function of particle number.[^raw]
- `codes_scaling_numpart_parallel_thicklines.pdf` — Multi-threaded (24 threads) runtime comparison of Corrfunc versus other public correlation function codes as a function of particle number.[^raw]
- `DDtheta_grid_30deg.pdf` — Angular grid partitioning figure present in the raw repository.[^raw]
- `tikz_grid.pdf` — Spatial grid partitioning diagram present in the raw repository.[^raw]
- `theory_scaling_numpart.pdf` — Theory-module runtime scaling with particle number present in the raw repository.[^raw]
- `theory_scaling_nthreads.pdf` — Theory-module runtime scaling with thread count present in the raw repository.[^raw]
- `theory_scaling_rmax.pdf` — Theory-module runtime scaling with $r_{\max}$ present in the raw repository.[^raw]
- `mocks_scaling_numpart.pdf` — Mocks-module runtime scaling with particle number present in the raw repository.[^raw]
- `mocks_scaling_nthreads.pdf` — Mocks-module runtime scaling with thread count present in the raw repository.[^raw]
- `mocks_scaling_rmax.pdf` — Mocks-module runtime scaling with $r_{\max}$ present in the raw repository.[^raw]

[^raw]: Sinha, Manodeep (2020). "CORRFUNC - a suite of blazing fast correlation functions on the CPU." 2020MNRAS.491.3022S.
