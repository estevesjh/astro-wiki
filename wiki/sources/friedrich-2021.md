---
type: Source
title: "Dark Energy Survey year 3 results: covariance modelling and its impact on parameter estimation and quality of fit"
description: "Validation of the fiducial theoretical 3x2pt covariance matrix model for DES Year 3 using a linearized Gaussian likelihood framework, lognormal simulations, and importance sampling."
tags: ["cosmology", "covariance-estimation", "weak-lensing"]
aliases: ["2021MNRAS.508.3125F", "2012.08568"]
bibcode: "2021MNRAS.508.3125F"
arxiv: "2012.08568"
doi: "10.48550/arXiv.2012.08568"
year: 2021
first_author: "Friedrich, O."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.508.3125F"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.508.3125F"
    title: "Dark Energy Survey year 3 results: covariance modelling and its impact on parameter estimation and quality of fit"
    author: "human:friedrich"
    last_modified: "2021-01-01T00:00:00Z"
---

# Friedrich (2021): Dark Energy Survey year 3 results: covariance modelling and its impact on parameter estimation and quality of fit

## Summary
This paper presents and validates the fiducial theoretical covariance matrix model for the combined 2-point function (3x2pt) cosmological analysis of the [DES Year 3](../entities/des-y3.md) dataset, which combines galaxy clustering, [Cosmic Shear](../concepts/cosmic-shear.md), and galaxy-galaxy lensing in real space.[^raw] The fiducial covariance is constructed analytically from a [Halo Model](../concepts/halo-model.md) incorporating a dominant Gaussian component, non-Gaussian trispectrum and super-sample covariance terms, [Redshift-Space Distortions](../concepts/redshift-space-distortions.md), curved-sky geometry, exact finite angular bin widths, non-Limber clustering calculations, Gaussian shape noise, Poissonian shot noise, and an $f_{\mathrm{sky}}$ scaling for the finite survey footprint (while retaining exact survey geometry in sampling-noise terms).[^raw]

To test the validity of these approximations without running prohibitively large suites of N-body simulations or full MCMC chains, the author employs a linearized Gaussian likelihood formalism complemented by `FLASK` lognormal simulations, 1st-order Precision Matrix Expansion (PME), and importance sampling of fiducial MCMC chains.[^raw] The analysis quantifies how each modelling assumption affects both the goodness-of-fit (maximum posterior $\chi^2$) and cosmological parameter inference (posterior widths and scatter of maximum posterior values).[^raw] Overall, the fiducial covariance model is shown to be robust, with residual $\chi^2$ and parameter-scatter biases remaining at the few-percent level.[^raw]

## Key Claims & Measurements
- Within the linearized likelihood framework (28 total parameters with Gaussian priors on 13 nuisance parameters, giving an effective parameter count $N_{\mathrm{param,eff}} \approx 23.4$), the expected average maximum posterior $\chi^2$ for an exact 3x2pt covariance is $\approx 507.6$.[^raw]
- Adding all unmodelled covariance and likelihood approximations in quadrature increases the expected maximum posterior $\chi^2$ for the DES-Y3 3x2pt analysis by $\approx 4\%$ ($\Delta \chi^2 \approx 20.3$) on average.[^raw]
- The single largest impact on goodness-of-fit comes from the $f_{\mathrm{sky}}$ approximation for finite survey geometry, which increases the 3x2pt maximum posterior $\chi^2$ on average by $3.7\%$ ($\Delta \chi^2 \approx 18.9$).[^raw]
- For parameter estimation, evaluating the covariance at a fiducial cosmology that differs from the true cosmology is the dominant source of uncertainty: across 100 cosmologies drawn from a fiducial MCMC chain, it increases the scatter of maximum posterior values by $\approx 3\%$ for $\Omega_m$ and $\sigma_8$ and by $\approx 5\%$ for the dark energy equation-of-state parameter $w$, while posterior widths $\sigma_\pi$ are nearly unchanged.[^raw]
- Both the connected trispectrum and super-sample covariance have a negligible impact on the DES-Y3 3x2pt analysis within the linearized likelihood framework.[^raw]
- Unlike [DES Year 1](../entities/des-y1.md), which used fine-bin re-summation, the DES-Y3 fiducial covariance incorporates exact finite angular bin widths for all three 2-point functions, eliminating a major source of error in the cosmic variance and mixed covariance terms.[^raw]
- For the 2x2pt data vector ($302$ data points) tested on `FLASK` lognormal mocks, the fiducial analytic covariance yields $\langle \chi^2 \rangle \approx 318.8$ ($5.5\%$ bias), which 1st-order PME reduces to $\approx 307.9$ ($1.9\%$ bias) and an analytic masking ansatz reduces to $\approx 304.8$ ($< 1\%$ bias); shape-noise-free PME only reduces $\langle \chi^2 \rangle$ to $\approx 314.3$ ($\approx 316.6$ with the analytic ansatz), demonstrating that shape-noise-dependent mixed terms drive the residual $f_{\mathrm{sky}}$ masking offset.[^raw]

## Key Equations & Formalism
- **Bayesian posterior distribution** for model parameters $\boldsymbol{\pi}$ given measured data vector $\boldsymbol{\hat\xi}$ and prior $\mathrm{pr}(\boldsymbol{\pi})$:
  $$p(\boldsymbol{\pi}|\boldsymbol{\hat\xi}) = \frac{1}{\mathcal{N}}\ \mathcal{L}(\boldsymbol{\pi}|\boldsymbol{\hat\xi})\ \mathrm{pr}(\boldsymbol{\pi})$$
  where $\mathcal{L}(\boldsymbol{\pi}|\boldsymbol{\hat\xi}) \equiv p(\boldsymbol{\hat\xi}|\boldsymbol{\pi})$ is the likelihood and $\mathcal{N}$ is the normalization constant.[^raw]
- **Naive $f_{\mathrm{sky}}$ galaxy pair count** in angular bin $[\theta_-, \theta_+]$ between samples $a$ and $b$:
  $$N_{\mathrm{pair,}f_{\mathrm{sky}}}^{ab}[\theta_{-},\theta_{+}] = 4\pi^2(\theta_{+}^2 - \theta_{-}^2) f_{\mathrm{sky}}n_a n_b$$
  where $f_{\mathrm{sky}}$ is the survey sky fraction and $n_a, n_b$ are the galaxy number densities.[^raw]
- **First-order Precision Matrix Expansion (PME)** for estimating the inverse covariance $\boldsymbol{\hat\Psi}$ from a limited number of simulations:
  $$\boldsymbol{\hat\Psi} = \mathbf{C}_{\mathrm{model}}^{-1} - \mathbf{C}_{\mathrm{model}}^{-1} (\mathbf{\hat B}-\mathbf{B}_{\mathrm{model}}) \mathbf{C}_{\mathrm{model}}^{-1}$$
  where $\mathbf{C}_{\mathrm{model}}$ is the full analytic covariance model, $\mathbf{B}_{\mathrm{model}}$ is the modelled sub-matrix (or full covariance), and $\mathbf{\hat B}$ is the corresponding estimate from simulations.[^raw]
- **[Metacalibration](../entities/metacalibration.md) galaxy-galaxy lensing estimator** expressed with response-transformed ellipticities $\tilde\epsilon_{t,j\rightarrow i} = \epsilon_{t,j\rightarrow i}/R_j$ and weights $\tilde w_j^s = w_j^s R_j$:
  $$\hat \gamma_t[\theta_1, \theta_2] = \frac{\sum_{\mathrm{pxl}\ i,\ \mathrm{source}\ j} \Delta_{[\theta_1, \theta_2]}^{ij}\ \delta_{l,i}\ \tilde\epsilon_{t,j\rightarrow i}\ \tilde w_j^s}{\sum_{\mathrm{pxl}\ i,\ \mathrm{source}\ j} \Delta_{[\theta_1, \theta_2]}^{ij}\ \tilde w_j^s}$$
  where $\delta_{l,i}$ is the lens overdensity in pixel $i$, $\Delta_{[\theta_1, \theta_2]}^{ij}$ is the angular bin selector, and $R_j$ is the shear response of source galaxy $j$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\boldsymbol{\hat\xi}$ | Measured 2-point correlation data vector | dimensionless |
| $\boldsymbol{\pi}$ | Model parameter vector | mixed |
| $\mathcal{L}(\boldsymbol{\pi}|\boldsymbol{\hat\xi})$ | Likelihood of parameters given the data | dimensionless |
| $\mathbf{C}_{\mathrm{model}}$ | Fiducial theoretical covariance matrix | data-vector units squared |
| $\boldsymbol{\hat\Psi}$ | Estimated precision (inverse covariance) matrix | inverse covariance units |
| $f_{\mathrm{sky}}$ | Survey sky fraction | dimensionless |
| $N_{\mathrm{pair}}^{ab}[\theta_{-},\theta_{+}]$ | Exact galaxy pair count in angular bin $[\theta_{-},\theta_{+}]$ | dimensionless |
| $w(\theta)$ | Galaxy clustering angular 2-point correlation function | dimensionless |
| $\xi_+(\theta)$ | Cosmic shear 2-point correlation function | dimensionless |
| $\hat\gamma_t[\theta_1,\theta_2]$ | Estimated tangential shear in angular bin $[\theta_1,\theta_2]$ | dimensionless |
| $\sigma_{\epsilon,\mathrm{eff}}$ | Effective shape-noise dispersion per component | dimensionless |
| $R_j$ | Metacalibration shear response for source galaxy $j$ | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Target dataset for the 3x2pt and 2x2pt covariance validation.[^raw]
- **FLASK** (`entities/flask`, candidate) — Lognormal simulation suite (~200 realizations, plus 100 shape-noise-free realizations) used to test masking, $f_{\mathrm{sky}}$, and non-Gaussian likelihood effects.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Shape calibration formalism incorporated into the effective shape-noise derivation for galaxy-galaxy lensing.[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Referenced as part of the companion DES-Y3 photometric redshift validation pipeline.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent photometric galaxy survey.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary survey dataset analyzed in this work.[^raw]
- [DES Year 1](../entities/des-y1.md) — Earlier DES release compared for covariance binning and pipeline validation.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced as a current galaxy survey.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Referenced among current spectroscopic surveys.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Referenced as a current photometric lensing survey.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Referenced for weak lensing and matching masking findings on mixed covariance terms.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Referenced as a future spectroscopic survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Referenced as a future imaging survey.[^raw]
- [Euclid Mission](../entities/euclid.md) — Referenced as a future space-based survey.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Referenced as a future space-based survey.[^raw]
- [Planck Collaboration](../entities/planck.md) — Referenced for CMB constraints.[^raw]

## Concepts Covered
- [Covariance Estimation](../concepts/covariance-estimation.md) — Core topic: theoretical halo-model covariance, finite-bin width, $f_{\mathrm{sky}}$ masking, PME, and cosmology dependence.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Linearized Gaussian likelihood, prior volume effects, and importance sampling of MCMC posteriors.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Spin-2 shear 2-point correlation functions $\xi_+(\theta)$ and shape-noise covariance terms.[^raw]
- [Halo Model](../concepts/halo-model.md) — Basis for the fiducial theoretical covariance matrix (Gaussian, trispectrum, and super-sample covariance).[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Included in the fiducial galaxy clustering covariance model.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Companion DES-Y3 redshift calibration context.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Referenced in the introduction among standard cosmological probes.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — $(S_8, \Omega_m)$ posterior contours tested under extreme covariance cosmology shifts.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameter $w$ whose maximum-posterior scatter increases by $\approx 5\%$ due to covariance cosmology uncertainty.[^raw]

## Limitations & Caveats
- The linearized Gaussian likelihood framework assumes the model $\boldsymbol{\xi}[\boldsymbol{\pi}]$ is linear in parameters $\boldsymbol{\pi}$, so non-linear parameter-volume effects are only probed at leading order.[^raw]
- Standard analytic methods beyond the $f_{\mathrm{sky}}$ approximation (e.g., Efstathiou 2004) are strictly derived for scalar fields and break down for spin-2 cosmic shear covariance terms on large scales, necessitating an approximate pair-count re-scaling ansatz.[^raw]
- Re-running an analysis with the covariance updated to the best-fit parameters does not remove the additional $3\text{--}5\%$ scatter in maximum posterior parameters caused by ignorance of the true cosmology.[^raw]

## Key Figures
- `3x2pt_chiSq_ML_fitting.pdf` — Impact of covariance and likelihood approximations on 3x2pt maximum posterior $\chi^2$.[^raw]
- `2x2pt_chiSq_ML_fitting.pdf` — Impact of covariance and likelihood approximations on 2x2pt maximum posterior $\chi^2$.[^raw]
- `extreme_cosmo_sigma8.pdf` — $(S_8, \Omega_m)$ posterior contours for a noisy DES-Y3 3x2pt realization using the fiducial covariance and covariances shifted by $\sigma_8 = \sigma_8^{\mathrm{fiducial}} \pm 2\sigma_{\sigma_8}$ via importance sampling.[^raw]
- `masking_and_fsky.pdf` — Comparison of exact pair-count ratios to $f_{\mathrm{sky}}$ approximations for cosmic variance and mixed covariance terms.[^raw]
- `chiSq_beyond_fsky.pdf` — Comparison of 2x2pt $\chi^2$ values from `FLASK` mocks against 1st-order PME and the analytic masking ansatz.[^raw]
- `chiSq_histograms_nG_likelihood.pdf` — Distribution of $\chi^2$ values testing non-Gaussian likelihood deviations.[^raw]
- `ML_sigma_8.pdf` — Impact of covariance assumptions on maximum-likelihood $\sigma_8$ estimates.[^raw]
- `3_diagonal_wtheta.pdf` — Diagonal covariance comparison for galaxy clustering $w(\theta)$.[^raw]
- `3_diagonal_xiplus.pdf` — Diagonal covariance comparison for cosmic shear $\xi_+(\theta)$.[^raw]
- `cosmofcov_1.pdf` — Impact of evaluating the covariance matrix at different cosmologies.[^raw]
- `jackknife_ratios.pdf` — Comparison of jackknife covariance estimates and analytic models.[^raw]
- `jackknife_ratios_gg_lensing.pdf` — Jackknife covariance comparison for galaxy-galaxy lensing including metacalibration effective shape noise.[^raw]
- `chi2Simple.png` — Simple $\chi^2$ test corroborating results from the linearized likelihood framework.[^raw]
- `correlation_masked_label.png` — Correlation matrix structure under the DES-Y3 survey mask.[^raw]
- `flaskvalidation.PNG` — Validation of the `FLASK` lognormal simulation suite.[^raw]

[^raw]: Friedrich, O. (2021). "Dark Energy Survey year 3 results: covariance modelling and its impact on parameter estimation and quality of fit." 2021MNRAS.508.3125F.
