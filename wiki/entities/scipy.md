---
type: Entity
title: "SciPy"
description: "Scientific Python software library providing optimization, statistical distributions, and numerical routines used across astrophysics and cosmology pipelines."
tags: ["code", "computational-astrophysics"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:29:06Z }
sources:
  - id: "bocquet-2020"
    resource: "../sources/bocquet-2020.md"
    title: "The Mira-Titan Universe. III. Emulation of the Halo Mass Function"
    author: "human:bocquet-sebastian"
    last_modified: 2020-01-01T00:00:00Z
  - id: "cross-2024"
    resource: "../sources/cross-2024.md"
    title: "Examining the self-interaction of dark matter through central cluster galaxy offsets"
    author: "human:cross-d"
    last_modified: 2024-01-01T00:00:00Z
  - id: "diemer-2025b"
    resource: "../sources/diemer-2025b.md"
    title: "ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation"
    author: "human:diemer-benedikt"
    last_modified: 2025-01-01T00:00:00Z
  - id: "lange-2023"
    resource: "../sources/lange-2023.md"
    title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
    author: "human:lange-johannes-u"
    last_modified: 2023-01-01T00:00:00Z
  - id: "morgan-2024"
    resource: "../sources/morgan-2024.md"
    title: "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment"
    author: "human:morgan-c-r"
    last_modified: 2024-01-01T00:00:00Z
  - id: "sanchez-cid-2026"
    resource: "../sources/sanchez-cid-2026.md"
    title: "Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework"
    author: "human:sanchez-cid-d"
    last_modified: 2026-01-01T00:00:00Z
  - id: "torrado-2021"
    resource: "../sources/torrado-2021.md"
    title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
    author: "human:torrado-jesus"
    last_modified: 2021-01-01T00:00:00Z
---

# SciPy

## Overview
**SciPy** is a scientific Python library used as a core numerical, statistical, and optimization dependency across astrophysical data analysis, cosmological inference, and simulation workflows.[^torrado-2021][^lange-2023][^sanchez-cid-2026] Within the papers compiled in this wiki, it supplies 1D continuous probability distributions (`scipy.stats`) and posterior/likelihood minimizers, maximum-likelihood estimation routines, Powell optimization for maximum a posteriori (MAP) searches, and general supporting analysis utilities.[^torrado-2021][^cross-2024][^sanchez-cid-2026][^diemer-2025b]

## Key Facts
- **Subtype:** code[^torrado-2021]
- **Domain:** Computational astrophysics, Bayesian inference, and data analysis[^torrado-2021][^sanchez-cid-2026]
- **Key Specifications:** Provides 1D continuous prior distributions (`scipy.stats`) and posterior/likelihood minimizers in [Cobaya](../entities/cobaya.md),[^torrado-2021] the fiducial Powell optimization algorithm for MAP estimation in [CosmoSIS](../entities/cosmosis.md),[^sanchez-cid-2026] and Maximum Likelihood Estimator (MLE) fitting routines alongside supporting scientific computing functions.[^cross-2024][^diemer-2025b]

## Relevance
Across the literature in this wiki, SciPy underpins key statistical and optimization steps in cosmological parameter estimation and astrophysical measurements.[^torrado-2021][^sanchez-cid-2026][^cross-2024] In [CosmoSIS](../entities/cosmosis.md), SciPy's Powell optimizer serves as the fiducial algorithm for `maxlike` MAP searches in the [DES Year 6](../entities/des-y6.md) $3\times 2$pt cosmological analysis framework,[^sanchez-cid-2026] while [Cobaya](../entities/cobaya.md) relies on `scipy.stats` for 1D continuous prior distributions and SciPy minimizers for posterior and likelihood maximization.[^torrado-2021] SciPy is also used for MLE fitting of log-normal central cluster galaxy to X-ray centroid offset distributions in relaxed [DES Year 3](../entities/des-y3.md) and [SDSS](../entities/sdss.md) clusters,[^cross-2024] and appears in the supporting software stacks of [NAUTILUS](../entities/nautilus.md),[^lange-2023] the **Mira-Titan Universe** (`entities/mira-titan-universe`, candidate) halo mass function emulator,[^bocquet-2020] **ULULA** (`entities/ulula`, candidate),[^diemer-2025b] and **VESTIGE** (`entities/vestige`, candidate) Virgo cluster disk-truncation studies.[^morgan-2024]

## Related
- [Cobaya](../entities/cobaya.md) — Interfaces `scipy.stats` for 1D continuous prior distributions and SciPy minimizers for posterior/likelihood maximization[^torrado-2021]
- [CosmoSIS](../entities/cosmosis.md) — Uses SciPy's Powell optimizer as the fiducial MAP search algorithm in `maxlike`[^sanchez-cid-2026]
- [NAUTILUS](../entities/nautilus.md) — Uses SciPy in its supporting scientific software stack for benchmarks and analysis[^lange-2023]
- [Astropy](../entities/astropy.md) — Companion Python library co-cited in Virgo cluster, nested sampling, and halo mass function emulator software stacks[^morgan-2024][^lange-2023][^bocquet-2020]
- **NumPy** (`entities/numpy`, candidate) — Companion Python numerical library co-cited across hydrodynamics, nested sampling, Virgo imaging, and emulator analyses[^diemer-2025b][^morgan-2024][^lange-2023][^bocquet-2020]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Statistical framework supported via prior distributions, MAP optimization, and likelihood maximization[^torrado-2021][^sanchez-cid-2026]

## Source History
- [sanchez-cid-2026](../sources/sanchez-cid-2026.md) — Uses SciPy's Powell optimization algorithm as the fiducial optimizer in [CosmoSIS](../entities/cosmosis.md) MAP searches for the [DES Year 6](../entities/des-y6.md) $3\times 2$pt framework[^sanchez-cid-2026]
- [diemer-2025b](../sources/diemer-2025b.md) — Cites SciPy for supporting routines in **ULULA** (`entities/ulula`, candidate)[^diemer-2025b]
- [cross-2024](../sources/cross-2024.md) — Uses SciPy's Maximum Likelihood Estimator to fit log-normal central cluster galaxy to X-ray centroid offset distributions[^cross-2024]
- [morgan-2024](../sources/morgan-2024.md) — Cites SciPy in the software stack for **VESTIGE** (`entities/vestige`, candidate) and **NGVS** (`entities/ngvs`, candidate) Virgo cluster disk analysis[^morgan-2024]
- [lange-2023](../sources/lange-2023.md) — Uses SciPy as a supporting scientific software package in [NAUTILUS](../entities/nautilus.md) benchmarks and analysis[^lange-2023]
- [torrado-2021](../sources/torrado-2021.md) — Integrates `scipy.stats` 1D continuous priors and SciPy minimizers into [Cobaya](../entities/cobaya.md)[^torrado-2021]
- [bocquet-2020](../sources/bocquet-2020.md) — Cites SciPy in the analysis software stack for the **Mira-Titan Universe** (`entities/mira-titan-universe`, candidate) halo mass function emulator[^bocquet-2020]

[^bocquet-2020]: The Mira-Titan Universe. III. Emulation of the Halo Mass Function. human:bocquet-sebastian. 2020.
[^cross-2024]: Examining the self-interaction of dark matter through central cluster galaxy offsets. human:cross-d. 2024.
[^diemer-2025b]: ULULA: An ultra-lightweight 2D hydrodynamics code for teaching and experimentation. human:diemer-benedikt. 2025.
[^lange-2023]: NAUTILUS: boosting Bayesian importance nested sampling with deep learning. human:lange-johannes-u. 2023.
[^morgan-2024]: A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment. human:morgan-c-r. 2024.
[^sanchez-cid-2026]: Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework. human:sanchez-cid-d. 2026.
[^torrado-2021]: Cobaya: code for Bayesian analysis of hierarchical physical models. human:torrado-jesus. 2021.
