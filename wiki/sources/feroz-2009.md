---
type: Source
title: "MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics"
description: "Presents the public release and algorithmic improvements of MultiNest, an MPI-parallelized multimodal nested sampling tool for Bayesian evidence calculation and posterior inference in high-dimensional, degenerate parameter spaces."
tags: ["cosmology", "bayesian-inference", "nested-sampling"]
aliases: ["2009MNRAS.398.1601F", "0809.3437"]
bibcode: "2009MNRAS.398.1601F"
arxiv: "0809.3437"
doi: "10.48550/arXiv.0809.3437"
year: 2009
first_author: "Feroz, F."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009MNRAS.398.1601F"
sources:
  - id: "raw"
    resource: "../../raw/2009MNRAS.398.1601F"
    title: "MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics"
    author: "human:feroz"
    last_modified: "2009-01-01T00:00:00Z"
---

# Feroz (2009): MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics

## Summary

This paper introduces the first public release of **MultiNest**, an MPI-parallelized multimodal nested sampling algorithm designed for Bayesian parameter estimation and model selection in astrophysics, cosmology, and particle physics.[^raw] Building on the simultaneous ellipsoidal nested sampling framework of Feroz & Hobson (2008), **MultiNest** partitions the set of active points in a $D$-dimensional unit hypercube into potentially overlapping ellipsoidal bounds, allowing it to sample efficiently from posterior distributions with multiple modes and pronounced curving degeneracies while also isolating individual modes to compute local evidences and constraints.[^raw]

The authors validate the accuracy and computational efficiency of **MultiNest** on toy problems and on cosmological model selection extending vanilla flat $\Lambda$CDM to include spatial curvature ($\Omega_{\rm k}$) and a constant dark energy equation of state ($w$).[^raw] Integrated with **CosmoMC** and **CAMB**, **MultiNest** recovers parameter posteriors consistent with long MCMC chains while simultaneously delivering accurate Bayesian evidences at comparable computational cost, and can also operate in a fast "quick-look" mode using fewer active points.[^raw]

## Key Claims & Measurements

- **Cosmological spatial curvature constraint:** Combining WMAP5 CMB data with HST and LSS (LRG) observations yields a $1\sigma$ constraint of $-0.043 \le \Omega_{\rm k} \le 0.004$, showing no statistically significant deviation from spatial flatness.[^raw]
- **Bayesian model selection against $\Lambda$CDM extensions:** Relative to vanilla flat $\Lambda$CDM, the log-evidence differences $\Delta \log \mathcal{Z}$ for the `vanilla + \Omega_k` model are $-0.29 \pm 0.27$ (CMB alone), $-1.56 \pm 0.27$ (CMB + HST), and $-2.92 \pm 0.27$ (ALL), while `vanilla + \Omega_k + w` yields $-1.29 \pm 0.27$ (ALL), indicating no evidence to prefer these extensions over flat $\Lambda$CDM.[^raw]
- **Computational cost for cosmological evidence evaluation:** With $N = 400$ active points, sampling efficiency $e = 0.3$, and MPI parallelization across 4 CPUs (each running 4 OpenMP threads in **CAMB**), **MultiNest** required between 40,000 and 50,000 likelihood evaluations per cosmological model-selection run.[^raw]
- **Quick-look parameter estimation vs. MCMC:** On WMAP5 flat-$\Lambda$CDM, **MultiNest** with $N = 50$ active points and $e = 1$ reproduced the 1-D marginalized posteriors of a converged 48,000-evaluation **CosmoMC** run ($R \approx 1.05$) using 3,100 likelihood evaluations, comparable to a 3,200-evaluation quick-look **CosmoMC** run (4 chains of 800 steps).[^raw]
- **Comparison to thermodynamic integration:** Standard MCMC thermodynamic integration typically requires $\sim 10^6$ samples per chain across roughly 10 chains to achieve 0.5-unit accuracy in log-evidence, whereas **MultiNest** targets 0.5 log-evidence precision in a single run.[^raw]
- **Recommended hyperparameter defaults:** For cosmological data analysis, the authors recommend $N = 400$ active points and $e \sim 0.3$ for evidence evaluation, and $N = 50$ with $e = 1$ for parameter estimation alone (subject to $N > D$).[^raw]

## Key Equations & Formalism

- **Bayes' theorem and Bayesian evidence:**
  $$\Pr(\mathbf{\Theta}|\mathbf{D}, H) = \frac{\Pr(\mathbf{D}|\,\mathbf{\Theta},H)\Pr(\mathbf{\Theta}|H)}{\Pr(\mathbf{D}|H)}, \qquad \mathcal{Z} = \int \mathcal{L}(\mathbf{\Theta})\pi(\mathbf{\Theta})\,d^D\mathbf{\Theta}$$
  where $\mathcal{P}(\mathbf{\Theta}) \equiv \Pr(\mathbf{\Theta}|\mathbf{D}, H)$ is the posterior, $\mathcal{L}(\mathbf{\Theta}) \equiv \Pr(\mathbf{D}|\mathbf{\Theta}, H)$ is the likelihood, $\pi(\mathbf{\Theta}) \equiv \Pr(\mathbf{\Theta}|H)$ is the prior, and $\mathcal{Z} \equiv \Pr(\mathbf{D}|H)$ is the Bayesian evidence over the $D$-dimensional parameter space.[^raw]

- **Model comparison via Bayes' factor:**
  $$\frac{\Pr(H_1|\mathbf{D})}{\Pr(H_0|\mathbf{D})} = \frac{\mathcal{Z}_1}{\mathcal{Z}_0}\frac{\Pr(H_1)}{\Pr(H_0)}$$
  where $\mathcal{Z}_1/\mathcal{Z}_0$ is the evidence ratio between models $H_1$ and $H_0$ and $\Pr(H_1)/\Pr(H_0)$ is the prior model probability ratio.[^raw]

- **Prior volume and 1-D nested sampling integral:**
  $$X(\lambda) = \int_{\mathcal{L}(\mathbf{\Theta}) > \lambda} \pi(\mathbf{\Theta})\,d^D\mathbf{\Theta}, \qquad \mathcal{Z} = \int_0^1 \mathcal{L}(X)\,dX \approx \sum_{i=1}^{M} \mathcal{L}_i w_i$$
  where $X(\lambda)$ is the prior volume enclosed within the iso-likelihood contour $\mathcal{L}(\mathbf{\Theta}) = \lambda$, and $w_i = \frac{1}{2}(X_{i-1} - X_{i+1})$ under the trapezium rule.[^raw]

- **Posterior sample weights:**
  $$p_j = \frac{\mathcal{L}_j w_j}{\mathcal{Z}}$$
  assigning importance weights to all $\mathcal{N} = M + N$ inactive and active points generated during the nested sampling run.[^raw]

- **Unit hypercube prior transformation:**
  $$\int \pi(\theta_1, \theta_2, \cdots, \theta_D)\,d\theta_1\,d\theta_2 \cdots d\theta_D = \int du_1\,du_2 \cdots du_D$$
  mapping uniform samples $\mathbfit{u} \in [0, 1]^D$ in the native sampling space to physical parameters $\mathbf{\Theta}$ while conserving probability mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{\Theta}$ | Model parameter vector in physical space | $D$-dimensional |
| $\mathbfit{u}$ | Parameter vector in unit hypercube space | $[0, 1]^D$ |
| $\mathcal{L}(\mathbf{\Theta})$ | Likelihood $\Pr(\mathbf{D}|\mathbf{\Theta}, H)$ | dimensionless |
| $\pi(\mathbf{\Theta})$ | Prior probability distribution $\Pr(\mathbf{\Theta}|H)$ | inverse parameter volume |
| $\mathcal{Z}$ | Bayesian evidence (marginalized likelihood) | dimensionless |
| $X$ | Prior volume enclosed within iso-likelihood contour | $[0, 1]$ |
| $N$ | Number of active (live) points | integer ($N > D$) |
| $e$ | Maximum sampling efficiency parameter | dimensionless ($0 < e \le 1$) |
| $w_i$ | Quadrature weight at iteration $i$ | dimensionless |
| $\Omega_{\rm k}$ | Spatial curvature density parameter | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $R$ | Gelman–Rubin MCMC convergence statistic | dimensionless |

## Data, Mocks & Tools Used

- [MultiNest](../entities/multinest.md) — multimodal nested sampling library introduced and released in this work.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used with 4 OpenMP threads per MPI task for CMB and LSS theoretical predictions.[^raw]
- **CosmoMC** (`entities/cosmomc`, candidate) — cosmological MCMC sampler interfaced with **MultiNest** and used for the 48,000- and 3,200-evaluation benchmark runs.[^raw]
- [WMAP](../entities/wmap.md) — WMAP5 CMB temperature and polarization data used in the $\Lambda$CDM, curvature, and dark energy analyses.[^raw]
- [HST](../entities/hst.md) — Hubble Space Telescope $H_0$ constraint combined with CMB data to break the geometric degeneracy.[^raw]

## Entities Mentioned

- [MultiNest](../entities/multinest.md) — primary algorithm and software package released in this paper.
- [CAMB](../entities/camb.md) — Boltzmann code parallelized via OpenMP alongside **MultiNest** MPI tasks.
- **CosmoMC** (`entities/cosmomc`, candidate) — Metropolis–Hastings MCMC package benchmarked against **MultiNest** and integrated via plugin.
- **SuperBayeS** (`entities/superbayes`, candidate) — particle physics phenomenology package incorporating **MultiNest**.
- [WMAP](../entities/wmap.md) — 5-year CMB dataset used for cosmological parameter estimation and model selection.
- [HST](../entities/hst.md) — external $H_0$ prior used to constrain $\Omega_{\rm k}$.

## Concepts Covered

- [Bayesian Inference](../concepts/bayesian-inference.md) — core framework for both parameter estimation and evidence-based model selection via nested sampling.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — tested as a constant-$w$ extension alongside spatial curvature $\Omega_{\rm k}$.

## Limitations & Caveats

- **Minimum active point requirement:** The number of active points $N$ must always exceed the dimensionality $D$ of the parameter space, and must be large enough that initial prior sampling populates the basin of attraction of every posterior mode.[^raw]
- **Stopping precision:** The nested sampling termination criterion used in the cosmological runs targets a log-evidence precision of 0.5 units ($\Delta \mathcal{Z}_i = \mathcal{L}_{\rm max} X_i$).[^raw]
- **Unimodal cosmological tuning:** The cosmological efficiency settings ($N = 400$, $e = 0.3$) were chosen using prior knowledge that the target cosmological posteriors are unimodal.[^raw]
- **Truncated text note:** Sections covering the algorithmic details of ellipsoidal partitioning (`Section 5.2+`) and the two toy problems (`Section 6`) were truncated in the extracted source text available for this compilation.[^raw]

## Key Figures

- `figure1.eps` — cartoon illustrating a two-dimensional posterior distribution.[^raw]
- `figure2.eps` — cartoon illustrating the transformed monotonically decreasing $\mathcal{L}(X)$ function and associated prior volumes $X_i$.[^raw]
- `island1.eps` — cartoon of ellipsoidal nested sampling on a bimodal distribution where the initial ellipsoid bounds the active region well.[^raw]
- `island2.eps` — cartoon showing the ellipsoidal bound worsening as the sampler nests inward on a bimodal distribution.[^raw]
- `island3.eps` — further nesting inward with decreasing acceptance rate under a single ellipsoid.[^raw]
- `island4.eps` — continued degradation of a single ellipsoidal bound across separated modes.[^raw]
- `island5.eps` — improved sampling efficiency obtained by clustering active points and constructing separate ellipsoids around each mode.[^raw]
- `2D_Omega_k_vs_H_wmap_vs_all_vs_wmap_HST.eps` — 2-D constraints on $\Omega_{\rm k}$ vs. $H_0$ showing the breaking of the CMB geometric degeneracy by adding HST and LSS data.[^raw]
- `2D_Omega_k_vs_w.eps` — joint 2-D constraints on spatial curvature $\Omega_{\rm k}$ and dark energy equation of state $w$ from WMAP5 + HST + LSS + Type Ia supernovae.[^raw]
- `mcmc_multinest.eps` — 1-D marginalized posteriors for flat $\Lambda$CDM comparing **CosmoMC** (48,000 and 3,200 likelihood evaluations) against **MultiNest** (3,100 likelihood evaluations).[^raw]
- `eggbox.eps`, `eggbox_results.eps`, `groups3.eps`, `gshells.eps`, `gshells_recon.eps` — additional figures present in the raw directory from the truncated algorithmic and toy-problem sections.[^raw]

[^raw]: Feroz, F. (2009). "MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics." 2009MNRAS.398.1601F.
