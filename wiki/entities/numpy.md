---
type: Entity
title: "NumPy"
description: "Open-source Python numerical library providing vectorized C-backed array operations and linear algebra across astrophysics and cosmology software."
tags: ["code", "computational-astrophysics"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:00Z }
sources:
  - id: "bocquet-2020"
    resource: "../sources/bocquet-2020.md"
    title: "The Mira-Titan Universe. III. Emulation of the Halo Mass Function"
    author: "human:bocquet-sebastian"
    last_modified: 2020-01-01T00:00:00Z
  - id: "diemer-2025b"
    resource: "../sources/diemer-2025b.md"
    title: "ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation"
    author: "human:diemer-benedikt"
    last_modified: 2025-01-01T00:00:00Z
  - id: "foreman-mackey-2013"
    resource: "../sources/foreman-mackey-2013.md"
    title: "emcee: The MCMC Hammer"
    author: "human:foreman-mackey-daniel"
    last_modified: 2013-01-01T00:00:00Z
  - id: "lange-2023"
    resource: "../sources/lange-2023.md"
    title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
    author: "human:lange-johannes-u"
    last_modified: 2023-01-01T00:00:00Z
  - id: "lokken-2022"
    resource: "../sources/lokken-2022.md"
    title: "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking"
    author: "human:lokken-m"
    last_modified: 2022-01-01T00:00:00Z
  - id: "megias-homar-2024"
    resource: "../sources/megias-homar-2024.md"
    title: "The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom"
    author: "human:megias-homar-guillem"
    last_modified: 2024-01-01T00:00:00Z
  - id: "morgan-2024"
    resource: "../sources/morgan-2024.md"
    title: "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment"
    author: "human:morgan-c-r"
    last_modified: 2024-01-01T00:00:00Z
---

# NumPy

## Overview

**NumPy** is an open-source Python numerical and array-computing library used across astrophysics, instrumentation, and cosmology workflows.[^foreman-mackey-2013][^megias-homar-2024][^diemer-2025b] It provides vectorized, C-backed array operations and linear algebra routines in Python.[^megias-homar-2024][^diemer-2025b]

Within the compiled corpus, **NumPy** serves both as a foundational dependency for standalone numerical and statistical packages—including [emcee](../entities/emcee.md), [NAUTILUS](../entities/nautilus.md), and **ULULA** (`entities/ulula`, candidate)—and as a core component of scientific analysis stacks alongside [Astropy](../entities/astropy.md), **SciPy** (`entities/scipy`, candidate), and **Matplotlib** (`entities/matplotlib`, candidate).[^foreman-mackey-2013][^bocquet-2020][^lange-2023][^diemer-2025b]

## Key Facts

- **Subtype:** code
- **Domain:** computational-astrophysics[^diemer-2025b]
- **Key Specifications:** Open-source Python library providing vectorized C-backed array computing and linear algebra routines.[^foreman-mackey-2013][^megias-homar-2024][^diemer-2025b]

## Relevance

**NumPy** underpins pure-Python astrophysical simulation and inference codes as well as observational data-analysis pipelines across the literature.[^foreman-mackey-2013][^lokken-2022][^diemer-2025b] In pedagogical and numerical experimentation, it acts as the sole runtime dependency for **ULULA** (`entities/ulula`, candidate), allowing a 2D (and 1D) MUSCL-Hancock finite-volume hydrodynamics and gravity solver to be implemented in fewer than $800$ active lines of pure Python.[^diemer-2025b]

In [Bayesian inference](../concepts/bayesian-inference.md) and cosmological emulation, **NumPy** supports the affine-invariant ensemble MCMC sampler [emcee](../entities/emcee.md), the neural-network-boosted importance nested sampler [NAUTILUS](../entities/nautilus.md), and the analysis of the *Mira-Titan Universe* [halo mass function](../concepts/halo-mass-function.md) emulator (`MiraTitanHMFemulator`).[^foreman-mackey-2013][^bocquet-2020][^lange-2023] In observational and instrumentation analyses, it is used for active-optics linear algebra modeling on [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), oriented stacking of [Atacama Cosmology Telescope (ACT)](../entities/act.md) Compton-$y$ maps on [Dark Energy Survey (DES)](../entities/des.md) [redMaPPer](../entities/redmapper.md) clusters, and surface-brightness profile analysis in the Virgo cluster.[^lokken-2022][^megias-homar-2024][^morgan-2024]

## Related

- [Astropy](../entities/astropy.md) — Core Python astronomy library paired with **NumPy** in observational, stacking, nested-sampling, and emulator workflows.[^bocquet-2020][^lokken-2022][^lange-2023][^morgan-2024]
- **SciPy** (`entities/scipy`, candidate) — Companion scientific Python library used alongside **NumPy** in hydrodynamics, emulator analysis, Bayesian sampling benchmarks, and galaxy photometry.[^bocquet-2020][^lange-2023][^morgan-2024][^diemer-2025b]
- **Matplotlib** (`entities/matplotlib`, candidate) — Visualization library used alongside **NumPy** for simulation diagnostics and analysis figures.[^bocquet-2020][^megias-homar-2024][^morgan-2024][^diemer-2025b]
- [emcee](../entities/emcee.md) — Open-source Python affine-invariant ensemble MCMC sampler built using **NumPy**.[^foreman-mackey-2013]
- [NAUTILUS](../entities/nautilus.md) — Importance nested sampling package using **NumPy** in its benchmarking and analysis stack.[^lange-2023]
- **ULULA** (`entities/ulula`, candidate) — Pure-Python 2D hydrodynamics and gravity code relying on **NumPy** as its sole runtime dependency.[^diemer-2025b]

## Source History

- [diemer-2025b](../sources/diemer-2025b.md) — Uses **NumPy** as the sole runtime dependency for vectorized C-backed array operations in the pure-Python 2D hydrodynamics code **ULULA** (`entities/ulula`, candidate).[^diemer-2025b]
- [megias-homar-2024](../sources/megias-homar-2024.md) — Uses **NumPy** for numerical array and linear algebra operations in modeling the 50-DOF Active Optics System of [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^megias-homar-2024]
- [morgan-2024](../sources/morgan-2024.md) — Cites **NumPy** in the Python software stack for measuring truncated star-forming disks across the Virgo cluster.[^morgan-2024]
- [lange-2023](../sources/lange-2023.md) — Uses **NumPy** among the supporting scientific software packages in the benchmarks and analysis of [NAUTILUS](../entities/nautilus.md).[^lange-2023]
- [lokken-2022](../sources/lokken-2022.md) — Uses **NumPy** in the oriented-stacking analysis of [Atacama Cosmology Telescope (ACT)](../entities/act.md) Compton-$y$ maps on [Dark Energy Survey (DES)](../entities/des.md) [redMaPPer](../entities/redmapper.md) clusters.[^lokken-2022]
- [bocquet-2020](../sources/bocquet-2020.md) — Uses **NumPy** in the analysis and plotting stack for the *Mira-Titan Universe* [halo mass function](../concepts/halo-mass-function.md) emulator.[^bocquet-2020]
- [foreman-mackey-2013](../sources/foreman-mackey-2013.md) — Documents **NumPy** as the open-source Python numerical library used by [emcee](../entities/emcee.md).[^foreman-mackey-2013]

[^bocquet-2020]: The Mira-Titan Universe. III. Emulation of the Halo Mass Function. human:bocquet-sebastian. 2020.
[^diemer-2025b]: ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation. human:diemer-benedikt. 2025.
[^foreman-mackey-2013]: emcee: The MCMC Hammer. human:foreman-mackey-daniel. 2013.
[^lange-2023]: NAUTILUS: boosting Bayesian importance nested sampling with deep learning. human:lange-johannes-u. 2023.
[^lokken-2022]: Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking. human:lokken-m. 2022.
[^megias-homar-2024]: The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom. human:megias-homar-guillem. 2024.
[^morgan-2024]: A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment. human:morgan-c-r. 2024.
