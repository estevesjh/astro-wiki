---
type: Entity
title: "Dark Energy Survey Data Management (DESDM)"
description: "Automated, HPC-enabled data transfer, image processing, calibration, coaddition, and catalog production pipeline built at NCSA for DECam and Dark Energy Survey observations."
tags: ["code", "survey-pipelines"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:24Z }
sources:
  - id: "abbott-2021"
    resource: "../sources/abbott-2021.md"
    title: "The Dark Energy Survey Data Release 2"
    author: "human:abbott-t-m-c"
    last_modified: 2021-01-01T00:00:00Z
  - id: "anbajagane-2025a"
    resource: "../sources/anbajagane-2025a.md"
    title: "The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "desai-2012"
    resource: "../sources/desai-2012.md"
    title: "The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release"
    author: "human:desai-s"
    last_modified: 2012-01-01T00:00:00Z
  - id: "drlica-wagner-2018"
    resource: "../sources/drlica-wagner-2018.md"
    title: "Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology"
    author: "human:drlica-wagner-a"
    last_modified: 2018-01-01T00:00:00Z
  - id: "melchior-2015"
    resource: "../sources/melchior-2015.md"
    title: "Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data"
    author: "human:melchior-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "mohr-2012"
    resource: "../sources/mohr-2012.md"
    title: "The Dark Energy Survey data processing and calibration system"
    author: "human:mohr-joseph-j"
    last_modified: 2012-01-01T00:00:00Z
  - id: "morganson-2018"
    resource: "../sources/morganson-2018.md"
    title: "The Dark Energy Survey Image Processing Pipeline"
    author: "human:morganson-e"
    last_modified: 2018-01-01T00:00:00Z
  - id: "sevilla-2011"
    resource: "../sources/sevilla-2011.md"
    title: "The Dark Energy Survey Data Management System"
    author: "human:sevilla-i"
    last_modified: 2011-01-01T00:00:00Z
---

# Dark Energy Survey Data Management (DESDM)

## Overview
The Dark Energy Survey Data Management (**DESDM**) system is an automated, high-performance computing (HPC) data transfer, processing, calibration, archiving, and distribution infrastructure led by NCSA to reduce raw optical and near-infrared exposures from the [Dark Energy Camera (DECam)](../entities/decam.md) on the Blanco 4-m telescope at CTIO into science-ready images and object catalogs.[^sevilla-2011][^mohr-2012][^morganson-2018] Originally architected and tested on the **Blanco Cosmology Survey (BCS)** (`entities/bcs`, candidate) prior to [Dark Energy Survey (DES)](../entities/des.md) first light, DESDM scales from nightly exposure transfer—moving data from CTIO through NOAO to NCSA within minutes—through seasonal single-epoch reductions, difference imaging, multi-epoch coaddition, and multi-band catalog generation.[^sevilla-2011][^desai-2012][^morganson-2018]

Across the lifetime of [DES](../entities/des.md), DESDM produced the single-epoch (`FINALCUT`) and multi-epoch (`COADD`) reductions underlying Science Verification (SV), [DES Year 1](../entities/des-y1.md) (Y1A1), [DES Year 3](../entities/des-y3.md) / DR1, and DES Data Release 2 (DR2, spanning all six years of Y1–Y6 observations).[^melchior-2015][^drlica-wagner-2018][^morganson-2018][^abbott-2021] Beyond the nominal DES footprint, the same NCSA pipeline has been applied to uniformly reduce public [DECam](../entities/decam.md) community exposures across the northern Galactic cap for [DELVE](../entities/delve.md) EDR3 and the **DECADE** (`entities/decade`, candidate) weak-lensing shape catalog.[^anbajagane-2025a]

## Key Facts
- **Subtype:** code (data-management and image-processing pipeline)[^sevilla-2011][^morganson-2018]
- **Domain:** Survey image processing, astrometric and photometric calibration, coaddition, and catalog generation[^mohr-2012][^morganson-2018]
- **Core Pipeline Stages:**
  - **Nightly First Cut & Seasonal Final Cut:** Single-epoch CCD detrending (overscan, crosstalk, bias, dome flats, fringe, pupil-ghost corrections), PSF modeling, and astrometric/photometric calibration.[^melchior-2015][^morganson-2018][^abbott-2021]
  - **Astrometric & Photometric Calibration:** Internal and external astrometric alignment via **SCAMP** (`entities/scamp`, candidate) anchored to **USNO-B** (`entities/usno-b`, candidate), **UCAC4** (`entities/ucac4`, candidate), [2MASS](../entities/2mass.md), or [Gaia](../entities/gaia.md) DR2, paired with zero-point calibration via stellar locus regression or the **Forward Global Calibration Method (FGCM)** (`entities/fgcm`, candidate).[^desai-2012][^mohr-2012][^melchior-2015][^abbott-2021]
  - **PSF Modeling & Coaddition:** Spatial PSF modeling with **PSFEx** (`entities/psfex`, candidate), optional PSF homogenization (**PSFnormalize** (`entities/psfnormalize`, candidate)), and image resampling/coaddition with **SWarp** (`entities/swarp`, candidate) onto sky tiles.[^sevilla-2011][^mohr-2012][^morganson-2018][^abbott-2021]
  - **Cataloging & Downstream Products:** Source detection and model-fitting photometry (`DET_MODEL`, `SPREAD_MODEL`) with [SExtractor](../entities/sextractor.md), **MEDS** (`entities/meds`, candidate) postage stamps for **Multi-Object Fitting (MOF)** (`entities/mof`, candidate) and [Metacalibration](../entities/metacalibration.md), difference imaging with **HOTPANTS** (`entities/hotpants`, candidate) for supernova fields, and survey geometry masks via **Mangle** (`entities/mangle`, candidate) and [HEALPix](../entities/healpix.md).[^sevilla-2011][^mohr-2012][^morganson-2018]
- **Scale & Data Volume:** Designed for $\sim 5000\ \mathrm{deg}^2$ `grizY` imaging and $\sim 27$–$30\ \mathrm{deg}^2$ time-domain supernova fields, delivering a DR2 coadd catalog of $\sim 691$ million objects and subsequently reducing $5{,}412\ \mathrm{deg}^2$ of public northern Galactic cap [DECam](../entities/decam.md) data ($107$ million **DECADE** (`entities/decade`, candidate) galaxies).[^mohr-2012][^morganson-2018][^abbott-2021][^anbajagane-2025a]

## Relevance
DESDM serves as the foundational reduction backbone for [DES](../entities/des.md) cosmological analyses—including [Cosmic Shear](../concepts/cosmic-shear.md), [Cluster Cosmology](../concepts/cluster-cosmology.md), large-scale galaxy clustering, and Type Ia supernovae—ensuring uniform detrending, astrometric registration, PSF characterization, and multi-band photometry across thousands of square degrees.[^mohr-2012][^morganson-2018][^abbott-2021] Its modular wrapping of community astrometric/photometric codes alongside custom HPC orchestration and **MEDS** (`entities/meds`, candidate) postage-stamp packaging enabled precision weak-lensing shear calibration (via [Metacalibration](../entities/metacalibration.md)) and optical cluster finding (via [redMaPPer](../entities/redmapper.md)) from early SV pathfinder studies through DR2 and non-DES [DECam](../entities/decam.md) surveys such as [DELVE](../entities/delve.md) and **DECADE** (`entities/decade`, candidate).[^melchior-2015][^morganson-2018][^anbajagane-2025a]

## Related
- [Dark Energy Survey (DES)](../entities/des.md) — Primary $5000\ \mathrm{deg}^2$ wide-field and supernova survey served by DESDM[^mohr-2012][^morganson-2018][^abbott-2021]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Prime-focus 62-science-CCD camera on the Blanco 4-m telescope whose exposures DESDM reduces[^sevilla-2011][^mohr-2012][^abbott-2021]
- [DES Year 1](../entities/des-y1.md) — Y1A1 `FINALCUT` and `COADD` products produced by DESDM and refined into Y1A1 GOLD[^drlica-wagner-2018]
- [DES Year 3](../entities/des-y3.md) — Y1–Y3 cumulative DESDM processing milestone underlying DES DR1[^morganson-2018]
- [DELVE](../entities/delve.md) — Northern Galactic cap [DECam](../entities/decam.md) survey (EDR3) uniformly reduced with DESDM[^anbajagane-2025a]
- **DECADE** (`entities/decade`, candidate) — $107$-million-galaxy weak-lensing shape catalog built from DESDM-reduced public [DECam](../entities/decam.md) imaging[^anbajagane-2025a]
- **Blanco Cosmology Survey (BCS)** (`entities/bcs`, candidate) — $\sim 80\ \mathrm{deg}^2$ Mosaic2 precursor dataset used to develop and test DESDM algorithms[^sevilla-2011][^desai-2012][^mohr-2012]
- [SExtractor](../entities/sextractor.md) — Core source detection, `SPREAD_MODEL` star-galaxy classification, and photometry engine within DESDM[^sevilla-2011][^mohr-2012][^abbott-2021]
- **PSFEx** (`entities/psfex`, candidate) — Single-epoch and coadd PSF modeling tool integrated into DESDM[^sevilla-2011][^mohr-2012][^morganson-2018]
- **SCAMP** (`entities/scamp`, candidate) — Astrometric calibration module used across DESDM single-epoch and coadd stages[^sevilla-2011][^mohr-2012][^morganson-2018]
- **SWarp** (`entities/swarp`, candidate) — Image resampling and coaddition engine used for DESDM tile construction[^sevilla-2011][^drlica-wagner-2018][^abbott-2021]
- [Metacalibration](../entities/metacalibration.md) — Shear-response calibration applied to DESDM **MEDS** (`entities/meds`, candidate) postage stamps and **DECADE** (`entities/decade`, candidate) catalogs[^morganson-2018][^anbajagane-2025a]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Detector crosstalk, pupil-ghost, and spatially varying PSF modeling handled in DESDM detrending and calibration[^mohr-2012][^melchior-2015]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Downstream DESDM photo-$z$ estimation using neural networks (**ANNz** (`entities/annz`, candidate)) and template benchmarks ([BPZ](../entities/bpz.md))[^sevilla-2011][^desai-2012]

## Source History
- [sevilla-2011](../sources/sevilla-2011.md) — Documented the initial NCSA-led DESDM architecture, nightly/off-season pipelines, and Data Challenge validation using **TRILEGAL** (`entities/trilegal`, candidate) + $N$-body simulations and BCS[^sevilla-2011]
- [mohr-2012](../sources/mohr-2012.md) — Detailed DESDM HPC architecture, focal-plane `SCAMP` astrometry, `PSFEx`/`PSFnormalize` homogenization, `SExtractor` model-fitting photometry, and BCS validation[^mohr-2012]
- [desai-2012](../sources/desai-2012.md) — Applied the development DESDM pipeline to reduce and release the $\sim 80\ \mathrm{deg}^2$ $griz$ **Blanco Cosmology Survey (BCS)** (`entities/bcs`, candidate)[^desai-2012]
- [melchior-2015](../sources/melchior-2015.md) — Validated DESDM single-epoch detrending and coaddition on [DECam](../entities/decam.md) Science Verification imaging of four massive galaxy clusters[^melchior-2015]
- [morganson-2018](../sources/morganson-2018.md) — Provided the definitive pipeline paper for DES Y1–Y3 and DR1, covering First Cut, Final Cut, supernova difference imaging, and Multi-Epoch/MEDS processing[^morganson-2018]
- [drlica-wagner-2018](../sources/drlica-wagner-2018.md) — Described how DESDM Y1A1 `FINALCUT` and `COADD` products were refined into the Y1A1 GOLD cosmology catalog over $\sim 1800\ \mathrm{deg}^2$[^drlica-wagner-2018]
- [abbott-2021](../sources/abbott-2021.md) — Presented DES DR2 reductions across 6 years (Y1–Y6) over $\sim 5000\ \mathrm{deg}^2$, delivering $\sim 691$ million coadded objects with **FGCM** (`entities/fgcm`, candidate) and [Gaia](../entities/gaia.md) DR2 calibration[^abbott-2021]
- [anbajagane-2025a](../sources/anbajagane-2025a.md) — Applied the DESDM pipeline at NCSA to $5{,}412\,\mathrm{deg}^2$ of public northern Galactic cap [DECam](../entities/decam.md) imaging for [DELVE](../entities/delve.md) EDR3 and the **DECADE** (`entities/decade`, candidate) shear catalog[^anbajagane-2025a]

[^abbott-2021]: The Dark Energy Survey Data Release 2. human:abbott-t-m-c. 2021.
[^anbajagane-2025a]: The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies. human:anbajagane-d. 2025.
[^desai-2012]: The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release. human:desai-s. 2012.
[^drlica-wagner-2018]: Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology. human:drlica-wagner-a. 2018.
[^melchior-2015]: Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data. human:melchior-p. 2015.
[^mohr-2012]: The Dark Energy Survey data processing and calibration system. human:mohr-joseph-j. 2012.
[^morganson-2018]: The Dark Energy Survey Image Processing Pipeline. human:morganson-e. 2018.
[^sevilla-2011]: The Dark Energy Survey Data Management System. human:sevilla-i. 2011.
