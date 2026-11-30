---
type: Source
title: "Some Aspects of Measurement Error in Linear Regression of Astronomical Data"
description: "Derives a Bayesian structural equation model using a Gaussian mixture prior for the independent variable to perform linear regression with heteroscedastic, correlated measurement errors, intrinsic scatter, selection effects, and non-detections."
tags: ["methods", "bayesian-inference", "linear-regression", "measurement-error"]
aliases: ["2007ApJ...665.1489K", "0705.2774"]
bibcode: "2007ApJ...665.1489K"
arxiv: "0705.2774"
doi: ""
year: 2007
first_author: "Brandon C. Kelly"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007ApJ...665.1489K"
sources:
  - id: "raw"
    resource: "../../raw/2007ApJ...665.1489K"
    title: "Some Aspects of Measurement Error in Linear Regression of Astronomical Data"
    author: "human:kelly"
    last_modified: "2007-01-01T00:00:00Z"
---

# Brandon C. Kelly (2007): Some Aspects of Measurement Error in Linear Regression of Astronomical Data

## Summary

This paper presents a Bayesian structural equation modeling framework for linear regression of astronomical data in the presence of heteroscedastic and potentially correlated measurement errors in both independent and dependent variables, as well as intrinsic scatter about the regression relation.[^raw] By integrating the complete-data likelihood over the unobserved true values $(\xi, \eta)$ and modeling the intrinsic distribution of the independent variable $p(\xi|\psi)$ as a flexible mixture of $K$ Gaussians, the method yields an analytic measured-data likelihood and an efficient Gibbs sampler for posterior inference.[^raw] The framework is generalized to multiple independent variables, non-detections (censored data), and selection effects such as Malmquist bias when the selection function can be modeled mathematically.[^raw]

Through simulations, the Gaussian mixture structural model is shown to outperform ordinary least squares (OLS), BCES($Y|X$), and FITEXY estimators, particularly when measurement errors dominate the observed scatter, when the detection fraction is low, or when the true distribution of the independent variable is not a mixture of Gaussians.[^raw] As an astronomical application, the method is applied to a sample of 39 $z < 0.83$ radio-quiet quasars (RQQs) to fit the X-ray photon index $\Gamma_X$ as a function of Eddington ratio $\log (L_{\rm bol} / L_{\rm Edd})$, confirming a strong positive correlation where the X-ray spectrum softens at higher Eddington ratios.[^raw]

## Key Claims & Measurements

- **Measurement-error attenuation of correlation and slope:** When measurement errors are uncorrelated and constitute half of the observed variance in both variables ($R_x \approx 0.5$, $R_y \approx 0.5$), the observed correlation coefficient $\hat{r}$ is $\approx 50\%$ lower than the true correlation $\hat{\rho}$, and covariate measurement error biases the OLS slope toward zero.[^raw]
- **Censored-data simulation benchmark:** In a simulated censored data set with large measurement errors, the Bayesian posterior constrains $0.2 \lesssim \rho \lesssim 1$ and $0 \lesssim \beta \lesssim 2.0$ (containing the true values within the $95\%$ probability region), whereas a standard MLE ignoring measurement error yields $\hat{\beta} = 0.229 \pm 0.077$, biased from the true slope at the $3.5\sigma$ level.[^raw]
- **Radio-quiet quasar $\Gamma_X$--$\log (L_{\rm bol}/L_{\rm Edd})$ regression ($N = 39$, $z < 0.83$):** Combining a $\sim 0.4$ dex virial black hole mass uncertainty and a $\sim 0.25$ dex bolometric correction uncertainty ($L_{\rm bol} = 5.6 L_{2500}$ with standard deviation $3.1$) gives a total measurement error of $\sigma_x \sim 0.47$ dex on $\log (L_{\rm bol}/L_{\rm Edd})$, with error-to-variance ratios $R_x \sim 0.8$ and $R_y \sim 0.1$ ($\sigma_x / \tau \sim 1.5$).[^raw]
- **Bayesian posterior constraints ($K = 2$ Gaussians):** Posterior median parameters for $\Gamma_X = \alpha + \beta \log(L_{\rm bol}/L_{\rm Edd})$ are $\hat{\alpha} = 3.12 \pm 0.41$, $\hat{\beta} = 1.35 \pm 0.54$ ($95\%$ credible region $0.46 < \beta < 3.44$), intrinsic scatter $\hat{\sigma} = 0.26 \pm 0.11$, covariate mean $\hat{\mu}_\xi = -0.77 \pm 0.10$, and covariate dispersion $\hat{\sigma}_\xi = 0.32 \pm 0.12$ dex.[^raw]
- **Comparison with classical estimators on RQQ data:** Classical slope estimates are $\hat{\beta}_{\rm BCES} = 3.29 \pm 3.34$ ($95\%$ CI: $-3.26 < \beta < 9.84$), $\hat{\beta}_{\rm EXY} = 1.76 \pm 0.49$ ($95\%$ CI: $0.80 < \beta < 2.72$), and $\hat{\beta}_{\rm OLS} = 0.56 \pm 0.14$ ($95\%$ CI: $0.42 < \beta < 0.70$).[^raw] Classical intrinsic scatter estimates are $\hat{\sigma}_{\rm BCES} = 0.32$, $\hat{\sigma}_{\rm OLS} = 0.41$ ($\approx 58\%$ higher than the Bayesian median), and $\hat{\sigma}_{\rm EXY} = 0$ (since $\chi^2_{\rm EXY}/(n-2) < 1$).[^raw]
- **Intrinsic correlation in RQQs:** The Bayesian posterior median correlation coefficient is $\hat{\rho} = 0.87$ with a $95\%$ credible interval $0.328 \lesssim \rho \lesssim 0.998$, compared to the naive observed correlation $\hat{r} = 0.54$ attenuated by measurement error.[^raw]

## Key Equations & Formalism

- **Linear regression with measurement errors:**
  $$\eta_i = \alpha + \beta \xi_i + \epsilon_i, \qquad x_i = \xi_i + \epsilon_{x,i}, \qquad y_i = \eta_i + \epsilon_{y,i}$$
  where $(\xi_i, \eta_i)$ are the true values, $(x_i, y_i)$ are the measured values, $\epsilon_i \sim N(0, \sigma^2)$ is the intrinsic scatter, and $(\epsilon_{x,i}, \epsilon_{y,i})$ have variances $\sigma_{x,i}^2, \sigma_{y,i}^2$ and covariance $\sigma_{xy,i}$.[^raw]
- **Fractional bias in OLS slope and correlation (homoscedastic case):**
  $$\frac{\hat{b}}{\hat{\beta}} = \frac{1 - R_x}{1 - R_{xy}}, \qquad \frac{\hat{r}}{\hat{\rho}} = \frac{\sqrt{(1 - R_x)(1 - R_y)}}{1 - R_{xy}}$$
  where $R_x = \sigma_x^2 / \mathrm{Var}(x)$, $R_y = \sigma_y^2 / \mathrm{Var}(y)$, and $R_{xy} = \sigma_{xy} / \mathrm{Cov}(x,y)$.[^raw]
- **Gaussian mixture prior on the true covariate:**
  $$p(\xi_i|\psi) = \sum_{k=1}^{K} \frac{\pi_k}{\sqrt{2\pi \tau_k^2}} \exp\left\{-\frac{(\xi_i - \mu_k)^2}{2\tau_k^2}\right\}, \qquad \sum_{k=1}^K \pi_k = 1$$
  where $\psi = (\pi, \mu, \tau^2)$ parameterizes the $K$ Gaussian components.[^raw]
- **Marginalized measured-data likelihood for ${\bf z}_i = (y_i, x_i)$:**
  $$p(x,y|\theta,\psi) = \prod_{i=1}^n \sum_{k=1}^K \frac{\pi_k}{2\pi |V_{k,i}|^{1/2}} \exp\left\{-\frac{1}{2}({\bf z}_i - \zeta_k)^T V_{k,i}^{-1} ({\bf z}_i - \zeta_k)\right\}$$
  with $\zeta_k = (\alpha + \beta \mu_k, \mu_k)$ and component covariance matrix $V_{k,i}$ combining $\beta^2\tau_k^2 + \sigma^2 + \sigma_{y,i}^2$, $\tau_k^2 + \sigma_{x,i}^2$, and $\beta\tau_k^2 + \sigma_{xy,i}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_i, \eta_i$ | True independent and dependent variables | problem-dependent |
| $x_i, y_i$ | Measured independent and dependent variables | problem-dependent |
| $\alpha, \beta$ | Linear regression intercept and slope | $\beta$: $[\eta]/[\xi]$ |
| $\sigma^2$ | Variance of intrinsic scatter $\epsilon_i$ about the regression line | $[\eta]^2$ |
| $\sigma_{x,i}^2, \sigma_{y,i}^2, \sigma_{xy,i}$ | Measurement error variances and covariance for point $i$ | $[\xi]^2, [\eta]^2, [\xi][\eta]$ |
| $R_x, R_y, R_{xy}$ | Ratios of measurement error (co)variance to observed (co)variance | dimensionless |
| $K$ | Number of Gaussian components in the mixture prior | integer |
| $\pi_k, \mu_k, \tau_k^2$ | Weight, mean, and variance of the $k^{\rm th}$ Gaussian component | $\sum_k \pi_k = 1$ |
| $\rho, r$ | True and observed linear correlation coefficients | dimensionless |
| $\Gamma_X$ | X-ray photon index ($\Gamma_X = \alpha_X + 1$) | dimensionless |
| $L_{\rm bol} / L_{\rm Edd}$ | Quasar Eddington ratio | dimensionless |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — source of X-ray photon index $\Gamma_X$ measurements for the 39 radio-quiet quasars.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical spectra used to measure $L_{2500}$, H$\beta$ FWHM, and H$\beta$ luminosity for virial black hole mass estimates.[^raw]
- **IDL Astronomy User's Library** (`entities/idl-astronomy-library`, candidate) — distribution channel for the public IDL Gibbs-sampling routines.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observations of the RQQ sample.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical spectroscopy of the RQQ sample.[^raw]

## Concepts Covered

- [Bayesian Inference](../concepts/bayesian-inference.md) — hierarchical structural equation modeling and Gibbs sampling for posterior parameter estimation.[^raw]
- **Measurement-Error Linear Regression** (`concepts/measurement-error-regression`, candidate) — accounting for heteroscedastic, correlated errors in both $x$ and $y$ alongside intrinsic scatter.[^raw]
- **Gaussian Mixture Modeling** (`concepts/gaussian-mixture-model`, candidate) — flexible conjugate prior $p(\xi|\psi)$ approximating arbitrary covariate distributions.[^raw]
- **Censored Regression** (`concepts/censored-regression`, candidate) — incorporating non-detections and selection functions into the likelihood.[^raw]

## Limitations & Caveats

- Measurement errors on $(x_i, y_i)$ are assumed to be Gaussian with zero mean and known covariance matrices $\Sigma_i$, and the intrinsic scatter $\epsilon_i$ about the linear relation is assumed to be Gaussian with constant variance $\sigma^2$.[^raw]
- Selection effects (such as Malmquist bias) can be incorporated only insofar as the selection function can be modeled mathematically.[^raw]
- In the RQQ illustration, bolometric luminosity is estimated using a constant bolometric correction $L_{\rm bol} = 5.6 L_{2500}$ and virial black hole masses carry $\sim 0.4$ dex systematic uncertainty, leading to error-dominated scatter ($\sigma_x / \tau \sim 1.5$).[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Brandon C. Kelly (2007). "Some Aspects of Measurement Error in Linear Regression of Astronomical Data." 2007ApJ...665.1489K.
