---
type: Source
title: "Extended dark energy analysis using DESI DR2 BAO measurements"
description: "Extended parametric, non-parametric, and physical-model analyses of dark energy using DESI DR2 BAO measurements combined with CMB and Type Ia supernova data, finding ~3σ preference for evolving dark energy with phantom crossing."
tags: ["cosmology", "dark-energy", "bao"]
aliases: ["2025PhRvD.112h3511L", "2503.14743"]
bibcode: "2025PhRvD.112h3511L"
arxiv: "2503.14743"
doi: "10.1103/w4c6-1r5j"
year: 2025
first_author: "Lodha, K."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.112h3511L"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.112h3511L"
    title: "Extended dark energy analysis using DESI DR2 BAO measurements"
    author: "human:lodha"
    last_modified: "2025-01-01T00:00:00Z"
---

# Lodha (2025): Extended dark energy analysis using DESI DR2 BAO measurements

## Summary
This paper presents an extended dark energy analysis using baryon acoustic oscillation (BAO) measurements from Data Release 2 (DR2) of the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md), combined with cosmic microwave background (CMB) and Type Ia supernova (SNe Ia) datasets.[^raw] Building upon the baseline $w_0w_a$CDM analysis, the authors test the robustness of dark energy constraints across alternative $w(z)$ parametrizations, crossing-function degrees of freedom, non-parametric reconstructions, and physically motivated dark energy model classes.[^raw]

Across both parametric and non-parametric approaches, the combined data exhibit a significant deviation from $\Lambda$CDM ($\simeq 3\sigma$ for DESI+CMB under $w_0w_a$CDM), consistently favoring an evolving equation of state with $w_0 > -1$, $w_a < 0$, and $w_0 + w_a < -1$.[^raw] Non-parametric reconstructions of $w(z)$ and the dark energy density $f_{\mathrm{DE}}(z)$ confirm a low-redshift preference for $w(z) > -1$ transitioning across the phantom divide $w = -1$ around $z \sim 0.5$, while remaining within $2\sigma$ of $\Lambda$CDM at higher redshifts.[^raw]

To explore physical interpretations, the paper evaluates thawing, emergent, and mirage dark energy classes, as well as an algebraic thawing quintessence model restricted to $w(z) \ge -1$.[^raw] Thawing and emergent models are disfavored relative to $w_0w_a$CDM, whereas the mirage class matches $w_0w_a$CDM performance with only one additional degree of freedom, leaving open whether new physics (such as multi-field, interacting, or modified-gravity models) or systematics underlie the apparent phantom crossing.[^raw]

## Key Claims & Measurements
- Under the linear parametrization $w(a) = w_0 + w_a(1 - a)$, DESI DR2 BAO + CMB results indicate a $\simeq 3\sigma$ deviation from $\Lambda$CDM, preferring the quadrant $w_0 > -1$, $w_a < 0$ with $w_0 + w_a < -1$.[^raw]
- Reconstructed diagnostic quantities $Om(z)$ and the deceleration parameter $q(z)$ show clear deviations from $\Lambda$CDM.[^raw]
- Results are stable under alternative $w(z)$ parametrizations, and allowing additional degrees of freedom beyond $w_0w_a$ does not significantly improve the fit.[^raw]
- Non-parametric reconstructions (including binning and Gaussian process regression) tightly constrain $w(z) > -1$ at low redshift independently of the binning variable, with Gaussian process regression localizing the phantom crossing around $z \sim 0.5$ and constraints remaining within $2\sigma$ of $\Lambda$CDM at higher redshifts.[^raw]
- An algebraic thawing quintessence model enforcing $w(z) \ge -1$ (with prior $p < 30$) improves on $\Lambda$CDM by $3 \lesssim -\Delta\chi^2 \lesssim 13$ and $-1 < -\Delta\mathrm{DIC} < 10$, which is substantially less favored than $w_0w_a$CDM.[^raw]
- Achieving $-\Delta\chi^2$ comparable to $w_0w_a$CDM in thawing models requires fine-tuned potentials $V(\varphi)$, precise initial field settings, or data-informed priors yielding $w(z \gtrsim 0.3) = -1$ followed by a rapid rise to $w(z \lesssim 0.3) > -1$.[^raw]
- Among the three physical model classes tested, thawing and emergent models perform poorly, whereas the mirage class achieves $\Delta\chi^2$ improvements comparable to $w_0w_a$CDM (e.g., $-9.1$, $-13.8$, and $-18.7$ across three dataset combinations compared to $-6.8$, $-13.5$, and $-17.2$ for $w_0w_a$CDM) with one fewer free parameter.[^raw]

## Key Equations & Formalism
- **Linear $w_0w_a$ equation-of-state parametrization**:
  $$w(a) = w_0 + w_a(1 - a)$$
  where $a$ is the cosmological scale factor, $w_0$ is the present-day dark energy equation-of-state parameter, and $w_a$ governs its evolution.[^raw]
- **Preferred phantom-crossing parameter quadrant**:
  $$w_0 > -1, \quad w_a < 0, \quad w_0 + w_a < -1$$
  indicating a transition from a past phantom-like regime ($w(z \gtrsim 0.5) < -1$) to $w(z \lesssim 0.5) > -1$ today.[^raw]
- **Thawing quintessence non-phantom bound**:
  $$w(z) \ge -1$$
  enforced in the algebraic thawing model (with prior $p < 30$), in contrast to models permitting phantom divide crossing.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a$ | Cosmological scale factor | dimensionless |
| $z$ | Cosmological redshift | dimensionless |
| $w(a), w(z)$ | Dark energy equation-of-state parameter | dimensionless |
| $w_0$ | Present-day dark energy equation-of-state parameter | dimensionless |
| $w_a$ | Linear evolution parameter of $w(a)$ | dimensionless |
| $f_{\mathrm{DE}}(z)$ | Dark energy density normalized to its present value | dimensionless |
| $Om(z)$ | Diagnostic function for $\Lambda$CDM consistency | dimensionless |
| $q(z)$ | Cosmological deceleration parameter | dimensionless |
| $p$ | Parameter in the algebraic thawing model (prior $p < 30$) | dimensionless |
| $V(\varphi)$ | Scalar field potential in thawing quintessence models | energy density |
| $\Delta\chi^2$ | Difference in minimum chi-squared relative to $\Lambda$CDM | dimensionless |
| $\Delta\mathrm{DIC}$ | Difference in Deviance Information Criterion relative to $\Lambda$CDM | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DR2 BAO measurements providing the primary late-time geometric constraints.[^raw]
- [DECaLS](../entities/decals.md) — part of the DESI Legacy Imaging Surveys (alongside BASS and MzLS) supporting DESI targeting.[^raw]
- Cosmic microwave background (CMB) and Type Ia supernova (SNe Ia) datasets — combined with DESI DR2 BAO to constrain early-universe parameters and low-redshift expansion history.[^raw]

## Entities Mentioned
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — primary BAO survey (DR2) analyzed in this work.[^raw]
- [DECaLS](../entities/decals.md) — imaging survey contributing to the DESI Legacy Imaging Surveys.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming SNe and cosmological survey noted for future low-$z$ $w_0$ constraints and cross-checks.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — upcoming space mission noted for future low-$z$ SNe measurements.[^raw]
- [Euclid Mission](../entities/euclid.md) — upcoming survey noted as an independent cross-check of DESI findings and systematics.[^raw]
- **Zwicky Transient Facility (ZTF)** (`entities/ztf`, candidate) — upcoming SNe survey noted for extending the Hubble diagram to very low redshifts.[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — standard ruler measurements from DESI DR2 used to probe the expansion history.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — parametric ($w_0w_a$, alternative forms), non-parametric ($w(z)$, $f_{\mathrm{DE}}(z)$), and physical-model (thawing, emergent, mirage) constraints and phantom-divide crossing.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — noted as a forthcoming DESI probe to further constrain dark energy and gravity.[^raw]

## Limitations & Caveats
- Algebraic thawing quintessence models and $w_0w_a$CDM are non-nested, so the preference for $w_0w_a$CDM over algebraic thawing cannot be straightforwardly converted into $p$-values or $n$-$\sigma$ significance levels.[^raw]
- As demonstrated in mock tests, an apparent crossing of the phantom divide in $w_0w_a$ does not by itself guarantee that a genuine physical crossing occurs, as it can arise spuriously to match observables.[^raw]
- Achieving a phantom crossing in minimally-coupled single-scalar-field models faces theoretical stability issues; viable crossings without violating the null-energy condition typically require multiple internal degrees of freedom (e.g., multi-field, interacting dark sector, or modified gravity models) or may point to unrecognized systematics.[^raw]

## Key Figures
- `Binning_Mock_Val.pdf` — validation of binned non-parametric reconstruction on mock data.[^raw]
- `GP_w_pmf_Y1_vs_Y3.pdf` — comparison of Gaussian process $w(z)$ reconstructions between DESI DR1 and DR2.[^raw]
- `GP_w_pmf_all_obs_run2_union3.pdf` — Gaussian process $w(z)$ reconstruction combining DESI, CMB, and Union3 supernova data.[^raw]
- `GP_w_pmf_cpl_comb_v2.pdf` — Gaussian process $w(z)$ reconstruction compared with CPL ($w_0w_a$) combinations.[^raw]
- `GP_w_pmf_mock_data.pdf` — Gaussian process $w(z)$ reconstruction tested on mock data.[^raw]
- `Mock_w_thawing.pdf` — mock test illustrating $w(z)$ behavior and reconstruction for thawing dark energy.[^raw]
- `PCA_PC_basis_11_bins_FIN.pdf` — principal component basis functions for the 11-bin non-parametric reconstruction.[^raw]
- `all_physics_focused_v2_1.pdf` — comparison of physical dark energy model classes.[^raw]
- `axion_w_z_v2.pdf` — equation-of-state evolution $w(z)$ for axion-like dark energy models.[^raw]
- `dchi2_desi_union3_cmb_N.pdf` — $\Delta\chi^2$ improvement as a function of the number of degrees of freedom $N$ in crossing-function tests.[^raw]
- `fgivenx_w_alt_param.pdf` — posterior distributions of $w(z)$ across alternative dark energy parametrizations.[^raw]
- `fgivenx_w_gen_thaw_z_v3.pdf` — posterior distribution of $w(z)$ for generalized thawing dark energy models.[^raw]
- `geometrical_quantities_w0waCDM.pdf` — reconstructed geometrical quantities in $w_0w_a$CDM.[^raw]
- `unblinded_y3_desi_cmb_sn_v2_y1_vs_y3.pdf` — unblinded DESI + CMB + SNe dark energy constraints comparing DR1 and DR2.[^raw]
- `w_fde_DR1-vs-DR2_crossing.pdf` — comparison of $w(z)$ and $f_{\mathrm{DE}}(z)$ phantom-crossing constraints between DESI DR1 and DR2.[^raw]

[^raw]: Lodha, K. (2025). "Extended dark energy analysis using DESI DR2 BAO measurements." 2025PhRvD.112h3511L.
