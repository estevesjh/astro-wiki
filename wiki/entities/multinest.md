---
type: Entity
title: "MultiNest"
description: "An MPI-parallelized multimodal ellipsoidal nested sampling code for Bayesian posterior inference and evidence calculation in cosmology and particle physics."
tags: ["code", "bayesian-inference"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:22Z }
sources:
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "feroz-2009"
    resource: "../sources/feroz-2009.md"
    title: "MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics"
    author: "human:feroz-f"
    last_modified: 2009-01-01T00:00:00Z
  - id: "hikage-2019"
    resource: "../sources/hikage-2019.md"
    title: "Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data"
    author: "human:hikage-chiaki"
    last_modified: 2019-01-01T00:00:00Z
  - id: "lange-2023"
    resource: "../sources/lange-2023.md"
    title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
    author: "human:lange-johannes-u"
    last_modified: 2023-01-01T00:00:00Z
  - id: "lemos-2023a"
    resource: "../sources/lemos-2023a.md"
    title: "Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey"
    author: "human:lemos-p"
    last_modified: 2023-01-01T00:00:00Z
---

# MultiNest

## Overview

**MultiNest** is an MPI-parallelized multimodal nested sampling algorithm and software package for **Bayesian Inference** (`concepts/bayesian-inference`, candidate), parameter estimation, and model selection in astrophysics, cosmology, and particle physics.[^feroz-2009] Building on the simultaneous ellipsoidal nested sampling framework of Feroz & Hobson (2008), it partitions the set of active points within a $D$-dimensional unit hypercube into potentially overlapping ellipsoidal bounds, allowing it to sample efficiently from posteriors featuring multiple modes and pronounced curving degeneracies while isolating individual modes to compute local evidences and parameter constraints.[^feroz-2009]

Originally released alongside integrations with **CosmoMC** (`entities/cosmomc`, candidate) and [CAMB](../entities/camb.md), MultiNest became widely used in weak-lensing and cluster cosmology pipelines, including implementations within [CosmoSIS](../entities/cosmosis.md) and an importance nested sampling (INS) mode.[^feroz-2009][^hikage-2019][^lemos-2023a][^lange-2023] Subsequent benchmarking for Stage-III survey $3\times 2\mathrm{pt}$ analyses and newer neural-network-boosted INS samplers identified tail-sampling and evidence-bias limitations under standard ellipsoidal INS settings, motivating transitions to slice-based or explicit-shell nested samplers in high-dimensional cosmology likelihoods.[^lemos-2023a][^lange-2023]

## Key Facts

- **Subtype:** code
- **Domain:** **Bayesian Inference** (`concepts/bayesian-inference`, candidate), cosmology, and weak lensing[^feroz-2009][^lemos-2023a]
- **Key Specifications:** MPI-parallelized simultaneous ellipsoidal nested sampling in a $D$-dimensional unit hypercube with multimodal isolation, importance nested sampling (assuming strictly nested bounding volumes), and a fast "quick-look" mode with fewer active points; typical cosmological model-selection runs ($N = 400$ active points, `Efficiency = 0.3`, 4 MPI CPUs with 4 OpenMP threads each in [CAMB](../entities/camb.md)) require $40,000\text{--}50,000$ likelihood evaluations.[^feroz-2009][^lange-2023][^lemos-2023a]

## Relevance

MultiNest enabled simultaneous Bayesian evidence ($\log \mathcal{Z}$) evaluation and posterior parameter estimation at computational costs comparable to long Markov chain Monte Carlo (MCMC) runs in early cosmological model-selection studies, such as testing spatial curvature ($\Omega_{\rm k}$) and a constant [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) ($w$) against [WMAP](../entities/wmap.md) (WMAP5), [HST](../entities/hst.md), and LSS observations.[^feroz-2009] In Stage-III weak-lensing surveys, it was used to marginalize over nuisance and astrophysical parameters—for example, fitting stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) ($\Delta\Sigma$) profiles over $0.2 \le R \le 3\ \mathrm{Mpc}/h$ with [Miscentering](../concepts/miscentering.md) and concentration marginalization for $6,962$ [AMICO](../entities/amico.md) clusters in [KiDS-DR3](../entities/kids-dr3.md), and performing blind importance nested sampling on [HSC](../entities/hsc.md) first-year [Cosmic Shear](../concepts/cosmic-shear.md) power spectra.[^bellagamba-2019][^hikage-2019]

Comprehensive sampler benchmarks on [DES Year 1](../entities/des-y1.md) $3\times 2\mathrm{pt}$ likelihoods, a fast approximate DES Y1 likelihood, and a 27-dimensional Gaussian toy model later demonstrated that MultiNest under standard settings (`nlive = 250`, `Efficiency = 0.3`, `Tol = 0.1`, `constant_efficiency = F`) misses posterior tail regions, systematically underestimates marginalized posterior widths for $\Omega_{\rm m}$ and $\sigma_8$ by $\sim 10\%$, and yields biased, inconsistent Bayesian evidence estimates unless run at extreme efficiency settings.[^lemos-2023a] As a result, [DES Year 3](../entities/des-y3.md) adopted **PolyChord** (`entities/polychord`, candidate) for testing and publication chains, while newer INS implementations such as **NAUTILUS** (`entities/nautilus`, candidate) avoid MultiNest's assumption of strictly nested bounding volumes by tracking non-overlapping shells explicitly with neural-network-guided proposals.[^lemos-2023a][^lange-2023]

## Related

- **PolyChord** (`entities/polychord`, candidate) — Slice-based nested sampler that outperformed MultiNest in [DES Year 1](../entities/des-y1.md) and 27-dimensional Gaussian benchmarks and replaced it for [DES Year 3](../entities/des-y3.md) publication chains[^lemos-2023a]
- **NAUTILUS** (`entities/nautilus`, candidate) — Neural-network-boosted importance nested sampler that explicitly tracks non-overlapping shells rather than assuming strictly nested bounding volumes as in MultiNest[^lange-2023]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter-estimation framework hosting MultiNest alongside **PolyChord** (`entities/polychord`, candidate) and Metropolis–Hastings MCMC for Dark Energy Survey $3\times 2\mathrm{pt}$ benchmarking[^lemos-2023a]
- [CAMB](../entities/camb.md) — Boltzmann solver integrated with MultiNest and **CosmoMC** (`entities/cosmomc`, candidate) for cosmological model-selection runs[^feroz-2009]
- [emcee](../entities/emcee.md) — Ensemble MCMC sampler benchmarked alongside INS methods[^lange-2023]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — Statistical framework for parameter estimation and Bayesian evidence model selection implemented by MultiNest[^feroz-2009][^lemos-2023a]

## Source History

- [lange-2023](../sources/lange-2023.md) — Contrasts MultiNest's strictly nested bounding-volume INS implementation with explicit shell tracking in **NAUTILUS** (`entities/nautilus`, candidate)
- [lemos-2023a](../sources/lemos-2023a.md) — Benchmarks MultiNest inside [CosmoSIS](../entities/cosmosis.md), documenting $\sim 10\%$ posterior-width underestimation in $\Omega_{\rm m}$ and $\sigma_8$ and biased Bayesian evidences under standard settings relative to **PolyChord** (`entities/polychord`, candidate)
- [hikage-2019](../sources/hikage-2019.md) — Applies MultiNest importance nested sampling to blind [HSC](../entities/hsc.md) first-year tomographic [Cosmic Shear](../concepts/cosmic-shear.md) power-spectrum cosmology
- [bellagamba-2019](../sources/bellagamba-2019.md) — Uses MultiNest to fit stacked $\Delta\Sigma(R)$ profiles and marginalize over concentration and [Miscentering](../concepts/miscentering.md) for [AMICO](../entities/amico.md) clusters in [KiDS-DR3](../entities/kids-dr3.md)
- [feroz-2009](../sources/feroz-2009.md) — Introduces the public MPI-parallelized MultiNest release and validates it on toy multimodal posteriors and $\Lambda$CDM extensions with [WMAP](../entities/wmap.md), [HST](../entities/hst.md), and LSS data

[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. human:bellagamba-fabio. 2019.
[^feroz-2009]: MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics. human:feroz-f. 2009.
[^hikage-2019]: Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data. human:hikage-chiaki. 2019.
[^lange-2023]: NAUTILUS: boosting Bayesian importance nested sampling with deep learning. human:lange-johannes-u. 2023.
[^lemos-2023a]: Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey. human:lemos-p. 2023.
