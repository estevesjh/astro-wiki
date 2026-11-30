---
type: Source
title: "Mitigating Shear-dependent Object Detection Biases with Metacalibration"
description: "Introduces Metadetection, extending Metacalibration by shearing full image regions and re-running object detection on sheared images to eliminate shear-dependent detection biases in blended galaxy scenes."
tags: ["weak-lensing", "shear-calibration", "blending"]
aliases: ["2020ApJ...902..138S", "1911.02505"]
bibcode: "2020ApJ...902..138S"
arxiv: "1911.02505"
doi: "10.3847/1538-4357/abb595"
year: 2020
first_author: "Sheldon, Erin S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJ...902..138S"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJ...902..138S"
    title: "Mitigating Shear-dependent Object Detection Biases with Metacalibration"
    author: "human:sheldon"
    last_modified: "2020-01-01T00:00:00Z"
---

# Sheldon (2020): Mitigating Shear-dependent Object Detection Biases with Metacalibration

## Summary

Standard implementations of [Metacalibration](../entities/metacalibration.md) achieve sub-percent weak lensing shear calibration for isolated galaxies, but exhibit few-percent shear biases when galaxies overlap ("blend") on the sky, with the bias worsening at higher galaxy number densities.[^raw] Sheldon et al. (2020) demonstrate that this bias arises not from blending itself, but from shear-dependent object detection: because atmospheric and instrumental point-spread-function (PSF) convolution occurs after gravitational shearing on the real sky, the topology of constant-surface-brightness contours—and thus the number of detected objects—depends on the underlying shear even in noiseless images.[^raw]

To remove this detection bias without relying on simulation-based calibration at the ~10% level, the authors introduce **Metadetection** (`entities/metadetection`, candidate), which applies artificial shears to larger image patches ($\sim 1\text{--}2$ arcminutes on a side) rather than pre-extracted postage stamps, and re-runs object detection and measurement independently on the unsheared and sheared images.[^raw] Moving the finite-difference shear derivative outside the ensemble average allows the resulting five catalogs (unsheared plus $\pm\gamma_1, \pm\gamma_2$) to be used without object matching, naturally capturing detection, selection, model, and noise biases simultaneously.[^raw]

The authors validate **Metadetection** (`entities/metadetection`, candidate) on galaxy-pair simulations and realistic [Dark Energy Survey (DES)](../entities/des.md)-like and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)-like image suites, and test two key practical limitations: incoherent shearing of the space between objects at different redshifts, and spatial PSF variation across large coadded patches.[^raw] Both effects yield residual multiplicative biases at the sub-percent level (a few tenths of a percent or smaller), demonstrating that **Metadetection** (`entities/metadetection`, candidate) can meet the stringent calibration requirements of future weak lensing surveys.[^raw]

## Key Claims & Measurements

- Standard [Metacalibration](../entities/metacalibration.md) run on a static pre-detected catalog suffers a few-percent shear measurement bias at current survey galaxy densities, increasing with galaxy number density, even when Multi-Object Fitting (MOF) deblending is applied.[^raw]
- Shear-dependent detection arises because PSF convolution follows gravitational shear, altering whether inner surface-brightness contours of nearby objects overlap or split; this occurs even in the absence of pixel noise.[^raw]
- Including object detection inside the [Metacalibration](../entities/metacalibration.md) loop (**Metadetection** (`entities/metadetection`, candidate)) removes shear-dependent detection biases in blended scenes using five un-matched catalogs (one unsheared and four sheared along $\pm\gamma_1, \pm\gamma_2$).[^raw]
- When testing the assumption that the space between objects is sheared coherently—by shearing individual objects without shearing the intervening space in realistic-density simulations—residual multiplicative biases are bounded at $\sim -0.3\%$.[^raw]
- In variable-PSF tests on round exponential galaxies ($r_{50} = 0.5\ \mathrm{arcsec}$, $\mathrm{SNR} > 20$) deconvolved with a constant central coadd PSF kernel, a single-epoch variable PSF yields a multiplicative bias of $-0.0065 \pm 0.00044$, whereas coadding 30 epochs (expected for three bands in final [DES](../entities/des.md)) reduces the multiplicative bias to $-0.00035 \pm 0.00037$.[^raw]
- Running **Metadetection** (`entities/metadetection`, candidate) on real surveys requires patches of $\sim 1\text{--}2$ arcminutes on a side to avoid edge-driven detection inefficiencies, as well as symmetrical mask interpolation and propagation of correlated noise fields through coaddition.[^raw]

## Key Equations & Formalism

- **Linear Shear Response Expansion**: For a small applied shear $\boldsymbol{\gamma}$, a two-component ellipticity measurement $\boldsymbol{e}$ is expanded to first order as
  $$\boldsymbol{e} \approx \left.\boldsymbol{e}\right|_{\gamma=0} + \left.\frac{\partial \boldsymbol{e}}{\partial \boldsymbol{\gamma}}\right|_{\gamma=0} \boldsymbol{\gamma} + O(\boldsymbol{\gamma}^2) \equiv \left.\boldsymbol{e}\right|_{\gamma=0} + \boldsymbol{R}\boldsymbol{\gamma} + O(\boldsymbol{\gamma}^2)$$
  where $\boldsymbol{R}$ is the $2\times 2$ shear response matrix with components $R_{ij} = \partial e_i / \partial \gamma_j$.[^raw]

- **Finite-Difference Response Estimator**: For an individual measurement on images sheared by $\pm\gamma_j$ ($\Delta\gamma_j = 2\gamma_j$, with $\gamma_j \sim 0.01$),
  $$R_{ij} \approx \frac{e_i^{+} - e_i^{-}}{\Delta\gamma_j}$$
  where $e_i^{+/-}$ is the $i$-th ellipticity component measured on the positively/negatively sheared image.[^raw]

- **Mean Shear Recovery**: The ensemble mean shear is estimated from the inverse mean response matrix and mean ellipticity,
  $$\langle \boldsymbol{\gamma} \rangle \approx \langle \boldsymbol{R} \rangle^{-1} \langle \boldsymbol{e} \rangle$$
  which in standard [Metacalibration](../entities/metacalibration.md) averages per-object responses over a single static catalog.[^raw]

- **Metadetection Ensemble Response**: Because re-running detection on sheared images produces distinct catalogs, the derivative is moved outside the ensemble average:
  $$\langle R_{ij} \rangle = \frac{\langle e_i^{+} \rangle - \langle e_i^{-} \rangle}{\Delta\gamma_j}$$
  where $\langle e_i^{+/-} \rangle$ are ensemble averages over the catalogs detected on the positively and negatively sheared images without object matching.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\boldsymbol{\gamma}$ | Two-component gravitational shear ($\gamma_1, \gamma_2$) | dimensionless |
| $\boldsymbol{e}$ | Two-component galaxy ellipticity measurement ($e_1, e_2$) | dimensionless |
| $\boldsymbol{R}$ | $2\times 2$ shear response matrix, $R_{ij} = \partial e_i / \partial \gamma_j$ | dimensionless |
| $\Delta\gamma_j$ | Finite-difference shear step ($2\gamma_j$, with $\gamma_j \sim 0.01$) | dimensionless |
| $e_i^{+/-}$ | $i$-th ellipticity component measured on $\pm\gamma_j$ sheared image | dimensionless |
| $r_{50}^{\mathrm{disk}}$ | Half-light radius of simulated galaxy disk component | arcsec |
| $\beta$ | Moffat PSF profile shape parameter ($\beta = 2.5$ in pair tests) | dimensionless |

## Data, Mocks & Tools Used

- [GalSim](../entities/galsim.md) — Used to generate galaxy models, perform PSF convolutions, and render simulated images.[^raw]
- **SEP** (`entities/sep`, candidate) / [SExtractor](../entities/sextractor.md) — Python wrapper and thresholding source detection software used to test shear-dependent object detection.[^raw]
- [ngmix](../entities/ngmix.md) — Used for object shape measurements, [Metacalibration](../entities/metacalibration.md), and Multi-Object Fitting (MOF) deblending.[^raw]
- **WeakLensingDeblending** (`entities/weaklensingdeblending`, candidate) — Used to generate galaxy catalogs and survey properties mimicking 5-year [DES](../entities/des.md) and 10-year [Rubin/LSST](../entities/rubin-lsst.md) $r, i, z$-band coadds.[^raw]

## Entities Mentioned

- [Metacalibration](../entities/metacalibration.md) — Baseline self-calibrating shear measurement method tested and extended in this work.[^raw]
- **Metadetection** (`entities/metadetection`, candidate) — Generalized [Metacalibration](../entities/metacalibration.md) algorithm introduced in this paper that includes object detection in the shearing loop.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target survey motivating the 5-year coadd simulation parameters and multi-epoch PSF variation tests.[^raw]
- [DES Year 1](../entities/des-y1.md) — Source of the Multi-Object Fitting (MOF) deblending methodology compared in this work.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future Stage-IV survey motivating the 10-year coadd depth, high blending density, and camera-rotation mask cancellation discussion.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Referenced for thresholding object detection pipelines and simulation-based shear calibration.[^raw]
- [KiDS](../entities/kids.md) — Referenced for simulation-based weak lensing shear calibration (KiDS-450).[^raw]
- [GalSim](../entities/galsim.md) — Image simulation and convolution software.[^raw]
- [SExtractor](../entities/sextractor.md) — Thresholding source detection software exhibiting shear-dependent detection bias.[^raw]
- **SEP** (`entities/sep`, candidate) — Python wrapper for [SExtractor](../entities/sextractor.md).[^raw]
- [ngmix](../entities/ngmix.md) — Galaxy fitting, MOF, and [Metacalibration](../entities/metacalibration.md) implementation.[^raw]
- **WeakLensingDeblending** (`entities/weaklensingdeblending`, candidate) — [LSST DESC](../entities/lsst-desc.md) package used to generate realistic galaxy populations.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing shear estimation and multiplicative bias calibration.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Role of PSF convolution in breaking surface-brightness topology preservation under shear, plus spatially varying PSF deconvolution in coadds.[^raw]
- **Shear-Dependent Detection Bias** (`concepts/shear-dependent-detection-bias`, candidate) — Bias arising when object detection thresholds/splitting depend on gravitational shear after PSF convolution.[^raw]
- **Galaxy Blending** (`concepts/galaxy-blending`, candidate) — Overlapping galaxy light profiles on the sky in deep imaging surveys.[^raw]
- **Multi-Object Fitting (MOF)** (`concepts/multi-object-fitting`, candidate) — Model-based deblending method tested alongside [Metacalibration](../entities/metacalibration.md).[^raw]

## Limitations & Caveats

- **Coherent Space-Shearing Assumption**: **Metadetection** (`entities/metadetection`, candidate) shears the entire image coherently, whereas real data contain objects at different redshifts sheared by different amounts; leaving the intervening space unsheared produces residual biases of $\sim -0.3\%$, with an unexplained density trend in the DES-like case.[^raw]
- **Constant-PSF FFT Deconvolution**: Efficient FFT-based deconvolution assumes a spatially constant PSF (taken at the coadd center); while 30-epoch coadding reduces the bias to $-0.00035 \pm 0.00037$, input images with edges inside the coadd patch must be excluded, reducing statistical precision.[^raw]
- **WCS, Masking, and Correlated Noise**: Non-trivial World Coordinate System (WCS) distortions, missing-data mask interpolation (requiring 90-degree compensating masks or camera rotations), and correlated noise propagation across $\sim 1\text{--}2$ arcminute patches remain to be fully validated on real survey data.[^raw]
- **Downstream Catalog Propagation**: Because the five **Metadetection** (`entities/metadetection`, candidate) catalogs cannot be matched object-by-object without re-introducing selection bias, downstream tasks such as photometric redshift binning and tomographic response weighting require ensemble-level weights across all five catalogs.[^raw]

## Key Figures

- `toy.pdf` / `toy.png` — Toy illustration showing that shearing before PSF convolution (as on the real sky) changes whether inner surface-brightness contours of two blended objects overlap, inducing shear-dependent detection.[^raw]
- `bdk-comb.png` — Example simulated bulge+disk+knots galaxy pair images at separations of 1.0, 1.5, 2.0, 3.0, and 4.0 arcsec (pixel scale 0.263 arcsec).[^raw]
- `toy-no-full-scene.pdf` / `toy-no-full-scene.png` — Toy illustration of the extreme limit where objects are sheared independently without shearing the space between them.[^raw]
- `des_gri.jpg`, `lsst_gri.jpg`, `pairs-mc-bdkpair.pdf`, `pspsf.pdf`, `psxi.pdf` — Additional figure files present in the raw directory for simulated survey scenes, pair tests, and variable-PSF tests.[^raw]

[^raw]: Sheldon, Erin S. (2020). "Mitigating Shear-dependent Object Detection Biases with Metacalibration." 2020ApJ...902..138S.
