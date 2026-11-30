---
type: Source
title: "DESI 2024 IV: Baryon Acoustic Oscillations from the Lyman alpha forest"
description: "Measurement of Baryon Acoustic Oscillations at z_eff = 2.33 from the Lyman-alpha forest auto-correlation and quasar cross-correlation in DESI Data Release 1."
tags: ["cosmology", "baryon-acoustic-oscillations", "lyman-alpha-forest", "desi"]
aliases: ["2025JCAP...01..124A", "2404.03001"]
bibcode: "2025JCAP...01..124A"
arxiv: "2404.03001"
doi: "10.1088/1475-7516/2025/01/124"
year: 2025
first_author: "Adame, A. G."
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...01..124A"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...01..124A"
    title: "DESI 2024 IV: Baryon Acoustic Oscillations from the Lyman alpha forest"
    author: "human:adame"
    last_modified: "2025-01-01T00:00:00Z"
---

# Adame (2025): DESI 2024 IV: Baryon Acoustic Oscillations from the Lyman alpha forest

## Summary

This paper presents the Baryon Acoustic Oscillations (BAO) measurement at effective redshift $z_{\rm eff} = 2.33$ using the first year of observations from the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) Data Release 1 (DR1), collected through June 14, 2022.[^raw] The analysis combines the three-dimensional auto-correlation of the Lyman-$\alpha$ (Ly$\alpha$) forest with its cross-correlation with tracer quasars, drawing on over $420\,000$ valid Ly$\alpha$ forest lines of sight (specifically $428\,403$ in region A and $137\,432$ in region B) and $709\,565$ tracer quasars at $z > 1.77$.[^raw] This dataset more than doubles the $210\,000$ Ly$\alpha$ forests used in the previous state-of-the-art SDSS DR16 (BOSS/eBOSS) measurement.[^raw]

To prevent confirmation bias, the entire analysis pipeline was developed and validated on blinded measurements and 150 synthetic log-normal mock realizations before unblinding.[^raw] Methodological improvements over SDSS DR16 include incorporating the cross-covariance between the Ly$\alpha$ auto-correlation and Ly$\alpha$–quasar cross-correlation, extending the Ly$\alpha$ region A rest-frame range to $1040\text{–}1205\text{ \AA}$, masking Broad Absorption Line (BAL) troughs rather than discarding entire spectra, recalibrating spectra with the C III region, and adopting an improved single-parameter model for correlated sky residuals.[^raw] With one year of DESI data alone, the statistical precision on the BAO scale already surpasses that of ten years of BOSS and eBOSS observations.[^raw]

## Key Claims & Measurements

- **DESI DR1 Sample Size:** Out of $1\,529\,530$ total quasars in the DR1 sample over $>9\,500\text{ deg}^2$ of dark-time footprint, $709\,565$ serve as tracers ($z > 1.77$), yielding $428\,403$ valid Ly$\alpha$ forests in region A ($1040\text{–}1205\text{ \AA}$), $137\,432$ in region B ($920\text{–}1020\text{ \AA}$), and $1\,111\,263$ in the C III region.[^raw]
- **Redshift Coverage:** $95\%$ of the Ly$\alpha \times$ Ly$\alpha$ auto-correlation signal arises from $1.96 < z < 2.8$, while $95\%$ of the Ly$\alpha \times$ QSO cross-correlation signal arises from $1.96 < z < 2.95$ (with tracer quasars spanning $1.77 < z < 4.16$).[^raw]
- **DESI DR1 BAO Precision:** The BAO scale parallel ($\alpha_\parallel$) and perpendicular ($\alpha_\perp$) to the line of sight are measured with precisions of $2.0\%$ and $2.4\%$, respectively.[^raw]
- **DESI DR1 Distance Ratio Constraints ($z_{\rm eff} = 2.33$):** $D_H(z_{\rm eff}=2.33)/r_d = 8.52 \pm 0.17$ and $D_M(z_{\rm eff}=2.33)/r_d = 39.71 \pm 0.95$.[^raw]
- **Combined DESI + SDSS Constraints:** Accounting for the cross-survey covariance between DESI DR1 and SDSS DR16 yields $\alpha_\parallel^{\rm DESI + SDSS} = 1.012 \pm 0.016$ and $\alpha_\perp^{\rm DESI + SDSS} = 0.990 \pm 0.019$ (correlation coefficient $\rho = -0.47$), corresponding to $D_H(z_{\rm eff})/r_d = 8.72 \pm 0.14$ and $D_M(z_{\rm eff})/r_d = 38.80 \pm 0.76$, a $20\%$ uncertainty reduction compared to DESI DR1 alone.[^raw]
- **Cross-Survey Covariance Impact:** Ignoring the cross-survey covariance between DESI DR1 and SDSS DR16 would underestimate the combined measurement covariance by $10\%$.[^raw]
- **Quasar Redshift Quality:** Updated high-redshift templates ($1.4 < z < 7.0$) in **Redrock** (`entities/redrock`, candidate) achieve statistical redshift precision better than $150\text{ km s}^{-1}$, with catastrophic failure rates of $\sim 2.5\%$ ($>3000\text{ km s}^{-1}$) and $\sim 4\%$ ($>1000\text{ km s}^{-1}$), and catalog completeness $>95\%$ and purity $>98\%$.[^raw]
- **Systematic Error Budget:** Analysis of 150 log-normal mocks yields a conservative systematic uncertainty floor of $0.5\%$, while spurious correlations from combined quasar redshift and continuum errors are limited to $0.1\sigma$ of the current statistical uncertainty.[^raw]

## Key Equations & Formalism

- **DESI DR1 BAO Distance-Ratio Constraints:**
  $$D_H(z_{\rm eff}=2.33) / r_d = 8.52 \pm 0.17, \qquad D_M(z_{\rm eff}=2.33) / r_d = 39.71 \pm 0.95$$
  where $D_H(z) = c / H(z)$ is the Hubble distance, $D_M(z)$ is the transverse comoving distance, and $r_d$ is the sound horizon at the drag epoch.[^raw]

- **Combined DESI + SDSS BAO Scale Parameters:**
  $$\alpha_\parallel^{\rm DESI + SDSS} = 1.012 \pm 0.016, \qquad \alpha_\perp^{\rm DESI + SDSS} = 0.990 \pm 0.019 \qquad (\rho = -0.47)$$
  where $\alpha_\parallel$ and $\alpha_\perp$ are the BAO dilation parameters parallel and perpendicular to the line of sight, and $\rho$ is their correlation coefficient.[^raw]

- **Combined DESI + SDSS Distance-Ratio Constraints:**
  $$D_H(z_{\rm eff}) / r_d = 8.72 \pm 0.14, \qquad D_M(z_{\rm eff}) / r_d = 38.80 \pm 0.76$$
  obtained by combining the $2 \times 2$ SDSS DR16 posterior with DESI DR1 including their approximate cross-survey covariance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm eff}$ | Effective redshift of the Ly$\alpha$ BAO measurement | dimensionless ($z_{\rm eff} = 2.33$) |
| $\alpha_\parallel$ | BAO scale parameter parallel to the line of sight | dimensionless |
| $\alpha_\perp$ | BAO scale parameter perpendicular to the line of sight | dimensionless |
| $D_H(z)$ | Hubble distance, $c / H(z)$ | $\text{Mpc}$ |
| $D_M(z)$ | Transverse comoving distance | $\text{Mpc}$ |
| $r_d$ | Sound horizon at the drag epoch | $\text{Mpc}$ |
| $\rho$ | Correlation coefficient between $\alpha_\parallel$ and $\alpha_\perp$ | dimensionless |
| $N_{\rm HI}$ | Neutral hydrogen column density for DLA identification | $\text{cm}^{-2}$ ($> 2 \times 10^{20}\text{ cm}^{-2}$) |
| $L_{\rm HCD}$ | Length scale parameter for High Column Density absorber contamination | $h^{-1}\,\text{Mpc}$ |
| $\sigma_v$ | Quasar redshift error velocity dispersion parameter | $\text{km s}^{-1}$ |
| $r_\parallel$ | Comoving separation parallel to the line of sight | $h^{-1}\,\text{Mpc}$ |

## Data, Mocks & Tools Used

- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DR1 dark-time quasar spectra ($3600\text{–}5930\text{ \AA}$ blue arm, $0.8\text{ \AA}$ bin, $R \sim 2000\text{–}3400$) collected at the Mayall 4-m telescope.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR16 Ly$\alpha$ BAO posterior used for comparison and joint DESI + SDSS combination.[^raw]
- **picca** (`entities/picca`, candidate) — Software package used for quasar continuum fitting, forest fluctuation extraction, and 3D correlation function measurement.[^raw]
- **Redrock** (`entities/redrock`, candidate) — PCA template-fitting code used for spectral classification and quasar redshift estimation with updated $1.4 < z < 7.0$ templates.[^raw]
- **QuasarNET** (`entities/quasarnet`, candidate) — Deep convolutional neural network afterburner used to improve quasar completeness.[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelization scheme used to organize full co-added DESI spectra across exposures and tiles.[^raw]
- **DESI Ly-alpha Log-normal Mocks** (`entities/desi-lya-mocks`, candidate) — Suite of 150 synthetic realizations used for blinded pipeline validation.[^raw]

## Entities Mentioned

- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Primary survey providing DR1 quasar and Ly$\alpha$ forest spectra.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Prior survey (DR9, DR11, DR16) whose Ly$\alpha$ BAO results are compared and combined with DESI DR1.
- [BOSS / eBOSS](../entities/boss.md) — Predecessor spectroscopic surveys that established Ly$\alpha$ auto- and cross-correlation BAO measurements.
- [Planck Collaboration](../entities/planck.md) — CMB observations combined with BAO to constrain extensions to $\Lambda$CDM.
- **Mayall 4-m Telescope** (`entities/mayall-4m`, candidate) — Telescope at Kitt Peak National Observatory hosting the DESI instrument.
- **picca** (`entities/picca`, candidate) — Continuum fitting and correlation measurement code.
- **Redrock** (`entities/redrock`, candidate) — Primary spectroscopic classification and redshift fitter.
- **QuasarNET** (`entities/quasarnet`, candidate) — Neural-network quasar classifier afterburner.

## Concepts Covered

- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard ruler measured at $z_{\rm eff} = 2.33$ via parallel and perpendicular dilation parameters.
- **Lyman-alpha Forest** (`concepts/lyman-alpha-forest`, candidate) — Neutral hydrogen absorption along quasar lines of sight tracing large-scale matter fluctuations.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Cross-covariance between Ly$\alpha$ auto- and cross-correlations, plus DESI–SDSS cross-survey covariance.
- **Damped Lyman-alpha Systems (DLAs)** (`concepts/damped-lyman-alpha-systems`, candidate) — High-$N_{\rm HI}$ absorbers ($> 2 \times 10^{20}\text{ cm}^{-2}$) identified via CNN/GP finders and masked or modeled as HCDs.
- **Broad Absorption Line (BAL) Quasars** (`concepts/broad-absorption-line-quasars`, candidate) — Quasars with blueshifted absorption troughs masked via AI/BI criteria rather than rejected.
- **Continuum Fitting** (`concepts/continuum-fitting`, candidate) — Extraction of Ly$\alpha$ forest flux transmission fluctuations from quasar spectra.

## Limitations & Caveats

- **Non-linear BAO Shift:** Non-linear evolution induces a small systematic shift on the BAO peak, expected to be well below the conservative $0.5\%$ systematic uncertainty floor from mocks at high redshift.[^raw]
- **Baryon–Dark Matter Relative Velocities:** While hydrodynamical simulations indicate small biases in the Ly$\alpha$ auto-correlation, equivalent studies do not yet exist for the Ly$\alpha$–quasar cross-correlation.[^raw]
- **Redshift and Continuum Error Coupling:** Combined quasar redshift and continuum errors generate spurious 3D correlations; while limited to $0.1\sigma$ for DR1 BAO, this may become significant for full-shape analyses or final 5-year DESI precision.[^raw]
- **Log-normal Mock Limitations:** Validation relies on log-normal density-field mocks that lack non-linear broadening of the BAO peak, motivating future N-body and Lagrangian Perturbation Theory mocks.[^raw]
- **No BAO Reconstruction:** Shot-noise dominance in the current quasar density precludes applying BAO reconstruction, which could degrade precision due to noisy displacement-field estimates.[^raw]
- **Approximate Joint SDSS Combination:** The DESI + SDSS combination combines posteriors with an approximate cross-survey covariance rather than performing a joint spectral co-addition and contamination model.[^raw]

## Key Figures

- `desi_sdss_footprint.png` — Spatial footprint of DESI DR1 observed quasars compared to final DESI and SDSS DR16 footprints.
- `histogram_number_of_passes.pdf` — Distribution of the number of observations for Ly$\alpha$ quasars in DESI DR1.
- `histograms_qso_lya_desi_eboss_norm.pdf` — Redshift distributions of DESI DR1 and SDSS DR16 quasars and Ly$\alpha$ pixels, alongside redshift weights for the four correlation functions.
- `iron-spectrum-z3.14-39627581225438176-main-dark.pdf` — Example DESI DR1 quasar spectrum at $z = 3.14$ illustrating rest-frame regions A and B.
- `correlation-lyalya-wedges-baseline.pdf` — Baseline Ly$\alpha$ auto-correlation function in wedges.
- `correlation-lyaqso-wedges-baseline.pdf` — Baseline Ly$\alpha$–quasar cross-correlation function in wedges.
- `bao_results.pdf` — DESI DR1 Ly$\alpha$ BAO constraints on $\alpha_\parallel$ and $\alpha_\perp$.
- `bao_results_eboss_desi.pdf` — Comparison and combination of DESI DR1 and SDSS DR16 (eBOSS) Ly$\alpha$ BAO contours.
- `bao_blinding.pdf` — Blinding validation results for the Ly$\alpha$ BAO analysis.
- `data_splits.pdf` — Consistency tests across data splits prior to unblinding.
- `mock_scatter.pdf` — Distribution of BAO fits across the 150 synthetic mock realizations.
- `hcd-model.pdf` — Modeling of High Column Density (HCD) absorber contamination.
- `nuisance_1.pdf` — Constraints on nuisance and contamination parameters in the baseline fit.
- `global_smooth_covar.png` — Smoothed global covariance matrix of the Ly$\alpha$ correlation measurements.
- `cor_eboss_desi.png` — Cross-survey correlation between DESI DR1 and SDSS DR16 measurements.

[^raw]: Adame, A. G. (2025). "DESI 2024 IV: Baryon Acoustic Oscillations from the Lyman alpha forest." 2025JCAP...01..124A.
