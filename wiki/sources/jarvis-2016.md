---
type: Source
title: "The DES Science Verification weak lensing shear catalogues"
description: "Presents and validates two independent multi-epoch weak lensing shear catalogues (im3shape and ngmix) for the Dark Energy Survey Science Verification SPT-East field."
tags: ["weak-lensing", "shear-catalogues", "des-sv"]
aliases: ["2016MNRAS.460.2245J", "1507.05603"]
bibcode: "2016MNRAS.460.2245J"
arxiv: "1507.05603"
doi: "10.1093/mnras/stw990"
year: 2016
first_author: "Jarvis, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.460.2245J"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.460.2245J"
    title: "The DES Science Verification weak lensing shear catalogues"
    author: "human:jarvis"
    last_modified: "2016-01-01T00:00:00Z"
---

# Jarvis (2016): The DES Science Verification weak lensing shear catalogues

## Summary

This paper presents the weak lensing shear catalogues produced from Science Verification (SV) observations taken with the Dark Energy Camera (DECam) on the 4 m Blanco Telescope for the Dark Energy Survey (DES), focusing on the largest contiguous SV region, SPT-East (SPT-E).[^raw] Starting from the SVA1 Gold Catalogue and a preliminary "Modest Classification" star–galaxy separation in the $i$ band, the authors refine single-epoch astrometric solutions and point-spread function (PSF) models, blacklist problematic CCD exposures, and perform simultaneous multi-epoch model fitting directly on single-epoch pixel data packaged via MEDS rather than coadded images.[^raw]

Two independent shear measurement pipelines are constructed and compared: `im3shape`, which fits single-band ($r$-band) bulge+disc models and calibrates noise and additive PSF biases against image simulations, and `ngmix`, which performs multi-band fitting using a Bayesian ellipticity prior following Miller et al. (2007).[^raw] Both catalogues pass a comprehensive suite of null tests at the accuracy required for SV weak lensing science and show mutual consistency in both additive and multiplicative systematics, with `ngmix` recommended as the canonical catalogue due to its higher depth and `im3shape` serving as an independent cross-check.[^raw]

## Key Claims & Measurements

- **Catalogue Number Densities:** The final catalogues contain 4.2 galaxies $\mathrm{arcmin}^{-2}$ for `im3shape` and 6.9 galaxies $\mathrm{arcmin}^{-2}$ for `ngmix` over the SPT-E SV footprint, with `im3shape` being roughly 40% shallower than `ngmix` due to single-band ($r$-band) fitting.[^raw]
- **Survey Footprint and Masking:** The full SPT-E SV region covers 163 $\mathrm{deg}^2$, which is reduced to 148 $\mathrm{deg}^2$ in the SVA1 Gold Catalogue after removing regions near the Large Magellanic Cloud and R Doradus ($\mathrm{Dec} < -61^\circ$), bright 2MASS stars ($J_M < 12$), crazy-color artefacts, $>3\sigma$ underdense patches, and regions with large inter-band centroid shifts (25% of such objects fall into 4% of the area); additional astrometric, PSF, and CCD blacklist cuts further trim the final shear footprint.[^raw]
- **Multiplicative Calibration Prior:** Based on null tests and inter-catalogue consistency, the authors recommend a Bayesian prior of $|m| < 0.05$ on the multiplicative shear calibration uncertainty for both `im3shape` and `ngmix`.[^raw]
- **Astrometric Solution Improvement:** Default DESDM astrometric solutions exhibited misregistrations exceeding 150 mas on some CCDs; refitting a cubic polynomial instrument map per CCD/filter (20 free parameters across 61 functional science CCDs) and an affine exposure map anchored to 2MASS removed these spurious shape distortions.[^raw]
- **Depth and Seeing vs. 5-Year Forecast:** SV observations achieved a mean of $\sim 7$ exposures across SPT-E and median seeing slightly above $1.0''$, compared to the 5-year DES targets of 10 exposures (expected to raise mean $\mathrm{S/N}$ by 20%) and $0.9''$ median seeing; blending flags removed nearly 1 million galaxies and low-surface-brightness cuts removed 1.5 million objects.[^raw]
- **Requirements for Full 5-Year DES:** Because the full 5-year DES will cover $\sim 5000\ \mathrm{deg}^2$ ($\sim 30\times$ the SV area), systematic error requirements will tighten by roughly a factor of 5, requiring improved PSF modeling, brighter-fatter corrections, neighbor subtraction, tree-ring/edge astrometry, and PSF chromaticity corrections.[^raw]

## Key Equations & Formalism

- **Single-Epoch Astrometric Mapping:**
  $$P(\theta, \phi) = E\bigl(C(x, y)\bigr)$$
  where $P$ is the gnomonic projection from celestial coordinates $(\theta,\phi)$ onto a tangent plane, $C(x,y)$ is a 20-coefficient cubic polynomial instrument map shared across exposures for a given CCD and filter, and $E$ is a 6-parameter per-CCD, per-exposure affine transformation.[^raw]
- **Bright-Star Masking Radius (2MASS):**
  $$r = (-10\,J_M + 150)\,\mathrm{arcsec}, \quad r \le 120\,\mathrm{arcsec}$$
  applied around all 2MASS stars brighter than $J_M = 12$ to exclude scattered light and ghosting.[^raw]
- **Multiplicative Shear Calibration Uncertainty Prior:**
  $$|m| < 0.05$$
  recommended as a conservative Bayesian prior on the residual multiplicative bias for both `im3shape` and `ngmix` SV catalogues.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(\theta,\phi)$ | Gnomonic projection from celestial coordinates $(\theta,\phi)$ to planar coordinates | radians / arcsec |
| $C(x,y)$ | Cubic polynomial instrument astrometric map per CCD and filter | pixel $\to$ planar |
| $E$ | Per-CCD, per-exposure affine transformation in the WCS solution | dimensionless |
| $J_M$ | 2MASS $J$-band apparent magnitude for bright-star masking ($J_M < 12$) | mag |
| $r$ | Circular mask radius around bright 2MASS stars, capped at $120''$ | arcsec |
| $m$ | Multiplicative shear calibration bias parameter | dimensionless |
| $n_{\mathrm{eff}}$ | Effective weak lensing galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $\mathrm{S/N}$ | Signal-to-noise ratio of galaxy detection or shape measurement | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — Science Verification (SV) survey data in the SPT-East field.[^raw]
- [DECam](../entities/decam.md) — 570-megapixel prime-focus camera on the 4 m Blanco Telescope at CTIO (61 functional science CCDs during SV).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Defines the SPT-E sky footprint targeted by the SV observations.[^raw]
- [2MASS](../entities/2mass.md) — External astrometric reference catalogue and bright-star ($J_M < 12$) masking source.[^raw]
- [Source Extractor](../entities/sextractor.md) — Object detection, photometry, `SPREAD_MODEL` star–galaxy separation, and blending flags.[^raw]
- **im3shape** (`entities/im3shape`, candidate) — Single-band ($r$-band) multi-epoch bulge+disc model-fitting shear pipeline calibrated on image simulations.[^raw]
- [ngmix](../entities/ngmix.md) — Multi-band, multi-epoch Bayesian shear pipeline using an intrinsic ellipticity prior.[^raw]
- **PSFEx** (`entities/psfex`, candidate) — Spatial PSF modeling on single-epoch exposures.[^raw]
- **SCAMP** (`entities/scamp`, candidate) and **SWarp** (`entities/swarp`, candidate) — Astrometric registration and image coaddition for detection and photometry.[^raw]
- **MEDS** (`entities/meds`, candidate) — Multi-Epoch Data Structure developed to store postage stamps for joint single-epoch fitting.[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelization (`nside = 512`) used to represent the survey mask and galaxy density maps.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Host survey for SV and 5-year 5000 $\mathrm{deg}^2$ weak lensing programme.[^raw]
- [DECam](../entities/decam.md) — Imaging camera on the 4 m Blanco Telescope.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Overlapping millimeter survey defining the SPT-E field.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Prior state-of-the-art 154 $\mathrm{deg}^2$ weak lensing survey (7.6 million galaxies) using multi-epoch fitting.[^raw]
- [2MASS](../entities/2mass.md) — Reference star catalogue for astrometry and bright-star masking.[^raw]
- [Source Extractor](../entities/sextractor.md) — Detection and Modest Classification catalogue generator.[^raw]
- [MetaCalibration](../entities/metacalibration.md) — Future shear calibration algorithm under development for DES.[^raw]
- **im3shape** (`entities/im3shape`, candidate) — Simulation-calibrated shear pipeline.[^raw]
- [ngmix](../entities/ngmix.md) — Bayesian prior-based shear pipeline.[^raw]
- **PSFEx** (`entities/psfex`, candidate) — PSF characterization tool.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary weak lensing observable motivating sub-percent shear systematics control.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Spatially/temporally varying PSF, brighter-fatter effect, tree rings, edge distortions, and PSF chromaticity.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Coadd-based multi-band fluxes used for photo-$z$ estimation in SV.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Intrinsic ellipticity priors in `ngmix` and Bayesian Fourier Domain (BFD) shear estimation.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmological science driver for DES weak lensing.[^raw]

## Limitations & Caveats

- **Not Ready for 5-Year DES Precision:** While passing all SV null tests, the PSF modeling, astrometry (tree rings and edge distortions), and chromaticity treatments do not yet meet the $\sim 5\times$ tighter systematic requirements of the full 5000 $\mathrm{deg}^2$ 5-year DES.[^raw]
- **Significant Depth Variations:** SV data exhibit non-uniform depth due to weather, telescope commissioning issues, and lack of automated uniformity checks, with mean exposure count ($\sim 7$) and median seeing ($>1.0''$) worse than 5-year targets.[^raw]
- **Aggressive Neighbour and Artefact Cuts:** Masking/rejecting blended neighbours removed nearly 1 million galaxies, and low-surface-brightness artefact cuts removed 1.5 million objects, substantially lowering $n_{\mathrm{eff}}$.[^raw]
- **Uncorrected Brighter-Fatter and Chromatic Effects:** Brighter-fatter corrections were not yet applied during SV PSF star selection, and PSF chromaticity corrections were deferred to later DES releases.[^raw]

## Key Figures

- `WeakLensingPipeline.pdf` — Flowchart of the DES SV weak lensing shear catalogue production pipeline.[^raw]
- `depth_map_ngmix_inv_h.pdf` — HEALPix (`nside = 512`) map of the SPT-E region showing the SVA1 Gold footprint and `ngmix` galaxy number density.[^raw]
- Additional diagnostic and null-test figures in the raw bundle: `DECam_00157568_18.pdf`, `ShearPaper_svi316_svng16_jk-1_nbins-10_Fig0.pdf`, `ShearPaper_svi316_svng16_jk-1_nbins-10_Fig1.pdf`, `ShearPaper_svi316_svng16_jk-1_nbins-10_Fig3.pdf`, `ShearPaper_svi316_svng16_jk-1_nbins-10_Fig4.pdf`, `alpha.pdf`, `alpha_req2.pdf`, `avge1e2_vs_x_ng011_allflags.pdf`, `bmodes.pdf`, `dkirk_forpaper_gammat_fieldcentres_im3shape_final_v82_ngmix011a_final_jacknifev16.pdf`, `dpsf_mag_riz.pdf`, `dxi_xi2.pdf`, `fig11b.pdf`.[^raw]

[^raw]: Jarvis, M. (2016). "The DES Science Verification weak lensing shear catalogues." 2016MNRAS.460.2245J.
