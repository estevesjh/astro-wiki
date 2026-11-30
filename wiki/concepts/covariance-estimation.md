---
type: Concept
title: "Covariance Estimation"
description: "Statistical and physical modeling of data-vector uncertainties, cross-probe correlations, and parameter-forecast matrices across cosmological surveys."
tags: ["method", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:26:11Z }
sources:
  - id: "brout-2022"
    resource: "../sources/brout-2022.md"
    title: "The Pantheon+ Analysis: Cosmological Constraints"
    author: "human:brout-dillon"
    last_modified: 2022-01-01T00:00:00Z
  - id: "cunha-2009b"
    resource: "../sources/cunha-2009b.md"
    title: "Constraining dark energy with clusters: Complementarity with other probes"
    author: "human:cunha-carlos"
    last_modified: 2009-01-01T00:00:00Z
  - id: "de-santi-2023"
    resource: "../sources/de-santi-2023.md"
    title: "Robust Field-level Likelihood-free Inference with Galaxies"
    author: "human:de-santi-natali-s-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "fang-2020b"
    resource: "../sources/fang-2020b.md"
    title: "2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing"
    author: "human:fang-xiao"
    last_modified: 2020-01-01T00:00:00Z
  - id: "farahi-2018"
    resource: "../sources/farahi-2018.md"
    title: "Localized massive halo properties in Bahamas and Macsis simulations: scalings, log-normality, and covariance"
    author: "human:arya-farahi"
    last_modified: 2018-01-01T00:00:00Z
  - id: "friedrich-2021"
    resource: "../sources/friedrich-2021.md"
    title: "Dark Energy Survey year 3 results: covariance modelling and its impact on parameter estimation and quality of fit"
    author: "human:friedrich-o"
    last_modified: 2021-01-01T00:00:00Z
  - id: "fumagalli-2021"
    resource: "../sources/fumagalli-2021.md"
    title: "Euclid : Effects of sample covariance on the number counts of galaxy clusters"
    author: "human:fumagalli-a"
    last_modified: 2021-01-01T00:00:00Z
  - id: "gruen-2015"
    resource: "../sources/gruen-2015.md"
    title: "Cosmic variance of the galaxy cluster weak lensing signal"
    author: "human:gruen-d"
    last_modified: 2015-01-01T00:00:00Z
  - id: "jamieson-2023"
    resource: "../sources/jamieson-2023.md"
    title: "Field-level Neural Network Emulator for Cosmological N-body Simulations"
    author: "human:jamieson-drew"
    last_modified: 2023-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
  - id: "krause-2017"
    resource: "../sources/krause-2017.md"
    title: "cosmolike - cosmological likelihood analyses for photometric galaxy surveys"
    author: "human:krause-elisabeth"
    last_modified: 2017-01-01T00:00:00Z
  - id: "lacasa-2016"
    resource: "../sources/lacasa-2016.md"
    title: "Combining cluster number counts and galaxy clustering"
    author: "human:lacasa-fabien"
    last_modified: 2016-01-01T00:00:00Z
  - id: "more-2023"
    resource: "../sources/more-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Measurements of clustering of SDSS-BOSS galaxies, galaxy-galaxy lensing, and cosmic shear"
    author: "human:more-surhud"
    last_modified: 2023-01-01T00:00:00Z
  - id: "popovic-2026"
    resource: "../sources/popovic-2026.md"
    title: "The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration"
    author: "human:popovic-b"
    last_modified: 2026-01-01T00:00:00Z
  - id: "salcedo-2022"
    resource: "../sources/salcedo-2022.md"
    title: "Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey"
    author: "human:salcedo-andres-n"
    last_modified: 2022-01-01T00:00:00Z
  - id: "von-wietersheim-kramsta-2025"
    resource: "../sources/von-wietersheim-kramsta-2025.md"
    title: "KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear"
    author: "human:von-wietersheim-kramsta-maximilian"
    last_modified: 2025-01-01T00:00:00Z
  - id: "wu-2019"
    resource: "../sources/wu-2019.md"
    title: "Covariance matrices for galaxy cluster weak lensing: from virial regime to uncorrelated large-scale structure"
    author: "human:wu-hao-yi"
    last_modified: 2019-01-01T00:00:00Z
---

# Covariance Estimation

## Definition

Covariance estimation quantifies the variance and cross-correlations of cosmological observables—including two-point correlation functions, angular power spectra, galaxy cluster number counts, stacked weak-lensing profiles, and Type Ia supernova (SN Ia) light curves—for likelihood inference, goodness-of-fit testing, and survey forecasting.[^cunha-2009b][^krause-2017][^friedrich-2021][^brout-2022] Depending on the probe and scale regime, covariance models combine statistical noise (shape noise or Poisson shot noise), Gaussian cosmic variance, non-Gaussian mode coupling and super-sample covariance (SSC), intrinsic halo-profile scatter, and systematic calibration uncertainties.[^gruen-2015][^lacasa-2016][^friedrich-2021][^popovic-2026] When analytic covariance evaluation or Gaussian likelihood assumptions break down, surveys also employ mock-catalog ensembles or simulation-based inference (SBI).[^more-2023][^de-santi-2023][^von-wietersheim-kramsta-2025]

## Mathematical Formulation

Across multi-probe large-scale structure and cluster analyses, the covariance structure depends on the observable space and physical error sources:

- **Real-space two-point correlations via double Bessel transforms:** Analytical covariances for real-space two-point correlation functions require transforming Fourier-space covariances through integrals containing products of two spherical Bessel or Bessel functions ("double Bessel integrals").[^fang-2020b] Direct quadrature evaluation of these oscillatory integrals scales as $\mathcal{O}(N_r^2 N_k^2)$ for non-Gaussian covariances, whereas `2D-FFTLog` reduces computational cost and improves numerical stability at large angular separations.[^fang-2020b]
- **Analytical halo-model multi-probe covariance:** In combined $3\times 2\mathrm{pt}$ analyses of galaxy clustering, [Cosmic Shear](../concepts/cosmic-shear.md), and galaxy–galaxy lensing, the [Halo Model](../concepts/halo-model.md) covariance decomposes into a dominant Gaussian component, non-Gaussian trispectrum terms from connected higher-order moments of the density field, and super-sample covariance (SSC) terms.[^krause-2017][^friedrich-2021]
- **Joint cluster counts and galaxy power spectra:** For galaxy cluster number counts $N_{\rm cl}(i_M, i_z)$ and galaxy angular power spectra $C_\ell^{\rm gal}(i_z, j_z)$, a unified full-sky halo-model framework captures both their auto-covariances and cross-covariances, accounting for non-Gaussian mode coupling and shared halos on small scales.[^lacasa-2016]
- **Cluster number-count variance:** The statistical error budget of cluster counts splits into Poisson shot noise and sample variance driven by large-scale density fluctuations.[^cunha-2009b][^fumagalli-2021]
- **Cluster weak-lensing profile covariance:** For cluster convergence, tangential shear ($\gamma_t$), and [Weak Lensing ΔΣ](../concepts/weak-lensing-deltasigma.md) profiles, the total covariance combines observational shape noise, uncorrelated large-scale structure (LSS) along the line of sight, and intrinsic variations in projected cluster profiles at fixed mass (concentration scatter, halo ellipticity and orientation, and correlated secondary halos).[^gruen-2015][^wu-2019]
- **Multi-property halo conditional covariance:** At the halo-population level, hydrodynamical simulations characterize the conditional probability distribution $p(M_{\mathrm{star}}, M_{\mathrm{gas}} \mid M_{\mathrm{halo}}, z)$ to quantify intrinsic property covariances at fixed halo mass and redshift.[^farahi-2018]
- **Fisher matrix forecasting:** Survey complementarity and parameter constraints are forecast using Fisher matrices constructed from probe covariances and theoretical derivatives—for example, combining cluster number-count covariances (sample covariance plus shot noise) with the Jenkins [Halo Mass Function](../concepts/halo-mass-function.md), [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md), SNe Ia, weak lensing, and [Planck](../entities/planck.md) CMB priors.[^cunha-2009b]

## How It Works

1. **Analytical halo-model construction:** Theoretical covariances compute Gaussian mode-by-mode variance alongside connected four-point (trispectrum) and super-sample covariance contributions using a [Halo Model](../concepts/halo-model.md), propagating calibration uncertainties and cross-correlations across probes.[^krause-2017][^friedrich-2021][^joachimi-2021] Tools such as **CosmoLike** (`entities/cosmolike`, candidate) and `2D-FFTLog` compute these analytical non-Gaussian covariances and transform Fourier-space expressions into configuration-space two-point statistics.[^krause-2017][^fang-2020b]
2. **Cluster-regime decomposition:** For stacked cluster weak lensing, semi-analytical templates for intrinsic profile scatter (concentration, ellipticity/orientation, correlated halos) are calibrated against simulations and summed with shape noise and uncorrelated LSS variance across scales from the virial regime to linear LSS.[^gruen-2015][^wu-2019] For cluster counts, analytical sample-variance models (such as Hu & Kravtsov 2003) are validated against ensembles of simulated past-light cones.[^fumagalli-2021]
3. **Mock-catalog and empirical covariance estimation:** Surveys construct ensembles of simulated light cones or mock catalogs—for instance, 1000 **PINOCCHIO** (`entities/pinocchio`, candidate) light cones for [Euclid](../entities/euclid.md) cluster counts or [HSC-Y3](../entities/hsc-y3.md) mock catalogs for $3\times 2\mathrm{pt}$ statistics—to validate analytical covariances or derive empirical covariance matrices.[^fumagalli-2021][^more-2023]
4. **Calibration-aware and unbinned covariances:** In Type Ia supernova cosmology, unbinned covariance matrices incorporate photometric cross-calibration and systematic uncertainties across individual light curves rather than compressed redshift bins.[^brout-2022][^popovic-2026]
5. **Likelihood-free alternatives:** Simulation-based inference (SBI) bypasses explicit analytic data-vector covariances by forward-modeling observables—such as curved-sky log-normal matter fields for pseudo-$C_\ell$ shear spectra or galaxy phase-space graphs—directly from cosmological parameters.[^de-santi-2023][^jamieson-2023][^von-wietersheim-kramsta-2025]

## Key Points

- Ignoring non-Gaussian trispectrum, super-sample covariance, and cross-probe correlations underestimates multi-probe uncertainties compared to full analytical halo-model covariances.[^lacasa-2016][^krause-2017][^friedrich-2021]
- In next-generation optical imaging surveys ([Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), and [WFIRST](../entities/wfirst.md)), higher source galaxy number densities shift the dominant uncertainty in stacked cluster weak lensing from shape noise to density fluctuations and intrinsic profile variations.[^gruen-2015][^wu-2019]
- Cluster number counts and galaxy angular power spectra are correlated because both trace the same non-linear density field and galaxies inhabit the same dark matter halos counted as clusters, making their cross-covariance significant on small scales.[^lacasa-2016]
- Transforming Fourier-space non-Gaussian covariances into real space via `2D-FFTLog` avoids the $\mathcal{O}(N_r^2 N_k^2)$ scaling and oscillatory instability of direct quadrature.[^fang-2020b]
- Properly weighting photometric calibration uncertainties in supernova covariance matrices directly impacts constraints on [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) evolution.[^brout-2022][^popovic-2026]

## Measurement & Model Evolution

- **2026:** The `DES-Dovekie` reanalysis of the 5-year [Dark Energy Survey (DES)](../entities/des.md) supernova sample corrects underweighted photometric calibration uncertainties in the SN Ia covariance and error model.[^popovic-2026]
- **2025:** `KiDS-SBI` performs simulation-based inference on **KiDS-1000** (`entities/kids-1000`, candidate) cosmic shear pseudo-$C_\ell$ spectra ($773.3\ \mathrm{deg}^2$, five tomographic bins) using curved-sky log-normal forward models and `Levin`'s non-Limber projection method, avoiding fixed Gaussian-likelihood covariance matrices.[^von-wietersheim-kramsta-2025]
- **2023:** [HSC-Y3](../entities/hsc-y3.md) generates dedicated mock catalogs and covariance matrices for joint [SDSS](../entities/sdss.md)–[BOSS](../entities/boss.md) galaxy clustering, galaxy–galaxy lensing, and cosmic shear measurements.[^more-2023] Concurrently, field-level neural emulators and graph neural networks on **CAMELS** (`entities/camels`, candidate) demonstrate likelihood-free inference that bypasses compressed two-point summary covariances.[^de-santi-2023][^jamieson-2023]
- **2022:** The Pantheon+ compilation of 1701 SN Ia light curves ($0.001 \le z \le 2.26$) introduces an unbinned covariance matrix (*superseding* the earlier binned 1048-SN Pantheon covariance) to jointly constrain expansion history and $H_0$.[^brout-2022] For [DES](../entities/des.md) galaxy–galaxy lensing and projected clustering ($0.3\text{--}30.0\,h^{-1}\,\mathrm{Mpc}$), Gaussian process emulators trained on 40 AbacusCosmos $w\mathrm{CDM}$ simulations enable non-linear scale forecasts.[^salcedo-2022]
- **2021:** [DES Year 3](../entities/des-y3.md) validates its fiducial analytical halo-model $3\times 2\mathrm{pt}$ covariance—combining Gaussian, non-Gaussian trispectrum, and super-sample covariance terms—and its impact on parameter inference and goodness of fit.[^friedrich-2021] **KiDS-1000** (`entities/kids-1000`, candidate), [BOSS](../entities/boss.md), and **2dFLenS** (`entities/2dflens`, candidate) establish joint $3\times 2\mathrm{pt}$ covariance and calibration propagation methodology.[^joachimi-2021] For [Euclid](../entities/euclid.md) ($\sim 15\,000\ \mathrm{deg}^2$, $z \le 2$, $\sim 10^5$ clusters), 1000 **PINOCCHIO** (`entities/pinocchio`, candidate) light cones validate the Hu & Kravtsov (2003) analytical cluster-count sample-variance model.[^fumagalli-2021]
- **2020:** `2D-FFTLog` replaces traditional $\mathcal{O}(N_r^2 N_k^2)$ direct quadrature for real-space two-point covariance integrals (*superseding* direct quadrature methods that suffer numerical instability at large separations).[^fang-2020b]
- **2019:** Cluster weak-lensing covariance matrices for $\gamma_t$ and $\Delta\Sigma$ are derived continuously from the small-scale virial regime to uncorrelated large-scale structure for Stage IV surveys ([Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), [WFIRST](../entities/wfirst.md)).[^wu-2019]
- **2018:** Hydrodynamical [BAHAMAS](../entities/bahamas.md) and **MACSIS** (`entities/macsis`, candidate) simulations quantify conditional multi-property covariances $p(M_{\mathrm{star}}, M_{\mathrm{gas}} \mid M_{\mathrm{halo}}, z)$ in galaxy groups and clusters.[^farahi-2018]
- **2017:** **CosmoLike** (`entities/cosmolike`, candidate) computes analytical non-Gaussian covariances with connected higher-order moments and full cross-correlations across six photometric probes for [Rubin Observatory / LSST](../entities/rubin-lsst.md) (*superseding* earlier Gaussian-only multi-probe forecasts).[^krause-2017]
- **2016:** A unified full-sky halo-model framework derives auto-covariances and cross-covariances between cluster counts $N_{\rm cl}(i_M, i_z)$ and galaxy angular power spectra $C_\ell^{\rm gal}(i_z, j_z)$.[^lacasa-2016]
- **2015:** Semi-analytical mass-dependent covariances for cluster weak-lensing convergence profiles incorporate intrinsic scatter in halo concentration, ellipticity/orientation, and correlated secondary halos (*superseding* earlier treatments that included only shape noise and uncorrelated LSS).[^gruen-2015]
- **2009:** Fisher matrix forecasts using the Jenkins [Halo Mass Function](../concepts/halo-mass-function.md) and cluster number-count covariances (sample covariance plus shot noise) quantify complementarity between a $4000\ \mathrm{deg}^2$ [DES](../entities/des.md)-like optical cluster survey, [BAO](../concepts/baryon-acoustic-oscillations.md), SNe Ia, weak lensing, and [Planck](../entities/planck.md) priors (*superseded by* non-Gaussian multi-probe frameworks in 2017–2021).[^cunha-2009b][^krause-2017][^friedrich-2021]

## Applications

- **Multi-probe $3\times 2\mathrm{pt}$ surveys:** Analytical non-Gaussian covariances and mock-calibrated covariances underpin cosmological likelihoods in [DES Year 3](../entities/des-y3.md), **KiDS-1000** (`entities/kids-1000`, candidate) + [BOSS](../entities/boss.md) + **2dFLenS** (`entities/2dflens`, candidate), [HSC-Y3](../entities/hsc-y3.md), and [Rubin Observatory / LSST](../entities/rubin-lsst.md) forecasts.[^krause-2017][^friedrich-2021][^joachimi-2021][^more-2023]
- **[Cluster Cosmology](../concepts/cluster-cosmology.md) and mass calibration:** Cluster number-count sample-variance models, cluster–galaxy cross-covariances, and virial-to-LSS weak-lensing covariances govern cluster abundance and stacked mass-calibration error budgets for [DES](../entities/des.md), [Euclid](../entities/euclid.md), [Rubin Observatory / LSST](../entities/rubin-lsst.md), and [WFIRST](../entities/wfirst.md).[^cunha-2009b][^gruen-2015][^lacasa-2016][^wu-2019][^fumagalli-2021]
- **Supernova expansion-history inference:** Unbinned and calibration-updated covariance matrices support joint constraints on $\Omega_M$, $H_0$, and evolving dark energy in Pantheon+ and `DES-Dovekie`.[^brout-2022][^popovic-2026]
- **Non-linear small-scale forecasts:** Emulator-based and simulation-based methods extend inference into non-linear scales ($r_p = 0.3\text{--}30.0\,h^{-1}\,\mathrm{Mpc}$) and field-level summaries.[^salcedo-2022][^de-santi-2023][^jamieson-2023]

## Related Concepts

- [Halo Model](../concepts/halo-model.md) — theoretical framework used to compute analytical Gaussian, non-Gaussian trispectrum, and super-sample covariance terms.[^lacasa-2016][^friedrich-2021]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary two-point observable requiring accurate real-space and Fourier-space covariance modeling or SBI.[^fang-2020b][^friedrich-2021][^von-wietersheim-kramsta-2025]
- [Weak Lensing ΔΣ](../concepts/weak-lensing-deltasigma.md) — cluster observable whose covariance combines shape noise, uncorrelated LSS, and intrinsic profile scatter from virial to linear scales.[^gruen-2015][^wu-2019]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — relies on cluster number-count sample-variance vs. shot-noise budgets and cross-covariances with galaxy clustering.[^cunha-2009b][^lacasa-2016][^fumagalli-2021]
- [Halo Mass Function](../concepts/halo-mass-function.md) — supplies the abundance derivatives entering cluster Fisher forecasts and number-count covariance models.[^cunha-2009b][^lacasa-2016]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — linked to intrinsic multi-property halo scatter and conditional property covariances $p(M_{\mathrm{star}}, M_{\mathrm{gas}} \mid M_{\mathrm{halo}}, z)$.[^farahi-2018]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — consumes covariance matrices in Gaussian likelihoods or replaces explicit covariances via simulation-based inference.[^joachimi-2021][^de-santi-2023][^von-wietersheim-kramsta-2025]

## Source History

- `popovic-2026` — Updated SN Ia calibration error modeling (`DES-Dovekie`), fixing underweighted calibration uncertainties in DES-SN5YR.[^popovic-2026]
- `von-wietersheim-kramsta-2025` — Demonstrated SBI on **KiDS-1000** (`entities/kids-1000`, candidate) cosmic shear pseudo-$C_\ell$ spectra using curved-sky log-normal forward models.[^von-wietersheim-kramsta-2025]
- `more-2023` — Produced [HSC-Y3](../entities/hsc-y3.md) mock catalogs and covariance matrices for $3\times 2\mathrm{pt}$ two-point correlation measurements.[^more-2023]
- `de-santi-2023` — Applied graph neural networks for field-level likelihood-free inference on **CAMELS** (`entities/camels`, candidate) galaxy catalogs.[^de-santi-2023]
- `jamieson-2023` — Built a differentiable field-level N-body emulator supporting simulation-based inference beyond compressed summary covariances.[^jamieson-2023]
- `brout-2022` — Introduced the unbinned SN Ia covariance matrix in Pantheon+ for joint expansion-history and $H_0$ constraints.[^brout-2022]
- `salcedo-2022` — Forecasted non-linear [DES](../entities/des.md) galaxy–galaxy lensing and clustering constraints using AbacusCosmos simulations and a Gaussian process emulator.[^salcedo-2022]
- `friedrich-2021` — Presented and validated the [DES Year 3](../entities/des-y3.md) analytical halo-model $3\times 2\mathrm{pt}$ covariance (Gaussian, trispectrum, SSC).[^friedrich-2021]
- `fumagalli-2021` — Quantified shot noise versus sample variance for [Euclid](../entities/euclid.md) cluster counts against 1000 **PINOCCHIO** (`entities/pinocchio`, candidate) light cones.[^fumagalli-2021]
- `joachimi-2021` — Established joint covariance, calibration propagation, and likelihood methodology for **KiDS-1000** (`entities/kids-1000`, candidate) + [BOSS](../entities/boss.md) + **2dFLenS** (`entities/2dflens`, candidate).[^joachimi-2021]
- `fang-2020b` — Introduced `2D-FFTLog` for fast, stable evaluation of double Bessel integrals in real-space two-point covariances.[^fang-2020b]
- `wu-2019` — Derived cluster $\gamma_t$ and $\Delta\Sigma$ weak-lensing covariance matrices from the virial regime to uncorrelated LSS for Stage IV surveys.[^wu-2019]
- `farahi-2018` — Measured conditional multi-property halo covariances in [BAHAMAS](../entities/bahamas.md) and **MACSIS** (`entities/macsis`, candidate) hydrodynamical simulations.[^farahi-2018]
- `krause-2017` — Developed **CosmoLike** (`entities/cosmolike`, candidate) for analytical non-Gaussian multi-probe covariances and simulated likelihood forecasts.[^krause-2017]
- `lacasa-2016` — Formulated the full-sky halo-model auto- and cross-covariance of cluster number counts and galaxy angular power spectra.[^lacasa-2016]
- `gruen-2015` — Introduced semi-analytical cluster lensing covariances accounting for intrinsic scatter in concentration, ellipticity/orientation, and correlated halos.[^gruen-2015]
- `cunha-2009b` — Performed multi-probe Fisher forecasts combining optical cluster number-count covariances with BAO, SNe Ia, weak lensing, and [Planck](../entities/planck.md) priors.[^cunha-2009b]

[^brout-2022]: The Pantheon+ Analysis: Cosmological Constraints. human:brout-dillon. 2022.
[^cunha-2009b]: Constraining dark energy with clusters: Complementarity with other probes. human:cunha-carlos. 2009.
[^de-santi-2023]: Robust Field-level Likelihood-free Inference with Galaxies. human:de-santi-natali-s-m. 2023.
[^fang-2020b]: 2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing. human:fang-xiao. 2020.
[^farahi-2018]: Localized massive halo properties in Bahamas and Macsis simulations: scalings, log-normality, and covariance. human:arya-farahi. 2018.
[^friedrich-2021]: Dark Energy Survey year 3 results: covariance modelling and its impact on parameter estimation and quality of fit. human:friedrich-o. 2021.
[^fumagalli-2021]: Euclid : Effects of sample covariance on the number counts of galaxy clusters. human:fumagalli-a. 2021.
[^gruen-2015]: Cosmic variance of the galaxy cluster weak lensing signal. human:gruen-d. 2015.
[^jamieson-2023]: Field-level Neural Network Emulator for Cosmological N-body Simulations. human:jamieson-drew. 2023.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
[^krause-2017]: cosmolike - cosmological likelihood analyses for photometric galaxy surveys. human:krause-elisabeth. 2017.
[^lacasa-2016]: Combining cluster number counts and galaxy clustering. human:lacasa-fabien. 2016.
[^more-2023]: Hyper Suprime-Cam Year 3 results: Measurements of clustering of SDSS-BOSS galaxies, galaxy-galaxy lensing, and cosmic shear. human:more-surhud. 2023.
[^popovic-2026]: The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration. human:popovic-b. 2026.
[^salcedo-2022]: Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey. human:salcedo-andres-n. 2022.
[^von-wietersheim-kramsta-2025]: KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear. human:von-wietersheim-kramsta-maximilian. 2025.
[^wu-2019]: Covariance matrices for galaxy cluster weak lensing: from virial regime to uncorrelated large-scale structure. human:wu-hao-yi. 2019.
