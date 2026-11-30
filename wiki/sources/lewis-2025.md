---
type: Source
title: "GetDist: a Python package for analysing Monte Carlo samples"
description: "Technical reference for GetDist, a Python package for analyzing correlated and weighted Monte Carlo samples using boundary-corrected kernel density estimation, automated bandwidth selection, and credible-interval estimation."
tags: ["cosmology", "bayesian-inference", "kernel-density-estimation"]
aliases: ["2025JCAP...08..025L", "1910.13970"]
bibcode: "2025JCAP...08..025L"
arxiv: "1910.13970"
doi: "10.48550/arXiv.1910.13970"
year: 2025
first_author: "Lewis, Antony"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...08..025L"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...08..025L"
    title: "GetDist: a Python package for analysing Monte Carlo samples"
    author: "human:lewis"
    last_modified: "2025-01-01T00:00:00Z"
---

# Lewis (2025): GetDist: a Python package for analysing Monte Carlo samples

## Summary

GetDist is a Python package for analyzing Monte Carlo (MC) parameter samples—such as those produced by Markov Chain Monte Carlo (MCMC), nested sampling, and importance sampling—and computing marginalized one- and two-dimensional probability densities, convergence diagnostics, parameter tables, and publication-quality figures.[^raw] To achieve fast evaluation on $\mathcal{O}(10^4)$ or more correlated samples, the package bins weighted samples onto a fine grid and computes Kernel Density Estimates (KDEs) via Fast Fourier Transform (FFT) convolutions in a fraction of a second.[^raw]

The baseline density estimator pairs a linear boundary kernel with multiplicative bias correction to handle sharp prior boundaries without introducing severe density underestimation or leakage into disallowed parameter regions.[^raw] Bandwidth selection extends the fixed-point method of Botev et al. (2010) using heuristics and optimization results scaled by an effective sample size that accounts for both MCMC sample correlations and importance weights, while 2D KDEs employ an automatically determined elliptical Gaussian kernel for correlated parameters.[^raw]

GetDist also implements a multi-step algorithm to report 1D credible intervals and 2D iso-probability contours, automatically switching among equal-tailed sample intervals, highest-density KDE intervals, one-tailed limits against active prior boundaries, or prior-dominated no-limit cases.[^raw] While developed primarily for cosmological parameter estimation (e.g., Planck), the package provides general-purpose programmatic and interactive GUI tools compatible with numpy arrays, Cobaya, and ArviZ.[^raw]

## Key Claims & Measurements

- **Effective sample size requirements:** Good MCMC convergence typically requires $\mathcal{O}(1000)$ independent-equivalent samples, and even more KDE-equivalent samples; for typical $\mathcal{O}(10^4)$ correlated samples, FFT-based binned KDEs evaluate in a fraction of a second.[^raw]
- **Boundary bias order:** Away from boundaries and for symmetric kernels, KDE expectation is unbiased to linear order with $\mathcal{O}(h^2)$ second-order curvature bias; near a boundary, normalizing by $(K_h \ast B)$ removes zeroth-order bias, and a linear boundary kernel reduces residual bias to $\mathcal{O}(h^2)$ even approaching the boundary.[^raw]
- **Default parameter range:** Initial working parameter ranges exclude extreme outliers using `range_confidence = 0.001`, spanning `99.8%` of the total sample weight before adjusting for nearby hard priors (`limmin`, `limmax`).[^raw]
- **Default credible intervals and tail thresholds:** GetDist computes `68%`, `95%`, and `99%` credible intervals by default, using Gaussian tail-to-peak density ratios (`max_frac_twotail`) of approximately `0.6099` (`68%`) and `0.1465` (`95%`) to detect prior-truncated tails.[^raw]
- **Equal-tailed vs. highest-density switch:** Two-tailed limits report the sample-based equal-tailed interval when the absolute difference between the KDE densities at the two tail bounds is less than `credible_interval_threshold` (default `0.05`) of the peak KDE density, and switch to the highest-density KDE interval otherwise.[^raw]
- **Correlation length cutoff:** When summing autocorrelations to estimate the effective sample size $N_{\rm eff}^{\rm var} = n / L_X^s$, the sum is truncated at the lag where the correlation falls below `0.05` to avoid sampling noise.[^raw]

## Key Equations & Formalism

- **Weighted sample mean estimator and unbiasedness condition:**
  $$\hat{\bar{F}} = \frac{1}{N}\sum_{i=1}^n w_i F(\mathbf{X}_i), \qquad \frac{\langle w(\mathbf{X}_i)\rangle_p f_p(\mathbf{X}_i)}{\langle w \rangle_p} = f(\mathbf{X}_i)$$
  where $N = \sum_{i=1}^n w_i$ is the total weight across $n$ samples $\mathbf{X}_i$, and $f_p(w_i, \mathbf{X}_i)$ is the sampling distribution for importance sampling or stationary MCMC chains.[^raw]
- **Weighted binned KDE estimator:**
  $$\hat{f}(\mathbf{x}) = \frac{1}{N} \sum_{i=1}^n w_i K_h(\mathbf{x}-\mathbf{X}_i) \approx \frac{1}{N} H \ast K_h$$
  where $H$ is the finely binned weighted sample histogram and $K_h$ is a zero-centered (slightly truncated) Gaussian kernel of width $h$.[^raw]
- **Linear boundary kernel:**
  $$K'_h(\mathbf{x}) = K_h(\mathbf{x})\left(A_0 + A_1^i x_i\right), \qquad A_0 = \frac{1}{W_0 - W_1^i W_2^{ij} W_1^j}, \qquad A_1^i = -[W_2^{-1}]^{ij} W_1^j A_0$$
  where $W_0 \equiv (K_h \ast B)$, $W_1^i \equiv (K_h^i \ast B)$, $W_2^{ij} \equiv (K_h^{ij} \ast B)$, and $B(\mathbf{x})$ is the allowed-region indicator (zero outside priors, one inside).[^raw]
- **Positive boundary-corrected pilot estimator:**
  $$\hat{f}_P \equiv \bar{f}\exp\left(\hat{f}/\bar{f}-1\right)$$
  where $\bar{f}$ is the zeroth-order de-biased kernel normalized by $(K_h \ast B)$, ensuring non-negativity when linear boundary kernels produce negative values.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{X}_i$ | $i$-th Monte Carlo sample point in parameter space | parameter units |
| $w_i$ | Sample weight (integer step count for MCMC or importance weight) | dimensionless |
| $n$ | Number of distinct sample points | dimensionless |
| $N$ | Total sample weight $\sum_{i=1}^n w_i$ | dimensionless |
| $f(\mathbf{x})$ | Target probability density function | inverse parameter volume |
| $\hat{f}(\mathbf{x})$ | Kernel density estimate of $f(\mathbf{x})$ | inverse parameter volume |
| $K_h(\mathbf{x})$ | Symmetric smoothing kernel with width parameter $h$ | inverse parameter volume |
| $H_b(\mathbf{x}_b)$ | Weighted sample count in bin $b$ centered at $\mathbf{x}_b$ | dimensionless |
| $B(\mathbf{x})$ | Boundary mask (1 in allowed region, 0 in disallowed region) | dimensionless |
| $W_0, W_1^i, W_2^{ij}$ | Convolutions of kernel moments $K_h, K_h^i, K_h^{ij}$ with $B(\mathbf{x})$ | dimensionless / parameter powers |
| $N_{\rm eff}^{\rm var}$ | Effective sample size for variance/mean error estimation | dimensionless |
| $L_X^s$ | Correlation length in sample units ($n / N_{\rm eff}^{\rm var}$) | samples |

## Data, Mocks & Tools Used

- [GetDist](../entities/getdist.md) — Python package documented and analyzed in this paper for KDE density estimation, convergence diagnostics, LaTeX parameter tables, and plotting.[^raw]
- [Planck Collaboration](../entities/planck.md) — Planck 2018 baseline cosmological parameter chains used to demonstrate 1D/2D triangle plots, tight $H_0$–$\Omega_{\rm m}$ correlations, and a hard $z_{\rm re} > 6.5$ prior.[^raw]
- [Cobaya](../entities/cobaya.md) — Sampling package with built-in GetDist integration propagating parameter names, labels, and prior bounds.[^raw]
- **ArviZ** (`entities/arviz`, candidate) — Bayesian analysis library supported via a GetDist import function (including chains from **PyMC** (`entities/pymc`, candidate)).[^raw]
- **matplotlib** (`entities/matplotlib`, candidate) — Plotting backend used by GetDist for publication-quality figures.[^raw]

## Entities Mentioned

- [GetDist](../entities/getdist.md) — Core software package described in the paper.
- [Planck Collaboration](../entities/planck.md) — Source of example cosmological MCMC chains (`PCP2018`) and default summary-table conventions.
- [Cobaya](../entities/cobaya.md) — Cosmological sampler with native GetDist metadata interface.
- **ArviZ** (`entities/arviz`, candidate) — Bayesian diagnostic library with GetDist import support.
- **PyMC** (`entities/pymc`, candidate) — Probabilistic programming framework used with ArviZ.
- **matplotlib** (`entities/matplotlib`, candidate) — Visualization library underlying GetDist plots.

## Concepts Covered

- [Bayesian Inference](../concepts/bayesian-inference.md) — Marginalization, posterior density estimation, and credible interval reporting from Monte Carlo chains.
- **Kernel Density Estimation** (`concepts/kernel-density-estimation`, candidate) — FFT-binned Gaussian KDEs, automated bandwidth selection, linear boundary kernels, and multiplicative bias correction.
- **Markov Chain Monte Carlo** (`concepts/mcmc-sampling`, candidate) — Correlated and weighted chains, autocorrelation lengths, and effective sample size estimation.
- **Credible Intervals** (`concepts/credible-intervals`, candidate) — Equal-tailed vs. highest-density 1D limits, one-tailed boundary limits, and 2D iso-probability contours.

## Limitations & Caveats

- **Stationarity assumption:** The KDE and effective-sample-size estimators assume stationary sampling, which may not hold for non-stationary methods such as nested sampling.[^raw]
- **Non-axis-aligned prior bandwidths:** Kernel smoothing scale optimization does not explicitly account for prior boundaries except when priors are aligned with the parameter axes, which can lead to suboptimal bandwidths for general tilted boundaries.[^raw]
- **Multimodal distributions with varying scales:** Using a single global smoothing kernel is suboptimal for complex, strongly multimodal posteriors whose modes have widely differing characteristic widths.[^raw]
- **Density-focused bandwidth criterion:** Kernel widths are optimized solely for global density estimation (MISE) rather than task-specific criteria such as tail confidence limit accuracy.[^raw]
- **Single-parameter effective sample size:** The correlation-length and $N_{\rm eff}^{\rm var}$ estimator treats each parameter individually and is therefore generally an optimistic upper limit when parameters are correlated.[^raw]

## Key Figures

- `samples.pdf` — Triangle plot of Planck 2018 baseline cosmological MCMC chains showing 1D/2D 68% and 95% KDE contours, thinned samples colored by $\theta_*$, $H_0$–$\Omega_{\rm m}$ correlation, and the hard prior $z_{\rm re} > 6.5$.[^raw]
- `hist.pdf` — Histogram of samples drawn from a truncated Gaussian distribution with $x > 1$.[^raw]
- `boundaries.pdf` — Comparison of 1D density estimates near the $x > 1$ boundary using different boundary kernels without multiplicative bias correction.[^raw]
- `boundaries2D.pdf` — 2D 68% and 95% density contours near a sharp, non-axis-aligned linear prior constraint comparing uncorrected (dashed) and boundary-corrected (filled) KDEs.[^raw]
- `compare_method_1d_N10000.pdf` — 1D KDE method comparison for $N = 10000$ samples.[^raw]
- `compare_method_2d_N10000.pdf` — 2D KDE method comparison for $N = 10000$ samples.[^raw]
- `test_dists_1D_mbc1_bco1_N10000.pdf` — 1D test distributions with multiplicative bias correction and boundary correction for $N = 10000$ samples.[^raw]
- `test_dists_2D_mbc1_bco1_N10000.pdf` — 2D test distributions with multiplicative bias correction and boundary correction for $N = 10000$ samples.[^raw]

[^raw]: Lewis, Antony (2025). "GetDist: a Python package for analysing Monte Carlo samples." 2025JCAP...08..025L.
