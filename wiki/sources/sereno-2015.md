---
type: Source
title: "Comparing Masses in Literature (CoMaLit) - I. Bias and scatter in weak lensing and X-ray mass estimates of clusters"
description: "Quantifies the intrinsic scatter, relative bias, and Eddington-like selection effects in weak lensing and X-ray hydrostatic cluster mass estimates using a Bayesian latent-variable model."
tags: ["cluster-cosmology", "weak-lensing", "hydrostatic-mass-bias"]
aliases: ["2015MNRAS.450.3633S", "1407.7868"]
bibcode: "2015MNRAS.450.3633S"
arxiv: "1407.7868"
doi: ""
year: 2015
first_author: "Mauro Sereno"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.450.3633S"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.450.3633S"
    title: "Comparing Masses in Literature (CoMaLit) - I. Bias and scatter in weak lensing and X-ray mass estimates of clusters"
    author: "human:sereno"
    last_modified: "2015-01-01T00:00:00Z"
---

# Mauro Sereno (2015): Comparing Masses in Literature (CoMaLit) - I. Bias and scatter in weak lensing and X-ray mass estimates of clusters

## Summary
Accurate galaxy cluster mass determination is essential for using cluster abundances and scaling relations as cosmological probes, yet direct mass estimators—weak gravitational lensing (WL) and X-ray analyses assuming hydrostatic equilibrium (HE)—are themselves scattered and potentially biased proxies of the true halo mass.[^raw] In this first paper of the Comparing Masses in Literature (CoMaLit) series, Sereno & Ettori (2015) compare WL and HE $M_{500}$ estimates across rich cluster samples (including CCCP and CLASH) alongside numerical simulations to measure the intrinsic scatter and systematic offsets of both methods.[^raw]

Using a Bayesian latent-variable regression model that treats the true cluster mass as a normally distributed latent variable, the authors separate measurement uncertainties from intrinsic scatters in WL and HE masses, which arise from distinct and largely uncorrelated physical mechanisms (halo triaxiality and substructures for WL versus non-thermal pressure and temperature inhomogeneities for HE).[^raw] They demonstrate that failing to account for intrinsic scatter in the mass proxy induces an Eddington-like bias at sample boundaries and systematically flattens the inferred slope of observable–mass scaling relations while over-estimating their intrinsic scatter.[^raw]

From real cluster samples, the authors measure an intrinsic WL mass scatter of $\sigma_\mathrm{WL} \sim 15$ per cent, consistent with numerical simulation predictions, and a larger HE mass scatter of $\sigma_\mathrm{HE} \sim 25$ per cent (roughly twice theoretical expectations), likely inflated by under-estimated X-ray statistical uncertainties or unmodelled intracluster medium (ICM) gas physics.[^raw] Assessing the absolute relative bias between HE and WL masses remains limited by group-to-group methodological discrepancies as large as $\sim 40$ per cent in both WL and HE literature determinations.[^raw]

## Key Claims & Measurements
- **Intrinsic scatter of WL masses:** Measured at $\sigma_\mathrm{WL} \sim 10\text{--}15$ per cent ($\sim 15$ per cent overall) in rich cluster samples, in good agreement with theoretical predictions ($\sigma_\mathrm{WL} \gtrsim 10$ per cent) driven by halo triaxiality and substructures.[^raw]
- **Intrinsic scatter of HE masses:** Measured at $\sigma_\mathrm{HE} \sim 20\text{--}30$ per cent ($\sim 25$ per cent overall), a factor of two larger than predictions from numerical simulations.[^raw]
- **Group-to-group calibration discrepancies:** Independent WL or HE mass determinations from different groups differ by up to $\sim 40$ per cent (and up to $45$ per cent for X-ray HE masses, or $\sim 30$ per cent within the same physical radius), preventing a definitive measurement of the absolute mass bias.[^raw]
- **Mass-dependent bias test (free $\beta_\mathrm{HE}$):** For the CCCP sample (all masses within $r_{500}^\mathrm{WL}$), allowing the HE mass slope to vary yields $\sigma_\mathrm{WL} = 0.17 \pm 0.07$, $\beta_\mathrm{HE} = 1.19 \pm 0.24$, and $\sigma_\mathrm{HE} = 0.20 \pm 0.09$; for CLASH-CXO, it yields $\sigma_\mathrm{WL} = 0.21 \pm 0.10$, $\beta_\mathrm{HE} = 1.29 \pm 0.63$, and $\sigma_\mathrm{HE} = 0.30 \pm 0.16$. Because $\beta_\mathrm{HE}$ is consistent with unity within errors, a constant mass bias is preferred.[^raw]
- **Cool-core and morphology trends:** In the CCCP sample, cool-core (CC) clusters exhibit a smaller HE mass bias than non-CC systems, though this trend could not be confirmed in CLASH due to small sample size, and no clear trend is seen for clusters with small BCG–X-ray peak offsets.[^raw]
- **Impact of scatter on scaling relations:** Neglecting intrinsic scatter in the mass proxy introduces an Eddington-like bias at the low- and high-mass tails of signal-selected samples, biasing the fitted observable–mass slope toward shallower values and over-estimating the scaling relation's intrinsic scatter.[^raw]

## Key Equations & Formalism
- **Logarithmic WL and HE mass-proxy relations** (relating observed masses with measurement uncertainties $\delta$ to the true mass $M^\mathrm{Tr}$):
  $$\ln M^\mathrm{WL} \pm \delta_\mathrm{WL} = \alpha_\mathrm{WL} + \beta_\mathrm{WL} \ln M^\mathrm{Tr} \pm \sigma_\mathrm{WL}$$
  $$\ln M^\mathrm{HE} \pm \delta_\mathrm{HE} = \alpha_\mathrm{HE} + \beta_\mathrm{HE} \ln M^\mathrm{Tr} \pm \sigma_\mathrm{HE}$$
  where $\alpha_\mathrm{WL}, \alpha_\mathrm{HE}$ quantify the logarithmic bias, $\beta_\mathrm{WL}, \beta_\mathrm{HE}$ encode deviations from linearity, and $\sigma_\mathrm{WL}, \sigma_\mathrm{HE}$ are the uncorrelated intrinsic scatters.[^raw]

- **Bayesian latent-variable hierarchical model** (relating manifest measurements $x_i, y_i$ to latent true proxy/observable $X_i, Y_i$ and latent true mass $Z_i$):
  $$x_i \sim \mathcal{N}(X_i, \delta_{x,i}), \quad y_i \sim \mathcal{N}(Y_i, \delta_{y,i})$$
  $$X_i \sim \mathcal{N}(Z_i, \sigma_{X|Z}), \quad Y_i \sim \mathcal{N}(\alpha_{Y|Z} + \beta_{Y|Z} Z_i, \sigma_{Y|Z}), \quad Z_i \sim \mathcal{N}(\mu_Z, \sigma_Z)$$
  where $\delta_{x,i}, \delta_{y,i}$ are observational errors, $\sigma_{X|Z}, \sigma_{Y|Z}$ are uncorrelated intrinsic scatters, and the true logarithmic mass distribution is approximated as a Gaussian $\mathcal{N}(\mu_Z, \sigma_Z)$.[^raw]

- **Over-density mass and critical density convention**:
  $$\rho_\mathrm{cr} = \frac{3 H(z)^2}{8\pi G}$$
  where $M_\Delta$ denotes the mass within radius $r_\Delta$ enclosing a mean density of $\Delta \rho_\mathrm{cr}$ at cluster redshift $z$ under a fiducial flat $\Lambda$CDM cosmology ($\Omega_\mathrm{M}=0.3$, $H_0=70~\mathrm{km~s}^{-1}\mathrm{Mpc}^{-1}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M^\mathrm{WL}, M^\mathrm{HE}, M^\mathrm{Tr}$ | Weak lensing, hydrostatic X-ray, and true cluster mass | $M_\odot$ (within $r_{500}^\mathrm{WL}$, $r_{500}^\mathrm{HE}$, or $r_{500}^\mathrm{Tr}$) |
| $M_\Delta, r_\Delta$ | Mass and radius enclosing mean density $\Delta \rho_\mathrm{cr}$ | $M_\odot$, $\mathrm{Mpc}$ ($\Delta = 500$ fiducial) |
| $\alpha_\mathrm{WL}, \alpha_\mathrm{HE}$ | Logarithmic bias intercept of WL / HE mass vs. true mass | dimensionless (natural log) |
| $\beta_\mathrm{WL}, \beta_\mathrm{HE}$ | Power-law slope of WL / HE mass vs. true mass | dimensionless |
| $\sigma_\mathrm{WL}, \sigma_\mathrm{HE}$ | Intrinsic logarithmic scatter of WL / HE mass at fixed $M^\mathrm{Tr}$ | dimensionless (fractional scatter) |
| $\delta_\mathrm{WL}, \delta_\mathrm{HE}$ | Observational measurement uncertainty on $\ln M^\mathrm{WL}, \ln M^\mathrm{HE}$ | dimensionless (natural log) |
| $X_i, Y_i, Z_i$ | Latent true mass proxy, observable, and true logarithmic mass | dimensionless (natural log) |
| $x_i, y_i$ | Observed manifest surrogates for $X_i$ and $Y_i$ | dimensionless (natural log) |
| $\mu_Z, \sigma_Z$ | Mean and standard deviation of the latent true mass distribution | dimensionless (natural log) |
| $b$ | Hydrostatic mass bias parameter $1 - M^{500}_\mathrm{HE}/M^{500}_\mathrm{Tr}$ | dimensionless |
| $\rho_\mathrm{cr}, H(z)$ | Critical density of the Universe and Hubble parameter at redshift $z$ | $\mathrm{g~cm}^{-3}$, $\mathrm{km~s}^{-1}\mathrm{Mpc}^{-1}$ |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray spectroscopic and surface-brightness observations for HE mass estimates (e.g., CLASH-CXO, LoCuSS).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observations for HE mass estimates and Chandra cross-calibration comparisons (CLASH, LoCuSS).[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based imaging for the CLASH cluster lensing survey.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference hydrostatic bias benchmark ($b = 0.2^{+0.1}_{-0.2}$) and SZ cluster scaling context.[^raw]
- Observational cluster samples (CCCP, CLASH, LoCuSS, WTG) and simulated cluster catalogs (RA12) used to compare WL and HE $M_{500}$ estimates.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory providing HE cluster mass profiles.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory compared against Chandra for temperature and HE mass systematics.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Observatory underlying the CLASH cluster sample.
- [Planck Collaboration / CMB](../entities/planck.md) — Reference for SZ/cluster abundance cosmology and simulated HE bias $b$.
- [Euclid Mission](../entities/euclid.md) — Context of upcoming wide-field surveys requiring calibrated cluster mass proxies.

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivation for unbiased cluster mass calibration and scaling relations.
- [X-ray / SZ hydrostatic equilibrium mass bias (1 - b)](../concepts/hydrostatic-mass-bias.md) — Measurement of $\sigma_\mathrm{HE}$, comparison with SPH/AMR simulations, and bias from non-thermal pressure and temperature inhomogeneity.
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Weak lensing mass estimation via tangential shear, triaxiality, and substructure scatter $\sigma_\mathrm{WL}$.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Demonstration of how mass-proxy scatter flattens observable–mass slopes and inflates apparent scatter.
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Proposed solution to break triaxiality and non-thermal pressure degeneracies.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Steep high-mass tail driving Eddington-like selection bias.
- [Photometric redshift estimation and calibration](../concepts/photometric-redshifts.md) — Identified as a primary observational systematic in WL background galaxy selection.
- [AGN/supernova baryonic feedback on matter power & profiles](../concepts/baryonic-feedback.md) — Discussed as a gas-physics ingredient affecting ICM temperature structure and simulated HE scatter.
- [Navarro-Frenk-White (NFW) density profile](../concepts/nfw-profile.md) — Standard profile assumed in deprojected WL mass fits, contributing $\sim 5\text{--}10$ per cent bias when spherical symmetry is violated.
- [Bayesian hierarchical modeling, MCMC, and SBI](../concepts/bayesian-inference.md) — Latent-variable regression framework used to separate measurement error, intrinsic scatter, and selection effects.

## Limitations & Caveats
- **Under-estimated X-ray statistical errors:** Formal statistical uncertainties on HE masses ($\sim 10\text{--}15$ per cent) may be under-estimated relative to actual inter-group discrepancies ($\sim 30\text{--}45$ per cent), which could inflate the inferred $\sigma_\mathrm{HE}$.[^raw]
- **Unresolved absolute bias:** Because independent WL and HE analyses of the same clusters differ by up to $\sim 40$ per cent, the absolute relative bias between WL and HE masses cannot be pinned down cleanly.[^raw]
- **Simulation comparison limitations:** Simulated clusters (RA12) are not strictly representative of the observed samples' dynamical/morphological selection, and simulated WL/HE masses were evaluated within the true $r_{500}^\mathrm{Tr}$ rather than proxy-derived $r_{500}^\mathrm{WL}$ or $r_{500}^\mathrm{HE}$.[^raw]
- **Hydrodynamical scheme dependence:** SPH and AMR simulations predict different levels of cold-clump mixing and temperature inhomogeneity, making theoretical HE bias and scatter predictions sensitive to sub-grid cooling, conduction, and feedback prescriptions.[^raw]
- **Gaussian true-mass approximation:** The latent true-mass distribution is approximated as log-normal ($\mathcal{N}(\mu_Z, \sigma_Z)$), which fits signal-selected samples well but relies on steepness at both mass ends.[^raw]

## Key Figures
- `fig_M500_CCCP_vs_WTG.pdf` — Comparison of $M_{500}$ weak lensing mass estimates between CCCP and WTG.[^raw]
- `fig_RA12_MHE_MWL.pdf` — Hydrostatic vs. weak lensing mass relation in the RA12 simulated cluster sample.[^raw]
- `fig_RA12_MWL_MHE.pdf` — Weak lensing vs. hydrostatic mass relation in the RA12 simulated cluster sample.[^raw]
- `fig_RA12_MWL_MHE_bin_MTr.pdf` — Binned $M^\mathrm{WL}/M^\mathrm{HE}$ ratio as a function of true mass $M^\mathrm{Tr}$ in RA12.[^raw]
- `fig_RA12_bias_MHE.pdf` — Mass ratio bias trend as a function of hydrostatic mass $M^\mathrm{HE}$ in RA12.[^raw]
- `fig_RA12_bias_MTr.pdf` — Mass ratio bias trend as a function of true mass $M^\mathrm{Tr}$ in RA12.[^raw]
- `fig_RA12_bias_MWL.pdf` — Mass ratio bias trend as a function of weak lensing mass $M^\mathrm{WL}$ in RA12.[^raw]
- `fig_cccp_MHErWL_MWLrWL.pdf` — Hydrostatic vs. weak lensing masses measured within $r_{500}^\mathrm{WL}$ for the CCCP sample.[^raw]
- `fig_cccp_MWLrWL_MHErWL.pdf` — Weak lensing vs. hydrostatic masses measured within $r_{500}^\mathrm{WL}$ for the CCCP sample.[^raw]
- `fig_cccp_alphaHE_histo.pdf` — Posterior distribution of the hydrostatic mass bias parameter $\alpha_\mathrm{HE}$ for CCCP.[^raw]
- `fig_cccp_alphaHE_histo_ratio.pdf` — Posterior distribution of the HE-to-WL mass ratio bias for CCCP.[^raw]
- `fig_cccp_bias_MHErWL.pdf` — Observed $M^\mathrm{WL}/M^\mathrm{HE}$ mass ratio binned by $M^\mathrm{HE}$ within $r_{500}^\mathrm{WL}$ for CCCP.[^raw]
- `fig_cccp_bias_MWLrWL.pdf` — Observed $M^\mathrm{WL}/M^\mathrm{HE}$ mass ratio binned by $M^\mathrm{WL}$ within $r_{500}^\mathrm{WL}$ for CCCP.[^raw]
- `fig_cccp_sigmaHE_alphaHE.pdf` — Joint posterior constraints on $\sigma_\mathrm{HE}$ and $\alpha_\mathrm{HE}$ for the CCCP sample.[^raw]
- `fig_cccp_sigmaHE_histo.pdf` — Posterior distribution of the intrinsic hydrostatic mass scatter $\sigma_\mathrm{HE}$ for CCCP.[^raw]

[^raw]: Mauro Sereno (2015). "Comparing Masses in Literature (CoMaLit) - I. Bias and scatter in weak lensing and X-ray mass estimates of clusters." 2015MNRAS.450.3633S.
