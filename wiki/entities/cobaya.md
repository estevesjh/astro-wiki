---
type: Entity
title: "Cobaya"
description: "Modular Python framework for Bayesian parameter estimation, posterior maximization, and importance reweighting in hierarchical physical and cosmological models."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:22:43Z }
sources:
  - id: "euclid-2026c"
    resource: "../sources/euclid-2026c.md"
    title: "Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "ishak-2025"
    resource: "../sources/ishak-2025.md"
    title: "Modified gravity constraints from the full shape modeling of clustering measurements from DESI 2024"
    author: "human:ishak-m"
    last_modified: 2025-01-01T00:00:00Z
  - id: "lewis-2025"
    resource: "../sources/lewis-2025.md"
    title: "GetDist: a Python package for analysing Monte Carlo samples"
    author: "human:lewis-antony"
    last_modified: 2025-01-01T00:00:00Z
  - id: "torrado-2021"
    resource: "../sources/torrado-2021.md"
    title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
    author: "human:torrado-jesus"
    last_modified: 2021-01-01T00:00:00Z
---

# Cobaya

## Overview
Cobaya ("COde for BAYesian Analysis") is a general-purpose Python framework for **Bayesian Inference** (`concepts/bayesian-inference`, candidate), including parameter estimation, posterior maximization, and importance reweighting in hierarchical physical models with complex internal interdependencies.[^torrado-2021] Rather than requiring custom pipeline glue or manual caching, Cobaya uses Python introspection and explicit component declarations (`get_requirements` and `get_can_provide`) to build a non-circular dependency graph across priors, theory modules, and likelihoods.[^torrado-2021]

Although domain-agnostic, Cobaya ships with choice-agnostic interfaces and automated installers for cosmological Boltzmann solvers and likelihoods, allowing external Python packages to plug in theory or likelihood classes without modifying Cobaya's source code.[^torrado-2021] In cosmological pipelines, it serves as a central inference driver connecting theoretical predictions, survey likelihoods, and downstream chain-analysis tools.[^euclid-2026c][^ishak-2025][^lewis-2025]

## Key Facts
- **Subtype:** code[^torrado-2021]
- **Domain:** Cosmology and **Bayesian Inference** (`concepts/bayesian-inference`, candidate)[^torrado-2021]
- **Dependency Blocking & Caching:** Automatically groups parameters into dependency blocks, caches intermediate outputs, and finds the optimal block evaluation order via brute-force cost minimization (tractable when the number of blocks is $\lesssim 10$) to exploit speed hierarchies between slow theory predictions and fast nuisance calculations.[^torrado-2021]
- **Samplers & Optimizers:** Provides adaptive MCMC (adapted from **CosmoMC** (`entities/cosmomc`, candidate)) with oversampling (default global oversampling power $o = 0.4$, with chains thinned by the total oversampling factor by default) or fast-slow dragging, nested slice sampling via **PolyChord** (`entities/polychord`, candidate), and posterior/likelihood maximization via SciPy and Py-BOBYQA.[^torrado-2021]
- **Performance & Parallelism:** Achieves sub-millisecond overhead per posterior evaluation and supports hybrid OpenMP/MPI parallelization on HPC clusters.[^torrado-2021]
- **Cosmological Theory Backends:** Includes built-in interfaces and automated installers for [CAMB](../entities/camb.md) and **CLASS** (`entities/class`, candidate), and supports external plugins such as `ISiTGR` and **CLOE** (`entities/cloe`, candidate).[^torrado-2021][^ishak-2025][^euclid-2026c]

## Relevance
Cobaya underpins major modern cosmological inference and forecasting analyses by automating fast-slow parameter blocking and modular likelihood composition.[^torrado-2021] In [DESI](../entities/desi.md) DR1 modified-gravity studies, Cobaya samples `ISiTGR` (built on [CAMB](../entities/camb.md)) across joint full-shape clustering, [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md), [Planck](../entities/planck.md) and [ACT](../entities/act.md) DR6 CMB data, [DES Y3](../entities/des-y3.md) $3\times 2$-pt lensing, and supernova likelihoods.[^ishak-2025] For [Euclid](../entities/euclid.md), Cobaya pairs with the **CLOE** (`entities/cloe`, candidate) likelihood framework and the **nautilus** (`entities/nautilus`, candidate) nested sampler (deployed via **ESA datalabs** (`entities/esa-datalabs`, candidate)) to perform Bayesian model selection and forecasts over 58–61 dimensional parameter spaces.[^euclid-2026c] Its chain outputs integrate directly with **GetDist** (`entities/getdist`, candidate) for kernel density estimation, convergence diagnostics, and credible-interval calculation.[^lewis-2025]

## Related
- [CAMB](../entities/camb.md) — supported cosmological Boltzmann solver with an automated Cobaya interface and installer[^torrado-2021][^ishak-2025]
- **CLASS** (`entities/class`, candidate) — supported cosmological Boltzmann solver with a choice-agnostic Cobaya interface and automated installer[^torrado-2021]
- **CLOE** (`entities/cloe`, candidate) — [Euclid](../entities/euclid.md) likelihood framework coupled with Cobaya for 3x2pt and spectroscopic clustering forecasts[^euclid-2026c]
- **GetDist** (`entities/getdist`, candidate) — Monte Carlo chain analysis package compatible with Cobaya outputs[^lewis-2025]
- **PolyChord** (`entities/polychord`, candidate) — nested slice sampler integrated as a sampling backend in Cobaya[^torrado-2021]
- **nautilus** (`entities/nautilus`, candidate) — nested sampler coupled with Cobaya and **CLOE** (`entities/cloe`, candidate) in [Euclid](../entities/euclid.md) model-selection forecasts[^euclid-2026c]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — core statistical methodology implemented by Cobaya[^torrado-2021]

## Source History
- [torrado-2021](../sources/torrado-2021.md) — introduces Cobaya's dependency-graph architecture, fast-slow blocking and caching, MCMC/nested/maximization backends, and cosmological solver interfaces
- [ishak-2025](../sources/ishak-2025.md) — uses Cobaya with `ISiTGR` and [CAMB](../entities/camb.md) to constrain modified gravity from [DESI](../entities/desi.md) DR1 full-shape clustering and external datasets
- [lewis-2025](../sources/lewis-2025.md) — documents **GetDist** (`entities/getdist`, candidate) compatibility with Cobaya parameter chains
- [euclid-2026c](../sources/euclid-2026c.md) — couples Cobaya with **CLOE** (`entities/cloe`, candidate) and **nautilus** (`entities/nautilus`, candidate) for [Euclid](../entities/euclid.md) inference and forecasts

[^euclid-2026c]: Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts. human:euclid-collaboration. 2026.
[^ishak-2025]: Modified gravity constraints from the full shape modeling of clustering measurements from DESI 2024. human:ishak-m. 2025.
[^lewis-2025]: GetDist: a Python package for analysing Monte Carlo samples. human:lewis-antony. 2025.
[^torrado-2021]: Cobaya: code for Bayesian analysis of hierarchical physical models. human:torrado-jesus. 2021.
