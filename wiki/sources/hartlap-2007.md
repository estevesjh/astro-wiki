---
type: Source
title: "Why your model parameter confidences might be too optimistic. Unbiased estimation of the inverse covariance matrix"
description: "Proves when sample covariance matrices become singular, derives the Hartlap correction factor for unbiased inverse covariance estimation under Gaussian independent data, and tests its limits under SVD, marginalisation, Fisher forecasts, bootstrapping, and non-Gaussian noise."
tags: ["cosmology", "covariance-estimation", "weak-lensing"]
aliases: ["2007A&A...464..399H", "astro-ph/0608064"]
bibcode: "2007A&A...464..399H"
arxiv: "astro-ph/0608064"
doi: "10.48550/arXiv.astro-ph/0608064"
year: 2007
first_author: "Hartlap, J."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007A&A...464..399H"
sources:
  - id: "raw"
    resource: "../../raw/2007A&A...464..399H"
    title: "Why your model parameter confidences might be too optimistic. Unbiased estimation of the inverse covariance matrix"
    author: "human:hartlap"
    last_modified: "2007-01-01T00:00:00Z"
---

# Hartlap (2007): Why your model parameter confidences might be too optimistic. Unbiased estimation of the inverse covariance matrix

## Summary
This paper investigates biases in maximum-likelihood parameter confidence regions when the population covariance matrix $\mathbf{\Sigma}$ is estimated from $n$ independent realisations of a $p$-bin data vector.[^raw] The authors prove analytically that the maximum-likelihood covariance estimator $\hat{\mathbf{C}}^{\rm ML}$ is singular for $p > n$ when the mean vector is known, and for $p > n - 1$ when the mean vector is estimated from the same data set, while also demonstrating that the estimated mean and covariance matrix are statistically independent.[^raw]

Even when $\hat{\mathbf{C}}^{\rm ML}$ is invertible, its direct inverse $\hat{\mathbf{C}}^{-1}_* = (\hat{\mathbf{C}}^{\rm ML})^{-1}$ is a biased estimator of $\mathbf{\Sigma}^{-1}$, steepening the log-likelihood surface and causing an underestimation of parameter confidence regions.[^raw] Under the assumptions of Gaussian errors and statistically independent data vectors, the authors present an unbiased estimator $\hat{\mathbf{C}}^{-1} = \frac{n - p - 2}{n - 1} \hat{\mathbf{C}}^{-1}_*$ for $p < n - 2$ (correcting a typographical error in Anderson's textbook) and verify it with Monte-Carlo simulations.[^raw]

The authors further show that Singular Value Decomposition (SVD) pseudo-inversion for $p \ge n - 1$ produces an uncontrollable, model-dependent bias, and that non-linear operations on an unbiased log-likelihood—such as parameter marginalisation or computing $\sqrt{\det \mathbf{F}^{-1}}$ from the Fisher matrix—still introduce biases.[^raw] Finally, they test violations of the Gaussianity and independence assumptions using pair-bootstrapped weak lensing shear correlation functions $\xi_+(\vartheta)$ and log-normal noise.[^raw]

## Key Claims & Measurements
- **Singularity threshold of $\hat{\mathbf{C}}^{\rm ML}$:** The sample covariance matrix is singular for $p > n$ when the mean vector $\boldsymbol{\mu}$ is known, and for $p > n - 1$ when $\boldsymbol{\mu}$ is estimated from the $n$ data vectors.[^raw]
- **Unbiased inverse covariance estimator:** For Gaussian noise, statistically independent data vectors, and an estimated mean, $\langle \hat{\mathbf{C}}^{-1}_* \rangle = \frac{n-1}{n-p-2}\mathbf{\Sigma}^{-1}$, yielding an unbiased estimator $\hat{\mathbf{C}}^{-1} = \frac{n-p-2}{n-1}\hat{\mathbf{C}}^{-1}_*$ for $p < n - 2$.[^raw]
- **Failure of SVD pseudo-inversion:** For $p \ge n - 1$ (tested with $p_1 = 240$, $n = 60$, and $10^4$ Monte-Carlo realisations across three covariance models, including correlated model $\epsilon = 0.05$), the bias of the SVD pseudo-inverse depends strongly on the unknown true covariance structure and does not scale simply with binning.[^raw]
- **Bias in marginalised log-likelihood:** Using $\hat{\mathbf{C}}^{-1}$ with $\mathbf{\Sigma}^{\rm d,c}$ over $\approx 3 \times 10^4$ repetitions, the marginalised 1D log-likelihood sum exhibits a bias of up to $\approx 8\%$ for a straight-line fit (marginalised over the intercept) and less for a power-law fit (marginalised over the index), slightly overestimating single-parameter error bars.[^raw]
- **Bias in Fisher matrix volume:** Under the same simulations, $\sqrt{\det \mathbf{F}^{-1}}$ computed with $\hat{\mathbf{C}}^{-1}$ overestimates the true confidence region size by up to $\approx 30\%$ for the straight-line fit as $p/n$ approaches unity, with a comparable but slightly smaller overestimation for the power-law fit.[^raw]
- **Pair bootstrapping in weak lensing:** For a simulated single-field weak lensing survey ($N_{\rm g} = 500$ galaxies, $N_{\rm bs} = 40$ bootstrap realisations of $N_{\rm p} = N_{\rm g}(N_{\rm g}-1)/2$ pairs, averaged over $\approx 2 \times 10^4$ realisations), $\hat{\mathbf{C}}^{-1}$ deviates from $\mathbf{\Sigma}^{-1}$ by only $\approx 1\%$ despite pair and bin correlations.[^raw]
- **Log-normal non-Gaussian noise:** Replacing Gaussian noise with log-normal noise ($\sigma^2 = 1$) breaks the exact unbiasedness of $\hat{\mathbf{C}}^{-1}$, though for $p/n > 0.2$ the corrected estimator still outperforms the uncorrected $\hat{\mathbf{C}}^{-1}_*$.[^raw]

## Key Equations & Formalism
- **Maximum-likelihood covariance estimator:**
  $$\hat{\mathbf{C}}_{ij}^{\rm ML} = \frac{1}{n}\sum_{k=1}^{n} \left(d_i^{(k)} - \mu_i\right)\left(d_j^{(k)} - \mu_j\right)$$
  where $\mathbf{d}^{(k)} \in \mathbb{R}^p$ is the $k$-th of $n$ independent data vector realisations and $\boldsymbol{\mu}$ is the mean vector.[^raw]
- **Expectation value of the naive inverse covariance:**
  $$\left\langle \hat{\mathbf{C}}^{-1}_* \right\rangle = \frac{N}{N - p - 1}\,\mathbf{\Sigma}^{-1} \quad \text{for } p < N - 1$$
  where $\hat{\mathbf{C}}^{-1}_* = (\hat{\mathbf{C}}^{\rm ML})^{-1}$, $N = n$ if $\boldsymbol{\mu}$ is known, and $N = n - 1$ if $\boldsymbol{\mu}$ is estimated from the data.[^raw]
- **Unbiased inverse covariance estimator (Hartlap factor):**
  $$\hat{\mathbf{C}}^{-1} = \frac{n - p - 2}{n - 1}\,\hat{\mathbf{C}}^{-1}_* \quad \text{for } p < n - 2$$
  applicable when the mean vector is estimated from the same $n$ Gaussian, independent data vectors.[^raw]
- **Shear correlation function estimator and shape-noise covariance:**
  $$\hat{\xi}_+(\vartheta) = \frac{\sum_{ij}\left(\epsilon_{1}^{(i)}\epsilon_{1}^{(j)} + \epsilon_{2}^{(i)}\epsilon_{2}^{(j)}\right)\Delta_\vartheta\left(|\boldsymbol{\theta}_i - \boldsymbol{\theta}_j|\right)}{2 n_{\rm p}(\vartheta)}, \qquad \mathbf{\Sigma}_{ij} = \frac{\sigma_\epsilon^4}{2\,n_{\rm p}(\vartheta_i)}\,\delta_{ij}$$
  where $\epsilon = \epsilon_1 + {\rm i}\epsilon_2$ is the complex galaxy ellipticity with Gaussian dispersion $\sigma_\epsilon/\sqrt{2}$ per component, $\Delta_\vartheta$ is the angular bin indicator, and $n_{\rm p}(\vartheta)$ is the number of galaxy pairs in the bin centred on $\vartheta$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{d}$ | Measured or simulated data vector | $\in \mathbb{R}^p$ |
| $p$ | Number of bins / entries in the data vector | dimensionless |
| $n$ | Number of independent data realisations | dimensionless |
| $\boldsymbol{\mu}$ | Population or sample mean data vector | same as $\mathbf{d}$ |
| $\mathbf{\Sigma}$ | Population covariance matrix | $p \times p$ matrix |
| $\hat{\mathbf{C}}^{\rm ML}$ | Maximum-likelihood estimator of the covariance matrix | $p \times p$ matrix |
| $\hat{\mathbf{C}}^{-1}_*$ | Naive inverse of $\hat{\mathbf{C}}^{\rm ML}$ | $p \times p$ matrix |
| $\hat{\mathbf{C}}^{-1}$ | Unbiased estimator of $\mathbf{\Sigma}^{-1}$ | $p \times p$ matrix |
| $\mathcal{L}(\mathbf{d}|\boldsymbol{\pi})$ | Log-likelihood function for parameter vector $\boldsymbol{\pi}$ | dimensionless |
| $\mathbf{F}$ | Fisher information matrix | parameter$^{-2}$ |
| $\hat{\xi}_+(\vartheta)$ | Estimator of the weak lensing shear correlation function | dimensionless |
| $N_{\rm g}, N_{\rm bs}, n_{\rm p}$ | Number of galaxies, bootstrap realisations, and galaxy pairs | dimensionless |

## Data, Mocks & Tools Used
- No named external survey datasets, mock catalogs, or cosmological software packages from the controlled vocabulary are used; the analysis relies on synthetic Monte-Carlo simulations of Gaussian and log-normal data vectors, Singular Value Decomposition (SVD), and pair-bootstrap resampling of a simulated weak lensing field.[^raw]

## Entities Mentioned
- [CFHTLS](../entities/cfhtls.md) — Cited via the CFHTLS-Deep weak lensing analysis as an example that adopts an analytical Gaussian approximation to the shear correlation function covariance matrix.[^raw]

## Concepts Covered
- [Covariance Estimation](../concepts/covariance-estimation.md) — Central subject of the paper: derives the singularity condition for sample covariances, the bias correction factor for $\mathbf{\Sigma}^{-1}$, and biases in Fisher matrix volume measures.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Investigates biases in maximum-likelihood confidence contours and 1D marginalised log-likelihood functions when using an estimated inverse covariance matrix.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Uses the weak lensing shear two-point correlation function $\xi_+(\vartheta)$ as a test case for pair-bootstrap covariance estimation.[^raw]

## Limitations & Caveats
- The unbiased estimator $\hat{\mathbf{C}}^{-1}$ strictly requires Gaussian noise and statistically independent data vectors, and is only defined for $p < n - 2$ (vanishing at $p = n - 2$).[^raw]
- Even with an unbiased $\hat{\mathbf{C}}^{-1}$, non-linear operations on the log-likelihood—such as marginalisation over nuisance parameters or evaluating $\sqrt{\det \mathbf{F}^{-1}}$—remain biased, and the authors caution that $\sqrt{\det \mathbf{F}^{-1}}$ should not be used as an absolute measure of measurement uncertainty.[^raw]
- When errors are non-Gaussian (e.g., log-normal), $\hat{\mathbf{C}}^{-1}$ is no longer guaranteed to be unbiased and its validity must be checked case by case.[^raw]
- Using SVD pseudo-inversion when $p \ge n - 1$ introduces an uncontrollable bias that depends on the unknown population covariance matrix.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Hartlap, J. (2007). "Why your model parameter confidences might be too optimistic. Unbiased estimation of the inverse covariance matrix." 2007A&A...464..399H.
