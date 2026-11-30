---
type: Entity
title: "Corrfunc"
description: "An open-source, OpenMP-parallel and SIMD-vectorized C and Python software suite for computing 2-D and 3-D galaxy two-point correlation functions in simulation and on-sky coordinates."
tags: ["code", "large-scale-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:10Z }
sources:
  - id: "derose-2019a"
    resource: "../sources/derose-2019a.md"
    title: "The AEMULUS Project. I. Numerical Simulations for Precision Cosmology"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "diemer-2024"
    resource: "../sources/diemer-2024.md"
    title: "Haunted haloes: tracking the ghosts of subhaloes lost by halo finders"
    author: "human:diemer-benedikt"
    last_modified: 2024-01-01T00:00:00Z
  - id: "salcedo-2022"
    resource: "../sources/salcedo-2022.md"
    title: "Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey"
    author: "human:salcedo-andres-n"
    last_modified: 2022-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "semenaite-2026"
    resource: "../sources/semenaite-2026.md"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "sinha-2020"
    resource: "../sources/sinha-2020.md"
    title: "CORRFUNC - a suite of blazing fast correlation functions on the CPU"
    author: "human:sinha-manodeep"
    last_modified: 2020-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
---

# Corrfunc

## Overview

**Corrfunc** (`v2.0.0`, with notes on `v2.3.0`) is an open-source, `ISO/IEC 9899:1999`-compliant C package with Python 2 and Python 3 wrappers for computing 2-D and 3-D two-point correlation functions (2PCFs) in both simulation and on-sky coordinates.[^sinha-2020] Designed with OpenMP parallelization and SIMD vectorization on the CPU, it directly addresses the $\mathcal{O}(N_{\mathrm{part}}^2)$ brute-force pair-counting bottleneck encountered in surveys with millions to billions of galaxies or Bayesian MCMC analyses requiring $\gtrsim 10^5$ realizations.[^sinha-2020]

Across large-scale structure, emulator, and cluster cosmology pipelines, **Corrfunc** is widely used to measure real-space correlation functions ($\xi(r)$, $\xi(r_p, \pi)$), halo auto-correlation functions, and correlation function multipoles on N-body simulations and spectroscopic survey catalogs.[^derose-2019a][^salcedo-2022][^zeng-2023][^salcedo-2024][^diemer-2024][^semenaite-2026]

## Key Facts

- **Subtype:** code[^sinha-2020]
- **Domain:** Large-scale structure, galaxy clustering, and simulation pair counting[^sinha-2020]
- **Key Specifications:** OpenMP-parallel, SIMD-vectorized `ISO/IEC 9899:1999`-compliant C library with Python 2/3 wrappers (`v2.0.0`, `v2.3.0`), supporting 2-D and 3-D pair counting in periodic simulation boxes and on-sky coordinates.[^sinha-2020]
- **Observables Computed:** 3-D $\xi(r)$, 2-D $\xi(r_p, \pi)$ (for galaxy–galaxy, galaxy–matter, and cluster–matter correlations), halo auto-correlation functions, and correlation function multipoles.[^salcedo-2022][^zeng-2023][^salcedo-2024][^diemer-2024][^semenaite-2026]

## Relevance

**Corrfunc** provides the fast CPU pair-counting backbone needed for modern wide-field spectroscopic and imaging surveys—such as [SDSS](../entities/sdss.md), [DESI](../entities/desi.md), [Euclid](../entities/euclid.md), and the [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)—where brute-force pair counting becomes computationally prohibitive.[^sinha-2020] In practice, it underpins DESI-DR1 full-shape clustering multipole measurements alongside **pycorr** (`entities/pycorr`, candidate) in joint $3\times2$-pt analyses.[^semenaite-2026]

Within simulation-based modeling and forward-modeling frameworks, **Corrfunc** enables high-throughput computation of training and validation statistics across large suites of N-body boxes, including the **Aemulus Project** (`entities/aemulus`, candidate), **AbacusCosmos** (`entities/abacuscosmos`, candidate), [AbacusSummit](../entities/abacussummit.md), and **Erebos** (`entities/erebos`, candidate).[^derose-2019a][^salcedo-2022][^zeng-2023][^salcedo-2024][^diemer-2024] These measurements support non-linear [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) and clustering emulators, forward-modeled [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Projection Effects](../concepts/projection-effects.md) studies for [redMaPPer](../entities/redmapper.md) clusters, and small-scale halo clustering diagnostics for [SPARTA](../entities/sparta.md) subhalo ghost tracking.[^salcedo-2022][^zeng-2023][^salcedo-2024][^diemer-2024]

## Related

- [TreeCorr](../entities/treecorr.md) — Public astronomical correlation function code contextualized alongside Corrfunc and used for tangential shear $\gamma_t(\theta)$ measurements.[^sinha-2020][^semenaite-2026]
- **pycorr** (`entities/pycorr`, candidate) — Pair-counting tool used alongside Corrfunc for DESI-DR1 correlation function multipole measurements.[^semenaite-2026]
- **CUTE** (`entities/cute`, candidate) — Public astronomical correlation function code benchmarked against Corrfunc.[^sinha-2020]
- **swot** (`entities/swot`, candidate) — Public correlation function code benchmarked against Corrfunc in 24-thread `auto_3D` mode.[^sinha-2020]
- **mlpack** (`entities/mlpack`, candidate) — High-performance computing library benchmarked against Corrfunc.[^sinha-2020]
- **nbodykit** (`entities/nbodykit`, candidate) — Python analysis library used alongside Corrfunc to measure power spectra and correlation functions in the Aemulus simulations.[^derose-2019a]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Uses real-space $\xi_{gm}(r_p, \pi)$ and $\xi_{gg}(r_p, \pi)$ computed with Corrfunc to model $\Delta\Sigma(r_p)$ and $w_{p,gg}(r_p)$ on non-linear scales.[^salcedo-2022]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Investigated using Corrfunc measurements of $\xi(r)$, $\xi(r_p, \pi)$, and cluster–matter cross-correlations $\xi_{cm}(r_p, \pi)$ in Abacus mocks.[^zeng-2023][^salcedo-2024]

## Source History

- [sinha-2020](../sources/sinha-2020.md) — Introduces Corrfunc (`v2.0.0`, with notes on `v2.3.0`) as an OpenMP-parallel, SIMD-vectorized C/Python 2PCF suite and benchmarks it against CUTE, swot, and mlpack.
- [derose-2019a](../sources/derose-2019a.md) — Uses Corrfunc alongside nbodykit to measure correlation functions across the 75-box Aemulus $w$CDM simulation suite.
- [salcedo-2022](../sources/salcedo-2022.md) — Uses Corrfunc to compute real-space $\xi_{gg}(r_p, \pi)$ and $\xi_{gm}(r_p, \pi)$ on 40 AbacusCosmos $w$CDM boxes for a DES Year 6 emulator forecast.
- [zeng-2023](../sources/zeng-2023.md) — Uses Corrfunc to compute 3D $\xi(r)$ and 2D $\xi(r_p, \pi)$ on 20 AbacusCosmos boxes to test self-calibration of optical cluster selection bias.
- [salcedo-2024](../sources/salcedo-2024.md) — Uses Corrfunc to compute real-space cluster–matter cross-correlations $\xi_{cm}(r_p, \pi)$ in AbacusSummit simulations for DES Year 1 cluster forward-modeling.
- [diemer-2024](../sources/diemer-2024.md) — Uses Corrfunc to compute halo auto-correlation functions in the Erebos simulations to quantify small-scale clustering changes from SPARTA ghost subhaloes.
- [semenaite-2026](../sources/semenaite-2026.md) — Uses Corrfunc alongside pycorr for DESI-DR1 correlation function multipole pair counting in a joint configuration-space $3\times2$-pt fit.

[^derose-2019a]: The AEMULUS Project. I. Numerical Simulations for Precision Cosmology. human:derose-joseph. 2019.
[^diemer-2024]: Haunted haloes: tracking the ghosts of subhaloes lost by halo finders. human:diemer-benedikt. 2024.
[^salcedo-2022]: Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey. human:salcedo-andres-n. 2022.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. human:salcedo-andres-n. 2024.
[^semenaite-2026]: Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space. human:semenaite-a. 2026.
[^sinha-2020]: CORRFUNC - a suite of blazing fast correlation functions on the CPU. human:sinha-manodeep. 2020.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. human:zeng-chenxiao. 2023.
