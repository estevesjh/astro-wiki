---
type: Source
title: "The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters"
description: "Measurements of the ACT DR6 CMB temperature and polarization power spectra over 10,000 deg² and joint ΛCDM parameter constraints with Planck, WMAP, CMB lensing, and DESI BAO."
tags: ["cosmology", "cmb-power-spectra", "lcdm"]
aliases: ["2025JCAP...11..062L", "2503.14452"]
bibcode: "2025JCAP...11..062L"
arxiv: "2503.14452"
doi: "10.1088/1475-7516/2025/11/062"
year: 2025
first_author: "Louis, Thibaut"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...11..062L"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...11..062L"
    title: "The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters"
    author: "human:louis"
    last_modified: "2025-01-01T00:00:00Z"
---

# Louis (2025): The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters

## Summary
This paper presents cosmic microwave background (CMB) anisotropy power spectra in temperature and polarization (`TT`, `TE`, and `EE`) measured from five years of Atacama Cosmology Telescope (ACT) Data Release 6 (DR6) observations.[^raw] The DR6 maps cover 19,000 deg$^2$ of sky across frequency bands centered at 98, 150, and 220 GHz (`f090`, `f150`, and `f220`), achieving white noise levels three times lower than [Planck](../entities/planck.md) in polarization.[^raw] Estimated over 10,000 deg$^2$ down to arcminute angular scales, the ACT angular power spectra are well fit by the sum of a standard $\Lambda$CDM CMB model and astrophysical foregrounds.[^raw]

Combining ACT DR6 with larger-scale [Planck](../entities/planck.md) data forms the joint P-ACT dataset, which places tight constraints on the composition, expansion rate, and initial conditions of the universe.[^raw] Consistent results and comparable constraining power are obtained from [Planck](../entities/planck.md) alone, from ACT combined with [WMAP](../entities/wmap.md), and from either temperature or polarization subsets within P-ACT.[^raw] When P-ACT is further combined with CMB lensing from ACT and [Planck](../entities/planck.md) and baryon acoustic oscillation (BAO) measurements from [DESI](../entities/desi.md), the data remain consistent with spatial flatness, show no evidence for excess lensing in the power spectrum, and detect Sunyaev-Zel'dovich (SZ) anisotropy with a preference for suppressed small-scale power relative to the baseline SZ template.[^raw]

## Key Claims & Measurements
- **Sky coverage and noise:** ACT DR6 maps span 19,000 deg$^2$ at 98, 150, and 220 GHz with polarization white noise three times lower than [Planck](../entities/planck.md); power spectra are estimated over 10,000 deg$^2$ to arcminute scales.[^raw]
- **P-ACT + CMB lensing + DESI DR1 $\Lambda$CDM parameters:** $\Omega_b h^2 = 0.0226 \pm 0.0001$, $\Omega_c h^2 = 0.118 \pm 0.001$, $H_0 = 68.22 \pm 0.36\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $n_s = 0.974 \pm 0.003$, and $\sigma_8 = 0.813 \pm 0.005$.[^raw]
- **P-ACT + CMB lensing + DESI DR2:** Tightens the Hubble constant constraint to $H_0 = 68.43 \pm 0.27\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, with $\Lambda$CDM parameters agreeing between P-ACT and [DESI](../entities/desi.md) DR2 at the $1.6\sigma$ level.[^raw]
- **Lensing excess and curvature:** No evidence is found for excess lensing in the CMB power spectrum, nor for any departure from spatial flatness.[^raw]
- **Sunyaev-Zel'dovich (SZ) tilt:** SZ anisotropy is detected at high significance, with evidence for a negative tilt $\alpha_{\rm SZ}$ indicating suppressed small-scale power relative to the baseline SZ template, consistent with hydrodynamical simulations incorporating feedback such as [BAHAMAS](../entities/bahamas.md).[^raw]
- **Polarized radio sources:** After masking sources brighter than 15 mJy at 150 GHz, residual polarized radio source power in ACT is consistent with zero in `EE` ($a_s^{\rm EE} < 0.04$ at 95% CL) and negative at the $2\sigma$ level in `TE` ($a_s^{\rm TE} = -0.026 \pm 0.012$).[^raw]
- **Calibration and parameter correlations:** For ACT alone, the strongest calibration-cosmology correlation is at the 40% level between overall calibration and $A_s$, while per-array polarization efficiencies exhibit a 20–30% anti-correlation with $\Omega_c h^2$ (reduced in P-ACT).[^raw]

## Key Equations & Formalism
- **Residual polarized radio source constraints (after $>15\ \mathrm{mJy}$ masking at `f150`):**
  $$a_s^{\rm TE} = -0.026 \pm 0.012, \qquad a_s^{\rm EE} < 0.04 \ (95\%\ {\rm CL})$$
  where $a_s^{\rm TE}$ and $a_s^{\rm EE}$ denote the residual radio source amplitudes in the `TE` and `EE` cross- and auto-spectra.[^raw]
- **Galactic dust and foreground modeling:** Galactic dust in temperature and polarization is modeled with power-law multipole scalings, fixed emissivity index and dust temperature, and Gaussian priors on the 150 GHz amplitudes calibrated from [Planck](../entities/planck.md) 353 and 143 GHz data; allowing the polarized power-law slope to vary shifts ACT-alone $n_s$–$\Omega_b h^2$ means by 0.2–0.3$\sigma$ and other parameters by $<0.1\sigma$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_b h^2$ | Physical baryon density | dimensionless |
| $\Omega_c h^2$ | Physical cold dark matter density | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $n_s$ | Scalar spectral index | dimensionless |
| $\sigma_8$ | Amplitude of matter density fluctuations at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $A_s$ | Primordial scalar perturbation amplitude | dimensionless |
| $\alpha_{\rm SZ}$ | Sunyaev-Zel'dovich power spectrum tilt parameter | dimensionless |
| $a_{\rm tSZ}$ | Thermal Sunyaev-Zel'dovich amplitude | dimensionless |
| $a_c$ | Clustered cosmic infrared background (CIB) amplitude | dimensionless |
| $a_s^{\rm TE}$ | Residual TE polarized radio source amplitude | dimensionless |
| $a_s^{\rm EE}$ | Residual EE polarized radio source amplitude | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — five years of DR6 temperature and polarization maps at 98, 150, and 220 GHz.[^raw]
- [Planck](../entities/planck.md) — large-scale CMB power spectra, CMB lensing, and 353/143 GHz Galactic dust priors.[^raw]
- [WMAP](../entities/wmap.md) — large-scale CMB data combined with ACT as an independent consistency check against Planck.[^raw]
- [DESI](../entities/desi.md) — DR1 and DR2 BAO distance measurements combined with P-ACT and CMB lensing.[^raw]
- [BAHAMAS](../entities/bahamas.md) and **Agora** (`entities/agora`, candidate) — hydrodynamical and sky simulations used to compare SZ spectral shapes and radio-SZ correlation templates.[^raw]
- [CAMB](../entities/camb.md), [Cobaya](../entities/cobaya.md), [GetDist](../entities/getdist.md), [HEALPix](../entities/healpix.md), [Astropy](../entities/astropy.md), **pspy** (`entities/pspy`, candidate), **MFLike** (`entities/mflike`, candidate), **fgspectra** (`entities/fgspectra`, candidate), **mnms** (`entities/mnms`, candidate), [pixell](../entities/pixell.md), and **CosmoPower** (`entities/cosmopower`, candidate) — Boltzmann solver, sampling, map/spectrum estimation, and foreground modeling software.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — primary CMB experiment providing DR6 maps, spectra, and likelihoods.
- [Planck](../entities/planck.md) — space-based CMB mission combined with ACT in P-ACT and used for dust priors and lensing.
- [WMAP](../entities/wmap.md) — CMB satellite combined with ACT as a cross-check of Planck.
- [DESI](../entities/desi.md) — spectroscopic survey providing DR1 and DR2 BAO constraints.
- [SPT](../entities/spt-sz.md) — ground-based CMB experiment referenced in comparison of 90–100 GHz tSZ power spectrum reconstructions.
- [BAHAMAS](../entities/bahamas.md) — hydrodynamical simulation suite compared against the measured SZ tilt.
- **Agora** (`entities/agora`, candidate) — simulation suite used for SZ and radio-SZ correlation templates.
- [Simons Observatory](../entities/simons-observatory.md) — collaboration acknowledged for open-source software used in the analysis.

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — combined from ACT and Planck with primary CMB spectra and tested for lensing excess in the power spectrum.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — DESI DR1 and DR2 BAO measurements combined with P-ACT to tighten $\Lambda$CDM constraints.
- [Sunyaev-Zel'dovich (SZ) Effect](../concepts/sunyaev-zeldovich-effect.md) — high-significance detection of tSZ/kSZ power and measurement of negative tilt $\alpha_{\rm SZ}$.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — physical interpretation of suppressed small-scale SZ power consistent with feedback-regulated gas profiles.
- [Bayesian Inference](../concepts/bayesian-inference.md) — cosmological and foreground parameter estimation via likelihood sampling.

## Limitations & Caveats
- The tSZ and kSZ amplitudes are strongly correlated with the uncertain tSZ-CIB cross-correlation and clustered CIB amplitude $a_c$; alternative foreground model extensions could potentially mimic a nonzero $\alpha_{\rm SZ}$.[^raw]
- Allowing separate SEDs for Poisson and clustered CIB components shifts SZ amplitudes by $\sim 1\sigma$, and adding a scale-dependent radio-SZ correlation template broadens the $a_{\rm tSZ}$ posterior.[^raw]
- Including nominal $\mathrm{CO}\times\mathrm{CIB}$ and $\mathrm{CO}\times\mathrm{CO}$ templates shifts the radio source amplitude, though the tested template amplitude is not a good fit to the overall data.[^raw]
- Passband central frequency uncertainties correlate strongly with foreground parameters, though not with cosmological parameters.[^raw]

## Key Figures
- `ACT_EE_ONLY_PCAL_EFFECT_2025Feb14.pdf` — impact of polarization calibration on ACT-only `EE` constraints.[^raw]
- `ARRAY-BAND-BREAKDOWN-BASELINE_2025Feb27.pdf` — baseline per-array and per-frequency band breakdown.[^raw]
- `ARRAY-BAND-BREAKDOWN-EXTENDED_2025Feb27.pdf` — extended per-array and per-frequency band breakdown.[^raw]
- `DR6_noise.pdf` — ACT DR6 map/spectrum noise characterization.[^raw]
- `EE_AxA-PxP.pdf` — comparison of ACT and Planck `EE` power spectra.[^raw]
- `ET_AxP-PxP.pdf` — comparison of ACT $\times$ Planck and Planck $\times$ Planck `ET`/`TE` spectra.[^raw]
- `TABLE_LCDM_MAIN_COSMO_250515.pdf` — summary table of main $\Lambda$CDM cosmological parameter constraints.[^raw]
- `TT_per_components_paper.pdf` — decomposition of the `TT` power spectrum into CMB and foreground components.[^raw]
- `act_pcut_v2.pdf` — ACT polarization multipole cut stability test.[^raw]
- `act_planck_bao_improvement_2025Feb21.pdf` — improvement in parameter constraints when adding BAO to P-ACT.[^raw]
- `act_planck_ns_ombh2_2024Dec22.pdf` — joint constraints in the $n_s$–$\Omega_b h^2$ plane from ACT and Planck.[^raw]
- `act_planck_summary_lcdm_2025Feb24.pdf` — summary of P-ACT $\Lambda$CDM parameter constraints.[^raw]
- `act_planck_summary_lcdm_2025Jun18.pdf` — updated summary of P-ACT $\Lambda$CDM parameter constraints.[^raw]
- `act_wmap_planck_summary_lcdm_2025Feb21.pdf` — comparison of ACT+WMAP and Planck $\Lambda$CDM parameter constraints.[^raw]
- `alens_1dsummary_2025Mar11.pdf` — 1D summary of lensing amplitude ($A_{\rm lens}$) constraints.[^raw]

[^raw]: Louis, Thibaut (2025). "The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters." 2025JCAP...11..062L.
