---
type: Source
title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
description: "Blinded 3x2pt flat-LCDM cosmology analysis combining HSC-Y3 cosmic shear, galaxy-galaxy lensing, and SDSS DR11 projected clustering with Dark Emulator and an uninformative photo-z bias prior, yielding S_8 = 0.763^{+0.040}_{-0.036}."
tags: ["weak-lensing", "galaxy-clustering", "halo-model", "author-selection"]
author_selection: true
aliases: ["2023PhRvD.108l3517M", "2304.00704"]
bibcode: "2023PhRvD.108l3517M"
arxiv: "2304.00704"
doi: "10.48550/arXiv.2304.00704"
year: 2023
first_author: "Miyatake, Hironao"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.108l3517M"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.108l3517M"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake"
    last_modified: "2023-01-01T00:00:00Z"
---

# Miyatake (2023): Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model

## Summary
This paper presents cosmological parameter constraints from a blinded 3$\times$2pt joint analysis of cosmic shear correlations ($\xi_{\pm}(\vartheta)$), galaxy-galaxy weak lensing ($\Delta\Sigma(R)$), and projected galaxy clustering ($w_{\rm p}(R)$) measured from the Hyper Suprime-Cam three-year ([HSC-Y3](../entities/hsc-y3.md)) shape catalog and the Sloan Digital Sky Survey ([SDSS](../entities/sdss.md)) DR11 spectroscopic galaxy catalog.[^raw] The lens and clustering samples consist of luminosity-cut, nearly volume-limited SDSS galaxies in three spectroscopic redshift bins spanning $0.15 < z < 0.7$ (LOWZ, CMASS1, and CMASS2), paired with a single sample of roughly seven million HSC-Y3 source galaxies selected with photometric redshifts $z_{\rm ph} > 0.75$ over $416\,\mathrm{deg}^2$.[^raw]

To model $\Delta\Sigma(R)$ and $w_{\rm p}(R)$ down to quasi-nonlinear scales while marginalizing over the galaxy-halo connection, the authors combine [Dark Emulator](../entities/dark-emulator.md) with a halo occupation distribution (HOD) prescription.[^raw] In the baseline analysis, they adopt an uninformative flat prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$ on the residual photometric redshift bias of the HSC source galaxies and self-calibrate $\Delta z_{\rm ph}$ by comparing the relative $\Delta\Sigma$ amplitudes across the three lens redshift bins and $\xi_{\pm}$.[^raw] Under a flat $\Lambda$CDM model, the analysis constrains $S_8 = 0.763^{+0.040}_{-0.036}$, exhibiting an approximately $2.5\sigma$ tension with [Planck](../entities/planck.md) CMB results and hinting at a non-zero residual photo-$z$ bias suggesting the true mean redshift of $z \gtrsim 0.75$ HSC sources is higher than the original photo-$z$ estimates.[^raw]

## Key Claims & Measurements
- **Sample and detections:** Roughly seven million HSC-Y3 source galaxies ($z_{\rm ph} > 0.75$) over $416\,\mathrm{deg}^2$ yield an integrated signal-to-noise ratio $S/N \sim 24$ for $\Delta\Sigma(R)$ over $3 \le R/[h^{-1}{\rm Mpc}] \le 30$ across the three SDSS lens bins ($0.15 < z < 0.7$), and $S/N \sim 19$ for $\xi_{\pm}(\vartheta)$ over $8' \le \vartheta \le 50'$ ($\xi_+$) and $30' \le \vartheta \le 150'$ ($\xi_-$).[^raw]
- **Baseline flat-$\Lambda$CDM constraints:** $S_8 = \sigma_8(\Omega_{\rm m}/0.3)^{0.5} = 0.763^{+0.040}_{-0.036}$ (68% credible interval) and best-constrained parameter $S'_8 = \sigma_8(\Omega_{\rm m}/0.3)^{0.22} = 0.721 \pm 0.028$ ($\sim 4\%$ fractional precision).[^raw]
- **Photo-$z$ self-calibration:** With the uninformative flat prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$, the 3$\times$2pt data calibrate $\Delta z_{\rm ph}$ to $\sigma(\Delta z_{\rm ph}) \simeq 0.09$ and point toward a non-zero residual bias implying a higher true mean redshift for HSC sources at $z \gtrsim 0.75$.[^raw]
- **Tension with Planck:** The baseline $S_8$ constraint shows an approximately $2.5\sigma$ tension with the [Planck](../entities/planck.md) inferred $S_8$ value under $\Lambda$CDM.[^raw]
- **Internal consistency and systematics:** Results remain consistent across the six individual HSC-Y3 fields (XMM, GAMA15H, HECTOMAP, GAMA09H, VVDS, WIDE12H), upon dropping individual lens bins (LOWZ, CMASS1, CMASS2), when switching photo-$z$ codes (with `DNNz` giving the largest $S_8$ shift at $\sim 0.5\sigma$, $S_8 = 0.784^{+0.042}_{-0.040}$), and under variations of star weights, off-centering ($S_8 = 0.767^{+0.037}_{-0.032}$), and incompleteness ($S_8 = 0.776^{+0.032}_{-0.037}$).[^raw]
- **Post-unblinding prior and sampler checks:** Widening the multiplicative shear prior to $\sigma(\Delta m) = 0.1$ ($S_8 = 0.765^{+0.036}_{-0.037}$) or changing the photo-$z$ prior to $\sigma(\Delta z_{\rm ph}) = 0.2$ ($S_8 = 0.768^{+0.032}_{-0.034}$) causes minimal change, and fixing all cosmological parameters except $\Omega_{\rm de}$ and $\ln(10^{10} A_{\rm s})$ to Planck values yields $S_8 = 0.756^{+0.031}_{-0.028}$ without removing the $\Delta z_{\rm ph}$ shift.[^raw] Comparing [MultiNest](../entities/multinest.md) against Metropolis MCMC shows only a $\sim 2\%$ difference in mode and 68% credible interval for $S_8$.[^raw]

## Key Equations & Formalism
- **Lensing amplitude parameter ($S_8$) and best-constrained parameter ($S'_8$):**
  $$S_8 = \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.5}, \qquad S'_8 = \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.22}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8\,h^{-1}\,{\rm Mpc}$ scales and $\Omega_{\rm m}$ is the present-day matter density parameter.[^raw]
- **Uninformative baseline prior on residual photo-$z$ bias:**
  $$\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$$
  where $\Delta z_{\rm ph}$ models a residual shift in the mean redshift of the single HSC source galaxy sample, compared against a Gaussian prior $\Pi(\Delta z_{\rm ph}) = \mathcal{N}(0, 0.1)$ in internal consistency checks.[^raw]
- **68% highest-density credible interval:**
  $$\int_{{\bf p}\in {\cal P}>{\cal P}_{68}}\mathrm{d}{\bf p}~ {\cal P}({\bf p}) = 0.68$$
  where ${\cal P}({\bf p})$ is the 1D or 2D marginalized posterior distribution and central values are quoted at the posterior mode ${\cal P}(p_{\rm mode}) = {\rm maximum}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_{\pm}(\vartheta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $\Delta\Sigma(R)$ | Galaxy-galaxy weak lensing excess surface mass density | projected separation $R$ |
| $w_{\rm p}(R)$ | Projected galaxy clustering correlation function | projected separation $R$ |
| $R$ | Projected comoving separation | $h^{-1}\,{\rm Mpc}$ |
| $\vartheta$ | Angular separation for cosmic shear | arcminutes |
| $\Delta z_{\rm ph}$ | Residual photometric redshift bias in mean source redshift | dimensionless |
| $\Delta m$ | Residual multiplicative shear calibration bias | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude at $8\,h^{-1}\,{\rm Mpc}$ | dimensionless |
| $S_8$ | Standard weak-lensing amplitude, $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $S'_8$ | Best-constrained amplitude, $\sigma_8(\Omega_{\rm m}/0.3)^{0.22}$ | dimensionless |
| $\ln(10^{10} A_{\rm s})$ | Log amplitude of primordial scalar perturbations | dimensionless |

## Data, Mocks & Tools Used
- [HSC-Y3](../entities/hsc-y3.md) — Three-year Subaru Hyper Suprime-Cam shape catalog (~7 million source galaxies with $z_{\rm ph} > 0.75$ over $416\,\mathrm{deg}^2$) used for $\xi_{\pm}$ and $\Delta\Sigma$ measurements.[^raw]
- [SDSS](../entities/sdss.md) — DR11 spectroscopic galaxy catalog divided into three luminosity-cut, nearly volume-limited bins ($0.15 < z < 0.7$: LOWZ, CMASS1, CMASS2) used as $w_{\rm p}$ tracers and $\Delta\Sigma$ lenses.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — $N$-body simulation-based emulator used to model halo mass functions, halo-matter, and halo-halo clustering down to quasi-nonlinear scales.[^raw]
- [MultiNest](../entities/multinest.md) — Nested sampling package used for cosmological parameter inference, validated with `nestcheck` and Metropolis MCMC.[^raw]

## Entities Mentioned
- [HSC-Y3](../entities/hsc-y3.md) — Primary weak-lensing imaging survey and source catalog.[^raw]
- [SDSS](../entities/sdss.md) — Spectroscopic galaxy survey providing lens and clustering samples.[^raw]
- [Planck](../entities/planck.md) — CMB reference dataset used for $S_8$ tension comparison and fixed-parameter tests.[^raw]
- [DES](../entities/des.md) — Stage-III weak-lensing survey cited in cosmological context.[^raw]
- [KiDS](../entities/kids.md) — Stage-III weak-lensing survey cited in cosmological context.[^raw]
- [COSMOS](../entities/cosmos.md) — 30-band photo-$z$ calibration sample referenced for faint-galaxy redshift calibration.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Emulation tool for halo clustering statistics.[^raw]

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Combined with Dark Emulator and an HOD prescription to model $w_{\rm p}(R)$ and $\Delta\Sigma(R)$ into quasi-nonlinear scales.[^raw]
- [Weak Lensing $\Delta\Sigma$](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy weak lensing observable measured across three SDSS redshift bins.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Halo statistical ingredient emulated by Dark Emulator.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Approximately $2.5\sigma$ discrepancy between HSC-Y3 3$\times$2pt and Planck $\Lambda$CDM constraints.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Discussed as a potential systematic effect in the galaxy-halo connection.[^raw]
- [Cosmic Shear ($\xi_{\pm}$)](../concepts/cosmic-shear.md) — Two-point shear correlations included in the 3$\times$2pt likelihood.[^raw]
- **Projected Galaxy Clustering ($w_{\rm p}$)** (`concepts/projected-galaxy-clustering`, candidate) — Auto-correlation of SDSS spectroscopic galaxies used to constrain galaxy bias.[^raw]
- **Photometric Redshift Self-Calibration** (`concepts/photometric-redshift-self-calibration`, candidate) — Jointly constraining $\Delta z_{\rm ph}$ using relative $\Delta\Sigma$ amplitudes across lens bins and $\xi_{\pm}$.[^raw]

## Limitations & Caveats
- The baseline $S_8$ precision is degraded relative to fixed-photo-$z$ analyses because the uninformative flat prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$ marginalizes over residual mean redshift errors, though $\sigma(\Delta m) = 0.1$ tests confirm photo-$z$ uncertainty dominates this degradation.[^raw]
- Fixing $\Delta z_{\rm ph}$ to zero ("no photo-$z$ error") significantly tightens credible intervals and shifts $S_8$ upward, demonstrating sensitivity to source redshift calibration at $z \gtrsim 0.75$.[^raw]
- Theoretical modeling relies on an HOD prescription for the galaxy-halo connection and must account for potential systematics such as off-centering, sample incompleteness, intrinsic alignments, PSF errors, and assembly bias.[^raw]

## Key Figures
- `corner_3x2pt2x2ptcs_dpzhodmode_Ommsigma8S8dpz_b2_dempz.pdf` — Posterior comparisons between baseline 3$\times$2pt, 2$\times$2pt$^\ast$, and cosmic shear$^\ast$ in $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and $\Delta z_{\rm ph}$.[^raw]
- `corner_3x2ptwolenssample_Ommsigma8S8_b2_dempz.pdf` — 3$\times$2pt internal consistency when excluding LOWZ, CMASS1, or CMASS2 lens samples.[^raw]
- `corner_2x2ptwolenssample_dpzhodmode_Ommsigma8S8_b2_dempz.pdf` — 2$\times$2pt$^\ast$ internal consistency when excluding individual lens samples.[^raw]
- `corner_3x2ptnuisance1_Ommsigma8S8_b2_dempz.pdf` — Impact of fixing photo-$z$ error, shear error, or magnification bias on cosmological constraints.[^raw]
- `corner_3x2ptnuisance2_Ommsigma8S8_b2_dempz.pdf` — Impact of no PSF error, no IA error, and extreme IA setups on cosmological constraints.[^raw]
- `corner_dpzN0prior_Ommsigma8S8_b2_dempz.pdf` — Comparison using a Gaussian photo-$z$ prior $\Pi(\Delta z_{\rm ph}) = \mathcal{N}(0, 0.1)$ for 3$\times$2pt$^\dagger$, 2$\times$2pt$^\dagger$, and cosmic shear$^\dagger$.[^raw]
- `corner_6fields_Ommsigma8S8_b2_dempz.pdf` — Consistency across the six individual HSC-Y3 fields (XMM, GAMA15H, HECTOMAP, GAMA09H, VVDS, WIDE12H).[^raw]
- `corner_wide_prior_Ommsigma8S8_b2_dempz.pdf` — Post-unblinding sensitivity to $\sigma(\Delta m) = 0.1$ and $\sigma(\Delta z_{\rm ph}) = 0.2$ priors.[^raw]
- `corner_2cosmo_Ommsigma8S8_b2_dempz.pdf` — Post-unblinding 2-parameter cosmology test varying only $\Omega_{\rm de}$ and $\ln(10^{10}A_{\rm s})$ with other parameters fixed to Planck.[^raw]
- `corner_3x2pt2x2ptxipm_full_b2_dempz.pdf` — Full posterior distribution of all sampled parameters in the baseline 3$\times$2pt analysis.[^raw]

[^raw]: Miyatake, Hironao (2023). "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model." 2023PhRvD.108l3517M.
