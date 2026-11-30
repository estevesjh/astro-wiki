---
type: Source
title: "The Dark Energy Survey Image Processing Pipeline"
description: "Documents the Dark Energy Survey Data Management (DESDM) image processing pipelines—covering preprocessing, nightly First Cut and seasonal Final Cut single-epoch reductions, supernova difference imaging, and Multi-Epoch coaddition and catalog generation—for DES Y1–Y3 and DR1."
tags: ["survey-pipelines", "image-processing", "photometry"]
aliases: ["2018PASP..130g4501M", "1801.03177"]
bibcode: "2018PASP..130g4501M"
arxiv: "1801.03177"
doi: "10.1088/1538-3873/aab4ef"
year: 2018
first_author: "Morganson, E."
journal: "PASP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:57Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASP..130g4501M"
sources:
  - id: "raw"
    resource: "../../raw/2018PASP..130g4501M"
    title: "The Dark Energy Survey Image Processing Pipeline"
    author: "human:morganson"
    last_modified: "2018-01-01T00:00:00Z"
---

# Morganson (2018): The Dark Energy Survey Image Processing Pipeline

## Summary

The Dark Energy Survey (DES) is a five-year optical imaging campaign using the 570-Megapixel, $3\,\mathrm{deg}^2$ Dark Energy Camera (DECam) on the Blanco 4-m telescope at CTIO to investigate cosmic acceleration via weak gravitational lensing, galaxy cluster counts, large-scale galaxy clustering (including BAO), and Type Ia supernovae.[^raw] DES conducts a $\sim 5000\,\mathrm{deg}^2$ wide-area survey in five bands ($g, r, i, z, Y$) to $\sim 24$th magnitude and a $\sim 27\,\mathrm{deg}^2$ time-domain supernova survey across 10 fields in four bands ($g, r, i, z$).[^raw] Exposures are transferred within minutes from CTIO through NOAO to NCSA for automated processing by the DES Data Management (DESDM) system.[^raw]

DESDM splits single-epoch processing into two modes built on `Astromatic` (`SExtractor`, `PSFEx`, `SCAMP`, `SWarp`) and `HOTPANTS`: a nightly First Cut pipeline that evaluates image quality and depth within 10–24 hours so failed fields can be re-queued, and a seasonal Final Cut reprocessing using refined calibrations and uniform algorithms.[^raw] Supernova exposures receive higher queue priority and undergo nightly difference imaging against template images for transient detection.[^raw] Downstream Multi-Epoch processing coadds Final Cut images, constructs `Mangle` spatial depth maps, builds Multi-Epoch Data Structure (MEDS) postage stamps, and runs multi-epoch, multi-object fitting (MOF), Metacalibration weak-lensing shear measurement, and template-fitting photometric redshifts.[^raw]

The pipeline described here was first applied to the cumulative Y1–Y3 dataset supporting DES DR1, shifting from an originally planned yearly release cadence to bi-annual releases so scientific feedback can be folded into pipeline updates.[^raw]

## Key Claims & Measurements

- **Survey footprint and depth:** The wide-area survey covers $\sim 5000\,\mathrm{deg}^2$ of the southern Galactic cap—overlapping SDSS Stripe 82 and $\sim 2500\,\mathrm{deg}^2$ of the South Pole Telescope footprint—with a median seeing of $\sim 0\farcs99$, $\sim 24$th magnitude depth, and an RMS spread of $\pm 0.09$ mag in nominal $10\sigma$ limiting magnitudes.[^raw]
- **Supernova cadence:** Ten supernova fields (8 shallow, 2 deep, totaling $\sim 27\,\mathrm{deg}^2$) are observed every 7 days or whenever seeing exceeds $1\farcs1$, targeting 120 visits per field.[^raw]
- **DECam focal-plane performance:** DECam has 62 science CCDs ($2048 \times 4096$ pixels each, 2 amplifiers per CCD, 6 pre-scan and 50 overscan pixels per row, 250 kHz readout in 17 s, active area $\sim 2.7\,\mathrm{deg}^2$), with pixel scale varying smoothly from $0\farcs2636$ at the center to $0\farcs2626$ at the $1.1^\circ$ edge.[^raw] Excluding failed CCD 61, temporarily inactive CCD 2 (Nov 2013–Dec 2016), and CCD 31 Amplifier A leaves 59.5 or 60.5 usable science CCDs.[^raw]
- **Exposure times:** Wide-area exposures are 90 s in $g, r, i, z$ (goal: 10 exposures, 900 s total) and 45 s in $Y$ (changed to 90 s in Y4; 450 s total).[^raw] Shallow supernova exposures are 175 s ($g$), 150 s ($r$), 200 s ($i$), and $200 \times 2$ s ($z$); deep supernova exposures are $200 \times 3$ s ($g$), $400 \times 3$ s ($r$), $360 \times 5$ s ($i$), and $330 \times 11$ s ($z$).[^raw]
- **Processing latency and calibration:** First Cut typically completes within 10 hours of observation (and evaluates quality within 24 hours), achieving a rough photometric calibration of $\approx 5\%$ RMS scatter prior to full FGCM zeropoint assignment.[^raw]
- **Data volume and compute:** Over the first four years (through 2017 June 15), DES acquired 67,130 wide-area (1,510 h) and 9,571 supernova (680 h) exposures toward survey totals of $\sim 85,000$ and $\sim 12,000$ exposures.[^raw] Losslessly compressed raw exposures average 0.47 GB ($\sim 2\times$ compression), totaling 36 TB of raw science data, 128 TB with calibrations, 1.0 PB of processed products, a 36 TB processing database, and a 17 TB science release database (Oracle RAC 12c).[^raw] Reprocessing requires $\sim 500{,}000$ core hours for wide-area data, $600{,}000$ core hours for supernova difference imaging, $200{,}000$ core hours for 10,346 coadded tiles, and $\sim 2$ million core hours total.[^raw]
- **MEDS postage-stamp sizing:** MEDS stamp side lengths are set by rounding `FLUX_RADIUS` up to the next integer multiple of 16 pixels, typically yielding 32 or 48 pixels.[^raw]

## Key Equations & Formalism

*(Note: The middle sections of the provided LaTeX source are truncated; only quantitative relations explicitly stated in the available text are summarized below.)*

- **Wide-area total survey exposure time:**
  $$T_{\mathrm{exp}, b} = N_{\mathrm{exp}, b}\, t_{\mathrm{single}, b}$$
  giving $900\,\mathrm{s}$ in $b \in \{g, r, i, z\}$ ($10 \times 90\,\mathrm{s}$) and $450\,\mathrm{s}$ in $Y$.[^raw]
- **MEDS postage-stamp sizing:**
  $$N_{\mathrm{pix}} = 16 \left\lceil \frac{\texttt{FLUX\_RADIUS}}{16} \right\rceil$$
  where $\texttt{FLUX\_RADIUS}$ is the `SExtractor` half-light radius in pixels, typically producing $N_{\mathrm{pix}} = 32$ or $48$ pixels.[^raw]
- **Metacalibration shear response:**
  $$\mathbf{R} = \frac{\partial \mathbf{e}}{\partial \boldsymbol{\gamma}}$$
  measured by applying small artificial shears directly to MEDS postage stamps and evaluating the resulting derivative of galaxy ellipticity $\mathbf{e}$ with respect to gravitational shear $\boldsymbol{\gamma}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, Y$ | DES wide-area optical/near-IR passbands | filter bands |
| $u, VR, N964$ | Supplemental DECam filters outside main DES survey | filter bands |
| $\mathrm{S/N}$ | Signal-to-noise ratio for $10\sigma$ limiting magnitude | dimensionless |
| $\mathrm{FWHM}$ | Point-spread function full width at half maximum | arcsec |
| $t_{\rm eff}$ | Effective exposure time stored in `Mangle` depth maps | s |
| $\texttt{FLUX\_RADIUS}$ | `SExtractor` half-light radius used to size MEDS stamps | pixels |
| $N_{\rm pix}$ | MEDS postage-stamp side length (multiple of 16) | pixels |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — primary imaging survey ($\sim 5000\,\mathrm{deg}^2$ wide-area and $\sim 27\,\mathrm{deg}^2$ supernova fields).[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — 570-Megapixel prime-focus camera on the Blanco 4-m telescope at CTIO.[^raw]
- [SExtractor](../entities/sextractor.md) — source detection, segmentation maps, and `FLUX_RADIUS` measurement.[^raw]
- [Metacalibration](../entities/metacalibration.md) — shear-response calibration applied to MEDS postage stamps.[^raw]
- [PSFEx](../entities/psfex.md) — local PSF modeling on single-epoch and coadded images.[^raw]
- [SCAMP](../entities/scamp.md) — astrometric calibration within the `Astromatic` suite.[^raw]
- [SWarp](../entities/swarp.md) — image resampling and coaddition into Multi-Epoch tiles.[^raw]
- **HOTPANTS** (`entities/hotpants`, candidate) — difference imaging for nightly supernova transient detection.[^raw]
- [Mangle](../entities/mangle.md) — spherical-polygon masking and spatial depth-map construction.[^raw]
- **MEDS** (`entities/meds`, candidate) — Multi-Epoch Data Structure postage stamps, weight/mask/segmentation maps, and PSF models.[^raw]
- **Multi-Object Fitting (MOF)** (`entities/mof`, candidate) — joint friends-of-friends deblended stellar/galaxy photometry and morphology on MEDS.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — primary survey documented in this paper.[^raw]
- [DES Year 1](../entities/des-y1.md) — earlier Y1A1 processing and Y1A1 GOLD catalog compared against the Y1–Y3 pipeline.[^raw]
- [DES Year 3](../entities/des-y3.md) — cumulative Y1–Y3 processing milestone underlying DES DR1.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — focal-plane hardware, readout, and CCD status.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 overlap and $z$-band comparison.[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — $\sim 2500\,\mathrm{deg}^2$ footprint overlap with DES.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — contemporary wide-field optical survey.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — contemporary weak-lensing optical survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — contemporary deep optical imaging survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future 10-year survey for which DESDM serves as a pathfinder.[^raw]
- [DES Data Management (DESDM)](../entities/desdm.md) — NCSA-based data reduction, database, and archive system.[^raw]
- **DES DR1** (`entities/des-dr1`, candidate) — first public DES data release built on this pipeline.[^raw]
- **ObsTac** (`entities/obstac`, candidate) — automated mountain-top observation scheduler.[^raw]
- **SISPI** (`entities/sispi`, candidate) — camera control and exposure transfer system.[^raw]

## Concepts Covered

- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — crosstalk, bias, bad-pixel masking, pixel nonlinearity, flat-fielding, and `PSFEx` modeling.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing ellipticity and shear estimation via `Metacalibration` on MEDS stamps.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — template-fitting photo-$z$ afterburner applied to MOF/coadd catalogs.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — one of the four core DES cosmological probes.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — large-scale galaxy clustering probe of DES.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — overarching science driver for cosmic acceleration measurements.[^raw]

## Limitations & Caveats

- **Truncated source text:** The middle sections of the provided LaTeX source (covering detailed preprocessing, First Cut, Final Cut, and Supernova difference imaging) are truncated, and the exact numerical values of the `\maglimseg`–`\maglimsey` limiting-magnitude macros are not expanded in the excerpt.[^raw]
- **Focal-plane hardware losses:** CCD 61 failed in 2012, CCD 2 was non-functional from November 2013 to December 2016, and Amplifier A of CCD 31 exhibits unpredictable, time-variable gain, leaving 59.5 or 60.5 usable science CCDs.[^raw]
- **Preliminary First Cut zeropoints:** Single-epoch First Cut photometric calibration has $\approx 5\%$ RMS scatter; science-grade zeropoints require separate FGCM calibration.[^raw]
- **DR1 scope:** `Mangle` depth maps, MEDS, MOF, Metacalibration, and template-fitting photometric redshifts (still under active development) are excluded from DR1 and slated for later release.[^raw]
- **Release cadence:** Yearly internal data releases proved too fast to incorporate collaboration feedback, requiring a shift to bi-annual releases.[^raw]

## Key Figures

- `dr1_bandpass.pdf` — DES $g, r, i, z, Y$ standard bandpasses including atmospheric transmission and instrumental response.[^raw]
- `des_footprint_mbtpq.pdf` — Equal-area McBryde-Thomas flat-polar quartic projection of the $5000\,\mathrm{deg}^2$ wide-area footprint, 8 shallow SN fields, and 2 deep SN fields.[^raw]
- `DESDM-flow.pdf` — Schematic of the DESDM pipeline from SISPI/DTS delivery through Single Epoch (First Cut / Final Cut), Supernova, and Multi-Epoch processing.[^raw]
- `DECam_chips.pdf` — DECam 62-CCD focal-plane layout highlighting inactive CCDs 2 and 61 and CCD 31 Amplifier A.[^raw]
- `Calib-diagram.pdf` — Diagram of the Preprocessing steps (masking, crosstalk, bias, nonlinearity, and flat-fielding).[^raw]
- `DESfilters.pdf`, `DESfootprint.pdf`, `FIRSTCUT.png`, `FIRSTCUT_CELL.pdf`, `SN-diagram.pdf`, `Y3A2passes.pdf`, `deep.pdf`, `wide.pdf` — Additional figures present in the raw directory whose descriptions fall within the truncated middle sections of the source text.[^raw]

[^raw]: Morganson, E. (2018). "The Dark Energy Survey Image Processing Pipeline." 2018PASP..130g4501M.
