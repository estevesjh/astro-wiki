---
type: Source
title: "Weak Lensing for Precision Cosmology"
description: "Comprehensive review of observational and theoretical systematic uncertainties in weak gravitational lensing and the methodological requirements for Stage-IV precision cosmology surveys."
tags: ["weak-lensing", "cosmology", "systematics"]
aliases: ["2018ARA&A..56..393M", "1710.03235"]
bibcode: "2018ARA&A..56..393M"
arxiv: "1710.03235"
doi: "10.1146/annurev-astro-081817-051928"
year: 2018
first_author: "Mandelbaum, Rachel"
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ARA&A..56..393M"
sources:
  - id: "raw"
    resource: "../../raw/2018ARA&A..56..393M"
    title: "Weak Lensing for Precision Cosmology"
    author: "human:mandelbaum"
    last_modified: "2018-01-01T00:00:00Z"
---

# Mandelbaum (2018): Weak Lensing for Precision Cosmology

## Summary
Weak gravitational lensing measures the coherent distortion of distant galaxy shapes by foreground matter along the line of sight, providing a direct probe of the growth of cosmic structure and the nature of dark energy.[^raw] This review surveys the end-to-end weak lensing analysis pipeline—split into "images to catalogs" (object detection, PSF modeling, shear estimation, and photometric redshifts) and "catalogs to science" (two-point correlation measurements, astrophysical systematics mitigation, and cosmological parameter inference)—focusing on the methodological requirements needed for Stage-IV surveys of the 2020s ([Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), and [WFIRST](../entities/wfirst.md)) to transition from statistical-error-limited to systematics-controlled precision cosmology.[^raw]

The review highlights a fundamental paradigm shift in shear estimation: per-galaxy shape measurements cannot yield an unbiased ensemble shear estimate, requiring either explicit shear calibration strategies or methods that infer shear without per-galaxy shapes.[^raw] Equally critical are photometric redshift distribution ($N(z)$) calibration, blending and deblending systematics in deep ground-based imaging, point-spread function (PSF) modeling across focal planes, covariance matrix estimation, and joint mitigation of multiple degenerate theoretical and observational systematics.[^raw] Building on ongoing Stage-III surveys ([DES](../entities/des.md), [KiDS](../entities/kids.md), and [HSC](../entities/hsc.md)), the field requires independent analysis pipelines, rigorous null tests, blinding strategies, and cross-survey comparisons (including against CMB lensing) to ensure that any surprising constraints on dark energy or modified gravity from 2020s surveys will be credible.[^raw]

## Key Claims & Measurements
- Intrinsic galaxy shape noise dominates over pixel noise in galaxy shape estimation for nearly all galaxies above a detection significance of $\sim 5$, driving weak lensing surveys to use faint, small galaxies down to the systematic-control limit.[^raw]
- Stage-IV space- and ground-based surveys of the 2020s ([Euclid](../entities/euclid.md), [Rubin Observatory / LSST](../entities/rubin-lsst.md), [WFIRST](../entities/wfirst.md)) are projected to substantially increase the [DETF](../entities/detf.md) dark energy figure-of-merit relative to Stage-II surveys ($\sim 2005$), enabling tight constraints on the dark energy equation of state and its time evolution.[^raw]
- Errors in PSF model size propagate into multiplicative shear biases (worse for small galaxies), while errors in PSF model shape propagate into coherent additive shear biases.[^raw]
- Deviations from a regular pixel grid in real sensors are estimated to be sufficiently small to ignore even for [Rubin Observatory / LSST](../entities/rubin-lsst.md).[^raw]
- Blending systematics—both low-level blends affecting shear and photo-$z$ and unrecognized blends—are identified as the key area where genuinely new methodological ideas are needed, whereas $N(z)$ calibration, shear calibration, optimal image combination, PSF modeling, theory systematics mitigation, and covariance estimation have promising avenues requiring further development.[^raw]
- Joint analysis of shear-shear, shear-galaxy, and galaxy-galaxy two-point correlations allows direct determination of galaxy bias, making weak lensing less susceptible to galaxy-bias degeneracy than galaxy clustering or redshift-space distortions alone, and less affected by baryonic physics than other structure-growth probes in the translinear regime.[^raw]
- Complementary systematics across Stage-IV surveys—such as [Euclid](../entities/euclid.md)'s chromatic sensitivity from its broad RIZ filter, [WFIRST](../entities/wfirst.md)'s NIR CMOS detector systematics within the [Rubin Observatory / LSST](../entities/rubin-lsst.md) footprint, and [Rubin Observatory / LSST](../entities/rubin-lsst.md)'s stronger blending—make cross-survey comparison and combination scientifically more powerful than naive statistical combination.[^raw]

## Key Equations & Formalism
- Linearized lensing transformation between unlensed $(x_u, y_u)$ and lensed $(x_l, y_l)$ coordinates, and its reduced-shear form:
  $$\left( \begin{array}{c} x_u \\ y_u \end{array} \right) = \left( \begin{array}{cc} 1 - \gamma_1 - \kappa & - \gamma_2 \\ -\gamma_2 & 1+\gamma_1 - \kappa \end{array} \right) \left( \begin{array}{c} x_l \\ y_l \end{array} \right) = (1 - \kappa) \left( \begin{array}{cc} 1 - g_1 & - g_2 \\ -g_2 & 1+g_1\end{array} \right) \left( \begin{array}{c} x_l \\ y_l \end{array} \right)$$
  where $\gamma = \gamma_1 + \mathrm{i}\gamma_2$ is the spin-2 complex shear, $\kappa$ is the lensing convergence, and $g_i = \gamma_i / (1 - \kappa)$ is the reduced shear.[^raw]
- Weighted second moments of a galaxy light profile $I(\mathbf{x})$ with weight function $W(\mathbf{x})$:
  $$Q_{ij} = \frac{\int \mathrm{d}^2 x \, I(\mathbf{x}) W(\mathbf{x}) x_i x_j}{\int \mathrm{d}^2 x \, I(\mathbf{x}) W(\mathbf{x})}$$
  used to define complex galaxy ellipticity $e = e_1 + \mathrm{i}e_2 = (Q_{11} - Q_{22} + 2\mathrm{i}Q_{12}) / (Q_{11} + Q_{22})$ (or with $Q_{11} + Q_{22} + 2[\det(Q)]^{1/2}$ in the denominator).[^raw]
- Lensing convergence $\kappa(\mathbf{\theta})$ in a flat Universe as a line-of-sight projection of matter overdensity $\delta$:
  $$\kappa(\mathbf{\theta}) = \frac{3H_0^2 \Omega_m}{2c^2} \int_0^\chi \frac{\mathrm{d}\chi \, \chi \, q(\chi)}{a(\chi)} \delta(\chi\mathbf{\theta}, \chi), \qquad q(\chi) = \int_\chi^\infty \mathrm{d}\chi' \, n(\chi') \frac{\chi' - \chi}{\chi'}$$
  where $H_0$ is the present Hubble parameter, $\Omega_m$ is the present matter density parameter, $a(\chi)$ is the scale factor, $\chi$ is comoving distance, $q(\chi)$ is the lensing efficiency, and $n(\chi')$ is the source redshift/distance distribution.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma = \gamma_1 + \mathrm{i}\gamma_2$ | Complex gravitational lensing shear | dimensionless (spin-2) |
| $\kappa$ | Lensing convergence (projected matter overdensity) | dimensionless |
| $g_i$ | Reduced shear components, $\gamma_i / (1 - \kappa)$ | dimensionless |
| $Q_{ij}$ | Weighted second moments of galaxy light profile | $\mathrm{pixel}^2$ or $\mathrm{arcsec}^2$ |
| $e = e_1 + \mathrm{i}e_2$ | Complex galaxy ellipticity | dimensionless |
| $\chi$ | Comoving distance | $\mathrm{Mpc}$ or $h^{-1}\mathrm{Mpc}$ |
| $q(\chi)$ | Lensing efficiency kernel | $\mathrm{Mpc}$ or $h^{-1}\mathrm{Mpc}$ |
| $n(\chi')$ | Source galaxy comoving distance distribution | $\mathrm{Mpc}^{-1}$ (normalized) |
| $\delta(\chi\mathbf{\theta}, \chi)$ | Three-dimensional matter overdensity | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless (critical density units) |
| $H_0$ | Present-day Hubble parameter | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Delta e_+$ | Radial PSF model ellipticity residual | dimensionless |

## Data, Mocks & Tools Used
- [DES](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — Ongoing Stage-III weak lensing survey used to illustrate empirical PSF modeling (`PSFEx`) and dual-pipeline cosmology cross-checks.[^raw]
- [HSC](../entities/hsc.md) — Ongoing Stage-III weak lensing survey providing focal-plane PSF radial ellipticity residual diagnostics (`res_e+_focal.pdf`).[^raw]
- [KiDS](../entities/kids.md) — Ongoing Stage-III weak lensing survey discussed alongside DES and HSC.[^raw]
- [COSMOS](../entities/cosmos.md) / [HST](../entities/hst.md) — Space-based imaging survey used for physics-based forward PSF modeling via ray-tracing (`Tiny Tim`).[^raw]
- **PSFEx** (`entities/psfex`, candidate) — Empirical PSF modeling and per-chip polynomial interpolation code used in DES and HSC.[^raw]
- **Tiny Tim** (`entities/tiny-tim`, candidate) — Physics-based optical ray-tracing PSF forward-modeling tool used for HST/COSMOS.[^raw]

## Entities Mentioned
- [DES](../entities/des.md) — Ongoing Stage-III optical weak lensing survey.[^raw]
- [DES Year 1](../entities/des-y1.md) — Early DES cosmology analysis demonstrating pipeline redundancy.[^raw]
- [HSC](../entities/hsc.md) — Ongoing Stage-III Hyper Suprime-Cam survey.[^raw]
- [KiDS](../entities/kids.md) — Ongoing Stage-III Kilo-Degree Survey.[^raw]
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV ground-based survey of the 2020s.[^raw]
- [Euclid](../entities/euclid.md) — Stage-IV space-based weak lensing mission of the 2020s.[^raw]
- [WFIRST](../entities/wfirst.md) — Stage-IV space-based NIR weak lensing mission of the 2020s.[^raw]
- [HST](../entities/hst.md) — Space telescope used for COSMOS weak lensing analyses.[^raw]
- [COSMOS](../entities/cosmos.md) — HST deep-field weak lensing survey.[^raw]
- [DETF](../entities/detf.md) — Dark Energy Task Force providing Stage-II to Stage-IV dark energy figure-of-merit forecasts.[^raw]
- [Planck](../entities/planck.md) — CMB lensing measurements referenced as an independent consistency check on optical weak lensing.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Autocorrelation of galaxy shapes across redshift bins (tomography) to probe structure growth.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Primary cosmological target constrained via Stage-IV weak lensing structure growth.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Atmospheric/optical PSF modeling, interpolation across chips, focal-plane residuals, chromaticity, and CCD/CMOS detector effects.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibration of $N(z)$ distributions and coupling between shear selection and photo-$z$ estimation.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Complementary distance-redshift probe compared in DETF forecasts and combined with structure growth.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Complementary structure-growth probe compared with weak lensing regarding galaxy-bias degeneracies.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cluster number counts and weak lensing mass calibration noted as complementary but distinct from cosmological two-point shear analyses.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Astrophysical uncertainty noted as milder for shear-shear correlations in the translinear regime than for other structure-growth probes.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Covariance matrix estimation and its dependence on data compression choices.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Likelihood analysis alternatives and blinding strategies for cosmological parameter inference.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — External consistency check on optical weak lensing with uncorrelated observational systematics.[^raw]

## Limitations & Caveats
- The review intentionally restricts scope to cosmological two-point correlations (shear-shear, shear-galaxy, galaxy-galaxy) in the optical and NIR, omitting higher-order shear statistics, flexion, lensing magnification, lensing cosmography, small-scale lensing/clustering, cluster number counts, and radio weak lensing.[^raw]
- Most theoretical systematic marginalization schemes in the literature have been tested in isolation, leaving open challenges from degeneracies when multiple observational and theoretical systematics are mitigated simultaneously.[^raw]
- Apparent null tests (such as splitting galaxies into subsamples) can be defeated if selection, noise, and model biases are not calibrated out separately for each subsample.[^raw]
- Shared spectroscopic training samples across Stage-IV surveys could introduce correlated $N(z)$ calibration systematics across ostensibly independent datasets.[^raw]

## Key Figures
- `Gravitational-lensing-3d.pdf` — Schematic illustration of basic weak gravitational lensing shear distortion for a single lens and background source.[^raw]
- `Sliceshear-hr.pdf` — Simulation visualization of coherent galaxy shape alignments induced by large-scale structure.[^raw]
- `detf_fom.pdf` — Dark Energy Task Force forecast of dark energy figure-of-merit improvements for Stage-IV space-based surveys relative to Stage-II surveys.[^raw]
- `basic_flowchart.pdf` — Flowchart of the weak lensing analysis pipeline divided into "images to catalogs" and "catalogs to science".[^raw]
- `forward_G3.pdf` — Illustration of forward processes affecting galaxy images, including lensing shear and PSF convolution.[^raw]
- `9150fig1.pdf` — Illustration of the PSF interpolation problem from sparsely sampled stars to galaxy positions.[^raw]
- `res_e+_focal.pdf` — Radial PSF model ellipticity residuals ($\Delta e_+$) averaged over HSC exposures, showing coherent misestimation near focal-plane edges.[^raw]
- `FigureSetSummaryFigure.pdf` — Additional figure present in the raw source directory (not shown in the excerpted text).[^raw]
- `LSST_base.pdf` — Additional figure present in the raw source directory (not shown in the excerpted text).[^raw]

[^raw]: Mandelbaum, Rachel (2018). "Weak Lensing for Precision Cosmology." 2018ARA&A..56..393M.
