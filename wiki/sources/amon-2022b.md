---
type: Source
title: "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to data calibration"
description: "DES Year 3 cosmic shear analysis over ~5000 deg^2 and >100 million galaxies, constraining S_8 to 2-3% precision while demonstrating robustness to photometric redshift and blending calibration."
tags: ["weak-lensing", "cosmic-shear", "des-y3"]
aliases: ["2022PhRvD.105b3514A", "2105.13543"]
bibcode: "2022PhRvD.105b3514A"
arxiv: "2105.13543"
doi: "10.48550/arXiv.2105.13543"
year: 2022
first_author: "Amon, A."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.105b3514A"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.105b3514A"
    title: "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to data calibration"
    author: "human:amon"
    last_modified: "2022-01-01T00:00:00Z"
---

# Amon (2022): Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to data calibration

## Summary
This paper presents the cosmic shear cosmological analysis of the Dark Energy Survey Year 3 ([DES Y3](../entities/des-y3.md)) data set, covering $\sim 5000\text{ deg}^2$ of the southern sky and over 100 million galaxy shapes—more than tripling the survey area and galaxy count of previous weak-lensing analyses.[^raw] Achieving a cosmic shear signal-to-noise of 40, the analysis constrains $\Lambda$CDM cosmological parameters (with varying neutrino mass) to a 3% fractional uncertainty on $S_8$ in the *Fiducial* setup and a 2% uncertainty in a *$\Lambda$CDM-Optimized* setup that retains more small-scale information.[^raw]

A central focus of this work is validating the robustness of the cosmological inference to data calibration choices made while blind, including photometric redshift calibration across three independent methods and the first cosmic shear calibration of redshift-dependent galaxy blending using multi-band image simulations.[^raw] While observational systematics are calibrated to sufficient precision that they do not limit the measurement, theoretical modeling uncertainties—specifically small-scale baryonic effects and intrinsic alignments—remain the dominant limiting systematics, reducing the Y3 cosmic shear constraining power by roughly two-thirds.[^raw]

## Key Claims & Measurements
- **Survey footprint and sample size:** DES Y3 spans $\sim 5000\text{ deg}^2$ and contains over 100 million galaxy shapes, achieving a cosmic shear signal-to-noise of 40.[^raw]
- **Fiducial $\Lambda$CDM constraint:** Varying neutrino mass, the *Fiducial* analysis yields $S_8 = 0.759_{-0.023}^{+0.025}$ (best-fit $0.755$) at 68% confidence limits (3% fractional uncertainty), with an acceptable goodness-of-fit $p$-value of $0.223$.[^raw]
- **$\Lambda$CDM-Optimized constraint:** Including additional small-scale angular information that passes robustness criteria against baryonic effects yields $S_8 = 0.772^{+0.018}_{-0.017}$ (2% precision), consistent with the *Fiducial* result and $\sim 1.5\times$ more constraining.[^raw]
- **$w$CDM constraint:** In $w$CDM, the cosmic shear constraint on the dark energy equation-of-state parameter $w$ is prior-dominated.[^raw]
- **Consistency with *Planck* 2018 CMB:** Across the full parameter space, DES Y3 cosmic shear is statistically consistent with *Planck* 2018 (`TT + TE + EE + lowE`, $S_8 = 0.827^{+0.019}_{-0.017}$, $\Omega_{\rm m} = 0.327^{+0.008}_{-0.017}$) at $2.3\sigma$ ($p = 0.02$) for the *Fiducial* case and $2.1\sigma$ ($p = 0.05$) for *$\Lambda$CDM-Optimized*, continuing the trend of weak-lensing surveys favoring a lower $S_8$ than CMB measurements.[^raw]
- **Comparison with external weak-lensing surveys:** Posteriors in the $S_8$–$\Omega_{\rm m}$ plane qualitatively agree with DES Y1 ($S_8 = 0.780^{+0.027}_{-0.021}$), KiDS-1000 ($S_8 = 0.759^{+0.024}_{-0.021}$), and HSC Y1 ($C_\ell$: $S_8 = 0.780^{+0.030}_{-0.033}$; $\xi_\pm$: $S_8 = 0.804^{+0.032}_{-0.029}$).[^raw]
- **Photometric redshift robustness:** Variant analyses using extreme redshift-sample variations, three independent redshift calibration methods, or localized fluctuations in the high-redshift tail remain consistent at the $\sim 0.5\sigma$ level.[^raw]
- **Blending calibration impact:** Modeling and calibrating redshift-dependent blending via multi-band image simulations shifts $S_8$ higher by $0.5\sigma$, and cosmology is insensitive to an additional unaccounted-for shear uncertainty.[^raw]
- **Internal consistency and B-modes:** Posterior Predictive Distribution (PPD) tests pass all $p$-value thresholds, with $S_8$ consistent to $\sim 1\sigma$ across small ($0.770^{+0.021}_{-0.021}$) vs. large ($0.737^{+0.027}_{-0.031}$) angular scales, low vs. high redshift, and $\xi_+$ ($0.779^{+0.022}_{-0.020}$) vs. $\xi_\pm$; PSF contamination is subdominant and tomographic B-modes are consistent with zero.[^raw]
- **Theoretical modeling robustness (companion paper):** Cosmological parameters are robust within $1\sigma$ to alternative intrinsic alignment models (including NLA vs. tidal alignment and tidal torquing) and within $\sim 0.5\sigma$ to residual baryonic effects, while small-scale baryonic effects and intrinsic alignments together cost roughly two-thirds of the Y3 cosmic shear constraining power.[^raw]

## Key Equations & Formalism
- The provided excerpt (`\section{Conclusions}` and the end of the summary comparison table) does not include the full derivation equations from the body of the paper; only the summary observables and cosmological parameters ($S_8$, $\Omega_{\rm m}$, $w$, $\xi_+$, $\xi_\pm$, $C_\ell$) are present in the provided text.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Weak-lensing amplitude parameter | dimensionless |
| $\Omega_{\rm m}$ | Total cosmic matter density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\xi_+$ | Cosmic shear two-point correlation function (plus component) | dimensionless |
| $\xi_\pm$ | Cosmic shear two-point correlation functions | dimensionless |
| $C_\ell$ | Cosmic shear angular power spectrum | dimensionless |
| $p$ | Goodness-of-fit / internal consistency probability ($p$-value) | dimensionless |

## Data, Mocks & Tools Used
- [DES Y3](../entities/des-y3.md) — Primary weak-lensing shape catalog ($\sim 5000\text{ deg}^2$, $>100$ million galaxy shapes).[^raw]
- [DES Y1](../entities/des-y1.md) — Earlier DES cosmic shear analysis used for area, galaxy count, and $S_8$ comparison.[^raw]
- [KiDS](../entities/kids.md) — External weak-lensing survey (KiDS-1000) compared in the $S_8$–$\Omega_{\rm m}$ plane.[^raw]
- [HSC](../entities/hsc.md) — External weak-lensing survey (HSC Y1 $C_\ell$ and $\xi_\pm$) compared in the $S_8$–$\Omega_{\rm m}$ plane.[^raw]
- [Planck](../entities/planck.md) — *Planck* 2018 CMB measurements (`TT + TE + EE + lowE`) used for cosmological consistency tests.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Collaboration conducting the Year 3 cosmic shear analysis.[^raw]
- [DES Y3](../entities/des-y3.md) — Primary survey dataset analyzed in this work.[^raw]
- [DES Y1](../entities/des-y1.md) — Previous DES data release compared in the summary table and conclusions.[^raw]
- [DES Y6](../entities/des-y6.md) — Future DES release noted for roughly twice the effective integrated exposure time per galaxy.[^raw]
- [KiDS](../entities/kids.md) — Complementary weak-lensing survey (KiDS-1000) compared and proposed for joint analyses.[^raw]
- [HSC](../entities/hsc.md) — Complementary weak-lensing survey (HSC Y1) compared and proposed for joint analyses.[^raw]
- [Planck](../entities/planck.md) — CMB experiment providing the reference *Planck* 2018 $\Lambda$CDM constraints.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation imaging survey noted as benefiting from DES Y3 calibration methodology.[^raw]
- [Euclid](../entities/euclid.md) — Next-generation space lensing mission noted in the outlook.[^raw]
- [Roman Space Telescope](../entities/roman.md) — Next-generation space lensing mission noted in the outlook.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe measured via $\xi_\pm$ and analyzed in $\Lambda$CDM and $w$CDM.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Assessed by comparing DES Y3 $S_8$ constraints against *Planck* 2018 ($2.1\sigma$–$2.3\sigma$) and other lensing surveys.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibrated with three independent methods and tested against extreme sample and high-redshift tail variations.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modeled with tidal alignment and tidal torquing (and tested against NLA), identified as a major theoretical systematic limiting $S_8$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Mitigated via conservative angular scale cuts informed by hydrodynamical simulations, costing significant small-scale constraining power.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF contamination is shown to be subdominant in the DES Y3 cosmic shear measurements.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Explored in $w$CDM, where the cosmic shear constraint on $w$ is prior-dominated.[^raw]

## Limitations & Caveats
- The cosmic shear constraint on the dark energy equation of state $w$ in $w$CDM is prior-dominated.[^raw]
- $S_8$ precision is significantly limited by theoretical modeling uncertainties in small-scale baryonic effects and intrinsic alignments, which together remove about two-thirds of the Y3 cosmic shear constraining power.[^raw]
- Future deeper lensing surveys will face more severe galaxy blending and redshift calibration challenges for fainter galaxy populations than those in DES Y3.[^raw]

## Key Figures
- `DESY3neff.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `DVtomo2.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `DVtomosim_frac.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `DVtomosim_redshift.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `IC_bin_full_ML.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `IC_bin_paper_ML.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `IC_binconsistency_full.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `IC_scale_paper_ML.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `IC_stat_paper_ML.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `MLagg_muncertainty_paper.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `MLagg_zerr_paper.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `MLopt_zmethod_paper.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `MLzmethod_paper.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `MLzsampleaggpaper.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]
- `Map.pdf` — Extracted figure in raw directory (caption in truncated middle sections).[^raw]

[^raw]: Amon, A. (2022). "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to data calibration." 2022PhRvD.105b3514A.
