---
type: Source
title: "KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data"
description: "First wide-field tomographic cosmic shear analysis combining 450 deg^2 of optical (KiDS) and near-infrared (VIKING) imaging, yielding S_8 = 0.737^{+0.040}_{-0.036} in 2.3sigma tension with Planck."
tags: ["weak-lensing", "cosmic-shear", "photometric-redshifts"]
aliases: ["2020A&A...633A..69H", "1812.06076"]
bibcode: "2020A&A...633A..69H"
arxiv: "1812.06076"
doi: "10.1051/0004-6361/201834878"
year: 2020
first_author: "Hildebrandt, H."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020A&A...633A..69H"
sources:
  - id: "raw"
    resource: "../../raw/2020A&A...633A..69H"
    title: "KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data"
    author: "human:hildebrandt"
    last_modified: "2020-01-01T00:00:00Z"
---

# Hildebrandt (2020): KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data

## Summary
This paper presents a blind tomographic cosmic shear analysis of the Kilo-Degree Survey ([KiDS](../entities/kids.md)) combined with near-infrared (NIR) imaging from the VISTA Kilo-Degree Infrared Galaxy Survey ([VIKING](../entities/viking.md)) over $450~\mathrm{deg}^2$, dubbed KV450.[^raw] Combining 4-band optical ($ugri$) and 5-band NIR ($ZYJHK_{\rm s}$) forced matched-aperture photometry yields more accurate photometric redshifts, reducing high-redshift ($z > 1$) photo-$z$ scatter and outlier rates by a factor of $\sim 2$ and enabling cosmic shear tomography across five tomographic bins out to $z \sim 1.2$ for $\sim 12 \times 10^6$ galaxies.[^raw]

In a flat $\Lambda$CDM model, the fiducial blind analysis yields $S_8 \equiv \sigma_8\sqrt{\Omega_{\rm m}/0.3} = 0.737_{-0.036}^{+0.040}$ from cosmic shear alone, maintaining a $2.3\sigma$ tension with Planck-Legacy CMB measurements.[^raw] Shear measurements are calibrated with updated image simulations, no significant B-modes are detected, and the result is insensitive to prior choices on intrinsic alignments, baryon feedback, and neutrino mass.[^raw] However, calibrating the source redshift distributions with the 30-band COSMOS-2015 photometric redshift catalog instead of the combined spectroscopic sample increases $S_8$ to $0.761_{-0.036}^{+0.040}$ and alleviates the tension with Planck, highlighting redshift calibration as a primary systematic challenge for cosmic shear surveys.[^raw]

## Key Claims & Measurements
- **Fiducial $S_8$ constraint:** Blind flat $\Lambda$CDM cosmic shear analysis of KV450 yields $S_8 \equiv \sigma_8\sqrt{\Omega_{\rm m}/0.3} = 0.737_{-0.036}^{+0.040}$, in $2.3\sigma$ tension with Planck-Legacy CMB measurements.[^raw]
- **Survey footprint and sample:** Requiring full 9-band KiDS+VIKING coverage reduces the effective unmasked area from $360.3~\mathrm{deg}^2$ (KiDS-450) to $341.3~\mathrm{deg}^2$, containing $\sim 12 \times 10^6$ galaxies in five tomographic bins out to $z \sim 1.2$.[^raw]
- **Photo-$z$ improvement:** Adding 5-band VIKING NIR photometry reduces photo-$z$ scatter and outlier rates by a factor of $\sim 2$ at $z > 1$ compared to optical-only KiDS-450.[^raw]
- **COSMOS-2015 redshift calibration sensitivity:** Calibrating KV450 redshift distributions with 30-band COSMOS-2015 photo-$z$ instead of the combined spectroscopic sample shifts $S_8$ higher by $\sim 0.6\sigma$ to $S_8 = 0.761_{-0.036}^{+0.040}$, closer to DESy1 ($S_8 = 0.782$) and HSC-DR1 ($S_8 = 0.780$).[^raw]
- **Systematic error budget:** Statistical and systematic errors on $S_8$ are comparable in size, with the quantified systematic budget dominated by the multiplicative shear measurement bias uncertainty ($\sigma_m = 0.02$).[^raw]
- **Spectroscopic calibration samples:** Deep DIR/CC calibration uses zCOSMOS ($0.7~\mathrm{deg}^2$, $9\,930$ spec-$z$, $z_{\rm max}=1.0$, $r_{\rm lim}=24$), DEEP2 ($0.8~\mathrm{deg}^2$, $6\,919$ spec-$z$, $z_{\rm max}=1.5$, $r_{\rm lim}=24.5$), VVDS ($1.0~\mathrm{deg}^2$, $4\,688$ spec-$z$, $z_{\rm max}=1.3$, $r_{\rm lim}=25$), GAMA-G15Deep ($1.0~\mathrm{deg}^2$, $1\,792$ spec-$z$, $z_{\rm max}=0.7$, $r_{\rm lim}=22$), and CDFS ($0.1~\mathrm{deg}^2$, $2\,044$ spec-$z$, $z_{\rm max}=1.4$, $r_{\rm lim}=25$); wide CC/OQE calibration uses SDSS ($119.2~\mathrm{deg}^2$, $15\,564$ spec-$z$), GAMA ($75.9~\mathrm{deg}^2$, $79\,756$ spec-$z$), 2dFLenS ($61.2~\mathrm{deg}^2$, $3\,914$ spec-$z$), and WiggleZ ($60.1~\mathrm{deg}^2$, $19\,968$ spec-$z$).[^raw]
- **Spectroscopic quality and completeness:** Only secure spectroscopic redshifts ($\ge 95\%$ confidence, failure rate $\ll 5\%$ and around $\sim 1\%$) are used; at the faint end ($r \sim 24$), the spectroscopic success rate is $\sim 60\text{--}80\%$.[^raw]

## Key Equations & Formalism
- **Lensing amplitude parameter $S_8$**:
  $$S_8 \equiv \sigma_8\sqrt{\frac{\Omega_{\rm m}}{0.3}}$$
  where $\sigma_8$ is the linear-theory root-mean-square fluctuation of the matter density contrast in spheres of radius $8~h^{-1}\mathrm{Mpc}$ at $z=0$ and $\Omega_{\rm m}$ is the cosmic matter density parameter.[^raw]
- **Dark energy equation of state**:
  $$w = \frac{p}{\rho}$$
  where $p$ is the dark energy pressure and $\rho$ is the dark energy density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | Linear-theory RMS matter density fluctuation in $8~h^{-1}\mathrm{Mpc}$ spheres at $z=0$ | dimensionless |
| $\Omega_{\rm m}$ | Cosmic matter density parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $w$ | Dark energy equation-of-state parameter $p/\rho$ | dimensionless |
| $z$ | Redshift | dimensionless |
| $r_{\rm lim}$ | Limiting $r$-band magnitude of spectroscopic calibration sample | mag |
| $\sigma_m$ | Uncertainty on multiplicative shear measurement bias | dimensionless |
| $\xi_+, \xi_-$ | Two-point cosmic shear correlation functions | dimensionless |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — Optical $ugri$ imaging over $450~\mathrm{deg}^2$ providing object detection, optical photometry, and galaxy ellipticity measurements.[^raw]
- [VIKING](../entities/viking.md) — Near-infrared $ZYJHK_{\rm s}$ imaging combined with KiDS over $341.3~\mathrm{deg}^2$ of unmasked overlap.[^raw]
- **GAaP** (`entities/gaap`, candidate) — Gaussian Aperture and PSF forced matched-aperture photometry method used to extract 5-band VIKING NIR fluxes.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian Photometric Redshift code (v1.99.3) used with an improved redshift prior to estimate 9-band photo-$z$.[^raw]
- [SDSS](../entities/sdss.md), [GAMA](../entities/gama.md), [2dFLenS](../entities/2dflens.md), **WiggleZ** (`entities/wigglez`, candidate) — Wide-area spectroscopic surveys used for clustering-redshift calibration (CC and OQE).[^raw]
- [zCOSMOS](../entities/zcosmos.md), [DEEP2](../entities/deep2.md), **VVDS** (`entities/vvds`, candidate), **CDFS** (`entities/cdfs`, candidate) — Deep spectroscopic surveys used for weighted direct (DIR) and small-scale cross-correlation (CC) photo-$z$ calibration.[^raw]
- [CLASS](../entities/class.md), **MontePython** (`entities/montepython`, candidate), [getdist](../entities/getdist.md) — Boltzmann solver, MCMC sampler, and posterior analysis tools used for cosmological inference.[^raw]

## Entities Mentioned
- [KiDS](../entities/kids.md) — Kilo-Degree Survey optical weak-lensing survey.
- [VIKING](../entities/viking.md) — VISTA Kilo-Degree Infrared Galaxy Survey.
- [Planck](../entities/planck.md) — CMB satellite mission providing the Planck-Legacy $\Lambda$CDM baseline.
- [DES](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — Dark Energy Survey and its Year 1 cosmic shear analysis.
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam Wide Survey (HSC-DR1).
- [COSMOS](../entities/cosmos.md) — Deep field providing UltraVISTA NIR data, zCOSMOS spec-$z$, and COSMOS-2015 30-band photo-$z$.
- [CFHTLS](../entities/cfhtls.md) — Canada-France-Hawaii Telescope Legacy Survey (CFHTLS-Deep $z$-band in COSMOS).
- [SDSS](../entities/sdss.md) — Sloan Digital Sky Survey spectroscopic calibration sample.
- [GAMA](../entities/gama.md) — Galaxy and Mass Assembly survey (including GAMA-G15Deep).
- [BPZ](../entities/bpz.md) — Bayesian Photometric Redshift estimation code.
- [2dFLenS](../entities/2dflens.md) — 2-degree Field Lensing Survey.
- **WiggleZ** (`entities/wigglez`, candidate) — WiggleZ Dark Energy Survey.
- [zCOSMOS](../entities/zcosmos.md) — Deep spectroscopic survey in the COSMOS field.
- [DEEP2](../entities/deep2.md) — Deep Extragalactic Evolutionary Probe 2 redshift survey.
- **VVDS** (`entities/vvds`, candidate) — VIMOS VLT Deep Survey.

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic weak gravitational lensing by large-scale structure using $\xi_+$ and $\xi_-$.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — 9-band optical+NIR photo-$z$ estimation and calibration via DIR, CC, and OQE.
- [S_8 Tension](../concepts/s8-tension.md) — $2.3\sigma$ discrepancy in $S_8$ between KV450 cosmic shear and Planck-Legacy CMB measurements.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical nuisance parameterisation marginalised over in the cosmic shear likelihood.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale matter power spectrum suppression marginalised over in cosmological fits.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Point-spread-function distortions and shear calibration biases ($\sigma_m = 0.02$).
- [Covariance Estimation](../concepts/covariance-estimation.md) — Covariance modelling for tomographic shear correlation functions.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Late-time cosmic acceleration parameter $w = p/\rho$ probed by low-redshift structure growth.

## Limitations & Caveats
- Incomplete VIKING coverage shrinks the unmasked area from $360.3~\mathrm{deg}^2$ to $341.3~\mathrm{deg}^2$, and poor VIKING seeing causes `GAaP` photometry failures for the smallest sources, inducing stronger spatial variations in source density.[^raw]
- Systematic and statistical uncertainties on $S_8$ are comparable in magnitude, with the quantified systematic budget dominated by the multiplicative shear bias uncertainty ($\sigma_m = 0.02$).[^raw]
- Uncertainties in the redshift distribution (scatter across the nine calibration setups), intrinsic alignment modelling, baryon feedback, and neutrino mass are difficult to quantify precisely and may rival statistical errors.[^raw]
- Spectroscopic calibration completeness drops to $\sim 60\text{--}80\%$ at $r \sim 24$; while missing high-$z$ galaxies in the "redshift desert" would bias $S_8$ high rather than low, a bias from missing low-$z$ galaxies cannot be excluded without deeper spec-$z$ data.[^raw]
- Internal data-split consistency checks (across tomographic bins, $\xi_+$ vs. $\xi_-$, and angular scales) are subject to a-posteriori look-elsewhere effects unless defined before unblinding.[^raw]

## Key Figures
- `KV450_fidDz_2_Om_S_8_rev1.pdf` — Posterior contours in the $\Omega_{\rm m}$–$S_8$ plane for the fiducial KV450 analysis.[^raw]
- `KV450_fidDz_2_Om_s8_rev1.pdf` — Posterior contours in the $\Omega_{\rm m}$–$\sigma_8$ plane for the fiducial KV450 analysis.[^raw]
- `KV450_fidDz_2_all_params.pdf` — Full cosmological and nuisance parameter posterior distributions for the fiducial setup.[^raw]
- `KV450_ALL_ZBALL_xip_cmcorr_cov_fidDz_2_triangle_rev1.pdf` — Tomographic cosmic shear correlation function data vector and covariance comparison.[^raw]
- `KV450_fidDz_vs_SJTT_2_Om_S_8_rev1.pdf` — Comparison of $\Omega_{\rm m}$–$S_8$ posteriors between the fiducial KV450 setup and alternative setup.[^raw]
- `KV450_nz_2_Om_S_8_rev1.pdf` — Comparison of $\Omega_{\rm m}$–$S_8$ constraints across alternative redshift distribution calibrations.[^raw]
- `KV450_nz_2_Om_s8_rev1.pdf` — Comparison of $\Omega_{\rm m}$–$\sigma_8$ constraints across alternative redshift distribution calibrations.[^raw]
- `Nz_DIR_K450_4panel.pdf` — Direct spectroscopic redshift calibration ($N(z)$ DIR) comparison for KV450 and KiDS-450.[^raw]
- `Nz_DIR_rev1.pdf` — Fiducial DIR-calibrated tomographic redshift distributions $N(z)$.[^raw]
- `Nz_comp_zall_2rows_rev1.pdf` — Comparison of redshift distribution calibration methods across tomographic bins.[^raw]
- `CC_bestfit.pdf` — Best-fit clustering-redshift cross-correlation (CC) calibration results.[^raw]
- `sDIR1_rev1.pdf` — Diagnostic plot for the direct redshift calibration (`sDIR`).[^raw]
- `S8_rev1.pdf` — Summary comparison of $S_8$ constraints across setups and external probes.[^raw]
- `c1_map_ALL_V1p0p0_rev1.pdf` — Spatial map of additive shear bias / $c_1$ diagnostics across the KV450 footprint.[^raw]
- `GAMA_zall_mask_B_s12345_t12345_B_randcorr_rev1.pdf` — Mask and random-correction diagnostic in the GAMA overlap for clustering-redshift calibration.[^raw]

[^raw]: Hildebrandt, H. (2020). "KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data." 2020A&A...633A..69H.
