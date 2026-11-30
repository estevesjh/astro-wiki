---
type: Source
title: "The Hyper Suprime-Cam software pipeline"
description: "Describes the open-source optical imaging data reduction pipeline for Subaru Hyper Suprime-Cam (HSC) built on the LSST Data Management stack, covering its architecture, sky tessellation, star/galaxy classification, and blendedness metrics."
tags: ["instrumentation", "image-processing", "weak-lensing"]
aliases: ["2018PASJ...70S...5B", "1705.06766"]
bibcode: "2018PASJ...70S...5B"
arxiv: "1705.06766"
doi: "10.1093/pasj/psx080"
year: 2018
first_author: "Bosch, James"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S...5B"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S...5B"
    title: "The Hyper Suprime-Cam software pipeline"
    author: "human:bosch"
    last_modified: "2018-01-01T00:00:00Z"
---

# Bosch (2018): The Hyper Suprime-Cam software pipeline

## Summary
The Hyper Suprime-Cam (HSC) Pipeline is an open-source optical imaging reduction pipeline developed for the Subaru Telescope's HSC instrument, supporting both the HSC Subaru Strategic Program (SSP) and general-observer data.[^raw] Built as a fork of the Large Synoptic Survey Telescope (LSST) Data Management (DM) software stack—which itself builds on the SDSS *Photo* pipeline—the HSC Pipeline introduced large-scale processing capabilities, HSC-specific detrending, and novel algorithms that were subsequently reintegrated into the main LSST codebase by 2016.[^raw]

Software architecture in the pipeline pairs configurable Python `Task` hierarchies and `Config` trees with computationally intensive C++ primitives exposed via SWIG (transitioning to pybind11).[^raw] All I/O and provenance are managed by the Data Butler, which maps dataset names and camera-specific data IDs across chained data repositories.[^raw] For sky processing, the pipeline adopts a rings tessellation dividing the sky into overlapping tracts and patches on common map projections before resolving catalog duplicates.[^raw]

Because the HSC-SSP Wide survey reaches unprecedented depth for a wide-field ground-based survey, image processing operates in a regime dominated by object blending and stringent weak-lensing systematics requirements.[^raw] The paper details the pipeline's four-stage workflow along with specialized algorithms including Extreme Deconvolution (XD) star/galaxy classification using colors and extendedness, and Gaussian-weighted blendedness metrics designed to flag deblender failures in weak-lensing shear catalogs.[^raw]

## Key Claims & Measurements
- **HSC instrument specifications:** The camera spans a $1.77\;\mathrm{deg}^2$ field of view at the Subaru prime focus with 116 2k$\times$4k CCDs (104 science sensors, 4 guide sensors, and 8 focus sensors) and $0.168\arcsec$ pixels.[^raw]
- **HSC-SSP survey layers and depths:** The survey comprises a $1400\;\mathrm{deg}^2$ Wide layer ($r \sim 26$), a $27\;\mathrm{deg}^2$ Deep layer ($r \sim 27$), and a $3.5\;\mathrm{deg}^2$ UltraDeep layer ($r \sim 28$) at $5\sigma$ point-source AB magnitude, using $grizy$ broad-band filters plus four narrow-band filters in Deep and UltraDeep.[^raw]
- **PDR1 processing:** Approximately $100\;\mathrm{deg}^2$ of the Wide survey observed to full depth in all bands as of November 2015 were processed with HSC Pipeline version 4.0 for Public Data Release 1 (PDR1).[^raw]
- **Prevalence of blending:** $58\%$ of objects in the HSC Wide survey are blended (detected as part of an above-threshold region containing multiple significant surface brightness peaks), despite a median $i$-band seeing FWHM of $0.6\arcsec$.[^raw]
- **Rings sky tessellation:** The sky is split into 120 constant-declination rings subdivided into approximately square tracts of $\approx 1.68\;\mathrm{deg}$ on a side ($\ge 1\arcmin$ overlap); each tract contains $9\times 9$ patches of 4k$\times$4k pixels ($0.03434\;\mathrm{deg}^2$) with 100-pixel overlaps and $0.168\arcsec$ coadd pixels.[^raw]
- **Star/galaxy classification:** Extreme Deconvolution density fits in colors and extendedness are performed in four $i$-band magnitude bins ($[18, 22]$, $[22, 24]$, $[24, 25]$, $[25, 26]$) trained on HST/ACS COSMOS labels.[^raw]
- **Blendedness selection for weak lensing:** The HSC-SSP weak-lensing shear catalog retains only objects satisfying $\log_{10} b < -0.375$.[^raw]

## Key Equations & Formalism
- **Gaussian-weighted flux** for an image $z(\bm{r})$ and source second-moments matrix $\bm{Q}$:
  $$g(z,\bm{Q}) = \sum_{\bm{r}} \frac{z(\bm{r})}{k(\bm{Q})} \, e^{-\frac{1}{2}\bm{r}^T \bm{Q}^{-1} \bm{r}}$$
  where $\bm{r}$ is the pixel position vector and $k(\bm{Q})$ is an ellipse-dependent normalization that cancels in blendedness ratios.[^raw]
- **Raw blendedness** comparing the deblended child image $z_c$ (with neighbors replaced by noise) to the original parent image $z_p$:
  $$b_\mathrm{raw} = 1 - \frac{g(z_c, \bm{Q})}{g(z_p, \bm{Q})}$$
  where $\bm{Q}$ is measured from the child image and applied identically to both $z_c$ and $z_p$.[^raw]
- **Absolute blendedness** mitigating noise sensitivity via a de-biasing term $d(z)$:
  $$b_\mathrm{abs} = 1 - \frac{g(\mathrm{max}(\mathrm{abs}(z_c) - d(z_c), 0), \bm{Q})}{g(\mathrm{max}(\mathrm{abs}(z_p) - d(z_p), 0), \bm{Q})}$$
  where $b \to 0$ for isolated objects ($z_c = z_p$) and $b \to 1$ for faint objects near much brighter neighbors.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z(\bm{r})$ | Image surface brightness at pixel coordinate $\bm{r}$ | image flux units |
| $z_c$ | Deblended child image with neighbors replaced by noise | image flux units |
| $z_p$ | Original parent image prior to deblending | image flux units |
| $\bm{Q}$ | Source second-moments shape matrix | $\mathrm{pixel}^2$ |
| $k(\bm{Q})$ | Ellipse-dependent Gaussian weight normalization | dimensionless |
| $g(z,\bm{Q})$ | Gaussian-weighted flux of image $z$ with moments $\bm{Q}$ | image flux units |
| $b_\mathrm{raw}$ | Raw blendedness metric | dimensionless |
| $b_\mathrm{abs}$ | Noise-debiased absolute blendedness metric | dimensionless |
| $d(z)$ | Blendedness noise de-biasing term | image flux units |
| $r$ | $5\sigma$ point-source $r$-band survey depth | AB mag |
| $P(\textrm{Star}\mid\textrm{Colors}+\textrm{Extendedness})$ | Posterior star probability from Extreme Deconvolution | dimensionless |
| $\textrm{Mag}_{cmodel}\,i$ | $i$-band CModel magnitude | AB mag |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — primary imaging camera and HSC-SSP Wide, Deep, and UltraDeep datasets processed by the pipeline.[^raw]
- [Subaru Telescope](../entities/subaru.md) — host telescope for HSC prime-focus observations.[^raw]
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — source of the LSST DM software stack upon which the HSC Pipeline is built and into which HSC improvements were reintegrated.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — HST/ACS catalog in [COSMOS](../entities/cosmos.md) providing ground-truth star/galaxy labels for Extreme Deconvolution training.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — origin of the rings sky tessellation adopted by HSC-SSP productions.[^raw]
- **PSFEx** (`entities/psfex`, candidate) — empirical pixel-basis PSF modeling tool used in the pipeline.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — instrument and SSP survey reduced by the pipeline.
- [Subaru Telescope](../entities/subaru.md) — 8.2 m telescope hosting HSC.
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Data Management software partner and downstream survey pathfinder.
- [SDSS](../entities/sdss.md) — predecessor *Photo* pipeline providing algorithmic heritage.
- [Dark Energy Survey (DES)](../entities/des.md) — contemporary wide-field optical imaging survey benchmarked in depth.
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — contemporary wide-field optical imaging survey benchmarked in depth.
- [Pan-STARRS](../entities/pan-starrs.md) — source of the rings sky tessellation and reference photometric data acknowledged.
- [Hubble Space Telescope (HST)](../entities/hst.md) — space-based ACS imaging used to train star/galaxy classification.
- [COSMOS](../entities/cosmos.md) — UltraDeep validation field for star/galaxy posterior probabilities.

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Instrument Signature Removal, empirical PSFEx modeling, and future physical separation of optical and atmospheric PSF components including chromatic effects.
- [Cosmic Shear](../concepts/cosmic-shear.md) — cosmological weak-lensing science drivers requiring stringent PSF accuracy and blendedness cuts.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Extreme Deconvolution Gaussian-mixture density estimation and posterior star/galaxy probabilities.
- **Deblending** (`concepts/deblending`, candidate) — separation of overlapping galaxy isophotes and blendedness quality metrics.

## Limitations & Caveats
- **Deblending at HSC depths:** The SDSS-derived deblender relies on rotational symmetry and is insufficient for deep ground-based imaging where $58\%$ of objects are blended; it can assign too much flux to a child, inflating its signal-to-noise ratio and underestimating its blendedness.[^raw]
- **PSF modeling in good seeing:** Empirical pixel-basis PSFEx models with polynomial interpolation do not achieve sufficient accuracy for weak lensing in the best-seeing images, motivating future separation of optical and atmospheric PSF components.[^raw]
- **Missing PDR1 `pstar` column:** The Extreme Deconvolution machine-learning star/galaxy classifier was not yet run on PDR1, so the `pstar` posterior column is absent from PDR1 and deferred to a future incremental release.[^raw]
- **PDR1 software bugs:** Several straightforward bugs affected PDR1 processing and are targeted for fixes in subsequent internal releases.[^raw]

## Key Figures
- `bf_e1.pdf` — brighter-fatter effect diagnostic plot for ellipticity component $e_1$.[^raw]
- `bf_e2.pdf` — brighter-fatter effect diagnostic plot for ellipticity component $e_2$.[^raw]
- `bf_res_mag.pdf` — brighter-fatter effect diagnostic plot of residual magnitude.[^raw]
- `bf_size.pdf` — brighter-fatter effect diagnostic plot of PSF/star size.[^raw]
- `blend-easy-original.pdf` — original parent image for an easy deblending example.[^raw]
- `blend-easy-child00.pdf` — first deblended child image for the easy blend example.[^raw]
- `blend-easy-child01.pdf` — second deblended child image for the easy blend example.[^raw]
- `blend-easy-residual.pdf` — residual image for the easy deblending example.[^raw]
- `blend-shredded-original.pdf` — original parent image for a shredded deblending failure example.[^raw]
- `blend-shredded-child00.pdf` — first deblended child image for the shredded blend example.[^raw]
- `blend-shredded-child01.pdf` — second deblended child image for the shredded blend example.[^raw]
- `blend-shredded-child02.pdf` — third deblended child image for the shredded blend example.[^raw]
- `blend-shredded-child03.pdf` — fourth deblended child image for the shredded blend example.[^raw]
- `blend-shredded-residual.pdf` — residual image for the shredded deblending example.[^raw]
- `blend-success-child00.pdf` — deblended child image for a successful deblending example.[^raw]

[^raw]: Bosch, James (2018). "The Hyper Suprime-Cam software pipeline." 2018PASJ...70S...5B.
