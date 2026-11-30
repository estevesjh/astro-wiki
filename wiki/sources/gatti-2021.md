---
type: Source
title: "Dark energy survey year 3 results: weak lensing shape catalogue"
description: "Presents and characterizes the DES Year 3 weak lensing shape catalogue of 100,204,026 galaxies over ~4143 deg^2 using METACALIBRATION and Piff PSF modelling."
tags: ["weak-lensing", "shape-catalogue", "psf-modelling"]
aliases: ["2021MNRAS.504.4312G", "2011.03408"]
bibcode: "2021MNRAS.504.4312G"
arxiv: "2011.03408"
doi: "10.1093/mnras/stab918"
year: 2021
first_author: "Gatti, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.504.4312G"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.504.4312G"
    title: "Dark energy survey year 3 results: weak lensing shape catalogue"
    author: "human:gatti"
    last_modified: "2021-01-01T00:00:00Z"
---

# Gatti (2021): Dark energy survey year 3 results: weak lensing shape catalogue

## Summary
This paper presents and characterizes the weak gravitational lensing galaxy shape catalogue from the first three years of [Dark Energy Survey (DES)](../entities/des.md) observations ([DES Year 3](../entities/des-y3.md)), covering an effective area of $\sim 4143\,\mathrm{deg}^2$ in the $riz$ bands after foreground and bad-region masking.[^raw] Unlike [DES Year 1](../entities/des-y1.md), which produced two independent shape catalogues, DES Y3 relies on a single [METACALIBRATION](../entities/metacalibration.md) catalogue backed by an improved suite of image simulations and upgraded astrometric and point-spread function (PSF) modelling pipelines.[^raw]

Key methodological upgrades over DES Y1 include improved [DECam](../entities/decam.md) astrometric distortion solutions registered to [Gaia](../entities/gaia.md) DR1, PSF modelling in sky coordinates using **Piff** (`entities/piff`, candidate) with a `PixelGrid` model and `pixmappy` (`entities/pixmappy`, candidate) astrometry, and image-level brighter-fatter corrections that allow brighter stars ($m \sim 16.5$) to be retained for PSF estimation.[^raw] The paper also conducts a battery of empirical null tests—covering PSF residuals, focal-plane shear variations, tangential shear around field centers and stars, B-mode statistics, and stellar contamination via a colour-based kNN classifier—and generalizes the METACALIBRATION response formalism to shear two-point correlation functions.[^raw]

## Key Claims & Measurements
- **Catalogue size and sky coverage:** The DES Y3 weak lensing shape catalogue contains $100,204,026$ galaxies measured in the $riz$ bands over an effective area of $\sim 4143\,\mathrm{deg}^2$ (compared to $\sim 1321\,\mathrm{deg}^2$ for DES Y1 cosmic shear), drawn from a parent Gold catalogue of $326,049,983$ objects.[^raw]
- **Source density and shape noise:** The weighted source number density is $n_{\rm eff} = 5.59\,\mathrm{gal/arcmin}^2$ with a corresponding shape noise of $\sigma_e = 0.261$.[^raw]
- **Photometric and astrometric precision:** The Y3 dataset achieves $\sim 0.003$ magnitude photometric accuracy, with dominant astrometric calibration errors of $5\text{--}10\,\mathrm{milliarcsec}$ induced by atmospheric turbulence.[^raw]
- **Seeing distribution:** Across exposures used for shear measurements, the overall median PSF FWHM is $0.98''$ ($1.05''$ in $r$-band, $0.97''$ in $i$-band, and $0.93''$ in $z$-band).[^raw]
- **PSF star selection and split:** Candidate PSF stars span $m \approx 16.5\text{--}22$ (brightened from the Y1 cutoff of $\sim 18.5$ via brighter-fatter correction), with $\sim 80\%$ used to model the PSF and $\sim 20\%$ reserved for diagnostic null tests.[^raw]
- **Isotropy of the 2-point response:** Measuring the generalized two-point METACALIBRATION response $\langle R^{\rm 2pt} \rangle$ across $20$ angular bins from $2.5$ to $250\,\mathrm{arcmin}$ (with $100$ jackknives), shearing $e_1$ and $e_2$ separately yields a $\sim 0.4\%$ difference in $\langle R^{\rm 2pt} \rangle$ ($\sim 0.2\%$ in $\langle R \rangle$), confirming isotropy to the $0.2\%$ level and vanishing when the two components are averaged.[^raw]

## Key Equations & Formalism
- **Linear shear bias parameterization:**
  $$\hat{\boldsymbol{\gamma}} = m \boldsymbol{\gamma} + \mathbf{c}$$
  where $\hat{\boldsymbol{\gamma}}$ is the biased estimate of the true two-component gravitational shear $\boldsymbol{\gamma}$, $m$ is the multiplicative bias, and $\mathbf{c}$ is the additive (shear-independent) bias.[^raw]
- **Catalogue-level blinding transformation:**
  $$|\boldsymbol{\eta}| \equiv 2\,\mathrm{arctanh}|\mathbf{e}| \rightarrow f|\boldsymbol{\eta}|$$
  where $\mathbf{e}$ is the galaxy ellipticity and $0.9 < f < 1.1$ is a hidden rescaling factor that preserves confinement to the unit disc.[^raw]
- **METACALIBRATION Taylor expansion of ellipticity:**
  $$\mathbf{e} = \mathbf{e}\big|_{\gamma=0} + \mathbf{R}_\gamma \boldsymbol{\gamma} + \dots$$
  where $\mathbf{e}$ is the noisy, biased two-component ellipticity estimator and $\mathbf{R}_\gamma = \partial \mathbf{e} / \partial \boldsymbol{\gamma}|_{\gamma=0}$ is the shear response matrix.[^raw]
- **Generalized 2-point shear response estimator:**
  $$\langle \hat{R}^{\pm} \rangle = \langle R^{\rm 2pt} \rangle \pm \langle R^{\rm 2pt} \rangle$$
  showing that under isotropy the two-point response $\langle R^{\rm 2pt} \rangle$ can be estimated from $\xi_+$ ($\langle \hat{R}^+ \rangle / 2$) while $\langle \hat{R}^- \rangle$ cancels to zero.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n_{\rm eff}$ | Weighted effective source galaxy number density | $\mathrm{gal/arcmin}^2$ |
| $\sigma_e$ | Galaxy shape noise per ellipticity component | dimensionless |
| $\boldsymbol{\gamma}$ | True two-component gravitational shear | dimensionless |
| $\hat{\boldsymbol{\gamma}}$ | Biased shear estimator | dimensionless |
| $m$ | Multiplicative shear bias | dimensionless |
| $\mathbf{c}$ | Additive (shear-independent) shear bias | dimensionless |
| $\mathbf{e}$ | Two-component galaxy ellipticity ($e_1, e_2$) | dimensionless |
| $e_t, e_\times$ | Tangential and cross ellipticity components | dimensionless |
| $\mathbf{R}_\gamma$ | METACALIBRATION shear response matrix | dimensionless |
| $\langle R^{\rm 2pt} \rangle$ | Generalized two-point shear response | dimensionless |
| $\xi_+, \xi_-$ | Shear two-point correlation functions | dimensionless |
| $\boldsymbol{\eta}$ | Conformal ellipticity vector used in blinding | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — wide-field $griz$ imaging dataset ($\sim 4143\,\mathrm{deg}^2$ effective area) and DES Deep Fields (C3, X3, E2) $ugriz$ data.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera focal plane and astrometric distortion model.[^raw]
- [METACALIBRATION](../entities/metacalibration.md) — self-calibrating shear measurement pipeline implemented via [ngmix](../entities/ngmix.md) v1.0.0 and **ngmixer** (`entities/ngmixer`, candidate) v0.9.6.[^raw]
- **Piff** (`entities/piff`, candidate) — PSF modelling package (v0.2.2) using `PixelGrid` and `BasisPolynomial` in sky coordinates with **pixmappy** (`entities/pixmappy`, candidate) astrometry.[^raw]
- [SExtractor](../entities/sextractor.md) — object detection and `MAGAUTO` magnitude measurements for PSF star selection.[^raw]
- [2MASS](../entities/2mass.md) and [Gaia](../entities/gaia.md) — external astrometric reference catalogues (Gaia DR1 used for astrometric registration).[^raw]
- [HST](../entities/hst.md) and [COSMOS](../entities/cosmos.md) — HST-ACS `mu_class` in the COSMOS field used as the training set for the kNN star-galaxy classifier alongside **UltraVISTA** (`entities/ultravista`, candidate) $JHKs$ bands.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent imaging survey.
- [DES Year 3](../entities/des-y3.md) — primary dataset characterized in this work.
- [DES Year 1](../entities/des-y1.md) — baseline release for footprint, cutoff, and response comparisons.
- [DECam](../entities/decam.md) — camera and detector system.
- [METACALIBRATION](../entities/metacalibration.md) — primary shear measurement algorithm.
- [SExtractor](../entities/sextractor.md) — photometry/detection tool for star selection.
- [2MASS](../entities/2mass.md) — astrometric calibration reference.
- [Gaia](../entities/gaia.md) — DR1 astrometric reference catalogue.
- [HST](../entities/hst.md) — space-based training reference (`mu_class`).
- [COSMOS](../entities/cosmos.md) — calibration field for star-galaxy separation.
- [KiDS](../entities/kids.md), [HSC](../entities/hsc.md), [Euclid](../entities/euclid.md), [Rubin/LSST](../entities/rubin-lsst.md), and [WFIRST/Roman](../entities/wfirst.md) — contemporary and planned weak-lensing imaging surveys cited for context.

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — two-point shear correlation statistics ($\xi_\pm$), B-mode null tests, and multiplicative/additive shear bias calibration.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF modelling in sky coordinates, brighter-fatter effect correction, tree rings, and focal-plane/stellar contamination systematics.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — cosmological motivation ($w$, $\Omega_{\rm m}$) for controlling weak-lensing shear systematics.

## Limitations & Caveats
- **Blending bias not empirically corrected:** The DES Y3 METACALIBRATION implementation does not empirically correct for blending of unresolved galaxies; overall calibration relies on external image simulations, with empirical **metadetection** (`entities/metadetection`, candidate) deferred to future DES releases.[^raw]
- **Residual tree-ring and astrometric errors:** Although modelling the PSF in sky coordinates reduces tree-ring patterns, residual tree-ring features remain (especially in PSF size), and atmospheric turbulence introduces $5\text{--}10\,\mathrm{milliarcsec}$ astrometric distortions.[^raw]
- **Sub-percent response anisotropy:** Differences between $e_1$ and $e_2$ shear responses ($\sim 0.2\%$ on $\langle R \rangle$) arise from PSF anisotropies or oriented masks, though averaging the two components mitigates the bias.[^raw]
- **Single-pipeline reliance:** Unlike DES Y1, DES Y3 produces only one shape catalogue, placing greater reliance on the fidelity of the companion image simulations for absolute shear calibration.[^raw]

## Key Figures
- `B_modes_bins.pdf` — B-mode null test across tomographic or angular bins.[^raw]
- `COSEBIsB.pdf` — COSEBIs B-mode null test diagnostic.[^raw]
- `binaries.pdf` — diagnostic related to binary star removal/contamination.[^raw]
- `ccds_meane.pdf` — mean galaxy ellipticity across DECam CCDs.[^raw]
- `dpsf_colour_r-z_PSF.pdf` — PSF residual diagnostic as a function of $r-z$ colour.[^raw]
- `dpsf_mag_nocolsplits.pdf` — PSF residual diagnostic as a function of magnitude.[^raw]
- `e_PSF_y3y1.pdf` — comparison of PSF ellipticity between DES Y3 and DES Y1.[^raw]
- `e_PSFsize_y3y1.pdf` — comparison of PSF size between DES Y3 and DES Y1.[^raw]
- `e_size_ratio.pdf` — mean galaxy ellipticity as a function of galaxy-to-PSF size ratio.[^raw]
- `e_snr.pdf` — mean galaxy ellipticity as a function of signal-to-noise ratio.[^raw]
- `e_syst_final.pdf` — summary of additive/systematic ellipticity null tests.[^raw]
- `focal_plane_meane.pdf` — mean galaxy ellipticity mapped in focal-plane coordinates.[^raw]
- `gammat_field_centers.pdf` — tangential shear null test around exposure field centers.[^raw]
- `gammat_stars.pdf` — tangential shear null test around stars.[^raw]
- `neffw.pdf` — spatial distribution of weighted effective source number density across the DES Y3 footprint.[^raw]

[^raw]: Gatti, M. (2021). "Dark energy survey year 3 results: weak lensing shape catalogue." 2021MNRAS.504.4312G.
