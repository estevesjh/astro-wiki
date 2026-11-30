---
type: Source
title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
description: "Introduces a dynamic importance nested sampling algorithm boosted by neural network regression and its open-source Python implementation NAUTILUS for high-efficiency Bayesian posterior and evidence estimation."
tags: ["methods", "bayesian-inference", "nested-sampling"]
aliases: ["2023MNRAS.525.3181L", "2306.16923"]
bibcode: "2023MNRAS.525.3181L"
arxiv: "2306.16923"
doi: "10.1093/mnras/stad2441"
year: 2023
first_author: "Lange, Johannes U."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.525.3181L"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.525.3181L"
    title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
    author: "human:lange"
    last_modified: "2023-01-01T00:00:00Z"
---

# Lange (2023): NAUTILUS: boosting Bayesian importance nested sampling with deep learning

## Summary

This paper presents a neural-network-boosted importance nested sampling (INS) algorithm for Bayesian posterior and evidence estimation, along with `nautilus`, an open-source, MIT-licensed Python reference implementation.[^raw] Unlike standard nested sampling (NS) and Markov chain Monte Carlo (MCMC) methods that discard rejected proposals, INS retains all likelihood evaluations by defining non-overlapping shells from shrinking bounding volumes and assigning each sample an importance weight based on a pseudo-importance sampling density.[^raw] Unlike the earlier INS implementation in [MultiNest](../entities/multinest.md), which assumed strictly nested bounding volumes, `nautilus` tracks all shells explicitly and adds a dynamic sampling phase after exploration to target a desired effective sample size.[^raw]

During the exploration phase, `nautilus` trains neural network regressors on all previously evaluated points to construct tighter proposal volumes inside multi-ellipsoidal bounds around the live set.[^raw] In benchmarks spanning synthetic likelihoods and real-world applications in exoplanet radial-velocity fitting, galaxy spectral energy distribution (SED) fitting, and cosmology, `nautilus` requires fewer likelihood evaluations and achieves higher sampling efficiency—often by more than an order of magnitude—than [emcee](../entities/emcee.md), **dynesty** (`entities/dynesty`, candidate), **UltraNest** (`entities/ultranest`, candidate), and **pocoMC** (`entities/pocomc`, candidate), while maintaining accurate posterior uncertainties and $\sim 1\%$ precision on Bayesian evidence estimates.[^raw]

## Key Claims & Measurements

- **Sampling efficiency:** After the initial exploration phase, `nautilus` often constructs an importance function close enough to the target posterior to sample at $\eta \sim 0.1 - 1$ ($25\%$ to near $100\%$ efficiency), exceeding all tested samplers by more than an order of magnitude in many applications.[^raw]
- **Default convergence targets:** Exploration stops when the fractional evidence remaining in the live set drops below $f_{\rm live} = \mathcal{Z}_{\rm live} / \mathcal{Z} < 0.01$ ($<1\%$), and the sampling phase targets an effective sample size $N_{\rm eff} > 10,000$, corresponding to $\Delta \log \mathcal{Z} \approx N_{\rm eff}^{-1/2} \approx 0.01$ ($\sim 1\%$ relative scatter in evidence).[^raw]
- **K2-24 exoplanet benchmark (14 free parameters):** `nautilus` requires fewer than $100,000$ likelihood evaluations on average and achieves the highest sampling efficiency among tested samplers, while all tested samplers agree on Bayesian evidence within $\Delta \log \mathcal{Z} = 0.2$ on average; **pocoMC** (`entities/pocomc`, candidate) and **dynesty** (`entities/dynesty`, candidate) with random walk sampling underestimate parameter uncertainties by $1$ to $2\%$.[^raw]
- **Computational overhead:** On-the-fly neural network training takes only a few minutes on a 2018 Ryzen 27000U laptop CPU for the real-world applications tested, and the algorithm is embarrassingly parallelizable up to $\sim N_{\rm update}$ (hundreds to thousands of CPUs).[^raw]
- **Dimensionality limit:** Standard numerical quadrature scales as $\mathcal{O}(\exp(N_{\rm dim}))$; `nautilus` scales comparably to region slice samplers in tested dimensions but is not expected to perform well for $N_{\rm dim} \gtrsim 50$.[^raw]

## Key Equations & Formalism

- **Bayes' theorem and Bayesian evidence:**
  $$P(\mathbf{\Theta} | D) = \frac{\mathcal{L} (D | \mathbf{\Theta}) \pi(\mathbf{\Theta})}{\mathcal{Z}(D)} \, , \qquad \mathcal{Z}(D) = \int \mathcal{L}(D | \mathbf{\Theta}) \pi(\mathbf{\Theta}) d\mathbf{\Theta}$$
  where $\mathbf{\Theta}$ are the model parameters, $D$ is the observational data, $\mathcal{L}(D | \mathbf{\Theta})$ is the likelihood, $\pi(\mathbf{\Theta})$ is the prior, and $\mathcal{Z}(D)$ is the Bayesian model evidence.[^raw]

- **Non-overlapping shells and pseudo-importance sampling density:**
  $$S_i = B_i \setminus \left( \cup_{k=i+1}^{N_{\rm shells}} B_k \right) \, , \qquad g(\mathbf{\Theta}) = \frac{N_i}{V_i}$$
  where $B_i$ is the $i$-th bounding volume, $S_i$ is the $i$-th non-overlapping shell of volume $V_i$, and $N_i$ is the number of points sampled uniformly within $S_i$.[^raw]

- **Importance weights and total evidence estimator:**
  $$w = \frac{\mathcal{L} (D | \mathbf{\Theta}) \pi(\mathbf{\Theta})}{g(\mathbf{\Theta})} \, , \qquad \mathcal{Z} (D) = \sum_k w_k$$
  allowing all evaluated points across shells to contribute to both posterior and evidence estimates.[^raw]

- **Effective sample size and optimal dynamic shell sampling:**
  $$N_{\rm eff} = \frac{\left[ \sum w_k \right]^2}{\sum w_k^2} \, , \qquad \eta_i = \frac{N_{{\rm eff}, i}}{N_i} \, , \qquad i = \arg\max_i \frac{\mathcal{Z}_i}{(N_{{\rm eff}, i} N_i)^{1/2}}$$
  where $\mathcal{Z}_i = V_i \langle \mathcal{L} \rangle_i$ is the evidence in shell $S_i$ and $\eta_i$ is the shell sampling efficiency; adding points to the shell maximizing $\mathcal{Z}_i \eta_i^{-1/2} N_i^{-1}$ yields total efficiency $\eta = \left[ \sum \eta_i^{-1/2} (\mathcal{Z}_i / \mathcal{Z}) \right]^{-2}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{\Theta}$ | Model parameter vector | unit hypercube $[0, 1)^{N_{\rm dim}}$ after prior transform |
| $D$ | Observational data | dimensionless |
| $P(\mathbf{\Theta} \mid D)$ | Posterior probability density | normalized ($\int P d\mathbf{\Theta} = 1$) |
| $\mathcal{L}(D \mid \mathbf{\Theta})$ | Likelihood function | problem-dependent |
| $\pi(\mathbf{\Theta})$ | Prior probability density | $\pi(\mathbf{\Theta}) \equiv 1$ on unit hypercube |
| $\mathcal{Z}(D)$ | Bayesian model evidence | integral of $\mathcal{L}\pi$ over prior |
| $N_{\rm dim}$ | Number of model parameters | dimensionless |
| $N_{\rm live}$ | Number of points in the live set | dimensionless |
| $N_{\rm update}$ | Likelihood-improving updates before drawing a new bound | dimensionless |
| $B_i, S_i$ | $i$-th bounding volume and non-overlapping shell | subsets of unit hypercube |
| $V_i, N_i$ | Volume and sample count of shell $S_i$ | dimensionless |
| $g(\mathbf{\Theta})$ | Pseudo-importance sampling density | $N_i / V_i$ |
| $w_k$ | Importance weight of sample $k$ | $\mathcal{L}\pi / g$ |
| $N_{\rm eff}$ | Effective posterior sample size | dimensionless (default target $> 10{,}000$) |
| $\eta, \eta_i$ | Total and per-shell sampling efficiency | $N_{\rm eff} / N$ |
| $f_{\rm live}$ | Fraction of evidence remaining in the live set | $\mathcal{Z}_{\rm live} / \mathcal{Z}$ (default stop $< 0.01$) |

## Data, Mocks & Tools Used

- [NAUTILUS](../entities/nautilus.md) — Reference open-source Python implementation of the neural-network-boosted INS algorithm introduced in this work.[^raw]
- **scikit-learn** (`entities/scikit-learn`, candidate) — Used for the neural network regression models trained on the fly to define proposal bounds.[^raw]
- [emcee](../entities/emcee.md) — Ensemble MCMC sampler benchmarked against `nautilus`.[^raw]
- **dynesty** (`entities/dynesty`, candidate) — Dynamic nested sampling package benchmarked (with uniform and slice/random-walk sampling) against `nautilus`.[^raw]
- **UltraNest** (`entities/ultranest`, candidate) — Nested sampling package benchmarked against `nautilus`.[^raw]
- **pocoMC** (`entities/pocomc`, candidate) — Preconditioned Monte Carlo sampler benchmarked against `nautilus`.[^raw]
- [MultiNest](../entities/multinest.md) — Earlier ellipsoidal NS/INS implementation compared conceptually regarding shell-containment assumptions and evidence bias.[^raw]
- **exoplanet** (`entities/exoplanet`, candidate) — Package providing the 14-parameter K2-24 radial-velocity exoplanet benchmark.[^raw]
- [Astropy](../entities/astropy.md), **bagpipes** (`entities/bagpipes`, candidate), **halotools** (`entities/halotools`, candidate), **NumPy** (`entities/numpy`, candidate), **SciPy** (`entities/scipy`, candidate), **TabCorr** (`entities/tabcorr`, candidate) — Supporting scientific software packages used in the benchmarks and analysis.[^raw]

## Entities Mentioned

- [NAUTILUS](../entities/nautilus.md) — Primary software package introduced by this paper.
- [emcee](../entities/emcee.md) — Widely used MCMC sampler compared in benchmarks.
- **dynesty** (`entities/dynesty`, candidate) — Dynamic nested sampler compared in benchmarks.
- **UltraNest** (`entities/ultranest`, candidate) — Nested sampler compared in benchmarks.
- **pocoMC** (`entities/pocomc`, candidate) — Normalizing-flow-assisted preconditioned Monte Carlo sampler compared in benchmarks.
- [MultiNest](../entities/multinest.md) — Ellipsoidal nested sampling and original INS implementation.
- [PolyChord](../entities/polychord.md) — Slice-based nested sampling code mentioned in the literature review.
- **i-nessai** (`entities/i-nessai`, candidate) — Concurrent normalizing-flow INS implementation noted in the discussion.
- **scikit-learn** (`entities/scikit-learn`, candidate) — Machine learning library providing the neural network implementation.

## Concepts Covered

- [Bayesian Inference](../concepts/bayesian-inference.md) — Core subject: posterior sampling and Bayesian model evidence estimation via neural-network-boosted importance nested sampling.

## Limitations & Caveats

- **High-dimensional bottleneck ($N_{\rm dim} \gtrsim 50$):** Because proposals are drawn from a union of bounding ellipsoids before filtering with the neural network, the volume fraction where the network predicts high likelihood can become negligibly small at $N_{\rm dim} \gtrsim 50$, causing excessive proposal rejections before likelihood evaluation.[^raw]
- **Missed modes / Rosenbrock failure mode:** As demonstrated on the Rosenbrock likelihood, parts of the high-likelihood region can be missed during exploration if assigned an effectively zero sampling probability; convergence checks with varying $N_{\rm live}$ are required.[^raw]
- **Pseudo-importance bias:** Defining $g(\mathbf{\Theta})$ a posteriori from exploration bounds subtly violates random-sampling assumptions and can introduce percent-level biases in posterior and evidence estimates unless exploration-phase points are discarded and resampled during the sampling phase.[^raw]
- **Low-cost likelihood overhead:** For computationally inexpensive likelihoods where only approximate results are needed, on-the-fly neural network training makes `nautilus` less advantageous than low-overhead samplers such as [MultiNest](../entities/multinest.md) with small $N_{\rm live}$.[^raw]

## Key Figures

- `exploration.pdf` — Schematic diagram of the INS exploration phase showing progressive sampling from shrinking bounding volumes.[^raw]
- `posterior.pdf` — Schematic illustration of how samples from non-overlapping shells are importance-weighted by $\mathcal{L}/g$ and combined to estimate the posterior.[^raw]
- `bounds.pdf` — Diagram of neural-network-boosted proposal bound construction on the two-dimensional Rosenbrock likelihood.[^raw]
- `funnel-20_x1_posterior.pdf` — Posterior comparison figure for the 20-dimensional funnel benchmark.[^raw]
- `loggamma-30_x10_posterior.pdf` — Posterior comparison figure for the 30-dimensional log-gamma benchmark.[^raw]
- `rosenbrock-10_full_posterior.pdf` — Full posterior figure for the 10-dimensional Rosenbrock benchmark.[^raw]
- `rosenbrock-10_x8_posterior.pdf` — Marginalized posterior figure for parameter $x_8$ in the 10-dimensional Rosenbrock benchmark.[^raw]
- `non-nested.pdf` — Diagnostic figure illustrating non-nested bounding volumes.[^raw]
- `performance.pdf` — Benchmark performance comparison across samplers.[^raw]
- `scaling_only.pdf` — Dimensionality scaling comparison figure.[^raw]

[^raw]: Lange, Johannes U. (2023). "NAUTILUS: boosting Bayesian importance nested sampling with deep learning." 2023MNRAS.525.3181L.
