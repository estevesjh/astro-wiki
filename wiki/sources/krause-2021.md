---
type: Source
title: "Dark Energy Survey Year 3 Results: Multi-Probe Modeling Strategy and Validation"
description: "Describes and validates the theoretical modeling, nuisance parameterizations, and angular scale cuts for the DES Year 3 3x2pt weak lensing and galaxy clustering cosmological analysis."
tags: ["cosmology", "weak-lensing", "large-scale-structure"]
aliases: ["2021arXiv210513548K", "2105.13548"]
bibcode: "2021arXiv210513548K"
arxiv: "2105.13548"
doi: "10.48550/arXiv.2105.13548"
year: 2021
first_author: "Krause, E."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021arXiv210513548K"
sources:
  - id: "raw"
    resource: "../../raw/2021arXiv210513548K"
    title: "Dark Energy Survey Year 3 Results: Multi-Probe Modeling Strategy and Validation"
    author: "human:krause"
    last_modified: "2021-01-01T00:00:00Z"
---

# Krause (2021): Dark Energy Survey Year 3 Results: Multi-Probe Modeling Strategy and Validation

## Summary
This paper presents the cosmology and astrophysics modeling strategy and validation for the [DES Year 3](../entities/des-y3.md) joint weak lensing and galaxy clustering ($3\times2\mathrm{pt}$) analysis.[^raw] The authors establish a baseline analysis framework that balances model accuracy against statistical precision and computational cost, ensuring that theoretical modeling simplifications and uncertainties do not introduce significant systematic biases in cosmological parameter constraints.[^raw]

The modeling systematics mitigation strategy combines two main components: (1) modeling and marginalizing over systematic-error parameterizations—specifically the nonlinear matter power spectrum, [Galaxy Bias](../concepts/galaxy-bias.md), [Intrinsic Alignments](../concepts/intrinsic-alignments.md), lens magnification, and non-local contributions to [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md)—and (2) imposing angular scale cuts to exclude data points where unmodeled small-scale systematics are prevalent.[^raw] Through simulated likelihood analyses and cross-checks between independently developed modeling pipelines, the authors demonstrate that theoretical modeling systematics are insignificant for [DES Year 3](../entities/des-y3.md) [Cosmic Shear](../concepts/cosmic-shear.md), $2\times2\mathrm{pt}$, and $3\times2\mathrm{pt}$ analyses, as well as their combinations with external data.[^raw]

## Key Claims & Measurements
- Neglecting higher-order lensing effects (reduced shear and source clustering) in [DES Year 3](../entities/des-y3.md) $\Lambda\mathrm{CDM}$ analyses produces a two-dimensional parameter bias below $0.15\sigma_{2\mathrm{D}}$ across all analyses.[^raw]
- The source clustering and reduced shear test assumes unit linear source galaxy bias $b^i_{1,\mathrm{s}} = 1$ and data-estimated source magnification coefficients $C_\mathrm{s}^{1\cdots4} = (-1.17, -0.64, -0.55, 0.80)$, using a tree-level matter bispectrum with the linear matter power spectrum replaced by the nonlinear matter power spectrum.[^raw]
- The dominant systematics limiting the constraining power of the [DES Year 3](../entities/des-y3.md) baseline analyses are astrophysical effects in the nonlinear regime: nonlinear [Galaxy Bias](../concepts/galaxy-bias.md), [Baryonic Feedback](../concepts/baryonic-feedback.md) on the matter power spectrum, and non-local contributions from the one-halo and one-to-two halo transition regime to large-scale [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md).[^raw]
- Independently developed modeling pipelines were compared and found to be in excellent mutual agreement.[^raw]

## Key Equations & Formalism
*(Note: The middle sections of the paper containing the full theoretical formalism were truncated in the provided excerpt; only the parameters explicitly present in the excerpt are listed below.)*
- Higher-order lensing (reduced shear and source clustering) test parameters:
  $$b^i_{1,\mathrm{s}} = 1, \qquad C_\mathrm{s}^{1\cdots4} = (-1.17, -0.64, -0.55, 0.80)$$
  where $b^i_{1,\mathrm{s}}$ is the linear source galaxy bias in tomographic bin $i$ and $C_\mathrm{s}^{1\cdots4}$ are the source magnification coefficients across the four source tomographic bins.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $b^i_{1,\mathrm{s}}$ | Linear source galaxy bias in tomographic bin $i$ | dimensionless |
| $C_\mathrm{s}^{1\cdots4}$ | Source magnification coefficients for tomographic bins 1–4 | dimensionless |
| $\sigma_{2\mathrm{D}}$ | Two-dimensional marginalized parameter uncertainty / contour level | parameter-dependent |
| $\Lambda\mathrm{CDM}$ | Standard flat cold dark matter cosmology with a cosmological constant | model |
| $3\times2\mathrm{pt}$ | Joint analysis of cosmic shear, galaxy-galaxy lensing, and galaxy clustering | probe combination |
| $2\times2\mathrm{pt}$ | Joint analysis of galaxy-galaxy lensing and galaxy clustering | probe combination |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — Target survey and Year 3 weak lensing and galaxy clustering data set.[^raw]
- [PolyChord](../entities/polychord.md) — Nested sampling software used for [Bayesian Inference](../concepts/bayesian-inference.md).[^raw]
- [GetDist](../entities/getdist.md) — Post-processing and plotting package for MCMC/nested-sampling chains.[^raw]
- [OWLS](../entities/owls.md) — Hydrodynamic simulation suite referenced in the available figure set (`owlsAGNb2`) for baryonic feedback contamination tests.[^raw]
- [redMaGiC](../entities/redmagic.md) — Luminous red galaxy lens sample referenced in the available scale-cut figure filenames.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Collaboration and imaging survey conducting the multi-probe analysis.[^raw]
- [DES Year 3](../entities/des-y3.md) — Year 3 data release and $3\times2\mathrm{pt}$ analysis framework validated in this work.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future survey requiring accurate nonlinear bispectrum and high-resolution mock validation.[^raw]
- [Euclid Mission](../entities/euclid.md) — Future space-based weak lensing and clustering mission facing similar modeling trade-offs.[^raw]
- [Roman Space Telescope](../entities/roman.md) — Future space survey highlighted for multi-survey combination and mock-validation needs.[^raw]
- [PolyChord](../entities/polychord.md) — Nested sampler used in the likelihood pipeline.[^raw]
- [GetDist](../entities/getdist.md) — Chain analysis and contour plotting tool.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing two-point correlation probe sensitive to reduced shear, source clustering, and baryonic feedback.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Cross-correlation of lens galaxy positions and source shapes, affected by non-local 1-halo/transition contributions and higher-order lensing.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Linear and nonlinear galaxy biasing; nonlinear bias sets angular scale cuts and adds nuisance parameters.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic modeled and marginalized in the baseline parameterization (including TATT parameter space bimodality notes).[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale suppression/modification of the matter power spectrum that drives angular scale cuts.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-halo and one-to-two halo transition regime contributions to large-scale galaxy-galaxy lensing.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Simulated likelihood analyses, prior-volume projection effects, and multimodal posterior considerations.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Parameter degeneracies and prior-volume projection effects in angular clustering and extended nuisance spaces.[^raw]

## Limitations & Caveats
- The baseline parameterization is necessarily incomplete; angular scale cuts discard a substantial fraction of the measured signal-to-noise in two-point correlation functions where nonlinear galaxy bias and baryonic effects dominate.[^raw]
- Non-local contributions from the one-halo and one-to-two halo transition regime degrade the constraining power of small-scale [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md).[^raw]
- Reduced shear and source clustering impacts are sensitive to squeezed-limit bispectrum configurations and therefore to the nonlinear bispectrum model; more accurate modeling will be required for future surveys such as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid Mission](../entities/euclid.md), and [Roman Space Telescope](../entities/roman.md).[^raw]
- Expanding nuisance parameter spaces (e.g., next-to-leading-order galaxy bias or TATT) can introduce parameter degeneracies, inference instabilities from multiple minima, and prior-volume projection biases.[^raw]

## Key Figures
- `lensing_is.pdf` — Robustness of [DES Year 3](../entities/des-y3.md) $\Lambda\mathrm{CDM}$ parameter constraints to higher-order lensing effects (reduced shear and source clustering), showing $0.3\sigma_{2\mathrm{D}}$ contours and 2D marginalized peaks.[^raw]
- `b2_b1.pdf` — Figure in the raw repository illustrating galaxy bias ($b_2$ vs. $b_1$) relations.[^raw]
- `chi2_hist_wbopt_comb.pdf` — Figure in the raw repository showing $\chi^2$ distributions for combined probe validation.[^raw]
- `code_comparison.png` — Figure in the raw repository comparing independently developed modeling pipelines.[^raw]
- `mean_MAP.pdf` — Figure in the raw repository comparing mean and maximum a posteriori (MAP) parameter estimates.[^raw]
- `mps_is.pdf` — Figure in the raw repository for matter power spectrum importance-sampling validation.[^raw]
- `poly_2x2pt_lcdm_owlsAGNb2_v1.pdf` — Figure in the raw repository for $2\times2\mathrm{pt}$ $\Lambda\mathrm{CDM}$ validation with [OWLS](../entities/owls.md) AGN baryonic feedback.[^raw]
- `poly_3x2pt_lcdm_owlsAGNb2_v1.pdf` — Figure in the raw repository for $3\times2\mathrm{pt}$ $\Lambda\mathrm{CDM}$ validation with [OWLS](../entities/owls.md) AGN baryonic feedback.[^raw]
- `poly_3x2pt_wcdm_owlsAGNb2_v1_wOm.pdf` — Figure in the raw repository for $3\times2\mathrm{pt}$ $w\mathrm{CDM}$ ($w$–$\Omega_m$) validation with [OWLS](../entities/owls.md) AGN baryonic feedback.[^raw]
- `scale_cuts_redmagic_lcdm_1x2pt.pdf` — Figure in the raw repository showing [redMaGiC](../entities/redmagic.md) $\Lambda\mathrm{CDM}$ scale-cut validation for $1\times2\mathrm{pt}$.[^raw]
- `scale_cuts_redmagic_lcdm_2x2pt.pdf` — Figure in the raw repository showing [redMaGiC](../entities/redmagic.md) $\Lambda\mathrm{CDM}$ scale-cut validation for $2\times2\mathrm{pt}$.[^raw]
- `scale_cuts_redmagic_lcdm_3x2pt.pdf` — Figure in the raw repository showing [redMaGiC](../entities/redmagic.md) $\Lambda\mathrm{CDM}$ scale-cut validation for $3\times2\mathrm{pt}$.[^raw]

[^raw]: Krause, E. (2021). "Dark Energy Survey Year 3 Results: Multi-Probe Modeling Strategy and Validation." 2021arXiv210513548K.
