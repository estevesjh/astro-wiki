---
type: Source
title: "Dark Energy Survey: Implications for cosmological expansion models from the final DES baryon acoustic oscillation and supernova data"
description: "Cosmological constraints on expansion models from the final DES Y6 BAO and SN Ia datasets combined with Planck CMB, BBN, age-of-the-Universe, and DESI 2024 BAO data, finding a 3.2σ preference for evolving dark energy (w0waCDM) over ΛCDM."
tags: ["cosmology", "baryon-acoustic-oscillations", "dark-energy", "supernovae", "des-y6"]
aliases: ["2026PhRvD.113f3530A", "2503.06712"]
bibcode: "2026PhRvD.113f3530A"
arxiv: "2503.06712"
doi: "10.1103/z2q4-qcdq"
year: 2026
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026PhRvD.113f3530A"
sources:
  - id: "raw"
    resource: "../../raw/2026PhRvD.113f3530A"
    title: "Dark Energy Survey: Implications for cosmological expansion models from the final DES baryon acoustic oscillation and supernova data"
    author: "human:abbott"
    last_modified: "2026-01-01T00:00:00Z"
---

# Abbott (2026): Dark Energy Survey: Implications for cosmological expansion models from the final DES baryon acoustic oscillation and supernova data

## Summary
This paper explores the cosmological implications of the final [Dark Energy Survey (DES)](../entities/des.md) expansion-history probes—Type Ia Supernovae (SNe) and [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) from [DES Year 6](../entities/des-y6.md)—combined with external Cosmic Microwave Background (CMB) data from [Planck Collaboration / CMB](../entities/planck.md), Big Bang Nucleosynthesis (BBN), and age-of-the-Universe priors.[^raw] In flat $\Lambda$CDM, the DES BAO measurement lies $\sim 2\sigma$ from *Planck* $\Lambda$CDM predictions and pulls toward lower $\Omega_m$, whereas DES SNe prefer higher $\Omega_m$ than *Planck*; these mild inter-dataset tensions persist when extending the model to spatial curvature ($k\Lambda$CDM) or a constant dark energy equation of state ($w$CDM), where BAO favors $w < -1$ and SNe favor $w > -1$.[^raw]

Opening the parameter space to a time-varying dark energy equation of state $w(a) = w_0 + (1 - a)w_a$ ($w_0 w_a$CDM) improves mutual compatibility across all datasets, yielding concordance in the $[w_0 > -1, w_a < 0]$ quadrant.[^raw] Combining DES BAO, DES SNe, and *Planck* CMB yields a $3.2\sigma$ deviation from $\Lambda$CDM, while combining all background probes (including the CMB angular acoustic scale $\theta_*$) yields a $2.8\sigma$ deviation, providing tentative evidence for evolving dark energy (or unmodeled systematics) under minimal neutrino mass.[^raw] The paper also compares and combines DES results with [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) 2024 BAO data and validates an alternative 5-bin tomographic DES BAO likelihood ($0.7 < z_{\rm ph} < 1.2$) on 1952 COLA mocks, confirming that bin-to-bin variations are consistent with statistical fluctuations.[^raw]

## Key Claims & Measurements
- **Survey parameters:** DES observed nearly $5{,}000\text{ deg}^2$ of the southern sky over six years (2013–2019) in five filters ($grizY$) to a depth of $i = 23.8$.[^raw]
- **DES BAO vs. *Planck* in $\Lambda$CDM:** The final DES BAO measurement is $\sim 2\sigma$ away from *Planck* $\Lambda$CDM predictions, favoring lower $\Omega_m$ than *Planck*, opposite to DES SNe which favor higher $\Omega_m$.[^raw]
- **$k\Lambda$CDM (BAO+SN+CMB):** Combining DES BAO, DES SNe, and *Planck* CMB yields $\Omega_k = -5.5^{+4.6}_{-4.2} \times 10^{-3}$.[^raw]
- **$w$CDM (BAO+SN+CMB):** Combining DES BAO, DES SNe, and *Planck* CMB yields $w = -0.948^{+0.028}_{-0.027}$, with BAO pulling toward $w < -1$ and SNe pulling toward $w > -1$.[^raw]
- **$w_0 w_a$CDM (DES BAO+SN+*Planck* CMB):** Finds a $3.2\sigma$ deviation from $\Lambda$CDM with $w_0 = -0.673^{+0.098}_{-0.097}$, $w_a = -1.37^{+0.51}_{-0.50}$, $H_0 = 67.81^{+0.96}_{-0.86}\text{ km s}^{-1}\text{ Mpc}^{-1}$, and $\Omega_m = 0.3109^{+0.0086}_{-0.0099}$.[^raw]
- **$w_0 w_a$CDM (all background probes including $\theta_*$):** Retains a $2.8\sigma$ deviation from $\Lambda$CDM in the $w_0$–$w_a$ plane.[^raw]
- **Comparison and combination with DESI 2024 BAO ($w_0 w_a$CDM):** Parameter-shift deviations from $\Lambda$CDM are $1.3\sigma$ for `DESI2024BAO` alone, $2.8\sigma$ for `CMB + DESI2024BAO`, $3.6\sigma$ for `SN + CMB + DESI2024BAO` ($4.0\sigma$ via $\Delta \chi^2 = 18.9$ likelihood-ratio method), and $4.2\sigma$ for `BAO + SN + CMB + DESI2024BAO` ($4.0\sigma$ via $\Delta \chi^2 = 18.9$), neglecting small expected correlations from footprint/redshift overlap.[^raw]
- **Combined vs. tomographic DES BAO ($D_M / r_d$):** The full-sample DES Y6 BAO measurement ($0.6 < z_{\rm ph} < 1.2$, $z_{\rm eff} = 0.851$) gives $\alpha = 0.9571 \pm 0.0196$ (stat) and $D_M / r_d = 19.51 \pm 0.41$; individual $\Delta z_{\rm ph} = 0.1$ angular correlation function (ACF) bins yield detections in 5 bins ($0.7 < z_{\rm ph} < 1.2$) with $D_M / r_d = 17.18 \pm 0.75$ ($z_{\rm eff} = 0.752$), $19.66 \pm 0.88$ ($z_{\rm eff} = 0.850$), $22.05 \pm 1.23$ ($z_{\rm eff} = 0.947$), $22.57 \pm 1.31$ ($z_{\rm eff} = 1.043$), and $26.62 \pm 1.96$ ($z_{\rm eff} = 1.142$), while $0.6 < z_{\rm ph} < 0.7$ has no detection.[^raw]
- **5-bin vs. 1-bin BAO likelihood:** Swapping the standard 1-bin BAO likelihood for the 5-bin correlated ACF likelihood in BAO+CMB produces negligible shifts in $\Lambda$CDM, $k\Lambda$CDM, $w$CDM, and $w_0 w_a$CDM, confirming bin-to-bin $\alpha$ differences are consistent with statistical fluctuations in the 1952 COLA mocks.[^raw]

## Key Equations & Formalism
- **Time-varying dark energy equation of state ($w_0 w_a$CDM):**
  $$w(a) = w_0 + (1 - a) w_a$$
  where $a$ is the cosmic scale factor, $w_0$ is the present-day equation of state, and $w_a$ parameterizes its evolution with scale factor.[^raw]
- **Tomographic BAO covariance matrix:**
  $$C_{i,j} = \sigma_i \sigma_j \rho_{ij}$$
  where $\sigma_i$ is the total error (quadrature sum of statistical, redshift-calibration systematic $\sigma_{z,{\rm sys}}$, and modeling systematic $\sigma_{\rm mod,sys}$ uncertainties) in redshift bin $i$, and $\rho_{ij}$ is the Pearson correlation coefficient between bins $i$ and $j$ estimated from 1952 mock catalogs.[^raw]
- **Tomographic BAO Gaussian likelihood:**
  $$\log \mathcal{L} \propto (D_i(\mathbf{p}) - \bar{D}_i) C_{i,j}^{-1} (D_j(\mathbf{p}) - \bar{D}_j)$$
  where $D_i(\mathbf{p})$ is the model prediction for $D_M(z_{{\rm eff},i})/r_d$ given cosmological parameters $\mathbf{p}$, and $\bar{D}_i$ is the measured value in bin $i$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $w_0$ | Present-day dark energy equation of state parameter | dimensionless |
| $w_a$ | Dark energy equation of state evolution parameter | dimensionless |
| $a$ | Cosmic scale factor | dimensionless ($a_0 = 1$) |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\Omega_k$ | Spatial curvature density parameter | dimensionless |
| $H_0$ | Hubble constant | $\text{km s}^{-1}\text{ Mpc}^{-1}$ |
| $\theta_*$ | CMB angular acoustic scale | rad |
| $\alpha$ | BAO dilation/shift parameter relative to fiducial template | dimensionless |
| $D_M(z) / r_d$ | Comoving angular diameter distance in units of sound horizon | dimensionless |
| $z_{\rm ph}, z_{\rm eff}$ | Photometric redshift and effective bin redshift | dimensionless |
| $C_{i,j}, \rho_{ij}$ | BAO bin covariance matrix and Pearson correlation coefficient | dimensionless |
| $\sigma_{z,{\rm sys}}, \sigma_{\rm mod,sys}$ | Redshift calibration and BAO modeling systematic errors | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 6](../entities/des-y6.md) — Final DES BAO ($0.6 < z_{\rm ph} < 1.2$) and Type Ia Supernova datasets.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — External *Planck* 2018 CMB likelihoods and acoustic scale $\theta_*$.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DESI 2024 BAO distance-ladder measurements compared and combined with DES BAO in the appendix.[^raw]
- **COLA mocks** (`entities/cola`, candidate) — 1952 mock catalogs used to validate the individual tomographic bin ACF BAO estimator and compute the bin-to-bin correlation matrix $\rho_{ij}$.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary survey providing the final BAO and SN Ia datasets.
- [DES Year 6](../entities/des-y6.md) — Final 6-year DES BAO measurement ($0.6 < z_{\rm ph} < 1.2$).
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB constraints and $\Lambda$CDM baseline predictions.
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — External 2024 BAO dataset used for cross-checks and joint $w_0 w_a$CDM fits.

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Angular correlation function (ACF), angular power spectrum (APS), and projected correlation function (PCF) BAO distance measurements $D_M(z)/r_d$.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constraints on constant $w$ ($w$CDM) and evolving $w(a) = w_0 + (1 - a)w_a$ ($w_0 w_a$CDM).
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Tomographic binning in $\Delta z_{\rm ph} = 0.1$ intervals and redshift-calibration systematic errors $\sigma_{z,{\rm sys}}$.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Mock-based estimation of the 5-bin BAO correlation matrix $\rho_{ij}$ and Gaussian likelihood construction.

## Limitations & Caveats
- Mild inter-dataset tensions in $\Lambda$CDM between DES BAO, DES SNe, and *Planck* CMB are not resolved by adding spatial curvature ($k\Lambda$CDM) or a constant $w$ ($w$CDM).[^raw]
- The $3.2\sigma$ preference for $w_0 w_a$CDM assumes a minimal neutrino mass and could alternatively reflect an unknown systematic error.[^raw]
- The joint `BAO + SN + CMB + DESI2024BAO` deviation ($4.2\sigma$) neglects small expected correlations from partial sky-area and redshift overlap between DES BAO and DESI BAO.[^raw]
- For individual tomographic BAO bins ($\Delta z_{\rm ph} = 0.1$), APS and PCF were found to be less robust than ACF, and the lowest-redshift bin ($0.6 < z_{\rm ph} < 0.7$) did not yield a BAO detection.[^raw]

## Key Figures
- `chain_w0wacdm_w0wa_desi.pdf` — 1$\sigma$ and 2$\sigma$ 2D posterior contours in the $w_0$–$w_a$ plane comparing combinations of DES BAO, DESI 2024 BAO, SNe, and CMB.[^raw]
- `corr_individualbins.pdf` — Pearson correlation matrix $\rho_{ij}$ of $\alpha_i$ across the 5 DES BAO redshift bins with individual detections ($0.7 < z_{\rm ph} < 1.2$).[^raw]
- `chain_lcdm_5bins.pdf`, `chain_klcdm_5bins.pdf`, `chain_wcdm_5bins.pdf`, `chain_w0wacdm_5bins.pdf` — Comparison of CMB + standard 1-bin DES BAO constraints versus CMB + 5-bin tomographic DES BAO constraints in $\Lambda$CDM, $k\Lambda$CDM, $w$CDM, and $w_0 w_a$CDM.[^raw]
- `H0_all.pdf`, `chain_klcdm_OmOl.pdf`, `chain_lcdm.pdf`, `chain_lcdm_OmH0.pdf`, `chain_nulcdm_Ommnu.pdf`, `chain_w0wacdm_w0wa_1.pdf`, `chain_w0wacdm_w0wa_2.pdf`, `chain_wcdm_H0w.pdf`, `chain_wcdm_Omw.pdf` — Additional posterior contour figures in the raw source bundle (details appear in truncated main-text sections).[^raw]

[^raw]: Abbott, T. M. C. (2026). "Dark Energy Survey: Implications for cosmological expansion models from the final DES baryon acoustic oscillation and supernova data." 2026PhRvD.113f3530A.
