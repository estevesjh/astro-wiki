---
type: Entity
title: "Core Cosmology Library (CCL)"
description: "An open-source, numerically validated C and Python software library developed by LSST DESC for precision predictions of cosmological observables."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:25Z }
sources:
  - id: "aguena-2026"
    resource: "../sources/aguena-2026.md"
    title: "The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog"
    author: "human:aguena-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "bucko-2026"
    resource: "../sources/bucko-2026.md"
    title: "Baryonification IV: Constraining baryonic feedback with X-ray gas fractions"
    author: "human:bucko-jozef"
    last_modified: 2026-01-01T00:00:00Z
  - id: "chisari-2019"
    resource: "../sources/chisari-2019.md"
    title: "Core Cosmology Library: Precision Cosmological Predictions for LSST"
    author: "human:chisari-nora-elisa"
    last_modified: 2019-01-01T00:00:00Z
  - id: "derose-2019a"
    resource: "../sources/derose-2019a.md"
    title: "The AEMULUS Project. I. Numerical Simulations for Precision Cosmology"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "hilton-2021"
    resource: "../sources/hilton-2021.md"
    title: "The Atacama Cosmology Telescope: A Catalog of &gt;4000 Sunyaev-Zel’dovich Galaxy Clusters"
    author: "human:hilton-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "sunseri-2026"
    resource: "../sources/sunseri-2026.md"
    title: "Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing"
    author: "human:sunseri-james"
    last_modified: 2026-01-01T00:00:00Z
---

# Core Cosmology Library (CCL)

## Overview

The Core Cosmology Library (CCL, exposed in Python as `pyccl`) is an open-source software library developed and internally reviewed by the [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) to deliver numerically validated theoretical predictions for cosmological observables[^chisari-2019][^bucko-2026][^sunseri-2026]. Written in C with a Python interface and released under a BSD 3-Clause license, CCL was introduced at version `1.0.0` primarily to support precision predictions and fiducial redshift distributions for the [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)[^chisari-2019].

CCL computes cosmological background quantities (Hubble parameter, distances, and density parameters), linear growth functions, linear and nonlinear matter power spectra, halo mass functions, halo bias, halo-model predictions, two-point angular power spectra (including beyond-Limber calculations), and correlation functions[^chisari-2019]. It supports spatially flat and curved $\Lambda$CDM cosmologies, $w$CDM models with the Chevallier-Polarski-Linder (CPL) time-dependent [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md), extra relativistic species ($N_{\rm eff}$), and multiple massive neutrino species[^chisari-2019].

## Key Facts

- **Subtype:** code[^chisari-2019]
- **Domain:** cosmology[^chisari-2019]
- **Key Specifications:** Written in C with a Python (`pyccl`) interface under a BSD 3-Clause license (`v1.0.0`); interfaces with [CLASS](../entities/class.md), `hi_class`, the Lawrence et al. (2017) `Cosmic Emulator`, and `Angpow`, and is benchmarked against codes including [Astropy](../entities/astropy.md), [CAMB](../entities/camb.md), [CosmoSIS](../entities/cosmosis.md), [CosmoLike](../entities/cosmolike.md), `NumCosmo`, `CosmoLSS`, `CosmoMC`, `Monte Python`, and `VARRIC`[^chisari-2019][^bucko-2026][^sunseri-2026].

## Relevance

Across cluster cosmology, large-scale structure, and simulation analyses in this wiki, CCL serves as a standard theoretical backbone for forward modeling and parameter inference[^derose-2019a][^hilton-2021][^ghirardini-2024][^aguena-2026][^bucko-2026][^sunseri-2026]. In [Cluster Cosmology](../concepts/cluster-cosmology.md), it underpins completeness and number-count forward modeling for [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR5 and DR6 Sunyaev-Zel'dovich catalogs, cosmology calculations in the [SRG/eROSITA (eRASS1)](../entities/erosita.md) cluster abundance analysis, and sampling of the Tinker [Halo Mass Function](../concepts/halo-mass-function.md) in the **eFEDS** (`entities/efeds`, candidate) selection forward model for X-ray [Baryonic Feedback](../concepts/baryonic-feedback.md) constraints[^hilton-2021][^ghirardini-2024][^aguena-2026][^bucko-2026].

Beyond cluster number counts, CCL powers analysis software for the **Aemulus Project** (`entities/aemulus`, candidate) $N$-body simulation suite and serves as the `pyccl` backend for **glasz** (`entities/glasz`, candidate), a joint kinetic Sunyaev-Zel'dovich and [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) analytic [Halo Model](../concepts/halo-model.md) code applied to [ACT](../entities/act.md), [Planck](../entities/planck.md), [DES Year 3](../entities/des-y3.md), [KiDS](../entities/kids.md), and [BOSS](../entities/boss.md) data[^derose-2019a][^sunseri-2026].

## Related

- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration that developed and internally reviewed CCL[^chisari-2019]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Primary target survey motivating CCL's precision validation[^chisari-2019]
- [CLASS](../entities/class.md) — Boltzmann solver interfaced by CCL for matter power spectra[^chisari-2019]
- [CAMB](../entities/camb.md) — Cosmology Boltzmann code referenced alongside CCL in benchmarks and cluster inference pipelines[^chisari-2019][^ghirardini-2024]
- [CosmoSIS](../entities/cosmosis.md) — Precursor inference framework referenced for context in CCL benchmarking[^chisari-2019]
- [CosmoLike](../entities/cosmolike.md) — Precursor cosmology prediction framework referenced for context in CCL benchmarking[^chisari-2019]
- **glasz** (`entities/glasz`, candidate) — Analytic joint kSZ and galaxy-galaxy lensing halo-model code built on `pyccl`[^sunseri-2026]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Core theoretical quantity provided by CCL and sampled in cluster forward models[^chisari-2019][^bucko-2026]
- [Halo Model](../concepts/halo-model.md) — Theoretical framework implemented in CCL and used by downstream `pyccl`-based pipelines[^chisari-2019][^sunseri-2026]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary observational domain applying CCL to SZ and X-ray cluster number-count modeling[^hilton-2021][^ghirardini-2024][^aguena-2026]

## Source History

- [aguena-2026](../sources/aguena-2026.md) — Used CCL for completeness and number-count forward modeling of the ACT DR6 SZ cluster catalog[^aguena-2026].
- [bucko-2026](../sources/bucko-2026.md) — Used `pyccl` to sample the Tinker halo mass function in the eFEDS selection forward model for CHEX-MATE and eFEDS baryonification constraints[^bucko-2026].
- [sunseri-2026](../sources/sunseri-2026.md) — Used `pyccl` as the backend for the joint kSZ + galaxy-galaxy lensing halo-model package `glasz`[^sunseri-2026].
- [ghirardini-2024](../sources/ghirardini-2024.md) — Used CCL alongside CAMB and UltraNest for cosmology calculations in the eRASS1 cluster abundance analysis[^ghirardini-2024].
- [hilton-2021](../sources/hilton-2021.md) — Used CCL in the analysis pipeline for the ACT DR5 catalog of $> 4000$ SZ-selected galaxy clusters[^hilton-2021].
- [chisari-2019](../sources/chisari-2019.md) — Introduced and numerically validated CCL `v1.0.0` for LSST DESC cosmological predictions[^chisari-2019].
- [derose-2019a](../sources/derose-2019a.md) — Used CCL in the analysis software for the Aemulus Project suite of 75 $w$CDM $N$-body simulations[^derose-2019a].

[^aguena-2026]: The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog. human:aguena-m. 2026.
[^bucko-2026]: Baryonification IV: Constraining baryonic feedback with X-ray gas fractions. human:bucko-jozef. 2026.
[^chisari-2019]: Core Cosmology Library: Precision Cosmological Predictions for LSST. human:chisari-nora-elisa. 2019.
[^derose-2019a]: The AEMULUS Project. I. Numerical Simulations for Precision Cosmology. human:derose-joseph. 2019.
[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. human:ghirardini-v. 2024.
[^hilton-2021]: The Atacama Cosmology Telescope: A Catalog of &gt;4000 Sunyaev-Zel’dovich Galaxy Clusters. human:hilton-m. 2021.
[^sunseri-2026]: Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing. human:sunseri-james. 2026.
