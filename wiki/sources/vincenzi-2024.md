---
type: Source
title: "The Dark Energy Survey Supernova Program: Cosmological Analysis and Systematic Uncertainties"
description: "Presents the full five-year photometrically-classified Type Ia supernova Hubble diagram, distance measurements, and systematic uncertainty budget for the Dark Energy Survey Supernova Program (DES-SN5YR)."
tags: ["supernova-cosmology", "dark-energy", "photometric-classification", "systematic-uncertainties"]
aliases: ["2024ApJ...975...86V", "2401.02945"]
bibcode: "2024ApJ...975...86V"
arxiv: "2401.02945"
doi: "10.48550/arXiv.2401.02945"
year: 2024
first_author: "Vincenzi, M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024ApJ...975...86V"
sources:
  - id: "raw"
    resource: "../../raw/2024ApJ...975...86V"
    title: "The Dark Energy Survey Supernova Program: Cosmological Analysis and Systematic Uncertainties"
    author: "human:vincenzi"
    last_modified: "2024-01-01T00:00:00Z"
---

# Vincenzi (2024): The Dark Energy Survey Supernova Program: Cosmological Analysis and Systematic Uncertainties

## Summary

This paper presents the cosmological analysis, distance-estimation pipeline, and systematic uncertainty modeling for the full five-year photometrically-classified Type Ia supernova (SN Ia) sample from the [Dark Energy Survey (DES)](../entities/des.md) supernova program (DES-SN5YR), combined with external spectroscopically-classified low-redshift ($z < 0.1$) SN Ia samples.[^raw] Out of more than 20,000 SN candidates discovered by DES-SN and 7,000 host-galaxy spectroscopic redshifts obtained primarily via the OzDES program, light-curve quality cuts yield the largest single-survey SN Ia Hubble diagram to date, increasing the number of known $z > 0.5$ supernovae by a factor of five.[^raw]

Compared to the earlier three-year spectroscopically-classified DES-SN3YR analysis (207 SNe Ia), DES-SN5YR introduces major methodological upgrades: photometric classification with non-Ia contamination modeling, the SALT3 light-curve model, host dust-based intrinsic scatter models incorporating correlations with host stellar mass ($M_{\star}$) and rest-frame $u-r$ color, host spectroscopic redshift efficiency modeling, updated internal and Supercal-Fragilistic cross-calibration, wavelength-dependent atmospheric corrections (Differential Chromatic Refraction and $\lambda$-dependent seeing), and an un-binned systematic covariance matrix.[^raw]

The authors validate the full distance-inference and bias-correction pipeline and quantify the systematic error budget across flat $\Lambda$CDM and flat $w$CDM cosmologies.[^raw] Statistical uncertainties dominate over systematic uncertainties in all cases, with photometric classification uncertainties contributing less than 10% of the total systematic uncertainty budget, demonstrating readiness for next-generation photometric SN surveys such as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) and [Nancy Grace Roman Space Telescope](../entities/roman.md).[^raw]

## Key Claims & Measurements

- DES-SN discovered more than 20,000 SN candidates and obtained 7,000 host-galaxy spectroscopic redshifts across ten $\sim 3\ \mathrm{deg}^2$ fields (two deep fields `X3` and `C3` to $24.5\ \mathrm{mag}$ in $r$-band, and eight shallow fields to $23.5\ \mathrm{mag}$).[^raw]
- The DES-SN5YR sample increases the number of known $z > 0.5$ supernovae by a factor of five and has an overlap of 146 SNe with the Pantheon+ compilation.[^raw]
- Combining the DES-SN + low-$z$ sample with [Planck Collaboration](../entities/planck.md) CMB measurements reduces uncertainties on cosmological parameters by a factor of 4.[^raw]
- Statistical uncertainties dominate over systematics in all tested cosmological models, and uncertainties from photometric classification constitute less than 10% of the total systematic uncertainty budget.[^raw]
- Internal DES calibration via the Forward Global Calibration Method (FGCM) using 17 million tertiary standard stars (`Y3GOLD`) achieves $\sim 1\%$ absolute calibration and $< 3\ \mathrm{mmag}$ all-sky uniformity.[^raw]
- Cross-calibration via Supercal-Fragilistic yields DECam AB offsets and stat+syst uncertainties of $+0.002 \pm 0.006\ (g)$, $-0.009 \pm 0.006\ (r)$, $-0.007 \pm 0.006\ (i)$, and $+0.006 \pm 0.006\ (z)$, reducing the diagonal AB offset uncertainty by roughly half compared to the $0.011\ \mathrm{mag}$ C26202-based calibration and introducing a $\sim 5\ \mathrm{mmag}$ color correction in $g-z$ ($\sim 3\ \mathrm{mmag}$ in $g-i$) relative to DES-SN3YR.[^raw]
- Consistent host-galaxy SED fitting gives high stellar mass ($M_{\star} > 10^{10}\ M_{\odot}$) fractions of 68% for DES-SN hosts and 69% for external low-$z$ hosts (compared to 59% in earlier low-$z$ analyses).[^raw]
- In the combined DES-SN + low-$z$ sample ($N_{\mathrm{SNe}} = 1829$, comprising 1635 DES SNe and 194 low-$z$ SNe), the nominal nuisance parameter fit yields $\alpha = 0.161(1)$, $\beta = 3.12(3)$, $\gamma = 0.038(7)$, $\sigma_{\rm gray} = 0.04$, and $\mathrm{RMS} = 0.168$ (for $P_{\mathrm{Ia}} > 0.5$).[^raw]
- Requiring at least one pre-peak detection before $-2$ days (reducing the sample to $N_{\mathrm{SNe}} = 1713$, removing 2% of DES SNe and 41% of low-$z$ SNe) yields $\alpha = 0.161(3)$, $\beta = 3.13(3)$, $\gamma = 0.036(8)$, $\mathrm{RMS} = 0.17$, and a non-significant shift $\Delta w_{\rm stat} = 0.013 \pm 0.139$ (consistent with $0.013 \pm 0.051$ across 25 simulated samples).[^raw]

## Key Equations & Formalism

*(Note: The detailed distance-modulus likelihood and Tripp relation referenced as Eq.~\ref{eq:tripp} in the calibration section reside in the truncated middle sections of the provided source text; only mathematical definitions explicitly present in the provided text are listed below.)*

- **Host-galaxy association criterion**: A SN is classified as hostless if no galaxy is detected within Directional Light Radius threshold:
  $$\mathrm{DLR} < 4$$
  using the Directional Light Radius method.[^raw]
- **High-mass host galaxy threshold**: Host galaxies are split into low-mass and high-mass bins at:
  $$M_{\star} > 10^{10}\ M_{\odot}$$
  estimated with PÉGASE2 spectral templates and a Kroupa initial mass function.[^raw]
- **Low-redshift peculiar-velocity cut**: External low-$z$ SNe are restricted to:
  $$0.025 < z < 0.1$$
  to mitigate peculiar-velocity uncertainties, with an added $1\%$ photometric error floor ($2\%$ for Foundation $z$-band).[^raw]
- **Photometric Ia purity cut (for RMS reporting)**: Sample RMS in Table~\ref{tab:nuisance_Tpeak} is evaluated using:
  $$P_{\mathrm{Ia}} > 0.5$$
  on the DES-SN sample.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic redshift | dimensionless |
| $\Omega_M$ | Cosmic matter density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\alpha$ | SN Ia stretch-luminosity nuisance parameter | dimensionless |
| $\beta$ | SN Ia color-luminosity nuisance parameter | dimensionless |
| $\gamma$ | Host-galaxy stellar-mass step nuisance parameter | mag |
| $\sigma_{\rm gray}$ | Gray intrinsic scatter of SN Ia distances | mag |
| $x_1$ | SALT3 light-curve stretch parameter | dimensionless |
| $P_{\mathrm{Ia}}$ | Photometric classification probability of being a Type Ia SN | dimensionless |
| $M_{\star}$ | Host-galaxy stellar mass | $M_{\odot}$ |
| $u - r$ | Host-galaxy rest-frame optical color | mag |
| $\mathrm{DLR}$ | Directional Light Radius host-association metric | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — Five-year DES-SN imaging program over ten $\sim 3\ \mathrm{deg}^2$ fields.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field camera on the Victor M. Blanco telescope used for DES-SN $griz$ observations.[^raw]
- **OzDES** (`entities/ozdes`, candidate) — Auxiliary spectroscopic survey using the [2dF](../entities/2df.md) fibre positioner and AAOmega spectrograph on the AAT to measure SN host-galaxy redshifts.[^raw]
- **CfA3 / CfA4** (`entities/cfa`, candidate), **CSP DR3** (`entities/csp`, candidate), and **Foundation SN Survey** (`entities/foundation`, candidate) — External low-$z$ ($0.025 < z < 0.1$) spectroscopically-classified SN Ia anchor samples.[^raw]
- [GALEX](../entities/galex.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — UV and $u$-band photometry used to measure consistent low-$z$ host-galaxy stellar masses and rest-frame $u-r$ colors.[^raw]
- [Pan-STARRS (PS1)](../entities/pan-starrs.md), [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), and **SNLS** (`entities/snls`, candidate) — External wide-field surveys cross-calibrated with DECam in Supercal-Fragilistic.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Primary standard star C26202 reference for AB calibration comparison.[^raw]
- **SALT3** (`entities/salt3`, candidate) — Upgraded SN Ia light-curve model replacing **SALT2** (`entities/salt2`, candidate).[^raw]
- **Scene Modeling Photometry (SMP)** (`entities/des-smp`, candidate) and **FGCM** (`entities/fgcm`, candidate) — DES-SN forced time-varying SN + static host photometry and internal `Y3GOLD` tertiary star calibration.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent survey and DES-SN3YR / DES-SN5YR supernova programs.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Instrument used for DES-SN imaging and $griz$ filter calibration.[^raw]
- [Planck Collaboration](../entities/planck.md) — CMB measurements combined with DES-SN5YR to reduce cosmological parameter uncertainties by a factor of 4.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field survey motivating photometric SN Ia cosmology.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Future space-based SN cosmology survey.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Used for Supercal-Fragilistic cross-calibration and low-$z$ host $u$-band photometry (SDSS SN sample excluded from Hubble diagram).[^raw]
- [Pan-STARRS (PS1)](../entities/pan-starrs.md) — Cross-calibrated stellar catalog in Supercal-Fragilistic.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — CalSpec standard star C26202 reference.[^raw]
- [2dF](../entities/2df.md) — Fibre positioner on the Anglo-Australian Telescope used by **OzDES** (`entities/ozdes`, candidate).[^raw]
- **Pantheon+** (`entities/pantheon-plus`, candidate) — Prior SN Ia compilation sharing 146 overlapping DES SNe.[^raw]

## Concepts Covered

- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Primary cosmological target ($w$ in flat $w$CDM) constrained by the DES-SN5YR + low-$z$ Hubble diagram.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Differential Chromatic Refraction (DCR) and wavelength-dependent seeing causing color-dependent PSF mis-modeling in ground-based SN photometry.[^raw]
- **Type Ia Supernovae (SNe Ia)** (`concepts/type-ia-supernovae`, candidate) — Standardizable candles used to trace the expansion history across $0.025 < z < 1.2$.[^raw]
- **Photometric Classification** (`concepts/photometric-classification`, candidate) — Machine-learning/template classification of SNe without real-time spectra, contributing $< 10\%$ of the total systematic budget.[^raw]
- **Photometric Calibration** (`concepts/photometric-calibration`, candidate) — FGCM internal calibration and Supercal-Fragilistic multi-survey AB cross-calibration.[^raw]
- **SN Ia Intrinsic Scatter & Host-Dust Step** (`concepts/sn-ia-intrinsic-scatter`, candidate) — Dust-based intrinsic scatter models correlating SN Ia properties ($x_1$, color, Hubble residuals) with host $M_{\star}$ and rest-frame $u-r$.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Un-binned systematic covariance matrix for cosmological parameter inference.[^raw]

## Limitations & Caveats

- Selection functions of external low-$z$ targeted surveys (such as CfA) are not as well understood as the DES-SN selection function and must be inferred by adjusting simulations to match observed distributions.[^raw]
- Low-$z$ sample statistics are limited, making it challenging to independently constrain SN dust properties in the low-$z$ anchor samples alone.[^raw]
- Wavelength-dependent atmospheric corrections (DCR and $\lambda$-dependent seeing) are applied to DES-SN photometry but are not included for the external low-$z$ samples.[^raw]
- In the external low-$z$ sample, 41% (80 of 194) of SNe lack a detection before $-2$ days relative to peak brightness, compared to only 2% (36 of 1635) in DES-SN, though restricting to pre-peak detections produces a statistically insignificant shift in $w$ ($\Delta w_{\rm stat} = 0.013 \pm 0.139$).[^raw]
- Historical low-$z$ samples (LOSS, SOUSA) and intermediate-$z$ samples (SDSS SN) are excluded to avoid introducing additional survey-specific calibration and selection systematics.[^raw]

## Key Figures

- `HD_5yr.pdf` — Final five-year DES-SN + low-$z$ Hubble diagram.[^raw]
- `Corner.pdf` — Best-fit dust model posterior from the dust fitting code and three systematic realizations.[^raw]
- `PAPER_COLOR+MASS_SPLITCOLOR.pdf` — DES-SN Hubble residuals vs. SN color split by host-galaxy rest-frame color.[^raw]
- `PAPER_COLOR+MASS_SPLITMASS.pdf` — DES-SN Hubble residuals vs. SN color split by host-galaxy stellar mass.[^raw]
- `PAPER_LOWZ_COLOR+MASS_SPLITCOLOR.pdf` — External low-$z$ Hubble residuals vs. SN color split by host-galaxy rest-frame color.[^raw]
- `PAPER_LOWZ_COLOR+MASS_SPLITMASS.pdf` — External low-$z$ Hubble residuals vs. SN color split by host-galaxy stellar mass.[^raw]
- `SYST_table_xlog.png` — Systematic uncertainty budget summary.[^raw]
- `SYST_table_contam_xlog.png` — Systematic uncertainty budget including non-Ia contamination.[^raw]
- `error_budget_PAPER_both.pdf` — Combined statistical and systematic error budget comparison.[^raw]
- `FoM_budget.pdf` — Dark energy Figure of Merit budget across systematics.[^raw]
- `biascorMu_des.pdf` — Distance-modulus bias corrections for the DES-SN sample.[^raw]
- `classification_comparison_VENN.pdf` — Comparison of photometric classification algorithms.[^raw]
- `comparison_Phils.pdf` — Comparison of photometric/analysis variants.[^raw]
- `nuis_param_evolution.pdf` — Evolution of SN Ia nuisance parameters ($\alpha$, $\beta$, $\gamma$, $\sigma_{\rm gray}$).[^raw]

[^raw]: Vincenzi, M. (2024). "The Dark Energy Survey Supernova Program: Cosmological Analysis and Systematic Uncertainties." 2024ApJ...975...86V.
