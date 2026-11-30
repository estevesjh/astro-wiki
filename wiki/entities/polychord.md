---
type: Entity
title: "PolyChord"
description: "Slice-based nested sampling code used for Bayesian parameter estimation and model evidence calculation in cosmology and hierarchical physical models."
tags: ["code", "bayesian-inference"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:42Z }
sources:
  - id: "lemos-2023a"
    resource: "../sources/lemos-2023a.md"
    title: "Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey"
    author: "human:lemos-p"
    last_modified: 2023-01-01T00:00:00Z
  - id: "torrado-2021"
    resource: "../sources/torrado-2021.md"
    title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
    author: "human:torrado-jesus"
    last_modified: 2021-01-01T00:00:00Z
---

# PolyChord

## Overview
PolyChord is a slice-based nested sampling implementation used for Bayesian posterior parameter estimation and Bayesian evidence ($\log \mathcal{Z}$) calculation in cosmological and hierarchical physical analyses.[^lemos-2023a][^torrado-2021] Unlike ellipsoidal nested sampling implementations such as **MultiNest** (`entities/multinest`, candidate), PolyChord explores parameter space via slice sampling within nested likelihood contours.[^lemos-2023a][^torrado-2021]

In cosmological inference pipelines, PolyChord is integrated into both [CosmoSIS](../entities/cosmosis.md) and **Cobaya** (`entities/cobaya`, candidate), supporting estimation of parameter credible intervals, Bayesian evidence ($\log \mathcal{Z}$), Kullback–Leibler divergence ($\mathcal{D}_{KL}$), and Bayesian Model Dimensionality (BMD).[^lemos-2023a][^torrado-2021]

## Key Facts
- **Subtype:** code
- **Domain:** Bayesian inference and cosmology[^lemos-2023a][^torrado-2021]
- **Key Specifications:** Slice-based nested sampling algorithm for computing posterior distributions, Bayesian evidence ($\log \mathcal{Z}$), Kullback–Leibler divergence ($\mathcal{D}_{KL}$), and Bayesian Model Dimensionality (BMD); supported within [CosmoSIS](../entities/cosmosis.md) and **Cobaya** (`entities/cobaya`, candidate).[^lemos-2023a][^torrado-2021]

## Relevance
In the [Dark Energy Survey (DES)](../entities/des.md) cosmology pipeline, PolyChord was benchmarked within [CosmoSIS](../entities/cosmosis.md) against **MultiNest** (`entities/multinest`, candidate) and a fast–slow Metropolis–Hastings MCMC sampler across three test likelihoods: the full [DES Year 1](../entities/des-y1.md) $3\times 2\mathrm{pt}$ likelihood, a fast approximate DES Y1 likelihood used to measure sampler variance across chain ensembles, and a 27-dimensional Gaussian toy model.[^lemos-2023a] While **MultiNest** (`entities/multinest`, candidate) under standard settings missed posterior tail regions—systematically underestimating marginalized posterior widths for $\Omega_{\rm m}$ and $\sigma_8$ by $\sim 10\%$ and yielding biased, inconsistent Bayesian evidence estimates—PolyChord achieved unbiased evidence estimates, realistic sampling-error bars, and parameter contours in good agreement with Metropolis–Hastings.[^lemos-2023a]

Based on these validation tests, PolyChord was selected for [DES Year 3](../entities/des-y3.md) testing and publication chains, with concrete hyperparameter prescriptions provided across three accuracy–speed regimes.[^lemos-2023a] Beyond DES, PolyChord is supported as a nested slice sampler inside the general-purpose **Cobaya** (`entities/cobaya`, candidate) framework for hierarchical Bayesian analysis.[^torrado-2021]

## Related
- [CosmoSIS](../entities/cosmosis.md) — cosmological inference framework in which PolyChord was benchmarked for DES analyses[^lemos-2023a]
- **Cobaya** (`entities/cobaya`, candidate) — hierarchical Bayesian analysis framework providing a native interface to nested slice sampling via PolyChord[^torrado-2021]
- **MultiNest** (`entities/multinest`, candidate) — ellipsoidal nested sampler compared against PolyChord on DES Y1 $3\times 2\mathrm{pt}$ and Gaussian benchmarks[^lemos-2023a]
- [DES Year 1](../entities/des-y1.md) — $3\times 2\mathrm{pt}$ likelihood used to benchmark PolyChord accuracy and sampler variance[^lemos-2023a]
- [DES Year 3](../entities/des-y3.md) — cosmology analysis that adopted PolyChord for testing and publication chains[^lemos-2023a]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — statistical inference paradigm for posterior and evidence estimation implemented by PolyChord[^lemos-2023a][^torrado-2021]

## Source History
- [lemos-2023a](../sources/lemos-2023a.md) — benchmarked PolyChord against **MultiNest** (`entities/multinest`, candidate) and Metropolis–Hastings within [CosmoSIS](../entities/cosmosis.md), demonstrating unbiased evidence and $\Omega_{\rm m}$–$\sigma_8$ contours and defining hyperparameter settings for [DES Year 3](../entities/des-y3.md)[^lemos-2023a]
- [torrado-2021](../sources/torrado-2021.md) — integrated nested slice sampling via PolyChord into the **Cobaya** (`entities/cobaya`, candidate) Bayesian analysis framework[^torrado-2021]

[^lemos-2023a]: Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey. human:lemos-p. 2023.
[^torrado-2021]: Cobaya: code for Bayesian analysis of hierarchical physical models. human:torrado-jesus. 2021.
