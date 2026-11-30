---
type: Source
title: "The Dark Energy Survey: Data Release 1"
description: "First public data release (DR1) of the Dark Energy Survey, providing 399,263,026 coadded objects across 10,338 sky tiles in the g, r, i, z, and Y bands."
tags: ["survey-data-release", "optical-photometry", "catalogs"]
aliases: ["2018ApJS..239...18A", "1801.03181"]
bibcode: "2018ApJS..239...18A"
arxiv: "1801.03181"
doi: "10.3847/1538-4365/aae9f0"
year: 2018
first_author: "Abbott, T. M. C."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJS..239...18A"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJS..239...18A"
    title: "The Dark Energy Survey: Data Release 1"
    author: "human:abbott"
    last_modified: "2018-01-01T00:00:00Z"
---

# Abbott (2018): The Dark Energy Survey: Data Release 1

## Summary
The [Dark Energy Survey (DES)](../entities/des.md) Data Release 1 (DR1) presents the first public catalog and imaging release from the five-band ($g, r, i, z, Y$) optical survey conducted with [DECam](../entities/decam.md).[^raw] Based on the provided DR1 catalog schemas, the release serves `399,263,026` coadded astronomical objects distributed across `10,338` sky tiles (`DR1_TILE_INFO`), accompanied by multi-band flux (`DR1_FLUX`), magnitude (`DR1_MAGNITUDE`), and main summary (`DR1_MAIN`) tables as well as compressed FITS images and color TIFF previews per tile.[^raw]

The object catalogs provide astrometric coordinates in the J2000 ICRS frame (`ALPHAWIN_J2000`, `DELTAWIN_J2000`), nested [HEALPix](../entities/healpix.md) spatial indices at five resolutions ($N_{\mathrm{side}} \in \{32, 64, 1024, 4096, 16384\}$), morphological star–galaxy classifiers (`CLASS_STAR`, `SPREAD_MODEL`, and single-epoch weighted-average `WAVG_SPREAD_MODEL`), and multi-band photometry measured via Kron elliptical apertures (`AUTO`), 12 circular apertures (`APER_1`–`APER_12`), Petrosian apertures (`PETRO`), and weighted-average single-epoch PSF fits (`WAVG_PSF`).[^raw] Galactic extinction corrections are supplied via `EBV_SFD98` and pre-computed dereddened magnitudes (`_DERED`), alongside per-band extraction and pixel-masking quality flags (`FLAGS`, `IMAFLAGS_ISO`).[^raw]

## Key Claims & Measurements
- **Catalog size:** `DR1_FLUX` and `DR1_MAGNITUDE` each contain `399,263,026` rows and `179` columns covering coadded detections in the $g, r, i, z, Y$ bands.[^raw]
- **Tile grid:** `DR1_TILE_INFO` contains `10,338` rows and `46` columns, with an average tile declination extent (`DEC_SIZE`) of `0.7304` degrees.[^raw]
- **Coadd WCS & pixel scale:** Tiles use a tangent-plane projection (`CTYPE1 = RA---TAN`, `CTYPE2 = DEC--TAN`) with central pixel `(CRPIX1, CRPIX2) = (5000.5, 5000.5)` and a pixel scale of `0.263 arcsec/pixel` (`CD1_1 = -0.0000730556`, `CD2_2 = 0.0000730556`).[^raw]
- **Photometric aperture suite:** Each band includes Kron elliptical photometry (`AUTO`), `12` circular aperture measurements (`APER_1`–`APER_12`), Petrosian photometry (`PETRO`), and weighted-average single-epoch PSF photometry (`WAVG_PSF`).[^raw]
- **Star–galaxy morphology:** `SPREAD_MODEL` (comparing a PSF model against an exponential-PSF model, with values near `0` for stars and larger values for galaxies) exhibits better morphological classification performance than `CLASS_STAR`.[^raw]
- **Quality flag threshold:** `FLAGS_{G,R,I,Z,Y} < 4` is recommended to select well-behaved objects during source extraction, while `IMAFLAGS_ISO_{G,R,I,Z,Y}` identifies sources with missing or flagged pixels across single-epoch images.[^raw]

## Key Equations & Formalism
- **Coadd Tile WCS Transformation Matrix:** From `DR1_TILE_INFO`, the tangent-plane (`RA---TAN`, `DEC--TAN`) linear pixel-to-sky transformation matrix centered at $(\mathrm{CRPIX1}, \mathrm{CRPIX2}) = (5000.5, 5000.5)$ is:
  $$\begin{pmatrix} \mathrm{CD1\_1} & \mathrm{CD1\_2} \\ \mathrm{CD2\_1} & \mathrm{CD2\_2} \end{pmatrix} = \begin{pmatrix} -0.0000730556 & 0 \\ 0 & 0.0000730556 \end{pmatrix}\ \mathrm{deg\ pixel^{-1}}$$
  which corresponds to a uniform pixel scale of $0.263\ \mathrm{arcsec\ pixel^{-1}}$ with no rotation or skew.[^raw]
- **Well-Behaved Object Selection Criterion:** Across the `DR1_MAIN`, `DR1_FLUX`, and `DR1_MAGNITUDE` tables, clean source-extraction behavior per band $b \in \{G, R, I, Z, Y\}$ is defined by the additive extraction flag cut:
  $$\mathrm{FLAGS}_{b} < 4$$
  complemented by `IMAFLAGS_ISO` for single-epoch missing or flagged pixels.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{COADD\_OBJECT\_ID}$ | Unique identifier for coadded objects | dimensionless |
| $\mathrm{ALPHAWIN\_J2000},\ \mathrm{DELTAWIN\_J2000}$ | Full-precision J2000 ICRS sky coordinates | degrees |
| $\mathrm{FWHM\_IMAGE}_{\{G,R,I,Z,Y\}}$ | 2D elliptical growth-curve FWHM per band | pixel |
| $\mathrm{FLUX\_RADIUS}_{\{G,R,I,Z,Y\}}$ | Half-light radius from 2D elliptical growth-curve | pixel |
| $\mathrm{KRON\_RADIUS}_{\{G,R,I,Z,Y\}}$ | Kron radius measured on coadded image | pixel |
| $\mathrm{PETRO\_RADIUS}_{\{G,R,I,Z,Y\}}$ | Petrosian radius per band | pixel |
| $\mathrm{CLASS\_STAR}_{\{G,R,I,Z,Y\}}$ | Simple morphological classifier ($0$: galaxies, $1$: stars) | dimensionless |
| $\mathrm{SPREAD\_MODEL}_{\{G,R,I,Z,Y\}}$ | PSF vs. exponential-PSF morphological classifier | dimensionless |
| $\mathrm{FLUX\_AUTO}_{\{G,R,I,Z,Y\}}$ | Elliptical Kron-aperture flux per band | ADU |
| $\mathrm{MAG\_AUTO}_{\{G,R,I,Z,Y\}}$ | Elliptical Kron-aperture magnitude per band | mag |
| $\mathrm{WAVG\_MAG\_PSF}_{\{G,R,I,Z,Y\}}$ | Weighted-average single-epoch PSF magnitude | mag |
| $E(B-V)$ | Schlegel, Finkbeiner & Davis (1998) reddening (`EBV_SFD98`) | mag |
| $\mathrm{PIXELSCALE}$ | Coadd tile WCS pixel scale ($0.263$) | $\mathrm{arcsec\ pixel^{-1}}$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — DR1 public catalog tables (`DR1_MAIN`, `DR1_FLUX`, `DR1_MAGNITUDE`, `DR1_TILE_INFO`) and per-tile coadd FITS/TIFF products.[^raw]
- [DECam](../entities/decam.md) — Focal-plane detector array (`DECam_chips.pdf`) used for the five-band ($g, r, i, z, Y$) imaging.[^raw]
- [HEALPix](../entities/healpix.md) — Nested spatial indexing (`HPIX_{32,64,1024,4096,16384}`) included in the DR1 object tables.[^raw]
- [Gaia](../entities/gaia.md) — Astrometric reference comparison (`gaia_astro_residual.pdf`).[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Survey producing Data Release 1 (`399,263,026` objects across `10,338` tiles).[^raw]
- [DECam](../entities/decam.md) — Camera and focal-plane CCD layout (`DECam_chips.pdf`) and CCD-amplifier background tracking (`BACKGROUND_{G,R,I,Z,Y}`).[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelization scheme (`NESTED`, $N_{\mathrm{side}} = 32, 64, 1024, 4096, 16384$).[^raw]
- [Gaia](../entities/gaia.md) — Astrometric residual benchmark (`gaia_astro_residual.pdf`).[^raw]

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Single-epoch PSF photometry (`WAVG_FLUX_PSF`, `WAVG_MAG_PSF`), `SPREAD_MODEL` PSF vs. exponential-PSF classification, and per-amplifier background levels (`BACKGROUND_{G,R,I,Z,Y}`).[^raw]

## Limitations & Caveats
- Quantized `RA` and `DEC` columns are provided for database indexing, whereas `ALPHAWIN_J2000` and `DELTAWIN_J2000` must be used when full astrometric precision is required.[^raw]
- Source extraction quality cuts (`FLAGS < 4`) and single-epoch pixel-mask flags (`IMAFLAGS_ISO`) are necessary to exclude objects affected by extraction warnings or missing/flagged pixels.[^raw]
- *Corpus note:* The provided `<paper_text>` excerpt was truncated in the middle sections, so only the author list, DR1 table schemas (`DR1_MAIN` tail, `DR1_FLUX`, `DR1_MAGNITUDE`, `DR1_TILE_INFO`), and figure filenames are directly verified here.[^raw]

## Key Figures
- `DECam_chips.pdf` — Layout of the DECam focal-plane CCDs.[^raw]
- `bright.pdf` — Bright-star or bright-object mask/artifact diagnostic.[^raw]
- `des_footprint_inset_mbtpq.pdf` — DES DR1 sky footprint map with inset.[^raw]
- `dr1_bandpass.pdf` — DES DR1 $g, r, i, z, Y$ filter bandpasses.[^raw]
- `dr1_coadd_depth_sn10.pdf` — Coadd $S/N = 10$ depth map across the DR1 footprint.[^raw]
- `dr1_efficiency_contamination_band.pdf` — Star–galaxy classification efficiency and contamination by band.[^raw]
- `dr1_fwhm_hist.pdf` — Histogram of image FWHM across DR1.[^raw]
- `dr1_globular_cluster.pdf` — Globular cluster test field in DR1.[^raw]
- `dr1_magauto_pdfonly.pdf` — `MAG_AUTO` magnitude distribution across DR1.[^raw]
- `dr1_maglim_hist.pdf` — Histogram of magnitude limits across DR1.[^raw]
- `dr1_nimages_hist.pdf` — Histogram of single-epoch image counts per coadd tile/object.[^raw]
- `dr1_roc_22.0_22.5.pdf` — Receiver operating characteristic (ROC) curve for morphological classification in $22.0 < \mathrm{mag} < 22.5$.[^raw]
- `dr1_sky_brightness_hist.pdf` — Histogram of sky brightness across DR1.[^raw]
- `fgcm_calib_error_i_nozpcorr.pdf` — Forward Global Calibration Method (FGCM) $i$-band calibration error without zero-point correction.[^raw]
- `gaia_astro_residual.pdf` — Astrometric residuals relative to Gaia.[^raw]

[^raw]: Abbott, T. M. C. (2018). "The Dark Energy Survey: Data Release 1." 2018ApJS..239...18A.
