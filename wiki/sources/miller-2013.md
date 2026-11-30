---
type: Source
title: "Bayesian galaxy shape measurement for weak lensing surveys - III. Application to the Canada-France-Hawaii Telescope Lensing Survey"
description: "Describes the full Bayesian model-fitting lensfit shear measurement pipeline, its application to the 154 deg^2 CFHTLenS survey, and its simulation-based calibration of noise bias."
tags: ["weak-lensing", "shape-measurement", "cosmic-shear"]
aliases: ["2013MNRAS.429.2858M", "1210.8201"]
bibcode: "2013MNRAS.429.2858M"
arxiv: "1210.8201"
doi: "10.1093/mnras/sts454"
year: 2013
first_author: "Miller, L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.429.2858M"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.429.2858M"
    title: "Bayesian galaxy shape measurement for weak lensing surveys - III. Application to the Canada-France-Hawaii Telescope Lensing Survey"
    author: "human:miller"
    last_modified: "2013-01-01T00:00:00Z"
---

# Miller (2013): Bayesian galaxy shape measurement for weak lensing surveys - III. Application to the Canada-France-Hawaii Telescope Lensing Survey

## Summary

This paper presents a full Bayesian model-fitting weak gravitational lensing shear measurement pipeline, extending the [lensfit](../entities/lensfit.md) algorithm to real ground-based survey data from the [CFHTLenS](../entities/cfhtlens.md) analysis of the [CFHTLS](../entities/cfhtls.md) Wide survey.[^raw] The pipeline models the spatially and temporally varying point spread function (PSF) on individual exposures—including discontinuities between CCDs in the **MegaCam** (`entities/megacam`, candidate) mosaic—and jointly fits PSF-convolved two-component (exponential disk plus de Vaucouleurs bulge) galaxy models across multiple dithered exposures without interpolating or co-adding the images.[^raw]

To isolate galaxy ellipticity $(e_1, e_2)$, the method performs Bayesian marginalisation over five nuisance parameters: galaxy position $(x, y)$, size $r$, flux, and bulge fraction $B$, adopting empirically motivated priors including disk size distributions from [HST](../entities/hst.md) WFPC2 Groth Strip observations.[^raw] Because the pipeline modifies the shear estimator from a posterior probability estimator to a likelihood estimator to avoid sensitivity-correction anisotropy, it requires an empirical multiplicative calibration for noise bias, which is derived and propagated into a systematic error covariance matrix using two independent sets of CFHTLenS-matched image simulations based on **GREAT** (`entities/great`, candidate) and **SkyMaker** (`entities/skymaker`, candidate).[^raw]

## Key Claims & Measurements

- **Survey footprint and depth:** CFHTLenS analyses 171 pointings covering $154\,\mathrm{deg}^2$ across four contiguous patches—W1 ($63.8\,\mathrm{deg}^2$), W2 ($22.6\,\mathrm{deg}^2$), W3 ($44.2\,\mathrm{deg}^2$), and W4 ($23.3\,\mathrm{deg}^2$)—in five optical bands ($u^*g'r'i'z'$), with shape measurements performed in the $i'$ band to $i'_{\rm AB} < 24.7$ (within a $5\sigma$ point-source limit of $i'_{\rm AB} \sim 25.5$) and signal-to-noise ratio $\nu_{\rm SN} \gtrsim 10$ (down to $\sim 7$ for the faintest galaxies).[^raw]
- **Seeing and exposure structure:** All fields satisfy a FWHM seeing requirement of $< 0.8''$ (typical PSF HWHM of $0.35''$, compared to the MegaCam pixel scale of $0.187''$), with typically $5$–$7$ (and up to $14$) $i'$-band exposures per pointing dithered by up to $90''$ in declination and $24''$ in right ascension in W1, W3, and W4, and up to $400''$ in W2.[^raw]
- **Patch-level calibration gain:** Simultaneous astrometric and photometric calibration across entire CFHTLenS patches using [THELI](../entities/theli.md) improved accuracy by a factor of $2$–$3$ compared to earlier single-pointing ($1\,\mathrm{deg}^2$) calibrations.[^raw]
- **Two-component galaxy model:** Galaxies are modelled with seven free parameters ($e_1, e_2, x, y, r$, flux, bulge fraction), where a fraction $f_B$ are single-component de Vaucouleurs bulges (Sérsic index $4$) and $(1 - f_B)$ are composite exponential disk (Sérsic index $1$) plus bulge (Sérsic index $4$) systems truncated at $4.5$ exponential scalelengths or half-light radii, with the bulge half-light radius set equal to the disk exponential scalelength ($0.6$ times the disk half-light radius).[^raw]
- **Noise-bias calibration and cosmological impact:** Resampling $N = 100$ pairs from the likelihood distribution of the multiplicative calibration parameters $(\alpha, \beta)$ yields a systematic error covariance matrix for the calibrated two-point shear correlation function $\xi_{\pm}^{\rm cal}(\theta)$; although the correction is larger in the higher-redshift tomographic bin ($0.85 < z < 1.3$) than in $0.5 < z < 0.85$ or $0.1 < z < 1.3$, it remains well within CFHTLenS statistical errors and has a negligible effect on cosmological parameter estimates.[^raw]

## Key Equations & Formalism

- **Complex ellipticity transformation under reduced shear:**
  $$\boldsymbol{e} = \frac{\boldsymbol{e^s} + \boldsymbol{g}}{1 + \boldsymbol{g^{*}e^s}}$$
  where $\boldsymbol{e} = [(a-b)/(a+b)]\exp(2i\theta)$ is the observed complex ellipticity (with major/minor axes $a, b$ and orientation $\theta$), $\boldsymbol{e^s}$ is the intrinsic galaxy ellipticity, and $\boldsymbol{g}$ is the complex reduced shear with conjugate $\boldsymbol{g^{*}}$.[^raw]

- **Unbiased weak-shear expectation value:**
  $$\left\langle \boldsymbol{e} \right\rangle = \boldsymbol{g}$$
  valid for an unbiased galaxy sample with $g < 1$ and $\left\langle \boldsymbol{e^s} \right\rangle = 0$.[^raw]

- **Two-component pixel likelihood / goodness-of-fit statistic:**
  $$\chi^2 \equiv -2\log\mathcal{L} = \sum_i \left[\frac{y_i - SBg_i - S(1-B)f_i}{\sigma_i}\right]^2$$
  where $y_i$ is the image data value of pixel $i$, $\sigma_i$ is its statistical uncertainty, $f_i$ is the disk component model value, $g_i$ is the bulge component model value, $S$ is the galaxy flux normalization, and $B$ is the bulge fraction.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\boldsymbol{e} = (e_1, e_2)$ | Observed complex galaxy ellipticity, $(a-b)/(a+b)\exp(2i\theta)$ | dimensionless |
| $\boldsymbol{e^s}$ | Intrinsic (unlensed) complex galaxy ellipticity | dimensionless |
| $\boldsymbol{g}$ | Complex reduced gravitational shear | dimensionless |
| $r, r_d$ | Galaxy size / disk exponential scalelength | arcsec |
| $S$ | Galaxy total flux normalization | data counts / flux units |
| $B$ | Bulge-to-total flux fraction | dimensionless |
| $f_B$ | Fraction of pure bulge-dominated galaxies in the population | dimensionless |
| $\nu_{\rm SN}$ | Integrated galaxy signal-to-noise ratio | dimensionless |
| $\mathcal{L}$ | Pixel-level likelihood function ($\chi^2 \equiv -2\log\mathcal{L}$) | dimensionless |
| $y_i, \sigma_i$ | Data value and statistical uncertainty in pixel $i$ | data counts |
| $f_i, g_i$ | Disk and bulge model surface brightness values in pixel $i$ | normalized counts |
| $\xi_{\pm}^{\rm cal}(\theta)$ | Calibration-corrected two-point shear correlation function | dimensionless |
| $(\alpha, \beta)$ | Multiplicative noise-bias calibration parameters | dimensionless |
| $K_N(\theta)$ | Two-point shear correlation calibration correction term | dimensionless |

## Data, Mocks & Tools Used

- [CFHTLenS](../entities/cfhtlens.md) — $154\,\mathrm{deg}^2$ weak lensing survey dataset in $i'$ band ($i'_{\rm AB} < 24.7$) analysed in this work.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Parent Canada-France-Hawaii Telescope Wide Legacy Survey imaging ($u^*g'r'i'z'$).[^raw]
- [lensfit](../entities/lensfit.md) — Core Bayesian model-fitting shear measurement algorithm extended and applied here.[^raw]
- **Elixir** (`entities/elixir`, candidate) — Pipeline used for initial photometric detrending of individual exposures.[^raw]
- [THELI](../entities/theli.md) — Data reduction pipeline used for simultaneous patch-level astrometric and photometric calibration.[^raw]
- [HST](../entities/hst.md) — WFPC2 Groth Strip imaging used to derive the empirical galaxy disk size prior.[^raw]
- **GREAT** (`entities/great`, candidate) — Image simulation framework used to test the pipeline and calibrate noise bias.[^raw]
- **SkyMaker** (`entities/skymaker`, candidate) — Image simulation code used for independent CFHTLenS shear calibration tests.[^raw]

## Entities Mentioned

- [CFHTLenS](../entities/cfhtlens.md) — Primary weak lensing survey analysed ($154\,\mathrm{deg}^2$, four patches W1–W4).[^raw]
- [CFHTLS](../entities/cfhtls.md) — Parent five-band optical Wide Legacy Survey.[^raw]
- **MegaCam** (`entities/megacam`, candidate) — $1\,\mathrm{deg}^2$ mosaic CCD camera on CFHT with $0.187''$ pixel scale.[^raw]
- [HST](../entities/hst.md) — Space telescope providing high-resolution WFPC2 Groth Strip galaxy sizes.[^raw]
- [lensfit](../entities/lensfit.md) — Bayesian galaxy shape measurement software.[^raw]
- [THELI](../entities/theli.md) — Astrometric and photometric image processing pipeline.[^raw]
- **Elixir** (`entities/elixir`, candidate) — Exposure-level detrending pipeline.[^raw]
- **GREAT** (`entities/great`, candidate) — Gravitational lensing image simulation benchmark/code.[^raw]
- **SkyMaker** (`entities/skymaker`, candidate) — Synthetic astronomical image simulation code.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological weak-lensing observable targeted by the two-point shear correlation function $\xi_{\pm}^{\rm cal}(\theta)$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Pixel-level PSF modelling across individual dithered exposures, accounting for spatial variation, camera distortion, and CCD mosaic discontinuities.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Analytic and numerical Bayesian marginalisation over galaxy position, size, flux, and bulge fraction nuisance parameters.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Propagation of multiplicative noise-bias calibration uncertainties $(\alpha, \beta)$ into a systematic error covariance matrix via $N = 100$ posterior samples.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Motivates the $i'_{\rm AB} < 24.7$ magnitude cut and defines the tomographic bins ($0.1 < z < 1.3$, $0.5 < z < 0.85$, $0.85 < z < 1.3$).[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Motivating cosmological application of weak gravitational lensing alongside general relativity tests.[^raw]

## Limitations & Caveats

- **Need for simulation-based noise-bias calibration:** Switching from a posterior probability estimator to a likelihood estimator avoids sensitivity-correction anisotropy but introduces noise bias that must be calibrated empirically from simulations rather than being eliminated analytically by the Bayesian formalism.[^raw]
- **Fixed bulge-to-disk size ratio:** To avoid an extra non-analytically-marginalisable parameter, the bulge half-light radius is fixed equal to the disk exponential scalelength ($0.6$ times the disk half-light radius), which lies near the upper end of literature values.[^raw]
- **High-redshift morphological evolution:** The two-component bulge-plus-disk model is calibrated against low-redshift galaxy populations; whether morphological complexity at high redshift introduces model bias at the precision required for future larger-area surveys remains to be established.[^raw]
- **Redshift evolution of simulation priors:** Calibration simulations match coarse observed size and ellipticity distributions, leaving uncertainties regarding the redshift evolution of galaxy properties for next-generation surveys.[^raw]

## Key Figures

- `W1m0m1_i_5.eps`, `W1m0m1_i_9.eps`, `W1m0m1_i_28.eps`, `W1m0m1_i_59.eps` — Figures extracted in the raw directory for the CFHTLenS W1m0m1 $i'$-band pointing (specific captions and panel descriptions are not included in the provided text excerpt).[^raw]

[^raw]: Miller, L. (2013). "Bayesian galaxy shape measurement for weak lensing surveys - III. Application to the Canada-France-Hawaii Telescope Lensing Survey." 2013MNRAS.429.2858M.
