---
type: Source
title: "Weak-lensing analysis of SPT-selected galaxy clusters using Dark Energy Survey Science Verification data"
description: "Weak-lensing mass calibration of 33 SPT-SZ galaxy clusters at 0.25 <= z <= 0.8 using DES Science Verification shear and photo-z catalogs."
tags: ["cluster-cosmology", "weak-lensing", "sze-mass-calibration"]
aliases: ["2019MNRAS.485...69S", "1802.04533"]
bibcode: "2019MNRAS.485...69S"
arxiv: "1802.04533"
doi: "10.48550/arXiv.1802.04533"
year: 2019
first_author: "Stern, C."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.485...69S"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.485...69S"
    title: "Weak-lensing analysis of SPT-selected galaxy clusters using Dark Energy Survey Science Verification data"
    author: "human:stern"
    last_modified: "2019-01-01T00:00:00Z"
---

# Stern (2019): Weak-lensing analysis of SPT-selected galaxy clusters using Dark Energy Survey Science Verification data

## Summary

This paper presents a weak-lensing (WL) mass calibration of 33 massive galaxy clusters selected via the Sunyaev-Zeldovich effect (SZE) by the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and imaged in $griz$ bands during the Science Verification (SV) phase of the [Dark Energy Survey (DES)](../entities/des.md).[^raw] Covering $139\,\mathrm{deg}^2$ of the SPT-E field after masking and quality cuts, the cluster sample spans $0.25 \le z \le 0.8$ above an SZE detection significance threshold of $\xi > 4.5$.[^raw] Background source galaxies are selected using photometric redshifts, and tangential shear profiles are measured primarily with [ngmix](../entities/ngmix.md) in $riz$ bands, supplemented by **im3shape** (`entities/im3shape`, candidate) in $r$-band for five pointed cluster fields.[^raw]

To constrain the four-parameter SPT $\zeta$–$M_{500}$ mass-observable scaling relation self-consistently, the authors fit individual cluster shear profiles with [NFW Profile](../concepts/nfw-profile.md) models while modeling WL mass bias and log-normal intrinsic scatter (calibrated on simulations) and allowing for correlated scatter between the WL and SZE mass proxies.[^raw] Adopting a flat $\Lambda$CDM cosmology ($\Omega_{\mathrm{m}} = 0.3089$, $h = 0.6774$), the analysis yields lower cluster masses than earlier SPT calibrations, though with large statistical uncertainties due to the limited SV area and depth.[^raw] The framework is designed to jointly fit cosmological and scaling-relation parameters and serves as the pathfinder for full five-year DES + SPT cluster cosmology analyses.[^raw]

## Key Claims & Measurements

- **Cluster sample & footprint:** 33 SPT-selected clusters with SZE significance $\xi > 4.5$ and redshifts $0.25 \le z \le 0.8$ over $139\,\mathrm{deg}^2$ of masked DES SV (`SVA1 Gold`) data in the SPT-E field (excluding $\delta < -61^\circ$, 2MASS star masks, and 4% of remaining area with $\approx 25\%$ unreliable shapes; shear measurements down to $R = 24.5$).[^raw]
- **Scaling relation with $B_{\mathrm{SZ}}$ prior:** Using a prior on the mass slope $B_{\mathrm{SZ}}$ from the SPT cluster cosmology analysis of de Haan et al. (2016), the $\zeta$–$M_{500}$ normalization is constrained to $A_{\mathrm{SZ}} = 12.0_{-6.7}^{+2.6}$.[^raw]
- **Scaling relation with free $B_{\mathrm{SZ}}$:** Leaving both parameters free yields $A_{\mathrm{SZ}} = 10.8_{-5.2}^{+2.3}$ and $B_{\mathrm{SZ}} = 1.30_{-0.44}^{+0.22}$, where $B_{\mathrm{SZ}}$ is $\approx 20\%$ shallower than the de Haan et al. (2016) value (consistent at $1.2\sigma$) and closer to self-similar expectations.[^raw]
- **Mass comparison & tensions:** Recovered cluster masses are $\approx 40\%$ lower than earlier SZE calibrations, yet statistically consistent with Gruen et al. ($0.8\sigma$), SPT cluster-only calibrations ($1.7\sigma$), and Dietrich et al. (2019) WL calibration ($1.4\sigma$), while showing a $2.6\sigma$ tension with Bocquet et al. (2015) when primary [Planck](../entities/planck.md) CMB constraints are included.[^raw]
- **Shear catalog validation:** Cross-shear profiles are consistent with zero, two independent tests show no measurable cluster-galaxy contamination, surface mass density is consistent across source redshift and size subsamples, and [ngmix](../entities/ngmix.md) agrees with **im3shape** (`entities/im3shape`, candidate) (whose relaxed cuts yield $n_{\mathrm{g}} = 9.2\,\mathrm{arcmin}^{-2}$ vs. $5.4\,\mathrm{arcmin}^{-2}$ for cosmic-shear cuts).[^raw]
- **Full DES forecast:** Scaling to the 433 confirmed SPT clusters at $z_{\mathrm{cl}} < 0.8$ in the five-year DES footprint predicts fractional uncertainties of $11.4\%$ on $A_{\mathrm{SZ}}$ and $8.7\%$ on $B_{\mathrm{SZ}}$ when fit simultaneously.[^raw]

## Key Equations & Formalism

- **Inverse-variance source galaxy weight (`ngmix`):**
  $$w_i = \frac{2\times\sigma_\epsilon^2}{C_{11}+C_{22}+2\times\sigma_\epsilon^2}$$
  where $\sigma_\epsilon = 0.22$ is the intrinsic shape noise per component from [COSMOS](../entities/cosmos.md), and $C_{11}, C_{22}$ are the diagonal elements of the $(e_1, e_2)$ ellipticity covariance matrix $C$ (chosen to preserve rotational invariance).[^raw]

- **Multiplicative and additive noise bias (`im3shape`):**
  $$e_{\mathrm{obs}} = (1 + m_{\mathrm{n}}) \times e_{\mathrm{true}} + c_{\mathrm{n}}$$
  where $e_{\mathrm{obs}}$ is the observed ellipticity, $e_{\mathrm{true}}$ is the true ellipticity, $m_{\mathrm{n}}$ is the multiplicative noise bias (calibrated from COSMOS-based simulations as a function of signal-to-noise and galaxy size `MEAN_RGPP_RP`), and $c_{\mathrm{n}}$ is the additive bias (which averages out in circularly averaged tangential shear profiles).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500,\mathrm{c}}$ | Mass enclosed within $r_{500,\mathrm{c}}$ at $500\rho_{\mathrm{crit}}$ | $\mathrm{M}_\odot$ |
| $r_{500,\mathrm{c}}$ | Cluster radius enclosing mean density $500\rho_{\mathrm{crit}}$ | $\mathrm{Mpc}$ |
| $\zeta$ | Unbiased SPT SZE mass-proxy observable | dimensionless |
| $\xi$ | Observed SPT SZE detection significance | dimensionless |
| $A_{\mathrm{SZ}}$ | Normalization of the $\zeta$–$M_{500}$ scaling relation | dimensionless |
| $B_{\mathrm{SZ}}$ | Mass slope of the $\zeta$–$M_{500}$ scaling relation | dimensionless |
| $z_{\mathrm{cl}}$ | Cluster (lens) redshift (also denoted $z_{\mathrm{l}}$) | dimensionless |
| $w_i$ | Inverse-variance shear weight for galaxy $i$ | dimensionless |
| $\sigma_\epsilon$ | Intrinsic shape noise per ellipticity component (`0.22`) | dimensionless |
| $C_{11}, C_{22}$ | Diagonal elements of the $(e_1, e_2)$ covariance matrix | dimensionless |
| $m_{\mathrm{n}}$ | Multiplicative noise bias in `im3shape` | dimensionless |
| $c_{\mathrm{n}}$ | Additive noise bias in `im3shape` | dimensionless |
| $n_{\mathrm{g}}$ | Background/source galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $\Omega_{\mathrm{m}}, h$ | Matter density parameter and dimensionless Hubble constant | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — $griz$ Science Verification (`SVA1 Gold`) imaging over $139\,\mathrm{deg}^2$ in SPT-E for source shapes and photo-$z$s.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE-selected catalog of 33 galaxy clusters ($\xi > 4.5$, $0.25 \le z \le 0.8$).[^raw]
- [DECam](../entities/decam.md) — 570 Megapixel camera on the 4-m Blanco telescope at CTIO used for DES imaging.[^raw]
- [ngmix](../entities/ngmix.md) — primary multi-band ($riz$) Gaussian mixture model-fitting shear catalog.[^raw]
- **im3shape** (`entities/im3shape`, candidate) — $r$-band single-epoch model-fitting shear catalog used for 5 pointed cluster fields and cross-checks.[^raw]
- [SExtractor](../entities/sextractor.md) — `spread_model` and `FLAGS_I==0` used by the `Modest` star-galaxy classifier and blend removal.[^raw]
- [COSMOS](../entities/cosmos.md) — source of the ellipticity prior ($\sigma_\epsilon = 0.22$) and simulation basis for `im3shape` noise-bias calibration.[^raw]
- **OBSTAC** (`entities/obstac`, candidate) — automated DES exposure scheduler.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — primary optical imaging survey providing SV shear and photo-$z$ catalogs.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — millimeter-wave survey providing the SZE cluster sample.[^raw]
- [DECam](../entities/decam.md) — wide-field imager used for DES observations.[^raw]
- [Planck](../entities/planck.md) — CMB experiment providing fiducial $\Lambda$CDM parameters ($\Omega_{\mathrm{m}}=0.3089$, $h=0.6774$) and cluster/CMB comparison.[^raw]
- [2MASS](../entities/2mass.md) — stellar catalog used to mask bright stars in DES SV.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — preceding wide-field optical survey benchmarked against DES depth and wavelength coverage.[^raw]
- [CFHTLS](../entities/cfhtls.md) — optical lensing survey benchmarked against DES solid angle and depth.[^raw]
- [COSMOS](../entities/cosmos.md) — space-based reference catalog for shape priors and noise-bias simulations.[^raw]
- [SExtractor](../entities/sextractor.md) — photometry and morphological star-galaxy classification tool.[^raw]
- [ngmix](../entities/ngmix.md) — primary shear measurement pipeline.[^raw]
- **im3shape** (`entities/im3shape`, candidate) — secondary shear measurement pipeline.[^raw]
- [lensfit](../entities/lensfit.md) — shear measurement algorithm re-implemented within `ngmix`.[^raw]
- **Megacam** (`entities/megacam`, candidate) — imager used in the comparison magnification study of 19 SPT clusters.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — calibrating cluster mass-observable relations to enable cosmological constraints from cluster abundance.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — tangential shear and surface mass overdensity profiles used for cluster mass calibration.[^raw]
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — calibrating the SZE $\zeta$–$M_{500}$ scaling relation with optical weak lensing.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — density profile fitted to individual cluster shear signals.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — $griz$ photo-$z$ estimation used to select background source galaxies.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — discussed in the context of resolving tensions between Planck CMB and cluster counts.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — $2.6\sigma$ tension between Planck primary CMB cluster masses and WL-calibrated SZE masses.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF estimation complications near the LMC/R Doradus and convolved galaxy-to-PSF size cuts.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — DES-SV cosmic shear cuts compared against the relaxed cluster-lensing cuts.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — external dataset combined with Planck CMB for the fiducial cosmology.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — referenced via stacked WL calibration of the optical richness–mass relation.[^raw]

## Limitations & Caveats

- **Small sample and shallow SV depth:** With only 33 clusters over $139\,\mathrm{deg}^2$, individual cluster mass uncertainties are large, limiting the statistical precision on $A_{\mathrm{SZ}}$ and $B_{\mathrm{SZ}}$.[^raw]
- **Fixed cosmology:** Parameter constraints assume a fixed flat $\Lambda$CDM cosmology ($\Omega_{\mathrm{m}} = 0.3089$, $h = 0.6774$), although marginalizing over Planck-allowed cosmological parameters is expected to be subdominant to the SV statistical errors.[^raw]
- **Relaxed shape cuts:** Source selection cuts (`SNR > 10` for `ngmix` and `im3shape`, `MEAN_RGPP_RP > 1.15`) are relaxed relative to DES-SV cosmic shear cuts to boost number density, relying on systematic biases remaining subdominant to statistical uncertainties.[^raw]
- **Post-unblinding tests:** While the main analysis was blinded with an unknown multiplicative shear factor between $0.9$ and $1$, several additional tests requested during internal collaboration review were performed after unblinding.[^raw]
- **Footprint exclusions:** The SPT-E region south of $\delta = -61^\circ$ was excluded due to the Large Magellanic Cloud, R Doradus, and double stars degrading photometry, star-galaxy separation, and PSF estimation.[^raw]

## Key Figures

- `rel_jk.pdf` — Ratio of Jackknife errors to intrinsic shape noise (`0.243`) for tangential shear across individual clusters, comparing `ngmix` (solid blue) and `im3shape` (dashed red).[^raw]
- `beta_comp.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `cl234.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `contours_DK15_Bfree.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `daniel.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `gt_comp.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `gx_test_mod.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `ngmix_contam.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `plot_mass_comp_lin.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]
- `sva1_z_sig.pdf` — Figure present in the raw archive (caption/details in truncated section).[^raw]

[^raw]: Stern, C. (2019). "Weak-lensing analysis of SPT-selected galaxy clusters using Dark Energy Survey Science Verification data." 2019MNRAS.485...69S.
