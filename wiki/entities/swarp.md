---
type: Entity
title: "SWarp"
description: "AstrOmatic image resampling, astrometric projection, and coaddition software widely used in wide-field optical imaging surveys."
tags: ["code", "optical-imaging"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:29:24Z }
sources:
  - id: "abbott-2021"
    resource: "../sources/abbott-2021.md"
    title: "The Dark Energy Survey Data Release 2"
    author: "human:abbott-t-m-c"
    last_modified: 2021-01-01T00:00:00Z
  - id: "bechtol-2026"
    resource: "../sources/bechtol-2026.md"
    title: "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology"
    author: "human:bechtol-k"
    last_modified: 2026-01-01T00:00:00Z
  - id: "bildfell-2008"
    resource: "../sources/bildfell-2008.md"
    title: "Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters"
    author: "human:bildfell-chris"
    last_modified: 2008-01-01T00:00:00Z
  - id: "drlica-wagner-2018"
    resource: "../sources/drlica-wagner-2018.md"
    title: "Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology"
    author: "human:drlica-wagner-a"
    last_modified: 2018-01-01T00:00:00Z
  - id: "golden-marx-2023"
    resource: "../sources/golden-marx-2023.md"
    title: "Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap"
    author: "human:golden-marx-jesse-b"
    last_modified: 2023-01-01T00:00:00Z
  - id: "golden-marx-2025"
    resource: "../sources/golden-marx-2025.md"
    title: "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap"
    author: "human:golden-marx-jesse-b"
    last_modified: 2025-01-01T00:00:00Z
  - id: "hartley-2022"
    resource: "../sources/hartley-2022.md"
    title: "Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue"
    author: "human:hartley-w-g"
    last_modified: 2022-01-01T00:00:00Z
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
  - id: "sampaio-santos-2021"
    resource: "../sources/sampaio-santos-2021.md"
    title: "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?"
    author: "human:sampaio-santos-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "sevilla-2011"
    resource: "../sources/sevilla-2011.md"
    title: "The Dark Energy Survey Data Management System"
    author: "human:sevilla-i"
    last_modified: 2011-01-01T00:00:00Z
  - id: "zhang-2026b"
    resource: "../sources/zhang-2026b.md"
    title: "A Splashback-like Feature of Central Galaxies in Galaxy Clusters"
    author: "human:zhang-yuanyuan"
    last_modified: 2026-01-01T00:00:00Z
---

# SWarp

## Overview
**SWarp** is an image resampling, alignment, and coaddition package within the `Astromatic` software suite (alongside [SExtractor](../entities/sextractor.md), **PSFEx** (`entities/psfex`, candidate), and **SCAMP** (`entities/scamp`, candidate)) used across wide-field optical imaging surveys to project single-epoch exposures onto common pixel grids and combine them into deeper stacks and multi-band detection images.[^morganson-2018][^bechtol-2026][^abbott-2021] Within **DESDM** (`entities/desdm`, candidate) for the [Dark Energy Survey (DES)](../entities/des.md), SWarp remaps single-epoch [DECam](../entities/decam.md) exposures onto sky tiles and supports multiple combination schemes, including inverse-variance-weighted coadds of PSF-homogenized images, $4\sigma$-clipped mean coadds, LANCZOS3 sinc-interpolated stacks, and normalized `CHI-MEAN` / `CHI-MODE` $r+i+z$ detection images.[^sevilla-2011][^mohr-2012][^melchior-2015][^drlica-wagner-2018][^abbott-2021] Beyond DES wide-field and deep-field reductions, SWarp has been used to align and stack **CFHT** (`entities/cfht`, candidate) **MegaCam** (`entities/megacam`, candidate) and **CFH12K** (`entities/cfh12k`, candidate) cluster imaging in **CCCP** (`entities/cccp`, candidate) and **KYDISC** (`entities/kydisc`, candidate), as well as evaluated for re-pixelisation effects in [CFHTLenS](../entities/cfhtlens.md).[^bildfell-2008][^oh-2018][^heymans-2012]

## Key Facts
- **Subtype:** code
- **Domain:** Optical and near-infrared image resampling, background estimation, and coaddition (`Astromatic` suite).[^morganson-2018][^bechtol-2026]
- **Key Specifications:** Supports single-epoch image remapping onto $1^\circ \times 1^\circ$ tiles, LANCZOS3 sinc interpolation, $4\sigma$-clipped mean, median, and inverse-variance-weighted coaddition, `CHI-MEAN` and `CHI-MODE` multi-band detection images, and local background estimation on $256 \times 256$ pixel ($\sim 67^{\prime\prime} \times 67^{\prime\prime}$) grids (which can also be disabled when preserving low-surface-brightness emission).[^sevilla-2011][^mohr-2012][^melchior-2015][^drlica-wagner-2018][^abbott-2021][^bechtol-2026][^sampaio-santos-2021]

## Relevance
SWarp serves as the standard coaddition engine across multiple generations of [DES](../entities/des.md) data releases—from Science Verification and [DES Year 1](../entities/des-y1.md) GOLD (`CHI-MEAN` $r+i+z$ detection coadds) through [DES Year 3](../entities/des-y3.md) Deep Fields and [DES Year 6](../entities/des-y6.md) (DR2 LANCZOS3 coadds and background estimation)—providing the deep images used for object detection and photometry.[^melchior-2015][^drlica-wagner-2018][^abbott-2021][^hartley-2022][^bechtol-2026] At the same time, precision weak-lensing and low-surface-brightness studies define clear methodological boundaries around SWarp's re-pixelisation and local sky subtraction: [CFHTLenS](../entities/cfhtlens.md) and [DES](../entities/des.md) Science Verification avoid measuring galaxy shapes directly on SWarp-coadded stacks because re-pixelisation and median coaddition distort the effective PSF, opting instead for joint multi-epoch fitting on un-re-pixelised single-epoch exposures (e.g., via [lensfit](../entities/lensfit.md), **im3shape** (`entities/im3shape`, candidate), or [ngmix](../entities/ngmix.md) on **MEDS** (`entities/meds`, candidate) stamps).[^heymans-2012][^jarvis-2016] Similarly, studies of [Intracluster Light (ICL)](../concepts/intracluster-light.md) and [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) either run SWarp with internal sky subtraction disabled or intentionally bypass SWarp's local background estimation in favor of global field-of-view sky subtraction so that extended diffuse stellar envelopes are not oversubtracted.[^sampaio-santos-2021][^zhang-2026b][^golden-marx-2023][^golden-marx-2025]

## Related
- [SExtractor](../entities/sextractor.md) — companion `Astromatic` tool performing source detection and photometry on SWarp coadds and `CHI-MEAN` / $r+i+z$ detection images[^morganson-2018][^drlica-wagner-2018][^abbott-2021]
- **SCAMP** (`entities/scamp`, candidate) — companion `Astromatic` astrometric calibration tool providing the WCS solutions resampled by SWarp[^morganson-2018][^hartley-2022][^oh-2018]
- **PSFEx** (`entities/psfex`, candidate) — companion `Astromatic` PSF modeling software paired with **PSFnormalize** (`entities/psfnormalize`, candidate) prior to SWarp coaddition[^mohr-2012][^morganson-2018]
- **DESDM** (`entities/desdm`, candidate) — DES data processing pipeline integrating SWarp for multi-epoch tiling and coaddition[^sevilla-2011][^mohr-2012][^morganson-2018]
- [THELI](../entities/theli.md) — alternative reduction pipeline used in [CFHTLenS](../entities/cfhtlens.md) after evaluating SWarp re-pixelisation impacts on shape measurements[^heymans-2012]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — low-surface-brightness regime requiring SWarp's internal sky subtraction to be disabled or bypassed[^sampaio-santos-2021][^golden-marx-2023][^zhang-2026b]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — motivating PSF homogenization before coaddition and single-epoch joint fitting for weak-lensing shear[^mohr-2012][^heymans-2012][^jarvis-2016]

## Source History
- [bechtol-2026](../sources/bechtol-2026.md) — used with [SExtractor](../entities/sextractor.md) for coaddition and background estimation on $256 \times 256$ pixel ($\sim 67^{\prime\prime} \times 67^{\prime\prime}$) scales in [DES Year 6](../entities/des-y6.md) Gold
- [zhang-2026b](../sources/zhang-2026b.md) — run with internal background subtraction disabled for [DES](../entities/des.md) CG and [ICL](../concepts/intracluster-light.md) coadds
- [golden-marx-2025](../sources/golden-marx-2025.md) — avoided as a local background subtraction tool in favor of global FOV sky subtraction to preserve diffuse [ICL](../concepts/intracluster-light.md)
- [golden-marx-2023](../sources/golden-marx-2023.md) — intentionally avoided for local sky subtraction in single-epoch [DES Year 6](../entities/des-y6.md) coadd processing of [BCG](../concepts/brightest-cluster-galaxy.md)+[ICL](../concepts/intracluster-light.md) profiles
- [hartley-2022](../sources/hartley-2022.md) — performed image coaddition for [DES Year 3](../entities/des-y3.md) Deep Field $ugrizY$ [DECam](../entities/decam.md) imaging
- [abbott-2021](../sources/abbott-2021.md) — constructed LANCZOS3 sinc-interpolated coadds and $r+i+z$ detection images for DES DR2
- [sampaio-santos-2021](../sources/sampaio-santos-2021.md) — stacked single-epoch [DES Year 3](../entities/des-y3.md) $r$-band images with internal sky subtraction disabled for diffuse light measurements
- [drlica-wagner-2018](../sources/drlica-wagner-2018.md) — implemented `CHI-MEAN` and `CHI-MODE` detection image estimators for normalized $r+i+z$ coadds in [DES Year 1](../entities/des-y1.md) GOLD
- [morganson-2018](../sources/morganson-2018.md) — resampled and coadded Final Cut images into Multi-Epoch tiles in **DESDM** (`entities/desdm`, candidate)
- [oh-2018](../sources/oh-2018.md) — performed image resampling and co-addition for **CFHT / MegaCam** (`entities/cfht-megacam`, candidate) data in **KYDISC** (`entities/kydisc`, candidate)
- [jarvis-2016](../sources/jarvis-2016.md) — built detection and photometry coadds for [DES](../entities/des.md) Science Verification while shear pipelines fit single-epoch **MEDS** (`entities/meds`, candidate) data
- [melchior-2015](../sources/melchior-2015.md) — produced $4\sigma$-clipped mean coadds in $g,r,i,z,Y$ and $riz$ detection coadds for [DES](../entities/des.md) SV cluster fields
- [heymans-2012](../sources/heymans-2012.md) — evaluated re-pixelisation impact on shape measurement in [CFHTLenS](../entities/cfhtlens.md), motivating un-re-pixelised joint fitting with [lensfit](../entities/lensfit.md)
- [mohr-2012](../sources/mohr-2012.md) — constructed inverse-variance-weighted coadds from PSF-homogenized single-epoch images in **DESDM** (`entities/desdm`, candidate)
- [sevilla-2011](../sources/sevilla-2011.md) — remapped single-epoch exposures onto $1^\circ \times 1^\circ$ tiles and performed coaddition in **DESDM** (`entities/desdm`, candidate)
- [bildfell-2008](../sources/bildfell-2008.md) — performed image alignment and median stacking of **MegaCam** (`entities/megacam`, candidate) and **CFH12K** (`entities/cfh12k`, candidate) exposures for **CCCP** (`entities/cccp`, candidate)

[^abbott-2021]: The Dark Energy Survey Data Release 2. human:abbott-t-m-c. 2021.
[^bechtol-2026]: Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology. human:bechtol-k. 2026.
[^bildfell-2008]: Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters. human:bildfell-chris. 2008.
[^drlica-wagner-2018]: Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology. human:drlica-wagner-a. 2018.
[^golden-marx-2023]: Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap. human:golden-marx-jesse-b. 2023.
[^golden-marx-2025]: The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap. human:golden-marx-jesse-b. 2025.
[^hartley-2022]: Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue. human:hartley-w-g. 2022.
[^heymans-2012]: CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey. human:heymans-catherine. 2012.
[^jarvis-2016]: The DES Science Verification weak lensing shear catalogues. human:jarvis-m. 2016.
[^melchior-2015]: Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data. human:melchior-p. 2015.
[^mohr-2012]: The Dark Energy Survey data processing and calibration system. human:mohr-joseph-j. 2012.
[^morganson-2018]: The Dark Energy Survey Image Processing Pipeline. human:morganson-e. 2018.
[^oh-2018]: KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment. human:oh-sree. 2018.
[^sampaio-santos-2021]: Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?. human:sampaio-santos-h. 2021.
[^sevilla-2011]: The Dark Energy Survey Data Management System. human:sevilla-i. 2011.
[^zhang-2026b]: A Splashback-like Feature of Central Galaxies in Galaxy Clusters. human:zhang-yuanyuan. 2026.
