---
type: Source
title: "Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology"
description: "Presents the DES Year 3 (Y3 GOLD) photometric catalog of nearly 390 million objects over ~5000 deg^2 in grizY, with improved calibration, multi-epoch photometry, star-galaxy classification, photo-z estimates, and survey property maps."
tags: ["cosmology", "photometric-catalog", "des-y3"]
aliases: ["2021ApJS..254...24S", "2011.03407"]
bibcode: "2021ApJS..254...24S"
arxiv: "2011.03407"
doi: "10.48550/arXiv.2011.03407"
year: 2021
first_author: "Sevilla-Noarbe, I."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJS..254...24S"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJS..254...24S"
    title: "Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology"
    author: "human:sevilla-noarbe"
    last_modified: "2021-01-01T00:00:00Z"
---

# Sevilla-Noarbe (2021): Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology

## Summary
This paper describes the [Dark Energy Survey (DES)](../entities/des.md) Year 3 (`Y3 GOLD`) photometric data set assembled from the first three years of science operations to support [DES Year 3](../entities/des-y3.md) cosmology analyses and broader astrophysical studies.[^raw] Building on [DES Year 1](../entities/des-y1.md) (`Y1 GOLD`) and DES Data Release 1 (DR1), `Y3 GOLD` incorporates algorithmic improvements in image detrending and processing, photometric calibration, and morphological object classification.[^raw]

The catalog covers nearly $5000\ \mathrm{deg}^2$ of $grizY$ imaging in the south Galactic cap and contains nearly 390 million objects.[^raw] It augments DES DR1 with simultaneous fits to multi-epoch photometry (`SOF`/`MOF`) for more robust galaxy color measurements, corresponding photometric redshift estimates from [DNF](../entities/dnf.md) and [BPZ](../entities/bpz.md), per-object quality flags, photometric transformations to [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR13 and [Hyper Suprime-Cam (HSC)](../entities/hsc.md)-SSP DR2, and [HEALPix](../entities/healpix.md) survey property and foreground maps.[^raw]

## Key Claims & Measurements
- **Footprint and object count:** `Y3 GOLD` spans nearly $5000\ \mathrm{deg}^2$ of $grizY$ imaging in the south Galactic cap, containing nearly 390 million objects.[^raw]
- **Photometric calibration:** Top-of-the-atmosphere photometric uniformity is $< 3\ \mathrm{mmag}$, photometric residuals relative to [Gaia](../entities/gaia.md) are reduced by 50% compared to DES DR1, and per-object chromatic corrections are introduced.[^raw]
- **Star-galaxy classification:** Morphological classification achieves $>98\%$ efficiency and $>99\%$ purity for galaxies in the magnitude range $19 < i_{AB} < 22.5$.[^raw]
- **SDSS DR13 photometric transformations:** Derived for stars with $0.2 \le (g-r)_{\mathrm{sdssdr13}} < 1.2$ ($ugr$) and $0.0 \le (i-z)_{\mathrm{sdssdr13}} < 0.8$ ($izY$), with RMS residuals of $RMS_u = 0.055$, $RMS_g = 0.021$, $RMS_r = 0.021$, $RMS_i = 0.023$, $RMS_z = 0.025$, and $RMS_Y = 0.030\ \mathrm{mag}$.[^raw]
- **Survey property maps:** Base [mangle](../entities/mangle.md) polygon masks are pixelized at [HEALPix](../entities/healpix.md) $\mathrm{NSIDE} = 32768$ ($1.61 \times 10^9$ pixels in the DES footprint at $0.01\ \mathrm{arcsec}^2/\mathrm{pix}$) and downgraded by averaging 64 sub-pixels to $\mathrm{NSIDE} = 4096$ ($\approx 0.738\ \mathrm{arcmin}^2/\mathrm{pix}$) in `NESTED` ordering.[^raw]
- **Depth and exposure conventions:** `MAGLIM` maps report the $10\sigma$ magnitude limit in $2''$ diameter apertures, `SBCONTRAST` reports the $3\sigma$ surface brightness limit over $10'' \times 10''$ scales, and Y3 $Y$-band imaging consists of $45\ \mathrm{s}$ exposures.[^raw]

## Key Equations & Formalism
- **SDSS DR13 to DES Y3A1\_FINALCUT photometric transformations** (valid for $0.2 \le (g-r)_{\mathrm{sdssdr13}} < 1.2$ in $ugr$ and $0.0 \le (i-z)_{\mathrm{sdssdr13}} < 0.8$ in $izY$):
  $$g_{\mathrm{des}} = g_{\mathrm{sdssdr13}} + 0.001 - 0.075 \times (g-r)_{\mathrm{sdssdr13}}$$
  $$r_{\mathrm{des}} = r_{\mathrm{sdssdr13}} - 0.009 - 0.069 \times (g-r)_{\mathrm{sdssdr13}}$$
  $$i_{\mathrm{des}} = i_{\mathrm{sdssdr13}} + 0.014 - 0.214 \times (i-z)_{\mathrm{sdssdr13}} - 0.096 \times (i-z)_{\mathrm{sdssdr13}}^2$$
  $$z_{\mathrm{des}} = z_{\mathrm{sdssdr13}} + 0.022 - 0.068 \times (i-z)_{\mathrm{sdssdr13}}$$
  where zeropoints were tied to Y3A1\_FINALCUT FGCM (v2.5) standard stars.[^raw]
- **HSC-SSP DR2 to DES Y3 GOLD (`SOF`) photometric transformations** (fitted from bright stars selected by $\mathrm{SOF\_MASH} = 0$):
  $$g_{\mathrm{des}} = g_{\mathrm{hscdr2}} + 0.011490 - 0.0167 \times (g - r)_{\mathrm{hscdr2}}$$
  $$r_{\mathrm{des}} = r_{\mathrm{hscdr2}} - 0.015233 - 0.127021 \times (r - i)_{\mathrm{hscdr2}}$$
  $$i_{\mathrm{des}} = i_{\mathrm{hscdr2}} - 0.002067 - 0.12845 \times (i - z)_{\mathrm{hscdr2}}$$
  $$z_{\mathrm{des}} = z_{\mathrm{hscdr2}} + 0.006933 - 0.31025 \times (z - Y)_{\mathrm{hscdr2}}$$
  where $(g-r)$, $(r-i)$, $(i-z)$, and $(z-Y)$ are HSC-SSP DR2 colors.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, Y$ | DES optical/near-IR passband magnitudes | AB mag |
| $i_{AB}$ | DES $i$-band AB magnitude | mag |
| $\mathrm{S/N}$ | Signal-to-noise ratio | dimensionless |
| $t_{\mathrm{eff}}$ | Effective exposure-time figure of merit | dimensionless |
| $\mathrm{FWHM}$ | PSF full width at half maximum from Moffat fit | arcsec |
| $\mathrm{NSIDE}$ | HEALPix map resolution parameter (32768 base, 4096 output) | dimensionless |
| $\mathrm{FRACDET}$ | Effective unmasked area fraction per pixel | dimensionless |
| $\mathrm{MAGLIM}$ | $10\sigma$ magnitude limit in $2''$ diameter apertures | mag |
| $\mathrm{SBCONTRAST}$ | $3\sigma$ surface brightness contrast over $10'' \times 10''$ | $\mathrm{mag}/\mathrm{arcsec}^2$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — primary $grizY$ imaging data set (`Y3 GOLD`).[^raw]
- [SExtractor](../entities/sextractor.md) — source extraction and catalog photometry quantities.[^raw]
- [DNF](../entities/dnf.md) — photometric redshift statistics (`ZMC`, `ZMEAN`, `ZSIGMA`) for `MOF` and `SOF` photometry.[^raw]
- [BPZ](../entities/bpz.md) — template-based photometric redshift statistics (`ZMC`, `ZMEAN`, `ZMODE`, `ZSIGMA`, `ZSIGMA68`, `TEMPLATE_ID`) for `MOF` and `SOF` photometry.[^raw]
- [HEALPix](../entities/healpix.md) — pixelization of survey property and `FRACDET` maps at $\mathrm{NSIDE}=4096$ (`NESTED`).[^raw]
- [mangle](../entities/mangle.md) — base polygon masks and weight maps used to construct survey property maps.[^raw]
- [PSFEx](../entities/psfex.md) — PSF modeling used for `FWHM` and `FWHM_FLUXRAD` survey property maps.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent survey and collaboration.[^raw]
- [DES Year 3](../entities/des-y3.md) — this photometric data release (`Y3 GOLD`).[^raw]
- [DES Year 1](../entities/des-y1.md) — prior DES release (`Y1 GOLD`) improved upon by `Y3 GOLD`.[^raw]
- [Gaia](../entities/gaia.md) — astrometric/photometric reference for calibration residual checks.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — contemporary wide-field optical imaging survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — HSC-SSP DR2 used for photometric transformation equations and completeness/purity comparisons.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR13 used for $ugrizY$ photometric transformation equations.[^raw]

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — `DNF` and `BPZ` photo-$z$ catalogs derived from multi-epoch `MOF`/`SOF` photometry, with bias and $\sigma_{68}$ checks.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — `PSFEx` 2D elliptical Moffat `FWHM` and half-light radius survey property maps.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — primary cosmological science driver for the `Y3 GOLD` data set.[^raw]

## Limitations & Caveats
- SDSS DR13 photometric transformation equations are valid only for stars within $0.2 \le (g-r)_{\mathrm{sdssdr13}} < 1.2$ ($ugr$) and $0.0 \le (i-z)_{\mathrm{sdssdr13}} < 0.8$ ($izY$).[^raw]
- Objects affected by foreground objects or generalized processing/data-quality issues require filtering via `FLAGS_FOREGROUND` and `FLAGS_BADREGIONS`.[^raw]
- Survey property maps exhibit linear features along constant right ascension resulting from the DES observing strategy to achieve complete tiling, and `EXPTIME.SUM` values in $\mathrm{NSIDE}=4096$ pixels are not exact multiples of $90\ \mathrm{s}$ due to sub-pixel area weighting (while Y3 $Y$-band exposures are $45\ \mathrm{s}$).[^raw]

## Key Figures
- `des_footprint_v6.pdf` — DES Y3 footprint sky coverage map.[^raw]
- `footprints_v2.pdf` — comparison of survey footprints.[^raw]
- `map_foreground_21_all_wstarlabels.pdf` — foreground mask map with bright star labels.[^raw]
- `completeness_galaxies_snx3_v7.pdf` — galaxy completeness in the SNX3 field.[^raw]
- `completeness_galaxies_w05_v4.pdf` — galaxy completeness in the W05 field.[^raw]
- `contamination_v2.pdf` — star-galaxy classification contamination.[^raw]
- `effpur_vs_HSC_snx3_v2.pdf` — galaxy classification efficiency and purity compared against HSC in SNX3.[^raw]
- `effpur_vs_vhs_v2.pdf` — galaxy classification efficiency and purity compared against VHS.[^raw]
- `chormatic_cc_cosmos_phot.pdf` — chromatic correction validation with COSMOS photometry.[^raw]
- `ri_gr_chro_COSMO_templates.pdf` — $(r-i)$ vs. $(g-r)$ color-color diagram for chromatic COSMOS templates.[^raw]
- `nz_comp_single.pdf` — redshift distribution $n(z)$ comparison.[^raw]
- `bias_pz_cc_noncc.png` — photometric redshift bias comparison with and without chromatic corrections.[^raw]
- `s681pz_pz_cc_noncc.png` — photometric redshift $\sigma_{68}/(1+z)$ comparison with and without chromatic corrections.[^raw]
- `photoz_bias_check.png` — photometric redshift bias validation check.[^raw]
- `photoz_sigma68_1z_check.png` — photometric redshift $\sigma_{68}/(1+z)$ validation check.[^raw]

[^raw]: Sevilla-Noarbe, I. (2021). "Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology." 2021ApJS..254...24S.
