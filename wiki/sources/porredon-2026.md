---
type: Source
title: "DESI-DR1 3 × 2 -pt analysis: consistent cosmology across weak lensing surveys"
description: "Unified 3x2-pt cosmological analysis combining DESI-DR1 projected galaxy clustering with weak lensing from DES-Y3, KiDS-1000, and HSC-Y3, yielding mutually consistent S_8 constraints."
tags: ["cosmology", "weak-lensing", "large-scale-structure"]
aliases: ["2026OJAp....961342P", "2512.15960"]
bibcode: "2026OJAp....961342P"
arxiv: "2512.15960"
doi: "10.48550/arXiv.2512.15960"
year: 2026
first_author: "Porredon, A.,"
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:57Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026OJAp....961342P"
sources:
  - id: "raw"
    resource: "../../raw/2026OJAp....961342P"
    title: "DESI-DR1 3 × 2 -pt analysis: consistent cosmology across weak lensing surveys"
    author: "human:porredon"
    last_modified: "2026-01-01T00:00:00Z"
---

# Porredon (2026): DESI-DR1 3 × 2 -pt analysis: consistent cosmology across weak lensing surveys

## Summary
This paper presents a unified $3 \times 2$-pt cosmological analysis combining spectroscopic projected galaxy clustering from the Dark Energy Spectroscopic Instrument Data Release 1 (DESI-DR1) with weak gravitational lensing shear catalogues from three imaging surveys: the Dark Energy Survey Year 3 (DES-Y3), the Kilo-Degree Survey (KiDS-1000), and the Hyper Suprime-Cam Survey Year 3 (HSC-Y3).[^raw] Using DESI Bright Galaxy Survey (BGS) and Luminous Red Galaxy (LRG) samples as foreground lenses, the analysis measures cosmic shear $\xi_{\pm}(\theta)$, tangential shear galaxy-galaxy lensing $\gamma_{\rm t}(\theta)$, and projected galaxy clustering $w_{\rm p}(r_{\rm p})$ under a single modelling and inference pipeline tailored to each weak lensing survey's requirements.[^raw]

The authors extend $3 \times 2$-pt analytical covariance frameworks to incorporate $w_{\rm p}(r_{\rm p})$—including all cross-covariances between probes—and introduce a blinding procedure that preserves goodness-of-fit statistics while guarding against confirmation bias.[^raw] After verifying consistency between cosmic shear and $2 \times 2$-pt constraints, the joint $3 \times 2$-pt fits in flat $\Lambda$CDM and flat $w$CDM yield mutually consistent determinations of $S_8$ across all three weak lensing surveys, showing agreement with *Planck* CMB constraints at the $1.5-2\sigma$ level in the $S_8 - \Omega_{\rm m}$ plane.[^raw]

## Key Claims & Measurements
- **Flat $\Lambda$CDM $3 \times 2$-pt $S_8$ constraints:** $S_8 = 0.786^{+0.022}_{-0.019}$ (2.6% precision) for DESI-DR1 + DES-Y3, $S_8 = 0.760^{+0.020}_{-0.018}$ (2.5% precision) for DESI-DR1 + KiDS-1000, and $S_8 = 0.771^{+0.026}_{-0.027}$ (3.4% precision) for DESI-DR1 + HSC-Y3.[^raw]
- **Consistency with *Planck* CMB:** The three $3 \times 2$-pt determinations of $S_8$ are mutually consistent across weak lensing surveys and compatible with *Planck* CMB constraints at the $1.5-2\sigma$ level in the $S_8 - \Omega_{\rm m}$ plane, with lower central values.[^raw]
- **Flat $w$CDM dark energy equation of state:** The $3 \times 2$-pt fits yield $w = -1.12^{+0.32}_{-0.45}$ for DES-Y3, $w = -0.88^{+0.18}_{-0.42}$ for KiDS-1000, and $w = -1.27^{+0.33}_{-0.40}$ for HSC-Y3, all consistent with the $\Lambda$CDM value $w = -1$.[^raw]
- **Survey overlap footprints with DESI-DR1:** The overlapping sky area with DESI-DR1 is $851.3\,\mathrm{deg}^2$ for DES-Y3 (out of $4{,}143\,\mathrm{deg}^2$), $446.8\,\mathrm{deg}^2$ for KiDS-1000 (out of $1{,}006\,\mathrm{deg}^2$), and almost complete overlap for HSC-Y3 ($434\,\mathrm{deg}^2$).[^raw]
- **Linear-bias scale cuts:** For galaxy-galaxy lensing and projected clustering, the analysis includes scales down to $(r_{\rm p,ggl},\, r_{\rm p,clus}) = (6,\, 8)\,h^{-1}\,\mathrm{Mpc}$ (inferred for $r_{\rm p,clus}$ from the comparison noting scales up to $6\,h^{-1}\,\mathrm{Mpc}$ for galaxy-galaxy lensing via point-mass marginalisation alongside $(12,\, 8)\,h^{-1}\,\mathrm{Mpc}$ in prior linear-bias analyses).[^raw]
- **Comparison with fiducial survey analyses:** The $3 \times 2$-pt 1D marginalised constraints on $S_8$, $\Omega_{\rm m}$, and $\sigma_8$ in $\Lambda$CDM agree with the respective fiducial collaboration analyses within $< 1\sigma$.[^raw]

## Key Equations & Formalism
- **Amplitude of matter fluctuations parameter ($S_8$):**
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}$$
  where $\sigma_8$ is the RMS linear matter fluctuation amplitude and $\Omega_{\rm m}$ is the present-day matter density parameter.[^raw]
- **$3 \times 2$-pt configuration-space data vector:**
  $$\left\{ \xi_{\pm}(\theta),\, \gamma_{\rm t}(\theta),\, w_{\rm p}(r_{\rm p}) \right\}$$
  where $\xi_{\pm}(\theta)$ are the tomographic cosmic shear two-point correlation functions, $\gamma_{\rm t}(\theta)$ is the average tangential shear around DESI lens galaxies, and $w_{\rm p}(r_{\rm p})$ is the projected galaxy correlation function of the DESI spectroscopic lens samples.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Matter fluctuation amplitude $\sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation amplitude | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $w$ | Constant dark energy equation-of-state parameter | dimensionless |
| $\xi_{\pm}(\theta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $\gamma_{\rm t}(\theta)$ | Tangential shear around lens galaxies | dimensionless |
| $w_{\rm p}(r_{\rm p})$ | Projected galaxy two-point correlation function | $h^{-1}\,\mathrm{Mpc}$ |
| $\Delta\Sigma(r_{\rm p})$ | Excess surface mass density profile | projected mass density |
| $\theta$ | Angular separation between galaxies | angular |
| $r_{\rm p}$ | Projected separation at lens redshift | $h^{-1}\,\mathrm{Mpc}$ |
| $z$ | Redshift | dimensionless |
| $\sigma_e$ | Intrinsic galaxy shape noise | dimensionless |

## Data, Mocks & Tools Used
- [DESI](../entities/desi.md) — DESI-DR1 spectroscopic catalogues (13.1M galaxies): BGS lens samples in $0.1 < z < 0.4$ (split into $0.1-0.2$, $0.2-0.3$, $0.3-0.4$ with luminosity cuts) and LRG lens samples in $0.4 < z < 0.8$ (split into $0.4-0.6$, $0.6-0.8$).[^raw]
- [DES-Y3](../entities/des-y3.md) — Weak lensing shear catalogue ($>10^8$ objects, $4{,}143\,\mathrm{deg}^2$, $5.6\,\mathrm{arcmin}^{-2}$, $\sigma_e = 0.26$) in four tomographic bins $[0.00, 0.36, 0.63, 0.89, 2.00]$ using revised bin assignments.[^raw]
- [KiDS](../entities/kids.md) — KiDS-1000 weak lensing catalogue ($1{,}006\,\mathrm{deg}^2$, 21M galaxies, $6.2\,\mathrm{arcmin}^{-2}$) in five tomographic bins $[0.1, 0.3, 0.5, 0.7, 0.9, 1.2]$ calibrated with VISTA-VIKING nine-band photometry and *lens*fit shapes.[^raw]
- [HSC-Y3](../entities/hsc-y3.md) — Weak lensing shear catalogue ($434\,\mathrm{deg}^2$, $19.9\,\mathrm{arcmin}^{-2}$, $i$-band seeing $\sim 0.6\arcsec$) in four tomographic bins $[0.3, 0.6, 0.9, 1.2, 1.5]$ using re-Gaussianization PSF correction.[^raw]
- [metacalibration](../entities/metacalibration.md) — Self-calibrating shear measurement pipeline used for DES-Y3.[^raw]

## Entities Mentioned
- [DESI](../entities/desi.md) — Spectroscopic survey providing DR1 BGS and LRG lens catalogues.[^raw]
- [DES-Y3](../entities/des-y3.md) — Weak lensing dataset overlapping DESI-DR1 over $851.3\,\mathrm{deg}^2$.[^raw]
- [KiDS](../entities/kids.md) — Weak lensing survey (KiDS-1000) overlapping DESI-DR1 over $446.8\,\mathrm{deg}^2$.[^raw]
- [HSC-Y3](../entities/hsc-y3.md) — Weak lensing survey overlapping almost completely with DESI-DR1.[^raw]
- [Planck](../entities/planck.md) — CMB baseline dataset used for parameter-shift consistency tests in $S_8 - \Omega_{\rm m}$.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic survey used in the fiducial KiDS-1000 $3 \times 2$-pt comparison.[^raw]
- [SDSS](../entities/sdss.md) — Spectroscopic DR11 catalogue used in the fiducial HSC-Y3 $3 \times 2$-pt analyses.[^raw]
- [DES-Y1](../entities/des-y1.md) — Earlier DES release referenced for linear galaxy bias scale cuts.[^raw]
- [Euclid](../entities/euclid.md) — Stage-IV survey noted for future synergies with DESI.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Simulation-based emulator used in prior HSC-Y3 quasi-nonlinear $3 \times 2$-pt modelling.[^raw]
- [metacalibration](../entities/metacalibration.md) — Shear calibration pipeline for DES-Y3.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic shear two-point correlation functions $\xi_{\pm}(\theta)$ from DES-Y3, KiDS-1000, and HSC-Y3.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing modelled via $\gamma_{\rm t}(\theta)$ (noting $\Delta\Sigma(r_{\rm p})$ measurements exist in companion work).[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Consistency of $S_8$ across DES-Y3, KiDS-1000, HSC-Y3, and *Planck* CMB ($1.5-2\sigma$).[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic jointly modelled in the $3 \times 2$-pt pipeline.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift distributions and calibration uncertainties adopted from each WL survey.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Baryonic effects on the matter power spectrum accounted for in the unified pipeline.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constant $w$ constraints in flat $w$CDM.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Contrasted with projected clustering $w_{\rm p}(r_{\rm p})$ and deferred to companion full-shape papers.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Referenced for DESI Key Project BGS/LRG sample definitions.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical $3 \times 2$-pt covariance extended to include $w_{\rm p}(r_{\rm p})$ and all probe cross-covariances.[^raw]

## Limitations & Caveats
- **Limited DESI-DR1 / WL overlap:** The small overlapping footprint between DESI-DR1 and DES-Y3 ($851.3\,\mathrm{deg}^2$) or KiDS-1000 ($446.8\,\mathrm{deg}^2$) reduces galaxy-galaxy lensing signal-to-noise relative to full-survey internal analyses.[^raw]
- **Projected 2D clustering only:** Using $w_{\rm p}(r_{\rm p})$ discards 3D redshift-space distortion information that anisotropic clustering multipoles retain.[^raw]
- **Linear-bias scale restrictions:** Small non-linear scales are excluded from the fiducial linear galaxy bias model (extended only to $6\,h^{-1}\,\mathrm{Mpc}$ in galaxy-galaxy lensing via point-mass marginalisation).[^raw]
- **Survey-specific photo-z calibrations:** The analysis adopts each weak lensing collaboration's own photometric redshift distributions and priors rather than a single unified redshift calibration.[^raw]
- **Exclusion of high-redshift DESI samples:** The $0.8 < z < 1.1$ LRGs, ELGs, and QSOs are omitted due to low lensing efficiency with current weak lensing source catalogues.[^raw]

## Key Figures
- `3x2_comp_surveys.pdf` — Comparison of DESI-DR1 $3 \times 2$-pt $\Lambda$CDM constraints on $S_8$, $\Omega_{\rm m}$, and $\sigma_8$ against each weak lensing collaboration's fiducial analysis.[^raw]
- `baseline_robustness.pdf` — Robustness tests of the baseline $3 \times 2$-pt constraints under data splits and analysis variations.[^raw]
- `comp_xigtwp_lcdm_OmS8_IA.pdf` — $\Lambda$CDM $\Omega_{\rm m}-S_8$ constraints across surveys with intrinsic alignment variations.[^raw]
- `comp_xigtwp_lcdm_OmS8_IA_Tagn.pdf` — $\Lambda$CDM $\Omega_{\rm m}-S_8$ constraints comparing intrinsic alignment and AGN baryonic feedback ($T_{\rm AGN}$) modelling.[^raw]
- `comp_xigtwp_lcdm_OmS8_planck.pdf` — Comparison of $\Lambda$CDM $3 \times 2$-pt $\Omega_{\rm m}-S_8$ contours across DES-Y3, KiDS-1000, and HSC-Y3 against *Planck* CMB.[^raw]
- `comp_xigtwp_lcdm_bias.pdf` — Comparison of galaxy bias constraints across the three $3 \times 2$-pt survey combinations in $\Lambda$CDM.[^raw]
- `comp_xigtwp_lcdm_mag.pdf` — Impact of magnification modelling on $\Lambda$CDM $3 \times 2$-pt constraints.[^raw]
- `comp_xigtwp_wcdm_OmS8w.pdf` — Flat $w$CDM constraints in $\Omega_{\rm m}$, $S_8$, and $w$ across DES-Y3, KiDS-1000, and HSC-Y3.[^raw]
- `desy3_xigtwp_lcdm_OmS8.pdf` — DESI-DR1 + DES-Y3 $\Lambda$CDM $\Omega_{\rm m}-S_8$ constraints from cosmic shear, $2 \times 2$-pt, and $3 \times 2$-pt.[^raw]
- `desy3_xigtwp_lcdm_deltaz_deltac.pdf` — DESI-DR1 + DES-Y3 $\Lambda$CDM nuisance parameter posteriors ($\Delta z$, $\Delta c$).[^raw]
- `hscy1_xigtwp_lcdm_26062025_OmS8.pdf` — HSC-Y1 comparison $\Lambda$CDM $\Omega_{\rm m}-S_8$ contours.[^raw]
- `hscy3_xigtwp_lcdm_IA_deltaz.pdf` — DESI-DR1 + HSC-Y3 $\Lambda$CDM intrinsic alignment and photometric redshift shift ($\Delta z$) posteriors.[^raw]
- `hscy3_xigtwp_lcdm_OmS8.pdf` — DESI-DR1 + HSC-Y3 $\Lambda$CDM $\Omega_{\rm m}-S_8$ constraints from cosmic shear, $2 \times 2$-pt, and $3 \times 2$-pt.[^raw]
- `hscy3_xigtwp_lcdm_m_psf.pdf` — DESI-DR1 + HSC-Y3 $\Lambda$CDM multiplicative shear bias ($m$) and PSF systematic posteriors.[^raw]
- `kids1000_xigtwp_lcdm_OmS8.pdf` — DESI-DR1 + KiDS-1000 $\Lambda$CDM $\Omega_{\rm m}-S_8$ constraints from cosmic shear, $2 \times 2$-pt, and $3 \times 2$-pt.[^raw]

[^raw]: Porredon, A., (2026). "DESI-DR1 3 × 2 -pt analysis: consistent cosmology across weak lensing surveys." 2026OJAp....961342P.
