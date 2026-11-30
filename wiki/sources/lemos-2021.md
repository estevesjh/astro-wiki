---
type: Source
title: "Assessing tension metrics with dark energy survey and Planck data"
description: "Systematic comparison of cosmological tension metrics on synthetic and real DES Year 1 3x2pt and Planck data, finding a ~2.3 sigma tension in LambdaCDM and showing Bayes ratio prior-volume bias."
tags: ["cosmology", "s8-tension", "bayesian-inference"]
aliases: ["2021MNRAS.505.6179L", "2012.09554"]
bibcode: "2021MNRAS.505.6179L"
arxiv: "2012.09554"
doi: "10.1093/mnras/stab1670"
year: 2021
first_author: "Lemos, P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.505.6179L"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.505.6179L"
    title: "Assessing tension metrics with dark energy survey and Planck data"
    author: "human:lemos"
    last_modified: "2021-01-01T00:00:00Z"
---

# Lemos (2021): Assessing tension metrics with dark energy survey and Planck data

## Summary
This paper evaluates and compares multiple statistical tension metrics proposed in the cosmology literature to quantify external inconsistencies between large-scale structure measurements from the [Dark Energy Survey (DES)](../entities/des.md) and cosmic microwave background (CMB) observations from [Planck Collaboration / CMB](../entities/planck.md) ahead of the [DES Year 3](../entities/des-y3.md) analysis.[^raw] Using synthetic DES-like $3\times 2$pt data vectors generated in flat $\Lambda$CDM with controlled parameter shifts in $\Omega_{\rm m}$ and $\sigma_8$ relative to the Planck 2015 best-fit cosmology, the authors test how five tension estimators—Bayes ratio, Eigentension, Goodness-of-Fit (GoF) loss, parameter differences (MCMC/update parameter shifts), and Suspiciousness—respond to known a-priori Gaussian tension.[^raw]

Applying the same suite of metrics to real [DES Year 1](../entities/des-y1.md) ($3\times 2$pt, cosmic shear, and $5\times 2$pt) and Planck 2015/2018 data sets, the authors demonstrate that Eigentension, GoF loss, parameter shifts, and Suspiciousness yield mutually consistent results, whereas the Bayes ratio is biased toward agreement due to its dependence on uninformative prior volume and the problem-dependent Jeffreys' scale.[^raw] Across the non-prior-volume-biased metrics, DES Y1 $3\times 2$pt and Planck are found to be in $\sim 2.3\sigma$ tension under $\Lambda$CDM, driven primarily by the lensing-strength direction closely aligned with $S_8$.[^raw]

## Key Claims & Measurements
- **Headline DES Y1 vs. Planck tension:** Combining the consistent tension metrics, DES Y1 $3\times 2$pt and Planck exhibit a $\sim 2.3\,\sigma$ tension under flat $\Lambda$CDM, which persists when updating from Planck 2015 to Planck 2018.[^raw]
- **DES Y1 $3\times 2$pt vs. Planck 15:** Eigentension yields $2.4\,\sigma$, GoF loss yields $2.7\,\sigma$, MCMC/Update parameter shifts yield $2.2/2.2\,\sigma$, and Suspiciousness yields $(2.4 \pm 0.2)\,\sigma$, whereas the Bayes ratio gives $\log R = 1.0 \pm 0.5$ ("No Evidence").[^raw]
- **DES Y1 $3\times 2$pt vs. Planck 18:** Eigentension yields $2.2\,\sigma$, GoF loss yields $1.6\,\sigma$, MCMC/Update parameter shifts yield $2.0/2.3\,\sigma$, and Suspiciousness yields $(2.4 \pm 0.2)\,\sigma$, whereas the Bayes ratio gives $\log R = 2.2 \pm 0.6$ ("Substantial Agreement").[^raw]
- **DES Y1 cosmic shear vs. Planck:** Against Planck 15, metrics give $\log R = 2.2 \pm 0.5$, Eigentension $1.8\,\sigma$, GoF loss $1.3\,\sigma$, parameter shifts $1.3/1.2\,\sigma$, and Suspiciousness $(0.7 \pm 0.4)\,\sigma$; against Planck 18, they give $\log R = 3.3 \pm 0.4$, Eigentension $1.5\,\sigma$, GoF loss $1.0\,\sigma$, parameter shifts $1.0/1.1\,\sigma$, and Suspiciousness $(0.5 \pm 0.3)\,\sigma$.[^raw]
- **DES Y1 $5\times 2$pt vs. Planck 15:** Metrics give $\log R = 1.1 \pm 0.5$, Eigentension $2.4\,\sigma$, GoF loss $2.8\,\sigma$, parameter shifts $2.1/2.3\,\sigma$, and Suspiciousness $(2.2 \pm 0.3)\,\sigma$ (and $(2.2 \pm 0.4)\,\sigma$ when including Planck lensing).[^raw]
- **Well-measured DES eigenmodes:** Eigentension identifies a single well-measured eigenmode of $\sigma_8 \Omega_{\rm m}^{0.57}$ for DES $3\times 2$pt and $\sigma_8 \Omega_{\rm m}^{0.58}$ for DES $5\times 2$pt, closely matching the standard $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ definition.[^raw]
- **Flaws of the Bayes ratio:** The Bayes ratio is proportional to the width of uninformative priors and relies on the Jeffreys' scale, which lacks universal calibration and systematically diagnoses agreement even when other metrics and posterior contours show $\sim 2.3\,\sigma$ tension.[^raw]

## Key Equations & Formalism
- **1D Gaussian tension estimator** (shown for $S_8 = 0.832 \pm 0.013$ from Planck and $S_8 = 0.782 \pm 0.022$ from DES):
  $$\frac{\Delta S_8}{\sigma_{S_8}} = \frac{0.832-0.782}{\sqrt{0.013^2+0.022^2}}=2.0$$
  where $\Delta S_8$ is the difference in posterior means and $\sigma_{S_8}$ is the quadrature sum of the 1D uncertainties.[^raw]
- **Synthetic parameter shift step size:**
  $$\delta \theta = \sqrt{ {\rm var}(\theta_{\rm DES})+{\rm var}(\theta_{\rm Planck})}$$
  where ${\rm var}(\theta)$ is the marginalized 1D posterior variance for $\theta \in \{\Omega_{\rm m}, \sigma_8\}$, scaled by integer or half-integer multiples $\Delta\theta \equiv \alpha \delta\theta$ to generate synthetic tension.[^raw]
- **Multi-dimensional Gaussian a-priori tension:**
  $$\chi^2 = \delta \theta^T (\mathcal{C}_{\rm D} + \mathcal{C}_{\rm P})^{-1} \delta \theta$$
  where $\mathcal{C}_{\rm D}$ and $\mathcal{C}_{\rm P}$ are the $2\times 2$ covariance matrices in $(\Omega_{\rm m}, A_{\rm s})$ for DES and Planck, respectively.[^raw]
- **Probability-to-exceed (PTE) to $N_\sigma$ conversion:**
  $$N_{\sigma} \equiv \sqrt{2}\,{\rm Erf}^{-1}({\rm PTE})$$
  where ${\rm Erf}^{-1}$ is the inverse error function, mapping a multi-dimensional PTE to an equivalent 1D Gaussian standard-deviation significance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\sigma_8$ | Present-day linear-theory rms matter fluctuation in $8\,h^{-1}\,{\rm Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $\Omega_{\rm b}$ | Baryon density parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $A_{\rm s}$ | Amplitude of the primordial curvature power spectrum at $k = 0.05\,\mathrm{Mpc}^{-1}$ | dimensionless |
| $n_{\rm s}$ | Scalar spectral index of the primordial power spectrum | dimensionless |
| $m_\nu$ | Total neutrino mass (fixed to $0.06\,\mathrm{eV}$ in synthetic runs) | $\mathrm{eV}$ |
| $\mathcal{C}_{\rm D}, \mathcal{C}_{\rm P}$ | $2\times 2$ parameter covariance matrices in $(\Omega_{\rm m}, A_{\rm s})$ for DES and Planck | dimensionless |
| $N_\sigma$ | Equivalent 1D Gaussian tension significance | $\sigma$ (standard deviations) |
| $\log R$ | Logarithm of the Bayes evidence ratio | dimensionless |
| $\mathrm{PTE}$ | Probability to exceed | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — real cosmic shear, $3\times 2$pt (galaxy clustering, galaxy–galaxy lensing, cosmic shear), and $5\times 2$pt likelihoods, plus synthetic DES-like $3\times 2$pt data vectors.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Planck 2015 and Planck 2018 TT, TE, EE, and CMB lensing likelihoods.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — cosmological parameter estimation framework used to extract best-fit parameters and run chains.[^raw]
- [PolyChord](../entities/polychord.md) — nested sampling algorithm used within CosmoSIS to sample the Planck and DES likelihoods.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — primary large-scale structure survey analyzed.[^raw]
- [DES Year 1](../entities/des-y1.md) — published Y1 data sets re-analyzed for tension with Planck.[^raw]
- [DES Year 3](../entities/des-y3.md) — target upcoming data release motivating this tension metric study.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference data sets (2015 and 2018) compared against DES.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — cited as another weak-lensing survey exhibiting a $2\text{--}3\sigma$ $S_8$ tension with Planck.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — inference pipeline used for sampling and synthetic data generation.[^raw]
- [PolyChord](../entities/polychord.md) — nested sampler used for likelihood exploration.[^raw]

## Concepts Covered
- [S8 Tension](../concepts/s8-tension.md) — central cosmological discrepancy ($\sim 2.3\sigma$ between DES Y1 $3\times 2$pt and Planck) evaluated across metrics.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — core weak-lensing probe within DES Y1 ($1\times 2$pt, $3\times 2$pt, and $5\times 2$pt) tested against Planck.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — nested sampling, posterior parameter differences, and Bayes evidence ratio vs. Suspiciousness.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — parameter-space covariance matrices $\mathcal{C}_{\rm D}$ and $\mathcal{C}_{\rm P}$ used to define multi-dimensional Gaussian tension.[^raw]

## Limitations & Caveats
- The studied metrics are strictly diagnostic tools for detecting tension and cannot distinguish between unaccounted-for systematic errors and physics beyond $\Lambda$CDM.[^raw]
- The synthetic a-priori Gaussian tension is noiseless in input parameter space, whereas the tension metrics are evaluated on noisy synthetic data realizations, producing expected scatter between input and recovered tension.[^raw]
- Neutrino mass is fixed to $m_\nu = 0.06\,\mathrm{eV}$ in the synthetic DES tests, whereas it is varied in the real DES Y1 vs. Planck reanalysis to match DES Y1 $3\times 2$pt conventions.[^raw]
- Posterior Predictive Distributions (PPD) are not evaluated because they are suited to internal tensions with correlated data systematics rather than external tensions with unshared nuisance parameters.[^raw]
- The Bayes ratio requires problem-specific prior-volume calibration and cannot be transferred across analyses with different priors.[^raw]

## Key Figures
- `figure_1.pdf` — Toy-model 2D posterior contours illustrating how 1D marginalized projections can mask strong multi-dimensional tension.[^raw]
- `figure_2a.pdf` — Marginalized 2D posteriors in the $\Omega_{\rm m}$–$\sigma_8$ plane for representative shifted synthetic DES chains.[^raw]
- `figure_2b.pdf` — Companion marginalized 2D posteriors for shifted synthetic DES chains.[^raw]
- `figure_3.pdf` — $68\%$ and $95\%$ confidence regions for parameter differences between baseline DES and Planck alongside markers for synthetic input shifts.[^raw]
- `figure_9.pdf` — Joint marginalized 2D posteriors for DES Y1 Cosmic Shear, $3\times 2$pt, and $5\times 2$pt compared against Planck 2015 TTTEEE.[^raw]
- `figure_10a.pdf` — Joint marginalized posterior distribution of parameter differences between DES Y1 selections and Planck 15/18.[^raw]
- `figure_10b.pdf` — Companion posterior distribution of parameter differences between DES Y1 selections and Planck 15/18.[^raw]
- `Tension_tree_v2.pdf` — Extracted figure present in the raw directory.[^raw]
- `decisiontree.pdf` — Extracted figure present in the raw directory.[^raw]
- `figure_4.pdf` — Extracted figure present in the raw directory.[^raw]
- `figure_5.pdf` — Extracted figure present in the raw directory.[^raw]
- `figure_6.pdf` — Extracted figure present in the raw directory.[^raw]
- `figure_7.pdf` — Extracted figure present in the raw directory.[^raw]

[^raw]: Lemos, P. (2021). "Assessing tension metrics with dark energy survey and Planck data." 2021MNRAS.505.6179L.
