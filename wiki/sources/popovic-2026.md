---
type: Source
title: "The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration"
description: "End-to-end reanalysis of the DES 5-year Type Ia supernova sample using the Dovekie photometric cross-calibration, retrained SALT3.DOV model, and exact F99 dust colour law, reducing the preference for evolving dark energy from 4.2 sigma to 3.2 sigma."
tags: ["cosmology", "type-ia-supernovae", "dark-energy"]
aliases: ["2026MNRAS.548ag632P", "2511.07517"]
bibcode: "2026MNRAS.548ag632P"
arxiv: "2511.07517"
doi: "10.48550/arXiv.2511.07517"
year: 2026
first_author: "Popovic, B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.548ag632P"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.548ag632P"
    title: "The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration"
    author: "human:popovic"
    last_modified: "2026-01-01T00:00:00Z"
---

# Popovic (2026): The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration

## Summary
This paper presents `DES-Dovekie`, a complete end-to-end reanalysis of the Dark Energy Survey 5-year Type Ia supernova sample (DES-SN5YR) motivated by updated photometric cross-calibration between DES and low-redshift surveys.[^raw] Building on the Dovekie calibration solution—which incorporates recent white dwarf observations from HST and Gaia—the authors retrain the SALT3 light-curve model (`SALT3.DOV`), fix underweighted calibration uncertainties, replace an outdated polynomial approximation to the Fitzpatrick (1999; F99) dust colour law in `SNANA` with the exact formulation, and regenerate bias-correction simulations.[^raw] The recalibrated sample comprises $\sim 1600$ photometrically classified likely Type Ia SNe from DES combined with $\sim 200$ spectroscopically confirmed low-redshift SNe ($z > 0.025$) from CfA3, CfA4, CSP, and Foundation (yielding 1684 degrees of freedom from summing BEAMS probabilities in BBC).[^raw]

In Flat $\Lambda$CDM using supernovae alone, `DES-Dovekie` yields $\Omega_{\rm m} = 0.330 \pm 0.015$, shifting $\Omega_{\rm m}$ by $-0.022$ relative to DES-SN5YR and improving consistency with CMB and BAO probes.[^raw] When combined with CMB measurements (Planck, ACT-DR6, and SPT-3G) and DESI DR2 BAO in a Flat $w_0 w_a$CDM cosmology, the analysis obtains $w_0 = -0.803 \pm 0.054$ and $w_a = -0.72 \pm 0.21$.[^raw] The significance for rejecting a cosmological constant ($w_0 = -1, w_a = 0$) drops from $4.2\sigma$ in DES-SN5YR to $3.2\sigma$ in `DES-Dovekie`, corresponding to Bayesian model preference odds of approximately 5:1 in favour of Flat $w_0 w_a$CDM—a weak preference under standard thresholds.[^raw]

## Key Claims & Measurements
- **Sample composition:** `DES-Dovekie` includes $\sim 1600$ likely SNe Ia from DES (drawn from $\sim 3600$ initial transients across ten $3\ \mathrm{deg}^2$ DECam fields) and $\sim 200$ low-$z$ SNe Ia ($z > 0.025$) from CfA3, CfA4, CSP, and Foundation, with 1684 degrees of freedom from BEAMS probabilities.[^raw]
- **SN-only Flat $\Lambda$CDM:** $\Omega_{\rm m} = 0.330 \pm 0.015$, a shift of $\Delta \Omega_{\rm m} = -0.022$ compared to DES-SN5YR.[^raw]
- **Combined SN+CMB+BAO Flat $w_0 w_a$CDM:** Combining `DES-Dovekie` with Planck, ACT-DR6, SPT-3G, and DESI DR2 BAO gives $w_0 = -0.803 \pm 0.054$ and $w_a = -0.72 \pm 0.21$, with parameter shifts $\Delta \Omega_{\rm m} = -0.006$, $\Delta w = -0.052$, and $\Delta w_a = 0.130$ relative to DES-SN5YR.[^raw]
- **Evidence for evolving dark energy:** The tension with $\Lambda$CDM ($w_0 = -1, w_a = 0$) is $3.2\sigma$ (reduced from $4.2\sigma$ for DES-SN5YR), equivalent to Bayesian model preference odds of $\sim 5:1$ in favour of Flat $w_0 w_a$CDM.[^raw]
- **Reduced parameter uncertainties:** $\sigma(\Omega_{\rm m})$ in Flat $\Lambda$CDM, Flat $w$CDM, and Flat $w_0 w_a$CDM—as well as $\sigma(w_0)$ and $\sigma(w_a)$—are $10\%$ lower in `DES-Dovekie` than in DES-SN5YR due to greater internal data consistency.[^raw]
- **Additional `DES-Dovekie` minus DES-SN5YR parameter shifts:**
  - SN-only $\Lambda$CDM: $\Delta \Omega_{\rm m} = -0.020$; SN-only Flat $w$CDM: $\Delta \Omega_{\rm m} = -0.007$, $\Delta w = -0.031$; SN-only Flat $w_0 w_a$CDM: $\Delta \Omega_{\rm m} = -0.023$, $\Delta w = -0.138$, $\Delta w_a = 1.47$.[^raw]
  - SN+CMB+BAO Flat $\Lambda$CDM: $\Delta \Omega_{\rm m} = -0.001$; SN+CMB+BAO $\Lambda$CDM: $\Delta \Omega_{\rm m} = -0.001$; SN+CMB+BAO Flat $w$CDM: $\Delta \Omega_{\rm m} = -0.004$, $\Delta w = -0.015$.[^raw]
- **Isolated impact of the F99 colour-law fix (prior to Dovekie recalibration):** Replacing the `SNANA` polynomial approximation with the exact F99 colour law shifts Flat $\Lambda$CDM to $\Omega_{\rm m} = 0.369 \pm 0.017$ ($2.8\sigma$ discrepant with Planck CMB) and Flat $w_0 w_a$CDM to $w_0 = -0.74 \pm 0.06$, $w_a = -0.80^{+0.23}_{-0.24}$, increasing the inconsistency with $\Lambda$CDM by $0.3\sigma$.[^raw]

## Key Equations & Formalism
- **Tripp distance modulus estimator:**
  $$\mu = m_B +\alpha x_1 -\beta c - M_0 - \Delta\mu_{\rm bias} - \delta_{\rm host}$$
  where $m_B = 10.635 - 2.5\log(x_0)$ is the peak apparent magnitude from SALT3 flux normalization $x_0$, $x_1$ is stretch, $c$ is colour, $\alpha$ and $\beta$ are luminosity-stretch and luminosity-colour nuisance parameters, $M_0$ is the fiducial SN Ia peak absolute magnitude, $\Delta\mu_{\rm bias}$ is the selection-bias correction, and $\delta_{\rm host}$ is the host-galaxy mass step.[^raw]
- **Host-galaxy mass step:**
  $$\delta_{\rm host} = \gamma (1+e^{(M_{\star} - S)/\tau_{M_{\star}}} )^{-1} - \gamma/2$$
  where $\gamma$ is the luminosity step amplitude between high-mass ($M_\star > 10^{10} M_\odot$) and low-mass galaxies, $S = 10^{10} M_\odot$ is the step location, and $\tau_{M_\star}$ is the transition width.[^raw]
- **4D BBC selection-bias correction:**
  $$\Delta \mu_{\rm bias} = m_B + \alpha^{\rm true} x_{1} - \beta^{\rm true} c - M_0^{\rm true} - \mu^{\rm true}$$
  averaged in 4D cells of $\{z, c, x_1, \log_{10}(M_\star)\}$ from Monte Carlo simulations using true simulated inputs and `SALT3.DOV` light-curve fits.[^raw]
- **Time-evolving dark energy equation of state ($w_0 w_a$CDM):**
  $$w(a) = w_0 + (1-a)w_a$$
  where $a = 1/(1+z)$ is the scale factor, $w_0$ is the present-day equation of state, and $w_a$ parameterizes its evolution with scale factor.[^raw]
- **Normalized expansion rate in $w_0 w_a$CDM:**
  $$H(z) = H_0 \big[ \Omega_{\rm m} (1+z)^3 +\Omega_{\rm k} (1+z)^2+ \Omega_\Lambda (1+z)^{3(1+w_0+w_a)}e^{-3w_a z/(1+z)} \big]^{1/2}$$
  where $\Omega_{\rm m}$, $\Omega_\Lambda$, and $\Omega_{\rm k}$ are the present-day matter, dark energy, and curvature density parameters ($\Omega_{\rm m} + \Omega_\Lambda = 1 - \Omega_{\rm k}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mu$ | Distance modulus | mag |
| $m_B$ | SALT3 peak apparent $B$-band magnitude ($10.635 - 2.5\log x_0$) | mag |
| $x_1$ | SALT3 light-curve stretch parameter | dimensionless |
| $c$ | SALT3 light-curve colour parameter | dimensionless |
| $\alpha, \beta$ | Luminosity-stretch and luminosity-colour standardization slopes | dimensionless |
| $\Delta\mu_{\rm bias}$ | BBC 4D selection and dust bias correction | mag |
| $\delta_{\rm host}$ | Host-galaxy stellar mass step correction | mag |
| $M_\star$ | Host-galaxy stellar mass | $M_\odot$ |
| $\Omega_{\rm m}, \Omega_\Lambda, \Omega_{\rm k}$ | Matter, dark energy, and curvature density parameters today | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters in $w(a) = w_0 + (1-a)w_a$ | dimensionless |
| $R_V$ | Dust total-to-selective extinction ratio in the F99 colour law | dimensionless |
| $\mathcal{C}_{\rm syst}$ | Systematic covariance matrix of distance modulus residuals | $\mathrm{mag}^2$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) & [Dark Energy Camera (DECam)](../entities/decam.md) — 5-year SN Ia photometric sample ($\sim 1600$ likely SNe Ia across ten $3\ \mathrm{deg}^2$ fields in $griz$) with Scene Modelling Photometry (SMP).[^raw]
- **OzDES** (`entities/ozdes`, candidate) — spectroscopic host-galaxy redshift follow-up on the AAOmega spectrograph.[^raw]
- **CfA3 / CfA4** (`entities/cfa`, candidate), **CSP** (`entities/csp`, candidate), & **Foundation** (`entities/foundation`, candidate) — spectroscopically confirmed low-redshift SN Ia anchor ($z > 0.025$, $\sim 200$ SNe).[^raw]
- [Pan-STARRS (PS1)](../entities/pan-starrs.md), [GALEX](../entities/galex.md), & [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — host-galaxy broadband photometry for low-$z$ stellar masses and $u-r$ colours.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) & [Gaia](../entities/gaia.md) — white dwarf observations underpinning the Dovekie cross-calibration.[^raw]
- [Planck](../entities/planck.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md), [SPT-3G](../entities/spt-3g.md), & [DESI](../entities/desi.md) — external CMB (Planck, ACT-DR6, SPT-3G) and BAO (DESI DR2) constraints combined with `DES-Dovekie`.[^raw]
- **SALT3 / SALT3.DOV** (`entities/salt3`, candidate) — light-curve SED model retrained with Dovekie calibration.[^raw]
- **SNANA** (`entities/snana`, candidate), **PIPPIN** (`entities/pippin`, candidate), **SuperNNova (SNN)** (`entities/supernnova`, candidate), **SCONE** (`entities/scone`, candidate), **SNIRF** (`entities/snirf`, candidate), & [Nautilus](../entities/nautilus.md) — simulation, BBC bias-correction pipeline, photometric SN classification, and posterior sampling.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — primary high-$z$ SN Ia survey (`DES-SN5YR` / `DES-Dovekie`).
- [Dark Energy Camera (DECam)](../entities/decam.md) — imaging instrument for the DES-SN program.
- [Planck](../entities/planck.md) — CMB primary dataset used in joint cosmological fits.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT-DR6 CMB data included in joint fits.
- [SPT-3G](../entities/spt-3g.md) — SPT-3G CMB data included in joint fits.
- [DESI](../entities/desi.md) — DESI DR2 spectroscopic BAO measurements used in joint fits.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — prior BAO reference (`BOSS`/`eBOSS`) and $u$-band host photometry.
- [BOSS](../entities/boss.md) — earlier SDSS BAO/RSD reference.
- [Hubble Space Telescope (HST)](../entities/hst.md) — white dwarf spectrophotometric standards for Dovekie calibration.
- [Gaia](../entities/gaia.md) — white dwarf/stellar calibration data in Dovekie.
- [Pan-STARRS (PS1)](../entities/pan-starrs.md) — low-$z$ host-galaxy photometry.

## Concepts Covered
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — testing $w_0 w_a$CDM vs. $\Lambda$CDM and $(w_p, w_a)$ parameterization.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — complementary distance-redshift probe (DESI DR2, DES BAO, SDSS).
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — referenced in contrast to DESI spectroscopic redshifts for DES BAO.
- **Type Ia Supernova Standardisation** (`concepts/snia-standardisation`, candidate) — Tripp estimator, SALT3 light-curve fitting, and F99 dust colour law.
- **Selection Bias Corrections (BBC)** (`concepts/selection-bias-corrections`, candidate) — 4D BEAMS with Bias Correction ($\Delta\mu_{\rm bias}$) and non-Ia contamination weighting.
- **Host Galaxy Mass Step** (`concepts/host-galaxy-mass-step`, candidate) — sigmoid $\delta_{\rm host}$ correction at $M_\star = 10^{10} M_\odot$.
- **Photometric Classification** (`concepts/photometric-classification`, candidate) — SuperNNova, SCONE, and SNIRF probability assignment.
- [Covariance Estimation](../concepts/covariance-estimation.md) — systematic covariance matrix $\mathcal{C}_{\rm syst}$ construction.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Nautilus posterior sampling and Bayesian model preference odds.

## Limitations & Caveats
- **Legacy photometry:** Published photometry for the low-redshift external samples (CfA3, CfA4, CSP, Foundation) was not re-measured, though their calibration was updated via Dovekie.[^raw]
- **Calibration sensitivity:** Evolving dark energy constraints rely on relative photometric calibration across the full redshift range to within $\sim 0.01\ \mathrm{mag}$; shifting from Fragilistic to Dovekie reduces $\Lambda$CDM rejection significance by $1.0\sigma$ (from $4.2\sigma$ to $3.2\sigma$).[^raw]
- **Dust colour-law approximation in prior analyses:** The `SNANA` polynomial approximation to the F99 colour law introduced non-negligible differences at low $R_V$ ($1.4 < R_V \leq 4$ used in dust-model simulations), requiring regeneration of bias-correction simulations.[^raw]
- **Suboptimal $w_0$–$w_a$ parameterization:** The $(w_0, w_a)$ basis exhibits strong parameter correlation compared to the decorrelated pivot parameterization $(w_p, w_a)$.[^raw]
- **Hostless transients:** SNe Ia with $d_{\rm DLR} > 4$ or without an acquired host-galaxy spectroscopic redshift are excluded from the cosmology sample.[^raw]

## Key Figures
- `F99_diff.pdf` — magnitude difference between the former `SNANA` F99 polynomial approximation and the exact F99 colour law as a function of wavelength for $R_V = 1$ to $R_V = 6$.[^raw]
- `F99_DES5YR_lcdm.pdf` — $\Omega_{\rm m}$ posteriors in Flat $\Lambda$CDM comparing original DES-SN5YR with the F99 colour-law fix prior to Dovekie recalibration.[^raw]
- `F99_SN+BA0+CMB_w0wa.pdf` — $\Omega_{\rm m}$, $w_0$, and $w_a$ posteriors for combined SN+BAO+CMB comparing DES-SN5YR and the F99 colour-law fix prior to recalibration.[^raw]
- `DES-compare.pdf` — $\Omega_{\rm m}$ posteriors in Flat $\Lambda$CDM comparing DES-SN5YR and `DES-Dovekie`.[^raw]
- Additional figures present in the raw directory (from sections omitted in the provided excerpt): `DELTAMU.pdf`, `DOV_SN+BA0+CMB_w0wa.pdf`, `Dovekie_ocdm_Ode.jpg`, `ERR_BUDGET.pdf`, `Evidence.pdf`, `GYR_1.pdf`, `GYR_2.pdf`, `GYR_HD.pdf`, `HOST.pdf`, `LCDM-component.pdf`, `OM_ERR_BUDGET.pdf`.[^raw]

[^raw]: Popovic, B. (2026). "The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration." 2026MNRAS.548ag632P.
