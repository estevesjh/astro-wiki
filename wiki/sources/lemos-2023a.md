---
type: Source
title: "Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey"
description: "Benchmarking of PolyChord, MultiNest, and Metropolis-Hastings samplers on DES Y1 3x2pt and fast approximate likelihoods to establish hyperparameter settings for DES Y3."
tags: ["cosmology", "bayesian-inference", "weak-lensing"]
aliases: ["2023MNRAS.521.1184L", "2202.08233"]
bibcode: "2023MNRAS.521.1184L"
arxiv: "2202.08233"
doi: "10.48550/arXiv.2202.08233"
year: 2023
first_author: "Lemos, P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.521.1184L"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.521.1184L"
    title: "Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey"
    author: "human:lemos"
    last_modified: "2023-01-01T00:00:00Z"
---

# Lemos (2023): Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey

## Summary
This paper investigates the accuracy, reliability, and computational cost of posterior and Bayesian evidence sampling algorithms within the [CosmoSIS](../entities/cosmosis.md) framework to motivate and validate sampler settings for the [DES Year 3](../entities/des-y3.md) combined weak lensing and galaxy clustering ($3\times 2\mathrm{pt}$) cosmology analysis.[^raw] Focusing on two nested sampling implementations—[MultiNest](../entities/multinest.md) (ellipsoidal nested sampling) and [PolyChord](../entities/polychord.md) (slice-based nested sampling)—and benchmarking parameter constraints against a fast–slow Metropolis–Hastings (MH) Markov Chain Monte Carlo sampler, the authors evaluate how sampler hyperparameters affect parameter credible intervals, Bayesian evidence ($\log \mathcal{Z}$), Kullback–Leibler divergence ($\mathcal{D}_{KL}$), and Bayesian Model Dimensionality (BMD).[^raw]

Tests are carried out across three likelihoods: the full [DES Year 1](../entities/des-y1.md) $3\times 2\mathrm{pt}$ likelihood, a fast approximate DES Y1 likelihood enabling large ensembles of independent chain realizations to measure sampler variance, and a 27-dimensional Gaussian toy model.[^raw] The authors find that [MultiNest](../entities/multinest.md) systematically underestimates marginalized posterior widths for $\Omega_{\rm m}$ and $\sigma_8$ by $\sim 10\%$ and yields biased, inconsistent Bayesian evidence estimates unless run at extreme efficiency settings, whereas [PolyChord](../entities/polychord.md) achieves unbiased evidence estimates, realistic sampling-error bars, and parameter contours in good agreement with Metropolis–Hastings.[^raw] Consequently, [PolyChord](../entities/polychord.md) is selected for [DES Year 3](../entities/des-y3.md) testing and publication chains, with concrete hyperparameter prescriptions provided for three accuracy–speed regimes.[^raw]

## Key Claims & Measurements
- [MultiNest](../entities/multinest.md) under standard settings (`nlive = 250`, `Efficiency = 0.3`, `Tol = 0.1`, `constant_efficiency = F`) misses posterior tail regions, systematically underestimating marginalized posterior widths for $\Omega_{\rm m}$ and $\sigma_8$ by $\sim 10\%$ and producing unreliable Bayesian evidences.[^raw]
- [MultiNest](../entities/multinest.md) reports $\log \mathcal{Z}$ uncertainties considerably larger than the observed across-chain sampling variance, whereas [PolyChord](../entities/polychord.md) reports $\log \mathcal{Z}$ uncertainties closely matching the observed scatter across independent realizations.[^raw]
- [PolyChord](../entities/polychord.md) produces unbiased posterior and evidence estimates with relatively low slice-sampling repeats (`nrepeats ~ D`), and increasing the number of live points (`nlive`) has the largest impact on improving summary-statistic accuracy.[^raw]
- Requiring the across-chain standard deviation of parameter means to satisfy $\sigma_c[\bar{\theta}] < 0.1 \langle \sigma_s[\theta] \rangle_c$ for $\Omega_{\rm m}$ and $S_8$ is satisfied for `nlive > 200` under fiducial settings.[^raw]
- **Case I (Publication quality, DES Y3):** [PolyChord](../entities/polychord.md) with `nlive = 500`, `Tol = 0.01`, `nrepeats = 60`, and `fast_fraction = 0.01`, requiring $\sim 4\text{ days}$ on 128 cores for a $w\mathrm{CDM}$ DES Y1 $3\times 2\mathrm{pt}$ chain.[^raw]
- **Case II (Pre-publication testing):** [PolyChord](../entities/polychord.md) with `nlive = 250`, `Tol = 0.1`, `nrepeats = 30`, and `fast_fraction = 0.0`, giving unbiased posteriors and evidences with noisy marginalized contours in $\sim 1\text{ day}$ on 128 cores.[^raw]
- **Case III (Preliminary debugging only):** [MultiNest](../entities/multinest.md) with `nlive = 250`, `Efficiency = 0.3`, `Tol = 0.1`, and `constant_efficiency = F`, running in $\sim 6\text{ hours}$ on 128 cores.[^raw]

## Key Equations & Formalism
- **Bayes' theorem and Bayesian evidence:**
  $$\mathcal{P} = \frac{\mathcal{L} \times \Pi}{\mathcal{Z}}, \qquad \mathcal{Z} = \int \mathcal{L} \times \Pi \, \mathrm{d}\theta$$
  where $\mathcal{P}$ is the posterior, $\mathcal{L}$ is the likelihood, $\Pi$ is the prior, $\theta$ are the model (cosmological and nuisance) parameters, and $\mathcal{Z}$ is the marginal likelihood (Bayesian evidence).[^raw]
- **Bayes factor for model comparison:**
  $$R \equiv \frac{\mathcal{Z}_A}{\mathcal{Z}_B}$$
  comparing competing models $M_A$ and $M_B$ under equal prior model probabilities.[^raw]
- **Kullback–Leibler divergence and Bayesian Model Dimensionality (BMD):**
  $$\mathcal{D}_{KL} = \int \mathcal{P}(\theta) \log \frac{\mathcal{P}(\theta)}{\pi(\theta)} \, \mathrm{d}\theta, \qquad \frac{\tilde{d}}{2} = \left\langle (\log \mathcal{L})^2 \right\rangle_{\mathcal{P}} - \left\langle \log \mathcal{L} \right\rangle_{\mathcal{P}}^2$$
  where $\mathcal{D}_{KL}$ measures prior-to-posterior information gain in nats, and $\tilde{d}$ estimates the number of constrained Gaussian dimensions directly from posterior samples.[^raw]
- **Gelman–Rubin potential scale reduction factor:**
  $$\hat{R} = \frac{\hat{V}}{W}, \qquad \hat{V} = \frac{N-1}{N} W + \frac{M+1}{MN} B$$
  where $W$ is the mean within-chain variance, $B/N$ is the variance of chain means across $M$ chains of length $N$, and convergence is typically assessed via $\hat{R} - 1 < 0.1$.[^raw]
- **Sampler variance criterion on parameter means:**
  $$\sigma_c\left[\bar{\theta}\right] < 0.1 \langle \sigma_s\left[\theta\right]\rangle_c$$
  requiring the standard deviation of the parameter mean across independent chain realizations $\sigma_c[\bar{\theta}]$ to be less than $10\%$ of the average within-chain standard deviation $\langle \sigma_s[\theta] \rangle_c$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\theta$ | Model parameters (cosmological and nuisance) | dimensionless / parameter-dependent |
| $\mathcal{P}$ | Posterior probability density $P(\theta \mid D, M)$ | normalized density |
| $\mathcal{L}$ | Likelihood $P(D \mid \theta, M)$ | probability density |
| $\Pi, \pi(\theta)$ | Prior probability density $P(\theta \mid M)$ | normalized density |
| $\mathcal{Z}$ | Marginal likelihood (Bayesian evidence) | probability density |
| $R$ | Bayes factor $\mathcal{Z}_A / \mathcal{Z}_B$ | dimensionless |
| $\mathcal{D}_{KL}$ | Kullback–Leibler divergence (information gain) | nats |
| $d, \tilde{d}$ | Bayesian Model Dimensionality (BMD) | dimensionless |
| $\hat{R}$ | Gelman–Rubin potential scale reduction factor | dimensionless |
| $S_8$ | Lensing amplitude $\sigma_8 (\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $A_S$ | Primordial scalar power spectrum amplitude (sampled as $10^9 A_S$ in MH) | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — full $3\times 2\mathrm{pt}$ weak lensing and galaxy clustering likelihood and a fast approximate likelihood used for sampler benchmarking.[^raw]
- [DES Year 3](../entities/des-y3.md) — target cosmology analysis for which recommended sampler settings are derived.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — primary cosmological parameter estimation framework hosting the [PolyChord](../entities/polychord.md), [MultiNest](../entities/multinest.md), and Metropolis–Hastings samplers.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used within the DES modeling pipeline.[^raw]
- [PolyChord](../entities/polychord.md) — slice-based nested sampling algorithm evaluated and recommended for DES Y3.[^raw]
- [MultiNest](../entities/multinest.md) — ellipsoidal nested sampling algorithm evaluated against PolyChord and Metropolis–Hastings.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — overarching survey collaboration whose $3\times 2\mathrm{pt}$ analyses motivate the study.
- [DES Year 1](../entities/des-y1.md) — data likelihood used for direct sampler comparisons.
- [DES Year 3](../entities/des-y3.md) — target analysis adopting the recommended [PolyChord](../entities/polychord.md) settings.
- [Planck Collaboration / CMB](../entities/planck.md) — cited for $H_0$ and $S_8$ cosmological tension context.
- [CosmoSIS](../entities/cosmosis.md) — likelihood and sampling framework used for all runs.
- [CAMB](../entities/camb.md) — Boltzmann code used in the DES theory pipeline.
- [MultiNest](../entities/multinest.md) — ellipsoidal nested sampler benchmarked in this work.

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — parameter estimation, Bayesian evidence, Bayes factors, KL divergence, BMD, MCMC, and nested sampling.
- [$S_8$ Tension](../concepts/s8-tension.md) — motivating context requiring unbiased sampler-induced posterior widths and evidence estimates.
- [Cosmic Shear](../concepts/cosmic-shear.md) — component of the DES $3\times 2\mathrm{pt}$ weak lensing and galaxy clustering likelihood.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w\mathrm{CDM}$ model used for wall-time benchmarking of DES Y1 $3\times 2\mathrm{pt}$ chains.

## Limitations & Caveats
- The Metropolis–Hastings sampler was not speed-optimized and used an initial proposal covariance extracted from a finished high-quality [PolyChord](../entities/polychord.md) chain without subsequent tuning, so computational cost comparisons against MH are outside the scope of this work.[^raw]
- Recommended hyperparameter settings in Table 1 were calibrated on the DES Y1 $3\times 2\mathrm{pt}$ likelihood, a fast approximate likelihood, and a 27D Gaussian toy model, and will likely require re-tuning if the parameter dimensionality or posterior geometry changes significantly in future surveys.[^raw]
- Running the **CosmoSIS** MH sampler required rescaling $A_S$ to $10^9 A_S$ to avoid an ill-conditioned proposal covariance matrix.[^raw]

## Key Figures
- `figure_multinest.pdf` — schematic illustration of **MultiNest**'s ellipsoidal sampling and how an overly high efficiency (insufficient ellipsoid expansion) misses posterior regions and biases the evidence.[^raw]
- `MN_vs_PC_hist_S8_nlive.pdf` — histogram of $68\%$ credible interval half-widths for $S_8$ across fast-likelihood chains, showing **MultiNest** systematically reporting smaller credible intervals than **PolyChord**.[^raw]
- `evidence_histogram_nlive.pdf` — histogram of reported $\log \mathcal{Z}$ across **PolyChord** and **MultiNest** chains with Gaussian fits, showing **PolyChord**'s reported uncertainties match observed sampling variance while **MultiNest** overestimates its uncertainty relative to scatter.[^raw]
- Additional diagnostic plots in raw directory: `MN_vs_PC_hist_omegam_nlive.pdf`, `contour.pdf`, `fast3x2prior.png`, `figure_efficiency_contours.pdf`, `figure_efficiency_logz.pdf`, `figure_efficiency_logz_gaussian.pdf`, `figure_efficiency_runtime.pdf`, `figure_nrepeats_logz.pdf`, `figure_tolerances.pdf`, `logZ_Nlive_paper.pdf`, `mh_contours.pdf`, `mn_ex1.pdf`.[^raw]

[^raw]: Lemos, P. (2023). "Robust sampling for weak lensing and clustering analyses with the Dark Energy Survey." 2023MNRAS.521.1184L.
