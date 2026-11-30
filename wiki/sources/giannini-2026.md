---
type: Source
title: "Dark Energy Survey Year 6 results: Galaxy-galaxy lensing"
description: "Final legacy galaxy-galaxy lensing measurement from Dark Energy Survey Year 6 using MagLim++ lenses and Metadetection sources, achieving a signal-to-noise ratio of 173 with validated systematics and shear-ratio consistency."
tags: ["weak-lensing", "galaxy-galaxy-lensing", "des-y6"]
aliases: ["2026PhRvD.113j3503G", "2601.15175"]
bibcode: "2026PhRvD.113j3503G"
arxiv: "2601.15175"
doi: "10.1103/c87p-j9nt"
year: 2026
first_author: "Giannini, G."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:23:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026PhRvD.113j3503G"
sources:
  - id: "raw"
    resource: "../../raw/2026PhRvD.113j3503G"
    title: "Dark Energy Survey Year 6 results: Galaxy-galaxy lensing"
    author: "human:giannini"
    last_modified: "2026-01-01T00:00:00Z"
---

# Giannini (2026): Dark Energy Survey Year 6 results: Galaxy-galaxy lensing

## Summary
This paper presents the final legacy galaxy-galaxy lensing (GGL) measurement from the [Dark Energy Survey (DES)](../entities/des.md) Year 6 ([DES Year 6](../entities/des-y6.md)) dataset, achieving a total signal-to-noise ratio of 173 over the full angular and tomographic range—the highest precision GGL measurement from any Stage III survey.[^raw] The measurement combines the [MagLim++](../entities/maglim.md) lens galaxy sample with the **Metadetection** (`entities/metadetection`, candidate) weak-lensing source catalog across an effective area of $4031~\mathrm{deg}^2$ and an effective source number density of $8.29~\mathrm{galaxies~arcmin}^{-2}$.[^raw]

Deeper Year 6 imaging increases the source catalog size by a factor of $\sim 1.5$ relative to [DES Year 3](../entities/des-y3.md), while **Metadetection** (`entities/metadetection`, candidate) self-calibrates detection and selection biases by applying artificial shears prior to object detection, reducing uncertainties on multiplicative shear bias parameters.[^raw] The [MagLim++](../entities/maglim.md) lens selection incorporates additional color-color cuts, near-infrared star-galaxy separation, and self-organizing map (SOM) identification of high-contamination color-space regions to improve purity, with lens bin 2 excluded from the fiducial data vector due to internal tensions in the $3\times2$pt analysis and unexplained deviations in its redshift calibration posterior.[^raw]

The authors validate the tangential shear measurement through scale cuts ($6~\mathrm{Mpc}\,h^{-1}$ for linear bias and $4~\mathrm{Mpc}\,h^{-1}$ for nonlinear bias) combined with point-mass marginalization, null tests, analytic-versus-jackknife covariance comparisons, and a shear-ratio consistency test.[^raw] All systematic and null tests are consistent with noise and survey geometry, establishing the DES Y6 GGL data vector as a robust foundation for the $3\times2$pt cosmological analysis and upcoming Stage IV surveys.[^raw]

## Key Claims & Measurements
- **Signal-to-noise ratio:** $\mathrm{S/N} = 173$ over the full angular and tomographic range, representing the highest precision GGL measurement to date from any Stage III survey.[^raw]
- **Survey footprint and source density:** Effective area of $4031~\mathrm{deg}^2$ and effective source number density of $8.29~\mathrm{galaxies~arcmin}^{-2}$ for the **Metadetection** (`entities/metadetection`, candidate) source catalog.[^raw]
- **Catalog growth relative to DES Y3:** The Y6 source catalog size increased by a factor of $\sim 1.5$ compared to [DES Year 3](../entities/des-y3.md), whereas the [MagLim++](../entities/maglim.md) lens sample size remained similar to Y3 due to stricter purity cuts.[^raw]
- **Fiducial lens binning:** Six lens redshift bins were originally defined, but lens bin 2 was excluded from the fiducial data vector due to internal tensions in the $3\times2$pt analysis and unexplained deviations in its redshift calibration posterior.[^raw]
- **Physical scale cuts:** $6~\mathrm{Mpc}\,h^{-1}$ for the linear galaxy bias model and $4~\mathrm{Mpc}\,h^{-1}$ for the nonlinear galaxy bias model, paired with point-mass marginalization to mitigate unmodeled small-scale higher-order bias and baryonic effects.[^raw]
- **Shear-ratio consistency:** Measured tangential shear ratios on lens-source combinations minimally sensitive to galaxy bias, intrinsic alignments, and magnification agree with fiducial redshift calibration predictions (**SOMPZ**, **WZ**, and image simulations) and constrain mean redshift shifts of the two highest source bins at the few-percent level.[^raw]
- **Covariance and null tests:** Analytic covariance (including super-sample covariance and mode coupling) agrees well with data jackknife covariance; cross-shear, random-point tangential shear, and [Gaia](../entities/gaia.md) star PSF residual null tests show no detectable additive or multiplicative systematics at current precision.[^raw]

## Key Equations & Formalism
- *Note:* The middle methodology sections were truncated in the provided source excerpt, so explicit displayed equations from the paper text are not reproduced verbatim here. The analysis models the tomographic tangential shear $\gamma_t(\theta)$ around lens galaxies using point-mass marginalization and physical scale cuts ($6~\mathrm{Mpc}\,h^{-1}$ linear bias; $4~\mathrm{Mpc}\,h^{-1}$ nonlinear bias), applying boost-factor corrections, random-point subtraction, and **Metadetection** (`entities/metadetection`, candidate) shear response calibration.[^raw]
- **Shear-ratio test:** Uses ratios of tangential shear measurements across source bins sharing a common lens bin in regimes minimally affected by galaxy bias, intrinsic alignments, and magnification, isolating sensitivity to source redshift distributions and multiplicative shear bias.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma_t$ | Tangential shear around lens galaxies | dimensionless |
| $\gamma_\times$ | Cross-component of shear (null-test diagnostic) | dimensionless |
| $\theta$ | Angular separation between lens and source galaxies | angular units (arcmin / deg) |
| $A_{\mathrm{eff}}$ | Effective survey area ($4031~\mathrm{deg}^2$) | $\mathrm{deg}^2$ |
| $n_{\mathrm{eff}}$ | Effective source galaxy number density ($8.29$) | $\mathrm{arcmin}^{-2}$ |
| $\mathrm{S/N}$ | Total detection signal-to-noise ratio ($173$) | dimensionless |
| $m$ | Multiplicative shear bias parameter | dimensionless |
| $\Delta z$ | Shift in mean source redshift distribution | dimensionless |
| $h$ | Dimensionless Hubble parameter in scale cuts ($4, 6~\mathrm{Mpc}\,h^{-1}$) | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 6](../entities/des-y6.md) — Wide-field optical/NIR imaging dataset providing the lens and source catalogs over $4031~\mathrm{deg}^2$.[^raw]
- [MagLim++](../entities/maglim.md) — Magnitude-limited lens galaxy sample with NIR star-galaxy separation and SOM-based contamination removal.[^raw]
- **Metadetection** (`entities/metadetection`, candidate) — Weak-lensing source shape catalog with artificial-shear self-calibration prior to detection.[^raw]
- [TreeCorr](../entities/treecorr.md) — Correlation function code used to compute the GGL measurements.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological likelihood sampling software used in the analysis.[^raw]
- [Gaia](../entities/gaia.md) — Stellar reference catalog used for PSF residual null tests.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera instrument used to collect the DES observations.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Collaboration and survey program.[^raw]
- [DES Year 6](../entities/des-y6.md) — Primary dataset analyzed in this work.[^raw]
- [DES Year 3](../entities/des-y3.md) — Baseline comparison for source catalog size ($\sim 1.5\times$ increase) and lens sample size.[^raw]
- [DECam](../entities/decam.md) — Survey camera at CTIO.[^raw]
- [Gaia](../entities/gaia.md) — Star catalog for PSF systematic residual tests.[^raw]
- [TreeCorr](../entities/treecorr.md) — Two-point correlation measurement software.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Parameter inference and likelihood framework.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage IV survey informed by this methodology.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming Stage IV survey informed by this methodology.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Upcoming Stage IV survey informed by this methodology.[^raw]
- [MagLim++](../entities/maglim.md) — Y6 lens galaxy sample.[^raw]
- **Metadetection** (`entities/metadetection`, candidate) — Y6 weak-lensing source catalog.[^raw]

## Concepts Covered
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Primary cosmological observable measured at $\mathrm{S/N} = 173$.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Modeled with linear ($6~\mathrm{Mpc}\,h^{-1}$) and nonlinear ($4~\mathrm{Mpc}\,h^{-1}$) scale cuts.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibrated via SOMPZ, WZ, and image simulations, and tested via shear ratios.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Systematics component constrained jointly in $3\times2$pt and minimized in shear-ratio bin selection.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytic covariance (including super-sample covariance and mode coupling) validated against data jackknife covariance.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Audited via Gaia star PSF shape and size residual null tests.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Unmodeled small-scale contribution mitigated by physical scale cuts and point-mass marginalization.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Partner probe in the DES Y6 $3\times2$pt multi-probe analysis.[^raw]

## Limitations & Caveats
- Lens redshift bin 2 was excluded from the fiducial data vector due to internal tensions in the $3\times2$pt analysis and unexplained deviations in its redshift calibration posterior.[^raw]
- Small-scale information below $6~\mathrm{Mpc}\,h^{-1}$ (linear bias) and $4~\mathrm{Mpc}\,h^{-1}$ (nonlinear bias) is excluded to avoid unmodeled higher-order galaxy bias and baryonic feedback effects.[^raw]
- While DES Y6 GGL is consistent with zero detectable systematics at current precision, Stage IV surveys (LSST, Euclid, Roman) will require further improvements in theoretical modeling and calibration strategies.[^raw]

## Key Figures
- `gammat_250_6sub2rows_newcov_model_nl.pdf` — Measured tangential shear $\gamma_t(\theta)$ across tomographic bins compared with the nonlinear-bias model and updated covariance.[^raw]
- `gammax_250_newcov_theta_nl.pdf` — Cross-component shear $\gamma_\times(\theta)$ null test across angular scales.[^raw]
- `random_points_250_nl.pdf` — Tangential shear around random points null test.[^raw]
- `boost_factor_nobin2_nonlog_nl.pdf` — Boost factor correction measurements excluding lens bin 2.[^raw]
- `gglensing_terms_real_data_nl_both.pdf` — Contributions of individual galaxy-galaxy lensing correction/modeling terms on real data.[^raw]
- `residuals_final_newcols_nl.pdf` — Final data-minus-model residuals across tomographic bins.[^raw]
- `chi2_both.pdf` — Goodness-of-fit $\chi^2$ comparison across models/configurations.[^raw]
- `cov_randoms.pdf` — Covariance contribution from random points.[^raw]
- `jackknife_theory_nobin2_nl.pdf` — Comparison between data jackknife covariance and theoretical analytic covariance excluding lens bin 2.[^raw]
- `psf_shape_by_band_nobin2_nl.pdf` — PSF shape residual null test by photometric band excluding lens bin 2.[^raw]
- `psf_size_by_band_nobin2_nl.pdf` — PSF size residual null test by photometric band excluding lens bin 2.[^raw]
- `SR_cotours_02122025.pdf` — Shear-ratio constraint contours.[^raw]
- `SR_diff_IA_lens_06112025.pdf` — Shear-ratio sensitivity to intrinsic alignments and lens modeling.[^raw]
- `SR_dz_m_27112025.pdf` — Shear-ratio constraints on mean redshift shifts $\Delta z$ and multiplicative shear bias $m$.[^raw]
- `ia_parameters_nocosm.pdf` — Intrinsic alignment parameter constraints without cosmological parameter variation.[^raw]

[^raw]: Giannini, G. (2026). "Dark Energy Survey Year 6 results: Galaxy-galaxy lensing." 2026PhRvD.113j3503G.
