---
type: Entity
title: "lensfit"
description: "Bayesian likelihood-based model-fitting weak gravitational lensing shape measurement pipeline used in CFHTLenS and KiDS."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:55Z }
sources:
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "giblin-2021"
    resource: "../sources/giblin-2021.md"
    title: "KiDS-1000 catalogue: Weak gravitational lensing shear measurements"
    author: "human:giblin-benjamin"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hildebrandt-2017"
    resource: "../sources/hildebrandt-2017.md"
    title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
    author: "human:hildebrandt-h"
    last_modified: 2017-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "miller-2013"
    resource: "../sources/miller-2013.md"
    title: "Bayesian galaxy shape measurement for weak lensing surveys - III. Application to the Canada-France-Hawaii Telescope Lensing Survey"
    author: "human:miller-l"
    last_modified: 2013-01-01T00:00:00Z
---

# lensfit

## Overview

`lensfit` is a Bayesian model-fitting weak gravitational lensing shear and galaxy shape measurement pipeline designed for multi-exposure ground-based imaging surveys.[^miller-2013][^giblin-2021] It measures galaxy ellipticities $(e_1, e_2)$ by simultaneously fitting a point-spread-function (PSF)-convolved two-component galaxy model—comprising an exponential disk and a de Vaucouleurs bulge—across multiple dithered individual exposures without interpolating or co-adding the images.[^miller-2013][^giblin-2021] To isolate the shear-sensitive ellipticity parameters, the algorithm performs Bayesian marginalisation over five nuisance parameters: galaxy position $(x, y)$, size $r$, flux, and bulge fraction $B$, using empirically motivated priors such as disk size distributions derived from [HST](../entities/hst.md) WFPC2 Groth Strip observations.[^miller-2013]

Because the production pipeline modifies the shear estimator from a posterior probability estimator to a likelihood estimator in order to avoid sensitivity-correction anisotropy, `lensfit` requires calibration for noise bias.[^miller-2013] In [CFHTLenS](../entities/cfhtlens.md), this multiplicative noise-bias calibration was derived empirically from matched image simulations and propagated into a systematic error covariance matrix.[^miller-2013] Subsequent releases of [KiDS](../entities/kids.md) introduced a self-calibrating version of `lensfit` validated on end-to-end image simulations, later refined into a hybrid calibration scheme combining `lensfit` self-calibration with dedicated $r$-band image simulations.[^hildebrandt-2017][^giblin-2021]

## Key Facts

- **Subtype:** code
- **Domain:** Weak gravitational lensing shape measurement and shear calibration[^miller-2013][^giblin-2021]
- **Key Specifications:** Fits a PSF-convolved two-component (exponential disk plus de Vaucouleurs bulge) model simultaneously across dithered exposures without co-addition; marginalises over $(x, y)$, size $r$, flux, and bulge fraction $B$; models spatially and temporally varying PSFs on individual exposures including CCD chip discontinuities (e.g., across **MegaCam** (`entities/megacam`, candidate)); uses a likelihood-based estimator paired with simulation-based noise-bias calibration or self-calibration.[^miller-2013][^hildebrandt-2017][^giblin-2021]

## Relevance

`lensfit` has served as the primary shear measurement engine for several landmark wide-field weak gravitational lensing surveys and cluster mass-calibration studies:

- **CFHTLenS ($154\,\mathrm{deg}^2$):** Extended `lensfit` to real ground-based [CFHTLS](../entities/cfhtls.md) Wide data across 171 **MegaCam** (`entities/megacam`, candidate) pointings in the $i'$ band down to $i'_{\rm AB} < 24.7$ (signal-to-noise ratio $\nu_{\rm SN} \gtrsim 10$, and down to $\sim 7$ for the faintest sources), with noise bias calibrated using two independent suites of **GREAT** (`entities/great`, candidate) and **SkyMaker** (`entities/skymaker`, candidate) image simulations.[^miller-2013]
- **KiDS-450 ($360.3\ \mathrm{deg}^2$ effective area):** Introduced a self-calibrating version of `lensfit` applied to $14{,}640{,}774$ galaxies in [KiDS](../entities/kids.md) $r$-band imaging, enabling a blinded tomographic [Cosmic Shear](../concepts/cosmic-shear.md) measurement of $S_8 = 0.745 \pm 0.039$ ($2.3\sigma$ tension with [Planck](../entities/planck.md) 2015 under the [$S_8$ Tension](../concepts/s8-tension.md) framework).[^hildebrandt-2017]
- **KiDS-DR3 cluster mass calibration ($360.3\ \mathrm{deg}^2$ effective area):** Provided `lensfit` $r$-band shapes for $\sim 15$ million galaxies ($n_{\mathrm{eff}} = 8.53\ \mathrm{arcmin}^{-2}$ total; $\sim 3.15\ \mathrm{arcmin}^{-2}$ after background selection) to measure stacked [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) profiles and calibrate $6\,962$ [AMICO](../entities/amico.md) galaxy clusters at $0.1 \le z < 0.6$.[^bellagamba-2019]
- **KiDS-1000 ($777.4\ \mathrm{deg}^2$ effective area):** Measured galaxy shapes from deep $r$-band **OmegaCAM** (`entities/omegacam`, candidate) exposures for $31{,}446{,}584$ galaxies ($n_\mathrm{eff} = 8.43\,\mathrm{arcmin}^{-2}$, $\sigma_\epsilon = 0.273$) using hybrid `lensfit` self-calibration and $r$-band image simulations; paired with [BPZ](../entities/bpz.md) [Photometric Redshifts](../concepts/photometric-redshifts.md) and a self-organising map (SOM) `gold` selection, the tomographic sample retains $21{,}262{,}011$ galaxies ($n_{\rm eff,gold} = 6.17\,\mathrm{arcmin}^{-2}$, $\sigma_{\epsilon,\mathrm{gold}} = 0.265$) that pass PSF and shear null tests.[^giblin-2021][^hildebrandt-2021]

## Related

- [CFHTLenS](../entities/cfhtlens.md) — Survey for which the multi-exposure `lensfit` likelihood pipeline and simulation noise-bias calibration were developed and deployed[^miller-2013]
- [CFHTLS](../entities/cfhtls.md) — Wide $i'$-band imaging survey processed with `lensfit` for CFHTLenS[^miller-2013]
- [KiDS](../entities/kids.md) — Survey adopting self-calibrating and hybrid-calibrated `lensfit` shape catalogues in KiDS-450 and KiDS-1000[^hildebrandt-2017][^giblin-2021][^hildebrandt-2021]
- [KiDS-DR3](../entities/kids-dr3.md) — Data release whose `lensfit` $r$-band shear catalogue calibrated [AMICO](../entities/amico.md) galaxy cluster masses[^bellagamba-2019]
- [HST](../entities/hst.md) — WFPC2 Groth Strip observations providing empirical disk size priors for `lensfit` marginalisation[^miller-2013]
- **MegaCam** (`entities/megacam`, candidate) — Optical mosaic camera whose inter-CCD PSF discontinuities are modelled by `lensfit` in CFHTLenS[^miller-2013]
- **OmegaCAM** (`entities/omegacam`, candidate) — Wide-field camera supplying the deep $r$-band exposures measured with `lensfit` in KiDS-1000[^giblin-2021]
- **GREAT** (`entities/great`, candidate) — Simulation suite used to calibrate `lensfit` multiplicative noise bias in CFHTLenS[^miller-2013]
- **SkyMaker** (`entities/skymaker`, candidate) — Image simulation tool used alongside GREAT to validate and calibrate `lensfit` noise bias in CFHTLenS[^miller-2013]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe measured from `lensfit` shape catalogues in CFHTLenS and KiDS[^hildebrandt-2017][^giblin-2021]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Spatially and temporally varying PSF and detector discontinuities modelled across individual exposures by `lensfit`[^miller-2013][^giblin-2021]
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Stacked cluster weak-lensing observable measured with `lensfit` shapes in KiDS-DR3[^bellagamba-2019]

## Source History

- [miller-2013](../sources/miller-2013.md) — Formulates the full Bayesian multi-exposure likelihood `lensfit` pipeline, applies it to $154\,\mathrm{deg}^2$ of CFHTLenS data, and calibrates noise bias with GREAT and SkyMaker simulations.
- [hildebrandt-2017](../sources/hildebrandt-2017.md) — Introduces a self-calibrating version of `lensfit` validated on end-to-end image simulations for the KiDS-450 tomographic cosmic shear analysis.
- [bellagamba-2019](../sources/bellagamba-2019.md) — Uses `lensfit` $r$-band shear measurements in KiDS-DR3 to perform the first weak-lensing mass calibration of AMICO galaxy clusters.
- [giblin-2021](../sources/giblin-2021.md) — Presents and validates the KiDS-1000 `lensfit` shear catalogue using a hybrid self-calibration and $r$-band image simulation scheme.
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — Reports the KiDS-1000 `lensfit` source catalogue counts, effective number densities, and shape dispersions across the full and SOM `gold` tomographic samples.

[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. human:bellagamba-fabio. 2019.
[^giblin-2021]: KiDS-1000 catalogue: Weak gravitational lensing shear measurements. human:giblin-benjamin. 2021.
[^hildebrandt-2017]: KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing. human:hildebrandt-h. 2017.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^miller-2013]: Bayesian galaxy shape measurement for weak lensing surveys - III. Application to the Canada-France-Hawaii Telescope Lensing Survey. human:miller-l. 2013.
