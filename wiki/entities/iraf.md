---
type: Entity
title: "IRAF"
description: "Astronomical data reduction and analysis software package used for ground- and space-based optical imaging, mosaic co-addition, isophote fitting, and 1D spectroscopic reduction."
tags: ["code", "observational-astronomy"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:07Z }
sources:
  - id: "andreon-2004"
    resource: "../sources/andreon-2004.md"
    title: "Extending the Butcher-Oemler effect up to z~ 0.7"
    author: "human:andreon-s"
    last_modified: 2004-01-01T00:00:00Z
  - id: "cortese-2006"
    resource: "../sources/cortese-2006.md"
    title: "Witnessing galaxy preprocessing in the local Universe: the case of a star-bursting group falling into Abell 1367"
    author: "human:cortese-l"
    last_modified: 2006-01-01T00:00:00Z
  - id: "holland-2015"
    resource: "../sources/holland-2015.md"
    title: "Optical and X-ray profiles in the REXCESS sample of galaxy clusters*"
    author: "human:holland-john-g"
    last_modified: 2015-01-01T00:00:00Z
  - id: "oh-2018"
    resource: "../sources/oh-2018.md"
    title: "KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment"
    author: "human:oh-sree"
    last_modified: 2018-01-01T00:00:00Z
  - id: "poggianti-2017"
    resource: "../sources/poggianti-2017.md"
    title: "GASP. I. Gas Stripping Phenomena in Galaxies with MUSE"
    author: "human:poggianti-bianca-m"
    last_modified: 2017-01-01T00:00:00Z
  - id: "riess-1998"
    resource: "../sources/riess-1998.md"
    title: "Observational Evidence from Supernovae for an Accelerating Universe and a Cosmological Constant"
    author: "human:riess-adam-g"
    last_modified: 1998-01-01T00:00:00Z
  - id: "smith-2005"
    resource: "../sources/smith-2005.md"
    title: "Evolution since z = 1 of the Morphology-Density Relation for Galaxies"
    author: "human:smith-graham-p"
    last_modified: 2005-01-01T00:00:00Z
---

# IRAF

## Overview
IRAF is a widely used astronomical data reduction and analysis software package applied across both ground-based and space-based optical imaging as well as spectroscopic workflows.[^riess-1998][^andreon-2004][^smith-2005][^cortese-2006][^holland-2015][^poggianti-2017][^oh-2018] In imaging pipelines, it supports detector preprocessing (bias subtraction, flat-fielding, and fringing correction), cosmic-ray removal, astrometric alignment, PSF matching across filters, mosaic combination (including `MSCRED`), and `ellipse` isophote fitting.[^andreon-2004][^smith-2005][^holland-2015][^oh-2018]

In spectroscopic analyses, IRAF is used for CCD and 1D spectral reduction—including editing, aperture extraction, and standard-star calibration—as well as wavelength calibration and emission-line de-blending.[^riess-1998][^cortese-2006] Across the studies in this wiki, IRAF frequently serves as the front-end image or spectral reduction stage preceding catalog extraction with [SExtractor](../entities/sextractor.md) or specialized modeling tools.[^andreon-2004][^smith-2005][^holland-2015][^poggianti-2017][^oh-2018]

## Key Facts
- **Subtype:** code[^oh-2018]
- **Domain:** Observational astronomy — optical imaging and spectroscopic data reduction[^riess-1998][^cortese-2006][^oh-2018]
- **Key Tasks & Routines:**
  - *CCD & Image Preprocessing:* Bias subtraction, flat-fielding, fringing correction, and `imcombine` frame co-addition;[^andreon-2004] preprocessing and `MSCRED` mosaic co-addition.[^oh-2018]
  - *Space-Based WFPC2 Reduction:* `wfixup`, `wmosaic`, `imalign`, `imcombine`, and `cosmicrays` for [HST](../entities/hst.md) WFPC2 frames.[^smith-2005]
  - *Cross-Band Registration & Photometry:* `wregister` image alignment and `psfmatch` PSF matching across $B$, $V$, and $R$ bands;[^holland-2015] `ellipse` isophote fitting.[^oh-2018]
  - *Spectroscopic Reduction & Line Analysis:* CCD and 1D spectral reduction (`IMEDIT`, `APSUM`, `ONEDSTDS`);[^riess-1998] standard spectroscopic reduction, wavelength calibration, and two-Gaussian emission-line de-blending (`SPLOT`).[^cortese-2006]

## Relevance
IRAF underpins the foundational data-reduction pipelines for several key observational programs spanning cosmology and cluster galaxy evolution in this wiki.[^riess-1998][^andreon-2004][^smith-2005][^cortese-2006][^holland-2015][^poggianti-2017][^oh-2018] It enabled CCD and 1D spectral reductions for high- and low-redshift Type Ia supernovae used to establish cosmic acceleration,[^riess-1998] as well as multi-band ground-based and [HST](../entities/hst.md) imaging studies of cluster galaxy populations up to $z \sim 1.25$.[^andreon-2004][^smith-2005] In more recent cluster surveys, IRAF continues to be paired with [SExtractor](../entities/sextractor.md), **SCAMP** (`entities/scamp`, candidate), **SWarp** (`entities/swarp`, candidate), and Python tools such as [Astropy / SciPy / Matplotlib](../entities/astropy.md) to measure radial galaxy density profiles, optical morphologies, and gas-stripping signatures.[^holland-2015][^poggianti-2017][^oh-2018]

## Related
- [SExtractor](../entities/sextractor.md) — Often runs downstream of IRAF-reduced and aligned imaging for source detection and photometry.[^andreon-2004][^smith-2005][^holland-2015][^oh-2018]
- **MIDAS** (`entities/midas`, candidate) — Used alongside IRAF for cosmic-ray flagging and filter response curves in $z \sim 0.7$ cluster imaging.[^andreon-2004]
- **SCAMP** (`entities/scamp`, candidate) & **SWarp** (`entities/swarp`, candidate) — Used for astrometric/photometric calibration and co-addition of CFHT data in parallel with IRAF `MSCRED` co-addition of Magellan data.[^oh-2018]
- [Astropy / SciPy / Matplotlib](../entities/astropy.md) — Downstream Python analysis and plotting tools paired with IRAF-aligned and PSF-matched optical images.[^holland-2015]
- [HST](../entities/hst.md) — Space-based telescope whose WFPC2 F814W cluster frames were reduced with IRAF.[^smith-2005]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Measured at $z \simeq 1$ using IRAF-reduced [HST](../entities/hst.md)/WFPC2 imaging.[^smith-2005]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) & [Galaxy Quenching](../concepts/galaxy-quenching.md) — Investigated using spectroscopic and imaging datasets reduced with IRAF.[^cortese-2006][^poggianti-2017][^oh-2018]
- [Dark Energy](../concepts/dark-energy.md) — Constrained via high-redshift Type Ia supernova spectra and CCD photometry reduced with IRAF.[^riess-1998]

## Source History
- [oh-2018](../sources/oh-2018.md) — Used IRAF for preprocessing, `MSCRED` image co-addition of **Magellan Baade / IMACS** (`entities/magellan-imacs`, candidate) data, and `ellipse` isophote fitting in the 14-cluster KYDISC catalog.[^oh-2018]
- [poggianti-2017](../sources/poggianti-2017.md) — Included IRAF in the data-reduction and analysis toolkit for the 114-galaxy GASP VLT/MUSE IFU survey.[^poggianti-2017]
- [holland-2015](../sources/holland-2015.md) — Applied IRAF (`wregister` and `psfmatch`) to align and PSF-match $B$, $V$, and $R$ WFI optical images of 14 [REXCESS](../entities/rexcess.md) clusters.[^holland-2015]
- [cortese-2006](../sources/cortese-2006.md) — Used IRAF for spectroscopic reduction, wavelength calibration, and two-Gaussian line de-blending (`SPLOT`) in the Blue Infalling Group of Abell 1367.[^cortese-2006]
- [smith-2005](../sources/smith-2005.md) — Reduced [HST](../entities/hst.md) WFPC2 F814W cluster and field pointings with IRAF (`wfixup`, `wmosaic`, `imalign`, `imcombine`, `cosmicrays`) to measure the $z \simeq 1$ morphology–density relation.[^smith-2005]
- [andreon-2004](../sources/andreon-2004.md) — Used IRAF for bias subtraction, flat-fielding, fringing correction, and `imcombine` on **ESO 3.6 m Telescope / EFOSC2** (`entities/eso-3-6m`, candidate) $B, V, R, I$ imaging of three $z \sim 0.7$ clusters.[^andreon-2004]
- [riess-1998](../sources/riess-1998.md) — Used IRAF (`IMEDIT`, `APSUM`, `ONEDSTDS`) for CCD and 1D spectral reduction of high-redshift Type Ia supernovae.[^riess-1998]

[^andreon-2004]: Extending the Butcher-Oemler effect up to z~ 0.7. human:andreon-s. 2004.
[^cortese-2006]: Witnessing galaxy preprocessing in the local Universe: the case of a star-bursting group falling into Abell 1367. human:cortese-l. 2006.
[^holland-2015]: Optical and X-ray profiles in the REXCESS sample of galaxy clusters*. human:holland-john-g. 2015.
[^oh-2018]: KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment. human:oh-sree. 2018.
[^poggianti-2017]: GASP. I. Gas Stripping Phenomena in Galaxies with MUSE. human:poggianti-bianca-m. 2017.
[^riess-1998]: Observational Evidence from Supernovae for an Accelerating Universe and a Cosmological Constant. human:riess-adam-g. 1998.
[^smith-2005]: Evolution since z = 1 of the Morphology-Density Relation for Galaxies. human:smith-graham-p. 2005.
