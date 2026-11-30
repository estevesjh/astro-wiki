---
type: Source
title: "Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts"
description: "Forecasts and Bayesian model-selection inference for Euclid's primary photometric (3x2pt) and spectroscopic galaxy clustering (GCsp) probes using the CLOE likelihood framework."
tags: ["cosmology", "euclid", "forecasts"]
aliases: ["2026A&A...713A.188E", "2510.09153"]
bibcode: "2026A&A...713A.188E"
arxiv: "2510.09153"
doi: "10.48550/arXiv.2510.09153"
year: 2026
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...713A.188E"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...713A.188E"
    title: "Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts"
    author: "human:euclid"
    last_modified: "2026-01-01T00:00:00Z"
---

# Euclid Collaboration (2026): Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts

## Summary
This paper presents cosmological forecasts and Bayesian model-selection analyses for [Euclid](../entities/euclid.md) primary probes using the Cosmology Likelihood for Observables in Euclid (**CLOE** (`entities/cloe`, candidate)) coupled with the **cobaya** (`entities/cobaya`, candidate) framework and the **nautilus** (`entities/nautilus`, candidate) nested sampler, deployed reproducibly with **ESA datalabs** (`entities/esa-datalabs`, candidate).[^raw] The analysis evaluates weak lensing (WL), photometric galaxy clustering (GCph), galaxy-galaxy lensing (GGL), their photometric 3x2pt combination, and spectroscopic galaxy clustering (GCsp) across flat $\Lambda$CDM, time-varying dark energy ($w_0 w_a$CDM), non-flat ($\Omega_K$), and modified growth index ($\gamma_{\mathrm{MG}}$) cosmological models.[^raw]

The authors demonstrate strong complementarity between photometric and spectroscopic probes: WL tightly constrains $\Omega_{\mathrm{m}}$ and $\sigma_8$, whereas GCsp sharpens constraints on primordial parameters such as $\ln(10^{10} A_{\mathrm{s}})$ and spatial curvature $\Omega_K$.[^raw] Combining angular clustering and galaxy-galaxy lensing with shear in the 3x2pt analysis provides most of the photometric constraining power, while the full 3x2pt + GCsp combination achieves a dark energy Figure of Merit (FoM) exceeding 400 and delivers constraining power comparable to or surpassing [Planck Collaboration / CMB](../entities/planck.md).[^raw]

## Key Claims & Measurements
- **Full-probe Dark Energy Figure of Merit:** The joint 3x2pt + GCsp analysis recovers a $(w_0, w_a)$ FoM $> 400$ for the flat $w_0 w_a$CDM model over a 58–61 dimensional parameter space, matching [Euclid](../entities/euclid.md) mission specifications and aligning with the pessimistic scenario in Blanchard et al. (EP7) despite a higher maximum photometric multipole.[^raw]
- **Probe complementarity and survey gains:** The photometric 3x2pt combination increases the dark energy FoM by an order of magnitude over single-probe WL or GCsp analyses, and improves uncertainty constraints on $\sigma_8$ and $\Omega_{\mathrm{m}}$ by at least an order of magnitude compared to single probes and current galaxy surveys such as [Dark Energy Survey (DES)](../entities/des.md) and [KiDS](../entities/kids.md).[^raw]
- **Bayesian model selection:** Flat $\Lambda$CDM consistently yields the highest Bayesian evidence across all probes, while extensions ($w_0 w_a$CDM, non-flat geometry, and modified growth index $\gamma_{\mathrm{MG}}$) incur small evidence differences within the $w_0 w_a$CDM family of $\Delta \ln E \lesssim 2$ and minimally impact $(w_0, w_a)$ constraints.[^raw]
- **Cosmological–nuisance parameter correlations:** $\Omega_{\mathrm{c}} h^2$ exhibits strong negative correlations around $-0.8$ with spectroscopic calibration nuisance parameters (particularly scale-independent shot-noise terms), and $n_{\mathrm{s}}$ shows correlations with magnitude around $0.7$ with these parameters, demonstrating that marginalizing over nuisance parameters substantially affects cosmological constraints.[^raw]
- **Photometric vs. spectroscopic nuisance priors:** Photometric nuisance parameters (multiplicative shear bias and per-bin redshift shifts) are prior-dominated by [Euclid](../entities/euclid.md) science requirements and are not significantly tightened by adding GCsp, though 3x2pt breaks degeneracies with cosmological parameters.[^raw]

## Key Equations & Formalism
- *(Note: Explicit displayed equations were omitted from the truncated source excerpt provided for compilation.)* The formalism in the provided text evaluates likelihoods and Bayesian evidence $\ln E$ across cosmological parameter spaces spanning $\Lambda$CDM, time-varying dark energy $(w_0, w_a)$, spatial curvature $\Omega_K$, and growth index $\gamma_{\mathrm{MG}}$ extensions, sampled in 58–61 dimensions with **CLOE** (`entities/cloe`, candidate) and **nautilus** (`entities/nautilus`, candidate).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{m}}$ | Total matter density parameter | dimensionless |
| $\Omega_{\mathrm{c}} h^2$ | Physical cold dark matter density | dimensionless |
| $\Omega_K$ | Spatial curvature density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $S_8$ | Lensing amplitude parameter ($\sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3}$) | dimensionless |
| $n_{\mathrm{s}}$ | Scalar spectral index | dimensionless |
| $\ln(10^{10} A_{\mathrm{s}})$ | Log primordial scalar perturbation amplitude | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters | dimensionless |
| $\gamma_{\mathrm{MG}}$ | Modified gravity growth index | dimensionless |
| $\ell_{\max}$ | Maximum photometric angular multipole | dimensionless |
| $\ln E$ | Log Bayesian evidence | dimensionless |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — primary target survey for synthetic 3x2pt (WL, GCph, GGL) and GCsp forecast data vectors generated under flat $\Lambda$CDM.[^raw]
- **CLOE** (`entities/cloe`, candidate) — Cosmology Likelihood for Observables in Euclid used to compute theoretical predictions and likelihoods.[^raw]
- **cobaya** (`entities/cobaya`, candidate) — Bayesian inference framework interfacing with **CLOE** (`entities/cloe`, candidate).[^raw]
- **nautilus** (`entities/nautilus`, candidate) — nested sampling engine used for high-dimensional (58–61 parameters) posterior sampling and Bayesian evidence $\ln E$ evaluation.[^raw]
- **ESA datalabs** (`entities/esa-datalabs`, candidate) — Open Science platform used for reproducible execution of the forecast pipeline.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — space-based cosmological survey whose primary probes are forecast.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB benchmark compared against [Euclid](../entities/euclid.md) multi-probe constraining power.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — current-generation galaxy survey benchmarked for $\sigma_8$ and $\Omega_{\mathrm{m}}$ precision gains.[^raw]
- [KiDS](../entities/kids.md) — current-generation weak lensing survey benchmarked against [Euclid](../entities/euclid.md) 3x2pt forecasts.[^raw]
- **CLOE** (`entities/cloe`, candidate) — likelihood code evaluated in this paper.[^raw]
- **cobaya** (`entities/cobaya`, candidate) — cosmological sampling framework.[^raw]
- **nautilus** (`entities/nautilus`, candidate) — nested sampler for posterior and evidence estimation.[^raw]
- **ESA datalabs** (`entities/esa-datalabs`, candidate) — Open Science computing environment.[^raw]

## Concepts Covered
- [$S_8$ / $\sigma_8$ Cosmological Tension](../concepts/s8-tension.md) — forecast precision on $(\Omega_{\mathrm{m}}, \sigma_8, S_8)$ across probes and scale cuts.[^raw]
- **3x2pt Photometric Probes** (`concepts/3x2pt`, candidate) — joint analysis of WL, GCph, and GGL.[^raw]
- **Spectroscopic Galaxy Clustering (GCsp)** (`concepts/spectroscopic-galaxy-clustering`, candidate) — complementary probe constraining primordial parameters and $\Omega_K$.[^raw]
- **Dark Energy Equation of State ($w_0, w_a$)** (`concepts/dark-energy-eos`, candidate) — time-varying dark energy parametrization and FoM > 400 target.[^raw]
- **Bayesian Evidence & Model Selection** (`concepts/bayesian-evidence`, candidate) — comparison of flat $\Lambda$CDM against $w_0 w_a$CDM, $\Omega_K$, and $\gamma_{\mathrm{MG}}$ extensions.[^raw]

## Limitations & Caveats
- Synthetic data vectors were generated assuming a flat $\Lambda$CDM truth, so the likelihood peaks at $\Lambda$CDM by construction; real [Euclid](../entities/euclid.md) data with noise realizations may yield fluctuations that occasionally favour extended models like $w_0 w_a$CDM and moderate the reported evidence differences.[^raw]
- Photometric galaxy clustering (GCph) at low scale cuts drives much of the 3x2pt constraining power, meaning further refinements in non-linear theoretical modelling and visibility systematics are required before real data analysis.[^raw]
- Sampling 58–61 dimensional parameter spaces with traditional methods is computationally expensive and can struggle with non-Gaussian posteriors, motivating future adoption of Simulation-Based Inference or Hamiltonian Monte Carlo.[^raw]

## Key Figures
- `3x2pt+GCsp_omegam_S8.pdf` — Joint 3x2pt + GCsp posterior contours in the $(\Omega_{\mathrm{m}}, S_8)$ plane.[^raw]
- `3x2pt+GCsp_omegam_gamma_MG.pdf` — Joint 3x2pt + GCsp posterior contours in the $(\Omega_{\mathrm{m}}, \gamma_{\mathrm{MG}})$ plane.[^raw]
- `3x2pt+GCsp_omegam_sigma8.pdf` — Joint 3x2pt + GCsp posterior contours in the $(\Omega_{\mathrm{m}}, \sigma_8)$ plane.[^raw]
- `3x2pt+GCsp_w_wa.pdf` — Joint 3x2pt + GCsp posterior contours in the $(w_0, w_a)$ dark energy plane.[^raw]
- `3x2pt_ell_max_aia_nia.pdf` — Impact of maximum multipole $\ell_{\max}$ on intrinsic alignment parameters in 3x2pt.[^raw]
- `3x2pt_ell_max_omegam_S8.pdf` — Impact of $\ell_{\max}$ on $(\Omega_{\mathrm{m}}, S_8)$ constraints in 3x2pt.[^raw]
- `3x2pt_ell_max_omegam_sigma8.pdf` — Impact of $\ell_{\max}$ on $(\Omega_{\mathrm{m}}, \sigma_8)$ constraints in 3x2pt.[^raw]
- `3x2pt_ell_max_w0_wa.pdf` — Impact of $\ell_{\max}$ on $(w_0, w_a)$ constraints in 3x2pt.[^raw]
- `3x2pt_impact_nuisance_LCDM_logA_omegab.pdf` — Impact of nuisance parameters on $(\ln 10^{10} A_{\mathrm{s}}, \Omega_{\mathrm{b}})$ in $\Lambda$CDM.[^raw]
- `3x2pt_impact_nuisance_LCDM_omegam_sigma8.pdf` — Impact of nuisance parameters on $(\Omega_{\mathrm{m}}, \sigma_8)$ in $\Lambda$CDM.[^raw]
- `3x2pt_impact_nuisance_w0waCDM_omegam_sigma8.pdf` — Impact of nuisance parameters on $(\Omega_{\mathrm{m}}, \sigma_8)$ in $w_0 w_a$CDM.[^raw]
- `3x2pt_impact_nuisance_w0waCDM_w_wa.pdf` — Impact of nuisance parameters on $(w_0, w_a)$ in $w_0 w_a$CDM.[^raw]
- `3x2pt_omegam_S8.pdf` — Photometric 3x2pt posterior contours in the $(\Omega_{\mathrm{m}}, S_8)$ plane.[^raw]
- `3x2pt_omegam_gamma_MG.pdf` — Photometric 3x2pt posterior contours in the $(\Omega_{\mathrm{m}}, \gamma_{\mathrm{MG}})$ plane.[^raw]
- `3x2pt_omegam_sigma8.pdf` — Photometric 3x2pt posterior contours in the $(\Omega_{\mathrm{m}}, \sigma_8)$ plane.[^raw]

[^raw]: Euclid Collaboration (2026). "Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts." 2026A&A...713A.188E.
