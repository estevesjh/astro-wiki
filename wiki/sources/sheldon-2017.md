---
type: Source
title: "Practical Weak-lensing Shear Measurement with Metacalibration"
description: "Extends Metacalibration with a formalism for selection-bias correction and an empirical image-level correction for correlated noise, achieving shear recovery better than one part in a thousand."
tags: ["weak-lensing", "shear-measurement", "metacalibration"]
aliases: ["2017ApJ...841...24S", "1702.02601"]
bibcode: "2017ApJ...841...24S"
arxiv: "1702.02601"
doi: "10.48550/arXiv.1702.02601"
year: 2017
first_author: "Sheldon, Erin S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...841...24S"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...841...24S"
    title: "Practical Weak-lensing Shear Measurement with Metacalibration"
    author: "human:sheldon"
    last_modified: "2017-01-01T00:00:00Z"
---

# Sheldon (2017): Practical Weak-lensing Shear Measurement with Metacalibration

## Summary

[Metacalibration](../entities/metacalibration.md) measures weak gravitational lensing shear directly from imaging data without requiring prior information about galaxy morphologies or external calibration from image simulations.[^raw] The method deconvolves the point-spread function (PSF) from each galaxy image, applies a small known artificial shear, reconvolves with a slightly dilated circular PSF to suppress amplified high-frequency noise, and computes the finite-difference response $\mathbf{R}$ of a chosen shear estimator $\mathbf{e}$ to the applied shear.[^raw] This empirical response corrects both model bias and noise bias in standard moment-based or model-fitting shape estimators.[^raw]

In this paper, Sheldon & Huff (2017) generalize [Metacalibration](../entities/metacalibration.md) to handle practical survey challenges, including low signal-to-noise ratio ($S/N$) galaxies, detection thresholds, selection cuts on measured properties, stellar contamination, and missing pixel data.[^raw] They derive a formalism that separates the shear response of the estimator ($\mathbf{R}_\gamma$) from the response induced by selection functions ($S^+$ and $S^-$ under positive and negative artificial shears), and they identify that correlated noise introduced by the deconvolution-shear-reconvolution process becomes a dominant bias at low $S/N$.[^raw] Using large image simulations of parametric and real galaxy profiles with realistic PSFs, the authors demonstrate shear recovery accurate to better than $10^{-3}$ across all tested regimes.[^raw]

## Key Claims & Measurements

- **Part-in-a-thousand shear accuracy:** Across simulations with parametric and real galaxy images, 5% PSF ellipticity variations, few-percent input shears, detection thresholds, stellar contamination, missing data, and selection cuts, the [Metacalibration](../entities/metacalibration.md) formalism recovers the input shear to better than $10^{-3}$.[^raw]
- **Insensitivity to applied shear step:** Testing artificial shear steps between $\gamma = 0.001$ and $\gamma = 0.05$ yields consistent results; the fiducial step is set to $\gamma = 0.01$ ($\Delta\gamma = 2\gamma = 0.02$).[^raw]
- **PSF anisotropy impact on response:** Reconvolving by a circular dilated PSF removes most additive PSF biases, though strong PSF anisotropy oriented along the image diagonal can cause diagonal elements of $\langle\mathbf{R}\rangle$ to differ by up to a few parts in a thousand.[^raw]
- **Correlated noise detrending vs. image-level fix:** An alternative noise-detrending scheme ($\Delta \mathbf{R} \simeq 2 A n \Delta n$) leaves a residual multiplicative bias of $m \sim 2 \times 10^{-3}$ in real-galaxy simulations, while forward-simulating exponential or Gaussian galaxy models leaves $m \sim 4 \times 10^{-3}$, both underperforming the main image-level correlated-noise correction.[^raw]
- **Subset estimation variance:** Computing detrending corrections on random subsets of 1%, 5%, and 10% of the catalog increases the recovered shear variance by 4.4%, 0.8%, and 0.3%, respectively (from 100 bootstrap samples).[^raw]
- **Maximum-likelihood forward modeling:** A Gaussian forward-modeling estimator tested on bulge+disk+knot simulations achieves similar shear-recovery accuracy to adaptive moments without explicit PSF correction, with a shear response distribution peaking near $0.7$ for high-$S/N$ disk-dominated galaxies (expected ideal response $1$, versus $\sim 2$ for distortion-style adaptive moments) and a symmetric response around zero for stars.[^raw]

## Key Equations & Formalism

- **Taylor expansion of a noisy ellipticity estimator** $\mathbf{e} = (e_1, e_2)$ about zero shear $\boldsymbol{\gamma}$:
  $$\mathbf{e} = \mathbf{e}\big|_{\gamma=0} + \frac{\partial \mathbf{e}}{\partial \boldsymbol{\gamma}}\bigg|_{\gamma=0}\boldsymbol{\gamma} + \dots \equiv \mathbf{e}\big|_{\gamma=0} + \mathbf{R}\boldsymbol{\gamma} + \dots$$
  where $\mathbf{R} \equiv \partial \mathbf{e}/\partial \boldsymbol{\gamma}|_{\gamma=0}$ is the $2\times 2$ shear response matrix.[^raw]
- **Mean shear estimator** assuming random intrinsic galaxy orientations ($\langle\mathbf{e}\rangle|_{\gamma=0} \approx \mathbf{0}$):
  $$\langle \boldsymbol{\gamma} \rangle \approx \langle \mathbf{R} \rangle^{-1} \langle \mathbf{e} \rangle \approx \langle \mathbf{R} \rangle^{-1} \langle \mathbf{R} \boldsymbol{\gamma} \rangle$$
  which calibrates ensemble shear estimates using the mean response matrix.[^raw]
- **Finite-difference shear response** for component $(i,j)$:
  $$R_{i,j} = \frac{e_i^+ - e_i^-}{\Delta \gamma_j}$$
  where $e_i^+$ and $e_i^-$ are measured on images sheared by $+\gamma$ and $-\gamma$ along component $j$, with $\Delta\gamma_j = 2\gamma_j$.[^raw]
- **Fourier-space Metacalibration image operation:**
  $$\tilde{I}(\gamma) = \left[ \left( \tilde{I}/\tilde{P} \right) \oplus \gamma \right] \times \tilde{P}_d$$
  where $\tilde{I}$ and $\tilde{P}$ are the Fourier transforms of the image and original PSF, $\oplus$ denotes shearing, and $\tilde{P}_d$ is the Fourier transform of the dilated circular reconvolution PSF.[^raw]
- **Correlated noise scaling** in the observed shear response $\mathbf{R}^{\mathrm{obs}}$:
  $$\mathbf{R}^{\mathrm{obs}} = \mathbf{R} + \mathbf{R}_{\mathrm{noise}} = \mathbf{R} + A n^2$$
  where $n$ is the image noise level and $A$ is a proportionality constant.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{e} = (e_1, e_2)$ | Two-component galaxy ellipticity / shear estimator | dimensionless |
| $\boldsymbol{\gamma} = (\gamma_1, \gamma_2)$ | Two-component gravitational lensing shear | dimensionless |
| $\mathbf{R}$ | $2\times 2$ shear response matrix ($\partial \mathbf{e}/\partial \boldsymbol{\gamma}$) | dimensionless |
| $\mathbf{R}_\gamma$ | Shear response of the ellipticity estimator | dimensionless |
| $\langle \mathbf{R} \rangle$ | Ensemble mean shear response matrix | dimensionless |
| $e_i^+, e_i^-$ | Ellipticity component measured on $+\gamma$ and $-\gamma$ sheared images | dimensionless |
| $\Delta \gamma_j$ | Finite-difference shear interval ($2\gamma_j$) | dimensionless |
| $\tilde{I}, \tilde{P}$ | Fourier transforms of the galaxy image and original PSF | — |
| $\tilde{P}_d$ | Fourier transform of the dilated circular reconvolution PSF | — |
| $S, S^+, S^-$ | Selection probability on unsheared and $\pm\gamma$-sheared quantities | dimensionless |
| $n, \Delta n$ | Image noise level and added noise offset for detrending | image flux units |
| $\mathbf{R}_{\mathrm{noise}}$ | Correlated-noise bias contribution to the observed response ($A n^2$) | dimensionless |
| $m$ | Multiplicative shear calibration bias | dimensionless |

## Data, Mocks & Tools Used

- [Metacalibration](../entities/metacalibration.md) — Core shear calibration method developed and tested on simulated galaxy images.[^raw]
- [GalSim](../entities/galsim.md) — Image simulation and manipulation software used to generate galaxy/PSF simulations and test noise isotropization/whitening.[^raw]
- **egret** (`entities/egret`, candidate) — Simulation package acknowledged for generating image simulations.[^raw]

## Entities Mentioned

- [Metacalibration](../entities/metacalibration.md) — Subject of the paper; self-calibrating weak-lensing shear measurement method.[^raw]
- [GalSim](../entities/galsim.md) — Used for image simulations and testing noise whitening/isotropization.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical aberrations measured in DES data used in simulations; cited for survey context.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Cited for simulation-calibrated weak-lensing shear measurements.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Cited as an upcoming/current deep imaging survey providing deep prior data.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a future wide-field imaging survey requiring part-in-a-thousand shear accuracy.[^raw]
- [Euclid Mission](../entities/euclid.md) — Cited as a future space-based weak-lensing survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Cited as a future space-based weak-lensing survey.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing distortion of background galaxy shapes and two-point shear correlations.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF convolution, deconvolution, circular dilated reconvolution, and PSF anisotropy effects on shear response.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Tangential shear around galaxies, clusters, and voids referenced as weak-lensing applications requiring projected response matrices.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Expansion history and growth of structure probed via weak gravitational lensing.[^raw]

## Limitations & Caveats

- **Small-shear approximation:** The formalism expands $\mathbf{e}$ to first order in $\boldsymbol{\gamma}$ and drops $\mathcal{O}(\gamma^2)$ and higher-order terms, including perturbations to the selection normalization $\int P(\mathbf{e}) S(\mathbf{e})\,d\mathbf{e}$.[^raw]
- **Correlated noise at low $S/N$:** Deconvolving and shearing noisy images introduces correlated noise that biases $\mathbf{R}$ proportionally to $n^2$ and requires an explicit image-level correction at low $S/N$.[^raw]
- **PSF knowledge requirement:** Robustness to stellar contamination assumes the PSF is well determined across the field.[^raw]
- **Noisy estimator sensitivity:** Very noisy shape estimators can produce complex response distributions; practitioners are advised to test new estimators in simulations before applying them to real data.[^raw]
- **Dilation resolution trade-off:** Reconvolving with a dilated PSF $\tilde{P}_d$ slightly degrades effective resolution to suppress amplified high-frequency deconvolution noise.[^raw]

## Key Figures

- `mcal-v14s01-Rnoise-detrend-R11.eps` — Linear trend of $\Delta R_{1,1}$ versus $2 n \Delta n$ in the real-galaxy simulation, confirming the $n^2$ scaling of correlated-noise response bias.[^raw]
- `R-bd29-bd29stars.eps` — Distribution of shear response $R$ in the bulge+disk+knot simulation for the forward-modeling maximum-likelihood estimator, showing a peak near $0.7$ for galaxies and symmetry around zero for stars.[^raw]
- `R-bdj03-bdj03stars.eps` — Shear response distribution for galaxies and stars in the `bdj03` simulation.[^raw]
- `example-gals-007.eps` — Example simulated galaxy postage stamps.[^raw]
- `mc-select-bias-thresh.eps` — Shear recovery bias under selection threshold cuts with Metacalibration selection-response correction.[^raw]
- `mc-select-bias-thresh-with-nocorr.eps` — Comparison of selection-threshold shear bias with and without selection-response correction.[^raw]
- `mcal-v14s01-s2n-and-r50-with-nsim.eps` — Signal-to-noise ratio ($S/N$) and half-light radius ($r_{50}$) distributions for the real-galaxy simulation.[^raw]
- `run-bdj03mcal02-r50.eps` — Shear recovery across galaxy size ($r_{50}$) in the `bdj03` simulation.[^raw]
- `run-bdj03mcal02-s2n.eps` — Shear recovery across signal-to-noise ratio ($S/N$) in the `bdj03` simulation.[^raw]
- `weaklens-approx.eps` — Test of the weak-shear linear approximation.[^raw]

[^raw]: Sheldon, Erin S. (2017). "Practical Weak-lensing Shear Measurement with Metacalibration." 2017ApJ...841...24S.
