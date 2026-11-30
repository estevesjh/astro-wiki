---
type: Source
title: "emcee: The MCMC Hammer"
description: "Introduces emcee, an open-source, parallelized Python implementation of the Goodman & Weare (2010) affine-invariant ensemble Markov chain Monte Carlo sampler."
tags: ["methods", "bayesian-inference", "mcmc"]
aliases: ["2013PASP..125..306F", "1202.3665"]
bibcode: "2013PASP..125..306F"
arxiv: "1202.3665"
doi: "10.1086/670067"
year: 2013
first_author: "Foreman-Mackey, Daniel"
journal: "PASP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013PASP..125..306F"
sources:
  - id: "raw"
    resource: "../../raw/2013PASP..125..306F"
    title: "emcee: The MCMC Hammer"
    author: "human:foreman-mackey"
    last_modified: "2013-01-01T00:00:00Z"
---

# Foreman-Mackey (2013): emcee: The MCMC Hammer

## Summary

Foreman-Mackey et al. (2013) present [emcee](../entities/emcee.md), a stable, open-source Python implementation of the affine-invariant ensemble Markov chain Monte Carlo (MCMC) sampler introduced by Goodman & Weare (2010).[^raw] Designed for Bayesian data analysis in astrophysics and cosmology—where likelihood evaluations are often computationally expensive and nuisance parameters must be marginalized—the sampler eliminates the need to hand-tune the $N(N+1)/2$ covariance hyperparameters of a traditional Metropolis-Hastings proposal distribution in an $N$-dimensional parameter space.[^raw] Instead, the underlying "stretch move" algorithm requires only 1 or 2 tuning parameters and performs identically under all linear (affine) transformations of the parameter space, making it insensitive to strong parameter degeneracies and anisotropies.[^raw]

To enable effortless multi-core parallelization without violating detailed balance, [emcee](../entities/emcee.md) modifies the serial Goodman & Weare (2010) stretch move by partitioning the ensemble of $K$ walkers into two equal subsets of $K/2$ walkers each.[^raw] One subset is updated simultaneously in parallel using proposal positions drawn from the complementary subset, after which the roles of the two subsets are swapped.[^raw] The paper also details convergence diagnostics—advocating for the affine-invariant integrated autocorrelation time $\tau_f$ alongside the acceptance fraction—and provides practical guidance on walker initialization, burn-in, and ensemble sizing.[^raw]

## Key Claims & Measurements

- **Hyperparameter reduction:** Traditional Metropolis-Hastings MCMC requires $N(N+1)/2$ (scaling as $\sim N^2$) tuning parameters for an $N$-dimensional Gaussian proposal covariance, whereas the affine-invariant stretch move requires only 1 or 2 hyperparameters.[^raw]
- **Default stretch scale:** Setting the adjustable proposal scale parameter to $a = 2$ (following Goodman & Weare 2010) proved sufficient in essentially all tests performed by the authors.[^raw]
- **Target acceptance fraction:** As a rule of thumb, the acceptance fraction should lie between $0.2$ and $0.5$ to avoid either excessive rejections or an unguided random walk.[^raw]
- **Recommended run length and ensemble size:** Users are advised to run hundreds of walkers (or dozens for simple 1D/2D error bars) for roughly $10$ integrated autocorrelation times, noting that run lengths should exceed $\tau_f$ by at least a factor of $\sim 10$ to diagnose convergence reliably.[^raw]
- **Parallelization efficiency:** Splitting the $K$ walkers into two subsets of $K/2$ preserves detailed balance while achieving autocorrelation times comparable to the serial stretch move and allowing trivial multi-core CPU parallelization.[^raw]

## Key Equations & Formalism

- **Stretch-move proposal:** Given walker $\mathbf{X}_k(t)$ and a randomly drawn walker $\mathbf{X}_j$ from the complementary ensemble, a new position is proposed along the connecting vector:
  $$\mathbf{Y} = \mathbf{X}_j + Z \left[\mathbf{X}_k(t) - \mathbf{X}_j\right]$$
  where $Z$ is a random stretch factor drawn from a proposal density $g(z)$ satisfying the symmetry condition $g(z^{-1}) = z\,g(z)$.[^raw]

- **Stretch-move proposal distribution:** Goodman & Weare (2010) adopt
  $$g(z) \propto \begin{cases} \dfrac{1}{\sqrt{z}} & \text{if } z \in \left[\dfrac{1}{a},\, a\right], \\ 0 & \text{otherwise}, \end{cases}$$
  where $a$ is an adjustable scale parameter typically set to $a = 2$.[^raw]

- **Stretch-move acceptance probability:** Detailed balance in an $N$-dimensional parameter space is satisfied by accepting the proposed step $\mathbf{Y}$ with probability
  $$q = \min\left(1,\; Z^{N-1} \frac{p(\mathbf{Y})}{p(\mathbf{X}_k(t))}\right)$$
  where $p(\cdot)$ is the target posterior density.[^raw]

- **Integrated autocorrelation time:** For an observable $f(\mathbf{X}(t))$ with autocovariance $C_f(T)$ at lag $T$, the number of chain steps per independent sample is quantified by
  $$\tau_f = \sum_{T=-\infty}^{\infty} \frac{C_f(T)}{C_f(0)} = 1 + 2\sum_{T=1}^{\infty} \frac{C_f(T)}{C_f(0)}$$
  which is affine invariant and estimated from a finite chain of $M$ samples via $C_f(T) \approx \frac{1}{M-T}\sum_{m=1}^{M-T} [f(X(T+m)) - \langle f \rangle][f(X(m)) - \langle f \rangle]$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N$ | Dimension of the parameter space | dimensionless |
| $K$ | Number of walkers in the ensemble | dimensionless |
| $M$ | Number of samples drawn in a chain | dimensionless |
| $\mathbf{X}_k(t)$ | Position vector of walker $k$ at step $t$ | parameter-space units |
| $\mathbf{Y}$ | Proposed position vector for a walker | parameter-space units |
| $Z$ | Random stretch-move scale factor | dimensionless |
| $g(z)$ | Proposal probability density for $Z$ | dimensionless |
| $a$ | Adjustable stretch-move scale parameter ($a = 2$) | dimensionless |
| $q$ | Metropolis-Hastings / stretch-move acceptance probability | dimensionless |
| $C_f(T)$ | Autocovariance function of observable $f$ at lag $T$ | units of $f^2$ |
| $T$ | Time lag along the Markov chain | steps |
| $\tau_f$ | Integrated autocorrelation time for observable $f$ | steps |

## Data, Mocks & Tools Used

- [emcee](../entities/emcee.md) — The Python affine-invariant ensemble MCMC sampler introduced and documented in this paper.[^raw]
- **acor** (`entities/acor`, candidate) — Optional Python wrapper around Goodman & Weare's C++ algorithm used by [emcee](../entities/emcee.md) to estimate integrated autocorrelation times.[^raw]
- **NumPy** (`entities/numpy`, candidate) — Open-source Python numerical library used by [emcee](../entities/emcee.md).[^raw]

## Entities Mentioned

- [emcee](../entities/emcee.md) — Subject of the paper; parallel Python implementation of the Goodman & Weare (2010) stretch move.[^raw]
- [WMAP](../entities/wmap.md) — Cited as a prominent astrophysics example where MCMC sampling of posterior PDFs proved transformative.[^raw]

## Concepts Covered

- [Bayesian Inference](../concepts/bayesian-inference.md) — Core statistical framework motivating MCMC sampling, nuisance-parameter marginalization, and posterior estimation.[^raw]
- **Affine-Invariant Ensemble Sampling** (`concepts/affine-invariant-ensemble-sampling`, candidate) — The Goodman & Weare (2010) stretch-move algorithm and its parallel red/blue two-subset update scheme.[^raw]
- **Integrated Autocorrelation Time** (`concepts/integrated-autocorrelation-time`, candidate) — Affine-invariant convergence and efficiency diagnostic measuring chain steps per independent sample.[^raw]

## Limitations & Caveats

- **Multi-modal posteriors:** When modes are separated by wide, low-probability valleys, walkers can become trapped in different modes, causing vector proposals between walkers to fail, acceptance fractions to drop, and autocorrelation times to become very long; specialized tools (e.g., diffusive nested sampling) may be required.[^raw]
- **Vector-space assumption:** The stretch move assumes parameters form a vector-like space supporting linear operations, so integer-valued parameters or deterministic non-linear constraints require reparameterization or alternative samplers.[^raw]
- **Burn-in scaling with walker count:** Because burn-in takes a few autocorrelation times, total burn-in compute scales linearly with the number of walkers $K$.[^raw]
- **Short-chain bias in $\tau_f$:** Measuring autocorrelation time on chains that are too short (e.g., 300 steps when a slow mode-migration timescale is 30,000 steps) can severely underestimate the true $\tau_f$.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Foreman-Mackey, Daniel (2013). "emcee: The MCMC Hammer." 2013PASP..125..306F.
