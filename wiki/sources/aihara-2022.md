---
type: Source
title: "Third data release of the Hyper Suprime-Cam Subaru Strategic Program"
description: "Presents the third public data release (PDR3) of the Hyper Suprime-Cam Subaru Strategic Program, covering 670 deg^2 at full-color full-depth across five broad-band filters and ~80% completion in the Deep/UltraDeep layers."
tags: ["observational-astronomy", "imaging-survey", "data-release"]
aliases: ["2022PASJ...74..247A", "2108.13045"]
bibcode: "2022PASJ...74..247A"
arxiv: "2108.13045"
doi: "10.48550/arXiv.2108.13045"
year: 2022
first_author: "Aihara, Hiroaki"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PASJ...74..247A"
sources:
  - id: "raw"
    resource: "../../raw/2022PASJ...74..247A"
    title: "Third data release of the Hyper Suprime-Cam Subaru Strategic Program"
    author: "human:aihara"
    last_modified: "2022-01-01T00:00:00Z"
---

# Aihara (2022): Third data release of the Hyper Suprime-Cam Subaru Strategic Program

## Summary
The third public data release (PDR3) of the Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP) compiles multi-band optical imaging obtained with Hyper Suprime-Cam on the 8.2m Subaru Telescope between March 2014 and January 2020 over 278 observing nights.[^raw] The survey comprises three layers—Wide, Deep, and UltraDeep (D/UD)—designed to enable science ranging from solar system bodies to weak-lensing cosmology and high-redshift galaxy studies.[^raw] In PDR3, the Wide layer reaches full-color full-depth (FCFD) coverage in all five broad-band filters ($grizy$) over $\sim 670\,\mathrm{deg}^2$ (and $1,470\,\mathrm{deg}^2$ including partially observed areas), while the Deep and UltraDeep layers reach $\sim 80\%$ of their originally planned integration times and are considered complete.[^raw]

To compensate for time lost to bad weather, telescope issues, and volcanic/seismic activity in Hawaii—alongside an additional 30-night allocation bringing the total program to 330 nights—the survey strategy was adjusted after November 2018 by relaxing the Wide $i$-band seeing constraint from $\sim 0.7$ to $\sim 0.9\,\mathrm{arcsec}$, reducing $izy$ Wide exposure times from 20 min to 16.7 min (from 6 to 5 dithers), and halting D/UD observations at $\sim 80\%$ completion.[^raw] Pipeline updates in PDR3 include switching astrometric calibration to `jointcal`, adopting the Forward Global Calibration Method (FGCM) with stellar-sequence color-color regression offsets, introducing a local sky subtraction step prior to object detection and measurement alongside improved global sky subtraction, using a fifth-order Lanczos warping kernel for coaddition, and providing $r/i \to r2/i2$ effective-filter corrections.[^raw]

## Key Claims & Measurements
- PDR3 incorporates data from 278 nights (an increase of $\sim 100$ nights since PDR2), representing 95% execution of the allocated observing time as of writing, with $\sim 1,200\,\mathrm{deg}^2$ of FCFD Wide coverage targeted for the final release (PDR4).[^raw]
- The Wide layer FCFD area increased from $300\,\mathrm{deg}^2$ (PDR2) to $670\,\mathrm{deg}^2$ (PDR3), with total area covered in at least one exposure of $1332$, $1298$, $1264$, $1299$, and $1209\,\mathrm{deg}^2$ in $g, r, i, z, y$, respectively, and $1,470\,\mathrm{deg}^2$ across partially observed regions.[^raw]
- Wide layer median $5\sigma$ point-source depths (and quartiles) are $26.5^{+0.2}_{-0.2}$ ($g$), $26.5^{+0.2}_{-0.2}$ ($r$), $26.2^{+0.2}_{-0.3}$ ($i$), $25.2^{+0.2}_{-0.3}$ ($z$), and $24.4^{+0.2}_{-0.3}$ ($y$) mag, with median seeing of $0.79$, $0.75$, $0.61$, $0.68$, and $0.68\,\mathrm{arcsec}$, respectively.[^raw]
- Wide layer saturation magnitudes are $17.4^{+0.6}_{-0.4}$ ($g$), $18.1^{+0.5}_{-0.5}$ ($r$), $18.3^{+0.5}_{-0.3}$ ($i$), $17.5^{+0.5}_{-0.4}$ ($z$), and $17.0^{+0.5}_{-0.7}$ ($y$) mag.[^raw]
- Deep/UltraDeep layers reach $\sim 80\%$ of planned integration time (with most Deep fields $\sim 1.5\times$ deeper than PDR2 and UD-SXDS $\sim 3\times$ deeper), covering $36$–$37\,\mathrm{deg}^2$ in $grizy$, $30$–$33\,\mathrm{deg}^2$ in $NB387/NB816/NB921$, and $5\,\mathrm{deg}^2$ in newly available $NB1010$.[^raw]
- Deep/UltraDeep spatially averaged median $5\sigma$ point-source depths are $27.4$ ($g$), $27.1$ ($r$), $26.9$ ($i$), $26.3$ ($z$), $25.3$ ($y$), $25.0$ ($NB387$), $26.0$ ($NB816$), $25.9$ ($NB921$), and $24.2$ ($NB1010$) mag, with UD roughly $0.8\,\mathrm{mag}$ deeper than Deep.[^raw]
- Reducing Wide $izy$ exposures from 6 to 5 dithers ($20\text{ min} \to 16.7\text{ min}$) makes 5-dither regions shallower by $\sim 0.1\,\mathrm{mag}$, while post-November 2018 $i$-band data retain a median seeing of $\sim 0.7\,\mathrm{arcsec}$ despite the relaxed $\sim 0.9\,\mathrm{arcsec}$ limit.[^raw]
- Upgrading coadd warping from a third-order to a fifth-order Lanczos kernel improves the coadd PSF model and reduces the fractional PSF size residual to $\sim 0.1\%$.[^raw]
- Collaborating near-IR and IR surveys add multi-wavelength coverage: DUNES$^2$ ($\sim 270$ hours on UKIRT) reaches $J \sim 23.6$, $H \sim 23.2$, $K \sim 23.2$ mag ($5\sigma$, $2\,\mathrm{arcsec}$ aperture) in E-COSMOS; DeepCos targets uniform $J_{\rm AB} = 23.7$ over $\sim 11\,\mathrm{deg}^2$ in XMM-LSS, E-COSMOS, and DEEP2-F3 (~70% complete); SPLASH reaches $\sim 25.2$ mag at $5\sigma$ in $3.6\,\mu\mathrm{m}$ and $4.5\,\mu\mathrm{m}$ in UD fields; and SHIRAZ ($\sim 500$ hours) adds $\sim 7\,\mathrm{deg}^2$ of Spitzer IRAC coverage to $\sim 23$ mag, yielding $\sim 17\,\mathrm{deg}^2$ of new IRAC mosaics.[^raw]

## Key Equations & Formalism
No explicit display equations appear in the provided excerpt of the paper; the text reports photometric depths, filter transformations, and survey strategy relations in prose and tables:[^raw]
- Uniform near-IR depth target for the collaborating DeepCos survey across XMM-LSS, E-COSMOS, and DEEP2-F3:
  $$J_{\rm AB} = 23.7$$
  where $J_{\rm AB}$ is the AB magnitude in the $J$ band.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, y$ | HSC broad-band optical filters | AB magnitude |
| $r2, i2$ | Updated effective HSC $r$- and $i$-band filters | AB magnitude |
| $NB387, NB816, NB921, NB1010$ | HSC narrow-band filters | AB magnitude |
| $U$ | Optical $U$-band filter (CLAUDS) | AB magnitude |
| $J, H, K$ | Near-infrared bands (UKIRT/WFCAM, CFHT/WIRCam) | AB magnitude |
| $J_{\rm AB}$ | $J$-band AB magnitude target ($J_{\rm AB} = 23.7$ in DeepCos) | AB mag |
| $3.6\,\mu\mathrm{m}, 4.5\,\mu\mathrm{m}, 8\,\mu\mathrm{m}$ | Spitzer IRAC mid-infrared channels | AB magnitude |
| $5\sigma$ | Point-source detection significance threshold for depth | dimensionless ($\sigma$) |
| $z$ | Galaxy redshift (photometric and spectroscopic) | dimensionless |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary wide-field imaging camera at the prime focus of the Subaru 8.2m telescope providing $grizy$ and narrow-band imaging.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2m telescope on Maunakea used for HSC-SSP observations and planned PFS follow-up.[^raw]
- [hscPipe](../entities/hscpipe.md) — Image processing pipeline performing global/local sky subtraction, `jointcal` astrometry, FGCM photometric calibration, fifth-order Lanczos coaddition, and multi-band photometry.[^raw]
- **jointcal** (`entities/jointcal`, candidate) — Sparse linear-algebra astrometric calibration algorithm replacing `meas_mosaic` for multi-visit UD calibration.[^raw]
- **Forward Global Calibration Method (FGCM)** (`entities/fgcm`, candidate) — Forward-modeling photometric calibration algorithm for atmosphere and system response, supplemented by stellar-sequence color-color regression.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Source of shared open-source pipeline software underlying `hscPipe`.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Pan-STARRS1 (PS1) public science archive used in calibration/reference workflows.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary survey instrument on Subaru.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2m host telescope on Maunakea.[^raw]
- [COSMOS](../entities/cosmos.md) — UltraDeep/Deep survey field (COSMOS / E-COSMOS).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Associated with the Subaru XMM-Newton Deep Field (SXDS) and XMM-LSS fields.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — 3D-HST Treasury Program imaging/spectroscopy in survey fields.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-III spectroscopic/imaging reference data.[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic survey overlapping HSC-SSP fields.[^raw]
- [DEEP2](../entities/deep2.md) — Spectroscopic survey and DEEP2-F3 Deep field.[^raw]
- [zCOSMOS](../entities/zcosmos.md) — VLT spectroscopic survey in COSMOS.[^raw]
- [Spitzer](../entities/spitzer.md) — IRAC $3.6\,\mu\mathrm{m}$ and $4.5\,\mu\mathrm{m}$ observations (S-COSMOS, SERVS, DeepDrill, SPLASH, SHIRAZ).[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Complementary VST imaging noted via GAMA.[^raw]
- [VIKING](../entities/viking.md) — Complementary VISTA near-IR imaging noted via GAMA.[^raw]
- [GALEX](../entities/galex.md) — Complementary UV imaging noted via GAMA.[^raw]
- [WISE](../entities/wise.md) — Complementary mid-IR imaging noted via GAMA.[^raw]
- **DUNES$^2$** (`entities/dunes2`, candidate) — Collaborating UKIRT/WFCAM near-IR survey covering E-COSMOS, DEEP2-F3, and ELAIS-N1.[^raw]
- **DeepCos** (`entities/deepcos`, candidate) — Collaborating UKIRT/CFHT $J$- and $K$-band survey targeting $J_{\rm AB} = 23.7$ over $\sim 11\,\mathrm{deg}^2$.[^raw]
- **SPLASH** (`entities/splash`, candidate) — Spitzer Large Area Survey with Hyper Suprime-Cam in the UD fields.[^raw]
- **SHIRAZ** (`entities/shiraz`, candidate) — Spitzer Coverage of the HSC-Deep with IRAC for Z-studies ($\sim 500$ hours).[^raw]
- [Prime Focus Spectrograph (PFS)](../entities/pfs.md) — Upcoming Subaru spectroscopic instrument using HSC-SSP and DeepCos for target selection.[^raw]

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Coadd PSF modeling improved via fifth-order Lanczos warping, reducing fractional PSF size residuals to $\sim 0.1\%$, alongside $i$-band seeing constraints for weak-lensing shapes.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Improved in D/UD fields by combining HSC optical $grizy$ photometry with $U$-band (CLAUDS), near-IR (DUNES$^2$, DeepCos), and Spitzer IRAC data.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Derived from the DUNES$^2$ + CLAUDS + HSC $U$-to-$K$ band-merged catalog, focusing on the massive end and $z \sim 3$ galaxies.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Motivating science case for precise $i$-band galaxy shape measurements in the Wide layer (though PDR3 withholds detailed shape catalogs).[^raw]

## Limitations & Caveats
- The processing pipeline is not optimized for crowded stellar fields.[^raw]
- An implementation error in FGCM produced spatially varying photometric zero-point offsets at the few-percent level across the survey footprint, requiring empirical post-correction via stellar-sequence color-color regression.[^raw]
- Detailed galaxy shape measurements are withheld from PDR3 (as in PDR2) because the shapes are not suitable for science; a separate shape catalog from a newer internal release is planned.[^raw]
- Deblended images (`heavyFootprint`) are not included in the initial PDR3 release (planned for August 2022).[^raw]
- Deep and UltraDeep observations were halted at $\sim 80\%$ of their originally planned integration times, and Wide $izy$ exposures were reduced from 6 to 5 dithers ($\sim 0.1\,\mathrm{mag}$ shallower), to recover from weather, telescope, and seismic time losses.[^raw]
- Extended wings of bright stars and galaxies still cause false detections and measurement failures under global sky subtraction alone, necessitating separate local-sky and global-sky coadd products.[^raw]

## Key Figures
- `0h_lowres.eps` — Wide and Deep/UltraDeep sky coverage map in the $0^{\mathrm{h}}$ region (part of Figure 1) overlaid on the Galactic extinction map, shaded by number of observed filters.[^raw]
- `12h_lowres.eps` — Wide and Deep/UltraDeep sky coverage map in the $12^{\mathrm{h}}$ region (part of Figure 1) overlaid on the Galactic extinction map.[^raw]
- `input_counts_lowres.eps` — Illustration of the change in dithering strategy (6 vs. 5 dithers) across the survey footprint.[^raw]
- `artifactSizesExample.eps`, `astrometry_lowres.eps`, `cmodel_ellipse_lowres.eps`, `cosmos1_lowres.eps`, `cosmos2_lowres.eps`, `cosmos_nobj.eps`, `depth.eps`, `fig1_ghost.eps`, `fig2_profile.eps`, `fig4_masksize_rev.eps`, `hsc_pdr3_fgcm_mobs_mref_g_lowres.eps`, `hsc_pdr3_fgcm_mobs_mref_z_lowres.eps` — Additional figures present in the raw directory (captions occur in sections truncated from the provided text).[^raw]

[^raw]: Aihara, Hiroaki (2022). "Third data release of the Hyper Suprime-Cam Subaru Strategic Program." 2022PASJ...74..247A.
