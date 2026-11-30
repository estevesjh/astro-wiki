---
type: Source
title: "Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data"
description: "Measures the stacked CMB-cluster lensing signal of DES Year-3 redMaPPer clusters using a tSZ-free modified quadratic estimator on SPTpol 500 deg^2 data to calibrate the mass-richness relation."
tags: ["cluster-cosmology", "cmb-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2019ApJ...872..170R", "1810.10998"]
bibcode: "2019ApJ...872..170R"
arxiv: "1810.10998"
doi: "10.3847/1538-4357/ab01ca"
year: 2019
first_author: "Raghunathan, S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...872..170R"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...872..170R"
    title: "Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data"
    author: "human:raghunathan"
    last_modified: "2019-01-01T00:00:00Z"
---

# Raghunathan (2019): Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data

## Summary

This paper measures the stacked cosmic microwave background (CMB) lensing signal around optically selected galaxy clusters from the [Dark Energy Survey (DES)](../entities/des.md) Year-3 ([DES Year 3](../entities/des-y3.md)) [redMaPPer cluster finder](../entities/redmapper.md) catalog using temperature maps from the [SPTpol](../entities/sptpol.md) 500 $\mathrm{deg}^2$ survey.[^raw] To eliminate bias from the thermal Sunyaev-Zel'dovich (tSZ) effect in temperature-based lensing reconstruction, the authors construct a modified quadratic estimator (QE) that pairs a low-noise [SPTpol](../entities/sptpol.md) 150 GHz map for small-scale lensing reconstruction with an internal tSZ-free map—built from the 95 GHz and 150 GHz channels—to estimate the background CMB gradient.[^raw]

The stacked lensing signal is detected for both the flux-limited and volume-limited samples of the [DES Year 3](../entities/des-y3.md) [redMaPPer cluster finder](../entities/redmapper.md) catalog and modeled using a Navarro-Frenk-White (NFW) density profile.[^raw] Using the volume-limited sample mass measurement together with priors on the richness and redshift evolution slopes from [DES Year 1](../entities/des-y1.md) weak lensing, the authors calibrate the normalization $A$ of the cluster mass-richness scaling relation and find results consistent with galaxy weak-lensing and previous CMB-cluster lensing studies across [Dark Energy Survey (DES)](../entities/des.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md).[^raw]

## Key Claims & Measurements

- A modified lensing quadratic estimator combining a 150 GHz map (for small-scale lensing) and an internal 95 + 150 GHz tSZ-free gradient map eliminates tSZ-induced lensing bias in CMB temperature reconstructions.[^raw]
- Stacked CMB-cluster lensing is detected for both the flux-limited and volume-limited samples of the [DES Year 3](../entities/des-y3.md) [redMaPPer cluster finder](../entities/redmapper.md) catalog, with stacked lensing masses modeled assuming an NFW profile (exact S/N and mass macro values appear in truncated sections of the source).[^raw]
- Cluster centroid uncertainties ([Cluster Miscentering](../concepts/miscentering.md)) are the dominant contributor ($\sim 3\%$) to the systematic error budget.[^raw]
- Adopting [DES Year 1](../entities/des-y1.md) weak-lensing priors on the mass-richness slope $(\alpha_0, \sigma_\alpha) = (1.356, 0.056)$ and redshift evolution $(\beta_0, \sigma_\beta) = (-0.3, 0.3)$, the posteriors on $\alpha$ and $\beta$ follow the assumed priors, and the fitted normalization $A$ is consistent with the [DES Year 1](../entities/des-y1.md) weak-lensing value $A_{\rm DES} = 3.08 \pm 0.21$ (in the paper's mass units).[^raw]
- Cross-survey richness calibration factors $\epsilon_{\rm A-B}$ (median of $\lambda_{\rm A}/\lambda_{\rm B}$ for overlapping clusters) are applied when comparing $M_{\rm vir}$ at the pivot $\lambda = 40$, $z = 0.35$: $\epsilon_{\rm Y3-Y1} = 1$, $\epsilon_{\rm Y3-SV} = 1.08$, and $\epsilon_{\rm Y3-SDSS} = 0.93$.[^raw]

## Key Equations & Formalism

- Cross-survey richness comparison factor used to align cluster richness estimates across surveys $\mathrm{A}$ and $\mathrm{B}$:
  $$\epsilon_{\rm A{\text -}B} = \mathrm{median}\!\left(\frac{\lambda_{\rm A}}{\lambda_{\rm B}}\right)$$
  where $\lambda_{\rm A}$ and $\lambda_{\rm B}$ are the richnesses of overlapping clusters in surveys $\mathrm{A}$ and $\mathrm{B}$, yielding $\epsilon_{\rm Y3{\text -}Y1} = 1$, $\epsilon_{\rm Y3{\text -}SV} = 1.08$, and $\epsilon_{\rm Y3{\text -}SDSS} = 0.93$.[^raw]
- Mass-richness ($M\text{--}\lambda$) scaling relation (referenced as Eq. `eq_ML` in the provided excerpt; full display formula truncated) parameterized by normalization $A$, richness slope $\alpha$, and redshift evolution $\beta$ around pivot richness $\lambda = 40$ and pivot redshift $z = 0.35$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $M_{\rm vir}$ | Cluster virial mass | mass units (paper convention) |
| $A$ | Normalization of the $M\text{--}\lambda$ scaling relation at $\lambda=40$, $z=0.35$ | mass units (paper convention) |
| $\alpha$ | Richness power-law slope of the $M\text{--}\lambda$ relation | dimensionless |
| $\beta$ | Redshift evolution exponent of the $M\text{--}\lambda$ relation | dimensionless |
| $\epsilon_{\rm A{\text -}B}$ | Median richness ratio $\lambda_{\rm A}/\lambda_{\rm B}$ between surveys $\mathrm{A}$ and $\mathrm{B}$ | dimensionless |
| $\kappa$ | CMB lensing convergence | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Flux-limited and volume-limited [redMaPPer cluster finder](../entities/redmapper.md) galaxy cluster catalogs.[^raw]
- [SPTpol](../entities/sptpol.md) — 500 $\mathrm{deg}^2$ CMB temperature maps at 95 GHz and 150 GHz used to construct the tSZ-free gradient map and small-scale lensing reconstruction.[^raw]
- [HEALPix](../entities/healpix.md) — Spherical pixelization and harmonic analysis routines.[^raw]
- [CAMB](../entities/camb.md) — Cosmological Boltzmann calculations.[^raw]
- **Sehgal Simulations** (`entities/sehgal-sims`, candidate) — Used for tSZ bias checks in CMB-cluster lensing reconstruction (per `tsz_bias_checks_sehgal_sims.pdf`).[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the cluster catalogs (including DES Science Verification, [DES Year 1](../entities/des-y1.md), and [DES Year 3](../entities/des-y3.md)).
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finding algorithm defining the richness-selected catalogs.
- [SPTpol](../entities/sptpol.md) — Millimeter-wave CMB polarization/temperature experiment providing the 95 GHz and 150 GHz maps.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Prior SPT survey referenced for earlier CMB-cluster lensing comparisons.
- [Planck Collaboration / CMB](../entities/planck.md) — CMB experiment referenced in literature comparisons of cluster lensing and SZ cluster masses.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey providing the ~26,000-cluster RM comparison sample.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB experiment referenced for Eddington/Malmquist bias corrections in cluster abundance analyses.
- [CMB-S4](../entities/cmb-s4.md) — Future low-noise CMB experiment motivated for polarization- and temperature-based cluster lensing.
- [CAMB](../entities/camb.md) — Cosmological Boltzmann solver acknowledged in the analysis.
- [HEALPix](../entities/healpix.md) — Pixelization library acknowledged in the analysis.

## Concepts Covered

- [Mass-Richness Scaling Relation](../concepts/mass-richness-relation.md) — Calibrates the normalization $A$ of the $M\text{--}\lambda$ relation at $\lambda = 40$, $z = 0.35$.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ selection and cross-survey calibration factor $\epsilon_{\rm A{\text -}B}$.
- [Cluster Miscentering](../concepts/miscentering.md) — Cluster centroid uncertainties identified as the dominant ($\sim 3\%$) systematic error source.
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — Combines CMB temperature lensing with optically selected [redMaPPer cluster finder](../entities/redmapper.md) clusters and compares against galaxy weak lensing.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Reference galaxy weak-lensing mass calibration studies ([DES Year 1](../entities/des-y1.md), [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md)) used for priors and consistency checks.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Notes Malmquist and Eddington bias requirements when applying scaling relations to individual cluster masses for abundance cosmology.
- **CMB-Cluster Lensing** (`concepts/cmb-cluster-lensing`, candidate) — Reconstructs cluster gravitational lensing convergence using a modified quadratic estimator on CMB temperature maps.
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sz-effect`, candidate) — Foreground contamination mitigated by an internal 95/150 GHz tSZ-free background gradient map.

## Limitations & Caveats

- Constraints on the richness slope $\alpha$ and redshift evolution $\beta$ of the $M\text{--}\lambda$ relation are dominated by the assumed [DES Year 1](../entities/des-y1.md) weak-lensing priors rather than the [SPTpol](../entities/sptpol.md) data alone.[^raw]
- Uncertainties in cluster centroiding ([Cluster Miscentering](../concepts/miscentering.md)) contribute $\sim 3\%$ to the systematic error budget and are the dominant systematic uncertainty.[^raw]
- Applying the calibrated scaling relation to infer individual cluster masses for cosmological cluster abundance analyses requires accounting for Malmquist (selection) and Eddington (mass-scatter) biases, though these corrections are not required for the stacked average mass measurement reported here.[^raw]

## Key Figures

- `M_rich_fitting_y3_v6_4_22_full_vl_JODY.pdf` — Marginalized posterior of the $M\text{--}\lambda$ normalization parameter $A$ for the volume-limited [DES Year 3](../entities/des-y3.md) RM sample compared with [DES Year 1](../entities/des-y1.md) weak-lensing results.[^raw]
- `lit_comparisons_JODY.pdf` — Comparison of $M_{\rm vir}$ at $\lambda = 40$, $z = 0.35$ across CMB-cluster lensing and galaxy weak-lensing literature using RM catalogs, normalized by the $1\sigma$ error of this work.[^raw]
- `kappa_model_MF_y3_v6_4_22_full_vl_JODY.pdf` — Matched-filter convergence ($\kappa$) model and measurement for the volume-limited [DES Year 3](../entities/des-y3.md) RM sample.[^raw]
- `kappa_model_MF_y3_v6_4_22_full_vl_radprf_JODY.pdf` — Radial $\kappa$ profile and NFW model fit for the volume-limited [DES Year 3](../entities/des-y3.md) RM sample.[^raw]
- `kappa_model_MF_y3_v6_4_22_full_curl_test_JODY.pdf` — Curl null-test diagnostic for the matched-filter lensing reconstruction on the [DES Year 3](../entities/des-y3.md) RM sample.[^raw]
- `tsz_bias_checks_sehgal_sims.pdf` — Validation of tSZ-bias removal in the modified quadratic estimator using Sehgal simulations.[^raw]

[^raw]: Raghunathan, S. (2019). "Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data." 2019ApJ...872..170R.
