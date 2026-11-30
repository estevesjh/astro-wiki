---
type: Source
title: "Dark Energy Survey Y3 results: blending shear and redshift biases in image simulations"
description: "Uses tailored multi-band, multi-epoch image simulations to calibrate DES Year 3 metacalibration shear measurements, showing that blending dominates the ~-2% multiplicative bias and requires a joint effective redshift distribution n_gamma(z)."
tags: ["weak-lensing", "blending", "shear-calibration"]
aliases: ["2022MNRAS.509.3371M", "2012.08567"]
bibcode: "2022MNRAS.509.3371M"
arxiv: "2012.08567"
doi: "10.48550/arXiv.2012.08567"
year: 2022
first_author: "MacCrann, N."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.509.3371M"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.509.3371M"
    title: "Dark Energy Survey Y3 results: blending shear and redshift biases in image simulations"
    author: "human:maccrann"
    last_modified: "2022-01-01T00:00:00Z"
---

# MacCrann (2022): Dark Energy Survey Y3 results: blending shear and redshift biases in image simulations

## Summary

As galaxy weak lensing surveys reach percent-level statistical precision, large and realistic image simulations are needed to calibrate observational systematics, particularly object blending as survey depths increase.[^raw] This paper characterizes the performance of the [Metacalibration](../entities/metacalibration.md) shear estimation pipeline applied to the [DES Year 3](../entities/des-y3.md) dataset using an extensive suite of tailored multi-band, multi-epoch image simulations built with [GalSim](../entities/galsim.md) and input galaxy morphologies from [Hubble Space Telescope (HST)](../entities/hst.md) imaging in the [COSMOS](../entities/cosmos.md) field.[^raw] By running variations on the fiducial simulation, the authors isolate the sources of shear calibration bias and find that blending-related effects dominate the mean multiplicative bias of approximately $-2\%$.[^raw]

A central conceptual contribution of this work is demonstrating that when galaxies at different redshifts are blended, shear calibration and photometric redshift calibration can no longer be decoupled.[^raw] A single detected object can respond to gravitational shear applied at multiple redshifts along the line of sight, meaning that traditional constant-shear simulations and a single multiplicative bias $m$ do not fully capture the bias.[^raw] To address this, the paper defines the effective redshift distribution for lensing, $n_\gamma(z)$, as the linear response of the ensemble mean measured shear to a true redshift-dependent shear field, and estimates it directly from simulations with redshift-varying input shears to deliver corrected $n_\gamma(z)$ ensembles for [DES Year 3](../entities/des-y3.md) weak lensing analyses.[^raw]

## Key Claims & Measurements

- Blending-related effects are the dominant contribution to the [Metacalibration](../entities/metacalibration.md) mean multiplicative shear bias of approximately $-2\%$ in the [DES Year 3](../entities/des-y3.md) image simulations.[^raw]
- When galaxies at different redshifts overlap, a single detection responds to shears applied at multiple redshifts (illustrated with a $z = 0.75$ central galaxy blended with a $z = 0.25$ neighbor), invalidating the separable approximation $n_\gamma(z) = \bar{R}(z) n(z)$ and coupling shear calibration with [Photometric Redshifts](../concepts/photometric-redshifts.md).[^raw]
- The normalization of the effective redshift distribution $n_\gamma(z)$ encodes the traditional mean multiplicative bias $1 + m$, and must be retained when computing theoretical predictions for [Cosmic Shear](../concepts/cosmic-shear.md) and [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md).[^raw]
- Output ensembles of corrected effective redshift distributions $n_\gamma(z)$ are produced for [DES Year 3](../entities/des-y3.md), incorporating both statistical uncertainties from finite simulation volume and systematic uncertainties from potential simulation inaccuracies.[^raw]
- Marginalizing over an additional coherent $1\%$ multiplicative bias prior across redshift bins in [DES Year 3](../entities/des-y3.md) [Cosmic Shear](../concepts/cosmic-shear.md) to bound potential unsimulated clustering of undetected faint galaxies produces negligible change in the constraint on $S_8 = \sigma_8 (\Omega_m / 0.3)^{0.5}$.[^raw]

## Key Equations & Formalism

- Linear shear bias and response relation between measured shear $g^{\mathrm{obs}}_x$ and true shear $g^{\mathrm{true}}_y$:
  $$g^{\mathrm{obs}}_x = (1 + m_{xy}) g^{\mathrm{true}}_y + c_x, \qquad R_{xy} \equiv \frac{\partial g^{\mathrm{obs}}_x}{\partial g^{\mathrm{true}}_y} = 1 + m_{xy}$$
  where $m_{xy}$ is the multiplicative bias, $c_x$ is the additive bias, and $R_{xy}$ is the linear shear response.[^raw]
- Linear response of the pixel-averaged mean measured shear $\gamma^{\mathrm{obs}}(\bm{\theta})$ to a true redshift-dependent shear field $\gamma^{\mathrm{true}}(\bm{\theta}, z)$:
  $$\gamma^{\mathrm{obs}}(\bm{\theta}) = \int_0^{\infty} \mathrm{d}z \, n_\gamma(z) \, \gamma^{\mathrm{true}}(\bm{\theta}, z) + c + \eta$$
  where $n_\gamma(z)$ is the effective redshift distribution for lensing, $c$ is the additive bias, and $\eta$ is zero-mean measurement noise.[^raw]
- Effective redshift distribution for isolated detections with non-unity [Metacalibration](../entities/metacalibration.md) response $R_j$:
  $$n_\gamma(z) = \bar{R}(z) n(z) = \frac{\sum_j R_j \delta(z - z_j)}{\sum_j R_j}$$
  where $\bar{R}(z)$ is the mean shear response at redshift $z$ and $n(z)$ is the normalized redshift distribution of detections.[^raw]
- General definition of $n_\gamma(z)$ in the presence of blending via the functional derivative and its integral $N_\gamma(z_1, z_2)$ over a finite redshift interval $(z_1, z_2)$:
  $$n_\gamma(z) = \frac{\mathrm{d}\gamma^{\mathrm{obs}}}{\mathrm{d}\gamma^{\mathrm{true}}(z)}, \qquad N_\gamma(z_1, z_2) = \int_{z_1}^{z_2} \mathrm{d}z \, n_\gamma(z)$$
  where $N_\gamma(z_1, z_2)$ measures the response of the ensemble mean measured shear to an applied shear in $(z_1, z_2)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g^{\mathrm{obs}}_x$ | Component $x$ of measured shear | dimensionless |
| $g^{\mathrm{true}}_y$ | Component $y$ of true gravitational shear | dimensionless |
| $m_{xy}$ | Multiplicative shear calibration bias | dimensionless |
| $c_x, c$ | Additive shear bias | dimensionless |
| $R_{xy}$ | Linear shear response matrix $\partial g^{\mathrm{obs}}_x / \partial g^{\mathrm{true}}_y$ | dimensionless |
| $\gamma^{\mathrm{obs}}(\bm{\theta})$ | Pixel-averaged mean measured shear at sky position $\bm{\theta}$ | dimensionless |
| $\gamma^{\mathrm{true}}(\bm{\theta}, z)$ | True redshift-dependent gravitational shear field | dimensionless |
| $n_\gamma(z)$ | Effective redshift distribution for lensing | $\mathrm{d}z^{-1}$; integral equals $1+m$ |
| $N_\gamma(z_1, z_2)$ | Integral of $n_\gamma(z)$ over redshift interval $(z_1, z_2)$ | dimensionless |
| $n(z)$ | Normalized redshift distribution of detections | $\mathrm{d}z^{-1}$; normalized to $1$ |
| $\bar{R}(z)$ | Mean shear response as a function of redshift | dimensionless |
| $R_j^k$ | Linear response of detection $j$'s shape to shear on component $k$ at $z_k$ | dimensionless |
| $\eta$ | Zero-mean shape and pixel measurement noise | dimensionless |
| $S_8$ | Lensing amplitude parameter $\sigma_8 (\Omega_m / 0.3)^{0.5}$ | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Target dataset for shear catalog calibration and effective redshift distributions.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Primary shear estimation and response-calibration method evaluated in the simulations.[^raw]
- [GalSim](../entities/galsim.md) — Image simulation software used to generate the multi-band, multi-epoch synthetic images.[^raw]
- [SExtractor](../entities/sextractor.md) — Source detection and deblending algorithm applied to the simulated and real images.[^raw]
- [COSMOS](../entities/cosmos.md) & [Hubble Space Telescope (HST)](../entities/hst.md) — Source of the input galaxy morphological catalog for the image simulations.[^raw]
- [Balrog](../entities/balrog.md) — Referenced as a complementary injection simulation approach using deep ground-based DES fields.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent imaging survey collaboration.[^raw]
- [DES Year 3](../entities/des-y3.md) — Three-year DES dataset calibrated in this study.[^raw]
- [DES Year 1](../entities/des-y1.md) — Earlier DES analysis referenced for prior image-simulation calibrations and $n_\gamma(z)$ formalism.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Shear estimator whose blending and redshift-dependent response biases are calibrated.[^raw]
- **Metadetection** (`entities/metadetection`, candidate) — Next-generation detection-plus-shear estimator noted for mitigating constant-shear blending biases.[^raw]
- [GalSim](../entities/galsim.md) — Astronomical image simulation toolkit.[^raw]
- [SExtractor](../entities/sextractor.md) — Detection algorithm defining catalog objects.[^raw]
- [COSMOS](../entities/cosmos.md) — Deep field providing the input galaxy sample.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space telescope providing high-resolution morphologies for COSMOS input galaxies.[^raw]
- [Balrog](../entities/balrog.md) — DES source-injection simulation pipeline.[^raw]
- [KiDS](../entities/kids.md) — Weak lensing survey referenced for prior blending/calibration studies.[^raw]
- [HSC](../entities/hsc.md) — Weak lensing survey referenced for prior simulation-based calibration efforts.[^raw]
- [Euclid](../entities/euclid.md) — Future space weak lensing mission referenced regarding undetected-galaxy clustering biases and $n_\gamma(z)$ requirements.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future ground-based survey referenced for increased blending depth and deep-drilling field input catalogs.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary weak lensing two-point observable consuming the calibrated $n_\gamma(z)$ distributions.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Tangential shear observable using the calibrated $n_\gamma(z)$ lensing kernel.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Redshift distribution inference, shown here to be coupled with shear calibration under blending.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Point-spread function miscorrection noted among classical isolated-object shear biases.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Sensitivity of $S_8 = \sigma_8 (\Omega_m / 0.3)^{0.5}$ tested against an additional $1\%$ multiplicative bias prior.[^raw]
- **Shear Calibration Bias** (`concepts/shear-calibration-bias`, candidate) — Multiplicative ($m$) and additive ($c$) biases in weak lensing shear measurements.[^raw]
- **Object Blending** (`concepts/object-blending`, candidate) — Overlapping light from galaxies at different redshifts causing cross-redshift shear responses.[^raw]

## Limitations & Caveats

- Input galaxies are placed at random sky positions rather than with realistic spatial clustering; while population re-weighting matches the number of close pairs of detected objects, it does not explicitly match groups of more than two close detected objects or the clustering of undetected ($\mathrm{S/N} \ll 10$) galaxies around bright sources.[^raw]
- Unmodeled clustering of undetected faint galaxies could in principle induce a bias (estimated at $\sim -0.5\%$ in Euclid-like simulations), though [DES Year 3](../entities/des-y3.md) is shallower, re-weighting includes all positive-flux [SExtractor](../entities/sextractor.md) detections, and [Metacalibration](../entities/metacalibration.md) is largely insensitive to noise bias from always-undetected objects.[^raw]
- The input galaxy catalog is drawn from the relatively small [COSMOS](../entities/cosmos.md) field due to the need for [Hubble Space Telescope (HST)](../entities/hst.md) morphologies, introducing potential cosmic variance, though comparisons with real [DES Year 3](../entities/des-y3.md) data indicate this is not a major effect.[^raw]
- Theoretical weak lensing codes that automatically normalize input redshift distributions to unity must be adjusted to retain the non-unity normalization of $n_\gamma(z)$, which carries the $1+m$ calibration factor.[^raw]

## Key Figures

- `blendexample.pdf` — Simplified two-galaxy example showing a central $z = 0.75$ galaxy and a $z = 0.25$ neighbor (unblended in the top row, blended in the bottom row) alongside the [Metacalibration](../entities/metacalibration.md) shear response as a function of applied shear redshift, illustrating both non-unit response at $z = 0.75$ and a secondary response peak at $z = 0.25$ when blended.[^raw]
- Additional figures available in raw directory (from truncated sections): `DES0003-3832-real.jpg`, `DES0003-3832.jpg`, `Ngammaalpha_nontomo-e2e-008.pdf`, `Ngammaialpha_nontomo-e2e-008.pdf`, `Nz_family_g2m_1sigsmooth.pdf`, `d2neighbor_bin0.pdf`, `d2neighbor_bin1.pdf`, `d2neighbor_bin2.pdf`, `d2neighbor_bin3.pdf`, `imsim_meanz.png`, `log10_snr_log10_1plusT_e2e-008.pdf`, `m_violin.png`, `m_vs_snr_all.pdf`, `mag_i_i-z_e2e-008.pdf`.[^raw]

[^raw]: MacCrann, N. (2022). "Dark Energy Survey Y3 results: blending shear and redshift biases in image simulations." 2022MNRAS.509.3371M.
