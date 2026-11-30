---
type: Source
title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
description: "Presents and validates two independent Dark Energy Survey Year 1 weak lensing shape catalogues (METACALIBRATION with 34.8 million galaxies and IM3SHAPE with 21.9 million galaxies) over 1500 deg^2."
tags: ["weak-lensing", "shape-catalogues", "shear-calibration", "author-selection"]
author_selection: true
aliases: ["2018MNRAS.481.1149Z", "1708.01533"]
bibcode: "2018MNRAS.481.1149Z"
arxiv: "1708.01533"
doi: "10.1093/mnras/sty2219"
year: 2018
first_author: "Zuntz, J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.481.1149Z"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.481.1149Z"
    title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
    author: "human:zuntz"
    last_modified: "2018-01-01T00:00:00Z"
---

# Zuntz (2018): Dark Energy Survey Year 1 results: weak lensing shape catalogues

## Summary

This paper presents and validates two independent galaxy shape catalogues constructed from the [DES Year 1](../entities/des-y1.md) (Y1) observations, covering 1500 deg$^2$ of the southern sky with a median redshift of $0.59$ across two primary fields: the [SPT-SZ](../entities/spt-sz.md) overlap region and [SDSS](../entities/sdss.md) Stripe 82.[^raw] The catalogues are built from DECam imaging in the $griz$ bands (up to $4 \times 90$ s exposures per filter) acquired between 31 August 2013 and 9 February 2014, starting from the DES Y1 `Gold` object catalogue.[^raw]

To guard against method-specific systematics, shapes are measured with two independent forward-modelling pipelines: `METACALIBRATION`, which fits a Gaussian model to $riz$-band images and calibrates noise, model, and selection biases internally on real galaxy images without relying on external image simulations, yielding 34.8 million objects; and `IM3SHAPE`, which fits a maximum-likelihood bulge/disc model to $r$-band images and calibrates biases using multi-exposure image simulations seeded with [HST](../entities/hst.md) COSMOS galaxy morphologies, yielding 21.9 million objects.[^raw] Both catalogues pass a suite of null tests and are shown to be suitable for cosmic shear, galaxy-galaxy lensing, and joint clustering-lensing cosmology analyses when paired with their calibrated multiplicative bias priors and additive PSF-residual corrections.[^raw]

## Key Claims & Measurements

- **Survey coverage and depth:** The DES Y1 shape catalogues cover 1500 deg$^2$ (roughly 30% of the full 5000 deg$^2$ DES footprint, up from 140 deg$^2$ in DES Science Verification) with a median redshift of $0.59$ and a Y1 $r$-band detection limit of $M_{r,\mathrm{lim}} = 23.4$.[^raw]
- **Catalogue sizes:** `METACALIBRATION` ($riz$ bands) contains 34.8 million objects, and `IM3SHAPE` ($r$ band) contains 21.9 million objects.[^raw]
- **Multiplicative shear bias priors:** The $1\sigma$ uncertainty on the multiplicative shear calibration bias $m$ is estimated as $0.013$ (quoted as $\sigma_m \sim 1.2 \times 10^{-2}$ in the conclusions) for `METACALIBRATION` and $0.025$ (with mean $m = 0.0$) for `IM3SHAPE`.[^raw]
- **IM3SHAPE multiplicative bias error budget:** In quadrature, the `IM3SHAPE` $1\sigma$ uncertainty $\sigma_m = 2.5 \times 10^{-2}$ comprises calibration systematics ($1.8 \times 10^{-2}$), neighbour bias ($1.7 \times 10^{-2}$), PSF size bias ($0.4 \times 10^{-2}$ in the summary table; $\Delta m = 0.006$ for $\langle \Delta T_{\mathrm{PSF}}/T \rangle \sim 8.3 \times 10^{-4}$ scaled by 1.5 to $\sigma_m = 0.005$ in text), calibration statistical error ($0.2 \times 10^{-2}$), and stellar contamination ($0.1 \times 10^{-2}$).[^raw]
- **Astrometric accuracy:** Single-epoch `SCAMP` astrometry relative to UCAC-4 achieves 200–300 milliarcseconds RMS, while multi-epoch coadd refinement against 2MASS reaches 25–35 milliarcseconds internal RMS between exposures and $\sim 250$ milliarcseconds external RMS.[^raw]
- **Blinding factor:** Ellipticities were blinded prior to cosmological analysis via a rescaling factor $0.9 < f < 1.1$ applied to $|\eta| \equiv 2 \arctanh |e|$.[^raw]

## Key Equations & Formalism

- **Linear shear bias parameterization:**
  $$g_i = (1 + m_i) g_i^{\mathrm{tr}} + c_i$$
  where $g_i$ is the estimated shear component ($i \in \{1, 2\}$), $g_i^{\mathrm{tr}}$ is the true reduced shear, $m_i$ is the multiplicative shear calibration bias, and $c_i$ is the additive shear bias.[^raw]
- **PSF-leakage-expanded shear bias model:**
  $$g_i = (1 + m_i) g_i^{\mathrm{tr}} + \alpha e_i^{\mathrm{PSF}} + c_i$$
  where $e_i^{\mathrm{PSF}}$ is the point-spread function ellipticity and $\alpha$ quantifies linear PSF ellipticity leakage into the measured shear.[^raw]
- **Ellipticity blinding transformation:**
  $$|\eta| \equiv 2 \arctanh |e| \rightarrow f |\eta|$$
  where $|e|$ is the magnitude of the galaxy ellipticity confined to the unit disc and $0.9 < f < 1.1$ is a hidden blinding factor.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $e_1, e_2$ | Galaxy ellipticity components | dimensionless, $\|e\| < 1$ |
| $\gamma_1, \gamma_2$ | Gravitational shear components | dimensionless |
| $g_1, g_2$ | Reduced shear estimator components | dimensionless |
| $g_i^{\mathrm{tr}}$ | True reduced shear component | dimensionless |
| $m_i$ | Multiplicative shear calibration bias | dimensionless |
| $\sigma_m$ | $1\sigma$ uncertainty on multiplicative bias $m$ | dimensionless |
| $c_i$ | Additive shear bias component | dimensionless |
| $e_i^{\mathrm{PSF}}$ | Point-spread function ellipticity component | dimensionless |
| $\alpha$ | Linear PSF ellipticity leakage coefficient | dimensionless |
| $\Delta T_{\mathrm{PSF}} / T$ | Fractional PSF size residual | dimensionless |
| $f$ | Hidden shear blinding rescaling factor | dimensionless ($0.9 < f < 1.1$) |
| $M_{r,\mathrm{lim}}$ | DES Y1 $r$-band detection magnitude limit | mag ($23.4$) |

## Data, Mocks & Tools Used

- [DES Year 1](../entities/des-y1.md) — source imaging dataset ($griz$ bands over 1500 deg$^2$) and Y1 `Gold` detection catalogue.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera on the 4 m Blanco telescope at CTIO (0.263 arcsec pixel scale, 62 science CCDs with one failure on 30 Nov 2013).[^raw]
- [HST](../entities/hst.md) — ACS F814W imaging of the COSMOS field ($\sim 73,000$ whitened galaxies reaching $\sim 25.2$ mag in F814W and $\sim 27.9$ mag in DES $r$-band) used to seed `IM3SHAPE` calibration simulations.[^raw]
- **METACALIBRATION** (`entities/metacal`, candidate) — internal shear calibration pipeline using a Gaussian galaxy model applied to $riz$ bands.[^raw]
- **IM3SHAPE** (`entities/im3shape`, candidate) — maximum-likelihood bulge/disc galaxy model fitting pipeline applied to $r$-band data.[^raw]
- [SExtractor](../entities/sextractor.md) — object detection and star-galaxy `SPREAD_MODEL` (`MODEST`) classification.[^raw]
- [SCAMP](../entities/scamp.md) — single-epoch and multi-epoch astrometric calibration against UCAC-4 and 2MASS.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — parent Stage III weak lensing survey targeting 5000 deg$^2$.[^raw]
- [DES Year 1](../entities/des-y1.md) — primary survey data release for the shape catalogues.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — contiguous southern survey footprint overlapping DES Y1 ($-60^\circ \lesssim \delta \lesssim -40^\circ$).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — equatorial Stripe 82 overlap region ($-1.26^\circ < \delta < +1.26^\circ$) and earlier Stage I/II lensing comparison.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — COSMOS ACS imaging used for realistic galaxy morphologies in simulations.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming Stage IV weak lensing survey referenced for context.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — survey stage classification framework (Stage I–IV).[^raw]

## Concepts Covered

- [Cosmic Shear & Weak Lensing Shape Measurement](../concepts/cosmic-shear.md) — measurement of coherent galaxy shape distortions and shear calibration ($m, c, \alpha$).[^raw]
- **Metacalibration** (`concepts/metacalibration`, candidate) — internal calibration of noise, model, and selection biases by shearing real galaxy images.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF ellipticity leakage ($\alpha e^{\mathrm{PSF}}$), PSF size residuals ($\Delta T_{\mathrm{PSF}}/T$), and CCD glowing-edge masking (30 pixels).[^raw]
- **Shear Selection Bias** (`concepts/shear-selection-bias`, candidate) — representativeness bias induced by detection, cuts, or binning correlated with intrinsic shape or shear.[^raw]
- **Noise and Model Bias** (`concepts/noise-and-model-bias`, candidate) — maximum-likelihood estimator asymmetry bias ($\sim 10\%$ untreated) and galaxy-profile mismatch ($\sim 1\%$).[^raw]

## Limitations & Caveats

- **Multiplicative bias floor and PSF residuals:** Both catalogues retain residual multiplicative calibration uncertainties ($\sigma_m \sim 0.013$ for `METACALIBRATION`, $\sigma_m = 0.025$ for `IM3SHAPE`, with some `IM3SHAPE` terms correlated across tomographic redshift bins) and additive biases driven primarily by PSF model mis-estimation.[^raw]
- **Blinding implementation error:** Due to equivalent pipeline bugs, multiplicative calibration was inadvertently applied after the blinding transformation rather than before, partially undoing the blinding rescaling (though the impact is nearly multiplicative for small ellipticities).[^raw]
- **Partial survey coverage and CCD loss:** Y1 covers only 20% (1500 deg$^2$ at up to 4 tilings) of the planned 5-year DES survey with non-uniform weather coverage, and one of the 62 DECam CCDs failed on 30 November 2013.[^raw]
- **Edge masking:** Pixels within 30 pixels of CCD edges are excluded due to the "glowing-edge" effective pixel-size variation.[^raw]

## Key Figures

- `full_flowchart.pdf` — flowchart of the DES Y1 shape analysis pipeline from DES-DM calibrated products through single-epoch/MEDS processing to the `IM3SHAPE` and `METACALIBRATION` catalogues.[^raw]
- `footprint.pdf` — Albers equal-area projection of the DES Y1 `METACALIBRATION` galaxy density across the SPT overlap, SDSS Stripe 82, and D04 fields within the nominal 5-year DES footprint.[^raw]
- `DECam_00247641_46_nomodest.pdf` — DECam focal-plane/exposure diagnostic figure extracted in the raw archive.[^raw]
- `bulgefrac-grid-sim-v2.pdf` — `IM3SHAPE` simulation bulge-fraction grid diagnostic.[^raw]
- `c-vs-redshift-desbins-cosmos_eyeball.pdf` — additive shear bias $c$ versus redshift across DES bins using COSMOS eyeballed sample.[^raw]
- `cl_BB_mcal_im3.pdf` — B-mode angular power spectrum $C_\ell^{BB}$ null test for `METACALIBRATION` and `IM3SHAPE`.[^raw]
- `cosmos_20_i130035.pdf` — COSMOS galaxy stamp diagnostic (`i130035`).[^raw]
- `cosmos_20_i818174.pdf` — COSMOS galaxy stamp diagnostic (`i818174`).[^raw]
- `de1_de2_e1_e2.pdf` — ellipticity residual diagnostic in $(e_1, e_2)$.[^raw]
- `ellipticity-mag-hist-v2sim-vs-y1v2data.pdf` — ellipticity and magnitude distribution comparison between `IM3SHAPE` v2 simulations and Y1 data.[^raw]
- `gammat_field_centres.pdf` — tangential shear $\gamma_t$ around field centres null test.[^raw]
- `lin_split_psf1.pdf` — linear split test against PSF ellipticity component $e_1^{\mathrm{PSF}}$.[^raw]
- `lin_split_psf2.pdf` — linear split test against PSF ellipticity component $e_2^{\mathrm{PSF}}$.[^raw]
- `lin_split_psfsize.pdf` — linear split test against PSF size.[^raw]
- `lin_split_radius.pdf` — linear split test against galaxy radius.[^raw]

[^raw]: Zuntz, J. (2018). "Dark Energy Survey Year 1 results: weak lensing shape catalogues." 2018MNRAS.481.1149Z.
