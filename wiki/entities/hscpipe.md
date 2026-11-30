---
type: Entity
title: "hscPipe"
description: "The primary optical imaging data-reduction, calibration, and cataloging pipeline for the Hyper Suprime-Cam Subaru Strategic Program, built as a fork of the LSST Science Pipelines."
tags: ["code", "optical-imaging"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:58Z }
sources:
  - id: "aihara-2018a"
    resource: "../sources/aihara-2018a.md"
    title: "The Hyper Suprime-Cam SSP Survey: Overview and survey design"
    author: "human:aihara-hiroaki"
    last_modified: 2018-01-01T00:00:00Z
  - id: "aihara-2018b"
    resource: "../sources/aihara-2018b.md"
    title: "First data release of the Hyper Suprime-Cam Subaru Strategic Program"
    author: "human:aihara-hiroaki"
    last_modified: 2018-01-01T00:00:00Z
  - id: "aihara-2022"
    resource: "../sources/aihara-2022.md"
    title: "Third data release of the Hyper Suprime-Cam Subaru Strategic Program"
    author: "human:aihara-hiroaki"
    last_modified: 2022-01-01T00:00:00Z
  - id: "chiu-2020"
    resource: "../sources/chiu-2020.md"
    title: "The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey"
    author: "human:chiu-i-non"
    last_modified: 2020-01-01T00:00:00Z
  - id: "li-2022"
    resource: "../sources/li-2022.md"
    title: "The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey"
    author: "human:li-xiangchong"
    last_modified: 2022-01-01T00:00:00Z
  - id: "nishizawa-2018"
    resource: "../sources/nishizawa-2018.md"
    title: "First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1"
    author: "human:nishizawa-atsushi-j"
    last_modified: 2018-01-01T00:00:00Z
  - id: "oguri-2018"
    resource: "../sources/oguri-2018.md"
    title: "An optically-selected cluster catalog at redshift 0.1 &lt; z &lt; 1.1 from the Hyper Suprime-Cam Subaru Strategic Program S16A data"
    author: "human:oguri-masamune"
    last_modified: 2018-01-01T00:00:00Z
---

# hscPipe

## Overview
`hscPipe` is the primary image-reduction and cataloging pipeline developed for the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Subaru Strategic Program (HSC-SSP) on the 8.2m [Subaru Telescope](../entities/subaru.md).[^aihara-2018a][^aihara-2018b][^aihara-2022] Built as a fork of, and allied with, the **LSST Science Pipelines** (`entities/lsst-stack`, candidate) from the [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), it transforms raw single exposures into calibrated CCDs, warps, coadded images, and forced and unforced multi-band photometric catalogs.[^aihara-2018a][^aihara-2018b][^li-2022][^aihara-2022]

Across successive HSC-SSP internal and public data releases, `hscPipe` has evolved through multiple versions—including `hscPipe v5.4` for s17A forced `cmodel` photometry[^chiu-2020], `hscPipe v7` for S19A single-exposure and coadd processing[^li-2022], and the updated PDR3 pipeline incorporating `jointcal` astrometry, Forward Global Calibration Method (FGCM) photometry, global and local sky subtraction, and fifth-order Lanczos coaddition.[^aihara-2022]

## Key Facts
- **Subtype:** code
- **Domain:** Optical imaging data reduction, astrometric/photometric calibration, PSF modeling, and multi-band cataloging[^aihara-2018b][^aihara-2022]
- **Key Specifications:**
  - **Software Lineage:** Fork of the **LSST Science Pipelines** (`entities/lsst-stack`, candidate) sharing open-source pipeline infrastructure with [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^aihara-2018a][^aihara-2018b][^li-2022][^aihara-2022]
  - **Core Processing Stages:** Single-exposure CCD calibration, global and local sky subtraction, astrometric and photometric calibration, image warping, fifth-order Lanczos coaddition, and forced/unforced multi-band (including `cmodel`) photometry.[^aihara-2018b][^chiu-2020][^aihara-2022]
  - **Astrometric & Photometric Calibration:** Tied externally to [Pan-STARRS1](../entities/pan-starrs.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) reference catalogs[^aihara-2018a][^aihara-2018b][^oguri-2018]; PDR3 employs **jointcal** (`entities/jointcal`, candidate) (replacing `meas_mosaic` for multi-visit UltraDeep calibration) and the **Forward Global Calibration Method (FGCM)** (`entities/fgcm`, candidate) supplemented by stellar-sequence color-color regression.[^aihara-2022]
  - **PSF & Synthetic-Injection Interfaces:** Uses a customized version of **PSFEx** (`entities/psfex`, candidate) with pixellated basis functions on single exposures[^aihara-2018a][^li-2022] and interfaces with **SynPipe** (`entities/synpipe`, candidate) to inject synthetic stars and galaxies for testing photometry and blending.[^aihara-2018a]

## Relevance
`hscPipe` underpins the public data releases and cosmological analyses of HSC-SSP, delivering calibrated images, multi-band $grizy$ and narrow-band catalogs, and photometric redshift products from PDR1 (61.5 observing nights)[^aihara-2018b] through PDR3 ($670\,\mathrm{deg}^2$ at full-color full-depth in the Wide layer, or $1,470\,\mathrm{deg}^2$ including partially observed areas).[^aihara-2022] In weak lensing, `hscPipe v7` processed the S19A $i$-band single exposures and coadds used to construct the $433.48~\mathrm{deg}^2$ [HSC Y3](../entities/hsc-y3.md) shear catalog.[^li-2022] In galaxy cluster studies, `hscPipe` photometric catalogs feed [CAMIRA](../entities/camira.md) cluster catalogs across S16A ($\sim 232\,\mathrm{deg}^2$, 1921 clusters for catalog construction and 1902 for galaxy population studies)[^nishizawa-2018][^oguri-2018] and s17A ($\approx 380\,\mathrm{deg}^2$, 3029 clusters for weak-lensing magnification mass calibration).[^chiu-2020] Together with HSC-SSP, `hscPipe` also serves as an operational precursor for [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^aihara-2018a][^chiu-2020]

## Related
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary prime-focus camera whose $grizy$ and narrow-band imaging `hscPipe` reduces and catalogs.[^aihara-2018a][^aihara-2022]
- [HSC Y3](../entities/hsc-y3.md) — Three-year (S19A) weak-lensing shear catalog built on `hscPipe v7` imaging products.[^li-2022]
- [Subaru Telescope](../entities/subaru.md) — 8.2m host telescope for the HSC-SSP observations processed by `hscPipe`.[^aihara-2018a][^aihara-2022]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Origin of the shared open-source **LSST Science Pipelines** (`entities/lsst-stack`, candidate) software stack underlying `hscPipe`.[^aihara-2018a][^aihara-2018b][^aihara-2022]
- **LSST Science Pipelines** (`entities/lsst-stack`, candidate) — Upstream open-source pipeline codebase from which `hscPipe` is forked.[^aihara-2018b][^li-2022]
- [Pan-STARRS1](../entities/pan-starrs.md) — External reference catalog used for `hscPipe` astrometric and photometric calibration.[^aihara-2018a][^aihara-2018b][^oguri-2018][^aihara-2022]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — External imaging/spectroscopic reference survey used for transparency monitoring and calibration checks.[^aihara-2018a]
- [CAMIRA](../entities/camira.md) — Optical red-sequence cluster finder run on `hscPipe` $grizy$ photometric catalogs.[^oguri-2018][^nishizawa-2018][^chiu-2020]
- **PSFEx** (`entities/psfex`, candidate) — Customized PSF modeling package integrated into `hscPipe` for single-exposure PSF reconstruction.[^aihara-2018a][^li-2022]
- **SynPipe** (`entities/synpipe`, candidate) — Synthetic star and galaxy injection pipeline interfacing with `hscPipe` to characterize photometry and blending.[^aihara-2018a]
- **jointcal** (`entities/jointcal`, candidate) — Sparse linear-algebra astrometric calibration module used in PDR3 `hscPipe` processing.[^aihara-2022]
- **Forward Global Calibration Method (FGCM)** (`entities/fgcm`, candidate) — Forward-modeling photometric calibration algorithm integrated into PDR3 `hscPipe`.[^aihara-2022]
- **re-Gaussianization** (`entities/regaussianization`, candidate) — Shape-measurement algorithm applied to `hscPipe v7` imaging products for the HSC Y3 shear catalog.[^li-2022]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Single-exposure PSF modeling handled within `hscPipe` via **PSFEx** (`entities/psfex`, candidate).[^aihara-2018a][^li-2022]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) & [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Downstream cluster science enabled by `hscPipe` $grizy$ forced photometry and [CAMIRA](../entities/camira.md) catalogs.[^oguri-2018][^chiu-2020]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Catalog products derived from `hscPipe` multi-band photometry in HSC-SSP data releases.[^aihara-2018b]

## Source History
- [aihara-2022](../sources/aihara-2022.md) — Documents PDR3 `hscPipe` upgrades, including global/local sky subtraction, `jointcal` astrometry, FGCM photometric calibration, fifth-order Lanczos coaddition, and multi-band photometry.[^aihara-2022]
- [li-2022](../sources/li-2022.md) — Uses `hscPipe v7` (with PSFEx and re-Gaussianization) to reduce S19A single exposures and coadds for the $433.48~\mathrm{deg}^2$ HSC Y3 shear catalog.[^li-2022]
- [chiu-2020](../sources/chiu-2020.md) — Uses `hscPipe v5.4` for s17A optical reduction and `cmodel` forced photometry supporting CAMIRA magnification mass calibration, noting HSC and `hscPipe` as LSST precursors.[^chiu-2020]
- [aihara-2018a](../sources/aihara-2018a.md) — Introduces `hscPipe` as the primary HSC-SSP reduction and catalog pipeline allied with the LSST stack, detailing integration with PSFEx and SynPipe.[^aihara-2018a]
- [aihara-2018b](../sources/aihara-2018b.md) — Describes `hscPipe` generation of calibrated CCDs, warps, coadds, and forced/unforced catalogs for HSC-SSP PDR1 based on the LSST Science Pipelines.[^aihara-2018b]
- [nishizawa-2018](../sources/nishizawa-2018.md) — Relies on `hscPipe` S16A $grizy$ photometric catalogs over $\sim 232\,\mathrm{deg}^2$ for cluster galaxy color-magnitude and radial-profile measurements.[^nishizawa-2018]
- [oguri-2018](../sources/oguri-2018.md) — Uses `hscPipe` S16A Wide $grizy$ reductions calibrated to Pan-STARRS1 to build the 1921-cluster CAMIRA catalog.[^oguri-2018]

[^aihara-2018a]: The Hyper Suprime-Cam SSP Survey: Overview and survey design. human:aihara-hiroaki. 2018.
[^aihara-2018b]: First data release of the Hyper Suprime-Cam Subaru Strategic Program. human:aihara-hiroaki. 2018.
[^aihara-2022]: Third data release of the Hyper Suprime-Cam Subaru Strategic Program. human:aihara-hiroaki. 2022.
[^chiu-2020]: The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey. human:chiu-i-non. 2020.
[^li-2022]: The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey. human:li-xiangchong. 2022.
[^nishizawa-2018]: First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1. human:nishizawa-atsushi-j. 2018.
[^oguri-2018]: An optically-selected cluster catalog at redshift 0.1 &lt; z &lt; 1.1 from the Hyper Suprime-Cam Subaru Strategic Program S16A data. human:oguri-masamune. 2018.
