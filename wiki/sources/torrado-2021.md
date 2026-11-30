---
type: Source
title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
description: "Introduces Cobaya, a modular Python framework for Bayesian analysis of hierarchical physical models that automates dependency-based parameter blocking, intermediate result caching, and fast-slow oversampling or dragging."
tags: ["cosmology", "bayesian-inference", "software"]
aliases: ["2021JCAP...05..057T", "2005.05290"]
bibcode: "2021JCAP...05..057T"
arxiv: "2005.05290"
doi: "10.48550/arXiv.2005.05290"
year: 2021
first_author: "Torrado, Jesús"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021JCAP...05..057T"
sources:
  - id: "raw"
    resource: "../../raw/2021JCAP...05..057T"
    title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
    author: "human:torrado"
    last_modified: "2021-01-01T00:00:00Z"
---

# Torrado (2021): Cobaya: code for Bayesian analysis of hierarchical physical models

## Summary
Cobaya ("COde for BAYesian Analysis") is a general-purpose Python framework for Bayesian parameter estimation, posterior maximization, and importance reweighting in hierarchical physical models with complex internal interdependencies.[^raw] Rather than requiring users to write custom pipeline glue or manual caching logic, Cobaya uses Python introspection and explicit component requirement declarations (`get_requirements` and `get_can_provide`) to construct a non-circular dependency graph across priors, theory components, and likelihoods.[^raw]

To exploit computational speed hierarchies between slow theoretical predictions and fast experimental nuisance calculations, Cobaya automatically groups parameters into dependency blocks, caches intermediate outputs, and sorts block evaluation order to minimize total sampling cost.[^raw] It supports adaptive MCMC (adapted from CosmoMC) with oversampling or fast-slow dragging, nested slice sampling via PolyChord, and posterior/likelihood maximization via SciPy and Py-BOBYQA, while supporting hybrid OpenMP/MPI parallelization for HPC clusters.[^raw]

Although domain-agnostic, Cobaya ships with choice-agnostic interfaces and automated installers for cosmological Boltzmann solvers (CAMB and CLASS) and cosmological likelihoods, allowing external Python packages to plug in theory or likelihood classes without modifying Cobaya's source code.[^raw]

## Key Claims & Measurements
- Cobaya achieves sub-millisecond overhead per posterior evaluation while supporting hybrid OpenMP/MPI parallelization.[^raw]
- Parameter block ordering is solved by brute-force minimization of the expected evaluation cost, which is tractable because the number of parameter blocks in typical applications is $\lesssim 10$.[^raw]
- The MCMC sampler uses a default global oversampling power of $o = 0.4$ as a balance between faster exploration of fast subspaces and total runtime; $o = 1$ allocates equal computing time to varying each parameter (or twice as much per fast parameter in dragging mode due to two likelihood evaluations per step).[^raw]
- Output chains are thinned by the total oversampling factor by default to prevent excessively large output files and save I/O time.[^raw]
- In the illustrative Gaussian-ring YAML example, the likelihood has radius $1$ and standard deviation $0.02$ over a uniform prior $(x,y) \in (0,2)^2$ combined with a Gaussian prior of standard deviation $0.3$ along $x=y$.[^raw]
- In the cosmological demonstration (`FeaturePrimordialPk`), a primordial scalar power spectrum with a lognormal-enveloped linear oscillation is evaluated over $k \in [10^{-6}, 10)$ with $k_{\mathrm{pivot}} = 0.05$, $n_{\mathrm{samples\_wavelength}} = 20$, step $\delta k = \min(0.0005, l/20)$, and a high-$k$ prior cutoff at $k_{\mathrm{high}} = 0.25$ and $A_{\min} = 5 \times 10^{-3}$.[^raw]

## Key Equations & Formalism
- **Bayes' theorem for model parameter inference**:
  $$P(\theta \mid \mathcal{D}, \mathcal{M}) = \frac{\mathcal{L}(\mathcal{D} \mid \mathcal{M}(\theta))\, P(\theta \mid \mathcal{M})}{P(\mathcal{D} \mid \mathcal{M})}$$
  where $\theta$ are parameters of model $\mathcal{M}$ given data $\mathcal{D}$, $\mathcal{L}(\mathcal{D} \mid \mathcal{M}(\theta))$ is the likelihood, $P(\theta \mid \mathcal{M})$ is the prior, and $P(\mathcal{D} \mid \mathcal{M})$ is the Bayesian evidence.[^raw]

- **Hierarchical Gaussian likelihood**:
  $$O_{\mathcal{D}} \sim \mathcal{N}\!\left(\mathcal{F}_{\mathcal{E}}(O_{\mathcal{T}}),\, \Sigma_{\mathcal{E},\mathcal{T}}\right)$$
  where observed summary data $O_{\mathcal{D}}$ are compared to theoretical observables $O_{\mathcal{T}}$ passed through an experimental pipeline $\mathcal{F}_{\mathcal{E}}$, with covariance $\Sigma_{\mathcal{E},\mathcal{T}}$ depending on both theory $\mathcal{T}$ and experiment $\mathcal{E}$.[^raw]

- **Optimal parameter-block ordering with oversampling**:
  $$\hat{\sigma} = \operatorname*{arg\,min}_{\sigma \in \mathrm{Sym}(N)} \tilde{\mathbf{n}}_\sigma^{\mathrm{T}} \, \tilde{\mathbf{t}}_\sigma$$
  where $\sigma$ permutes the $N$ parameter blocks, $\tilde{\mathbf{n}}_\sigma$ has components $n_i O_i$ (parameter count times oversampling factor), and $\tilde{\mathbf{t}}_\sigma$ is the corresponding evaluation-time vector.[^raw]

- **Power-law oversampling factor per block**:
  $$O_i = \left\lfloor \left(\frac{\tilde{t}_1}{\tilde{t}_i}\right)^{o} \right\rfloor$$
  where $\tilde{t}_1$ is the cumulative computation time of the slowest block, $\tilde{t}_i$ is that of block $i$, and $o$ is the global oversampling power.[^raw]

- **Primordial feature power spectrum (cosmological demo)**:
  $$P(k) = A_s \left(\frac{k}{k_{\mathrm{pivot}}}\right)^{n_s - 1} \left[1 + A \exp\!\left(-\frac{1}{2}\left(\frac{\log_{10}(k/c)}{w}\right)^2\right)\sin\!\left(\frac{2\pi k}{l}\right)\right]$$
  where $A_s$ and $n_s$ are the standard power-law amplitude and tilt at $k_{\mathrm{pivot}}$, and $A$, $l$, $c$, and $w$ are the feature amplitude, wavelength, lognormal center, and $\log_{10}$-width.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\theta$ | Model parameter vector | model-dependent |
| $\mathcal{D}$ | Observational dataset | — |
| $\mathcal{M}$ | Physical/statistical model | — |
| $\mathcal{T}$ | Deterministic theoretical model | — |
| $\mathcal{E}$ | Experimental/nuisance model | — |
| $O_{\mathcal{D}}$ | Observed summary observable | observable-dependent |
| $O_{\mathcal{T}}$ | Theoretical prediction for the observable | observable-dependent |
| $\Sigma_{\mathcal{E},\mathcal{T}}$ | Data covariance matrix | observable units squared |
| $O_i$ | Oversampling factor for parameter block $i$ | dimensionless integer |
| $o$ | Global oversampling power | dimensionless |
| $\tilde{t}_i$ | Cumulative computation time for block $i$ | time |
| $k_{\mathrm{pivot}}$ | Pivot wavenumber for primordial power spectrum | $\mathrm{Mpc}^{-1}$ (demo: $0.05$) |

## Data, Mocks & Tools Used
- [CAMB](../entities/camb.md) — Supported cosmological Boltzmann solver; used in the delensed CMB demonstration (`CAMBdata` / `get_partially_lensed_cls`).[^raw]
- [CLASS](../entities/class.md) — Supported cosmological Boltzmann solver interfaced out-of-the-box by Cobaya.[^raw]
- [PolyChord](../entities/polychord.md) — Interfaced nested slice sampler capable of using Cobaya's automated parameter blocking and oversampling.[^raw]
- **SciPy** (`entities/scipy`, candidate) — Provides 1D continuous prior distributions (`scipy.stats`) and posterior/likelihood minimizers.[^raw]
- **Py-BOBYQA** (`entities/py-bobyqa`, candidate) — Derivative-free optimizer interfaced for posterior and likelihood maximization.[^raw]

## Entities Mentioned
- [Cobaya](../entities/cobaya.md) — Subject of the paper; modular Python Bayesian analysis framework.[^raw]
- [CAMB](../entities/camb.md) — Cosmological Boltzmann code interfaced for theory calculations.[^raw]
- [CLASS](../entities/class.md) — Cosmological Boltzmann code interfaced for theory calculations.[^raw]
- **CosmoMC** (`entities/cosmomc`, candidate) — Predecessor cosmological MCMC code from which Cobaya's MCMC algorithms are adapted.[^raw]
- **MontePython** (`entities/montepython`, candidate) — Comparable Python cosmological parameter estimation framework.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Comparable modular cosmological inference framework.[^raw]
- [PolyChord](../entities/polychord.md) — Nested sampling package interfaced with Cobaya.[^raw]

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — Core statistical framework: MCMC sampling, fast-slow dragging, nested sampling, importance reweighting, and posterior maximization.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Partially delensed CMB angular power spectra ($C_\ell^{TT,EE,BB,TE}$) modeled in the cosmological use case via `Alens_delens`.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Parameter-dependent covariance $\Sigma_{\mathcal{E},\mathcal{T}}$ in hierarchical Gaussian likelihoods and proposal covariance construction.[^raw]

## Limitations & Caveats
- Brute-force optimization of parameter block ordering assumes a modest number of parameter blocks ($\lesssim 10$).[^raw]
- Fast-slow dragging supports only binary fast-slow splits; multi-level dragging is not implemented because its overhead is unlikely to pay off unless slow parameters are extremely slow.[^raw]
- Because Python is an interpreted language, heavy loops must be offloaded to compiled backends (e.g., NumPy, Numba, Cython, or C/Fortran extensions) to avoid performance bottlenecks.[^raw]
- No single oversampling power $o$ is universally optimal across posteriors; the default $o = 0.4$ is a heuristic compromise.[^raw]
- Cobaya does not redistribute most original likelihoods, datasets, or theory codes, instead providing automated installers for stock external distributions.[^raw]

## Key Figures
- `img_diagram.pdf` — Simplified architecture of Cobaya showing the `Model`, `Sampler`, `Parameterization`, `Provider`, `TheoryCollection`, and `LikelihoodCollection` classes and parameter flow.[^raw]
- `img_optsort_l8_p1t20_sm2t0.pdf` — Illustration of the optimal parameter-block sorting algorithm.[^raw]
- `img_triangle.pdf` — Marginalized 1D and 2D posterior density triangle plot for the Gaussian-ring MCMC example.[^raw]
- `img_rtheta.pdf` — Polar-coordinate (`r`, `theta`) parameterization results figure.[^raw]
- `img_cosmo_demo.pdf` — Results figure from the partially delensed CMB primordial-feature cosmological demonstration.[^raw]

[^raw]: Torrado, Jesús (2021). "Cobaya: code for Bayesian analysis of hierarchical physical models." 2021JCAP...05..057T.
