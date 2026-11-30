---
type: Source
title: "Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology"
description: "Creation, photometric calibration, coaddition, and validation of the DES Year 1 Gold (Y1A1 GOLD) photometric catalog and ancillary data products over ~1800 deg^2 for cosmological analyses."
tags: ["survey-data", "photometry", "calibration"]
aliases: ["2018ApJS..235...33D", "1708.01531"]
bibcode: "2018ApJS..235...33D"
arxiv: "1708.01531"
doi: "10.3847/1538-4365/aab4f5"
year: 2018
first_author: "Drlica-Wagner, A."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJS..235...33D"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJS..235...33D"
    title: "Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology"
    author: "human:drlica-wagner"
    last_modified: "2018-01-01T00:00:00Z"
---

# Drlica-Wagner (2018): Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology

## Summary

The Dark Energy Survey (DES) Year 1 (Y1) cosmology data set, denoted Y1A1 GOLD, is assembled from observations taken between 2013 August and 2014 February with the Dark Energy Camera (DECam) on the Blanco 4m telescope at CTIO, covering $\sim 40\%$ of the full $5000\ \mathrm{deg}^2$ DES footprint with an average of three to four visits per band across $g, r, i, z, Y$ ($\sim 400$–$1060\ \mathrm{nm}$).[^raw] Single-epoch reductions (`FINALCUT`) and multi-epoch coadded images and catalogs (`COADD`) produced by the DES Data Management (DESDM) system are refined into Y1A1 GOLD by subselecting non-spurious objects, applying a stellar locus regression (SLR) adjustment to improve spatial photometric uniformity and correct for interstellar extinction, and adding multi-epoch, multi-object fitting (`MOF`) photometry and shapes.[^raw]

To support precision dark energy studies across weak lensing, large-scale structure, galaxy clusters, and Type Ia supernovae, Y1A1 GOLD includes `HEALPix` maps of survey coverage, depth, and observing conditions, alongside value-added star-galaxy classification (`MODEST`) and photometric redshift estimates.[^raw] Coadd source detection uses a normalized `CHI-MEAN` combination of the $r$, $i$, and $z$ coadded images to eliminate seams across transitions in the number of overlapping exposures, while photometric calibration is validated against internal overlapping CCDs as well as external APASS/2MASS, SDSS DR10, and CFHTLenS catalogs.[^raw]

## Key Claims & Measurements

- The Y1A1 GOLD wide-area object catalog contains $\sim 137$ million objects detected in coadded images over $\sim 1800\ \mathrm{deg}^2$ with simultaneous five-band coverage ($1786\ \mathrm{deg}^2$ in $g, r, i, z$ and $1773\ \mathrm{deg}^2$ in $Y$).[^raw]
- Median PSF FWHM values across the footprint are $1.25''$ ($g$), $1.07''$ ($r$), $0.97''$ ($i$), $0.89''$ ($z$), and $1.07''$ ($Y$).[^raw]
- Astrometric accuracy reaches $25\ \mathrm{mas}$ (relative) and $< 300\ \mathrm{mas}$ (external).[^raw]
- Internal photometric zeropoint reproducibility across overlapping CCDs has a typical rms error of $\sim 3\ \mathrm{mmag}$ ($\sim 0.3\%$), including both clear and cloudy nights.[^raw]
- Global Calibration Module (GCM) stellar magnitudes agree with transformed APASS/2MASS values to $\sigma_{68} \sim 20\ \mathrm{mmag}$, except for a $\sim 4\%$ $g$-band offset in the eastern SPT region ($\mathrm{RA} < -20$) that motivated the SLR adjustment.[^raw]
- The SLR zeropoint adjustment is typically $\sim 10\ \mathrm{mmag}$ rms (with no adjustment to $i$-band, to which the SLR fit is tied), yielding stellar color uniformity at the $1$–$2\%$ level and absolute calibration accuracy better than $2\%$ across the survey area.[^raw]
- Median interstellar reddening corrections in $g$-band are $0.8\ \mathrm{mmag}$ (with $90\%$ of Y1A1 GOLD having $< 2\ \mathrm{mmag}$ in $g$), and median corrections in $r, i, z, Y$ are at least a factor of $4$ smaller.[^raw]

## Key Equations & Formalism

- `CHI-MEAN` normalized multi-band coadd detection image estimator (recentered on the mean of the $\chi$ distribution to suppress seams between regions with $n$ overlapping input images):
  $$\mathrm{CHI\text{-}MEAN} = \frac{\sqrt{\sum_{c \le n} w_c f_c^2} - \mu}{\sqrt{n - \mu^2}}, \qquad \mu = \sqrt{2}\frac{\Gamma((n+1)/2)}{\Gamma(n/2)}$$
  where $f_c$ is the background-subtracted pixel value in channel $c$, $w_c$ is the pixel weight, and $n$ is the number of valid inputs.[^raw]
- Original $\chi$ and mode-recentered `CHI-MODE` detection image estimators for comparison:
  $$\chi = \sqrt{\frac{\sum_{c \le n} w_c f_c^2}{n}}, \qquad \mathrm{CHI\text{-}MODE} = \frac{\sqrt{\sum_{c \le n} w_c f_c^2} - \sqrt{n - 1}}{\sqrt{n - \mu^2}}$$
  where $\mu$ is defined as above.[^raw]
- Hybrid APASS/2MASS-to-DES stellar photometric transformation equations (valid for $r_{\mathrm{APASS}} - J_{\mathrm{2MASS}} < 1.81$, with $0.81$ converting $J_{\mathrm{2MASS}}$ from Vega to AB):
  $$g_{\mathrm{DES}} = g_{\mathrm{APASS}} - 0.0642\,(g - r)_{\mathrm{APASS}} - 0.0239$$
  $$r_{\mathrm{DES}} = r_{\mathrm{APASS}} - 0.1264\,(r - i)_{\mathrm{APASS}} - 0.0098$$
  $$i_{\mathrm{DES}} = r_{\mathrm{APASS}} - 0.4145\,(r_{\mathrm{APASS}} - J_{\mathrm{2MASS}} - 0.81) - 0.391$$
  $$z_{\mathrm{DES}} = (J_{\mathrm{2MASS}} + 0.81) + 0.3866\,(r_{\mathrm{APASS}} - J_{\mathrm{2MASS}} - 0.81) - 0.0414$$
  $$Y_{\mathrm{DES}} = (J_{\mathrm{2MASS}} + 0.81) + 0.2938\,(r_{\mathrm{APASS}} - J_{\mathrm{2MASS}} - 0.81) - 0.0443$$
  removing global absolute offsets to test spatial calibration uniformity.[^raw]
- CFHTLenS-to-DES transformation equations in the W4 field (valid for $g - r < 1.2$ and $i - z < 1.0$, used for completeness and contamination validation across all objects):
  $$g_{\mathrm{DES}} = g_{\mathrm{CFHT}} + 0.062\,(g_{\mathrm{CFHT}} - r_{\mathrm{CFHT}}) + 0.058$$
  $$r_{\mathrm{DES}} = r_{\mathrm{CFHT}} - 0.078\,(g_{\mathrm{CFHT}} - r_{\mathrm{CFHT}}) + 0.021$$
  $$i_{\mathrm{DES}} = i_{\mathrm{CFHT}} - 0.179\,(i_{\mathrm{CFHT}} - z_{\mathrm{CFHT}}) + 0.062$$
  $$z_{\mathrm{DES}} = z_{\mathrm{CFHT}} - 0.139\,(i_{\mathrm{CFHT}} - z_{\mathrm{CFHT}}) + 0.053$$
  mapping CFHTLenS $g', r', i', z'$ magnitudes onto the DES system.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, Y$ | DES broadband optical/NIR filters | AB mag; $\sim 400$–$1060\ \mathrm{nm}$ |
| $f_c$ | Background-subtracted pixel value in channel $c$ | ADU / flux |
| $w_c$ | Pixel weight in channel $c$ | dimensionless |
| $n$ | Number of valid input images per pixel | dimensionless |
| $\chi$ | Root-mean-square normalized detection image statistic | dimensionless |
| $\mu$ | Mean of the $\chi$ distribution for $n$ Gaussian inputs | dimensionless |
| $\sigma_{68}$ | Half-width between 16th and 84th percentiles | mmag |
| $g_{\mathrm{APASS}}, r_{\mathrm{APASS}}, i_{\mathrm{APASS}}$ | APASS stellar magnitudes | AB mag |
| $J_{\mathrm{2MASS}}$ | 2MASS $J$-band stellar magnitude | Vega mag ($+0.81$ to AB) |
| $g_{\mathrm{CFHT}}, r_{\mathrm{CFHT}}, i_{\mathrm{CFHT}}, z_{\mathrm{CFHT}}$ | CFHTLenS object magnitudes | AB mag |

## Data, Mocks & Tools Used

- [DES Year 1](../entities/des-y1.md) — Primary Y1A1 single-epoch (`FINALCUT`) and coadd (`COADD`) imaging and catalogs refined into Y1A1 GOLD.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field optical/NIR imager on the Blanco 4m telescope used for all DES Y1 observations.[^raw]
- [HEALPix](../entities/healpix.md) — Sky rasterization scheme (e.g., `NSIDE=4096` for depth maps, $\sim 0.2\ \mathrm{deg}^2$ pixels for APASS/2MASS checks) used for ancillary survey property maps.[^raw]
- [DESDM](../entities/desdm.md) — DES Data Management pipeline for image reduction, calibration, and coaddition.[^raw]
- [mangle](../entities/mangle.md) — Software suite used to construct survey coverage and depth maps.[^raw]
- [SWarp](../entities/swarp.md) — Image coaddition software implementing the `CHI-MEAN` and `CHI-MODE` detection image estimators.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent $5000\ \mathrm{deg}^2$ southern-sky cosmological survey.
- [DES Year 1](../entities/des-y1.md) — Year-1 annual release (Y1A1) and cosmology data set (Y1A1 GOLD).
- [DES Year 3](../entities/des-y3.md) — Forthcoming 3-year public data release and cross-check reference for S82 calibration residuals.
- [Dark Energy Camera (DECam)](../entities/decam.md) — 5-band ($grizY$) camera on the CTIO Blanco 4m telescope.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR10 used for external photometric transformation and S82 residual verification.
- [2MASS](../entities/2mass.md) — Near-infrared $J$-band catalog paired with APASS for relative calibration validation.
- [CFHTLenS](../entities/cfhtlens.md) — External W4-field catalog used to validate completeness and contamination.
- **APASS** (`entities/apass`, candidate) — External optical stellar catalog combined with 2MASS for spatial uniformity tests.
- **UKIDSS** (`entities/ukidss`, candidate) — Near-infrared Vega-system survey used in $Y$-band transformation relations.

## Concepts Covered

- [Dark Energy](../concepts/dark-energy.md) — Primary science driver probed via weak lensing, large-scale structure, galaxy clusters, and Type Ia supernovae.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing shape measurements requiring accurate PSF modeling and photometric calibration.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Key DES cosmological probe enabled by the calibrated Y1A1 GOLD catalog.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Value-added photo-$z$ estimates sensitive to photometric calibration uniformity.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF FWHM characterization and modeling required for faint-galaxy shape measurements.

## Limitations & Caveats

- Y1A1 coverage is inhomogeneous across the $\sim 2000\ \mathrm{deg}^2$ single-band footprint, with simultaneous 5-band coverage limited to $1786\ \mathrm{deg}^2$ ($griz$) and $1773\ \mathrm{deg}^2$ ($Y$).[^raw]
- Internal zeropoint reproducibility measurements ($\sim 3\ \mathrm{mmag}$) include observations taken under both clear and cloudy conditions.[^raw]
- The GCM $g$-band calibration exhibited a $\sim 4\%$ offset relative to APASS/2MASS in the eastern SPT region ($\mathrm{RA} < -20$), requiring an empirical SLR correction tied to dereddened $i$-band magnitudes.[^raw]
- Residual structure seen in the S82 region when comparing against APASS/2MASS is absent in comparisons with SDSS DR10 and DES Y3, indicating it originates in APASS.[^raw]
- Transformation equations to DES filters are restricted in color range: $(g-r)_{\mathrm{SDSS}} < 1.2$, $r_{\mathrm{APASS}} - J_{\mathrm{2MASS}} < 1.81$, and $g - r < 1.2$, $i - z < 1.0$ for CFHTLenS.[^raw]

## Key Figures

- `flowchart.pdf` — Schematic of the constituents of the Y1A1 processing and the additional Y1A1 GOLD products.[^raw]
- `chidist.pdf` — Normalized pixel-value distributions comparing `OLD_CHI`, `CHI-MODE`, and `CHI-MEAN` estimators for Gaussian input noise.[^raw]
- `chi_image_zoom.png` — Gamma-corrected close-up of `OLD_CHI`, `CHI-MODE`, and `CHI-MEAN` detection images across step transitions from 8 to 1 input images.[^raw]
- `y1a1_apass2mass_gcm_n128_g.pdf`, `y1a1_apass2mass_gcm_n128_r.pdf`, `y1a1_apass2mass_gcm_n128_i.pdf`, `y1a1_apass2mass_gcm_n128_z.pdf`, `y1a1_apass2mass_gcm_n128_Y.pdf` — Sky maps and distributions comparing DES Y1A1 GCM stellar magnitudes to transformed APASS/2MASS values in $g, r, i, z, Y$.[^raw]
- `Y1A1Gold.pdf`, `DECam_layout_new.png`, `DECam_00283733_proj_TN.png`, `DES2334+0126_mangle.pdf`, `mb-cm-max-nbrs-band0-icut1.pdf`, `modest_cuts.pdf`, `y1a1_cfht_galaxy_dndm.pdf` — Additional footprint, DECam focal-plane/projection, `mangle` mask, MOF neighbor, `MODEST` star-galaxy separation, and CFHTLenS completeness figures available in the raw bundle.[^raw]

[^raw]: Drlica-Wagner, A. (2018). "Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology." 2018ApJS..235...33D.
