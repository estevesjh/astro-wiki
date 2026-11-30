---
type: Source
title: "DESI 2024 III: baryon acoustic oscillations from galaxies and quasars"
description: "Measurement of the baryon acoustic oscillation (BAO) standard ruler across 0.1 < z < 2.1 using over 5.7 million galaxy and quasar redshifts from DESI Data Release 1, achieving a 0.52% aggregate distance precision."
tags: ["cosmology", "baryon-acoustic-oscillations", "spectroscopic-survey"]
aliases: ["2025JCAP...04..012A", "2404.03000"]
bibcode: "2025JCAP...04..012A"
arxiv: "2404.03000"
doi: "10.1088/1475-7516/2025/04/012"
year: 2025
first_author: "Adame, A. G."
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...04..012A"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...04..012A"
    title: "DESI 2024 III: baryon acoustic oscillations from galaxies and quasars"
    author: "human:adame"
    last_modified: "2025-01-01T00:00:00Z"
---

# Adame (2025): DESI 2024 III: baryon acoustic oscillations from galaxies and quasars

## Summary
This paper presents the first-year (Data Release 1, DR1) galaxy and quasar [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) measurements from the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md). Using over 5.7 million unique redshifts spanning $0.1 < z < 2.1$ over an effective volume of $\sim 18\text{ Gpc}^3$—roughly a factor of three larger than SDSS DR16—the analysis maps the cosmic expansion history $H(z)$ and angular diameter distance $D_A(z)$ across six redshift bins using bright galaxies (BGS), luminous red galaxies (LRGs), emission line galaxies (ELGs), a combined LRG+ELG sample, and quasars (QSOs).[^raw]

The analysis introduces several methodological advances over previous spectroscopic BAO surveys, including the first catalog-level blinding in a BAO analysis to mitigate confirmation bias, a unified pipeline across configuration and Fourier space, the `recsym` density-field reconstruction convention, and a spline-based broadband marginalization model. Combined with a coordinated systematic error budget covering theory, halo occupation distribution (HOD), fiducial cosmology, imaging/spectroscopic systematics, reconstruction, and covariance choices, the measurements establish the highest aggregate BAO precision to date ($0.52\%$) and the first high-significance galaxy BAO detection at $z > 1$ ($7.0\sigma$ for ELG2).[^raw]

## Key Claims & Measurements
- **Sample size and volume:** Over $5.7\text{ million}$ unique galaxy and quasar redshifts across $0.1 < z < 2.1$ from $2,744$ dark-time tiles and $2,275$ bright-time tiles observed between May 14, 2021 and June 14, 2022, yielding a total effective volume of $\sim 18\text{ Gpc}^3$.[^raw]
- **Tracer statistics (`tab:Y1data`):**
  - **BGS** ($0.1 < z < 0.4$, $z_{\rm eff} = 0.30$): $N_{\rm tracer} = 300,017$, $V_{\rm eff} = 1.7\text{ Gpc}^3$, $D_V/r_d$ precision $1.9\%$, detection significance $4.0\sigma$.[^raw]
  - **LRG1** ($0.4 < z < 0.6$, $z_{\rm eff} = 0.51$): $N_{\rm tracer} = 506,905$, $V_{\rm eff} = 2.6\text{ Gpc}^3$, $D_V/r_d$ precision $1.2\%$, $D_H/D_M$ precision $4.1\%$.[^raw]
  - **LRG2** ($0.6 < z < 0.8$, $z_{\rm eff} = 0.71$): $N_{\rm tracer} = 771,875$, $V_{\rm eff} = 4.0\text{ Gpc}^3$, $D_V/r_d$ precision $1.2\%$, $D_H/D_M$ precision $4.1\%$, with $D_M(0.71)/r_d = 16.85 \pm 0.32$, $D_H(0.71)/r_d = 20.08 \pm 0.60$, and correlation $r_{\rm off} = -0.420$.[^raw]
  - **LRG3** ($0.8 < z < 1.1$, $z_{\rm eff} = 0.92$): $N_{\rm tracer} = 859,824$, $V_{\rm eff} = 5.0\text{ Gpc}^3$.[^raw]
  - **ELG1** ($0.8 < z < 1.1$, $z_{\rm eff} = 0.95$): $N_{\rm tracer} = 1,016,340$, $V_{\rm eff} = 2.0\text{ Gpc}^3$.[^raw]
  - **LRG+ELG combined** ($0.8 < z < 1.1$, $z_{\rm eff} = 0.93$): $N_{\rm tracer} = 1,876,164$, $V_{\rm eff} = 6.5\text{ Gpc}^3$, $D_V/r_d$ precision $0.8\%$, $D_H/D_M$ precision $2.7\%$, highest detection significance at $9.1\sigma$ ($\sim 10\%$ improvement over single tracers).[^raw]
  - **ELG2** ($1.1 < z < 1.6$, $z_{\rm eff} = 1.32$): $N_{\rm tracer} = 1,415,687$, $V_{\rm eff} = 2.7\text{ Gpc}^3$, $D_V/r_d$ precision $1.5\%$, detection significance $7.0\sigma$.[^raw]
  - **QSO** ($0.8 < z < 2.1$, $z_{\rm eff} = 1.49$): $N_{\rm tracer} = 856,652$, $V_{\rm eff} = 1.5\text{ Gpc}^3$, $D_V/r_d$ precision $2.6\%$, $D_H/D_M$ precision $4.6\%$.[^raw]
- **Aggregate precision:** $0.52\%$ on the isotropic BAO scale $D_V/r_d$ across all galaxy and quasar tracers combined, improving upon the $0.64\%$ aggregate precision of SDSS.[^raw]
- **Systematic error budget:** Conservative total systematic uncertainties of $0.245\%$ on the isotropic BAO scale ($\alpha_{\rm iso}$) and $0.300\%$ on the anisotropic Alcock-Paczynski distortion ($\alpha_{\rm AP}$).[^raw]
- **Comparison with Planck and SDSS:** Measurements at $z > 0.8$ agree with the fiducial [Planck Collaboration](../entities/planck.md) $\Lambda$CDM expansion history, whereas $z < 0.8$ measurements show smaller inferred distances (larger observed BAO scales), driven by $D_H/r_d$ at $z_{\rm eff} = 0.51$ and by $D_M/r_d$ and $D_V/r_d$ at $z_{\rm eff} = 0.71$. The DESI LRG2 measurement at $z_{\rm eff} = 0.71$ exhibits a $2.7\sigma$–$3\sigma$ discrepancy ($2.5\sigma$–$2.8\sigma$ when reanalyzing SDSS data with the DESI pipeline) relative to eBOSS DR16 LRG ($D_M(0.70)/r_d = 17.86 \pm 0.33$), assuming a cross-correlation between $0$ and $0.21$.[^raw]

## Key Equations & Formalism
- **Anisotropic BAO dilation parameters** relative to the fiducial cosmology template:
  $$\alpha_{\parallel} = \frac{H^{\mathrm{fid}}(z)r^{\mathrm{fid}}_{d}}{H(z)r_{d}}, \qquad \alpha_{\perp} = \frac{D_{A}(z)r^{\mathrm{fid}}_{d}}{D^{\mathrm{fid}}_{A}(z)r_{d}}$$
  where $r_d$ is the sound horizon at the baryon drag epoch, $H(z)$ is the Hubble parameter, $D_A(z)$ is the angular diameter distance, and $\mathrm{fid}$ denotes quantities evaluated in the fiducial cosmology ($\omega_b = 0.02237$, $\omega_{\mathrm{CDM}} = 0.1200$, $h = 0.6736$, $N_{\mathrm{ur}} = 2.0328$, $\omega_\nu = 0.00064420$).[^raw]
- **Isotropic and Alcock-Paczynski dilation parameters** re-expressing $(\alpha_\parallel, \alpha_\perp)$ to reduce their $\sim 40\%$ correlation:
  $$\alpha_{\mathrm{iso}} = (\alpha_\parallel\alpha_\perp^2)^{1/3}, \qquad \alpha_{\mathrm{AP}} = \alpha_\parallel/\alpha_\perp$$
  where $\alpha_{\mathrm{iso}}$ measures the spherically averaged BAO scale and $\alpha_{\mathrm{AP}}$ measures the anisotropic Alcock-Paczynski distortion.[^raw]
- **Spherically averaged BAO distance**:
  $$\frac{D_V(z)}{r_d} \equiv \frac{[zD^2_M(z) D_H(z)]^{1/3}}{r_d} = \alpha_{\mathrm{iso}} \frac{D^{\mathrm{fid}}_V(z)}{r^{\mathrm{fid}}_d}$$
  where $D_M(z)$ is the comoving angular diameter distance and $D_H(z) = c/H(z)$ is the Hubble distance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_d$ | Sound horizon at the baryon drag epoch | $\mathrm{Mpc}$ (or $h^{-1}\mathrm{Mpc}$) |
| $H(z)$ | Hubble expansion rate at redshift $z$ | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $D_A(z)$ | Angular diameter distance | $\mathrm{Mpc}$ |
| $D_M(z)$ | Comoving angular diameter distance | $\mathrm{Mpc}$ |
| $D_H(z)$ | Hubble distance, $c / H(z)$ | $\mathrm{Mpc}$ |
| $D_V(z)$ | Spherically averaged BAO distance, $[z D_M^2(z) D_H(z)]^{1/3}$ | $\mathrm{Mpc}$ |
| $\alpha_{\parallel}, \alpha_{\perp}$ | Line-of-sight and transverse BAO dilation parameters | dimensionless |
| $\alpha_{\mathrm{iso}}, \alpha_{\mathrm{AP}}$ | Isotropic and Alcock-Paczynski BAO dilation parameters | dimensionless |
| $z_{\mathrm{eff}}$ | Effective redshift of a tracer sample | dimensionless |
| $V_{\mathrm{eff}}$ | Effective survey volume of a tracer sample | $\mathrm{Gpc}^3$ |
| $P_0(k)$ | Power spectrum monopole amplitude (evaluated at $k = 0.14$) | $(h^{-1}\mathrm{Mpc})^3$ |
| $r_{\mathrm{off}}$ | Correlation coefficient between $D_M/r_d$ and $D_H/r_d$ | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DR1 spectroscopic galaxy and quasar LSS catalogs (`iron` processing run) from the Mayall Telescope at Kitt Peak.[^raw]
- [DECaLS](../entities/decals.md) — Imaging survey providing target photometry across both Galactic caps (with BASS/MzLS in the NGC at $\delta > 32.375^\circ$).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Photometric footprint region used to define a distinct QSO target selection sub-region within DECaLS.[^raw]
- [Planck Collaboration](../entities/planck.md) — Reference cosmology (`base_plikHM_TTTEEE_lowl_lowE_lensing`) adopted as the fiducial cosmology and matching the AbacusSummit simulation suite.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [BOSS / eBOSS](../entities/boss.md) — Earlier spectroscopic BAO measurements reanalyzed with the DESI pipeline for direct comparison at $z \approx 0.7$.[^raw]
- AbacusSummit simulations, EZmock covariance catalogs, analytical covariance matrices, and the DESI `fiberassign` and `cosmodesi` software pipelines.[^raw]

## Entities Mentioned
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Primary survey providing the DR1 galaxy and quasar BAO measurements.[^raw]
- [Planck Collaboration](../entities/planck.md) — Source of the fiducial $\Lambda$CDM cosmology and high-redshift CMB distance comparison.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Historical BAO discovery survey and DR16 eBOSS comparison dataset.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Preceding Stage-III spectroscopic BAO surveys compared against DESI DR1.[^raw]
- [DECaLS](../entities/decals.md) — Target-selection imaging survey for DESI.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Sub-region of QSO target selection.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Early spectroscopic survey cited for the initial BAO detection.[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard-ruler measurement of $D_M/r_d$, $D_H/r_d$, and $D_V/r_d$ with density-field reconstruction (`recsym`) and spline-based broadband marginalization.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Motivation for sub-percent expansion history measurements to test $w \ne -1$.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Tracer-specific HOD systematic error tests for LRGs and ELGs.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Comparison and validation of analytical and EZmock covariance matrices in configuration and Fourier space.[^raw]

## Limitations & Caveats
- BAO distance measurements are relative to $r_d$; obtaining absolute distances or $H_0$ requires external calibration of $r_d$ from CMB or BBN observations.[^raw]
- The $2.5\sigma$–$3\sigma$ discrepancy between DESI LRG2 ($z_{\rm eff} = 0.71$) and SDSS eBOSS LRG ($z_{\rm eff} = 0.70$) has no identified non-statistical systematic origin and requires DESI Y3/Y5 data to resolve.[^raw]
- Cosmological parameter inference combining these galaxy/quasar BAO results with DESI DR1 Lyman-$\alpha$ BAO is deferred to companion papers.[^raw]

## Key Figures
- `bao_detection_level_dr1unblinded.pdf` — BAO detection significance across the unblinded DESI DR1 galaxy and quasar samples.[^raw]
- `KP4_HubbleDiag_v2.pdf` — Hubble diagram of DESI DR1 BAO distance constraints compared with previous spectroscopic BAO measurements and the Planck prediction.[^raw]
- `MultiDcorner.pdf` — Multi-dimensional distance-scale constraints across DESI DR1 tracers relative to the fiducial Planck cosmology.[^raw]
- `Y1unblindedwhiskeraiso.pdf` — Whisker plot of unblinded isotropic BAO scale ($\alpha_{\mathrm{iso}}$) measurements across tracers.[^raw]
- `Y1unblindedwhiskeraap.pdf` — Whisker plot of unblinded anisotropic Alcock-Paczynski ($\alpha_{\mathrm{AP}}$) measurements across tracers.[^raw]
- `aAP_postrecon_v1.2_unblinded_rescaled.pdf` — Post-reconstruction unblinded $\alpha_{\mathrm{AP}}$ results.[^raw]
- `aiso_postrecon_v1.2_unblinded_rescaled.pdf` — Post-reconstruction unblinded $\alpha_{\mathrm{iso}}$ results.[^raw]
- `error_ellipse_qisoqap.pdf` — Error ellipses in the $(\alpha_{\mathrm{iso}}, \alpha_{\mathrm{AP}})$ plane.[^raw]
- `error_ellipse_qperqpar.pdf` — Error ellipses in the $(\alpha_{\perp}, \alpha_{\parallel})$ plane.[^raw]
- `fidcosmo_lrg_recsym_zmin0.8_zmax1.1_contour_v1.2.pdf` — Fiducial cosmology contour test for LRG3 ($0.8 < z < 1.1$) under `recsym` reconstruction.[^raw]
- `keypaper_qiso_scatter_ELG_LOPnotqso_0.8_1.1.pdf` — Scatter of $\alpha_{\mathrm{iso}}$ fits for ELG1 ($0.8 < z < 1.1$).[^raw]
- `keypaper_qiso_scatter_QSO_0.8_2.1.pdf` — Scatter of $\alpha_{\mathrm{iso}}$ fits for QSO ($0.8 < z < 2.1$).[^raw]
- `keypaper_qisoqap_scatter_ELG_LOPnotqso_1.1_1.6.pdf` — Scatter of $(\alpha_{\mathrm{iso}}, \alpha_{\mathrm{AP}})$ fits for ELG2 ($1.1 < z < 1.6$).[^raw]
- `keypaper_qisoqap_scatter_LRGELG_0.8_1.1.pdf` — Scatter of $(\alpha_{\mathrm{iso}}, \alpha_{\mathrm{AP}})$ fits for the combined LRG+ELG sample ($0.8 < z < 1.1$).[^raw]
- `chain_gaussian_3_special_plot.png` — Diagnostic plot of Gaussian chain posterior checks.[^raw]

[^raw]: Adame, A. G. (2025). "DESI 2024 III: baryon acoustic oscillations from galaxies and quasars." 2025JCAP...04..012A.
