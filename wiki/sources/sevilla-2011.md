---
type: Source
title: "The Dark Energy Survey Data Management System"
description: "Architecture, processing pipelines, and Data Challenge validation of the Dark Energy Survey Data Management (DESDM) system for reducing DECam exposures into science-ready catalogs."
tags: ["cosmology", "data-management", "survey-pipelines"]
aliases: ["2011arXiv1109.6741S", "1109.6741"]
bibcode: "2011arXiv1109.6741S"
arxiv: "1109.6741"
doi: "10.48550/arXiv.1109.6741"
year: 2011
first_author: "Sevilla, I."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011arXiv1109.6741S"
sources:
  - id: "raw"
    resource: "../../raw/2011arXiv1109.6741S"
    title: "The Dark Energy Survey Data Management System"
    author: "human:sevilla"
    last_modified: "2011-01-01T00:00:00Z"
---

# Sevilla (2011): The Dark Energy Survey Data Management System

## Summary
The Dark Energy Survey Data Management (DESDM) system is an NCSA-led, scalable data transfer, processing, archiving, and distribution infrastructure built to reduce raw observations from the 74-CCD Dark Energy Camera (DECam) on the Blanco telescope into science-ready images and object catalogs.[^raw] Designed to support a 5000 sq deg southern-sky survey of 300 million galaxies up to $z = 1.4$ over 525 nights across 5 years (starting Fall 2012), DESDM handles nightly detrending, astrometric and photometric calibration, off-season image coaddition with PSF homogenization, multi-band cataloging, and specialized downstream pipelines for photometric redshifts, weak lensing shear, difference imaging, and survey masks.[^raw]

The pipeline is validated through automated in-built Quality Assurance (QA) modules, tests on real Blanco Cosmology Survey imagery, and end-to-end Data Challenges (DCs) that feed simulated galaxy and star catalogs through atmospheric and instrumental image simulators.[^raw] As of August 2011, DESDM was meeting science requirements in astrometry, photometry, and depth in Data Challenge testing, with ongoing improvements to completeness and star-galaxy separation at faint magnitudes ahead of final acceptance testing.[^raw]

## Key Claims & Measurements
- **Survey footprint and sample:** 5000 square degrees of the southern hemisphere sky, recording positions and shapes for 300 million galaxies up to $z = 1.4$ over 525 nights during a 5-year period starting in Fall 2012.[^raw]
- **Nightly data volume and transfer:** $\mathcal{O}(1\ \mathrm{TB})$ of raw data per night in the overall budget, with $\sim 360$ exposures per night ($\sim 300$ science exposures and $\sim 60$ calibration images) totaling $\sim 300\ \mathrm{GB}$ transferred at $\sim 100\ \mathrm{Mbps}$ in less than 18 hours from the telescope site to NCSA.[^raw]
- **Single-exposure format:** Each $\sim 100\ \mathrm{s}$ DECam science exposure produces a FITS file slightly under $1\ \mathrm{GB}$ containing 62 science CCD images covering 3 square degrees.[^raw]
- **Coadd tiling:** Overlapping single-epoch images are remapped onto $1^\circ \times 1^\circ$ sky tiles (one coadded image per band per tile) using SWarp.[^raw]
- **Photometric and astrometric QA requirements:** Data Challenge QA requires photometric bias relative to truth values to remain below $0.02\ \mathrm{mag}$ up to the band magnitude limit ($\sim 24$), and astrometric residuals to satisfy a Gaussian fit with $\sigma < 100\ \mathrm{milliarcseconds}$.[^raw]
- **Data Challenge cadence and scale:** Simulated test runs span from a single $0.6\ \mathrm{deg}^2$ tile up to $200\ \mathrm{deg}^2$ ($\sim 10$ nights of observations), with large DCs every 6 months and small-sample developer feedback cycles every 2 weeks.[^raw]

## Key Equations & Formalism
- **CCD crosstalk correction:**
  $$I_{CCD\_i}(x,y) = \sum_{CCD\_j} \alpha_{ij}I_{CCD\_j}(x,y)$$
  where $I_{CCD\_i}(x,y)$ is the pixel image of CCD $i$ and $\alpha_{ij}$ is the crosstalk coefficient giving the fraction of image $j$ appearing in image $i$.[^raw]
- **Photometric calibration equation:**
  $$m_{inst}-m_{std} = a_{CCD}+b_{CCD}(color-color_0)+kX$$
  where $m_{inst}=-2.5\log(\mathrm{counts}/\mathrm{sec})$ is the instrumental magnitude, $m_{std}$ is the standard calibration-star magnitude, $a_{CCD}$ is the CCD photometric zeropoint, $b_{CCD}$ is the instrumental color term, and $k$ is the atmospheric extinction coefficient at airmass $X$.[^raw]
- **PSF homogenization kernel minimization:**
  $$\chi^2 = \lvert \Psi - \sum_{l}Y_l(x_i)\kappa_l\ast\Psi_{median} \rvert^2$$
  where $\Psi$ is the single-epoch image PSF, $\Psi_{median}$ is the target circular Moffat PSF with FWHM equal to the median seeing of the contributing exposures, $Y_l(x_i)$ are polynomial basis functions in focal-plane $x$-$y$ coordinates, and $\kappa_l$ are the fitted homogenization kernel elements.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $I_{CCD\_i}(x,y)$ | Image intensity of CCD $i$ at pixel $(x,y)$ | counts (ADU) |
| $\alpha_{ij}$ | Crosstalk coefficient between CCD $j$ and CCD $i$ | dimensionless |
| $m_{inst}$ | Instrumental magnitude ($-2.5\log(\mathrm{counts}/\mathrm{sec})$) | mag |
| $m_{std}$ | Standard magnitude of calibration reference star | mag |
| $a_{CCD}$ | CCD-dependent photometric zeropoint | mag |
| $b_{CCD}$ | CCD-dependent instrumental color term | dimensionless |
| $k$ | Atmospheric extinction coefficient | mag / airmass |
| $X$ | Airmass along observation line of sight | dimensionless |
| $\Psi$ | Single-epoch point spread function (PSF) | normalized flux profile |
| $\Psi_{median}$ | Target circular Moffat PSF at median seeing FWHM | normalized flux profile |
| $\kappa_l$ | PSF homogenization convolution kernel basis element | dimensionless |
| $Y_l(x_i)$ | Spatial polynomial basis element in $x$-$y$ coordinates | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — Target wide-field optical imaging survey and time-domain supernova survey for which DESDM is built.[^raw]
- [DECam](../entities/decam.md) — 74-CCD camera (62 science CCDs per exposure) on the Blanco telescope producing raw FITS exposures.[^raw]
- [SExtractor](../entities/sextractor.md) — Source extraction, deblending, aperture/model photometry, and `CLASS_STAR` star-galaxy separation in both nightly astrometry and coadd cataloging.[^raw]
- [BPZ](../entities/bpz.md) — Template-fitting photometric redshift benchmark contrasted with DESDM's default neural-network photo-$z$ estimator.[^raw]
- [SCAMP](../entities/scamp.md) — Astrometric calibration and optical distortion fitting against celestial reference stars.[^raw]
- [SWarp](../entities/swarp.md) — Single-epoch image remapping onto $1^\circ \times 1^\circ$ tiles and coaddition.[^raw]
- [PSFEx](../entities/psfex.md) — Spatially varying PSF modeling during nightly processing for homogenization and cataloging.[^raw]
- [Mangle](../entities/mangle.md) — Offline polygon-based survey mask generation tracking depth, color terms, and bright-star masking.[^raw]
- **TRILEGAL** (`entities/trilegal`, candidate) — Milky Way stellar population model combined with $N$-body galaxy catalogs in Data Challenge image simulations.[^raw]
- **Blanco Cosmology Survey** (`entities/blanco-cosmology-survey`, candidate) — Real imaging dataset used to test and develop DESDM reduction algorithms prior to DES first light.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary survey project and collaboration.[^raw]
- [DECam](../entities/decam.md) — Survey camera at the Blanco telescope.[^raw]
- [SExtractor](../entities/sextractor.md) — Core source detection and photometry code.[^raw]
- [BPZ](../entities/bpz.md) — Template-fitting photometric redshift code.[^raw]
- [DESDM](../entities/desdm.md) — The Dark Energy Survey Data Management system.[^raw]
- [SCAMP](../entities/scamp.md) — Astrometric calibration software.[^raw]
- [SWarp](../entities/swarp.md) — Image remapping and coaddition software.[^raw]
- [PSFEx](../entities/psfex.md) — PSF modeling software.[^raw]
- [Mangle](../entities/mangle.md) — Polygon survey mask software.[^raw]
- **TRILEGAL** (`entities/trilegal`, candidate) — Milky Way star catalog model for Data Challenges.[^raw]
- **Blanco Cosmology Survey** (`entities/blanco-cosmology-survey`, candidate) — Pre-DES real-data testbed.[^raw]

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — CCD crosstalk, bias/flat-field/fringing detrending, PSF modeling, PSF homogenization for coadds, and dedicated PSF interpolation for weak lensing.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Neural-network estimation from 10 aperture magnitudes across 5 bands versus template-fitting methods, validated in Data Challenges.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing shape-measurement requirements, preferring multi-exposure single-epoch fitting over coaddition.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Overarching DES science driver to constrain cosmic acceleration.[^raw]

## Limitations & Caveats
- **Coadd color terms:** Spatially varying CCD color terms are straightforward to apply in single-epoch images but are difficult to combine in coadded images; a solution was still under implementation.[^raw]
- **PSF discontinuities in coadds:** Varying atmospheric seeing across exposures causes discontinuous PSF jumps in coadded images unless PSF homogenization is applied.[^raw]
- **Weak lensing vs. coaddition:** The Weak Lensing Science Working Group requires no coaddition at all for shape measurements, extracting shear jointly from single-epoch exposures instead.[^raw]
- **Faint-end completeness and star-galaxy separation:** As of August 2011 testing, completeness and star-galaxy separation met requirements only at shallower magnitudes, with improvements ongoing.[^raw]
- **Pre-operations validation stage:** All performance results reflect Data Challenge simulations and Blanco Cosmology Survey tests prior to final acceptance testing and Fall 2012 science operations.[^raw]

## Key Figures
- `esquema_desdm.eps` — Schematic diagram of the main data flow and functions of the DES Data Management system (transfer, HPC processing, archiving, and distribution).[^raw]
- `exposure.eps` — Simulated single 62-CCD DECam exposure covering 3 square degrees.[^raw]
- `photoz.eps` — Color plot comparing photometric redshift estimates against true redshifts for a Data Challenge galaxy catalog.[^raw]
- `photometry.eps` — Data Challenge QA test showing photometric bias relative to truth values against the $< 0.02\ \mathrm{mag}$ requirement up to magnitude $\sim 24$.[^raw]
- `astrometry.eps` — Data Challenge QA test showing astrometric residuals against the Gaussian $\sigma < 100\ \mathrm{milliarcseconds}$ requirement.[^raw]

[^raw]: Sevilla, I. (2011). "The Dark Energy Survey Data Management System." 2011arXiv1109.6741S.
