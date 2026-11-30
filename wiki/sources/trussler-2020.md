---
type: Source
title: "Both starvation and outflows drive galaxy quenching"
description: "Analysis of 80,000 local SDSS DR7 galaxies showing that both an extended phase of starvation and gas ejection via outflows are required to quench star formation across all stellar masses."
tags: ["galaxy-evolution", "galaxy-quenching", "stellar-metallicity"]
aliases: ["2020MNRAS.491.5406T", "1811.09283"]
bibcode: "2020MNRAS.491.5406T"
arxiv: "1811.09283"
doi: "10.1093/mnras/stz3286"
year: 2020
first_author: "Trussler, James"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.491.5406T"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.491.5406T"
    title: "Both starvation and outflows drive galaxy quenching"
    author: "human:trussler"
    last_modified: "2020-01-01T00:00:00Z"
---

# Trussler (2020): Both starvation and outflows drive galaxy quenching

## Summary
This paper investigates the primary physical mechanisms and timescales responsible for transforming star-forming galaxies into passive systems across cosmic time.[^raw] Building on the stellar-metallicity method pioneered by Peng et al. (2015), the authors analyse the mass-weighted stellar metallicities and stellar ages of 80,000 local galaxies in the spectroscopic sample of SDSS DR7 ($0.02 < z < 0.085$, median spectral $\mathrm{S/N} > 20$) derived with the spectral fitting code FIREFLY.[^raw] By comparing local passive galaxies against their high-redshift star-forming progenitors—and extending the analysis to local green valley galaxies—the authors use closed-box and leaky-box gas-regulator models to separate the roles of gas starvation (halting cold gas accretion) and outflows (gas ejection).[^raw]

The authors find that the mass-weighted stellar metallicity of passive galaxies is systematically higher than that of both local star-forming galaxies and their high-redshift star-forming progenitors at all stellar masses studied (down to $M_* = 10^{9}~\mathrm{M_\odot}$ and up to $M_* \sim 10^{11}~\mathrm{M_\odot}$).[^raw] This metallicity enhancement requires an extended phase of starvation during quenching across all masses, because halting pristine gas inflow removes dilution and drives rapid chemical enrichment.[^raw] However, simultaneously reproducing both the observed stellar metallicities and star formation rates of local passive galaxies requires gas ejection in addition to starvation, demonstrating that the combination of starvation and outflows drives galaxy quenching.[^raw]

## Key Claims & Measurements
- The study analyses 80,000 local galaxies drawn from the 930,000-galaxy SDSS DR7 spectroscopic sample, restricted to $0.02 < z < 0.085$ and median spectral $\mathrm{S/N} > 20$, with $V_{\mathrm{max}}$ completeness corrections extending the analysis down to $M_* = 10^{9}~\mathrm{M_\odot}$.[^raw]
- The mass-weighted stellar metallicity of passive galaxies is always higher than that of local star-forming galaxies of the same stellar mass, with the metallicity difference $\Delta Z_*$ largest at low masses and decreasing toward high masses while remaining significant at $M_* \sim 10^{11}~\mathrm{M_\odot}$.[^raw]
- Green valley galaxies exhibit stellar metallicities intermediate between star-forming and passive galaxies.[^raw]
- In closed-box models ($\lambda_{\mathrm{eff}} = 0$, pure starvation), reproducing passive galaxies yields a quenching duration of $2\text{--}3~\mathrm{Gyr}$ and an $e$-folding timescale $\tau_{\mathrm{q}}$ of $2\text{--}4~\mathrm{Gyr}$, after which a sudden ejective or heating mode must prevent further star formation.[^raw]
- In leaky-box models ($\lambda_{\mathrm{eff}} > 0$) that simultaneously match both $Z_*$ and SFR in local passive galaxies, the quenching duration is $5\text{--}7~\mathrm{Gyr}$ with a star-formation $e$-folding timescale of $\sim 1~\mathrm{Gyr}$.[^raw]
- The effective outflow mass-loading factor $\lambda_{\mathrm{eff}}$ decreases with increasing stellar mass: for $\log(M_*/\mathrm{M_\odot}) < 10.2$, gas is lost through winds at roughly $1\text{--}3$ times the rate at which gas is locked up into long-lived stars, whereas at high masses outflows become sub-dominant relative to starvation.[^raw]
- For local green valley galaxies, closed-box models yield quenching durations of $2\text{--}5~\mathrm{Gyr}$ and leaky-box models matching $Z_*$ and SFR yield $4\text{--}6.5~\mathrm{Gyr}$, with longer $e$-folding timescales ($1.5\text{--}2.5~\mathrm{Gyr}$) than passive galaxies ($\sim 1~\mathrm{Gyr}$), indicating slower quenching in the local Universe than at high redshift ($z \sim 1\text{--}2$).[^raw]
- Adopting a fiducial stellar return fraction $R = 0.425$, varying $R$ by $\pm 50\%$ changes the normalisation of the quenching timescale and $\lambda_{\mathrm{eff}}$ curves by $\sim 50\%$ (and $\sim 25\%$ for smaller variations), without significantly altering their shape.[^raw]

## Key Equations & Formalism
- Gas loss rate via galactic winds in the leaky-box gas-regulator model:
  $$\lambda_{\mathrm{eff}}\Psi$$
  where $\lambda_{\mathrm{eff}}$ is the effective outflow mass-loading factor and $\Psi$ is the star formation rate.[^raw]
- Gas lock-up rate into long-lived stars:
  $$(1 - R)\Psi$$
  where $R = 0.425$ is the fiducial stellar return fraction (also tested across $R \in [0.212, 0.637]$) and $\Psi$ is the star formation rate.[^raw]
- Solar metallicity convention adopted throughout the analysis:
  $$Z_\odot = 0.02$$
  used to express stellar metallicities and metallicity offsets.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $\mathrm{M_\odot}$ |
| $Z_*$ | Mass-weighted stellar metallicity | relative to $Z_\odot = 0.02$ |
| $\Delta Z_*$ | Stellar metallicity difference between passive/green valley and star-forming galaxies | relative to $Z_\odot$ or dex |
| $Z_\odot$ | Assumed solar metallicity | $0.02$ (dimensionless mass fraction) |
| $\lambda_{\mathrm{eff}}$ | Effective outflow mass-loading factor | dimensionless |
| $\Psi$ | Star formation rate (SFR) | $\mathrm{M_\odot\,yr^{-1}}$ |
| $R$ | Stellar return fraction | dimensionless ($0.425$ fiducial) |
| $\tau_{\mathrm{q}}$ | Quenching $e$-folding timescale for star formation | $\mathrm{Gyr}$ |
| $t_{\mathrm{quench}}$ | Total duration of the quenching phase | $\mathrm{Gyr}$ |
| $z_{\mathrm{q}}$ | Redshift at the onset of quenching | dimensionless |
| $V_{\mathrm{max}}$ | Maximum observable volume weighting for completeness correction | $\mathrm{Mpc}^3$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR7 spectroscopic galaxy sample (930,000 galaxies; 80,000 selected at $0.02 < z < 0.085$ and $\mathrm{S/N} > 20$) from the Main Galaxy Sample ($r < 17.77$) and Luminous Red Galaxy Sample ($r < 19.2$).[^raw]
- **FIREFLY** (`entities/firefly`, candidate) — $\chi^2$ minimisation full-spectral-fitting code used to derive mass-weighted and light-weighted stellar metallicities and stellar ages from SDSS spectra.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary spectroscopic dataset (SDSS DR7; also references prior SDSS DR4 analysis).[^raw]
- **FIREFLY** (`entities/firefly`, candidate) — spectral fitting code for stellar population parameters.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — central topic: distinguishing starvation, outflows/ejective feedback, halo quenching, and environmental strangulation across mass and redshift.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — discussed as an environmental quenching mechanism in clusters and a possible late-time ejective/heating process.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — stellar-driven outflows at low mass and AGN-driven ejective/heating feedback at high mass.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — noted in the context of galaxy bimodality between late-type star-forming and early-type passive galaxies.[^raw]

## Limitations & Caveats
- The SDSS DR7 single spectroscopic fibre captures only the central regions of galaxies; steep radial gradients in age and star formation in green valley galaxies may bias central measurements and contribute to inconsistencies between quenching timescales inferred from metallicity differences versus age differences.[^raw]
- The $z_\mathrm{q}$ onset of quenching and progenitor--descendant comparison rely on empirically inferred mass-weighted stellar ages and assumed high-redshift scaling relations for star-forming galaxies (gas fractions, star formation efficiency, and MZR redshift evolution).[^raw]
- The normalisation of inferred quenching timescales and effective mass-loading factors depends on the adopted stellar return fraction $R$ ($\sim 50\%$ shift for $\pm 50\%$ variations in $R$).[^raw]
- A high median spectral $\mathrm{S/N} > 20$ cut preferentially removes low-surface-brightness galaxies, though the authors note the main trends are insensitive to this threshold.[^raw]

## Key Figures
- `combined_mar_sgq.pdf` — Combined mass--age relation for star-forming, green valley, and passive (quenched) galaxies.[^raw]
- `combined_mzr_sgq.pdf` — Combined stellar mass--stellar metallicity relation for star-forming, green valley, and passive (quenched) galaxies.[^raw]
- `gvg_model_deltaZ_qt_lambda_0.pdf` — Green valley galaxy closed-box ($\lambda_{\mathrm{eff}} = 0$) model predictions for $\Delta Z_*$ and quenching timescale.[^raw]
- `gvg_model_deltaZ_qt_lambda_1.pdf` — Green valley galaxy leaky-box ($\lambda_{\mathrm{eff}} = 1$) model predictions for $\Delta Z_*$ and quenching timescale.[^raw]
- `gvg_model_molec_deltaZ_qt_lambda_0.pdf` — Green valley galaxy closed-box ($\lambda_{\mathrm{eff}} = 0$) model with molecular gas scaling relations.[^raw]
- `gvg_model_molec_qt_tau_variable_lambda.pdf` — Green valley galaxy leaky-box model with variable $\lambda_{\mathrm{eff}}$ and molecular gas scaling relations showing quenching duration and $\tau_{\mathrm{q}}$.[^raw]
- `gvg_model_qt_tau_variable_lambda.pdf` — Green valley galaxy leaky-box model with variable $\lambda_{\mathrm{eff}}$ showing quenching duration and $\tau_{\mathrm{q}}$.[^raw]
- `mzr_evolution.pdf` — Redshift evolution of the stellar mass--stellar metallicity relation.[^raw]
- `mzr_mar_gallazzi.pdf` — Comparison of stellar mass--stellar metallicity and mass--age relations with Gallazzi et al.[^raw]
- `mzr_progenitor.pdf` — Stellar mass--stellar metallicity relation comparing passive galaxies with their high-redshift star-forming progenitors.[^raw]
- `progenitor_mass_offsets.pdf` — Stellar mass offsets between passive galaxies and their star-forming progenitors.[^raw]
- `qg_model_deltaZ_qt_lambda_0.pdf` — Passive (quenched) galaxy closed-box ($\lambda_{\mathrm{eff}} = 0$) model predictions for $\Delta Z_*$ and quenching timescale.[^raw]
- `qg_model_deltaZ_qt_lambda_1.pdf` — Passive (quenched) galaxy leaky-box ($\lambda_{\mathrm{eff}} = 1$) model predictions for $\Delta Z_*$ and quenching timescale.[^raw]
- `qg_model_molec_deltaZ_qt_lambda_0.pdf` — Passive (quenched) galaxy closed-box ($\lambda_{\mathrm{eff}} = 0$) model with molecular gas scaling relations.[^raw]
- `qg_model_molec_qt_tau_variable_lambda.pdf` — Passive (quenched) galaxy leaky-box model with variable $\lambda_{\mathrm{eff}}$ and molecular gas scaling relations showing quenching duration and $\tau_{\mathrm{q}}$.[^raw]

[^raw]: Trussler, James (2020). "Both starvation and outflows drive galaxy quenching." 2020MNRAS.491.5406T.
