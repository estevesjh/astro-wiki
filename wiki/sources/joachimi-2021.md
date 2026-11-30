---
type: Source
title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
description: "Presents the hybrid modelling, Fourier-space band-power estimators, mock-validated covariance, calibration propagation, and Bayesian inference methodology for the joint KiDS-1000 weak lensing and BOSS+2dFLenS galaxy clustering analysis."
tags: ["cosmology", "cosmic-shear", "galaxy-clustering"]
aliases: ["2021A&A...646A.129J", "2007.01844"]
bibcode: "2021A&A...646A.129J"
arxiv: "2007.01844"
doi: "10.1051/0004-6361/202038831"
year: 2021
first_author: "Joachimi, B."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...646A.129J"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...646A.129J"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi"
    last_modified: "2021-01-01T00:00:00Z"
---

# Joachimi (2021): KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis

## Summary
This paper establishes the modelling, covariance, calibration propagation, and likelihood inference methodology for the joint cosmological analysis of weak gravitational lensing from the fourth data release of the ESO Kilo-Degree Survey (KiDS-1000, covering $1006\,{\rm deg}^2$ of raw area) and spectroscopic galaxy clustering from the Baryon Oscillation Spectroscopic Survey (BOSS) and the 2-degree Field Lensing Survey (2dFLenS).[^raw] The joint analysis combines KiDS-1000 cosmic shear, galaxy-galaxy lensing (GGL) in the overlapping BOSS and 2dFLenS footprints, and the full-area BOSS clustering wedges from Sánchez et al. (2017).[^raw]

To model non-linear scales consistently across probes, the authors adopt a hybrid strategy combining Galilean-invariant renormalised perturbation theory (gRPT) for mildly non-linear clustering ($k \lesssim 0.25\,h\,{\rm Mpc}^{-1}$) with the \textsc{HMCode} halo model for non-linear weak lensing scales and AGN baryonic feedback.[^raw] Weak lensing signals are measured using correlation-function-derived band powers over $\ell \in [100, 1500]$ that are insensitive to survey geometry, do not require noise-power subtraction, and incorporate mode mixing in both signal and covariance.[^raw]

The methodology is validated using a dedicated suite of more than $20\,000$ mocks to test analytic covariances, assess variable survey depth effects, and verify Gaussian likelihood and $\chi^2$ goodness-of-fit sampling distributions.[^raw] The authors also map prior-volume effects in the high-dimensional parameter space, introduce a wide top-hat prior directly on $S_8$, and propose a multivariate highest posterior density credible interval (PJ-HPD) guaranteed to encompass the maximum a posteriori (MAP) estimate.[^raw]

## Key Claims & Measurements
- **Expected $S_8$ precision gains:** Relative to previous KiDS analyses, $S_8$ constraints are forecast to tighten by $20\,\%$ for cosmic shear alone (compared to KV450) and by $29\,\%$ for the joint clustering and weak lensing analysis (compared to KiDS+BOSS).[^raw]
- **Systematic bias budget:** Known systematic effects in weak lensing modelling and inference are shown to bias $S_8$ by no more than $0.1\sigma$, matching the numerical accuracy limit of the sampled posteriors.[^raw]
- **KiDS-1000 footprint and mocks:** The KiDS-1000 dataset covers a raw area of $1006\,{\rm deg}^2$ (out of the final $1350\,{\rm deg}^2$ KiDS area), and the covariance and likelihood validation uses more than $20\,000$ mock realizations.[^raw]
- **Perturbative and halo-model accuracy:** The gRPT one-loop perturbative model is accurate to $2\,\%$ or better out to $k = 0.25\,h\,{\rm Mpc}^{-1}$, while \textsc{HMCode} recovers N-body results at the few per-cent level out to $k = 10\,h\,{\rm Mpc}^{-1}$.[^raw]
- **Variable depth impact:** Spatial variations in survey depth bias two-point weak lensing statistics at the few per-cent level, which is negligible for KiDS-1000 but relevant for future surveys.[^raw]
- **Marginal vs. MAP $S_8$ shifts:** Reporting the marginal mean or mode of the $S_8$ posterior can shift point estimates towards lower values by more than $1\sigma$ for some probe combinations due to non-linear degeneracies and prior-volume effects, motivating the PJ-HPD interval anchored on the MAP estimate.[^raw]
- **Cosmological context values cited:** The paper cites \textit{Planck} 2018 ($S_8 = 0.83 \pm 0.02$), KV450 ($S_8 = 0.74 \pm 0.04$), DES Y1 ($S_8 = 0.79^{+0.02}_{-0.03}$), and HSC ($S_8 = 0.78 \pm 0.03$), noting $\sim 3\sigma$ tension between combined DES+KiDS and \textit{Planck}.[^raw]

## Key Equations & Formalism
- **Structure growth parameter ($S_8$):**
  $$S_8 = \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{1/2}$$
  where $\sigma_8$ is the standard deviation of linear matter density fluctuations in spheres of radius $8\,h^{-1}\,{\rm Mpc}$ and $\Omega_{\rm m}$ is the total matter density parameter.[^raw]
- **Hubble constant convention:**
  $$H_0 = 100\,h\,{\rm km\,s^{-1}\,Mpc^{-1}}$$
  where $h$ is the dimensionless Hubble parameter.[^raw]
- **One-parameter baryonic feedback relation in \textsc{HMCode}:**
  $$\eta_0 = 0.98 - 0.12\,A_{\rm bary}$$
  where $\eta_0$ is the halo bloating parameter and $A_{\rm bary}$ is the free amplitude of the halo mass-concentration relation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Structure growth amplitude parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{1/2}$ | dimensionless |
| $\sigma_8$ | RMS matter density fluctuation in $8\,h^{-1}\,{\rm Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter (dark + baryonic) | dimensionless |
| $H_0$ | Hubble constant, $100\,h\,{\rm km\,s^{-1}\,Mpc^{-1}}$ | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $k$ | Comoving wavenumber | $h\,{\rm Mpc}^{-1}$ |
| $z$ | Redshift | dimensionless |
| $\ell$ | Angular multipole | dimensionless |
| $\sum m_\nu$ | Sum of standard-model neutrino masses (fixed at $0.06\,{\rm eV}$) | $\mathrm{eV}$ |
| $A_{\rm bary}$ | Halo mass-concentration amplitude for AGN baryonic feedback | dimensionless |
| $\eta_0$ | Halo bloating parameter in \textsc{HMCode} | dimensionless |
| $P_{\rm m, lin}(k, z)$ | Linear matter power spectrum | $(h^{-1}\,{\rm Mpc})^3$ |
| $P_{\rm m, nl}$ | Non-linear matter power spectrum (\textsc{HMCode}) | $(h^{-1}\,{\rm Mpc})^3$ |
| $P_{\rm gm}$ | Galaxy-matter cross-power spectrum | $(h^{-1}\,{\rm Mpc})^3$ |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — KiDS-1000 (DR4) weak gravitational lensing shear and photometric redshift catalogues over $1006\,{\rm deg}^2$ raw area.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy clustering wedges over the full survey area and GGL lens sample in the north.[^raw]
- [2dFLenS](../entities/2dflens.md) — Spectroscopic GGL lens sample overlapping KiDS in the south.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute linear matter power spectra $P_{\rm m, lin}(k, z)$ with $\sum m_\nu = 0.06\,{\rm eV}$.[^raw]
- [HMCode](../entities/hmcode.md) — Non-perturbative halo-model prescription inside \textsc{Camb} for $P_{\rm m, nl}$ and baryonic feedback.[^raw]
- **CosmicEmu** (`entities/cosmicemu`, candidate) — Emulated dark-matter-only power spectrum used as a benchmark at $z = 0.38$.[^raw]
- [Halofit](../entities/halofit.md) — Dark-matter-only non-linear power spectrum fit formula compared against \textsc{HMCode} and CosmicEmu.[^raw]
- [TreeCorr](../entities/treecorr.md) — Correlation function measurement code acknowledged for weak lensing two-point measurements.[^raw]

## Entities Mentioned
- [KiDS](../entities/kids.md) — Primary weak lensing survey (KiDS-1000 / DR4 and earlier KV450).[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy clustering survey.[^raw]
- [2dFLenS](../entities/2dflens.md) — Southern spectroscopic lensing overlap survey.[^raw]
- [Planck](../entities/planck.md) — CMB experiment providing reference $S_8 = 0.83 \pm 0.02$ and neutrino-mass baseline.[^raw]
- [DES](../entities/des.md) — Concurrent weak lensing survey (DES Y1 cited for $S_8$ comparison and joint-probe methods).[^raw]
- [HSC](../entities/hsc.md) — Concurrent weak lensing survey cited for $S_8 = 0.78 \pm 0.03$.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code for linear power spectra.[^raw]
- [Euclid](../entities/euclid.md) — Forthcoming space weak lensing mission (also **EuclidEmulator**, `entities/euclidemulator`, candidate).[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Forthcoming wide-field weak lensing survey.[^raw]
- [DESI](../entities/desi.md) — Forthcoming spectroscopic survey.[^raw]
- [4MOST](../entities/4most.md) — Forthcoming spectroscopic survey.[^raw]
- **PFS** (`entities/pfs`, candidate) — Subaru Prime Focus Spectrograph forthcoming survey.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing band powers derived from angular correlation functions over $\ell \in [100, 1500]$.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Cross-correlations between BOSS/2dFLenS foreground lens positions and KiDS-1000 background shear.[^raw]
- **Galaxy Clustering** (`concepts/galaxy-clustering`, candidate) — Full redshift-space clustering wedges modelled with gRPT.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Persistent discrepancy in $S_8$ between low-redshift large-scale structure probes and \textit{Planck} CMB.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback modelled in \textsc{HMCode} via $A_{\rm bary}$ and $\eta_0 = 0.98 - 0.12\,A_{\rm bary}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — \textsc{HMCode} non-perturbative prescription for non-linear matter power spectra.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Dominant astrophysical modelling uncertainty in weak lensing.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift distribution selection and calibration uncertainty propagation.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Anisotropic clustering in BOSS wedges.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytic covariance validation against $> 20\,000$ mocks, including survey geometry, variable depth, and mixed noise-sample variance.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Prior-volume mapping, $\chi^2$ goodness-of-fit effective degrees of freedom, MAP estimation, and PJ-HPD credible intervals.[^raw]

## Limitations & Caveats
- **Intrinsic alignment uncertainty:** No conclusive validation data exist for intrinsic alignment models in typical weak lensing galaxy samples, making IA the main source of modelling uncertainty.[^raw]
- **Non-linear power spectrum accuracy:** Different non-linear recipes and emulators disagree at the few per-cent level on highly non-linear scales, and emulators such as CosmicEmu ($z \le 2$) and EuclidEmulator lack baryonic feedback.[^raw]
- **Variable survey depth:** Spatial depth variations bias two-point weak lensing statistics at the few per-cent level; while negligible for KiDS-1000, this will challenge homogeneous-sample assumptions in future surveys.[^raw]
- **Mixed noise-sample variance:** Residual differences between analytic and mock-based covariances are primarily driven by the mixed noise-sample variance contribution.[^raw]
- **Prior-volume and marginalization effects:** Marginal $S_8$ posteriors are sensitive to non-linear degeneracies and prior volume, so point estimates from marginal posteriors can appear systematically low without indicating inference bias.[^raw]
- **Blinded development:** All methodology investigations in this paper were performed while the real KiDS-1000 shear catalogues were still blinded.[^raw]

## Key Figures
- `3dps.png` — Comparison of 3D matter and galaxy-matter power spectra at $z = 0.38$ across linear theory, gRPT, \textsc{HMCode} (with AGN feedback prior band), \citet{takahashi12} Halofit, and CosmicEmu.[^raw]
- `Survey_footprint_2_astro.pdf` — Survey footprint geometry.[^raw]
- `KiDS_varDepth.pdf` — Spatial variation of KiDS-1000 survey depth.[^raw]
- `bandpower_filters.png` — Band-power filter functions in Fourier space.[^raw]
- `bandpower_filters_real.png` — Band-power filter functions in configuration space.[^raw]
- `bandpower_signal.png` — Band-power signal predictions.[^raw]
- `corrComp_paper_aPneE+aPeeE.pdf` — Comparison of correlation/band-power components.[^raw]
- `chiSq_npar_cs.pdf` — Effective number of parameters and $\chi^2$ distribution for cosmic shear.[^raw]
- `chiSq_npar_wl.pdf` — Effective number of parameters and $\chi^2$ distribution for weak lensing.[^raw]
- `chiSq_goodness_sabotaged5.pdf` — Goodness-of-fit $\chi^2$ validation test.[^raw]
- `HPD_CI_EE_nE_samples.pdf` — Highest posterior density (PJ-HPD) credible interval samples.[^raw]
- `S8_interval_allChains.pdf` — Comparison of $S_8$ intervals across chains and estimators.[^raw]
- `corner_main.pdf` — Posterior corner plot for the main analysis setup.[^raw]
- `corner_paper_OmS8_forecast_CS.pdf` — Forecasted $\Omega_{\rm m}$–$S_8$ contours for cosmic shear.[^raw]
- `corner_paper_OmS8_forecast_3x2pt.pdf` — Forecasted $\Omega_{\rm m}$–$S_8$ contours for the joint 3x2pt analysis.[^raw]

[^raw]: Joachimi, B. (2021). "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis." 2021A&A...646A.129J.
