---
type: Source
title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model"
description: "Joint 3x2pt cosmological analysis of HSC-Y3 weak lensing and SDSS DR11 galaxy clustering on large scales using the minimal linear bias model, yielding S_8 = 0.775^{+0.043}_{-0.038} in flat LambdaCDM."
tags: ["cosmology", "3x2pt", "weak-lensing"]
aliases: ["2023PhRvD.108l3521S", "2304.00705"]
bibcode: "2023PhRvD.108l3521S"
arxiv: "2304.00705"
doi: "10.1103/PhysRevD.108.123521"
year: 2023
first_author: "Sugiyama, Sunao"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.108l3521S"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.108l3521S"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model"
    author: "human:sugiyama"
    last_modified: "2023-01-01T00:00:00Z"
---

# Sugiyama (2023): Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model

## Summary
This paper presents a blind joint cosmological analysis of three two-point correlation functions ($3\times 2\mathrm{pt}$) combining Year 3 Hyper Suprime-Cam ([HSC-Y3](../entities/hsc-y3.md)) imaging data covering approximately $416~\mathrm{deg}^2$ with [SDSS](../entities/sdss.md) DR11 spectroscopic galaxies spanning $0.15 \le z \le 0.70$.[^raw] The SDSS lens galaxies are divided into three luminosity-cut, nearly volume-limited redshift samples (LOWZ, CMASS1, and CMASS2), for which the projected galaxy auto-correlation function $w_{\rm p}(R)$ and galaxy-galaxy weak lensing excess surface mass density $\Delta\Sigma(R)$ are measured, and combined with cosmic shear correlation functions $\xi_{\pm}(\vartheta)$ of HSC-Y3 source galaxies.[^raw]

To obtain robust cosmological constraints in a flat $\Lambda$CDM model without sensitivity to small-scale baryonic or nonlinear galaxy bias physics, the analysis adopts the minimal bias model on conservative large-scale cuts: $R > 12~h^{-1}\mathrm{Mpc}$ for $\Delta\Sigma(R)$ and $R > 8~h^{-1}\mathrm{Mpc}$ for $w_{\rm p}(R)$.[^raw] A nuisance parameter $\Delta z_{\rm ph}$ is included to marginalize over potential residual bias in the mean photometric redshift of the HSC-Y3 source galaxies, alongside systematics parameters for shear, magnification bias, PSF leakage, and intrinsic alignments.[^raw]

The baseline $3\times 2\mathrm{pt}$ analysis yields $S_8 = 0.775_{-0.038}^{+0.043}$ ($68\%$ credible interval), which is consistent with [Planck](../entities/planck.md) 2018 constraints within its relatively broad uncertainty, and passes internal consistency tests across lens redshift bins, sky regions, photo-$z$ codes, and systematics priors.[^raw] The results are also statistically consistent with the companion small-scale $3\times 2\mathrm{pt}$ analysis of Miyatake et al. (2023), which uses an emulator-based halo model down to $R > 3~h^{-1}\mathrm{Mpc}$ and $2~h^{-1}\mathrm{Mpc}$ for $\Delta\Sigma$ and $w_{\rm p}$, respectively.[^raw]

## Key Claims & Measurements
- **Baseline $3\times 2\mathrm{pt}$ flat $\Lambda$CDM constraint** (with informative photo-$z$ shift prior $\Pi(\Delta z_{\rm ph}) = \mathcal{N}(-0.05, 0.09)$): $S_8 = 0.775_{-0.038}^{+0.043}$ ($\text{MAP} = 0.808$, $\text{mean} = 0.777$), $\Omega_{\rm m} = 0.401_{-0.064}^{+0.056}$, and $\sigma_8 = 0.666_{-0.051}^{+0.069}$.[^raw]
- **$2\times 2\mathrm{pt}$ ($w_{\rm p} + \Delta\Sigma$) constraint** (same $\Delta z_{\rm ph}$ prior): $S_8 = 0.837_{-0.056}^{+0.057}$, $\Omega_{\rm m} = 0.408_{-0.091}^{+0.053}$, and $\sigma_8 = 0.713_{-0.068}^{+0.105}$.[^raw]
- **Cosmic shear-only ($\xi_{\pm}$) constraint** (same $\Delta z_{\rm ph}$ prior): $S_8 = 0.739_{-0.040}^{+0.043}$, $\Omega_{\rm m} = 0.385_{-0.092}^{+0.103}$, and $\sigma_8 = 0.629_{-0.068}^{+0.114}$.[^raw]
- **Sensitivity to $\Delta z_{\rm ph}$ prior**: Using an uninformative flat prior $\Delta z_{\rm ph} \sim \mathcal{U}(-1, 1)$ gives $S_8 = 0.802_{-0.061}^{+0.059}$; using $\Pi(\Delta z_{\rm ph}) = \mathcal{N}(0, 0.1)$ gives $S_8 = 0.802_{-0.043}^{+0.042}$; fixing photo-$z$ error to zero yields $S_8 = 0.796_{-0.022}^{+0.021}$.[^raw]
- **Scale cuts for minimal bias validity**: $R > 12~h^{-1}\mathrm{Mpc}$ for $\Delta\Sigma(R)$ and $R > 8~h^{-1}\mathrm{Mpc}$ for $w_{\rm p}(R)$; restricting $R_{\rm max} = 30~h^{-1}\mathrm{Mpc}$ gives $S_8 = 0.775_{-0.039}^{+0.040}$.[^raw]
- **Alternative photo-$z$ catalogs**: Replacing the fiducial photo-$z$ with `DEmPz & WX`, `Mizuki`, and `DNNz` yields $S_8 = 0.763_{-0.035}^{+0.042}$, $0.772_{-0.032}^{+0.036}$, and $0.796_{-0.045}^{+0.050}$, respectively.[^raw]
- **Regional consistency**: Across the six HSC-Y3 Wide fields (XMM $\sim 33~\mathrm{deg}^2$, GAMA15H $\sim 41~\mathrm{deg}^2$, HECTOMAP $\sim 43~\mathrm{deg}^2$, GAMA09H $\sim 78~\mathrm{deg}^2$, VVDS $\sim 96~\mathrm{deg}^2$, WIDE12H $\sim 121~\mathrm{deg}^2$), $S_8$ ranges from $0.711_{-0.074}^{+0.072}$ (XMM) to $0.798_{-0.066}^{+0.067}$ (HECTOMAP and VVDS), consistent with statistical expectations.[^raw]
- **Sampler validation**: Parameter posteriors from [MultiNest](../entities/multinest.md) pass `nestcheck` bootstrap convergence diagnostics and agree closely with a standard Metropolis MCMC sampler.[^raw]

## Key Equations & Formalism
- **Minimal bias galaxy auto-correlation function**:
  $$\xi_{\rm gg}(r) = b_1^2 \xi_{\rm mm}^{\rm NL}(r)$$
  where $b_1$ is the linear galaxy bias parameter and $\xi_{\rm mm}^{\rm NL}(r)$ is the nonlinear matter correlation function, projected along the line of sight to model $w_{\rm p}(R)$.[^raw]
- **Minimal bias galaxy-matter cross-correlation function**:
  $$\xi_{\rm gm}(r) = b_1 \xi_{\rm mm}^{\rm NL}(r)$$
  whose line-of-sight projection models the galaxy-galaxy weak lensing signal $\Delta\Sigma(R)$, breaking the degeneracy between $b_1$ and $\xi_{\rm mm}^{\rm NL}$ when combined with $\xi_{\rm gg}(r)$.[^raw]
- **Structure clustering amplitude parameter**:
  $$S_8 \equiv \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8~h^{-1}\mathrm{Mpc}$ scales today and $\Omega_{\rm m}$ is the total matter density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing clustering amplitude $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter today | dimensionless |
| $\sigma_8$ | Linear matter rms fluctuation in $8~h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $b_1$ | Linear galaxy bias parameter | dimensionless |
| $\xi_{\rm gg}(r)$ | 3D galaxy auto-correlation function | dimensionless |
| $\xi_{\rm gm}(r)$ | 3D galaxy-matter cross-correlation function | dimensionless |
| $\xi_{\rm mm}^{\rm NL}(r)$ | 3D nonlinear matter auto-correlation function | dimensionless |
| $w_{\rm p}(R)$ | Projected galaxy correlation function | $h^{-1}\mathrm{Mpc}$ |
| $\Delta\Sigma(R)$ | Galaxy-galaxy weak lensing excess surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\xi_{\pm}(\vartheta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $\Delta z_{\rm ph}$ | Residual shift in mean source photometric redshift | dimensionless |
| $A_{\rm IA}$ | Intrinsic alignment amplitude parameter | dimensionless |
| $\alpha_{\rm psf}, \beta_{\rm psf}$ | PSF leakage and residual modeling error parameters | dimensionless |
| $R_{\rm max}$ | Maximum comoving transverse separation scale cut | $h^{-1}\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [HSC-Y3](../entities/hsc-y3.md) — S19a galaxy shape catalog processed with `hscPipe v7` (covering $416~\mathrm{deg}^2$ after $B$-mode cuts from an initial $433~\mathrm{deg}^2$ footprint of $>35$ million galaxies with $i < 24.5$) and photometric redshift catalogs (`DEmPz`, `Mizuki`, `DNNz`).[^raw]
- [SDSS](../entities/sdss.md) — DR11 spectroscopic lens galaxies over $0.15 \le z \le 0.70$, split into LOWZ, CMASS1, and CMASS2 luminosity-cut samples.[^raw]
- [MultiNest](../entities/multinest.md) — Nested sampling engine used for Bayesian parameter inference, cross-checked with `nestcheck` and Metropolis MCMC.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Wide-field prime focus camera on the Subaru Telescope conducting the HSC SSP survey ($1.77~\mathrm{deg}^2$ FoV, median $i$-band seeing $0.6''$).
- [HSC-Y3](../entities/hsc-y3.md) — Year 3 weak lensing shape and photo-$z$ catalogs used for $\Delta\Sigma(R)$ and $\xi_{\pm}(\vartheta)$.
- [Subaru Telescope](../entities/subaru.md) — 8.2m telescope hosting HSC.
- [SDSS](../entities/sdss.md) — Source of DR11 spectroscopic lens galaxies for $w_{\rm p}(R)$ and $\Delta\Sigma(R)$.
- [Planck](../entities/planck.md) — CMB reference dataset used for $S_8$ comparison and fixed-$n_{\rm s}, \omega_{\rm cdm}$ consistency test.
- [MultiNest](../entities/multinest.md) — Nested sampling software used for posterior estimation.

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Measured via $\xi_{\pm}(\vartheta)$ on HSC-Y3 source galaxies and combined with $2\times 2\mathrm{pt}$.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy weak lensing signal $\Delta\Sigma(R)$ around SDSS lenses on $R > 12~h^{-1}\mathrm{Mpc}$.
- [S8 Tension](../concepts/s8-tension.md) — Motivation for the analysis and comparison of $S_8 = 0.775_{-0.038}^{+0.043}$ against Planck 2018.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Marginalized via $\Delta z_{\rm ph}$ with conservative informative priors and tested across `DEmPz`, `Mizuki`, and `DNNz`.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modeled via $A_{\rm IA}$ and tested under no-IA ($A_{\rm IA}=0$) and extreme-IA ($A_{\rm IA}=5$) variations.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Modeled via $\alpha_{\rm psf}$ and $\beta_{\rm psf}$ nuisance parameters in cosmic shear.
- [Halo Model](../concepts/halo-model.md) — Contrasted with the companion small-scale emulator-based halo model analysis of Miyatake et al. (2023).
- [Assembly Bias](../concepts/assembly-bias.md) — Highlighted as a potential small-scale systematic avoided by the large-scale minimal bias model.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Blind posterior estimation with MultiNest, prior sensitivity checks, and `nestcheck` validation.

## Limitations & Caveats
- The minimal bias model ($\xi_{\rm gg} = b_1^2 \xi_{\rm mm}^{\rm NL}$, $\xi_{\rm gm} = b_1 \xi_{\rm mm}^{\rm NL}$) breaks down on small scales where scale-dependent nonlinear galaxy bias and baryonic physics become important, requiring conservative scale cuts ($R > 12$ and $8~h^{-1}\mathrm{Mpc}$) that increase parameter uncertainties.[^raw]
- The credible interval on $S_8$ ($0.775_{-0.038}^{+0.043}$) remains relatively wide due to both the large-scale cuts and marginalization over the conservative residual photo-$z$ shift prior $\Delta z_{\rm ph}$ for $z \gtrsim 0.7$ source galaxies.[^raw]
- Posterior projection effects are indicated by offsets between the marginalized 1D mode and the noisy chain MAP estimate (e.g., $\text{mode} = 0.775$ vs. $\text{MAP} = 0.808$ for $S_8$ in the baseline $3\times 2\mathrm{pt}$ chain).[^raw]

## Key Figures
- `S8_diff_b2_dempz.pdf` — Comparison of $S_8$ differences across model/data variants.[^raw]
- `S8diff_large_small_scale_analyses_b2_dempz_assembly_bias.pdf` — Comparison of $S_8$ between large-scale minimal bias and small-scale halo-model analyses in the presence of assembly bias.[^raw]
- `comparison_external_Ommsigma8S8-revised-legend.pdf` — Comparison of $(\Omega_{\rm m}, \sigma_8, S_8)$ constraints with external cosmological probes.[^raw]
- `corner_3x2pt_pUN_Ommsigma8S8dpz_b2_dempz.pdf` — Baseline $3\times 2\mathrm{pt}$, $2\times 2\mathrm{pt}$, and cosmic shear marginalized posterior distributions.[^raw]
- `corner_3x2ptwolenssamples_Ommsigma8S8_b2_dempz.pdf` — $3\times 2\mathrm{pt}$ cosmological constraints when removing each single lens redshift bin.[^raw]
- `corner_2x2ptwolensample_Ommsigma8S8_b2_dempz.pdf` — $2\times 2\mathrm{pt}$ cosmological constraints when removing each single lens redshift bin.[^raw]
- `corner_3x2ptnuisance1_Ommsigma8S8_b2_dempz.pdf` — $3\times 2\mathrm{pt}$ constraints when fixing individual nuisance parameters to zero.[^raw]
- `corner_3x2ptnuisance2_Ommsigma8S8_b2_dempz.pdf` — Constraints when fixing cosmic shear nuisance parameters ($\alpha_{\rm psf}, \beta_{\rm psf}$, $A_{\rm IA}$).[^raw]
- `corner_2cosmo_Ommsigma8S8_b2_dempz.pdf` — Constraints with $n_{\rm s}$, $\omega_{\rm cdm}$, and $\omega_{\rm b}$ fixed to Planck/BBN best-fit values.[^raw]
- `corner_3x2pt2x2ptcs_Ommsigma8S8_b2_dempz.pdf` — Joint comparison of $3\times 2\mathrm{pt}$, $2\times 2\mathrm{pt}$, and cosmic shear posteriors.[^raw]
- `corner_3x2pt2x2ptxipm_full_b2_dempz.pdf` — Full parameter corner plot comparing $3\times 2\mathrm{pt}$, $2\times 2\mathrm{pt}$, and cosmic shear.[^raw]
- `corner_dpz-0.20_smallscalecalib_3x2pt_mock.pdf` — Mock validation test with $\Delta z_{\rm ph} = -0.20$ and small-scale calibration.[^raw]
- `gof_3x2pt_b2_dempz.pdf` — Goodness-of-fit evaluation for the baseline $3\times 2\mathrm{pt}$ analysis.[^raw]
- `nestcheck_3x2pt_b2_dempz.png` — `nestcheck` posterior volume and bootstrap convergence diagnostics for the baseline MultiNest chain.[^raw]
- `multinest_vs_metropolist.pdf` — Posterior comparison between MultiNest nested sampling and standard Metropolis MCMC.[^raw]

[^raw]: Sugiyama, Sunao (2023). "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model." 2023PhRvD.108l3521S.
