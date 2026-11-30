---
type: Source
title: "Dark Energy Survey Year 3 Results: Measuring the Survey Transfer Function with Balrog"
description: "Presents the DES Year 3 Balrog image-injection framework, injecting nearly 30 million Deep Field galaxy models into single-epoch images across 20% of the footprint to sample the survey transfer function."
tags: ["cosmology", "survey-transfer-function", "photometric-calibration"]
aliases: ["2022ApJS..258...15E", "2012.12825"]
bibcode: "2022ApJS..258...15E"
arxiv: "2012.12825"
doi: "10.48550/arXiv.2012.12825"
year: 2022
first_author: "Everett, S."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJS..258...15E"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJS..258...15E"
    title: "Dark Energy Survey Year 3 Results: Measuring the Survey Transfer Function with Balrog"
    author: "human:everett"
    last_modified: "2022-01-01T00:00:00Z"
---

# Everett (2022): Dark Energy Survey Year 3 Results: Measuring the Survey Transfer Function with Balrog

## Summary
Modern wide-field imaging surveys such as the [Dark Energy Survey (DES)](../entities/des.md) achieve statistical precision high enough that percent-level spatial variations in survey depth and sub-percent biases in flux, size, and shape measurements can dominate cosmological error budgets.[^raw] To characterize the cumulative selection effects and measurement biases—collectively the survey *transfer function*—this paper presents the updated [Balrog](../entities/balrog.md) framework for [DES Year 3](../entities/des-y3.md), which systematically injects realistic astronomical sources into real single-epoch survey images and processes the augmented images alongside the original data through the DES Data Management (DESDM) pipeline.[^raw]

Nearly 30 million realistic galaxy models derived from DES Deep Field (DF) observations in DECam filters are injected across a random 20% subset of the DES Y3 footprint, eliminating the need for template fitting to [COSMOS](../entities/cosmos.md) galaxies used in earlier work.[^raw] Relative to the [DES Year 1](../entities/des-y1.md) implementation, the Y3 framework replicates single-epoch coaddition, multi-epoch photometric measurements with SOF and [Metacalibration](../entities/metacalibration.md), and introduces an ambiguous matching scheme to capture blending effects while suppressing spurious dropouts caused by injections landing on bright foreground objects.[^raw]

The resulting [Balrog](../entities/balrog.md) catalog provides a Monte Carlo sampling of the DES Y3 transfer function that closely matches the photometric distributions of the Y3 GOLD catalog, particularly in color, and reproduces observing-condition-driven number-density fluctuations to better than 1% for a typical cosmology sample.[^raw] These measurements directly support DES Y3 science—most notably calibrating photometric redshifts for weak-lensing source galaxies and magnification biases for lens galaxies—while uncovering subtle systematics such as undetected-source noise, sky over-subtraction in the $riz$ bands, and size-correlated catastrophic magnitude failures.[^raw]

## Key Claims & Measurements
- Nearly 30 million realistic galaxy models from DES Deep Field observations are injected onto single-epoch images across a random 20% subset of the DES Y3 footprint, reaching ~40% of the DES Y3 object density in the sampled area.[^raw]
- Recovered [Balrog](../entities/balrog.md) injections reproduce observing-condition-induced number density fluctuations of real data to better than 1% for a typical `maglim`-like galaxy sample on relevant angular scales, and within a few percent even for highly incomplete samples.[^raw]
- Median recovered color biases in the densest regions of parameter space are ~1–3 mmag for stars and ~5–10 mmag for galaxies (typically ~1–8 mmag overall), corresponding to an effective median color calibration offset of less than 1%.[^raw]
- Most injected magnitudes are well calibrated until selection effects near the detection threshold become significant, but a subset of objects in crowded fields or near image artifacts exhibit moderately to severely overestimated sizes correlated with large negative magnitude biases (up to $\Delta m \sim 8$ mag at fainter magnitudes, and a larger relative fraction at the bright end).[^raw]
- [Balrog](../entities/balrog.md) provides a realistic measurement likelihood for photometric redshift calibration of source galaxies without contributing additional uncertainty to the overall cosmological error budget, and reveals sky over-subtraction in the $riz$ bands as well as noise contributions from undetected sources.[^raw]

## Key Equations & Formalism
- No explicit display equations appear in the provided paper text excerpt; conceptually, [Balrog](../entities/balrog.md) performs a Monte Carlo sampling of the DES Y3 survey transfer function by injecting DES Deep Field source models into single-epoch images and propagating them through coaddition, detection, SOF, and [Metacalibration](../entities/metacalibration.md) to measure the empirical photometric and selection likelihood.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r, i, z$ | DES optical/near-infrared photometric bands affected by sky over-subtraction | bandpasses |
| $\Delta m$ | Magnitude response bias between recovered and injected magnitudes (`\dmgal{}`) | mag |
| $10^{-4}$ | Benchmark fractional bias sensitivity threshold in size, shape, and flux measurements | dimensionless |
| `AIRMASS` | Airmass survey property map tested in angular power comparisons | dimensionless |
| `EXPTIME` | Exposure time survey property map tested in angular power comparisons | s |
| `FWHM` | Point-spread function full width at half maximum survey property map | arcsec |
| `SIGMA_MAG_ZERO` | Zeropoint uncertainty survey property map tested in angular power comparisons | mag |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — single-epoch imaging across 20% of the Y3 footprint, DES Deep Field (DF) source catalog, and Y3 GOLD catalog.[^raw]
- [Balrog](../entities/balrog.md) — updated Y3 source-injection and transfer-function sampling pipeline.[^raw]
- [GalSim](../entities/galsim.md) — galaxy and star image rendering for single-epoch injection.[^raw]
- [SExtractor](../entities/sextractor.md) — object detection and single-epoch/coadd photometry.[^raw]
- [ngmix](../entities/ngmix.md) and [Metacalibration](../entities/metacalibration.md) — multi-epoch photometric and shear/shape measurement (`ngmixer`, SOF).[^raw]
- [Astropy](../entities/astropy.md) and [CAMB](../entities/camb.md) — astronomical utilities and cosmological theory computations listed in software acknowledgements.[^raw]
- Additional software cited in the pipeline: `PSFEx`, `SWarp`, `meds`, `fitsio`, `PyMaster`, `corner`, `Matplotlib`, and `seaborn`.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — primary wide-field imaging survey analyzed.
- [DES Year 3](../entities/des-y3.md) — target dataset and cosmology analysis for this Balrog release.
- [DES Year 1](../entities/des-y1.md) — predecessor Balrog analysis used as a methodological baseline.
- [DES Year 6](../entities/des-y6.md) — future DES dataset expected to expand tile sampling.
- [Balrog](../entities/balrog.md) — source-injection calibration and diagnostic framework.
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — comparable wide-field survey and organized-randoms context.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — contemporary wide-field weak-lensing survey.
- [Euclid Mission](../entities/euclid.md) — upcoming Stage IV wide-field survey.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming Stage IV survey where deeper multi-epoch imaging increases injection cost.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — historical wide-field survey reference for clustering systematics.
- [COSMOS](../entities/cosmos.md) — source catalog used for template fitting in earlier Balrog work, replaced here by DES Deep Fields.
- [Metacalibration](../entities/metacalibration.md) — multi-epoch measurement pipeline replicated in Y3 Balrog.
- [GalSim](../entities/galsim.md) — image simulation toolkit used in the pipeline.
- [SExtractor](../entities/sextractor.md) — source extraction tool in DESDM.
- [ngmix](../entities/ngmix.md) — multi-epoch model-fitting software.
- [Astropy](../entities/astropy.md) — core Python astronomy library.
- [CAMB](../entities/camb.md) — cosmological Boltzmann solver cited in software acknowledgements.

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — primary Y3 cosmological calibration target using Balrog's empirical measurement likelihood.
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing two-point measurements requiring precise flux, size, and shape calibration.
- [Galaxy Bias](../concepts/galaxy-bias.md) — spatial galaxy clustering measurements sensitive to depth variations and observing-condition systematics.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF modeling (`PSFEx`), image artifacts, and sky background over-subtraction affecting recovered photometry.
- [Bayesian Inference](../concepts/bayesian-inference.md) — likelihood-based redshift and cosmological inference enabled by Monte Carlo transfer-function sampling.
- [Covariance Estimation](../concepts/covariance-estimation.md) — error-budget assessment and angular power/correlation diagnostics.
- [Dark Energy](../concepts/dark-energy.md) — overarching cosmological science goal of DES Y3.

## Limitations & Caveats
- Computational cost restricted Y3 [Balrog](../entities/balrog.md) to a single injection realization over 20% of the DES footprint (~40% of Y3 density), limiting downstream calibrations to mean measurements or footprint-restricted clustering tests.[^raw]
- Directly measuring redshift-dependent blending effects on multiplicative shear bias to competitive precision would require over a dozen equivalent Deep Field injection samples, and directly calibrating galaxy clustering angular correlation functions would require many more injections than real galaxies.[^raw]
- A small subset of injections in crowded fields or near image artifacts suffer catastrophic photometry failures—severely overestimated sizes paired with large negative magnitude biases up to $\Delta m \sim 8$ mag—that frequently pass standard science cuts.[^raw]
- The authors note that training an emulator on [Balrog](../entities/balrog.md) samples conditional on survey property maps is a promising path to scale random catalogs to full-footprint [DES Year 6](../entities/des-y6.md) and Stage IV surveys.[^raw]

## Key Figures
- `balrog-injection-diagram.pdf` — schematic of the Balrog source-injection geometry onto survey images.[^raw]
- `balrog-pipeline-diagram.pdf` — flowchart of the DES Y3 Balrog processing and DESDM integration pipeline.[^raw]
- `ambiguous-matching-panels.pdf` — illustration of the ambiguous matching scheme for handling blended and foreground-overlapping injections.[^raw]
- `balrog-gals-mag-response-revised.pdf` — photometric magnitude response of injected galaxies.[^raw]
- `balrog-gals-color-response-resize.pdf` — recovered color response of injected galaxies.[^raw]
- `balrog-stars-mag-response-revised.pdf` — photometric magnitude response of injected stars.[^raw]
- `balrog-stars-color-response-resize.pdf` — recovered color response of injected stars.[^raw]
- `balrog-star-colors-response.pdf` — stellar color response comparison.[^raw]
- `balrog-gold-1d-compare.pdf` — 1D photometric property distribution comparison between Balrog and Y3 GOLD.[^raw]
- `balrog-gold-systematics-compare-with-density.pdf` — comparison of number-density systematics between Balrog and Y3 GOLD.[^raw]
- `balrog_completeness.pdf` — survey detection completeness measured from Balrog injections.[^raw]
- `balrog_power_comparison-AIRMASS.pdf` — angular power comparison against the `AIRMASS` survey property map.[^raw]
- `balrog_power_comparison-EXPTIME.pdf` — angular power comparison against the `EXPTIME` survey property map.[^raw]
- `balrog_power_comparison-FWHM.pdf` — angular power comparison against the `FWHM` survey property map.[^raw]
- `balrog_power_comparison-SIGMA_MAG_ZERO.pdf` — angular power comparison against the `SIGMA_MAG_ZERO` survey property map.[^raw]

[^raw]: Everett, S. (2022). "Dark Energy Survey Year 3 Results: Measuring the Survey Transfer Function with Balrog." 2022ApJS..258...15E.
