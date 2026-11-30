---
type: Source
title: "Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing"
description: "Quantifies redshift-distribution, shear-calibration, and signal-computation systematics in SDSS galaxy-galaxy weak lensing using a geometric ratio test on 259,609 spectroscopic lens galaxies."
tags: ["weak-lensing", "galaxy-galaxy-lensing", "systematics"]
aliases: ["2005MNRAS.361.1287M", "astro-ph/0501201"]
bibcode: "2005MNRAS.361.1287M"
arxiv: "astro-ph/0501201"
doi: "10.48550/arXiv.astro-ph/0501201"
year: 2005
first_author: "Mandelbaum, Rachel"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005MNRAS.361.1287M"
sources:
  - id: "raw"
    resource: "../../raw/2005MNRAS.361.1287M"
    title: "Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing"
    author: "human:mandelbaum"
    last_modified: "2005-01-01T00:00:00Z"
---

# Mandelbaum (2005): Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing

## Summary
This paper investigates and constrains systematic uncertainties in galaxy-galaxy weak lensing using data from the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md). Because statistical precision in large surveys has reached the point where systematic errors (previously at the $\sim 10$ per cent level) dominate, the authors invert the cosmological geometric ratio test—which relies on the invariance of the projected surface density contrast $\Delta\Sigma(r)$ across source samples at different redshifts—to test for systematic calibration biases at the 1 per cent level.[^raw]

The analysis uses 259,609 spectroscopic lens galaxies from the SDSS main galaxy sample ($z > 0.02$, divided into six $r$-band Petrosian absolute magnitude bins L1–L6) and three background source subsamples ($r < 21$, $r > 21$, and luminous red galaxies, LRGs), with shapes measured via the re-Gaussianization PSF-correction method. Source redshift distributions and photometric redshift calibrations are anchored using overlapping spectroscopy from the DEEP2 and 2SLAQ surveys as well as COMBO-17.[^raw]

By comparing $\Delta\Sigma(r)$ across source samples and accounting for flux-limited lens variations, the authors find no statistically significant systematic calibration offsets between the source subsamples, establishing consistency at the 10 per cent level ($1\sigma$). They provide a comprehensive $2\sigma$ error budget covering redshift calibration, shear calibration, stellar contamination, intrinsic alignments, magnification bias, and a newly identified SDSS {\sc Photo} sky-subtraction error near bright objects.[^raw]

## Key Claims & Measurements
- **Lens sample size and binning:** 259,609 SDSS main-sample spectroscopic galaxies ($z > 0.02$, $-23 \le M_r \le -17$) partitioned into six 1-magnitude bins L1–L6 with effective redshifts $z_{\rm eff}$ from $0.032$ (L1) to $0.19$ (L6) and effective luminosities $L_{\rm eff}/L_*$ from $0.080$ to $5.6$.[^raw]
- **Cross-sample signal consistency:** Measurements of $\Delta\Sigma(r)$ across the $r<21$, $r>21$, and LRG source samples are consistent at the 10 per cent level ($1\sigma$), with flux-limited lens $1+z_{\rm eff}$ and $L_{\rm eff}$ variations across source samples capped at $\le 2$ per cent.[^raw]
- **Overall redshift calibration ($2\sigma$ bounds):** $[-0.03, 0.03]$ for $r<21$ (from $p(\delta | z_p)$ error), $[-0.14, 0.07]$ for $r>21$ (dominated by DEEP2 redshift failures of $[-0.14, +0.025]$), and $\pm 0.10$ for LRGs.[^raw]
- **Shear calibration bias ($2\sigma$ bounds):** $[-0.05, 0.12]$ for $r<21$, $[-0.08, 0.18]$ for $r>21$, and $[-0.06, 0.19]$ for LRGs.[^raw]
- **Stellar contamination ($2\sigma$ bounds):** $[-0.040, 0.0]$ for $r<21$, $[-0.096, -0.003]$ for $r>21$, and $[-0.068, 0]$ for LRGs.[^raw]
- **SDSS {\sc Photo} sky-level error:** Sky-flux misestimation within $\sim 90''$ of bright objects biases source detection and introduces a $[-0.15, 0]$ ($2\sigma$) systematic at small radii across all lens and source samples.[^raw]
- **Combined calibration uncertainty ($2\sigma$ bounds, uniform-distribution combination):** Ranges from $[-0.09, 0.11]$ (L1–L4, $r<21$, large radii) and $[-0.13, 0.14]$ (L5–L6, $r<21$, large radii) up to $[-0.41, 0.42]$ (L5–L6, $r<21$, small radii) and $[-0.44, 0.44]$ (L5–L6, $r>21$, small radii), where the small-to-large radius transition occurs at $40, 60, 80, 100, 140,$ and $200\,h^{-1}\,\mathrm{kpc}$ for L1–L6 respectively.[^raw]
- **Sub-percent systematics:** Atmospheric refraction, camera shear, density–systematic shear correlation $\langle \delta n \cdot \gamma_{\rm sys} \rangle$, and boost-factor non-uniformity are each estimated at the $\sim 0.1$ per cent level.[^raw]

## Key Equations & Formalism
- **Projected surface density contrast and tangential shear:**
  $$\Delta\Sigma(r) = \overline{\Sigma}(<r) - \Sigma(r) = \gamma_{+}(r)\Sigma_c$$
  where $\Sigma(r)$ is the projected mass density at comoving transverse separation $r$, $\overline{\Sigma}(<r)$ is its mean inside $r$, $\gamma_{+}(r)$ is the tangential shear, and $\Sigma_c$ is the critical surface density.[^raw]
- **Comoving inverse critical surface density:**
  $$\Sigma_c^{-1} = \frac{4\pi G}{c^2}\frac{D_{ls}D_l(1+z_l)^2}{D_s}$$
  where $D_l$, $D_s$, and $D_{ls}$ are angular diameter distances to the lens, to the source, and between lens and source, respectively ($\Sigma_c^{-1} = 0$ for $z_s < z_l$).[^raw]
- **Comoving transverse separation:**
  $$r = r_p(1+z_l), \qquad r_p = \theta_{ls} D_A(z_l)$$
  where $\theta_{ls}$ is the angular lens-source separation and $D_A(z_l)$ is the angular diameter distance at the lens redshift $z_l$.[^raw]
- **Evolution-corrected lens absolute magnitude:**
  $$M_r(\mathrm{used}) = M_r(\mathrm{measured}) + 1.6(z-0.1)$$
  used to define the six $r$-band Petrosian luminosity bins L1–L6 across $0.02 < z$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(r)$ | Projected surface mass density contrast | $h\,M_\odot\,\mathrm{pc}^{-2}$, comoving |
| $\Sigma(r)$ | Projected surface mass density at radius $r$ | $h\,M_\odot\,\mathrm{pc}^{-2}$, comoving |
| $\overline{\Sigma}(<r)$ | Mean projected surface mass density within radius $r$ | $h\,M_\odot\,\mathrm{pc}^{-2}$, comoving |
| $\Sigma_c$ | Critical surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$, comoving |
| $\Sigma_c^{-1}$ | Inverse critical surface mass density | $\mathrm{pc}^2 / (h\,M_\odot)$, comoving |
| $\gamma_{+}(r)$ | Tangential shear | dimensionless |
| $r$ | Comoving transverse lens-source separation | $h^{-1}\,\mathrm{kpc}$ (or $h^{-1}\,\mathrm{Mpc}$) |
| $r_p$ | Physical transverse lens-source separation | $h^{-1}\,\mathrm{kpc}$ |
| $z_l, z_s$ | Lens and source redshifts | dimensionless |
| $z_{\rm eff}$ | Lensing-weighted effective lens redshift | dimensionless |
| $D_l, D_s, D_{ls}$ | Angular diameter distances (lens, source, lens-source) | $h^{-1}\,\mathrm{Mpc}$ |
| $M_r$ | $r$-band Petrosian absolute magnitude ($k$-corrected to $z=0.1$) | mag |
| $L_{\rm eff}/L_*$ | Effective lens luminosity relative to $L_*$ ($M_* = -20.44$) | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Main galaxy spectroscopic sample (259,609 lenses from the NYU VAGC) and $ugriz$ imaging (runs 94–4682, rerun 137) for the $r<21$, $r>21$, and LRG source catalogs.[^raw]
- [DEEP2](../entities/deep2.md) — Spectroscopic redshift survey used to calibrate $r>21$ source redshift distributions and assess redshift-failure systematics.[^raw]
- **2SLAQ** (`entities/2slaq`, candidate) — Spectroscopic survey overlapping SDSS used to calibrate LRG redshift distributions.[^raw]
- **COMBO-17** (`entities/combo-17`, candidate) — Reference redshift distributions used in redshift calibration comparisons.[^raw]
- **NYU Value-Added Galaxy Catalog (VAGC)** (`entities/nyu-vagc`, candidate) — Source of calibrated SDSS main-sample lens magnitudes and {\sc kcorrect} v1\_11 $k$-corrections.[^raw]
- **SDSS Photo Pipeline** (`entities/sdss-photo`, candidate) — Photometric reduction pipeline (rerun 137) used for object detection, PSF estimation, sky subtraction, and model magnitudes.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic dataset analyzed.
- [CFHT Legacy Survey (CFHTLS)](../entities/cfhtls.md) — Upcoming/planned weak lensing survey cited as motivation for sub-percent systematics control.
- [Pan-STARRS](../entities/pan-starrs.md) — Planned wide-field survey cited for future precision weak lensing.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Planned survey cited for future precision weak lensing.
- **SNAP** (`entities/snap`, candidate) — Planned space-based weak lensing mission cited for 0.1 per cent statistical precision.
- [DEEP2](../entities/deep2.md) — External spectroscopic survey for source redshift calibration.
- **2SLAQ** (`entities/2slaq`, candidate) — External spectroscopic survey for LRG redshift calibration.
- **COMBO-17** (`entities/combo-17`, candidate) — External survey providing comparison redshift distributions.

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Primary observable $\Delta\Sigma(r) = \gamma_{+}(r)\Sigma_c$ measured around stacked spectroscopic lenses.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibration of $p(z)$ and $p(\delta | z_p)$ errors and their impact on $\Sigma_c^{-1}$.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Re-Gaussianization PSF correction, shear calibration bias, and SDSS {\sc Photo} sky-subtraction errors near bright objects.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Physical lens-source alignment systematic at small transverse separations for L3–L6.
- [Halo Model](../concepts/halo-model.md) — Used to fit the stacked $\Delta\Sigma(r)$ profiles across the six luminosity bins L1–L6.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Geometric ratio tests originally proposed to constrain dark energy are inverted here to test systematics.
- **Magnification Bias** (`concepts/magnification-bias`, candidate) — Small-radius lensing systematic for L3–L6 lenses.

## Limitations & Caveats
- The quoted systematic calibration bounds apply specifically to the SDSS lens and source catalogs and selection cuts used in this work and must be re-evaluated for other catalogs or surveys.[^raw]
- Because source subsamples differ simultaneously in $S/N$ (affecting shear calibration) and redshift distribution (affecting $\Sigma_c^{-1}$), the geometric ratio test constrains only the overall signal calibration rather than isolating shear and redshift biases independently.[^raw]
- Combining systematic error intervals with unknown probability distributions requires assumptions; the headline $2\sigma$ bounds assume uniform distributions over each systematic's $[a,b]$ interval, whereas linear addition of bounds yields intervals 50–100 per cent larger.[^raw]
- All calculations assume a fixed flat $\Lambda$CDM cosmology ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 100h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]

## Key Figures
- `psfcorr.eps` — Figure illustrating PSF correction diagnostics in the raw source.[^raw]

[^raw]: Mandelbaum, Rachel (2005). "Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing." 2005MNRAS.361.1287M.
