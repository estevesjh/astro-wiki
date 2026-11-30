---
type: Source
title: "Improved cosmological constraints from a joint analysis of the SDSS-II and SNLS supernova samples"
description: "Joint Light-curve Analysis (JLA) of SDSS-II and SNLS Type Ia supernovae with blind photometric recalibration and SALT2 modeling systematics to constrain $\\Omega_m$ and $w$."
tags: ["cosmology", "type-ia-supernovae", "dark-energy"]
aliases: ["2014A&A...568A..22B", "1401.4064"]
bibcode: "2014A&A...568A..22B"
arxiv: "1401.4064"
doi: "10.48550/arXiv.1401.4064"
year: 2014
first_author: "Betoule, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014A&A...568A..22B"
sources:
  - id: "raw"
    resource: "../../raw/2014A&A...568A..22B"
    title: "Improved cosmological constraints from a joint analysis of the SDSS-II and SNLS supernova samples"
    author: "human:betoule"
    last_modified: "2014-01-01T00:00:00Z"
---

# Betoule (2014): Improved cosmological constraints from a joint analysis of the SDSS-II and SNLS supernova samples

## Summary

This paper presents cosmological constraints from the Joint Light-curve Analysis (JLA) of spectroscopically confirmed Type Ia supernovae (SNe Ia), combining low-redshift samples ($z < 0.1$), all three seasons of the SDSS-II Supernova Survey ($0.05 < z < 0.4$), three years of the Supernova Legacy Survey (SNLS; $0.2 < z < 1$), and high-redshift *HST* SNe Ia ($0.7 < z < 1.4$).[^raw] Building on the earlier SNLS three-year compilation (Conley et al. 2011, C11), the JLA incorporates the full three-year SDSS-II spectroscopic SN Ia sample into both the training of the SALT2 light-curve model and the Hubble diagram analysis.[^raw]

To address the dominant systematic uncertainty in SN Ia cosmology—band-to-band and survey-to-survey relative flux calibration—the SDSS-II and SNLS surveys underwent a joint photometric recalibration performed blindly with respect to the cosmological parameters.[^raw] This recalibration revised the MegaCam $r$ and $i$ passband transmissions, corrected a $2\%$ non-uniformity in the SDSS monitor telescope photometric response, and added direct CFHT MegaCam cross-calibration observations of both science fields and primary *HST* CALSPEC spectrophotometric standards.[^raw] Combining the recalibrated JLA sample with CMB constraints from *Planck* and *WMAP* as well as BAO distance measurements yields constraints on $\Omega_m$ in flat $\Lambda$CDM and the dark-energy equation-of-state parameter $w$ that are consistent with a cosmological constant and resolve the $\sim 2\sigma$ tension previously noted in C11.[^raw]

## Key Claims & Measurements

- **Sample composition:** The JLA combines low-$z$ ($z < 0.08$–$0.1$) SNe Ia (including CfA3, CSP, and older Landolt-calibrated datasets), all three seasons of SDSS-II ($0.05 < z < 0.4$; selected from 500 spectroscopically confirmed SNe Ia out of 4,607 likely supernovae), 242 spectroscopically confirmed SNe Ia from the first three years of SNLS ($0.2 < z < 1$), and 14 very high-redshift SNe Ia from *HST* ($0.7 < z < 1.4$).[^raw]
- **MegaCam passband revision:** Joint calibration comparison revealed a $3\text{ nm}$ shift toward the red in the effective central wavelength of the MegaCam $T_r(\lambda)$ and $T_i(\lambda)$ transmission curves, exceeding the previously estimated $\sim 1\text{ nm}$ uncertainty.[^raw]
- **SDSS monitor telescope correction:** A $2\%$ non-uniformity in the SDSS monitor telescope photometric response was identified and corrected, improving the uniformity of the SN survey.[^raw]
- **Cross-calibration precision:** Direct MegaCam observations of SDSS-II and SNLS science fields demonstrate photometric uniformity at the $3\text{ mmag}$ level and relative calibration agreement at the $5\text{ mmag}$ level in $riz$ and $10\text{ mmag}$ in $g$.[^raw]
- **Calibration error floor:** In the most sensitive bands ($g$, $r$, $i$), calibration transfer uncertainties are smaller than the $\sim 3\text{ mmag}$ uncertainty in the *HST* CALSPEC primary flux standards, leaving the overall photometric calibration limited at the $\sim 0.5\%$ level by the primary stellar standards.[^raw]
- **Photometric reduction precision:** The SNLS differential photometry algorithm recovers supernova fluxes relative to tertiary standard stars with a systematic uncertainty of $\sim 1.5\text{ mmag}$.[^raw]
- **Cosmological consistency:** In flat $\Lambda$CDM, the JLA measurement of $\Omega_m$ agrees with *Planck* and *WMAP* CMB measurements, largely eliminating the $\sim 2\sigma$ discrepancy seen in the C11 SNLS3 analysis primarily due to the improved SNLS photometric calibration.[^raw]
- **Dark energy equation of state:** Combining the JLA sample with *Planck* CMB (and BAO distance measurements) yields a constant dark-energy equation-of-state parameter $w$ compatible with the cosmological constant ($w = -1$) with no evidence for dynamical dark energy.[^raw]
- **Hubble constant comparison:** A recalibrated direct measurement of $H_0 = 72.5 \pm 2.5\text{ km s}^{-1}\text{ Mpc}^{-1}$ (combining three distance anchors) improves agreement to $1.4\sigma$ with the indirect determination.[^raw]

*(Note: Exact LaTeX macro expansions for total sample counts, $\Omega_m$, and $w$ are not expanded in the provided text excerpt.)*[^raw]

## Key Equations & Formalism

- **Instrumental flux and photometric calibration model** (relating observed instrumental flux $\phi$ to the supernova SED and filter transmission):
  $$\phi\,10^{-0.4\,\mathrm{zp}_b} = \frac{\int_\lambda \lambda\,T_b(\lambda)\,S_{\mathrm{SN}}(\lambda)\,d\lambda}{\int_\lambda \lambda\,T_b(\lambda)\,S_{\mathrm{ref}}(\lambda)\,d\lambda}$$
  where $\phi$ is the instrumental flux of the supernova, $\mathrm{zp}_b$ is the zero-point in passband $b$, $T_b(\lambda)$ is the effective instrument-plus-atmosphere transmission in band $b$, $S_{\mathrm{SN}}(\lambda)$ is the supernova spectral energy distribution (SED) as a function of wavelength $\lambda$, and $S_{\mathrm{ref}}(\lambda)$ is the reference SED defining the magnitude system.[^raw]

*(Note: Additional equations from the middle sections of the manuscript are not present in the provided text excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cosmological redshift | dimensionless |
| $\Omega_m$ | Reduced matter density parameter | dimensionless |
| $w$ | Constant dark-energy equation-of-state parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\phi$ | Instrumental supernova flux | arbitrary instrumental units |
| $\mathrm{zp}_b$ | Photometric calibration zero-point in passband $b$ | mag |
| $T_b(\lambda)$ | Effective instrument and atmospheric transmission in passband $b$ | dimensionless |
| $S_{\mathrm{SN}}(\lambda)$ | Supernova spectral energy distribution (SED) | flux per unit wavelength |
| $S_{\mathrm{ref}}(\lambda)$ | Reference SED defining the magnitude system | flux per unit wavelength |
| $\lambda$ | Wavelength | nm / $\text{\AA}$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Three seasons of SDSS-II Supernova Survey data ($ugriz$, $300\text{ deg}^2$ on stripe 82) reduced with Scene Model Photometry (SMP).[^raw]
- **Supernova Legacy Survey (SNLS)** (`entities/snls`, candidate) — Three-year sample of 242 SNe Ia in $g_M r_M i_M z_M$ from four $1\text{ deg}^2$ fields.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Provided host-galaxy spectroscopic redshifts for SDSS-II supernova candidates.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Supplied 14 high-$z$ ($0.7 < z < 1.4$) SNe Ia (ACS/NICMOS) and STIS CALSPEC primary spectrophotometric standards.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Combined with JLA to break parameter degeneracies and constrain $w$ and flat $\Lambda$CDM $\Omega_m$.[^raw]
- [WMAP](../entities/wmap.md) — Used for CMB consistency comparisons.[^raw]
- **SALT2** (`entities/salt2`, candidate) — Light-curve model retrained with the full SDSS-II sample to derive standardized SN Ia distances.[^raw]
- **CfA3 & CSP** (`entities/cfa3`, candidate; `entities/csp`, candidate) — Low-$z$ ($z < 0.08$) SN Ia photometric samples in natural camera systems.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-II Supernova Survey and photometric calibration.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Host-galaxy redshift follow-up.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB constraints combined with SNe Ia.[^raw]
- [WMAP](../entities/wmap.md) — CMB comparison dataset.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-$z$ SN Ia sample and CALSPEC flux standards.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Spectroscopic follow-up of SDSS-II SN candidates.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — High-$z$ SN Ia survey cited in introduction.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Future SN Ia survey noted for IR sensitivity and *in situ* filter modeling.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future survey noted for SN Ia cosmology prospects and spectroscopic completeness challenges.[^raw]
- [2MASS](../entities/2mass.md) — Acknowledged data product.[^raw]
- **Supernova Legacy Survey (SNLS)** (`entities/snls`, candidate) — Primary high-$z$ SN Ia sample ($0.2 < z < 1$).[^raw]
- **SALT2** (`entities/salt2`, candidate) — SN Ia light-curve fitter.[^raw]

## Concepts Covered

- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constrained via the JLA Hubble diagram combined with CMB and BAO.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Combined with SNe Ia and CMB to break cosmological degeneracies.[^raw]
- **Photometric Calibration** (`concepts/photometric-calibration`, candidate) — Joint SDSS-II/SNLS recalibration, passband shifts, and CALSPEC anchoring.[^raw]
- **Type Ia Supernova Cosmology** (`concepts/snia-cosmology`, candidate) — Hubble diagram construction and light-curve standardization.[^raw]

## Limitations & Caveats

- **Primary standard floor:** Photometric calibration accuracy remains the dominant systematic uncertainty, limited at the $\sim 0.5\%$ level by the accuracy of primary stellar spectrophotometric standards (CALSPEC).[^raw]
- **Model-calibration-cosmology degeneracy:** Limited rest-frame wavelength overlap between low- and high-redshift SNe Ia in optical bands creates a partial degeneracy between cosmology, photometric calibration, and the SN Ia light-curve model.[^raw]
- **Environmental luminosity dependence:** Variations in average SN Ia luminosity with host-galaxy properties contribute a subdominant part of the error budget, but this conclusion is less robust because the underlying astrophysics is only partially understood.[^raw]
- **Landolt color corrections:** Older low-$z$ SN samples calibrated against Landolt (1992) standards require color corrections to the Landolt $UBVRI$ system, introducing additional photometric uncertainties.[^raw]

## Key Figures

- `f1_AA_2014_23413.png` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f2_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f10_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f11_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f12_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f13_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f14_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f15_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f16_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f17_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f18_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f19_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f20_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f21_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]
- `f22_AA_2014_23413.pdf` — Figure file from the raw paper directory (caption not present in provided excerpt).[^raw]

[^raw]: Betoule, M. (2014). "Improved cosmological constraints from a joint analysis of the SDSS-II and SNLS supernova samples." 2014A&A...568A..22B.
