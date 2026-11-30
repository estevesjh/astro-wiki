---
type: Source
title: "Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample"
description: "DES Year 3 2x2pt cosmology and galaxy-bias analysis using redMaGiC lens galaxies, validating a 1-loop hybrid perturbation theory bias model and diagnosing a large-scale clustering-lensing de-correlation."
tags: ["cosmology", "galaxy-clustering", "galaxy-galaxy-lensing"]
aliases: ["2022PhRvD.106d3520P", "2105.13545"]
bibcode: "2022PhRvD.106d3520P"
arxiv: "2105.13545"
doi: "10.1103/PhysRevD.106.043520"
year: 2022
first_author: "Pandey, S."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.106d3520P"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.106d3520P"
    title: "Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample"
    author: "human:pandey"
    last_modified: "2022-01-01T00:00:00Z"
---

# Pandey (2022): Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample

## Summary
This paper presents cosmological parameter and galaxy-bias constraints from the combination of galaxy clustering ($w(\theta)$) and galaxy-galaxy lensing ($\gamma_{\rm t}$) — the $2\times2$pt probe — using the [redMaGiC](../entities/redmagic.md) foreground lens galaxy sample in [DES Year 3](../entities/des-y3.md) data.[^raw] The modeling pipeline and scale cuts are validated against simulated DES mock catalogs ([Buzzard mock galaxy catalogs](../entities/buzzard.md)) to ensure robustness against small-scale theoretical uncertainties.[^raw] Using a linear galaxy bias model, the $2\times2$pt analysis achieves $10\%$ constraints on the matter density $\Omega_{\rm m}$, while extending the analysis to smaller scales (above $4\,\mathrm{Mpc}/h$) with a hybrid 1-loop perturbation theory non-linear bias model yields a $17\%$ gain in cosmological constraining power in the $\Omega_{\rm m}$–$S_8$ plane.[^raw]

A central finding of the study is a statistically significant inconsistency between galaxy clustering and galaxy-galaxy lensing on large scales when using the fiducial [redMaGiC](../entities/redmagic.md) sample, mimicking a large-scale de-correlation between galaxies and matter.[^raw] In the full $3\times2$pt analysis, this discrepancy is captured by a scale-, redshift-, and sky-area-independent phenomenological parameter $X_{\rm lens} = 0.87$, deviating from unity at the $5\sigma$ level and biasing constraints on galaxy bias and $S_8$.[^raw] The authors trace this effect to an aggressive color-selection $\chi^2$ threshold in the red-galaxy template matching; relaxing this cut in a "broad-$\chi^2$" sample recovers $S_8$ constraints consistent with [DES Year 1](../entities/des-y1.md) and the **MagLim** (`entities/maglim`, candidate) lens sample, with a small shift in $\Omega_{\rm m}$.[^raw] Finally, combining large-scale linear bias constraints with galaxy number densities and marginalizing over [Halo occupation distribution](../concepts/halo-occupation-distribution.md) parameters yields $25\%$ constraints on the mean host halo mass of [redMaGiC](../entities/redmagic.md) galaxies ($\approx 1.5\text{--}1.6 \times 10^{13}\,M_\odot/h$).[^raw]

## Key Claims & Measurements
- The combined $2\times2$pt signal (galaxy clustering plus galaxy-galaxy lensing) is detected at approximately $200\sigma$ significance in [DES Year 3](../entities/des-y3.md) data.[^raw]
- Using a linear galaxy bias model with the [redMaGiC](../entities/redmagic.md) sample, the $2\times2$pt analysis obtains $10\%$ constraints on the matter density $\Omega_{\rm m}$.[^raw]
- Implementing a hybrid 1-loop perturbation theory non-linear galaxy bias model (capturing non-linear contributions to the overdensity field up to third order) validated at scales above $4\,\mathrm{Mpc}/h$ yields an approximate $17\%$ gain in cosmological constraining power in the $\Omega_{\rm m}$–$S_8$ plane.[^raw]
- With the fiducial [redMaGiC](../entities/redmagic.md) sample, galaxy clustering ($w(\theta)$) and galaxy-galaxy lensing ($\gamma_{\rm t}$) exhibit a large-scale de-correlation captured by a phenomenological parameter $X_{\rm lens} = 0.87$, which is below unity at the $5\sigma$ level in the full $3\times2$pt analysis.[^raw]
- Fixing $X_{\rm lens} = 0.87$ in the $2\times2$pt [redMaGiC](../entities/redmagic.md) analysis produces a significant shift in $S_8$ while $\Omega_{\rm m}$ remains stable, bringing the contours into consistency with [DES Year 1](../entities/des-y1.md) and the $2\times2$pt **MagLim** (`entities/maglim`, candidate) analysis.[^raw]
- Using a relaxed template-fit selection (the broad-$\chi^2$ [redMaGiC](../entities/redmagic.md) sample) mitigates the color-dependent photometric systematic and yields $S_8$ constraints consistent with previous studies, with a small shift in $\Omega_{\rm m}$ relative to the fiducial sample.[^raw]
- Marginalizing over [Halo occupation distribution](../concepts/halo-occupation-distribution.md) parameters to connect large-scale linear bias and galaxy number density yields $25\%$ constraints on the mean host halo mass of [redMaGiC](../entities/redmagic.md) galaxies, finding $\approx 1.5 \times 10^{13}\,M_\odot/h$ ($\approx 1.6 \times 10^{13}\,M_\odot/h$ in the broad-$\chi^2$ sample) and redshift evolution consistent with pseudo-evolution from the changing background density.[^raw]

## Key Equations & Formalism
- Phenomenological clustering-lensing de-correlation parameter $X_{\rm lens}$, defined as the ratio of the galaxy bias inferred from galaxy clustering $w(\theta)$ to that inferred from galaxy-galaxy lensing $\gamma_{\rm t}$:
  $$X_{\rm lens} = \frac{b_{w(\theta)}}{b_{\gamma_{\rm t}}}$$
  where $X_{\rm lens} = 1$ is expected in the absence of galaxy stochasticity on scales above $\sim 10\,\mathrm{Mpc}$, whereas the fiducial [DES Year 3](../entities/des-y3.md) [redMaGiC](../entities/redmagic.md) $3\times2$pt fit finds $X_{\rm lens} = 0.87$ ($5\sigma$ below unity).[^raw]
- Non-linear galaxy bias is modeled via a hybrid 1-loop perturbation theory expansion of the galaxy overdensity field up to third order, validated on projected $2\times2$pt mock data vectors above $4\,\mathrm{Mpc}/h$.[^raw] *(Note: explicit equations from the middle sections of the manuscript are not present in the provided excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $w(\theta)$ | Angular galaxy clustering two-point correlation function | dimensionless |
| $\gamma_{\rm t}$ | Tangential shear (galaxy-galaxy lensing) signal | dimensionless |
| $X_{\rm lens}$ | Ratio of galaxy bias inferred from $w(\theta)$ and $\gamma_{\rm t}$ | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $S_8$ | Structure growth amplitude parameter | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $\chi^2$ | Goodness-of-fit / redMaGiC red-sequence template-fit statistic | dimensionless |
| $M_\odot/h$ | Solar mass per reduced Hubble constant | mass unit |
| $\mathrm{Mpc}/h$ | Comoving megaparsec per reduced Hubble constant | length unit |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Source of the $2\times2$pt galaxy clustering and galaxy-galaxy lensing measurements.[^raw]
- [redMaGiC](../entities/redmagic.md) — Luminous red galaxy sample used as foreground lenses (both fiducial and broad-$\chi^2$ selections).[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Simulated DES mock catalogs used to validate the linear and 1-loop hybrid perturbation theory bias models and scale cuts.[^raw]
- [CAMB Boltzmann solver](../entities/camb.md) — Linear matter power spectrum and cosmological background calculations.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter inference framework.[^raw]
- [CosmoLike](../entities/cosmolike.md) — Covariance and likelihood modeling software.[^raw]
- [TreeCorr](../entities/treecorr.md) — Two-point correlation function measurement code.[^raw]
- [MultiNest](../entities/multinest.md) and [PolyChord](../entities/polychord.md) — Nested samplers for posterior estimation.[^raw]
- [GetDist](../entities/getdist.md) — MCMC chain analysis and plotting.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent imaging survey collaboration.[^raw]
- [DES Year 1](../entities/des-y1.md) — Prior DES release used as baseline cosmology and consistency comparison.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary dataset analyzed in this work.[^raw]
- [redMaGiC](../entities/redmagic.md) — Foreground lens galaxy sample.[^raw]
- **MagLim** (`entities/maglim`, candidate) — Alternative DES Y3 magnitude-limited lens galaxy sample used for consistency comparison.[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — DES mock catalogs used for pipeline validation.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Spectroscopic survey referenced for prior clustering-lensing comparison.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB cosmology benchmark referenced in comparison to prior BOSS and galaxy–CMB lensing studies.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space-based large-scale structure survey.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Upcoming spectroscopic survey.[^raw]
- [Nancy G. Roman Space Telescope](../entities/roman.md) — Upcoming space-based cosmological survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming ground-based wide-field survey.[^raw]

## Concepts Covered
- [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) — Impact of the $X_{\rm lens}$ systematic and broad-$\chi^2$ selection on $S_8$ constraints.[^raw]
- [Dark energy equation of state](../concepts/dark-energy-equation-of-state.md) — Sensitivity of $2\times2$pt probes to $\Omega_{\rm m}$ and $w$.[^raw]
- [Halo model](../concepts/halo-model.md) — Framework used to connect large-scale galaxy bias to host halo properties.[^raw]
- [Halo occupation distribution](../concepts/halo-occupation-distribution.md) — Marginalized over to infer mean host halo masses of redMaGiC galaxies.[^raw]
- [Baryonic feedback](../concepts/baryonic-feedback.md) — Small-scale non-linear physics mitigated by excluding small-scale clustering and lensing information.[^raw]
- [Halo assembly bias](../concepts/assembly-bias.md) — Small-scale non-linear galaxy-halo connection effect avoided by large-scale cuts.[^raw]
- [Cosmic shear](../concepts/cosmic-shear.md) — Combined with $2\times2$pt in DES Y3 $3\times2$pt to constrain cosmology and break $X_{\rm lens}$ degeneracies.[^raw]
- [Intrinsic galaxy alignments](../concepts/intrinsic-alignments.md) — Lensing systematic included in the $2\times2$pt / $3\times2$pt modeling sensitivity tests.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Referenced in context of similar low-bias cross-correlation findings in galaxy–CMB lensing studies.[^raw]

## Limitations & Caveats
- The phenomenological de-correlation parameter $X_{\rm lens} = 0.87$ is assumed to be scale-, redshift-, and sky-area-independent; it captures the clustering-lensing inconsistency without physically modeling its underlying cause.[^raw]
- The underlying color-dependent photometric / template-selection systematic in the fiducial [redMaGiC](../entities/redmagic.md) sample (potentially linked to photometric uncertainty or background subtraction for large/faint objects not captured by survey property maps) is left for detailed investigation and mitigation in a follow-up study.[^raw]
- $X_{\rm lens}$ is cosmology-dependent and cannot be constrained independently from $2\times2$pt alone without the full $3\times2$pt data vector (including [Cosmic shear](../concepts/cosmic-shear.md)).[^raw]
- Relaxing priors on all five hybrid 1-loop perturbation theory parameters per redshift bin improves model accuracy on non-linear scales, but increases model complexity and poses challenges for parameter estimation.[^raw]

## Key Figures
- `2x2pt_consistency.pdf` — Consistency tests of the $2\times2$pt analysis and $X_{\rm lens}$ across scale cuts.[^raw]
- `2x2pt_consistency_refreply.pdf` — Updated $2\times2$pt consistency comparison.[^raw]
- `BOSS_nz.pdf` — Redshift distribution comparison for BOSS galaxies.[^raw]
- `Buzzard_linbias86_2x2pt_lcdm.pdf` — Validation of linear galaxy bias model on Buzzard mocks in $\Lambda$CDM.[^raw]
- `Buzzard_linbias86_2x2pt_wcdm.pdf` — Validation of linear galaxy bias model on Buzzard mocks in $w$CDM.[^raw]
- `Buzzard_nlbias44_2x2pt_lcdm.pdf` — Validation of non-linear perturbation theory bias model on Buzzard mocks in $\Lambda$CDM.[^raw]
- `Buzzard_nlbias44_2x2pt_wcdm.pdf` — Validation of non-linear perturbation theory bias model on Buzzard mocks in $w$CDM.[^raw]
- `IA_sens_sc_finalrun5.pdf` — Sensitivity of constraints to intrinsic alignment modeling.[^raw]
- `M_const.pdf` — Cosmological and bias constraints for the fiducial analysis.[^raw]
- `M_const_broadchi2.pdf` — Cosmological constraints using the broad-$\chi^2$ redMaGiC sample.[^raw]
- `M_const_broadchi2_range.pdf` — Parameter constraints across variations of the broad-$\chi^2$ selection.[^raw]
- `PM_constraints_2x2pt_3x2pt.pdf` — Comparison of $2\times2$pt and $3\times2$pt parameter constraints.[^raw]
- `PM_contribution_radial.pdf` — Radial scale contributions to parameter constraints.[^raw]
- `PM_evolve_impact.pdf` — Impact of redshift evolution assumptions on constraints.[^raw]
- `X_comp_bossrm_y3.pdf` — Comparison of clustering-lensing consistency ($X_{\rm lens}$) between BOSS and DES Y3 redMaGiC.[^raw]

[^raw]: Pandey, S. (2022). "Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample." 2022PhRvD.106d3520P.
