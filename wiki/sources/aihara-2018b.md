---
type: Source
title: "First data release of the Hyper Suprime-Cam Subaru Strategic Program"
description: "First public data release (PDR1) of the Hyper Suprime-Cam Subaru Strategic Program, delivering calibrated images, catalogs, and photometric/spectroscopic redshift products from 61.5 observing nights across Wide, Deep, and UltraDeep layers."
tags: ["survey-data-release", "weak-lensing", "photometry"]
aliases: ["2018PASJ...70S...8A", "1702.08449"]
bibcode: "2018PASJ...70S...8A"
arxiv: "1702.08449"
doi: "10.1093/pasj/psx081"
year: 2018
first_author: "Aihara, Hiroaki"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S...8A"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S...8A"
    title: "First data release of the Hyper Suprime-Cam Subaru Strategic Program"
    author: "human:aihara"
    last_modified: "2018-01-01T00:00:00Z"
---

# Aihara (2018): First data release of the Hyper Suprime-Cam Subaru Strategic Program

## Summary

The Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP) is a three-layered optical imaging survey awarded 300 nights on the 8–10 m-class [Subaru Telescope](../entities/subaru.md) using the prime-focus [Hyper Suprime-Cam (HSC)](../entities/hsc.md) camera, led by a collaboration of the Japanese community, Taiwan, and Princeton University.[^raw] This paper presents the first public data release (PDR1), comprising observations taken between March 2014 and November 2015 over 61.5 nights across the Wide, Deep, and UltraDeep survey layers in five broad bands ($grizy$), plus partial narrow-band coverage ($\text{NB816}$ and $\text{NB921}$) in the Deep and UltraDeep layers.[^raw]

The data are processed with [hscPipe](../entities/hscpipe.md), a version of the **LSST Science Pipelines** (`entities/lsst-stack`, candidate), producing calibrated individual CCD images, warped images, coadds, and forced/unforced object catalogs totaling $\sim 7 \times 10^7$ objects and $> 70\ \mathrm{TB}$ of data volume.[^raw] Alongside pipeline products, PDR1 provides value-added photometric redshifts and a compilation of public spectroscopic redshifts through dedicated database and image archive interfaces (including `hscMap` and SQL query tools), while fully validated galaxy shape measurements for weak lensing are deferred to a subsequent incremental release.[^raw]

## Key Claims & Measurements

- **Survey footprint and depths:** PDR1 covers approximately $108\ \mathrm{deg}^2$ in the Wide layer, $26\ \mathrm{deg}^2$ in the Deep layer, and $4\ \mathrm{deg}^2$ in the UltraDeep layer, reaching $5\sigma$ point-source depths of $i \sim 26.4$, $\sim 26.5$, and $\sim 27.0\ \mathrm{mag}$, respectively (roughly corresponding to $50\%$ completeness limits).[^raw]
- **Instrument & focal plane:** [Hyper Suprime-Cam (HSC)](../entities/hsc.md) provides a $1.5\ \mathrm{deg}$ diameter field of view populated by 116 full-depletion Hamamatsu CCDs ($200\ \mu\mathrm{m}$ thick, sensitive out to $\sim 1\ \mu\mathrm{m}$), of which 104 are science CCDs and 12 are for guiding/focusing; each CCD has $2048 \times 4096$ pixels with a pixel scale of $0.168\ \mathrm{arcsec\ pixel}^{-1}$ ($15\ \mu\mathrm{m}$ physical).[^raw]
- **Image quality:** Priority is given to $i$-band observations when seeing is $\lesssim 0.75\ \mathrm{arcsec}$, yielding a median $i$-band seeing of $0.6\ \mathrm{arcsec}$ in the Wide layer (derived from Gaussian-weighted moments) and $0.8\ \mathrm{arcsec}$ median seeing in the $g$-band.[^raw]
- **Photometric and astrometric precision:** The release achieves $1\text{--}2\%$ PSF photometry (rms) both internally and externally against [Pan-STARRS1 (PS1)](../entities/pan-starrs.md), along with $\sim 10\ \mathrm{mas}$ internal and $40\ \mathrm{mas}$ external astrometric accuracy.[^raw]
- **Survey design targets:** The full Wide survey targets $1,400\ \mathrm{deg}^2$ with $10\ \mathrm{min}$ exposures in $gr$ (4 dithers) and $20\ \mathrm{min}$ in $izy$ (6 dithers) plus $30\ \mathrm{s}$ short exposures; Deep targets $\sim 27\ \mathrm{deg}^2$ across 4 fields (XMM-LSS, E-COSMOS, ELAIS-N1, DEEP2-3) to $i \sim 27$; UltraDeep targets 2 single-pointing fields ([COSMOS](../entities/cosmos.md) and SXDS/UDS) to $i \sim 28$ with repeated visits for transient science.[^raw]
- **Catalog scale and schedule:** PDR1 contains $\sim 7 \times 10^7$ objects and $> 70\ \mathrm{TB}$ of data, though survey progress is $\sim 10$ nights behind the planned schedule due to poor early-run weather and initial time allocation; major releases are planned every two years (DR2 in 2019, DR3 in 2021) with $> 100$ additional nights each.[^raw]

## Key Equations & Formalism

- **Survey étendue:** Defined in the text as the product of the telescope aperture squared and the field-of-view solid angle, making HSC the most efficient survey instrument on an 8–10 m-class telescope:
  $$\text{\'Etendue} \equiv D_{\rm tel}^2\,\Omega_{\rm FoV}$$
  where $D_{\rm tel}$ is the telescope aperture and $\Omega_{\rm FoV}$ is the area of the $1.5\ \mathrm{deg}$ diameter field of view.[^raw]
- *(Note: The middle sections of the paper containing detailed calibration, depth, and pipeline equations were truncated in the provided source excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, y$ | HSC broad-band optical/NIR filters | dimensionless bandpasses |
| $\text{NB387}, \text{NB816}, \text{NB921}, \text{NB101}$ | HSC narrow-band filters (number gives central wavelength) | $\mathrm{nm}$ |
| $i$ | $i$-band point-source $5\sigma$ limiting magnitude | $\mathrm{mag}$ (AB) |
| $\sigma$ | Signal-to-noise significance threshold for depth | dimensionless |
| $r$ | Random dither offset radius from fiducial center | $\mathrm{arcsec}$ ($r < 450\ \mathrm{arcsec}$) |
| $z$ | Photometric or spectroscopic redshift | dimensionless |
| $u$ | Deep $u$-band imaging (CLAUDS partner survey) | $\mathrm{mag}$ |
| $J, H, K$ | Near-infrared bands (UKIRT partner campaign) | dimensionless bandpasses |

## Data, Mocks & Tools Used

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Prime-focus wide-field camera on the [Subaru Telescope](../entities/subaru.md) acquiring all imaging data.[^raw]
- [hscPipe](../entities/hscpipe.md) — Data reduction pipeline based on the **LSST Science Pipelines** (`entities/lsst-stack`, candidate), generating calibrated CCDs, warps, coadds, and forced/unforced catalogs.[^raw]
- [Pan-STARRS1 (PS1)](../entities/pan-starrs.md) — External reference catalog used for photometric and astrometric calibration.[^raw]
- **SMOKA** (`entities/smoka`, candidate) — Archive serving the raw HSC exposures.[^raw]
- **CLAUDS** (`entities/clauds`, candidate) & **UKIRT** (`entities/ukirt`, candidate) — Partner $u$-band and near-IR $JHK$ imaging campaigns over the Deep and UltraDeep fields planned for incremental joint releases.[^raw]

## Entities Mentioned

- [Subaru Telescope](../entities/subaru.md) — Host 8–10 m facility for HSC-SSP (300 nights awarded).[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary survey instrument ($1.5\ \mathrm{deg}$ FoV, 104 science CCDs).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Compared for median seeing ($\sim 0.9\ \mathrm{arcsec}$ vs. HSC $0.6\ \mathrm{arcsec}$ in $i$-band).[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Compared for achieving similar seeing at shallower depth.[^raw]
- [Pan-STARRS1 (PS1)](../entities/pan-starrs.md) — External photometric/astrometric calibration reference.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Color scheme option in `hscMap` and spectroscopic/imaging context (SDSS-III).[^raw]
- [COSMOS](../entities/cosmos.md) — UltraDeep (single pointing) and Deep (E-COSMOS) survey field.[^raw]
- [DEEP2 Galaxy Redshift Survey](../entities/deep2.md) — Deep layer field (DEEP2-3) and spectroscopic redshift contributor.[^raw]
- [GAMA](../entities/gama.md) — Wide layer fields (GAMA09H, GAMA15H) and spectroscopic overlap.[^raw]
- [zCOSMOS](../entities/zcosmos.md), **3D-HST** (`entities/3d-hst`, candidate), **VVDS** (`entities/vvds`, candidate), **VIPERS** (`entities/vipers`, candidate), [PRIMUS](../entities/primus.md) — Spectroscopic/redshift surveys acknowledged for public redshift compilations and field overlap.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md), [GALEX](../entities/galex.md), [VISTA VIKING](../entities/viking.md), [WISE](../entities/wise.md), [Spitzer](../entities/spitzer.md) — Ancillary multiwavelength datasets acknowledged in survey regions.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing science enabled by $0.6\ \mathrm{arcsec}$ $i$-band seeing (shape catalog withheld for a future incremental release).[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Core cosmological science driver of the HSC-SSP survey.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Value-added photo-$z$ catalogs released alongside pipeline products (with AEGIS observed at Wide depth for calibration).[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF photometry ($1\text{--}2\%$ rms), thick full-depletion CCD sensitivity at $\sim 1\ \mu\mathrm{m}$, and seeing/PSF characterization.[^raw]

## Limitations & Caveats

- **Withheld weak-lensing shapes:** Precise galaxy shape measurements and the corresponding catalog FITS files are withheld from PDR1 pending full validation and scheduled for a future incremental release.[^raw]
- **Optimistic depth estimates:** Quoted $5\sigma$ point-source depths are derived from coadd flux uncertainties and may be somewhat optimistic.[^raw]
- **Partial Deep/UltraDeep coverage:** Deep and UltraDeep layers in PDR1 are shallower than their final target depths ($i \sim 27$ and $\sim 28$) and include only partial coverage in $\text{NB816}$ and $\text{NB921}$.[^raw]
- **Known data issues:** A small number of patches suffer from poor photometry and other known artifacts, which can be identified using the `patch_qa` database table and the online known-issues list.[^raw]

## Key Figures

- `airmass_distrib.eps` — Airmass distribution of HSC-SSP PDR1 observations (peaking around $\text{airmass} \sim 1.2$).[^raw]
- `cmd_cluster_core.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `cosmos_ud_lowres.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `deep2f3_y_lowres.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `fig_depth_i_obj.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `fig_detect_all.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `fig_number_count.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `gama15_HSC-I-ps1-calPsf.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `gama15_HSC-I-psfKron.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `gama15_HSC-I-sdss-calPsf.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `known_issues1_lowres.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `known_issues2_lowres.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `known_issues3_lowres.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `processing_flow.eps` — Extracted figure in raw directory (truncated in source text).[^raw]
- `psf_ellip.eps` — Extracted figure in raw directory (truncated in source text).[^raw]

[^raw]: Aihara, Hiroaki (2018). "First data release of the Hyper Suprime-Cam Subaru Strategic Program." 2018PASJ...70S...8A.
