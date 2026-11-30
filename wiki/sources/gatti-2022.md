---
type: Source
title: "Dark Energy Survey Year 3 Results: clustering redshifts - calibration of the weak lensing source redshift distributions with redMaGiC and BOSS/eBOSS"
description: "Calibrates the DES Y3 weak lensing source redshift distributions n(z) by cross-correlating source galaxies with redMaGiC and BOSS/eBOSS reference samples using both mean-matching and a fiducial full-shape likelihood framework."
tags: ["weak-lensing", "photometric-redshifts", "clustering-redshifts"]
aliases: ["2022MNRAS.510.1223G", "2012.08569"]
bibcode: "2022MNRAS.510.1223G"
arxiv: "2012.08569"
doi: "10.48550/arXiv.2012.08569"
year: 2022
first_author: "Gatti, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.510.1223G"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.510.1223G"
    title: "Dark Energy Survey Year 3 Results: clustering redshifts - calibration of the weak lensing source redshift distributions with redMaGiC and BOSS/eBOSS"
    author: "human:gatti"
    last_modified: "2022-01-01T00:00:00Z"
---

# Gatti (2022): Dark Energy Survey Year 3 Results: clustering redshifts - calibration of the weak lensing source redshift distributions with redMaGiC and BOSS/eBOSS

## Summary

This paper presents the clustering-based redshift calibration (clustering-$z$, or WZ) of the [DES Year 3](../entities/des-y3.md) weak lensing (WL) source galaxy sample, which comprises more than 100,000,000 galaxy shapes divided into four tomographic bins.[^raw] To constrain the source redshift distributions $n_{\rm u}(z)$, the authors cross-correlate the WL source galaxies with two reference samples: [redMaGiC](../entities/redmagic.md) luminous red galaxies (which span the full 5,000 deg$^2$ DES footprint with high number density and secure photometric redshifts) and a spectroscopic sample from [BOSS / eBOSS](../entities/boss.md) (which covers $\approx 17\%$ of the DES Y3 footprint over a wider redshift range with spectroscopic precision).[^raw]

Two distinct methodologies are developed and applied to combine clustering information with photometric redshift posteriors from **SOMPZ** (`entities/sompz`, candidate): a "mean-matching" method (similar to [DES Year 1](../entities/des-y1.md)) that constrains the mean redshift $\langle z \rangle_{\rm wz}$ within a redshift window, and a new fiducial "full-shape" method that assigns a clustering-$z$ likelihood $p[D \mid n(z)]$ to candidate $n(z)$ realizations so that samples can be drawn from the joint SOMPZ and clustering-$z$ posterior.[^raw] Compared to DES Y1, the modelling is upgraded to account for the redshift evolution of the reference galaxy-matter bias $b_{\rm r}(z)$, the dark-matter clustering $w_{\rm DM}(z)$, lensing magnification, and flexible systematic functions marginalized analytically over nuisance parameters.[^raw]

## Key Claims & Measurements

- **DES Y3 Weak Lensing Sample:** The WL source catalog contains more than 100,000,000 galaxy shapes split into four tomographic bins across the 5,000 deg$^2$ DES footprint.[^raw]
- **Reference Sample Footprint & Complementarity:** [redMaGiC](../entities/redmagic.md) galaxies cover the full DES Y3 footprint with higher number density than [BOSS / eBOSS](../entities/boss.md) (whereas DES Y1 used 650,000 `redMaGiC` galaxies alone), while BOSS/eBOSS covers $\approx 17\%$ of the DES Y3 footprint and extends to a wider redshift range with spectroscopic redshifts.[^raw]
- **Mean-Matching Precision in Simulations:** The mean-matching clustering-$z$ method recovers the mean redshift $\langle z \rangle$ of tomographic bins in simulations to an RMS precision of $\sim 0.014$.[^raw]
- **Full-Shape Method Improvement:** Posing clustering-$z$ as a full-shape likelihood combined with SOMPZ vastly improves the accuracy of the $n(z)$ shape derived from photometric data compared to mean-matching alone.[^raw]
- **Cosmological Parameter Sensitivity:** Holding cosmology fixed at [Planck Collaboration](../entities/planck.md) (2018) values when computing $w_{\rm DM}(z_i)$ and repeating the analysis with $\Omega_{\rm m} = 0.4$ and $\sigma_8 = 0.7$ yields negligible impact on the inferred redshift calibration.[^raw]
- **Reference Binning & Weighting:** The reference sample auto-correlation is measured in thin redshift bins of width $\delta z = 0.02$, and angular correlation functions are compressed into a scalar using a weighting $W(\theta) \propto \theta^{-\gamma}$ with $\gamma = 1$ over fixed physical scales.[^raw]
- **Tomographic Width Scaling:** The systematic impact of unknown-sample bias evolution on clustering-$z$ measurements scales as $(\Delta z)^2$, where $\Delta z$ is the characteristic width of each tomographic source bin.[^raw]

## Key Equations & Formalism

- **Angular Cross-Correlation Signal:** Under linear biasing and the Limber approximation, the cross-correlation between the unknown sample $\phi_{\rm u}(z')$ and reference sample $\phi_{\rm r}(z')$ is:
  $$w_{\rm ur}(\theta) = \int dz'\, \phi_{\rm u}(z') \phi_{\rm r}(z') b_{\rm u}(z') b_{\rm r}(z') w_{\rm DM}(\theta, z') + M(\theta)$$
  where $b_{\rm u}(z')$ and $b_{\rm r}(z')$ are the linear galaxy-matter biases, $w_{\rm DM}(\theta, z')$ is the dark-matter angular 2-point correlation function, and $M(\theta)$ is the lensing magnification contribution.[^raw]
- **Angle-Averaged Scalar Estimator:** Compressing $w_{\rm ur}(\theta)$ over fixed physical scales with $W(\theta) \propto \theta^{-\gamma}$ ($\gamma = 1$) and using the Davis & Peebles (1983) pair estimator yields:
  $$\bar{w}_{\rm ur} = \int_{\theta_{\min}}^{\theta_{\max}} d\theta\, W(\theta) w_{\rm ur}(\theta), \qquad w_{\rm ur}(\theta) = \frac{N_{\rm Rr}}{N_{\rm Dr}} \frac{D_{\rm u} D_{\rm r}(\theta)}{D_{\rm u} R_{\rm r}(\theta)} - 1$$
  requiring random catalogs only for the reference sample ($N_{\rm Rr}$, $D_{\rm u} R_{\rm r}$).[^raw]
- **Narrow Reference Bin Limit:** Approximating the $i$-th thin reference bin as $\phi_{{\rm r},i}(z) \approx \delta_D(z - z_i)$ gives:
  $$\bar{w}_{\rm ur}(z_i) \approx n_{\rm u}(z_i) b_{\rm u}(z_i) b_{\rm r}(z_i) \bar{w}_{\rm DM}(z_i) + \bar{M}(z_i)$$
  linking the measured scalar signal directly to the unknown redshift distribution $n_{\rm u}(z_i)$.[^raw]
- **Reference Bias & Dark Matter Clustering:** The reference bias $b_{\rm r}(z_i)$ is calibrated from the reference auto-correlation $w_{\rm rr}(z_i) = b_{\rm r}^2(z_i) w_{\rm DM}(z_i) \int dz'\, n_{{\rm r},i}^2(z')$, using the non-linear matter power spectrum $P_{\rm NL}$:
  $$w_{\rm DM}(z_i) = \int d\theta\, W(\theta) \sum_{\ell} \frac{2\ell + 1}{4\pi} P_{\ell}(\cos\theta) \frac{1}{\chi(z_i)^2 H(z_i)} P_{\rm NL}\left(\frac{\ell + 1/2}{\chi(z_i)}, z_i\right)$$
  where $\chi(z_i)$ is the comoving distance, $H(z_i)$ is the Hubble rate, and $P_{\ell}$ is the Legendre polynomial of order $\ell$.[^raw]
- **Linearized Full-Shape Marginalization:** In the full-shape likelihood, the systematic function $\mathrm{Sys}(z; \mathbf{s})$ (an exponentiated Legendre polynomial mapped onto $[-0.85, 0.85]$) is linearized around its Newton-iteration maximum $\mathbf{s}_0$:
  $$\mathbf{w}_{\rm ur} - \hat{\mathbf{w}}_{\rm ur} = \mathbf{c}(\mathbf{q}_0) - A \mathbf{q}$$
  allowing analytical Gaussian marginalization over the nuisance vector $\mathbf{q} = \{b_{\rm u}, \alpha_{\rm u}, \mathbf{s}\}$ across all four tomographic bins and two reference samples.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n_{\rm u}(z)$, $\phi_{\rm u}(z)$ | Unknown (WL source) redshift distribution | normalized to unity |
| $n_{\rm r}(z)$, $\phi_{\rm r}(z)$ | Reference sample redshift distribution | normalized to unity |
| $w_{\rm ur}(\theta)$, $\bar{w}_{\rm ur}(z_i)$ | Unknown–reference angular cross-correlation and angle-averaged scalar | dimensionless |
| $w_{\rm rr}(z_i)$ | Reference sample angle-averaged auto-correlation | dimensionless |
| $w_{\rm DM}(\theta, z)$, $w_{\rm DM}(z_i)$ | Dark matter 2-point angular correlation function | dimensionless |
| $W(\theta)$ | Angular weighting function ($\propto \theta^{-\gamma}$, $\gamma=1$) | $\mathrm{rad}^{-1}$ or $\mathrm{arcmin}^{-1}$ |
| $b_{\rm u}(z)$, $b_{\rm r}(z)$ | Linear galaxy-matter bias of unknown and reference samples | dimensionless |
| $M(\theta)$, $\bar{M}(z_i)$ | Lensing magnification contribution to cross-correlation | dimensionless |
| $\alpha_{\rm u}$, $\alpha_{\rm r}$ | Magnification slope coefficients for unknown and reference samples | dimensionless |
| $\chi(z)$, $H(z)$ | Comoving distance and Hubble expansion rate | $\mathrm{Mpc}$, $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $P_{\rm NL}(k, z)$ | 3D non-linear matter power spectrum | $\mathrm{Mpc}^3$ |
| $\mathrm{Sys}(z; \mathbf{s})$ | Exponentiated Legendre polynomial systematic function | dimensionless |
| $\mathbf{q} = \{\mathbf{p}, \mathbf{s}\}$ | Nuisance parameter vector ($b_{\rm u}, \alpha_{\rm u}$, and $\mathbf{s}$) | mixed |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — source of the $>100,000,000$ WL galaxy shape catalog (via [Metacalibration](../entities/metacalibration.md)) and the full-footprint `redMaGiC` sample.[^raw]
- [redMaGiC](../entities/redmagic.md) — luminous red galaxy catalog with high-quality photometric redshifts used as the primary full-footprint reference sample.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic reference sample covering $\approx 17\%$ of the DES Y3 footprint over a wider redshift range.[^raw]
- **SOMPZ** (`entities/sompz`, candidate) — self-organizing-map photometric redshift scheme providing candidate $n(z)$ realizations combined with the clustering-$z$ likelihood.[^raw]
- [Planck Collaboration](../entities/planck.md) — Planck 2018 cosmological parameters used as the fiducial cosmology for $w_{\rm DM}(z_i)$.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — 5,000 deg$^2$ imaging survey hosting the Y3 3x2pt analysis.[^raw]
- [DES Year 3](../entities/des-y3.md) — primary dataset calibrated in this work.[^raw]
- [DES Year 1](../entities/des-y1.md) — predecessor analysis using `redMaGiC`-only mean-matching.[^raw]
- [redMaGiC](../entities/redmagic.md) — primary photometric reference sample.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic reference sample.[^raw]
- [Metacalibration](../entities/metacalibration.md) — weak lensing shear catalog methodology for the DES Y3 source sample.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — cited for its spectroscopic cross-correlation calibration approach.[^raw]
- [Planck Collaboration](../entities/planck.md) — source of fiducial cosmological parameters.[^raw]

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — calibrated via clustering-$z$ and SOMPZ posterior combination.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary cosmological probe relying on accurate WL source $n(z)$ calibration.[^raw]
- **Clustering Redshifts** (`concepts/clustering-redshifts`, candidate) — cross-correlation redshift inference using narrow reference bins.[^raw]
- **Galaxy-Matter Bias** (`concepts/galaxy-matter-bias`, candidate) — redshift evolution of $b_{\rm r}(z)$ and $b_{\rm u}(z)$ as the fundamental degeneracy in clustering-$z$.[^raw]
- **Lensing Magnification** (`concepts/lensing-magnification`, candidate) — $M(\theta)$ term marginalized over in the full-shape clustering-$z$ likelihood.[^raw]

## Limitations & Caveats

- **Unknown-Sample Bias Degeneracy:** The redshift evolution of $b_{\rm u}(z)$ cannot be independently constrained from the unknown sample's auto-correlation due to broad photo-$z$ bins, making the $b_{\rm u}(z)$–$n_{\rm u}(z)$ degeneracy the fundamental limiting factor of clustering-$z$.[^raw]
- **Small-Scale Non-Linear Biasing:** Assuming a single linear bias factor at small scales is an approximation because non-linear clustering does not strictly factorize into $b_{\rm r}(z_i) b_{\rm u}(z_i) w_{\rm DM}(z_i)$, introducing a systematic uncertainty that must be calibrated via the $\mathrm{Sys}(z; \mathbf{s})$ model.[^raw]
- **Magnification Priors & Approximate Marginalization:** Improved prior knowledge of the magnification coefficients $\alpha_{\rm u}, \alpha_{\rm r}$ would further tighten constraints; the analytical marginalization relies on linearizing $\mathrm{Sys}(z; \mathbf{s})$ around $\mathbf{s}_0$ and omitting $\mathrm{Sys}(z)$ from the smaller magnification term.[^raw]
- **Reference Sample Tradeoffs:** `redMaGiC` has limited redshift coverage and photometric redshift errors, while BOSS/eBOSS covers only $\approx 17\%$ of the DES Y3 footprint with lower number density.[^raw]

## Key Figures

- `Nz_redmagic.pdf` — Redshift distributions of the `redMaGiC` reference sample.[^raw]
- `Nz_sompz.pdf` — Fiducial SOMPZ redshift distributions for the DES Y3 tomographic bins.[^raw]
- `Nz_sompz_WZ_version3.pdf` — Combined SOMPZ and clustering-$z$ (WZ) redshift distributions in simulations/validation.[^raw]
- `Nz_sompz_WZ_version3_data.pdf` — Combined SOMPZ and clustering-$z$ (WZ) redshift distributions on DES Y3 data.[^raw]
- `WZ_data_nz_truez_eboss_2x.pdf` — Clustering-$z$ measurements on DES Y3 data including BOSS/eBOSS.[^raw]
- `WZ_sims_nz_truez.pdf` — Clustering-$z$ measurements compared against true $n(z)$ in simulations.[^raw]
- `WZ_sims_nz_truez_eboss_2x.pdf` — Clustering-$z$ measurements in simulations including BOSS/eBOSS.[^raw]
- `bias_sims.pdf` — Galaxy-matter bias evolution tests in simulations.[^raw]
- `dz_SOMPZ_WZ.pdf` — Mean redshift shift $\Delta z$ comparison between SOMPZ and clustering-$z$.[^raw]
- `dz_cosmowrong.pdf` — Impact of varying the assumed cosmology on clustering-$z$ mean redshift recovery.[^raw]
- `eboss.pdf` — Footprint/properties of the BOSS/eBOSS spectroscopic reference sample.[^raw]
- `mean_macth_data_all.pdf` — Mean-matching clustering-$z$ results on DES Y3 data across tomographic bins.[^raw]
- `mean_macth_sims_all.pdf` — Mean-matching clustering-$z$ validation on simulations across tomographic bins.[^raw]
- `ref_cov.pdf` — Reference sample covariance matrix.[^raw]
- `syst_eboss.pdf` — Systematic tests for the BOSS/eBOSS reference sample.[^raw]

[^raw]: Gatti, M. (2022). "Dark Energy Survey Year 3 Results: clustering redshifts - calibration of the weak lensing source redshift distributions with redMaGiC and BOSS/eBOSS." 2022MNRAS.510.1223G.
