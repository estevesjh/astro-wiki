---
type: Entity
title: "PSFEx"
description: "Empirical point-spread function (PSF) modeling software from the AstrOmatic suite used across wide-field optical imaging pipelines such as DESDM and hscPipe."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:38Z }
sources:
  - id: "abbott-2021"
    resource: "../sources/abbott-2021.md"
    title: "The Dark Energy Survey Data Release 2"
    author: "human:abbott-t-m-c"
    last_modified: 2021-01-01T00:00:00Z
  - id: "aihara-2018a"
    resource: "../sources/aihara-2018a.md"
    title: "The Hyper Suprime-Cam SSP Survey: Overview and survey design"
    author: "human:aihara-hiroaki"
    last_modified: 2018-01-01T00:00:00Z
  - id: "bechtol-2026"
    resource: "../sources/bechtol-2026.md"
    title: "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology"
    author: "human:bechtol-k"
    last_modified: 2026-01-01T00:00:00Z
  - id: "bosch-2018"
    resource: "../sources/bosch-2018.md"
    title: "The Hyper Suprime-Cam software pipeline"
    author: "human:bosch-james"
    last_modified: 2018-01-01T00:00:00Z
  - id: "desai-2012"
    resource: "../sources/desai-2012.md"
    title: "The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release"
    author: "human:desai-s"
    last_modified: 2012-01-01T00:00:00Z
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
  - id: "jarvis-2016"
    resource: "../sources/jarvis-2016.md"
    title: "The DES Science Verification weak lensing shear catalogues"
    author: "human:jarvis-m"
    last_modified: 2016-01-01T00:00:00Z
  - id: "jarvis-2021"
    resource: "../sources/jarvis-2021.md"
    title: "Dark Energy Survey year 3 results: point spread function modelling"
    author: "human:jarvis-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "li-2022"
    resource: "../sources/li-2022.md"
    title: "The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey"
    author: "human:li-xiangchong"
    last_modified: 2022-01-01T00:00:00Z
  - id: "mandelbaum-2018a"
    resource: "../sources/mandelbaum-2018a.md"
    title: "Weak Lensing for Precision Cosmology"
    author: "human:mandelbaum-rachel"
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
  - id: "sevilla-noarbe-2021"
    resource: "../sources/sevilla-noarbe-2021.md"
    title: "Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology"
    author: "human:sevilla-noarbe-i"
    last_modified: 2021-01-01T00:00:00Z
---

# PSFEx

## Overview
**PSFEx** is an empirical point-spread function (PSF) modeling and spatial interpolation code within the *AstrOmatic* software suite (alongside [SExtractor](../entities/sextractor.md), **SCAMP** (`entities/scamp`, candidate), and **SWarp** (`entities/swarp`, candidate))[^morganson-2018][^desai-2012][^bechtol-2026]. Operating in detector pixel coordinates, PSFEx constructs non-parametric, pixellated-basis, or 2D elliptical Moffat PSF models and interpolates their spatial variations across single-epoch exposures and coadded images via per-chip polynomials[^jarvis-2021][^li-2022][^mandelbaum-2018a][^desai-2012][^bechtol-2026].

PSFEx serves as a foundational component of Stage-III weak-lensing and photometric survey pipelines, including the [Dark Energy Survey (DES)](../entities/des.md) Data Management (**DESDM** (`entities/desdm`, candidate)) system and the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) reduction pipeline (**hscPipe** (`entities/hscpipe`, candidate))[^sevilla-2011][^mohr-2012][^aihara-2018a][^bosch-2018]. Across these surveys, it provides single-epoch and coadd PSF models for seeing characterization, PSF homogenization, model-fitting photometry, star-galaxy separation, and weak-lensing shear estimation[^mohr-2012][^desai-2012][^jarvis-2016][^li-2022].

## Key Facts
- **Subtype:** code[^mandelbaum-2018a]
- **Domain:** Optical image processing, PSF modeling, and weak-lensing systematics[^mandelbaum-2018a][^jarvis-2021]
- **Modeling Basis & Interpolation:** Models PSF spatial variation across single CCDs using empirical pixellated basis functions, non-parametric pixel grids, or 2D elliptical Moffat profiles with per-chip polynomial interpolation (including second-order CCD variations) in detector pixel coordinates[^bosch-2018][^li-2022][^desai-2012][^mohr-2012][^mandelbaum-2018a][^bechtol-2026][^jarvis-2021].
- **DESDM Integration & Upgrades:** Used in **DESDM** (`entities/desdm`, candidate) nightly and seasonal pipelines for single-epoch and coadd PSF modeling, seeing estimation (`FWHM`, `FWHM_MEAN`, `FWHM_FLUXRAD`), and position-dependent homogenization kernels paired with **PSFnormalize** (`entities/psfnormalize`, candidate) and **SWarp** (`entities/swarp`, candidate)[^sevilla-2011][^mohr-2012][^desai-2012][^morganson-2018][^sevilla-noarbe-2021]. In DES DR2, single-epoch PSFEx models were updated to be subsampled and wider ($11.''2$ extent)[^abbott-2021].
- **hscPipe Integration:** Used in customized or repackaged form within **hscPipe** (`entities/hscpipe`, candidate) (a fork of the [Rubin Observatory / LSST](../entities/rubin-lsst.md) software stack) to model PSFs from pixellated basis functions on single exposures[^aihara-2018a][^bosch-2018][^li-2022].

## Relevance
PSFEx has been central to optical weak-lensing and precision photometry workflows in both [DES](../entities/des.md) and [HSC](../entities/hsc.md)[^mandelbaum-2018a]. Prior to DES operations, it was validated in the **Blanco Cosmology Survey (BCS)** (`entities/bcs`, candidate) and **DESDM** (`entities/desdm`, candidate) Data Challenges to measure single-epoch `FWHM_MEAN` seeing and enable PSF homogenization across coadded tiles[^desai-2012][^mohr-2012][^sevilla-2011]. During DES Science Verification (SV), PSFEx modeled single-epoch PSFs for both the SV weak-lensing shear catalogues and [SPT-SZ](../entities/spt-sz.md) cluster optical analyses, where brightest stars were excluded from PSFEx model construction to mitigate flux-dependent PSF width and ellipticity variations[^jarvis-2016][^hennig-2017][^melchior-2015].

In [DES Year 1](../entities/des-y1.md), PSFEx provided the pixel-coordinate PSF model for weak lensing, though fitting in detector pixel coordinates left a non-negligible mean size offset and focal-plane residual patterns correlated with [DECam](../entities/decam.md) astrometric distortions (such as detector "tree rings")[^jarvis-2021][^mandelbaum-2018a]. For [DES Year 3](../entities/des-y3.md) weak lensing, DES replaced PSFEx with **Piff** (`entities/piff`, candidate), which models the effective PSF in tangent-plane sky coordinates and reduced the large-scale $\rho_1$ shape-residual statistic by more than an order of magnitude relative to Y1[^jarvis-2021]. Nevertheless, PSFEx continued to support DES Y3 Deep Field imaging, `Y3 GOLD` (`FWHM`, `FWHM_FLUXRAD`) and [DES Year 6](../entities/des-y6.md) Gold seeing/PSF-size survey property maps, and DES DR2 single-epoch and coadd processing[^sevilla-noarbe-2021][^abbott-2021][^hartley-2022][^bechtol-2026]. In [HSC Y3](../entities/hsc-y3.md) (`hscPipe v7`), a repackaged PSFEx remains the single-exposure PSF modeling engine alongside an updated sub-pixel resampling scheme, though null tests still exhibit PSF shape residual correlations ($\rho_2$) and additive star-galaxy shape cross-correlations[^li-2022].

## Related
- [SExtractor](../entities/sextractor.md) — companion *AstrOmatic* tool using PSFEx models for PSF-corrected photometry and `SPREAD_MODEL` star-galaxy classification[^desai-2012][^mohr-2012]
- **SCAMP** (`entities/scamp`, candidate) — companion *AstrOmatic* astrometric calibration code used alongside PSFEx in DESDM[^morganson-2018][^abbott-2021]
- **SWarp** (`entities/swarp`, candidate) — companion *AstrOmatic* coaddition code paired with PSFEx homogenization kernels[^mohr-2012][^morganson-2018]
- **Piff** (`entities/piff`, candidate) — sky-coordinate PSF modeling software that superseded PSFEx for DES Y3 weak-lensing shear analyses[^jarvis-2021]
- **DESDM** (`entities/desdm`, candidate) — DES data management system integrating PSFEx for single-epoch, coadd, and homogenization stages[^sevilla-2011][^mohr-2012][^morganson-2018]
- **hscPipe** (`entities/hscpipe`, candidate) — HSC imaging reduction pipeline embedding a customized/repackaged PSFEx for single-exposure PSF modeling[^aihara-2018a][^bosch-2018][^li-2022]
- [Dark Energy Survey (DES)](../entities/des.md) — primary Stage-III survey deploying PSFEx from SV through DR2 and Y6 Gold property maps[^jarvis-2016][^abbott-2021][^bechtol-2026]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Stage-III survey using PSFEx within `hscPipe` for Wide-layer weak lensing[^aihara-2018a][^li-2022]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — physical and instrumental effects (such as brighter-fatter flux dependence and detector tree rings) impacting PSFEx models[^melchior-2015][^jarvis-2021][^mandelbaum-2018a]

## Source History
- [bechtol-2026](../sources/bechtol-2026.md) — used PSFEx 2D elliptical Moffat PSF modeling for seeing and PSF size estimates in DES Y6 Gold[^bechtol-2026].
- [hartley-2022](../sources/hartley-2022.md) — used PSFEx for PSF modeling in the DES Y3 Deep Field optical+NIR coadds[^hartley-2022].
- [li-2022](../sources/li-2022.md) — used a repackaged PSFEx with pixellated basis functions on single exposures in `hscPipe v7` for the HSC Y3 shear catalog[^li-2022].
- [abbott-2021](../sources/abbott-2021.md) — introduced subsampled, wider ($11.''2$ extent) single-epoch PSFEx models in DES DR2[^abbott-2021].
- [jarvis-2021](../sources/jarvis-2021.md) — benchmarked **Piff** against DES Y1 pixel-coordinate PSFEx models, identifying DECam tree-ring and mean-size residuals in PSFEx[^jarvis-2021].
- [sevilla-noarbe-2021](../sources/sevilla-noarbe-2021.md) — used PSFEx to construct `FWHM` and `FWHM_FLUXRAD` survey property maps in DES `Y3 GOLD`[^sevilla-noarbe-2021].
- [aihara-2018a](../sources/aihara-2018a.md) — noted customized PSFEx usage within `hscPipe` for the HSC-SSP survey[^aihara-2018a].
- [bosch-2018](../sources/bosch-2018.md) — documented empirical pixel-basis PSFEx modeling inside the HSC Pipeline[^bosch-2018].
- [mandelbaum-2018a](../sources/mandelbaum-2018a.md) — reviewed PSFEx as an empirical per-chip polynomial PSF modeling tool used in DES Y1 and HSC[^mandelbaum-2018a].
- [morganson-2018](../sources/morganson-2018.md) — documented PSFEx local PSF modeling on single-epoch and coadded images in the DES Y1–Y3 DESDM pipeline[^morganson-2018].
- [hennig-2017](../sources/hennig-2017.md) — used PSFEx position-dependent PSF modeling for DES-SV single-epoch images and coadd homogenization on SPT-SZ clusters[^hennig-2017].
- [jarvis-2016](../sources/jarvis-2016.md) — used PSFEx for spatial PSF modeling on single-epoch exposures in the DES SV shear catalogues[^jarvis-2016].
- [melchior-2015](../sources/melchior-2015.md) — discarded brightest stars from PSFEx modeling to mitigate flux-dependent PSF width and ellipticity in DES SV cluster lensing[^melchior-2015].
- [desai-2012](../sources/desai-2012.md) — used PSFEx non-parametric PSF models for `FWHM_MEAN` seeing and PSF homogenization in the Blanco Cosmology Survey[^desai-2012].
- [mohr-2012](../sources/mohr-2012.md) — detailed PSFEx modeling of second-order CCD variations and homogenization kernels within DESDM[^mohr-2012].
- [sevilla-2011](../sources/sevilla-2011.md) — specified PSFEx for nightly spatially varying PSF modeling, homogenization, and cataloging in DESDM[^sevilla-2011].

[^abbott-2021]: The Dark Energy Survey Data Release 2. human:abbott-t-m-c. 2021.
[^aihara-2018a]: The Hyper Suprime-Cam SSP Survey: Overview and survey design. human:aihara-hiroaki. 2018.
[^bechtol-2026]: Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology. human:bechtol-k. 2026.
[^bosch-2018]: The Hyper Suprime-Cam software pipeline. human:bosch-james. 2018.
[^desai-2012]: The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release. human:desai-s. 2012.
[^hartley-2022]: Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue. human:hartley-w-g. 2022.
[^hennig-2017]: Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction. human:hennig-c. 2017.
[^jarvis-2016]: The DES Science Verification weak lensing shear catalogues. human:jarvis-m. 2016.
[^jarvis-2021]: Dark Energy Survey year 3 results: point spread function modelling. human:jarvis-m. 2021.
[^li-2022]: The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey. human:li-xiangchong. 2022.
[^mandelbaum-2018a]: Weak Lensing for Precision Cosmology. human:mandelbaum-rachel. 2018.
[^melchior-2015]: Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data. human:melchior-p. 2015.
[^mohr-2012]: The Dark Energy Survey data processing and calibration system. human:mohr-joseph-j. 2012.
[^morganson-2018]: The Dark Energy Survey Image Processing Pipeline. human:morganson-e. 2018.
[^sevilla-2011]: The Dark Energy Survey Data Management System. human:sevilla-i. 2011.
[^sevilla-noarbe-2021]: Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology. human:sevilla-noarbe-i. 2021.
