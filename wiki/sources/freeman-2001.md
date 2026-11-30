---
type: Source
title: "Sherpa: a mission-independent data analysis application"
description: "Overview of Sherpa, the object-oriented C++ modeling and fitting application in CIAO for multi-dimensional, multi-wavelength astronomical data analysis."
tags: ["software", "data-analysis", "x-ray-astronomy"]
aliases: ["2001SPIE.4477...76F", "astro-ph/0108426"]
bibcode: "2001SPIE.4477...76F"
arxiv: "astro-ph/0108426"
doi: "10.48550/arXiv.astro-ph/0108426"
year: 2001
first_author: "Freeman, Peter"
journal: "SPIE"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001SPIE.4477...76F"
sources:
  - id: "raw"
    resource: "../../raw/2001SPIE.4477...76F"
    title: "Sherpa: a mission-independent data analysis application"
    author: "human:freeman"
    last_modified: "2001-01-01T00:00:00Z"
---

# Freeman (2001): Sherpa: a mission-independent data analysis application

## Summary
This paper presents **Sherpa**, the mission-independent modeling and fitting application within the [CIAO](../entities/ciao.md) (*Chandra Interactive Analysis of Observations*) software package, written in object-oriented C++.[^raw] Designed to handle multi-dimensional and multi-wavelength astronomical datasets without hard-wired instrument assumptions, **Sherpa** separates physical source and background models (evaluated in photon space) from instrument models (which map into counts space via ancillary response files, response matrices, and numeric or analytic point-spread functions).[^raw]

The architecture integrates several [CIAO](../entities/ciao.md) components: the CIAO Data Model library for format-independent I/O (FITS, FITS binary tables, Type I & II PHA, IRAF IMH/QPOE, plus ASCII), **ChIPS** (*Chandra Imaging and Plotting System*) for visualization with *SM*, **SAODS9**, and *SAOTNG*, and the embedded S--Lang scripting language (via VARMM) introduced in CIAO 2.1.[^raw] Users can construct arbitrarily complex, nested, or parameter-linked model expressions, save and restore full session states in Model Descriptor List (MDL) files, choose among $\chi^2$-based and Poisson-likelihood fit statistics, optimize locally or globally, compare competing models, and estimate parameter confidence intervals.[^raw]

Four worked examples illustrate **Sherpa**'s flexibility across astronomical domains: multi-wavelength spectral fitting of the Seyfert 1 galaxy RE J1034+396 (*WHT*, [HST](../entities/hst.md), and *BeppoSAX*), simultaneous source-and-background X-ray spectral fitting of supernova remnant G21.5--0.9 with [Chandra X-ray Observatory](../entities/chandra.md) using the Cash statistic, joint fitting of four [Chandra X-ray Observatory](../entities/chandra.md) HEG/MEG grating spectra of Capella with atomic line identification via GUIDE/APED, and two-dimensional spatial modeling of hot intracluster gas in X-ray cluster MS 2137.3-2353 using interactive **SAODS9** region filtering and a 2D $\beta$-model.[^raw]

## Key Claims & Measurements
- **Model library size:** **Sherpa** provides nearly 40 native one- and two-dimensional models alongside 90 one-dimensional [XSPEC](../entities/xspec.md) models, plus user-compiled `libascfitUser.so` extensions (with S--Lang user models planned for CIAO 2.2).[^raw]
- **Default error estimator & Gaussian regime:** **Sherpa** defaults to `CHI GEHRELS` ($\sigma_i^2 = [1 + \sqrt{D_i + 0.75}]^2$), and notes that $\chi^2$-based approximations to Poisson log-likelihood are generally valid only in the high-counts limit with $\gtrsim 5$ counts in each bin.[^raw]
- **Simultaneous source/background fit (G21.5--0.9):** Using `xswabs*pow` and the `CASH` statistic on [Chandra X-ray Observatory](../entities/chandra.md) spectra, Powell optimization converged in 28 iterations to a minimum statistic of $-7.01375 \times 10^3$, yielding source parameters $n_{\rm H} = 2.38646 \times 10^{22}\text{ cm}^{-2}$, $\Gamma = 1.50622$, $\text{ampl} = 0.00201939$, and background parameters $n_{\rm H} = 0.629181 \times 10^{22}\text{ cm}^{-2}$, $\Gamma = 1.0345$, $\text{ampl} = 0.000101356$.[^raw]
- **Grating line identification (Capella):** Jointly fitting HEG ($\pm 1$) and MEG ($\pm 1$) spectra over $6.7$–$6.8\text{ \AA}$ with linked line amplitudes and querying APED via GUIDE identifies the $\text{Si XIII}\ 2 \to 1$ transition at $6.7403\text{ \AA}$ with emissivity $3.548 \times 10^{-17}\text{ ph cm}^3\text{ s}^{-1}$ at $\log T = 7.00$.[^raw]
- **Multi-wavelength SED fit (RE J1034+396):** Fitting two polynomial functions to $\log(\nu F_\nu)$ data from *WHT*, [HST](../entities/hst.md), and *BeppoSAX* adopts a 1% flux uncertainty (`errors = 0.01*data`) for non-Poisson data.[^raw]

## Key Equations & Formalism
- **Channel-by-channel background subtraction:**
  $$S_i' = S_i - \beta_S t_S \left[ \frac{\sum_{j=1}^N B_{i,j}}{\sum_{j=1}^N \beta_{B_j} t_{B_j}} \right]$$
  where $S_i$ is the source datum in bin $i$, $B_{i,j}$ is the background datum in bin $i$ of background dataset $j$, $t$ is the observation time, and $\beta$ is the `BACKSCAL` ratio of extraction area to total detector area.[^raw]
- **$\chi^2$ fit statistic:**
  $$\chi^2 \equiv \sum_i \frac{(D_i - M_i)^2}{\sigma_i^2}$$
  where $D_i$ is the observed datum in bin $i$, $M_i$ is the convolved model amplitude, and $\sigma_i$ is the datum uncertainty (with `CHI GEHRELS` using $\sigma_i^2 = [1 + \sqrt{D_i + 0.75}]^2$).[^raw]
- **Poisson likelihood and Cash statistic:**
  $$\mathcal{L} = \prod_i \frac{M_i^{D_i}}{D_i!} \exp(-M_i), \qquad C \equiv 2 \sum_i \left[ M_i - D_i \log M_i \right]$$
  where dropping the constant factorial term from $-2\log\mathcal{L}$ yields $C$ such that $\Delta C \sim \Delta \chi^2$ in the high-counts limit.[^raw]
- **Bayesian marginalized background statistic (`BAYES`):**
  $$B \equiv -p(\vec{x}_S \mid D) = -\sum_i \int_{x_{B,i}} dx_{B,i}\, p(\vec{x}_S, x_{B,i} \mid D)$$
  where $\vec{x}_S$ is the vector of source model parameters and $x_{B,i}$ is the implicit background amplitude in bin $i$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_i$ | Source datum in bin $i$ | counts or flux |
| $S_i'$ | Background-subtracted source datum in bin $i$ | counts |
| $B_{i,j}$ | Background datum in bin $i$ of background dataset $j$ | counts |
| $t_S, t_{B_j}$ | Observation time for source or background dataset $j$ | s |
| $\beta_S, \beta_{B_j}$ | Backscale (`BACKSCAL` ratio of extraction to detector area) | dimensionless |
| $D_i$ | Observed (source or background) datum in bin $i$ | counts or flux |
| $M_i$ | Convolved model-predicted amplitude in bin $i$ | counts or flux |
| $\sigma_i$ | Estimated uncertainty on the $i^{\rm th}$ datum | same as $D_i$ |
| $\chi^2$ | Chi-squared fit statistic | dimensionless |
| $\mathcal{L}$ | Poisson likelihood function | dimensionless |
| $C$ | Cash fit statistic ($-2\log\mathcal{L}$ up to a constant) | dimensionless |
| $B$ | Bayesian marginalized background statistic ($-p(\vec{x}_S \mid D)$) | dimensionless |
| $\vec{x}_S$ | Source model parameter vector | model-dependent |
| $x_{B,i}$ | Implicit background amplitude in bin $i$ | counts |

## Data, Mocks & Tools Used
- **Sherpa** (`entities/sherpa`, candidate) — C++ modeling and fitting application in [CIAO](../entities/ciao.md) used for all spectral and 2D spatial analyses.[^raw]
- [CIAO](../entities/ciao.md) — host software package providing the Data Model I/O library, TCD convolution library, and embedded S--Lang/VARMM scripting.[^raw]
- [XSPEC](../entities/xspec.md) — supplies 90 one-dimensional X-ray spectral models (including `xswabs` in the G21.5--0.9 example) callable inside **Sherpa**.[^raw]
- **ChIPS** (`entities/chips`, candidate) — visualization system interfacing **Sherpa** with *SM*, **SAODS9** (`entities/saods9`, candidate), and *SAOTNG*.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — source of X-ray spectra (G21.5--0.9), HEG/MEG grating spectra (Capella), and ACIS-S cluster imaging (MS 2137.3-2353).[^raw]
- [HST](../entities/hst.md) — optical/UV observations of RE J1034+396 combined with *WHT* and *BeppoSAX* (`entities/bepposax`, candidate) data.[^raw]

## Entities Mentioned
- **Sherpa** (`entities/sherpa`, candidate) — primary data analysis application described in the paper.[^raw]
- [CIAO](../entities/ciao.md) — parent software environment (v2.1+) housing **Sherpa**, Data Model, TCD, and **ChIPS**.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray mission motivating **Sherpa**'s development and providing three of the four worked examples.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package whose 1D models are integrated into **Sherpa**.[^raw]
- [HST](../entities/hst.md) — space observatory contributing to the multi-wavelength RE J1034+396 dataset.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory listed as a supported target mission for **Sherpa** analysis.[^raw]
- **ChIPS** (`entities/chips`, candidate) — plotting and imaging library used by **Sherpa**.[^raw]
- **SAODS9** (`entities/saods9`, candidate) — astronomical imaging display tool used for interactive 2D region filtering.[^raw]
- **BeppoSAX** (`entities/bepposax`, candidate) — X-ray observatory contributing to the RE J1034+396 spectrum.[^raw]

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — `BAYES` marginalized background likelihood statistic, Bayesian odds for model comparison, and planned posterior sampling.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — `COVARIANCE` parameter uncertainty method via inversion of the second-derivative matrix of the fit-statistic surface.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — instrument model classes (`RSP` for ARF/RMF folding, `PSFFromFile` for numeric kernels, and `PSFFromTCD` for analytic PSF convolution).[^raw]
- **Poisson Likelihood Statistics** (`concepts/poisson-likelihood-statistics`, candidate) — `CASH` and `BAYES` statistics for low-count regimes where Gaussian $\chi^2$ approximations break down.[^raw]
- **Parameter Estimation and Confidence Intervals** (`concepts/parameter-estimation`, candidate) — `UNCERTAINTY`, `PROJECTION`, and `COVARIANCE` methods for estimating $1\sigma$ parameter intervals.[^raw]
- **Model Comparison** (`concepts/model-comparison`, candidate) — $\chi^2$ Goodness-of-Fit, Maximum Likelihood Ratio, $F$-test, and Laplace-approximated Bayesian odds.[^raw]

## Limitations & Caveats
- **Gaussian limit for $\chi^2$ statistics:** Using $\chi^2$-based statistics on counts data breaks down below $\sim 5$ counts per bin; furthermore, `CHI GEHRELS` is not strictly $\chi^2$-distributed and can yield $\chi_G^2 / N \ll 1$ in the low-count limit.[^raw]
- **Background-subtraction restrictions:** Error estimators based on model amplitudes (`CHI MVAR`, `CHI PRIMINI`) underestimate true errors on background-subtracted data, and likelihood-based statistics (`CASH`, `BAYES`) must not be applied to background-subtracted data.[^raw]
- **Absence of analytic goodness-of-fit for likelihoods:** Neither `CASH` nor `BAYES` provides an analytic goodness-of-fit measure; assessing fit quality requires Monte Carlo simulations from the best-fit model.[^raw]
- **Parabolic surface assumptions:** `UNCERTAINTY`, `PROJECTION`, and `COVARIANCE` assume the statistical surface is approximately parabolic near the minimum and far from parameter boundaries; `UNCERTAINTY` also underestimates errors when parameters are correlated.[^raw]
- **Optimizer trade-offs:** `LEVENBERG-MARQUARDT` requires gradient evaluation, is restricted to $\chi^2$-based statistics, and can struggle on complex statistical surfaces unless switched to `SIMPLEX` near the minimum.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Freeman, Peter (2001). "Sherpa: a mission-independent data analysis application." 2001SPIE.4477...76F.
