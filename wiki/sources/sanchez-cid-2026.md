---
type: Source
title: "Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework"
description: "Design and validation of the DES Year 6 analysis pipeline for cosmic shear, 2x2pt, and 3x2pt cosmological constraints in LCDM and wCDM."
tags: ["cosmology", "weak-lensing", "galaxy-clustering", "3x2pt", "des-y6"]
aliases: ["2026PhRvD.114f3506S", "2601.14859"]
bibcode: "2026PhRvD.114f3506S"
arxiv: "2601.14859"
doi: "10.48550/arXiv.2601.14859"
year: 2026
first_author: "Sanchez-Cid, D."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026PhRvD.114f3506S"
sources:
  - id: "raw"
    resource: "../../raw/2026PhRvD.114f3506S"
    title: "Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework"
    author: "human:sanchez-cid"
    last_modified: "2026-01-01T00:00:00Z"
---

# Sanchez-Cid (2026): Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework

## Summary
This paper presents and validates the cosmological analysis methodology for the [Dark Energy Survey (DES)](../entities/des.md) [DES Year 6](../entities/des-y6.md) weak lensing and galaxy clustering data set.[^raw] It establishes the pipeline for three two-point correlation function (2PCF) probes constructed from tomographic source and lens galaxy samples: [Cosmic Shear](../concepts/cosmic-shear.md) (source shape–shape correlations), $2\times 2$pt (galaxy clustering plus galaxy–galaxy lensing), and the joint $3\times 2$pt analysis, evaluated in both $\Lambda$CDM and $w$CDM cosmologies.[^raw]

The framework addresses key theoretical and observational systematics, including [Baryonic Feedback](../concepts/baryonic-feedback.md), linear and non-linear galaxy bias, [Intrinsic Alignments](../concepts/intrinsic-alignments.md) (IA), [Photometric Redshifts](../concepts/photometric-redshifts.md), and [Covariance Estimation](../concepts/covariance-estimation.md).[^raw] Scale cuts are applied in regimes where theoretical modeling becomes unreliable, and the pipeline is validated on mock data and simulations to confirm unbiased cosmological constraints while accounting for posterior projection effects.[^raw]

The appendices of the provided text detail specific methodological choices and validation tests: updated IA priors to mitigate projection effects, the negligible impact of incorporating correlations between multiplicative shear bias $m$ and source redshift-distribution modes $u_s$, an investigation of extending angular scales from $250\text{ arcmin}$ to $1000\text{ arcmin}$, and a characterization of noise-induced scatter in maximum a posteriori (MAP) parameter estimation.[^raw]

## Key Claims & Measurements
- The validated analysis delivers pipelines for [Cosmic Shear](../concepts/cosmic-shear.md), $2\times 2$pt, and $3\times 2$pt in $\Lambda$CDM and $w$CDM, together with fiducial scale cuts, theoretical systematic prescriptions, and a theoretical signal covariance.[^raw]
- Relative to [DES Year 3](../entities/des-y3.md), the IA pivot redshift is lowered from $z_{\rm piv} = 0.62$ to $z_{\rm piv} = 0.3$, with fiducial IA amplitudes translated from $(A_1 = 0.12, A_2 = -0.3)$ at $z_{\rm piv} = 0.62$ to $(A_1 = 0.13, A_2 = -0.2)$ at $z_{\rm piv} = 0.3$ to preserve the physical IA amplitude across redshifts.[^raw]
- The flat priors on IA amplitudes $A_1$ and $A_2$ are narrowed from $[-5, 5]$ (with a lower bound on $A_1$ at $-1$), and the flat priors on the redshift evolution parameters $\eta_1$ and $\eta_2$ are replaced with wide Gaussian priors $\mathcal{N}(0, 3)$ to reduce posterior projection effects without degrading cosmological constraining power.[^raw]
- Including correlations between multiplicative shear-bias parameters $m$ and source redshift-distribution modes $u_s$ in the fiducial $3\times 2$pt analysis yields negligible shifts in cosmological posteriors and only minor changes in signal-to-noise ratio (SNR).[^raw]
- Extending cosmic shear angular scales beyond the fiducial $250\text{ arcmin}$ (20 bins) by adding six bins up to $1000\text{ arcmin}$ increases the noiseless mock SNR from $50.5$ to $68.3$, but yields statistically consistent parameter error bars ($\sim 9\%$ worse uncertainty on matter abundance and $\sim 5\%$ tighter uncertainty on $S_8$, consistent with sampling variance).[^raw]
- In MAP estimation tests across 10 Gaussian noise realizations using an approximate $3\times 2$pt pipeline with [Nautilus](../entities/nautilus.md) chains and $N = 20$ optimizer searches per realization, the two-step optimization reliably improves the maximum posterior value (with Powell in **SciPy** (`entities/scipy`, candidate) via [CosmoSIS](../entities/cosmosis.md) and **MINUIT** (`entities/minuit`, candidate) performing comparably, and **bobyqa** (`entities/bobyqa`, candidate) slightly less optimally), but MAP parameter values exhibit significant scatter around the input truth due to random noise realizations.[^raw]

## Key Equations & Formalism
*(Note: The middle methodology sections containing the primary 2PCF, lensing, and clustering equations were truncated in the provided excerpt; only the explicit mathematical parameterizations present in the available text are recorded here.)*

- Intrinsic alignment redshift-evolution priors:
  $$\eta_1, \eta_2 \sim \mathcal{N}(0, 3), \quad z_{\rm piv} = 0.3$$
  where $\eta_1$ and $\eta_2$ govern the redshift evolution of the IA amplitudes $A_1$ and $A_2$ around the updated pivot redshift $z_{\rm piv} = 0.3$ (with lower bound $A_1 \ge -1$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Clustering amplitude parameter | dimensionless |
| $z_{\rm piv}$ | Pivot redshift for intrinsic alignment evolution | dimensionless ($0.3$ fiducial) |
| $A_1, A_2$ | Intrinsic alignment model amplitudes | dimensionless |
| $\eta_1, \eta_2$ | Intrinsic alignment redshift-evolution power-law parameters | dimensionless |
| $m$ | Multiplicative shear-bias parameters | dimensionless |
| $u_s$ | Source redshift-distribution $n(z)$ modes | dimensionless |
| $n(z)$ | Galaxy redshift distribution | $\text{redshift}^{-1}$ |

## Data, Mocks & Tools Used
- [DES Year 6](../entities/des-y6.md) — Target survey data set for the $3\times 2$pt cosmological analysis framework.[^raw]
- [DES Year 3](../entities/des-y3.md) — Reference for prior IA constraints ($A_1 = 0.12$, $A_2 = -0.3$ at $z_{\rm piv} = 0.62$) updated in this work.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation framework hosting the `maxlike` sampler used for MAP searches.[^raw]
- [Nautilus](../entities/nautilus.md) — Nested/importance sampler used to generate chains and top-$N$ starting guesses for MAP optimization tests.[^raw]
- **SciPy** (`entities/scipy`, candidate) — Provides the fiducial Powell optimization algorithm used in [CosmoSIS](../entities/cosmosis.md) MAP searches.[^raw]
- **MINUIT** (`entities/minuit`, candidate) — Alternative optimizer tested for MAP estimation (up to 1000 iterations, tolerance 0.05).[^raw]
- **bobyqa** (`entities/bobyqa`, candidate) — Alternative derivative-free optimizer tested for MAP estimation (up to 5000 iterations, tolerance 0.05).[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Collaboration and optical imaging survey conducting the Year 6 analysis.
- [DES Year 6](../entities/des-y6.md) — Primary data set for which the weak lensing and galaxy clustering framework is built.
- [DES Year 3](../entities/des-y3.md) — Previous DES release whose IA constraints inform the updated fiducial values.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future galaxy survey for which this methodology lays groundwork.
- [KiDS](../entities/kids.md) — External weak lensing survey referenced for IA projection-effect comparisons and KiDS-1000 MAP optimization tests.
- [CosmoSIS](../entities/cosmosis.md) — Inference software used for likelihood evaluation and MAP optimization.
- [Cardinal](../entities/cardinal.md) — Mock catalog referenced in available figure filenames (`cardinal_paper.pdf`).
- [Nautilus](../entities/nautilus.md) — Sampler used in MAP validation tests.
- **SciPy** (`entities/scipy`, candidate) — Scientific Python library providing the Powell optimizer.
- **MINUIT** (`entities/minuit`, candidate) — Function minimization package benchmarked for MAP searches.
- **bobyqa** (`entities/bobyqa`, candidate) — Bound-constrained optimizer benchmarked for MAP searches.

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Auto-correlation of source galaxy shapes; one of the three 2PCFs in $3\times 2$pt.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical shear systematic whose pivot redshift and priors ($A_1, A_2, \eta_1, \eta_2$) are updated to curb projection effects.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale theoretical uncertainty mitigated via scale cuts.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source and lens redshift uncertainties, modeled via $n(z)$ modes $u_s$ (and shift/stretch parameters in the fast approximate pipeline).
- [Covariance Estimation](../concepts/covariance-estimation.md) — Theoretical signal covariance delivered as part of the analysis framework.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Pipeline validated for both $\Lambda$CDM and $w$CDM dark energy scenarios.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Posterior sampling, prior-volume projection effects, and two-step MAP optimization in high-dimensional parameter spaces.

## Limitations & Caveats
- Scale cuts are required to remove small angular scales where theoretical modeling of [Baryonic Feedback](../concepts/baryonic-feedback.md) and non-linearities becomes unreliable.[^raw]
- Posterior projection effects in high-dimensional parameter spaces can bias or concentrate marginalized posteriors (e.g., at prior boundaries of IA parameters) and must be accounted for during pipeline validation.[^raw]
- MAP parameter estimates in noisy $3\times 2$pt data exhibit significant scatter around the true input parameters across local maxima, meaning MAP parameters reliably yield a good fit to the data realization but are not reliable point estimators of the true underlying cosmology.[^raw]
- The fast approximate $3\times 2$pt pipeline used to test MAP estimation assumes $\Lambda$CDM, linear galaxy bias, an Eisenstein & Hu linear matter power spectrum, shift/stretch photo-$z$ nuisance parameters instead of mode projection, and pre-finalization angular scales.[^raw]

## Key Figures
- `3x2pt_cosmo.pdf` — Posterior distributions of cosmological parameters from the fiducial $3\times 2$pt analysis comparing results with (black) and without (salmon) correlations between multiplicative shear bias $m$ and source $n(z)$ modes $u_s$.[^raw]
- `1x2pt_tatt_simulated_IApriors.pdf` — Available in raw figures (caption in truncated middle sections).
- `3x2pt_subset_ml4.pdf` — Available in raw figures (caption in truncated middle sections).
- `Flowchart_scale_cuts_v2.pdf` — Available in raw figures (caption in truncated middle sections).
- `NLAshear_cuts_validation.pdf` — Available in raw figures (caption in truncated middle sections).
- `Nautilus_vs_Polychord.pdf` — Available in raw figures (caption in truncated middle sections).
- `TATTshear_cuts_validation.pdf` — Available in raw figures (caption in truncated middle sections).
- `bta0p2_allprobes.pdf` — Available in raw figures (caption in truncated middle sections).
- `cardinal_paper.pdf` — Available in raw figures (caption in truncated middle sections).
- `cosmicshear_compressed.pdf` — Available in raw figures (caption in truncated middle sections).
- `covmat_robustness.pdf` — Available in raw figures (caption in truncated middle sections).
- `deltas8_projeffects_v2.pdf` — Available in raw figures (caption in truncated middle sections).
- `gammat_compressed.pdf` — Available in raw figures (caption in truncated middle sections).
- `lens_nz_and_source_kernel.pdf` — Available in raw figures (caption in truncated middle sections).
- `linear_cuts_validation.pdf` — Available in raw figures (caption in truncated middle sections).

[^raw]: Sanchez-Cid, D. (2026). "Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework." 2026PhRvD.114f3506S.
