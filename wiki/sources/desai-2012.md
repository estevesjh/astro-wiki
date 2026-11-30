---
type: Source
title: "The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release"
description: "Overview of the 80 deg^2 griz Blanco Cosmology Survey, detailing Mosaic2 observations, DESDM processing, stellar-locus photometric calibration, spread_model star-galaxy separation, ANNz photometric redshifts, and public data products."
tags: ["cluster-cosmology", "optical-surveys", "photometric-calibration", "photometric-redshifts"]
aliases: ["2012ApJ...757...83D", "1204.1210"]
bibcode: "2012ApJ...757...83D"
arxiv: "1204.1210"
doi: "10.1088/0004-637X/757/1/83"
year: 2012
first_author: "Desai, S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012ApJ...757...83D"
sources:
  - id: "raw"
    resource: "../../raw/2012ApJ...757...83D"
    title: "The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release"
    author: "human:desai"
    last_modified: "2012-01-01T00:00:00Z"
---

# Desai (2012): The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release

## Summary

The Blanco Cosmology Survey (BCS) is a 60-night optical imaging survey covering $\sim 80\text{ deg}^2$ of the southern sky in $griz$ bands, carried out between 2005 and 2008 with the Mosaic2 imager on the CTIO Blanco 4m telescope.[^raw] Split into two fields centered near $(\alpha, \delta) = (5.5\text{ hr}, -52^\circ)$ ($\sim 45\text{ deg}^2$, 138 coadded tiles) and $(23.5\text{ hr}, -55^\circ)$ ($\sim 35\text{ deg}^2$, 104 coadded tiles), BCS was designed to overlap mm-wave Sunyaev-Zel'dovich effect (SZE) experiments—including SPT, ACT, ACBAR, and APEX—and reach $\sim 2\text{ mag}$ deeper than SDSS so that $L \geq L_*$ cluster galaxies can be measured to $z = 1$.[^raw]

The dataset was processed and calibrated using a development version of the Dark Energy Survey Data Management (DESDM) system, serving as an end-to-end testbed for DES algorithms.[^raw] Processing steps include nightly image detrending, astrometric calibration, PSF homogenization, image coaddition onto $36' \times 36'$ tangent-plane tiles, PSF-corrected model-fitting photometry, star-galaxy separation via the *AstrOmatic* `spread_model` classifier, and absolute photometric calibration using the $grizJ$ stellar locus anchored to 2MASS.[^raw]

Single-galaxy photometric redshifts were calibrated with a committee of 8 `ANNz` neural networks trained on 5,820 galaxies with spectroscopic redshifts from overlapping calibration fields.[^raw] The resulting catalogs and coadded images enabled optical confirmation and redshift estimation for early SPT and ACT SZE clusters, X-ray follow-up in the XMM-BCS survey, strong-lensing arc discoveries, and $4\sigma$–$5\sigma$ cross-correlations with SPT CMB-lensing maps.[^raw]

## Key Claims & Measurements

- **Survey footprint and dataset:** 66 processed nights (out of 69 observed) yielding 242 coadded tiles across $\sim 80\text{ deg}^2$ ($\sim 45\text{ deg}^2$ in 5 hr; $\sim 35\text{ deg}^2$ in 23 hr), constructed from $>3{,}000$ science exposures and 455 photometric overlap exposures.[^raw]
- **Photometric depth ($10\sigma$, AB mag):** Median coadd galaxy (point-source) depths are $g = 23.3$ ($23.9$), $r = 23.4$ ($24.0$), $i = 23.0$ ($23.6$), and $z = 21.3$ ($22.1$).[^raw]
- **Image quality and sky brightness:** Median `PSFEx` seeing (`FWHM_MEAN`) in $griz$ is $1.07''$, $0.99''$, $0.95''$, and $0.95''$; median sky brightness is $22.3$, $21.3$, $20.3$, and $18.7\text{ mag arcsec}^{-2}$ (with $g, r$ observed in dark time and $i, z$ in bright time).[^raw]
- **Astrometric accuracy:** $\sim 45\text{ mas}$ relative to the USNO-B catalog.[^raw]
- **Photometric calibration & systematics floor:** Stellar locus calibration in $grizJ$ ties zeropoints statistically to $< 1\%$ relative to 2MASS (which carries $\sim 2\%$ absolute accuracy), with a relative stellar photometric systematics floor of $\sim 1.9\%$ ($g$), $\sim 2.2\%$ ($r$), $\sim 2.7\%$ ($i$), and $\sim 2.7\%$ ($z$).[^raw]
- **Photometric redshift performance:** After culling objects with `ANNz` photo-$z$ error $\ge 0.13$, the calibration sample achieves $\sigma_{\Delta z/(1+z)} = 0.054$, outlier fraction $\eta = 4.93\%$ ($< 5\%$) to $z \sim 1$, and negligible net bias $z_{\rm bias} = 0.0022$.[^raw]
- **Catalog yield:** Photo-$z$'s are computed for $\sim 1{,}955{,}400$ objects with $i < 22$, of which $\sim 204{,}600$ pass star-galaxy separation in all bands and lie within the training-set parameter space ($i < 22.5$, $i$-error $< 0.1$, resolved in all bands), peaking at $z_{\rm phot} \approx 0.4$ for $20 < i < 22$ with $\sim 200$ objects at $z_{\rm phot} > 1.0$.[^raw]
- **Early cluster & lensing science:** Confirmed 10 of 15 SPT SZE cluster candidates ($\mathrm{S/N} > 4.5$) in the BCS footprint (with lower limits $1 < z < 1.5$ on the remaining 5), measured photo-$z$'s for 46 X-ray clusters in XMM-BCS, and detected a $4\sigma$–$5\sigma$ galaxy–CMB lensing cross-correlation with SPT.[^raw]

## Key Equations & Formalism

- **Sky brightness calibration:**
  $$\mu_{\rm sky} = ZP - 2.5\log B$$
  where $ZP$ is the image zeropoint in AB magnitudes and $B$ is the sky background in $\text{ADU arcsec}^{-2}$.[^raw]

- **Photometric redshift performance metrics:**
  $$\sigma_{\Delta z/(1+z)} = 0.054, \quad z_{\rm bias} = 0.0022, \quad \eta = 4.93\%$$
  evaluated on the spectroscopic calibration set after excluding objects with `ANNz` uncertainty $\ge 0.13$.[^raw]

- **Reliable galaxy photo-$z$ selection cut:**
  $$z_{\rm phot}\text{ error} < 0.05\,(1 + z_{\rm phot})$$
  used in conjunction with training-set parameter-space bounds ($i < 22.5$, $\sigma_i < 0.1$, resolved in all $griz$ bands) to construct clean galaxy redshift distributions.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z$ | Optical broadband filters | AB mag |
| $J$ | Near-infrared 2MASS band used in stellar-locus anchoring | mag |
| $ZP$ | Image photometric zeropoint | AB mag |
| $B$ | Sky background brightness | $\text{ADU arcsec}^{-2}$ |
| $L_*$ | Characteristic galaxy luminosity from passive-evolution model | dimensionless / luminosity |
| $\alpha, \delta$ | Right ascension and declination | hr, deg |
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $z_{\rm phot}$ | Photometric redshift from `ANNz` | dimensionless |
| $\sigma_{\Delta z/(1+z)}$ | Scatter of normalized photo-$z$ residuals $\Delta z/(1+z)$ | dimensionless |
| $\eta$ | Catastrophic photo-$z$ outlier fraction | percent |
| $z_{\rm bias}$ | Mean photometric redshift bias | dimensionless |

## Data, Mocks & Tools Used

- **Blanco 4m Telescope / Mosaic2** (`entities/blanco-mosaic2`, candidate) — Prime-focus $8$-CCD optical imager ($0.27''\text{ pixel}^{-1}$, $\sim 0.4\text{ deg}^2$ FOV) used for all $griz$ observations.[^raw]
- [DESDM](../entities/desdm.md) — Development Dark Energy Survey Data Management pipeline used for detrending, astrometry, PSF homogenization, coaddition, and cataloging.[^raw]
- [PSFEx](../entities/psfex.md) — Used to construct non-parametric PSF models and measure `FWHM_MEAN` seeing across single-epoch images.[^raw]
- [SExtractor](../entities/sextractor.md) — Source extraction and `spread_model` star-galaxy classification.[^raw]
- **ANNz** (`entities/annz`, candidate) — Committee of 8 neural networks (8:16:16:1 architecture) used to estimate single-galaxy photometric redshifts.[^raw]
- [2MASS](../entities/2mass.md) — $J$-band photometry anchoring the absolute photometric scale of the $grizJ$ stellar-locus calibration.[^raw]
- **USNO-B** (`entities/usno-b`, candidate) — Reference catalog for astrometric calibration ($\sim 45\text{ mas}$ accuracy).[^raw]

## Entities Mentioned

- [Blanco Cosmology Survey (BCS)](../entities/bcs.md) — $\sim 80\text{ deg}^2$ $griz$ optical survey presented in this paper.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Southern mm-wave SZE survey overlapping BCS; 15 cluster candidates and CMB-lensing cross-correlations.
- [SPTpol](../entities/sptpol.md) — Deep mm-wave survey targeting the BCS footprint.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — mm-wave SZE survey overlapping the 23 hr BCS field.
- **ACBAR** (`entities/acbar`, candidate) — mm-wave CMB experiment overlapping the 5 hr BCS field.
- **APEX** (`entities/apex`, candidate) — mm-wave SZE experiment overlapping the 23 hr BCS field.
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming 5,000 $\text{deg}^2$ $grizY$ survey whose DM pipeline was stress-tested on BCS.
- [DECam](../entities/decam.md) — Wide-field camera replacing Mosaic2 on the Blanco 4m telescope for DES.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Benchmark optical survey used to compare stellar-locus scatter and depth.
- [MaxBCG](../entities/maxbcg.md) — SDSS optical cluster catalog ($7{,}500\text{ deg}^2$).
- [CFHTLS](../entities/cfhtls.md) — Comparison $griz$ optical survey (CFHTLS-W and CFHTLS-D) and star-flat illumination reference.
- [KiDS](../entities/kids.md) — Upcoming 1,500 $\text{deg}^2$ $ugri$ optical survey.
- **RCS-2** (`entities/rcs-2`, candidate) — $\sim 1{,}000\text{ deg}^2$ $grz$ optical cluster survey.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for the overlapping 14–25 $\text{deg}^2$ XMM-BCS survey.
- [XMM-XXL](../entities/xxl.md) — Larger X-ray survey overlapping the 23 hr BCS field.
- [Spitzer](../entities/spitzer.md) — Infrared observatory used for the overlapping 12–100 $\text{deg}^2$ S-BCS survey.
- [ESO VISTA](../entities/vista.md) — Near-infrared survey covering most of the BCS footprint.
- [Herschel](../entities/herschel.md) — Planned 100 $\text{deg}^2$ far-infrared survey overlapping BCS.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary scientific motivation: confirming SZE-selected clusters and measuring their redshifts to constrain dark energy and structure growth.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift-independent mm-wave cluster detection requiring optical follow-up for redshift determination.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Four-band $griz$ `ANNz` photo-$z$ calibration to $z \sim 1$ via the $4000\text{ \AA}$ break and spectroscopic training fields.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF homogenization, `PSFEx` modeling, Mosaic2 low saturation ($\sim 25{,}000\text{ ADU}$), and illumination-correction systematics floor.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint optical (BCS), SZE (SPT/ACT), X-ray (XMM-BCS), and IR (Spitzer/VISTA) cluster characterization.
- [CMB Lensing](../concepts/cmb-lensing.md) — Cross-correlation of BCS galaxies with SPT CMB-lensing maps at $4\sigma$–$5\sigma$ significance.
- [Dark Energy](../concepts/dark-energy.md) — Constraining the dark energy equation of state and alternate gravity via cluster abundance evolution.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy population and blue-fraction studies in clusters.
- **Stellar Locus Calibration** (`concepts/stellar-locus-calibration`, candidate) — Absolute photometric zeropoint calibration in $grizJ$ anchored to 2MASS.
- **Star-Galaxy Separation** (`concepts/star-galaxy-separation`, candidate) — Morphological classification using `spread_model`.

## Limitations & Caveats

- **Mosaic2 hardware constraints:** Low detector saturation ($\sim 25{,}000\text{ ADU}$) required splitting observations into short exposures despite a $110\text{ s}$ readout overhead, reducing observing efficiency to $\sim 70\%$, while low $z$-band sensitivity limited $L_*$ depth to $z = 1$ rather than $z = 1.4$.[^raw]
- **Photometric systematics floor:** Without star-flat illumination corrections, relative stellar photometry hits a systematics floor of $\sim 1.9\%$–$2.7\%$ across $griz$, and absolute calibration is limited by the $\sim 2\%$ accuracy of 2MASS.[^raw]
- **Redshift regime limits:** Below $z \sim 0.1$, $griz$ bands fail to straddle the $4000\text{ \AA}$ break, biasing red-sequence redshifts; `ANNz` photo-$z$'s show a positive bias at $z_{\rm spec} \lesssim 0.3$, a negative bias at $z_{\rm spec} \gtrsim 0.9$, and are unreliable outside the training-set parameter space ($i < 22.5$, $\sigma_i < 0.1$, resolved in all bands).[^raw]
- **Data quality exclusions:** Three nights of observations were lost (two clouded out, one with an incorrect pointing solution), and several tiles marked in red in the footprint figures failed data-quality checks and remain uncorrected.[^raw]

## Key Figures

- `5hr.png` — BCS coadded tile footprint in the 5 hr field (138 tiles, $\sim 45\text{ deg}^2$), distinguishing quality-passed tiles (black) from uncorrected problem tiles (red).[^raw]
- `23hr.png` — BCS coadded tile footprint in the 23 hr field (104 tiles, $\sim 35\text{ deg}^2$), distinguishing quality-passed tiles from uncorrected problem tiles.[^raw]
- `5hr_sources.png` — Spatial distribution of detected sources across the 5 hr BCS field.[^raw]
- `23hr_sources.png` — Spatial distribution of detected sources across the 23 hr BCS field.[^raw]
- `BCS_annz_hist.png` — Photometric redshift distribution of `ANNz` galaxies passing star-galaxy separation, training-set bounds, and $z_{\rm phot}\text{ error} < 0.05(1 + z_{\rm phot})$ across $i$-band magnitude bins.[^raw]
- `bcsairmass.png` — Airmass distributions by filter during primary BCS survey observations.[^raw]
- `bcsastrometry.png` — Astrometric residual diagnostics relative to the USNO-B reference catalog.[^raw]
- `combinedseeing.png` — Survey-wide seeing (`PSFEx` `FWHM_MEAN`) distribution across $griz$ bands.[^raw]
- `combinedellipticity.png` — PSF ellipticity distribution across the BCS survey.[^raw]
- `BCS0510-5043_grri_model_scat.png` — Stellar locus color-color scatter diagnostic in $(g-r, r-i)$ for tile BCS0510-5043.[^raw]
- `BCS0510-5043_grrj_model_scat.png` — Stellar locus color-color scatter diagnostic in $(g-r, r-J)$ for tile BCS0510-5043.[^raw]
- `BCS0510-5043_riiz_model_scat.png` — Stellar locus color-color scatter diagnostic in $(r-i, i-z)$ for tile BCS0510-5043.[^raw]
- `BCS0549-5043_rel_model_cal_g_phot.png` — Relative $g$-band photometric calibration diagnostic for tile BCS0549-5043.[^raw]
- `BCS05hr-stars.png` — Spatial distribution of `spread_model`-selected stars in the 5 hr field.[^raw]
- `BCS05hr-galaxies.png` — Spatial distribution of `spread_model`-selected galaxies in the 5 hr field.[^raw]

[^raw]: Desai, S. (2012). "The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release." 2012ApJ...757...83D.
