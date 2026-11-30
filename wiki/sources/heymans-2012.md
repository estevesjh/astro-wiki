---
type: Source
title: "CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey"
description: "Presents the end-to-end CFHTLenS weak gravitational lensing pipeline, exposure-level PSF systematics mitigation, and science-ready shear and photometric redshift catalogues across 154 deg^2 of CFHTLS."
tags: ["weak-lensing", "cosmic-shear", "photometric-redshifts", "survey-pipeline"]
aliases: ["2012MNRAS.427..146H", "1210.0032"]
bibcode: "2012MNRAS.427..146H"
arxiv: "1210.0032"
doi: "10.48550/arXiv.1210.0032"
year: 2012
first_author: "Heymans, Catherine"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012MNRAS.427..146H"
sources:
  - id: "raw"
    resource: "../../raw/2012MNRAS.427..146H"
    title: "CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey"
    author: "human:heymans"
    last_modified: "2012-01-01T00:00:00Z"
---

# Heymans (2012): CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey

## Summary
CFHTLenS measures weak gravitational lensing across the full $154\text{ deg}^2$ of five-band ($u^*g'r'i'z'$) optical imaging from the Canada-France-Hawaii Telescope Legacy Survey (CFHTLS), reaching a $5\sigma$ point-source limiting magnitude of $i'_{\rm AB} \sim 25.5$ across four contiguous Wide fields (W1, W2, W3, and W4).[^raw] Earlier CFHTLS weak lensing analyses of $31\text{ deg}^2$ and $57\text{ deg}^2$ subsets uncovered pointing-to-pointing shear variations and redshift-scaling biases, motivating a complete rewrite of every stage of the data reduction, photometry, shape measurement, and systematics-testing pipeline.[^raw]

In the revised pipeline, `THELI` performs patch-wide astrometric and photometric calibration and applies a two-stage cosmic ray rejection routine that prevents the misclassification of bright stellar cores in sub-$0.7''$ seeing images.[^raw] Star-galaxy separation is performed chip-by-chip in the size-magnitude plane and purified in 4D colour space ($g'-r'$, $r'-i'$, $i'-z'$, $g'-z'$), while `lensfit` measures galaxy shapes through simultaneous joint model-fitting on un-re-pixelised individual $i'$-band exposures rather than median-coadded stacks that distort the effective PSF.[^raw]

To identify residual PSF contamination at the pointing level, CFHTLenS introduces a cosmology-insensitive, exposure-level star-galaxy cross-correlation test calibrated against $N$-body cosmic shear simulations, excising $25\%$ of observed fields alongside small empirical calibration corrections.[^raw] A cosmology-insensitive galaxy-galaxy lensing redshift-scaling test confirms the absence of significant redshift-dependent biases over $0.2 < z < 1.3$ once sources at $z < 0.2$ are excluded.[^raw]

## Key Claims & Measurements
- **Survey footprint and depth:** CFHTLenS spans $154\text{ deg}^2$ in $u^*g'r'i'z'$ to a $5\sigma$ point-source depth of $i'_{\rm AB} \sim 25.5$, divided across Wide fields W1 ($\sim 63.8\text{ deg}^2$), W2 ($\sim 22.6\text{ deg}^2$), W3 ($\sim 44.2\text{ deg}^2$), and W4 ($\sim 23.3\text{ deg}^2$).[^raw]
- **Seeing-selected lensing exposures:** Primary $i'$-band lensing observations were reserved for seeing better than $\sim 0.8\text{ arcsec}$, with typically 7 dithered exposures per pointing.[^raw]
- **Photometric and astrometric precision:** Patch-wide `THELI` calibration anchored to 2MASS and SDSS DR7 achieves field-to-field RMS relative photometry of $\sigma \sim 0.01\text{--}0.03\text{ mag}$ across all bands and internal astrometric RMS of $\sigma \sim 0.02''$.[^raw]
- **Stellar sample purification:** Requiring $>5\%$ of stellar candidates within $\sim 0.5\text{ mag}$ in 4D colour space ($g'-r'$, $r'-i'$, $i'-z'$, $g'-z'$) rejects $\sim 10\%$ of manually selected candidates from the size-magnitude locus.[^raw]
- **Field rejection rate:** Exposure-level star-galaxy cross-correlation testing removes $25\%$ of observed fields; a systematic search finds no correlation between failed fields and CFHT dome, telescope, camera, or atmospheric parameters.[^raw]
- **Redshift-scaling validation:** The galaxy-galaxy lensing signal follows the *WMAP5* $\Lambda$CDM prediction (indistinguishable from an open CDM model with $\Omega_\Lambda = 0$) across $0.2 < z < 1.3$, whereas $z < 0.2$ sources are excluded due to catastrophic photo-$z$ errors at $z < 0.1$.[^raw]

## Key Equations & Formalism
*(Note: Sections 3–5 containing the explicit systematics and two-point estimator equations are truncated in the provided source excerpt; only formalism elements directly present in the available text are summarized below.)*

- **Spatially varying PSF model:** Each pixel of the $i'$-band PSF is modeled in individual exposures as a 2D third-order polynomial of focal-plane position, with selected coefficients allowed to vary discontinuously across MegaCam CCD boundaries, characterised via unweighted quadrupole moments.[^raw]
- **Cosmology-insensitive redshift-scaling test:** Predicted galaxy-galaxy lensing ratios are integrated over the `BPZ` photometric redshift probability distribution $P(z)$ and compared against fiducial *WMAP5* $\Lambda$CDM and $\Omega_\Lambda = 0$ open-CDM curves, yielding indistinguishable predictions across $0.2 < z < 1.3$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $i'_{\rm AB}$ | $i'$-band AB apparent magnitude ($5\sigma$ limit $\sim 25.5$) | AB mag |
| $u^*g'r'i'z'$ | CFHT MegaCam five-band optical filter set | — |
| $\sigma$ | Field-to-field RMS uncertainty (photometry $\sim 0.01\text{--}0.03\text{ mag}$; astrometry $\sim 0.02''$) | mag or arcsec |
| $z$ | Galaxy photometric redshift | dimensionless |
| $P(z)$ | Individual galaxy photometric redshift probability distribution | — |
| $\Omega_\Lambda$ | Dark energy density parameter (tested at $\Omega_\Lambda = 0$ for cosmology insensitivity) | dimensionless |

## Data, Mocks & Tools Used
- [CFHTLenS](../entities/cfhtlens.md) — Target weak lensing survey catalogue and end-to-end analysis pipeline[^raw]
- [CFHTLS](../entities/cfhtls.md) — Parent $154\text{ deg}^2$ five-band Wide and Deep imaging dataset[^raw]
- [THELI](../entities/theli.md) — Data reduction pipeline for weighted-mean photometry stacks, two-stage cosmic ray rejection, and patch-wide calibration[^raw]
- [SExtractor](../entities/sextractor.md) — $i'$-band source detection and initial neural-network cosmic ray flagging[^raw]
- [BPZ](../entities/bpz.md) — Photometric redshift estimation producing individual $P(z)$ distributions[^raw]
- [lensfit](../entities/lensfit.md) — Simultaneous joint model-fitting shape measurement on un-re-pixelised individual exposures[^raw]
- [2MASS](../entities/2mass.md) — Astrometric reference catalogue paired with SDSS DR7[^raw]
- [SDSS](../entities/sdss.md) — Astrometric reference catalogue (DR7)[^raw]
- [WMAP](../entities/wmap.md) — *WMAP5* cosmology used as the fiducial reference in galaxy-galaxy lensing tests[^raw]
- **Elixir** (`entities/elixir`, candidate) — CADC instrument detrending and initial calibration pipeline[^raw]
- [Scamp](../entities/scamp.md) and [Swarp](../entities/swarp.md) — Astrometric and re-pixelisation tools evaluated for shape-measurement impact[^raw]
- **KSB+** (`entities/ksb`, candidate) — Moment-based PSF analysis used to clean the bright-star catalogue during cosmic ray unmasking[^raw]

## Entities Mentioned
- [CFHTLenS](../entities/cfhtlens.md) — Primary survey presented[^raw]
- [CFHTLS](../entities/cfhtls.md) — Source optical imaging survey[^raw]
- [THELI](../entities/theli.md) — Core pixel-reduction pipeline[^raw]
- [SExtractor](../entities/sextractor.md) — Object detection and cosmic ray detection software[^raw]
- [BPZ](../entities/bpz.md) — Photometric redshift code[^raw]
- [lensfit](../entities/lensfit.md) — Exposure-level shear measurement code[^raw]
- [2MASS](../entities/2mass.md) — Astrometric reference catalogue[^raw]
- [SDSS](../entities/sdss.md) — Astrometric reference catalogue and Stripe 82 pipeline application[^raw]
- [WMAP](../entities/wmap.md) — Fiducial cosmological parameter set (*WMAP5*)[^raw]
- [KiDS](../entities/kids.md) — VLT Survey Telescope survey adopting the CFHTLenS pipeline[^raw]
- [DES](../entities/des.md) — Upcoming weak lensing survey highlighted in conclusions[^raw]
- [HSC](../entities/hsc.md) — Upcoming weak lensing survey highlighted in conclusions[^raw]
- [Gaia](../entities/gaia.md) — ESA mission noted for future automated star selection[^raw]
- **MegaCam** (`entities/megacam`, candidate) — $1\text{ deg}^2$ imager on the 3.6m CFHT[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Two-point shear correlation measurement, $N$-body simulation noise calibration, and field-selection robustness[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Spatially varying pixelised PSF modeling across CCD boundaries, stellar-core cosmic ray misclassification, median-stack PSF distortion, and star-galaxy cross-correlations[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Gaussianised PSF photometry, `BPZ` $P(z)$ estimation, and $z < 0.2$ exclusion due to catastrophic $z < 0.1$ errors[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Cosmology-insensitive redshift-scaling verification across $0.2 < z < 1.3$[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Motivation for weak lensing growth-of-structure constraints on dark energy and modified gravity[^raw]

## Limitations & Caveats
- **25% field rejection:** Despite rewriting every stage of the pipeline, $25\%$ of observed fields fail the exposure-level PSF residual test and must be excluded, with no correlation found against dome, telescope, camera, or atmospheric parameters.[^raw]
- **Residual calibration corrections:** Small but significant empirical calibration corrections remain necessary alongside field selection.[^raw]
- **Low-redshift photo-$z$ cut:** Sources with $z < 0.2$ must be discarded because catastrophic photo-$z$ errors at $z < 0.1$ misclassify high-redshift galaxies at low redshift.[^raw]
- **Achromatic PSF and dispersion assumptions:** The $i'$-band PSF is assumed independent of star colour, and differential atmospheric dispersion between stars and galaxies is neglected for low-airmass observations.[^raw]
- **Manual intervention:** Chip-by-chip star-galaxy locus selection and manual inspection/refinement of automated `THELI` artifact masks are required.[^raw]

## Key Figures
- `A_obs_noise_sys.pdf` — Observed, noise, and systematic signal amplitudes in the field-level systematics analysis.[^raw]
- `Bmode.pdf` — B-mode null test on the CFHTLenS cosmic shear signal.[^raw]
- `Csys_comp.pdf` — Comparison of systematic correlation diagnostics.[^raw]
- `calib_field_select_impact.pdf` — Impact of empirical calibration and field selection on the measured signal.[^raw]
- `comp_large_scale_variance_field_by_field.pdf` — Field-by-field comparison of large-scale shear variance.[^raw]
- `delta_xi_sys.pdf` — Systematic contribution to the two-point shear correlation function.[^raw]
- `empirical_correction.pdf` — Empirical shear calibration correction.[^raw]
- `ge_tot_W1m0m0.pdf` — Exposure-level star-galaxy cross-correlation diagnostic for field W1m0m0.[^raw]
- `gg_lensing_test.pdf` — Cosmology-insensitive galaxy-galaxy lensing redshift-scaling test across $0.2 < z < 1.3$.[^raw]
- `mask_impact_on_xi.pdf` — Impact of manual vs. automated masking on the two-point shear correlation function.[^raw]
- `scatter_comp.pdf` — Comparison of observing/instrument parameters between passing and failed fields.[^raw]
- `xi_var_pcut.pdf` — Variation of the two-point shear correlation function with the field-selection threshold.[^raw]

[^raw]: Heymans, Catherine (2012). "CFHTLenS: the Canada-France-Hawaii Telescope Lensing Survey." 2012MNRAS.427..146H.
