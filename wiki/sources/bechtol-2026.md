---
type: Source
title: "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology"
description: "Presents the DES Year 6 Gold photometric catalog and survey property maps over nearly 5000 deg^2 in grizY for static-sky cosmology."
tags: ["survey-catalog", "photometry", "des-y6"]
aliases: ["2026ApJS..282...62B", "2501.05739"]
bibcode: "2026ApJS..282...62B"
arxiv: "2501.05739"
doi: "10.3847/1538-4365/ae18d3"
year: 2026
first_author: "Bechtol, K."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026ApJS..282...62B"
sources:
  - id: "raw"
    resource: "../../raw/2026ApJS..282...62B"
    title: "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology"
    author: "human:bechtol"
    last_modified: "2026-01-01T00:00:00Z"
---

# Bechtol (2026): Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology

## Summary
This paper presents the [DES Year 6](../entities/des-y6.md) Gold photometric data set assembled from the full six years of observations by the [Dark Energy Survey (DES)](../entities/des.md) to support static-sky cosmology analyses.[^raw] Derived from DES Data Release 2 (DR2), the catalog spans nearly $5000\,\mathrm{deg}^2$ of $grizY$ imaging in the south Galactic cap and augments DR2 with simultaneous multi-epoch photometric fits for improved galaxy shapes, colors, and [Photometric Redshifts](../concepts/photometric-redshifts.md).[^raw]

In addition to object-level photometry, morphological star-galaxy classification, and per-object quality flags (`FLAGS_FOOTPRINT`, `FLAGS_GOLD`, `FLAGS_FOREGROUND`), the release provides companion maps of footprint coverage, masked regions, imaging depth, observing conditions, and astrophysical foregrounds.[^raw] Survey property maps are generated using both `mangle` polygons converted to [HEALPix](../entities/healpix.md) and the high-resolution `decasu` pipeline in `HEALSparse` format, and for the first time incorporate Galactic cirrus and nebulosity maps produced with `MaxiMask`.[^raw]

## Key Claims & Measurements
- **Footprint and depth:** The DES Y6 Gold catalog covers nearly $5000\,\mathrm{deg}^2$ in $grizY$ in the south Galactic cap, reaching a depth of $i_{AB} \sim 23.4\,\mathrm{mag}$ at $\mathrm{S/N} \sim 10$ for extended objects, with `MAGLIM` maps reporting $10\sigma$ magnitude limits in $2^{\prime\prime}$-diameter apertures.[^raw]
- **Photometric uniformity:** Top-of-the-atmosphere photometric uniformity is $< 2\,\mathrm{mmag}$, with residual gray zeropoint corrections tracked via `FGCM_GRY` maps.[^raw]
- **Star-galaxy classification:** Morphological classification combines multi-epoch and coadd measurements (`EXT_COADD`, `EXT_FITVD`, `EXT_MASH`, `EXT_WAVG`, `EXT_XGB` on a 0–4 scale) with an `XGBoost` classifier (`XGB_PRED`, where galaxies have $\sim 0$ and stars have $\sim 1$) evaluated over $17.5 < i_{AB} < 22.5$.[^raw]
- **Observing strategy and tiling:** Attempting to tile the sphere with at least 10 exposures per location produces linear features along constant right ascension in the exposure and magnitude-limit maps where more than 10 exposures overlap.[^raw]
- **High-resolution survey maps:** `mangle` maps are averaged from $N_{\rm side} = 32768$ to $N_{\rm side} = 4096$ (`NESTED`), whereas `decasu` + `HEALSparse` maps overcome standard RAM limits at $N_{\rm side} = 4096$ and extend `bdf` depth maps up to $N_{\rm side} = 16384$ at a native DECam pixel scale of $0.263\,\mathrm{arcsec\,pix^{-1}}$.[^raw]
- **Galactic cirrus mapping:** `MaxiMask` v1.0 run on $5 \times 5$ median-binned un-background-subtracted coadds (`coadd_nobkg`) yields nebular probability $\zeta$ maps (`CIRRUS_NEB_MEAN/MAX`, `CIRRUS_SB_MEAN/MAX`) at $N_{\rm side} = 1024$ and $4096$ that correlate with extinction and high-velocity H I in $gri$, with weaker correspondence in $zY$.[^raw]

## Key Equations & Formalism
- **Intrinsic squared size (`BDF_T`):** The best-fit Bulge+Disk+Fraction (BDF) model characterizes object size prior to PSF convolution via the second-moment sum:
  $$T = \langle x^2 \rangle + \langle y^2 \rangle$$
  where $x$ and $y$ are sky-plane coordinates; `BDF_T_RATIO` normalizes `BDF_T` by `PSF_T` at the object position (with stars near zero), `BDF_FRACDEV` gives the $n=4$ Sérsic bulge fraction, and `BDF_G_1`, `BDF_G_2` give the BDF ellipticity components.[^raw]
- **Effective exposure time quality ($t_{\rm eff}$):** Survey observing quality is quantified via `T_EFF`, defined as the ratio between the actual exposure time and the exposure time required to achieve the same point-source signal-to-noise under fiducial conditions of FWHM, sky background, and atmospheric transmission, with `T_EFF_EXPTIME.SUM` accumulating $t_{\rm eff} \times t_{\rm exp}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $i_{AB}$ | $i$-band AB magnitude | mag |
| $T$ | Intrinsic squared size before PSF convolution (`BDF_T`) | $\mathrm{arcsec}^2$ |
| $g_1, g_2$ | BDF ellipticity components (`BDF_G_1`, `BDF_G_2`) | dimensionless |
| $n$ | Sérsic index of bulge component in BDF fit (`BDF_FRACDEV`) | dimensionless ($n=4$) |
| $E(B-V)$ | Interstellar reddening from SFD98 dust map | mag |
| $t_{\rm eff}$ | Effective exposure-time figure of merit | dimensionless |
| $N_{\rm side}$ | HEALPix / HEALSparse grid resolution parameter | dimensionless ($1024$–$32768$) |
| $\zeta$ | `MaxiMask` probability-like estimate of diffuse nebular light | dimensionless |
| `FWHM` | Seeing FWHM from 2D elliptical Moffat fit to `PSFEx` model | arcsec or pixels ($0.263\,\mathrm{arcsec\,pix^{-1}}$) |
| `DNF_Z` | DNF photometric redshift estimate | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 6](../entities/des-y6.md) — full six-year $grizY$ imaging data set derived from DES DR2.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera imaging ($0.263\,\mathrm{arcsec\,pix^{-1}}$) used for all observations and `MaxiMask` training.[^raw]
- [SExtractor](../entities/sextractor.md) and [SWarp](../entities/swarp.md) — AstrOmatic software used for source extraction, coaddition, and background estimation on $256 \times 256$ pixel ($\sim 67^{\prime\prime} \times 67^{\prime\prime}$) scales.[^raw]
- [HEALPix](../entities/healpix.md), **HEALSparse** (`entities/healsparse`, candidate), [mangle](../entities/mangle.md), and **decasu** (`entities/decasu`, candidate) — sky pixelization and survey property map generation.[^raw]
- [PSFEx](../entities/psfex.md) — 2D elliptical Moffat PSF modeling for seeing and PSF size estimates.[^raw]
- [DNF](../entities/dnf.md) — Directional Neighborhood Fitting photometric redshift estimator (`DNF_Z`, `DNF_ZN`, `DNF_ZSIGMA`).[^raw]
- **XGBoost** (`entities/xgboost`, candidate) — machine-learning star-galaxy classifier (`XGB_PRED`).[^raw]
- **MaxiMask** (`entities/maximask`, candidate) — CNN-based diffuse/nebular cirrus mapper applied to binned `coadd_nobkg` tiles.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent imaging survey.
- [DES Year 6](../entities/des-y6.md) — primary subject of this photometric release.
- [DES Year 3](../entities/des-y3.md) — predecessor Gold release whose `mangle`-to-HEALPix map conventions are extended here.
- [DECam](../entities/decam.md) — instrument acquiring the $grizY$ exposures.
- [Pan-STARRS1](../entities/pan-starrs.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [KiDS](../entities/kids.md), [DESI](../entities/desi.md), [DELVE](../entities/delve.md), **UNIONS** (`entities/unions`, candidate) — contemporary wide-field imaging surveys contextualized in the introduction.
- [SExtractor](../entities/sextractor.md), [HEALPix](../entities/healpix.md), [DNF](../entities/dnf.md) — core catalog, pixelization, and photo-$z$ tools.

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — `DNF` point estimates, nearest-neighbor estimates, and decomposed parameter/fit uncertainties (`DNF_ZERR_PARAM`, `DNF_ZERR_FIT`).
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — `PSFEx` Moffat FWHM, `PSF_T`, and differential chromatic refraction maps (`dcr_(dra/ddec/e1/e2)_wmean`).
- [Cosmic Shear](../concepts/cosmic-shear.md) and [Dark Energy](../concepts/dark-energy.md) — primary cosmological science drivers of the Y6 Gold shape, color, and survey-property products.
- **Photometric Calibration** (`concepts/photometric-calibration`, candidate) — $< 2\,\mathrm{mmag}$ top-of-the-atmosphere uniformity, `FGCM_GRY` gray corrections, and SFD98 extinction.
- **Star-Galaxy Classification** (`concepts/star-galaxy-classification`, candidate) — `EXT_*` extendedness codes and `XGB_PRED` morphological classification.
- **Galactic Cirrus** (`concepts/galactic-cirrus`, candidate) — `MaxiMask` $\zeta$ and surface-brightness maps for diffuse nebulosity.

## Limitations & Caveats
- **Small-scale cirrus vs. background subtraction:** Standard `SExtractor`/`SWarp` background estimation samples $256 \times 256$ pixels ($\sim 67^{\prime\prime} \times 67^{\prime\prime}$), so structured Galactic cirrus on scales of a few arcseconds to a few arcminutes can affect source detection and photometry.[^raw]
- **Red-band cirrus sensitivity:** At longer wavelengths ($zY$ bands), diffuse nebulosity detection with `MaxiMask` is less significant and shows weaker correspondence with extinction and H I maps than in $gri$.[^raw]
- **Map resolution vs. memory:** `mangle` polygon maps represent the true survey geometry at highest resolution, but must be pixelized and degraded (e.g., to $N_{\rm side} = 4096$ in standard `HEALPix`) for practical cosmology analyses, motivating `HEALSparse` via `decasu` for higher-resolution ($N_{\rm side} = 16384$) depth maps.[^raw]

## Key Figures
- `des_footprint_v6.pdf` — DES Year 6 footprint coverage map.
- `des_foregrounds.pdf` — Astrophysical foregrounds across the DES Y6 footprint.
- `DES0219-0541_r4920p01_g_v3.pdf` — Example $g$-band coadd tile (`DES0219-0541`).
- `ngc_1261_stellar_locus_v3.pdf` — Stellar locus diagnostic around NGC 1261.
- `bias_pz_v3.pdf` — Photometric redshift bias diagnostic.
- `s681pz_pz_v3.pdf` — Photometric redshift validation diagnostic.
- `y6a2_decasu_g_fwhm_wmean_v2.pdf`, `y6a2_decasu_r_fwhm_wmean_v2.pdf`, `y6a2_decasu_i_fwhm_wmean_v2.pdf`, `y6a2_decasu_z_fwhm_wmean_v2.pdf`, `y6a2_decasu_Y_fwhm_wmean_v2.pdf` — Sky maps and histograms of inverse-sky-variance-weighted mean seeing (`fwhm_wmean`) in $grizY$.[^raw]
- `y6a2_decasu_g_maglim_wmean.pdf`, `y6a2_decasu_r_maglim_wmean.pdf`, `y6a2_decasu_i_maglim_wmean.pdf`, `y6a2_decasu_z_maglim_wmean.pdf`, `y6a2_decasu_Y_maglim_wmean.pdf` — Sky maps and histograms of weighted-mean magnitude limit (`maglim_wmean`) in $grizY$.[^raw]

[^raw]: Bechtol, K. (2026). "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology." 2026ApJS..282...62B.
