---
type: Entity
title: "GetDist"
description: "A Python package for analyzing correlated and weighted Monte Carlo parameter samples using boundary-corrected kernel density estimation, convergence diagnostics, and credible-interval reporting."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:44Z }
sources:
  - id: "lewis-2025"
    resource: "../sources/lewis-2025.md"
    title: "GetDist: a Python package for analysing Monte Carlo samples"
    author: "human:lewis-antony"
    last_modified: 2025-01-01T00:00:00Z
---

# GetDist

## Overview

GetDist is a Python package for analyzing Monte Carlo (MC) parameter samples—including chains from Markov Chain Monte Carlo (MCMC), nested sampling, and importance sampling—to compute marginalized one- and two-dimensional probability densities, convergence diagnostics, parameter tables, and publication-quality figures.[^lewis-2025] To evaluate density estimates rapidly on $\mathcal{O}(10^4)$ or more correlated samples, GetDist bins weighted samples onto a fine grid and computes Kernel Density Estimates (KDEs) via Fast Fourier Transform (FFT) convolutions in a fraction of a second.[^lewis-2025]

To avoid severe density underestimation or leakage across sharp prior boundaries, GetDist pairs a linear boundary kernel with multiplicative $(K_h \ast B)$ normalization, eliminating zeroth-order boundary bias and reducing residual bias to $\mathcal{O}(h^2)$ even near a boundary.[^lewis-2025] Bandwidth selection extends the fixed-point method of Botev et al. (2010) using heuristics and optimization scaled by an effective sample size that accounts for both MCMC correlations and importance weights, while 2D KDEs employ an automatically determined elliptical Gaussian kernel for correlated parameters.[^lewis-2025] GetDist also implements a multi-step reporting algorithm for 1D credible intervals and 2D iso-probability contours that switches automatically among equal-tailed sample intervals, highest-density KDE intervals, one-tailed limits against active prior boundaries, and prior-dominated no-limit cases.[^lewis-2025]

## Key Facts

- **Subtype:** code
- **Domain:** Cosmological parameter estimation and Monte Carlo posterior analysis[^lewis-2025]
- **Key Specifications:** Python package providing programmatic and interactive GUI interfaces compatible with `numpy` arrays, **Cobaya** (`entities/cobaya`, candidate), and **ArviZ** (`entities/arviz`, candidate); computes binned FFT-convolved 1D and 2D KDEs in a fraction of a second for $\mathcal{O}(10^4)$ correlated samples, with $\mathcal{O}(h^2)$ residual boundary bias via a linear boundary kernel.[^lewis-2025]

## Relevance

Developed primarily for cosmological parameter estimation (e.g., [Planck](../entities/planck.md)), GetDist provides standardized posterior density estimation, convergence assessment, and limit reporting across **Bayesian Inference** (`concepts/bayesian-inference`, candidate) workflows.[^lewis-2025] Its effective-sample-size scaling explicitly accounts for autocorrelation in MCMC chains—where good convergence typically requires $\mathcal{O}(1000)$ independent-equivalent samples and even more KDE-equivalent samples—as well as non-uniform importance weights and hard parameter priors.[^lewis-2025]

## Related

- [Planck](../entities/planck.md) — primary cosmological parameter estimation effort motivating GetDist's development[^lewis-2025]
- **Cobaya** (`entities/cobaya`, candidate) — compatible cosmological sampling framework[^lewis-2025]
- **ArviZ** (`entities/arviz`, candidate) — compatible Bayesian inference analysis library[^lewis-2025]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — statistical framework whose MCMC, nested, and importance-sampled chains GetDist summarizes and visualizes[^lewis-2025]

## Source History

- [lewis-2025](../sources/lewis-2025.md) — technical reference describing GetDist's binned FFT KDE implementation, linear boundary correction, effective-sample-size bandwidth selection, and credible-interval algorithms[^lewis-2025]

[^lewis-2025]: GetDist: a Python package for analysing Monte Carlo samples. human:lewis-antony. 2025.
