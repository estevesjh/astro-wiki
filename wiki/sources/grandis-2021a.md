---
type: Source
title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
description: "Cross-validation of the DES-Y1 redMaPPer cluster catalog against SPT-SZ clusters reveals a richness-dependent deficit of SZ confirmations, indicating >12% (>22%) low-mass group contamination at richness 40 (20)."
tags: ["cluster-cosmology", "optical-selection-bias", "multiwavelength-calibration", "author-selection"]
author_selection: true
aliases: ["Grandis2021", "2021MNRAS.504.1253G", "2101.04984"]
bibcode: "2021MNRAS.504.1253G"
arxiv: "2101.04984"
doi: "10.1093/mnras/stab869"
year: 2021
first_author: "Grandis, S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.504.1253G"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.504.1253G"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis"
    last_modified: "2021-01-01T00:00:00Z"
---

# Grandis (2021): Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters

## Summary
Optical cluster finders such as [redMaPPer](../entities/redmapper.md) identify galaxy clusters from overdensities of red-sequence galaxies, making them susceptible to line-of-sight projection effects, miscentering, masking, and percolation.[^raw] To test the purity and scatter model of the [DES Year 1](../entities/des-y1.md) redMaPPer cluster catalog, this study cross-matches optically selected clusters with $\hat{\lambda} > 40$ against the independent, intracluster-medium-selected [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) cluster catalog ($\xi > 4$, cleaned with [MCMF](../entities/mcmf.md) using [DES Year 3](../entities/des-y3.md) photometry) over their $1463\,\mathrm{deg}^2$ overlap.[^raw]

Using a hierarchical Bayesian cluster population model informed by weak-lensing-calibrated SZE masses, the authors calibrate the richness–mass scaling relation and compute the expected SPT-SZ confirmation probability for each redMaPPer cluster.[^raw] They find that SPT-SZ confirms fewer low-richness redMaPPer systems than predicted by the baseline richness–mass scatter model, providing empirical evidence for a population of low-mass "contaminants" whose richnesses are boosted into the catalog by projection or related optical systematics.[^raw]

Incorporating this richness-dependent contamination reconciles the predicted redMaPPer number counts with observed abundances in standard cosmologies and offers a physical explanation for the shallower richness–mass slope ($B \sim 0.75$) and low weak-lensing masses inferred in purely optical analyses.[^raw] Comparison with stacked weak-lensing mass estimates indicates that these contaminants are galaxy-group-scale halos ($\sim 3\text{--}5 \times 10^{13}\,M_\odot$) below current SZE and X-ray detection thresholds, which will be directly probed by [SPT-3G](../entities/spt-3g.md) and [SRG/eROSITA](../entities/erosita.md).[^raw]

## Key Claims & Measurements
- Over the $1463\,\mathrm{deg}^2$ joint [DES Year 1](../entities/des-y1.md) $\times$ [SPT-SZ](../entities/spt-sz.md) footprint, 207 out of 1005 [redMaPPer](../entities/redmapper.md) clusters with $\hat{\lambda} > 40$ are confirmed by SPT-SZ at $\xi > 4$ (within $1.0\,\mathrm{Mpc}$ projected radius and $|\Delta z| / \bar{z} < 0.05$).[^raw]
- Optical cleaning of SPT-SZ candidates with [MCMF](../entities/mcmf.md) at $f_{\rm cont} < 0.1$ introduces $< 2.5\%$ optical incompleteness for $\hat{\lambda} > 40$.[^raw]
- The calibrated richness–mass relation has a mass slope consistent with linear ($B_\lambda \sim 1$), no significant redshift evolution, and an intrinsic log-normal richness scatter of $\sigma_\lambda = 0.22 \pm 0.06$.[^raw]
- Modeling richness errors with either the background-only Gaussian model (`bkg`) or the simulation-calibrated projection model (`proj`) yields indistinguishable results at the current level of systematic uncertainty.[^raw]
- The contamination fraction by low-mass systems not captured by the baseline scatter model is $> 12\%$ (97.5 percentile) at $\hat{\lambda} = 40$, and extrapolates to $> 22\%$ (97.5 percentile) at $\hat{\lambda} = 20$.[^raw]
- Combining the contamination model with stacked weak-lensing mean masses predicts contaminant halo masses of $\sim 3 \times 10^{13}\,M_\odot$ for $20 < \hat{\lambda} < 30$ and $\sim 5 \times 10^{13}\,M_\odot$ for $30 < \hat{\lambda} < 45$.[^raw]

## Key Equations & Formalism
- Joint cluster abundance in intrinsic SZE signal-to-noise $\zeta$ and intrinsic richness $\lambda$:
  $$\frac{\mathrm{d}^2 N}{\mathrm{d}\zeta\,\mathrm{d}\lambda}\Big|_{z, \gamma_{\rm f}} = \int \mathrm{d}M \, P(\zeta, \lambda \mid M, z, \gamma_{\rm f}) \frac{\mathrm{d}N}{\mathrm{d}M}\Big|_{M, z}$$
  where $\gamma_{\rm f}$ is the normalized SPT field depth and $\mathrm{d}N/\mathrm{d}M|_{M,z}$ is the halo mass function.[^raw]
- Mean intrinsic SZE signal-to-noise and richness scaling relations (with $M_0 = 3.0 \times 10^{14}\,M_\odot\,h^{-1}$ and $z_0 = 0.6$):
  $$\langle \ln \zeta \rangle = \ln \gamma_{\rm f} A_{\rm SZE} + B_{\rm SZE} \ln\left( \frac{M}{M_0} \right) + C_{\rm SZE} \ln \left( \frac{E(z)}{E(z_0)} \right)$$
  $$\langle \ln \lambda \rangle = \ln A_\lambda + B_\lambda \ln \left( \frac{M}{M_0} \right) + C_\lambda \ln \left( \frac{E(z)}{E(z_0)} \right)$$
  with total intrinsic richness variance $\sigma_{\lambda, {\rm tot}}^2 = \sigma_\lambda^2 + (\lambda - 1)/\lambda^2$ combining log-normal and Poisson scatter.[^raw]
- SZE detection significance measurement noise model:
  $$P(\xi \mid \zeta, \gamma_{\rm f}) = \frac{1}{\sqrt{2\pi}} \exp\left\{-\frac{1}{2}\left( \xi - \sqrt{\zeta^2 + 3} \right)^2 \right\}$$
  accounting for the maximization bias across filter scales.[^raw]
- Background-only richness error model (`bkg`):
  $$P_{\rm bkg}(\hat{\lambda}^i \mid \lambda, \delta\lambda^i) = \frac{1}{\sqrt{2\pi (\delta\lambda^i)^2}} \exp\left\{-\frac{1}{2}\left(\frac{\hat{\lambda}^i - \lambda}{\delta\lambda^i}\right)^2 \right\}$$
  which is contrasted with the simulation-calibrated projection kernel $P_{\rm proj}(\hat{\lambda} \mid \lambda, z)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\hat{\lambda}$ | Measured redMaPPer optical richness | dimensionless |
| $\lambda$ | Intrinsic cluster optical richness | dimensionless |
| $\delta\lambda^i$ | Catalog richness measurement uncertainty for cluster $i$ | dimensionless |
| $\xi$ | Measured SPT-SZ detection significance | dimensionless |
| $\zeta$ | Unbiased intrinsic SZE signal-to-noise | dimensionless |
| $\gamma_{\rm f}$ | Relative SPT-SZ field depth | dimensionless |
| $M$ | Halo mass ($M_{500c}$, within $R_{500c}$) | $M_\odot$ or $M_\odot\,h^{-1}$ ($M_0 = 3\times 10^{14}\,M_\odot\,h^{-1}$) |
| $A_{\rm SZE}, B_{\rm SZE}, C_{\rm SZE}$ | SZE–mass normalization, mass slope, and redshift evolution | dimensionless |
| $A_\lambda, B_\lambda, C_\lambda$ | Richness–mass normalization, mass slope, and redshift evolution | dimensionless |
| $\sigma_\lambda$ | Intrinsic log-normal scatter in richness at fixed mass | dimensionless |
| $\rho$ | Correlation coefficient between intrinsic SZE and richness scatter | dimensionless |
| $f_{\rm cont}$ | MCMF probability of random line-of-sight superposition | dimensionless |
| $\pi_{\rm cont}(\hat{\lambda})$ | Contamination fraction of low-mass systems at measured richness | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — source of the [redMaPPer](../entities/redmapper.md) optically selected cluster catalog ($7066$ clusters at $\hat{\lambda} > 20$, $0.2 < z < 0.7$; $1005$ clusters at $\hat{\lambda} > 40$ in the SPT-SZ overlap).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $2500\,\mathrm{deg}^2$ SZE cluster survey providing $\xi > 4$ detections over $1463\,\mathrm{deg}^2$ shared with DES-Y1.[^raw]
- [DES Year 3](../entities/des-y3.md) — photometric data used by [MCMF](../entities/mcmf.md) to clean the SPT-SZ $\xi > 4$ catalog ($f_{\rm cont} < 0.1$).[^raw]
- [emcee](../entities/emcee.md) — affine-invariant MCMC sampler used to draw posterior samples from the hierarchical Bayesian likelihood.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent optical imaging survey.
- [DES Year 1](../entities/des-y1.md) — optical dataset for the primary redMaPPer catalog.
- [DES Year 3](../entities/des-y3.md) — optical photometry for MCMF confirmation of SPT-SZ candidates.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE cluster survey used for cross-matching and mass calibration.
- [redMaPPer](../entities/redmapper.md) — optical cluster finder evaluated for contamination and scaling relations.
- [MCMF](../entities/mcmf.md) — optical confirmation and cleaning tool applied to SPT-SZ candidates.
- [SRG/eROSITA](../entities/erosita.md) — upcoming X-ray survey highlighted for probing $3\text{--}5 \times 10^{13}\,M_\odot$ groups.
- [SPT-3G](../entities/spt-3g.md) — next-generation SZE survey capable of detecting group-scale contaminants.

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — intrinsic ($\lambda$) and measured ($\hat{\lambda}$) red-sequence richness estimators.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — calibration of $A_\lambda$, $B_\lambda$, $C_\lambda$, and $\sigma_\lambda$ using SZE mass priors.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint modeling of SZE significance $\zeta$ and optical richness $\lambda$ with correlated scatter $\rho$.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — low-mass contamination in richness-selected samples relative to ICM-selected samples.
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight red-galaxy superpositions inflating $\hat{\lambda}$ and tested via `bkg` vs. `proj` error models.
- [Miscentering](../concepts/miscentering.md) — optical center offsets reducing measured richness and contributing to scatter.
- [Percolation](../concepts/percolation.md) — cluster merging/splitting and masking effects in optical cluster finding.
- [Halo Mass Function](../concepts/halo-mass-function.md) — underlying halo abundance $\mathrm{d}N/\mathrm{d}M$ driving Eddington bias and number-count predictions.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — reconciliation of DES-Y1 number counts and weak-lensing mass calibration.

## Limitations & Caveats
- Optical cleaning of the SPT-SZ catalog with MCMF introduces potential optical incompleteness, restricting the primary cross-matching analysis to $\hat{\lambda} > 40$ (where incompleteness is $< 2.5\%$).[^raw]
- Statements at $\hat{\lambda} = 20$ rely on extrapolating the richness–mass relation and contamination fraction calibrated at $\hat{\lambda} > 40$.[^raw]
- Current SPT-SZ mass sensitivity does not reach the $3\text{--}5 \times 10^{13}\,M_\odot$ group regime spanned by $20 < \hat{\lambda} < 40$, so alternative explanations for the tension between SZE-calibrated relations and stacked weak-lensing masses cannot yet be fully excluded.[^raw]
- Two SPT-SZ clusters (SPT-CLJ0202-5401 and SPT-CLJ0143-4452) match multiple $\hat{\lambda} > 40$ redMaPPer systems along the line of sight, which can bias their SZE signal high; the authors retain only the lowest-$f_{\rm cont}$ MCMF match.[^raw]

## Key Figures
- `field_depth_map.pdf` — Joint SPT-SZ and DES-Y1 footprint ($1463\,\mathrm{deg}^2$) color-coded by relative SPT-SZ field depth $\gamma_{\rm f}$.[^raw]
- `RM_SPT_matched.pdf` — Richness–redshift distribution of the 1005 $\hat{\lambda} > 40$ redMaPPer clusters and the 207 SPT-SZ confirmed counterparts, showing the confirmation fraction dropping toward lower richness.[^raw]
- `theory.pdf` — Schematic of the joint differential number density in $(\zeta, \lambda)$ illustrating Eddington bias when conditioning on $\zeta_0$ versus $\lambda_0$.[^raw]
- `picont_lambda.pdf` — Posterior constraints on the contamination fraction $\pi_{\rm cont}(\hat{\lambda})$ as a function of measured richness.[^raw]
- `SPT_conf_fraction.pdf` — Observed versus predicted SPT-SZ confirmation fraction across richness.[^raw]
- `1d_marginals.pdf` — 1D marginalized posterior distributions for model parameters.[^raw]
- `contour_plots_cont.pdf` — 2D posterior contours for the richness–mass and contamination parameters.[^raw]
- `scatter_correlationcoeff.pdf` — Constraints on intrinsic richness scatter and SZE–richness scatter correlation $\rho$.[^raw]
- `lamMCMFoverlaRM_fit.pdf` — Comparison/fit of MCMF richness to redMaPPer richness.[^raw]
- `RM_NC_comparison.pdf` — Comparison of predicted and measured redMaPPer cluster number counts.[^raw]
- `3x2_RM_NC_comparison.pdf` — Number-count comparison under $3\times 2\mathrm{pt}$-consistent cosmological parameters.[^raw]
- `RM_wl_comparison.pdf` — Comparison of model-predicted mean masses with stacked weak-lensing mass measurements.[^raw]
- `discussion_blambda.pdf` — Comparison of the inferred richness–mass slope $B_\lambda$ with literature values.[^raw]
- `prospects.pdf` — Forecasted sensitivity of future SZE and X-ray surveys (SPT-3G, eROSITA) to low-mass contaminants.[^raw]
- `showing_data.pdf` — Visualization of the cross-matched cluster sample observables.[^raw]

[^raw]: Grandis, S. (2021). "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters." 2021MNRAS.504.1253G.
