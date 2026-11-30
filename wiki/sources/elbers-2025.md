---
type: Source
title: "Constraints on neutrino physics from DESI DR2 BAO and DR1 full shape"
description: "Constrains the sum of neutrino masses, effective neutrino mass, mass ordering, and number of relativistic species using DESI DR2 BAO, DESI DR1 full-shape clustering, CMB, and supernova data."
tags: ["cosmology", "neutrino-mass", "baryon-acoustic-oscillations"]
aliases: ["2025PhRvD.112h3513E", "2503.14744"]
bibcode: "2025PhRvD.112h3513E"
arxiv: "2503.14744"
doi: "10.48550/arXiv.2503.14744"
year: 2025
first_author: "Elbers, W."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.112h3513E"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.112h3513E"
    title: "Constraints on neutrino physics from DESI DR2 BAO and DR1 full shape"
    author: "human:elbers"
    last_modified: "2025-01-01T00:00:00Z"
---

# Elbers (2025): Constraints on neutrino physics from DESI DR2 BAO and DR1 full shape

## Summary
This paper presents cosmological constraints on neutrino physics by combining [DESI](../entities/desi.md) Data Release 2 (DR2) [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) (BAO) measurements and DESI DR1 full-shape galaxy and quasar clustering with cosmic microwave background (CMB) and supernova (SNe) datasets.[^raw] Within the standard $\Lambda$CDM model, the marginalized posterior distribution for the sum of neutrino masses $\sum m_\nu$ peaks at $\sum m_\nu = 0\ \mathrm{eV}$ in all tested combinations, indicating no cosmological evidence for non-zero neutrino masses and showing that baseline Bayesian upper limits are influenced by prior weight effects from the $\sum m_\nu > 0$ boundary.[^raw]

To separate prior volume effects from the underlying data preference, the authors perform both a frequentist profile-likelihood analysis with Feldman-Cousins intervals and a Bayesian analysis using an effective cosmological neutrino mass parameter, $\sum m_{\nu,\mathrm{eff}}$, which matches $\sum m_\nu$ for positive values while allowing a continuation to negative energy densities.[^raw] Under $\Lambda$CDM, the baseline DESI DR2 BAO + CMB combination exhibits a $3\sigma$ tension (ranging between $2.7\sigma$ and $4.0\sigma$ across metrics) with the lower bound from neutrino oscillation experiments.[^raw]

The authors examine potential physical and systematic explanations for this tension, including dynamical dark energy ($w_0 w_a$CDM), new physics in the neutrino sector or at recombination, and an independent probe based on neutrino free streaming in the DESI DR1 full-shape power spectrum calibrated without the BAO sound horizon $r_\mathrm{d}$.[^raw] Adopting $w_0 w_a$CDM relaxes the upper bound on $\sum m_\nu$ and yields viable solutions with positive neutrino masses due to degeneracies between $\sum m_\nu$ and $(w_0, w_a)$ on the cosmic expansion history.[^raw]

## Key Claims & Measurements
- **Baseline $\Lambda$CDM upper limit (DESI DR2 BAO + CMB):** $\sum m_\nu < 0.0642\ \mathrm{eV}$ (95% CL); switching to the `L-H` CMB likelihood gives $\sum m_\nu < 0.0774\ \mathrm{eV}$ (95% CL), and adding DESY5 SNe yields $\sum m_\nu < 0.0744\ \mathrm{eV}$ (95% CL).[^raw]
- **Dynamical dark energy ($w_0 w_a$CDM) upper limit (DESI DR2 BAO + CMB):** $\sum m_\nu < 0.163\ \mathrm{eV}$ (95% CL).[^raw]
- **Number of relativistic species:** $N_\mathrm{eff} = 3.23^{+0.35}_{-0.34}$ (95% CL).[^raw]
- **Neutrino mass ordering and lightest mass:** Preference for the normal mass ordering, with an upper limit on the lightest neutrino mass of $m_l < 0.023\ \mathrm{eV}$ (95% CL).[^raw]
- **Frequentist Feldman-Cousins limits (profile likelihood):** $\sum m_\nu < 0.053\ \mathrm{eV}$ (95% CL) in $\Lambda$CDM and $\sum m_\nu < 0.177\ \mathrm{eV}$ (95% CL) in $w_0 w_a$CDM.[^raw]
- **Effective neutrino mass parameter ($\sum m_{\nu,\mathrm{eff}}$):** $\sum m_{\nu,\mathrm{eff}} = -0.101^{+0.047}_{-0.056}\ \mathrm{eV}$ (68% CL; DESI DR2 + CMB) in $\Lambda$CDM, representing a $3.0\sigma$ tension with the normal ordering lower limit; in $w_0 w_a$CDM, $\sum m_{\nu,\mathrm{eff}} = 0.000^{+0.10}_{-0.082}\ \mathrm{eV}$ (68% CL).[^raw]
- **CMB-only effective mass and $H_0 r_\mathrm{d}$ consistency:** CMB data alone give $\sum m_{\nu,\mathrm{eff}} = -0.11_{-0.14}^{+0.12}\ \mathrm{eV}$ (68% CL); fixing this value in a CMB-only $\Lambda$CDM fit reproduces the $H_0 r_\mathrm{d}$ value inferred solely from DESI DR2 BAO.[^raw]
- **Tension with neutrino oscillations:** Between $2.7\sigma$ and $4.0\sigma$ under $\Lambda$CDM across tension metrics ($3\sigma$ for the baseline dataset choice).[^raw]
- **Free-streaming constraint (DESI DR1 full shape + BBN $\omega_\mathrm{b}$ prior + CMB $\theta_*, n_\mathrm{s}$ priors):** $\sum m_\nu < 0.193\ \mathrm{eV}$ (95% CL), strengthened from the prior DR1 full-shape limit of $\sum m_\nu < 0.409\ \mathrm{eV}$ (95% CL); in terms of effective mass, $\sum m_{\nu,\mathrm{eff}} = -0.19^{+0.11}_{-0.16}\ \mathrm{eV}$ (68% CL).[^raw]
- **Final DESI forecast:** Projected sensitivity of $0.02\ \mathrm{eV}$ for the completed DESI survey.[^raw]

## Key Equations & Formalism
- **Effective neutrino mass continuation:**
  $$\sum m_{\nu,\mathrm{eff}} = \sum m_\nu \quad (\text{for } \sum m_\nu > 0)$$
  where $\sum m_{\nu,\mathrm{eff}}$ coincides with the physical sum of neutrino masses for positive values and extends mathematically to negative neutrino energy densities ($\sum m_{\nu,\mathrm{eff}} < 0$), violating the null-energy condition similarly to phantom dark energy ($w < -1$).[^raw]
- **BAO distance-scale combination:**
  $$H_0 r_\mathrm{d}$$
  where $H_0$ is the Hubble constant and $r_\mathrm{d}$ is the sound horizon at the baryon drag epoch; reconciling the $\Lambda$CDM mismatch in $H_0 r_\mathrm{d}$ between DESI BAO and CMB via systematics alone would require unknown isotropic distance errors exceeding $1\%$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\sum m_\nu$ | Sum of active neutrino masses | $\mathrm{eV}$ |
| $\sum m_{\nu,\mathrm{eff}}$ | Effective cosmological neutrino mass parameter | $\mathrm{eV}$ |
| $m_l$ | Lightest neutrino mass eigenstate | $\mathrm{eV}$ |
| $N_\mathrm{eff}$ | Effective number of relativistic species | dimensionless |
| $H_0$ | Present-day Hubble parameter | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $r_\mathrm{d}$ | Sound horizon at the baryon drag epoch | $\mathrm{Mpc}$ |
| $w_0, w_a$ | CPL dark energy equation-of-state parameters | dimensionless |
| $\omega_\mathrm{b}$ | Physical baryon density parameter ($\Omega_\mathrm{b} h^2$) | dimensionless |
| $n_\mathrm{s}$ | Scalar spectral index of primordial perturbations | dimensionless |
| $\theta_*$ | Angular scale of the sound horizon at recombination | dimensionless (rad) |
| $A_\mathrm{lens}$ | Phenomenological CMB lensing amplitude parameter | dimensionless |
| $\tau$ | Optical depth to reionization | dimensionless |

## Data, Mocks & Tools Used
- [DESI](../entities/desi.md) — DR2 BAO measurements and DR1 full-shape galaxy and quasar clustering.[^raw]
- [Planck](../entities/planck.md) — CMB priors on $\theta_*$ and $n_\mathrm{s}$, and CMB likelihoods (`L-H` and `CamSpec`).[^raw]
- [ACT](../entities/act.md) — CMB data compared/combined in the DR2 analysis (as indicated by `ACTvsnoACT_vsDR2.pdf`).[^raw]
- [DES](../entities/des.md) — DESY5 supernova (SNe) dataset.[^raw]
- [SDSS](../entities/sdss.md) — Prior BAO measurements compared for distance-scale consistency.[^raw]
- [Cobaya](../entities/cobaya.md) — MCMC/likelihood sampler hosting the DESI DR2 BAO likelihoods.[^raw]

## Entities Mentioned
- [DESI](../entities/desi.md) — Primary spectroscopic survey providing DR2 BAO and DR1 full-shape clustering data.
- [Planck](../entities/planck.md) — CMB experiment providing primary CMB constraints and priors.
- [ACT](../entities/act.md) — Ground-based CMB experiment referenced in dataset comparisons.
- [DES](../entities/des.md) — Source of the DESY5 Type Ia supernova sample.
- [SDSS](../entities/sdss.md) — Earlier spectroscopic survey used for BAO consistency checks.
- [Cobaya](../entities/cobaya.md) — Cosmological inference framework used for DESI DR2 BAO likelihood distribution.

## Concepts Covered
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Standard ruler measurements ($H_0 r_\mathrm{d}$) from DESI DR2 constraining expansion history and $\sum m_\nu$.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Dynamical $w_0 w_a$CDM parametrization whose degeneracy with $\sum m_\nu$ relaxes neutrino mass bounds.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Full-shape galaxy and quasar clustering used to constrain $\sum m_\nu$ via neutrino free streaming without $r_\mathrm{d}$ calibration.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Marginalized posterior inference contrasted with frequentist profile-likelihood and Feldman-Cousins intervals to diagnose prior-weight effects.

## Limitations & Caveats
- Baseline Bayesian upper limits on $\sum m_\nu$ under $\Lambda$CDM are strongly affected by prior-weight effects because the posterior peaks at the physical boundary $\sum m_\nu = 0\ \mathrm{eV}$.[^raw]
- Unidentified systematic errors cannot be completely ruled out, though resolving the $H_0 r_\mathrm{d}$ mismatch via BAO systematics alone would require unknown isotropic distance errors above $1\%$, exceeding known systematics; CMB systematics involving $A_\mathrm{lens}$ and $\tau$ are also noted.[^raw]
- Free-streaming constraints from DESI DR1 full-shape clustering ($\sum m_\nu < 0.193\ \mathrm{eV}$) are not yet as tight as expansion-history constraints from DESI DR2 BAO + CMB.[^raw]
- The $3\sigma$ tension with neutrino oscillations in $\Lambda$CDM is not yet conclusive and depends on assuming $\Lambda$CDM rather than evolving dark energy ($w_0 w_a$CDM) or non-standard neutrino/recombination physics.[^raw]

## Key Figures
- `ACTvsnoACT_vsDR2.pdf` — Comparison of constraints with and without ACT CMB data against DESI DR2.[^raw]
- `BBN_prior.pdf` — Constraints incorporating the Big Bang Nucleosynthesis (BBN) prior on $\omega_\mathrm{b}$.[^raw]
- `alt_neg_w0_mnu_des_3.pdf` — Parameter constraints in the $(w_0, \sum m_{\nu,\mathrm{eff}})$ space with DES SNe.[^raw]
- `alt_neg_w0_mnu_panth_3.pdf` — Parameter constraints in the $(w_0, \sum m_{\nu,\mathrm{eff}})$ space with Pantheon+ SNe.[^raw]
- `alt_neg_w0_mnu_union_3.pdf` — Parameter constraints in the $(w_0, \sum m_{\nu,\mathrm{eff}})$ space with Union3 SNe.[^raw]
- `distances_plot.pdf` — Comparison of BAO distance-scale measurements and $H_0 r_\mathrm{d}$ consistency.[^raw]
- `mnu_bounds_orderings_solo_h2.pdf` — Neutrino mass bounds across normal and inverted mass orderings.[^raw]
- `mnu_cmb_bounds2.pdf` — Comparison of $\sum m_\nu$ bounds across CMB likelihood combinations.[^raw]
- `mnu_neg_validation_3.pdf` — Validation of the negative effective neutrino mass ($\sum m_{\nu,\mathrm{eff}}$) analysis.[^raw]
- `mnu_sn_bounds2.pdf` — Impact of supernova datasets on $\sum m_\nu$ upper limits.[^raw]
- `mnu_triangle_6.pdf` — Joint posterior contour triangle plot for $\sum m_\nu$ and cosmological parameters.[^raw]
- `mnu_w0wa_bounds2.pdf` — Neutrino mass constraints in the $w_0 w_a$CDM dynamical dark energy model.[^raw]
- `mocks_2.pdf` — Mock-catalog validation results for the neutrino analysis.[^raw]
- `neg_As_mnu_nonufs_3.pdf` — Degeneracy between $A_\mathrm{s}$ and $\sum m_{\nu,\mathrm{eff}}$ without neutrino free-streaming constraints.[^raw]
- `neg_Om_mnu_bao_5.pdf` — Degeneracy between $\Omega_\mathrm{m}$ and $\sum m_{\nu,\mathrm{eff}}$ with BAO data.[^raw]

[^raw]: Elbers, W. (2025). "Constraints on neutrino physics from DESI DR2 BAO and DR1 full shape." 2025PhRvD.112h3513E.
