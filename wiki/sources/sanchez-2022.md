---
type: Source
title: "Dark Energy Survey Year 3 results: Exploiting small-scale information with lensing shear ratios"
description: "Develops and applies full-modeling small-scale galaxy-galaxy lensing shear ratios in DES Year 3 to constrain source redshift calibration and intrinsic alignments, tightening S_8 constraints in cosmic shear and 3x2pt analyses."
tags: ["weak-lensing", "shear-ratios", "des-y3"]
aliases: ["2022PhRvD.105h3529S", "2105.13542"]
bibcode: "2022PhRvD.105h3529S"
arxiv: "2105.13542"
doi: "10.48550/arXiv.2105.13542"
year: 2022
first_author: "Sánchez, C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.105h3529S"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.105h3529S"
    title: "Dark Energy Survey Year 3 results: Exploiting small-scale information with lensing shear ratios"
    author: "human:sanchez"
    last_modified: "2022-01-01T00:00:00Z"
---

# Sánchez (2022): Dark Energy Survey Year 3 results: Exploiting small-scale information with lensing shear ratios

## Summary

Standard $3\times2$pt cosmological analyses in photometric surveys such as [DES Year 3](../entities/des-y3.md)—combining galaxy clustering, [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md), and [Cosmic Shear](../concepts/cosmic-shear.md)—restrict measurements to large angular scales due to modeling uncertainties from [Baryonic Feedback](../concepts/baryonic-feedback.md) and non-linear [Galaxy Bias](../concepts/galaxy-bias.md), leaving small-scale information unused.[^raw] This paper develops a small-scale lensing shear ratio (SR) method using ratios of galaxy-galaxy lensing measurements evaluated around shared lens redshift bins.[^raw] Rather than treating SR as a purely geometrical probe, the authors implement full modeling of the galaxy-galaxy lensing measurements, including integration over the matter power spectrum as well as contributions from [Intrinsic Alignments](../concepts/intrinsic-alignments.md) (IA) and lens weak lensing magnification.[^raw]

Taking ratios around the same lens bins reduces sensitivity to non-linear galaxy bias and baryonic effects while retaining independent constraining power on source [Photometric Redshifts](../concepts/photometric-redshifts.md) and IA.[^raw] Through tests on realistic $N$-body simulations of DES data and variations in baryonic physics, non-linear galaxy bias, [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) modeling, and lens magnification, the authors show that SR is robust against small-scale modeling uncertainties and serves as a fiducial likelihood component in the [DES Year 3](../entities/des-y3.md) cosmic shear and $3\times2$pt analyses.[^raw]

## Key Claims & Measurements

- **Source redshift calibration:** Assuming four source galaxy redshift bins, adding SR improves constraints on the mean redshift parameters by up to more than 30%.[^raw]
- **Cosmic shear $S_8$ constraints:** Adding SR to the [DES Year 3](../entities/des-y3.md) cosmic shear analysis improves constraints on $S_8$ by up to 31%, driven by tighter redshift posteriors and breaking degeneracies with intrinsic alignments under the 5-parameter TATT model and the 3-parameter NLA model with redshift evolution (whereas under the 1-parameter NLA model without redshift evolution, SR tightens IA constraints with a reduced impact on $S_8$).[^raw]
- **Full $3\times2$pt $S_8$ constraints:** In the [DES Year 3](../entities/des-y3.md) $3\times2$pt data analysis, adding SR tightens $S_8$ constraints by 10% for the [redMaGiC](../entities/redmagic.md) lens sample and 5% for the [MagLim](../entities/maglim.md) lens sample.[^raw]
- **Source redshift posteriors in $3\times2$pt:** For the full $3\times2$pt combination, adding SR tightens posteriors on the second and third source redshift parameters by around 14% for both [redMaGiC](../entities/redmagic.md) and [MagLim](../entities/maglim.md).[^raw]
- **Intrinsic alignment constraints:** SR data are consistent with no IA along a degeneracy direction between IA parameters $a_1$ and $a_2$, and adding SR to $3\times2$pt pulls IA posteriors closer to the no-IA point for both lens samples.[^raw]
- **Complementarity with clustering redshifts:** SR is primarily sensitive to the mean redshift rather than the width or full shape of the redshift distribution, and provides redshift calibration even where source distributions do not overlap spectroscopic samples.[^raw]

## Key Equations & Formalism

- *Note: Explicit display equations appear in the truncated middle sections of the provided paper text; only the formalism described in the available text is summarized here.*[^raw]
- **Full small-scale shear ratio modeling:** Ratios of small-scale [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) measurements sharing the same lens bins are modeled by integrating over the matter power spectrum and explicitly including [Intrinsic Alignments](../concepts/intrinsic-alignments.md) (parameterized by $a_1$ and $a_2$ in TATT/NLA) and lens weak lensing magnification, rather than assuming a purely geometrical ratio.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Amplitude of matter fluctuations parameter | dimensionless |
| $a_1$ | Intrinsic alignment linear/tidal amplitude parameter | dimensionless |
| $a_2$ | Intrinsic alignment quadratic/tidal-torquing amplitude parameter | dimensionless |
| $3\times2$pt | Joint two-point analysis (galaxy clustering, galaxy-galaxy lensing, cosmic shear) | probe combination |
| $2$pt | Two-point correlation function | probe class |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Primary survey dataset for cosmic shear, galaxy-galaxy lensing, and $3\times2$pt shear-ratio likelihood analysis.[^raw]
- [redMaGiC](../entities/redmagic.md) — Lens galaxy sample used in the $3\times2$pt and shear-ratio data analysis.[^raw]
- [MagLim](../entities/maglim.md) — Magnitude-limited lens galaxy sample used in the $3\times2$pt and shear-ratio data analysis.[^raw]
- Realistic $N$-body simulations of DES data — Used to validate shear-ratio modeling against baryonic physics, non-linear galaxy bias, HOD modeling, and lens magnification.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent survey and collaboration.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary data release analyzed in this work.[^raw]
- [DES Year 1](../entities/des-y1.md) — Referenced for comparison of source redshift priors and IA model complexity (3 vs. 5 parameters).[^raw]
- [redMaGiC](../entities/redmagic.md) — Lens galaxy sample.[^raw]
- [MagLim](../entities/maglim.md) — Lens galaxy sample.[^raw]

## Concepts Covered

- **Lensing Shear Ratios** (`concepts/shear-ratios`, candidate) — Core method developed and validated in this paper.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Observable whose small-scale ratios around shared lens bins form the SR data vector.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing probe whose $S_8$ and IA constraints improve by up to 31% with SR.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic (TATT and NLA models, $a_1, a_2$) constrained by SR.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source mean redshift calibration improved by SR.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale effect tested in the power spectrum and suppressed in shear ratios.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Non-linear galaxy biasing tested and mitigated by taking ratios around shared lens bins.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — HOD modeling description tested for impact on SR.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Cross-correlation between shear and CMB lensing convergence maps noted as benefiting from SR IA constraints.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Noted in relation to recomputing the data covariance at best-fit cosmology after $3\times2$pt unblinding.[^raw]
- [$S_8$ Tension / Matter Fluctuation Amplitude](../concepts/s8-tension.md) — Cosmological parameter $S_8$ whose precision improves with SR.[^raw]

## Limitations & Caveats

- When combined with the full $3\times2$pt data vector, cosmological $S_8$ improvements from SR are milder (5–10%) than in cosmic shear alone (up to 31%), and under the simplest 1-parameter NLA model without redshift evolution the impact on $S_8$ is reduced due to milder IA–$S_8$ degeneracies.[^raw]
- The SR improvement on $S_8$ in the $3\times2$pt data is slightly larger than in the simulated analysis, potentially because the data covariance was recomputed at the best-fit cosmology after $3\times2$pt unblinding.[^raw]
- SR primarily constrains the mean of the source redshift distribution rather than its width or higher-order shape moments, requiring complementarity with methods such as clustering cross-correlations.[^raw]

## Key Figures

- `ia_3x2.pdf` — Intrinsic alignment constraints for the full $3\times2$pt combination with and without SR, showing SR pulling IA posteriors closer to the no-IA point for both lens samples.[^raw]
- `ia_data.png` — SR data constraints on intrinsic alignments, consistent with no IA along a degeneracy direction between $a_1$ and $a_2$.[^raw]
- `1x2_sim.png`, `2x2_sim.png`, `3x2_sim.png` — Simulated probe combination figures in raw directory (detailed captions in truncated sections).[^raw]
- `IA_ratios.png`, `ia_app.png`, `ia_model_validation.pdf` — Intrinsic alignment ratio and validation figures in raw directory (detailed captions in truncated sections).[^raw]
- `covs.pdf`, `deltazs_data.pdf`, `hod.png`, `hod_evolution.png`, `last_fig.pdf`, `last_fig_cs.pdf`, `mag_model_validation.pdf` — Covariance, redshift shift, HOD, magnification validation, and summary figures in raw directory (detailed captions in truncated sections).[^raw]

[^raw]: Sánchez, C. (2022). "Dark Energy Survey Year 3 results: Exploiting small-scale information with lensing shear ratios." 2022PhRvD.105h3529S.
