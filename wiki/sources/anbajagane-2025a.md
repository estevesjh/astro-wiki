---
type: Source
title: "The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies"
description: "Presents the DECADE cosmic shear shape catalog of 107 million galaxies over 5,412 deg^2 in the northern Galactic cap from public DECam imaging, calibrated with Metacalibration and image simulations."
tags: ["weak-lensing", "cosmic-shear", "shape-catalog"]
aliases: ["2025OJAp....846158A", "2502.17674"]
bibcode: "2025OJAp....846158A"
arxiv: "2502.17674"
doi: "10.33232/001c.146158"
year: 2025
first_author: "Anbajagane, D."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025OJAp....846158A"
sources:
  - id: "raw"
    resource: "../../raw/2025OJAp....846158A"
    title: "The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies"
    author: "human:anbajagane"
    last_modified: "2025-01-01T00:00:00Z"
---

# Anbajagane (2025): The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies

## Summary
This paper introduces the Dark Energy Camera All Data Everywhere (**DECADE** (`entities/decade`, candidate)) weak lensing shape catalog, comprising $107$ million galaxies across $5{,}412\,\mathrm{deg}^2$ of the northern Galactic cap completely outside the [Dark Energy Survey (DES)](../entities/des.md) footprint.[^raw] Assembled from public [Dark Energy Camera (DECam)](../entities/decam.md) survey and standard community observing programs on the 4-meter Blanco Telescope, the imaging is uniformly reduced with the **DES Data Management (DESDM)** (`entities/desdm`, candidate) pipeline and serves as the basis for [DELVE](../entities/delve.md) Early Data Release 3 (EDR3).[^raw]

Galaxy shapes are measured and calibrated using [Metacalibration](../entities/metacalibration.md), closely following the methodology and validation suite developed for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md).[^raw] The authors perform eight empirical null and systematic tests—spanning PSF focal-plane ellipticity, residual brighter-fatter effects, PSF color dependence, mean shear versus Metacalibration quantities, Rowe and Tau statistics, tangential shear around stars and field centers, spatial correlations with survey properties, and $B$-mode signals—and build a dedicated image simulation pipeline to quantify residual multiplicative ($m$) and additive ($c$) shear biases across the full sample and four tomographic redshift bins.[^raw]

Despite pronounced spatial inhomogeneity, variable image quality, and high-airmass observations compared to DES, the resulting catalog achieves statistical power comparable to [DES Year 3](../entities/des-y3.md) (with three million more galaxies) and passes systematic validation at a level suitable for competitive [Cosmic Shear](../concepts/cosmic-shear.md) cosmology.[^raw] Because the footprint lies largely outside other Stage-III weak lensing surveys while overlapping [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md), [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md), and [Simons Observatory](../entities/simons-observatory.md), it provides an independent test of the [$S_8$ Tension](../concepts/s8-tension.md) and enables cross-correlation and photometric-redshift calibration studies.[^raw]

## Key Claims & Measurements
- **Catalog size and footprint:** The cosmology-ready shape catalog contains $107$ million galaxies over $5{,}412\,\mathrm{deg}^2$ in the northern Galactic cap (measured using a [HEALPix](../entities/healpix.md) map at `NSIDE=4096` with a binary mask), which is $\approx 1{,}000\,\mathrm{deg}^2$ larger and has $3$ million more galaxies than [DES Year 3](../entities/des-y3.md).[^raw]
- **Effective number density:** The abstract reports an effective source number density of $n_{\mathrm{eff}} = 4.59\,\mathrm{arcmin}^{-2}$ (the Summary section states $4.56\,\mathrm{arcmin}^{-2}$).[^raw]
- **Coadd limiting magnitudes:** The coadd images reach median limiting magnitudes of $r = 23.6$, $i = 23.2$, and $z = 22.6$, estimated at ${\rm S/N} = 10$ in a $2\arcsec$ aperture.[^raw]
- **Image-simulation shear calibration (Full sample):** From the dedicated image simulation suite, the multiplicative and additive shear biases for the full sample are $m = (-2.454 \pm 0.124) \times 10^{-2}$ and $c = (-5.262 \pm 0.959) \times 10^{-4}$ (reported in the Summary as $m \approx 2.5\%$ in magnitude).[^raw]
- **Image-simulation shear calibration (Tomographic bins):**
  - Bin 1: $m = (-0.923 \pm 0.296) \times 10^{-2}$, $c = (-4.966 \pm 1.788) \times 10^{-4}$.[^raw]
  - Bin 2: $m = (-1.895 \pm 0.421) \times 10^{-2}$, $c = (-5.681 \pm 1.764) \times 10^{-4}$.[^raw]
  - Bin 3: $m = (-4.004 \pm 0.428) \times 10^{-2}$, $c = (-3.812 \pm 1.542) \times 10^{-4}$.[^raw]
  - Bin 4: $m = (-3.733 \pm 0.462) \times 10^{-2}$, $c = (-7.273 \pm 1.688) \times 10^{-4}$.[^raw]
- **Residual systematics:** Across all eight empirical null tests, residual systematic effects are either subdominant to the cosmic shear signal or statistically insignificant, and PSF contamination inferred from Rowe and Tau statistics produces a negligible bias on cosmological constraints (tested explicitly in Paper III).[^raw]
- **Full DECam sky coverage context:** Combined with DES and an additional $\approx 3{,}300\,\mathrm{deg}^2$ in the southern Galactic cap (Paper V), DECam public imaging enables a cosmic shear analysis across $13{,}000\,\mathrm{deg}^2$ of sky.[^raw]

## Key Equations & Formalism
*Note: The middle sections of the source manuscript containing the detailed shear estimator and null-test equations were truncated in the provided excerpt; the core quantitative parameterizations present in the excerpt are summarized below.*

- **Shear calibration bias parameterization (Table 1):** The residual shear calibration in each tomographic bin and for the full sample is quantified by the multiplicative bias $m$ (in units of $10^{-2}$) and additive bias $c$ (in units of $10^{-4}$), with $m \approx -2.454 \times 10^{-2}$ and $c \approx -5.262 \times 10^{-4}$ for the full sample.[^raw]
- **Matter fluctuation amplitude ($\sigma_8$):** Defined in the text as the normalization of matter fluctuations on $8\,h^{-1}\,\mathrm{Mpc}$ scales, which weak lensing surveys systematically measure to be lower than CMB constraints.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m$ | Multiplicative shear calibration bias | $10^{-2}$ (dimensionless) |
| $c$ | Additive shear calibration bias | $10^{-4}$ (dimensionless) |
| $n_{\mathrm{eff}}$ | Effective source galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $r, i, z$ | DECam coadd broadband magnitudes | AB mag (${\rm S/N}=10$ in $2\arcsec$ aperture) |
| ${\rm S/N}$ | Signal-to-noise ratio for depth estimation | dimensionless |
| $\sigma_8$ | Normalization of matter fluctuations on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $B$-mode | Curl-like component of the shear field used as a null test | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Camera (DECam)](../entities/decam.md) — Instrument on the 4-meter Blanco Telescope providing public multi-band ($r, i, z$) imaging data in the northern Galactic cap.[^raw]
- **DES Data Management (DESDM)** (`entities/desdm`, candidate) — Pipeline used at NCSA to consistently process and calibrate the public DECam exposures into coadded images and object catalogs.[^raw]
- [DELVE](../entities/delve.md) — Survey framework for which the processed northern Galactic cap data serve as Early Data Release 3 (EDR3).[^raw]
- [Metacalibration](../entities/metacalibration.md) — Shear measurement and response calibration algorithm applied to measure galaxy shapes.[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelization (`NSIDE=4096` binary mask) used to compute the $5{,}412\,\mathrm{deg}^2$ survey footprint area.[^raw]
- [Gaia](../entities/gaia.md) — Reference astrometric/photometric mission data acknowledged in the paper.[^raw]

## Entities Mentioned
- [Dark Energy Camera (DECam)](../entities/decam.md) — Primary imaging camera on the Blanco Telescope.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Homogeneous $5{,}000\,\mathrm{deg}^2$ DECam benchmark survey and pipeline source.[^raw]
- [DES Year 1](../entities/des-y1.md) — Preceding DES shape catalog methodology reference.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary methodological and statistical benchmark ($104$M vs. $107$M galaxies).[^raw]
- [DELVE](../entities/delve.md) — Survey releasing the EDR3 coadds and object catalogs.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Shape measurement algorithm.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Early weak lensing survey benchmark.[^raw]
- [KiDS](../entities/kids.md) — Stage-III weak lensing survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Stage-III weak lensing survey and Subaru HSC data archive acknowledged.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Facility for HSC observations.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV weak lensing survey.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming Stage-IV space weak lensing mission.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Upcoming space weak lensing mission.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Overlapping spectroscopic survey.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Overlapping spectroscopic survey.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Overlapping ground-based CMB experiment.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Overlapping ground-based CMB experiment.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Overlapping ground-based CMB experiment.[^raw]
- [Gaia](../entities/gaia.md) — Space astrometry mission.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological weak lensing observable targeted by the DECADE shape catalog.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Empirical validation of focal-plane PSF ellipticity, residual brighter-fatter effect, PSF color dependence, Rowe statistics, and Tau statistics.[^raw]
- [$S_8$ Tension](../concepts/s8-tension.md) — Motivation for an independent weak lensing measurement of $\sigma_8$ outside existing Stage-III footprints.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Redshift distribution calibration across four tomographic bins (detailed in Paper II) and cross-correlation checks with overlapping spectroscopic surveys.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic enabled for testing via overlap with spectroscopic surveys.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Astrophysical impact on the matter power spectrum to which weak lensing is sensitive.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Covariance validation for inhomogeneous survey geometry (referenced for Paper III).[^raw]

## Limitations & Caveats
- **Survey inhomogeneity and observing conditions:** Unlike DES, which optimized depth and image-quality uniformity, DECADE combines disparate public DECam programs, resulting in significant spatial inhomogeneity, variable data quality, and high-airmass observations.[^raw]
- **Slightly elevated additive bias:** The image simulations measure an additive shear bias $c$ ranging from $(-3.812 \pm 1.542) \times 10^{-4}$ (Bin 3) to $(-7.273 \pm 1.688) \times 10^{-4}$ (Bin 4), which is slightly higher than found in DES Y3 image simulations.[^raw]
- **Northern Galactic cap only:** This catalog is restricted to the northern Galactic cap (DELVE EDR3); an additional $\approx 3{,}300\,\mathrm{deg}^2$ in the southern Galactic cap surrounding DES is deferred to Paper V.[^raw]

## Key Figures
- `Bmode.pdf` — $B$-mode null-test measurements for the DECADE shape catalog.[^raw]
- `BrighterFatter.pdf` — Residual brighter-fatter effect diagnostic.[^raw]
- `Imsims_Triangle.pdf` — Image simulation pipeline diagnostic / parameter distribution.[^raw]
- `R.pdf` — Metacalibration shear response diagnostic.[^raw]
- `Rowe_stats.pdf` — Rowe statistics measuring two-point PSF-PSF and PSF-residual correlations.[^raw]
- `ShearSysRegression.pdf` — Regression of mean shear against survey observing properties.[^raw]
- `Shear_vs_mcalX.pdf` — Mean shear as a function of Metacalibration quantities.[^raw]
- `SysMaps.pdf` — Spatial maps of survey properties and systematics across the footprint.[^raw]
- `TAU_DEVN.pdf` — Inline icon graphic appearing in the author list.[^raw]
- `Tau_Stats.pdf` — Tau statistics measuring galaxy-PSF shape two-point correlations.[^raw]
- `counts.pdf` — Galaxy number counts across the catalog.[^raw]
- `decam_des.pdf` — Footprint comparison of DECam/DECADE and DES imaging.[^raw]
- `gammat.pdf` — Tangential shear around stars and field centers.[^raw]
- `mag_dist_cuts.pdf` — Magnitude distributions and selection cuts.[^raw]
- `maglim_hist.pdf` — Histogram of coadd limiting magnitudes.[^raw]

[^raw]: Anbajagane, D. (2025). "The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies." 2025OJAp....846158A.
