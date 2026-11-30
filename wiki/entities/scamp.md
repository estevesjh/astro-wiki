---
type: Entity
title: "SCAMP"
description: "Astrometric and photometric calibration code in the Astromatic suite used for optical distortion fitting and multi-epoch alignment across wide-field imaging surveys."
tags: ["code", "image-processing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:42Z }
sources:
  - id: "abbott-2021"
    resource: "../sources/abbott-2021.md"
    title: "The Dark Energy Survey Data Release 2"
    author: "human:abbott-t-m-c"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hartley-2022"
    resource: "../sources/hartley-2022.md"
    title: "Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue"
    author: "human:hartley-w-g"
    last_modified: 2022-01-01T00:00:00Z
  - id: "hennig-2017"
    resource: "../sources/hennig-2017.md"
    title: "Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction"
    author: "human:hennig-c"
    last_modified: 2017-01-01T00:00:00Z
  - id: "heymans-2012"
    resource: "../sources/heymans-2012.md"
    title: "CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey"
    author: "human:heymans-catherine"
    last_modified: 2012-01-01T00:00:00Z
  - id: "jarvis-2016"
    resource: "../sources/jarvis-2016.md"
    title: "The DES Science Verification weak lensing shear catalogues"
    author: "human:jarvis-m"
    last_modified: 2016-01-01T00:00:00Z
  - id: "klein-2018"
    resource: "../sources/klein-2018.md"
    title: "A multicomponent matched filter cluster confirmation tool for eROSITA: initial application to the RASS and DES-SV data sets"
    author: "human:klein-m"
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
  - id: "oh-2018"
    resource: "../sources/oh-2018.md"
    title: "KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment"
    author: "human:oh-sree"
    last_modified: 2018-01-01T00:00:00Z
  - id: "sevilla-2011"
    resource: "../sources/sevilla-2011.md"
    title: "The Dark Energy Survey Data Management System"
    author: "human:sevilla-i"
    last_modified: 2011-01-01T00:00:00Z
  - id: "somboonpanyakul-2021"
    resource: "../sources/somboonpanyakul-2021.md"
    title: "The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters"
    author: "human:somboonpanyakul-taweewat"
    last_modified: 2021-01-01T00:00:00Z
  - id: "zuntz-2018"
    resource: "../sources/zuntz-2018.md"
    title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
    author: "human:zuntz-j"
    last_modified: 2018-01-01T00:00:00Z
---

# SCAMP

## Overview
**SCAMP** is an astrometric calibration software package within the `Astromatic` suite used to compute single-epoch, multi-epoch, and multi-band astrometric solutions and optical distortion models against external celestial reference catalogs.[^sevilla-2011][^morganson-2018][^zuntz-2018] Across wide-field optical surveys such as the [Dark Energy Survey (DES)](../entities/des.md), **SCAMP** operates downstream of [SExtractor](../entities/sextractor.md) object detection and upstream of **SWarp** (`entities/swarp`, candidate) image resampling and coaddition.[^sevilla-2011][^jarvis-2016][^abbott-2021]

Beyond astrometric registration, **SCAMP** has been extended for single-exposure focal-plane solutions incorporating differential refraction in **DES Data Management (DESDM)** (`entities/desdm`, candidate), and is also used for combined astrometric and photometric calibration of deep cluster imaging.[^mohr-2012][^oh-2018]

## Key Facts
- **Subtype:** code
- **Domain:** image-processing[^morganson-2018]
- **Pipeline Suite:** `Astromatic` suite, commonly paired with [SExtractor](../entities/sextractor.md), **PSFEx** (`entities/psfex`, candidate), and **SWarp** (`entities/swarp`, candidate).[^morganson-2018][^abbott-2021][^hartley-2022]
- **External Reference Catalogs:** [Gaia](../entities/gaia.md) DR2,[^abbott-2021] [2MASS](../entities/2mass.md),[^mohr-2012][^hennig-2017][^klein-2018][^zuntz-2018] **UCAC4** (`entities/ucac4`, candidate),[^melchior-2015][^zuntz-2018] and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md).[^oh-2018]
- **Measured Astrometric Precision (DES-SV):** $\sim 200\,\mathrm{mas}$ external scatter against [2MASS](../entities/2mass.md) on first pass and $20\,\mathrm{mas}$ internal RMS on second pass across [DECam](../entities/decam.md) Science Verification imaging.[^hennig-2017][^klein-2018]

## Relevance
Accurate astrometric registration from **SCAMP** underpins multi-epoch coadd construction, multi-band photometry, and weak-lensing shear pipelines across [DES](../entities/des.md) releases—from Science Verification and [DES Year 1](../entities/des-y1.md) through [DES Year 3](../entities/des-y3.md) Deep Fields and DES DR2.[^melchior-2015][^jarvis-2016][^zuntz-2018][^abbott-2021][^hartley-2022] In [CFHTLenS](../entities/cfhtlens.md), **SCAMP** and **SWarp** (`entities/swarp`, candidate) were also evaluated for the impact of astrometric and re-pixelisation choices on weak-lensing shape measurement.[^heymans-2012] Outside weak-lensing surveys, **SCAMP** provides astrometric calibration for optical follow-up of X-ray-selected clusters in the CHiPS and [MCMF](../entities/mcmf.md) programs and for deep cluster imaging in **KYDISC** (`entities/kydisc`, candidate).[^klein-2018][^oh-2018][^somboonpanyakul-2021]

## Related
- [SExtractor](../entities/sextractor.md) — source detection and catalog extraction providing inputs for **SCAMP** astrometry[^sevilla-2011][^abbott-2021]
- **SWarp** (`entities/swarp`, candidate) — image resampling and coaddition consuming **SCAMP** astrometric headers[^jarvis-2016][^morganson-2018]
- **PSFEx** (`entities/psfex`, candidate) — companion `Astromatic` tool for spatially varying PSF modeling[^morganson-2018][^abbott-2021]
- **DESDM** (`entities/desdm`, candidate) — DES data management system integrating and extending **SCAMP** for [DECam](../entities/decam.md) reductions[^sevilla-2011][^mohr-2012]
- [Gaia](../entities/gaia.md) — DR2 astrometric reference catalog used in DES DR2 **SCAMP** alignment[^abbott-2021]
- [2MASS](../entities/2mass.md) — near-infrared external astrometric reference catalog for **SCAMP** solutions[^mohr-2012][^zuntz-2018]
- **UCAC4** (`entities/ucac4`, candidate) — external astrometric catalog used to anchor DES-SV and DES Y1 **SCAMP** solutions[^melchior-2015][^zuntz-2018]
- [Dark Energy Survey (DES)](../entities/des.md) — primary wide-field survey relying on **SCAMP** across SV, Y1, Y3, and DR2 reductions[^melchior-2015][^abbott-2021][^hartley-2022]

## Source History
- [hartley-2022](../sources/hartley-2022.md) — astrometric solution for [DES Year 3](../entities/des-y3.md) Deep Fields optical + near-infrared imaging[^hartley-2022]
- [abbott-2021](../sources/abbott-2021.md) — internal and [Gaia](../entities/gaia.md) DR2 external astrometric alignment in DES DR2[^abbott-2021]
- [somboonpanyakul-2021](../sources/somboonpanyakul-2021.md) — astrometric calibration for CHiPS optical cluster follow-up imaging[^somboonpanyakul-2021]
- [klein-2018](../sources/klein-2018.md) — DES-SV astrometric calibration against [2MASS](../entities/2mass.md) achieving $200\,\mathrm{mas}$ external scatter for [MCMF](../entities/mcmf.md)[^klein-2018]
- [morganson-2018](../sources/morganson-2018.md) — documented as the astrometric calibration component of the `Astromatic` suite within DESDM[^morganson-2018]
- [oh-2018](../sources/oh-2018.md) — astrometric and photometric calibration of **CFHT / MegaCam** (`entities/cfht-megacam`, candidate) data anchored to [SDSS](../entities/sdss.md) for **KYDISC** (`entities/kydisc`, candidate)[^oh-2018]
- [zuntz-2018](../sources/zuntz-2018.md) — single-epoch and multi-epoch astrometric calibration against **UCAC4** (`entities/ucac4`, candidate) and [2MASS](../entities/2mass.md) for [DES Year 1](../entities/des-y1.md) weak lensing[^zuntz-2018]
- [hennig-2017](../sources/hennig-2017.md) — two-pass DES-SV astrometric calibration ($\sim 200\,\mathrm{mas}$ first-pass; $20\,\mathrm{mas}$ internal RMS) for joint [SPT-SZ](../entities/spt-sz.md) and DES cluster galaxy studies[^hennig-2017]
- [jarvis-2016](../sources/jarvis-2016.md) — astrometric registration for DES-SV weak lensing detection and photometry coadds[^jarvis-2016]
- [melchior-2015](../sources/melchior-2015.md) — simultaneous multi-band/multi-exposure astrometric calibration anchored to **UCAC4** (`entities/ucac4`, candidate) for DES-SV cluster fields[^melchior-2015]
- [heymans-2012](../sources/heymans-2012.md) — evaluated alongside **SWarp** (`entities/swarp`, candidate) for shape-measurement impact in [CFHTLenS](../entities/cfhtlens.md)[^heymans-2012]
- [mohr-2012](../sources/mohr-2012.md) — extended in DESDM for single-exposure focal-plane solutions and differential refraction using [2MASS](../entities/2mass.md)[^mohr-2012]
- [sevilla-2011](../sources/sevilla-2011.md) — initial DESDM architecture integrating **SCAMP** for astrometric calibration and optical distortion fitting[^sevilla-2011]

[^abbott-2021]: The Dark Energy Survey Data Release 2. human:abbott-t-m-c. 2021.
[^hartley-2022]: Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue. human:hartley-w-g. 2022.
[^hennig-2017]: Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction. human:hennig-c. 2017.
[^heymans-2012]: CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey. human:heymans-catherine. 2012.
[^jarvis-2016]: The DES Science Verification weak lensing shear catalogues. human:jarvis-m. 2016.
[^klein-2018]: A multicomponent matched filter cluster confirmation tool for eROSITA: initial application to the RASS and DES-SV data sets. human:klein-m. 2018.
[^melchior-2015]: Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data. human:melchior-p. 2015.
[^mohr-2012]: The Dark Energy Survey data processing and calibration system. human:mohr-joseph-j. 2012.
[^morganson-2018]: The Dark Energy Survey Image Processing Pipeline. human:morganson-e. 2018.
[^oh-2018]: KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment. human:oh-sree. 2018.
[^sevilla-2011]: The Dark Energy Survey Data Management System. human:sevilla-i. 2011.
[^somboonpanyakul-2021]: The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters. human:somboonpanyakul-taweewat. 2021.
[^zuntz-2018]: Dark Energy Survey Year 1 results: weak lensing shape catalogues. human:zuntz-j. 2018.
