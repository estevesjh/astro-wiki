---
type: Source
title: "Dark Energy Survey Year 6 results: cell-based coadds and METADETECTION weak lensing shape catalogue"
description: "Presents the final DES Year 6 weak lensing shape catalogue of 151.9 million galaxies over 4422 deg^2, constructed for the first time on observational data using cell-based image coaddition and METADETECTION."
tags: ["weak-lensing", "shape-catalogue", "metadetection"]
aliases: ["2025MNRAS.543.4156Y", "2501.05665"]
bibcode: "2025MNRAS.543.4156Y"
arxiv: "2501.05665"
doi: "10.48550/arXiv.2501.05665"
year: 2025
first_author: "Yamamoto, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025MNRAS.543.4156Y"
sources:
  - id: "raw"
    resource: "../../raw/2025MNRAS.543.4156Y"
    title: "Dark Energy Survey Year 6 results: cell-based coadds and METADETECTION weak lensing shape catalogue"
    author: "human:yamamoto"
    last_modified: "2025-01-01T00:00:00Z"
---

# Yamamoto (2025): Dark Energy Survey Year 6 results: cell-based coadds and METADETECTION weak lensing shape catalogue

## Summary

This work presents the final weak lensing galaxy shape catalogue from the six-year Dark Energy Survey ([DES Y6](../entities/des-y6.md)), spanning 4422 deg$^2$ of the southern sky and comprising 151,922,791 source galaxies detected over the $riz$ photometric bands.[^raw] The catalogue achieves an effective number density of $n_{\rm eff} = 8.22\text{ galaxies arcmin}^{-2}$ with per-component shape noise $\sigma_{\rm e} = 0.29$, and marks the first application of both cell-based image coaddition and the **METADETECTION** (`entities/metadetection`, candidate) shear estimation algorithm to observational survey data.[^raw]

To eliminate point-spread function (PSF) discontinuities caused by single-epoch (SE) image edges in standard coadds, the pipeline partitions each $10{,}000 \times 10{,}000$ pixel DES coadd tile into $200 \times 200$ pixel cell-based coadds ($100 \times 100$ pixel unique interior regions with 50-pixel overlap buffers) and excludes any SE image with an edge inside the cell or within a 48-pixel CCD border.[^raw] **METADETECTION** (`entities/metadetection`, candidate) is then run on these cell-based coadds using chromatic **Piff** (`entities/piff`, candidate) PSF models and **Pixmappy** (`entities/pixmappy`, candidate) astrometric solutions to self-calibrate noise, model, selection, and detection/blending biases.[^raw]

Validation against empirical null tests on DES Y6 data and an updated Y6 image simulation suite demonstrates no detectable multiplicative shear bias at the half-percent level, $m = (+3.4 \pm 6.1) \times 10^{-3}$ at $3\sigma$ uncertainty, already satisfying the 1.3% LSST Year 1 systematics target.[^raw] Remaining systematics are predominantly additive—including a residual color-dependent mean shear and detectable but subdominant PSF modeling residuals that can be empirically subtracted or marginalized over in cosmological analyses.[^raw]

## Key Claims & Measurements

- **Catalogue size and footprint:** 151,922,791 galaxies detected over $riz$ bands across 4422 deg$^2$ of the DES Y6 footprint (from ~5000 deg$^2$ total DES imaging and ~691 million DR2 objects).[^raw]
- **Number density and shape noise:** Effective galaxy number density $n_{\rm eff} = 8.22\text{ galaxies arcmin}^{-2}$ and per-component shape noise $\sigma_{\rm e} = 0.29$.[^raw]
- **Survey depth and coadd trade-off:** DES Y6 reaches a median extended-object depth of $i_{\rm AB} \sim 23.4$ at $\text{S/N} \sim 10$ (compared to $i_{\rm AB} \sim 23.0$ in [DES Y3](../entities/des-y3.md)); rejecting SE images with edges in a cell removes roughly one-quarter of overlapping SE images on average, trading a few tenths of a magnitude in depth for a well-defined, approximately constant PSF and WCS per cell.[^raw]
- **Cell-based coadd geometry:** ~10,000 DES coadd tiles ($10{,}000 \times 10{,}000$ pixels each) are subdivided into $200 \times 200$ pixel cells with $100 \times 100$ pixel unique interior regions and 50-pixel overlap borders; a 48-pixel CCD edge border is trimmed and SE images with $>10\%$ missing pixel fraction are excluded.[^raw]
- **Fiducial shear bias calibration (981 simulated tiles, $3\sigma$ errors):** Multiplicative bias $m = (+3.4 \pm 6.1) \times 10^{-3}$ ($0.34\% \pm 0.61\%$) and additive bias $c_2 = (+1.0 \pm 2.6) \times 10^{-4}$, within the 1.3% LSST Y1 requirement.[^raw]
- **Image simulation ablation runs ($3\sigma$ errors):**
  - `grid-exp` (97 tiles): $m_1 = (-0.27 \pm 0.10) \times 10^{-3}$, $c_2 = (+0.002 \pm 0.018) \times 10^{-4}$.[^raw]
  - `grid` (395 tiles): $m_1 = (-3.8 \pm 10) \times 10^{-3}$, $c_2 = (-0.5 \pm 3.7) \times 10^{-4}$.[^raw]
  - `grid-median_color` (395 tiles): $m_1 = (-4.3 \pm 9.9) \times 10^{-3}$, $c_2 = (+0.1 \pm 3.7) \times 10^{-4}$.[^raw]
  - `no_stars` (395 tiles): $m_1 = (+3.5 \pm 9.5) \times 10^{-3}$, $c_2 = (+0.4 \pm 4.1) \times 10^{-4}$.[^raw]
  - `median_color` (395 tiles): $m_1 = (+3.4 \pm 9.8) \times 10^{-3}$, $c_2 = (+0.8 \pm 4.1) \times 10^{-4}$.[^raw]
- **Paired jackknife sensitivity tests:** Star contamination (`no_stars` vs. `fiducial`) yields $\Delta m = (0.063 \pm 3.675) \times 10^{-3}$, $\Delta c_1 = (0.34 \pm 6.55) \times 10^{-5}$, $\Delta c_2 = (-2.8 \pm 6.6) \times 10^{-5}$; evaluating chromatic PSF models at median galaxy color (`median_color` vs. `fiducial`) yields $\Delta m = (0.035 \pm 2.017) \times 10^{-3}$, $\Delta c_1 = (-3.5 \pm 2.5) \times 10^{-5}$, $\Delta c_2 = (-7.2 \pm 2.5) \times 10^{-5}$.[^raw]
- **Mock covariance catalogues:** 800 independent DES Y6 mock shear catalogues constructed from 200 full-sky **CosmogridV1** (`entities/cosmogridv1`, candidate) N-body realisations (69 lens planes over $0 < z < 3.5$ at `nside=2048` with $\Omega_{\rm m} = 0.26$, $\sigma_8 = 0.84$, $\Omega_{\rm b} = 0.0493$, $n_{\rm s} = 0.9649$, $h = 0.673$).[^raw]

## Key Equations & Formalism

- **Linear shear bias parameterization:**
  $$\gamma^{\rm obs}_{i} = (1+m_i)\gamma^{\rm true}_{i} + c_i$$
  where $\gamma^{\rm obs}_{i}$ and $\gamma^{\rm true}_{i}$ are the observed and true shear components, $m_i$ is the multiplicative bias, and $c_i$ is the additive bias.[^raw]

- **Shear response:**
  $$\frac{\partial e_i}{\partial \gamma_j}$$
  where $e_i$ is the measured galaxy ellipticity and $\gamma_j$ is an applied shear used to calibrate noise, model, selection, and detection biases.[^raw]

- **Catalogue blinding transformation:**
  $$|\boldsymbol{\eta}| \equiv 2\operatorname{arctanh}(|\mathbf{e}|), \qquad |\boldsymbol{\eta}_{\rm blind}| = f |\boldsymbol{\eta}|$$
  where $\mathbf{e}$ is the galaxy ellipticity and $f \in (0.9, 1.1)$ is a random scaling factor removed after initial null-test validation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma^{\rm obs}_i$, $\gamma^{\rm true}_i$ | Observed and true shear components | dimensionless |
| $m_i$, $m$ | Multiplicative shear bias | dimensionless (reported in $10^{-3}$) |
| $c_i$, $c_1$, $c_2$ | Additive shear bias components | dimensionless (reported in $10^{-4}$ or $10^{-5}$) |
| $e_i$, $\mathbf{e}$ | Galaxy ellipticity | dimensionless |
| $\partial e_i / \partial \gamma_j$ | Shear response | dimensionless |
| $n_{\rm eff}$ | Effective galaxy number density | $\text{galaxies arcmin}^{-2}$ |
| $\sigma_{\rm e}$ | Per-component galaxy shape noise | dimensionless |
| $i_{\rm AB}$ | $i$-band AB apparent magnitude | mag |
| $\boldsymbol{\eta}$ | Transformed ellipticity ($2\operatorname{arctanh}|\mathbf{e}|$) | dimensionless |
| $f$ | Catalogue blinding scaling factor ($0.9 < f < 1.1$) | dimensionless |
| $\Omega_{\rm m}$, $\Omega_{\rm b}$, $\sigma_8$, $n_{\rm s}$, $h$ | Cosmological parameters in CosmogridV1 mocks | dimensionless |

## Data, Mocks & Tools Used

- [DES](../entities/des.md) / [DES Y6](../entities/des-y6.md) — Six-year $griz$-band single-epoch imaging, background maps, bad pixel masks, weight maps, and FGCM zero points.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera on the Blanco telescope at CTIO used for DES observations.[^raw]
- **DES Y6 Gold** (`entities/des-y6-gold`, candidate) — Curated DES Y6 photometric catalogue providing FGCM zero points.[^raw]
- **METADETECTION** (`entities/metadetection`, candidate) — Shear estimation algorithm run on cell-based coadds to self-calibrate detection and blending biases.[^raw]
- **Piff** (`entities/piff`, candidate) — PSF modeling software upgraded with color-dependent PSF models for DES Y6.[^raw]
- **Pixmappy** (`entities/pixmappy`, candidate) — Astrometric solution incorporating tree rings and chromatic distortions.[^raw]
- **CosmogridV1** (`entities/cosmogridv1`, candidate) — Gravity-only N-body simulation suite (200 realisations yielding 800 mock catalogues) used for covariance estimation.[^raw]
- **DES Y6 Image Simulations** (`entities/des-y6-image-simulations`, candidate) — Updated image simulation suite used to measure residual multiplicative and additive shear biases.[^raw]

## Entities Mentioned

- [DES](../entities/des.md) — Dark Energy Survey.[^raw]
- [DES Y3](../entities/des-y3.md) — DES Year 3 release used as baseline for depth, PSF modeling, and image simulation comparisons.[^raw]
- [DES Y6](../entities/des-y6.md) — Primary survey release of this shape catalogue.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera.[^raw]
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam Subaru Strategic Program.[^raw]
- [KiDS](../entities/kids.md) — Kilo-Degree Survey.[^raw]
- [Euclid](../entities/euclid.md) — Stage-IV space weak lensing survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV ground-based survey for which cell-based coadds + METADETECTION are a precursor.[^raw]
- [LSST DESC](../entities/lsst-desc.md) — LSST Dark Energy Science Collaboration (1.3% Y1 $m$ requirement).[^raw]
- [Roman](../entities/roman.md) — Nancy Grace Roman Space Telescope.[^raw]
- [METACALIBRATION](../entities/metacalibration.md) — Shear calibration method used in DES Y1 and Y3.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe targeted by the DES Y6 shape catalogue and two-point null tests.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Chromatic PSF modeling (differential chromatic refraction and wavelength-dependent seeing), PSF leakage, tree rings, tape bumps, and bad-pixel masking.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Sample-variance and shape-noise covariance matrices derived from 800 CosmogridV1 mock catalogues.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Preliminary DES Y6 redshift distributions used to integrate mock shear planes.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior validation checks across angular scales.[^raw]

## Limitations & Caveats

- Rejecting SE images that intersect cell boundaries (plus a 48-pixel CCD edge border) discards roughly one-quarter of overlapping exposures, causing a depth loss of a few tenths of a magnitude.[^raw]
- Chromatic PSF models are evaluated at the median galaxy color and approximated as constant across each $200 \times 200$ pixel cell; paired jackknife tests in simulations show this median-color approximation shifts $m$ by only $\Delta m = (0.035 \pm 2.017) \times 10^{-3}$.[^raw]
- A residual mean shear signal as a function of galaxy color persists in the catalogue without a full physical explanation and requires empirical correction.[^raw]
- Detectable PSF modeling residuals remain in the catalogue; although preliminary estimates indicate they are subdominant for Y6 cosmic shear, analyses sensitive to them must marginalize over the PSF contamination model.[^raw]
- Final calibration of $m$ and priors incorporating cross-redshift blending effects are deferred to the companion DES Y6 image simulations paper.[^raw]

## Key Figures

- `coadd_geometry.pdf` — Geometry of a $10{,}000 \times 10{,}000$ pixel DES coadd tile corner showing unique tile boundaries, $100 \times 100$ pixel unique cell regions, and $200 \times 200$ pixel cell-based coadds with 50-pixel overlaps.[^raw]
- `combined_cells_eg1_mosaic_new.pdf`, `combined_cells_mask_eg1.pdf`, `combined_cells_mfrac_eg1_mosaic_new.pdf` — Example cell-based coadd mosaic, mask, and missing-pixel fraction maps.[^raw]
- `bmode_namaster_nontomo_lmax3000.pdf` — Non-tomographic B-mode power spectrum null test up to $\ell_{\max} = 3000$.[^raw]
- `count_response_ellip_SNR_Tr_final_v6_s2n10-1000_Tratio0.5-5.pdf` — Galaxy count, shear response, and ellipticity distributions across $\text{S/N} \in [10, 1000]$ and size ratio $T/T_{\rm PSF} \in [0.5, 5]$.[^raw]
- `mdet_shear_variations_cell+coadd_coordinates.pdf`, `mdet_shear_variations_focal_plane_coarse_colorbar.pdf`, `mdet_shear_variations_focal_plane_coarse_e1_frameoff.pdf`, `mdet_shear_variations_focal_plane_coarse_e2_frameoff.pdf`, `mdet_shear_variations_focal_plane_stacked_xy.pdf` — Mean shear variations across cell, coadd, and focal-plane coordinates.[^raw]
- `mean_shear_stats_color_split.pdf` — Mean shear statistics split by galaxy color.[^raw]
- `mcmc_posteriors_simgp_2.5_250_32bins.pdf`, `mcmc_posteriors_simgp_2.5_250_32bins_subset.pdf` — MCMC posterior validation checks across 32 angular bins ($2.5$–$250$ arcmin).[^raw]
- `junks.pdf` — Diagnostic plot of rejected/junk detections.[^raw]

[^raw]: Yamamoto, M. (2025). "Dark Energy Survey Year 6 results: cell-based coadds and METADETECTION weak lensing shape catalogue." 2025MNRAS.543.4156Y.
