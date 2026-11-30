---
type: Source
title: "Euclid: Modelling observational effects in cluster counts and cluster clustering"
description: "Quantifies the impact of redshift-space distortions, photometric redshift uncertainties, and mass-richness scatter on Euclid-like galaxy cluster number counts, clustering, and their joint cosmological constraints."
tags: ["cluster-cosmology", "euclid", "cluster-clustering", "number-counts", "author-selection"]
author_selection: true
aliases: ["2026A&A...709A.102F", "2510.13509"]
bibcode: "2026A&A...709A.102F"
arxiv: "2510.13509"
doi: "10.1051/0004-6361/202557708"
year: 2026
first_author: "Fumagalli, A."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...709A.102F"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...709A.102F"
    title: "Euclid: Modelling observational effects in cluster counts and cluster clustering"
    author: "human:fumagalli"
    last_modified: "2026-01-01T00:00:00Z"
---

# Fumagalli (2026): Euclid: Modelling observational effects in cluster counts and cluster clustering

## Summary
This paper presents a framework for extracting cosmological constraints from the combination of galaxy cluster number counts, cluster clustering (two-point correlation function, 2PCF, monopole), and weak-lensing mass calibration in a survey with mass selection, sky coverage, and depth comparable to [Euclid](../entities/euclid.md).[^raw] Extending earlier models, the authors explicitly incorporate redshift-space distortions (RSDs) alongside observational uncertainties—specifically photometric redshift (photo-$z$) errors and scatter in the mass-richness relation—and assess their impact on the observables and their covariance matrices.[^raw]

The methodology is validated using 1000 [Euclid](../entities/euclid.md)-like light cones generated with the **PINOCCHIO** (`entities/pinocchio`, candidate) code, onto which photometric and richness measurement errors are applied.[^raw] Likelihood analyses are performed across multiple probe combinations and modelling configurations to constrain $\Omega_{\mathrm{m}}$, $\sigma_8$, and four mass-richness scaling relation parameters.[^raw] The results demonstrate that combining number counts, clustering, and weak-lensing mass calibration yields the tightest, best-centred cosmological constraints and reduces sensitivity to prior-volume effects and covariance cosmology dependence, while also showing that neglecting RSDs and photo-$z$ uncertainties in the number count covariance biases posterior amplitudes.[^raw]

## Key Claims & Measurements
- Numerical covariances show no significant cross-correlation between cluster number counts and the 2PCF, with a Pearson correlation factor consistent with zero, confirming the two statistics are independent.[^raw]
- Combining cluster number counts, cluster clustering, and weak-lensing mass calibration (full-probe analysis) yields a Figure of Merit (FoM) improvement of more than $300\%$ compared to the standard combination of number counts and weak-lensing masses, while being better centred on the input cosmology and less affected by prior-volume effects.[^raw]
- Including the cosmology dependence of the clustering covariance increases the constraining power of clustering alone by about $40\%$, though this gain disappears when number counts are added because number counts already encapsulate that information.[^raw]
- Photo-$z$ uncertainties dominate the redshift-distortion impact on the 2PCF: an optimistic uncertainty of $\sigma_{z0} = 0.005$ reduces the cosmological FoM by less than $10\%$, whereas a conservative uncertainty of $\sigma_{z0} = 0.01$ broadens the posteriors and decreases the FoM by $20$--$30\%$.[^raw]
- Secondary redshift distortions—RSDs, IR resummation, and geometric distortions—have an almost negligible impact ($\lesssim 5\%$) on the FoM for clustering alone and around $10\%$ for the full-probe combination, but omitting proper RSD modelling shifts the contours by about $2\sigma$.[^raw]
- While most linear-regime cosmological information in clustering resides at large scales ($r = 60$--$130\,h^{-1}\,\mathrm{Mpc}$), smaller scales add constraining power, whereas extending beyond $130\,h^{-1}\,\mathrm{Mpc}$ brings no significant improvement.[^raw]
- RSDs increase the number count sample variance while photo-$z$ uncertainties decrease it; neglecting these effects in the number count covariance underestimates the posterior amplitude by about $20\%$ in the $\sigma_{z0} = 0.01$ photo-$z$ case and degrades the full-probe FoM by $10\%$.[^raw]
- In the number count covariance, the hexadecapole ($\ell = 4$) contribution is negligible, allowing the multipole expansion to be restricted to the monopole and quadrupole terms via an effective power spectrum model.[^raw]

## Key Equations & Formalism
- The explicit mathematical equations (including the effective power spectrum model for the number count covariance and the four-parameter mean and variance of the mass-richness scaling relation $P(\lambda_{\mathrm{obs}}|M)$) appear in the truncated middle sections of the source text and are not reproduced verbatim in the provided excerpt.[^raw]
- From the available text, the formalism models number counts and the 2PCF monopole across multiple redshift bins out to $z = 2$, incorporating RSDs (monopole and quadrupole, with $\ell = 4$ neglected), photo-$z$ errors parameterized by $\sigma_{z0}$, and a mass-richness relation $P(\lambda_{\mathrm{obs}}|M)$ with four scaling parameters, alongside cosmological parameters $\Omega_{\mathrm{m}}$ and $\sigma_8$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{m}}$ | Matter density parameter | dimensionless |
| $\sigma_8$ | Amplitude of linear matter fluctuations on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $z$ | Redshift | dimensionless |
| $\sigma_{z0}$ | Photometric redshift uncertainty parameter | dimensionless |
| $P(\lambda_{\mathrm{obs}}\mid M)$ | Mass-richness scaling relation (observed richness given halo mass) | dimensionless |
| $r$ | Comoving pair separation scale in the 2PCF | $h^{-1}\,\mathrm{Mpc}$ |
| $\ell$ | Multipole order of the clustering power spectrum / correlation function | dimensionless |
| $\mathrm{FoM}$ | Figure of Merit for cosmological parameter constraints | dimensionless |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Target survey configuration (mass selection, sky coverage, and depth out to $z = 2$) modelled in the forecast.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — Used to generate 1000 [Euclid](../entities/euclid.md)-like light-cone mock catalogues for covariance estimation and likelihood validation.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Primary survey context for the cluster counts and clustering forecast.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — Light-cone simulation code used to produce the 1000 mock catalogues.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint cosmological inference from cluster number counts, clustering, and weak-lensing mass calibration.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Four-parameter $P(\lambda_{\mathrm{obs}}|M)$ scaling relation jointly constrained with $\Omega_{\mathrm{m}}$ and $\sigma_8$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Observed optical richness $\lambda_{\mathrm{obs}}$ with measurement errors injected into the mocks.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Redshift-dependent halo abundance providing cosmological constraining power across multiple redshift bins.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Highlighted as an unquantified systematic whose impact on counts, clustering, and their combination remains to be tested.[^raw]
- **Cluster Clustering (2PCF)** (`concepts/cluster-clustering`, candidate) — Monopole two-point correlation function combined with number counts and weak-lensing masses.[^raw]
- [Redshift-Space Distortions (RSDs)](../concepts/redshift-space-distortions.md) — Velocity-induced clustering and number-count sample-variance distortions modelled in the observables and covariance.[^raw]

## Limitations & Caveats
- The analysis assumes optimistic $1\%$ weak-lensing mass calibration out to $z = 2$ and neglects potential model systematics such as uncertainties in $P(\lambda_{\mathrm{obs}}|M)$ at high redshift.[^raw]
- The impact of [Projection Effects](../concepts/projection-effects.md) on cluster number counts, clustering, and their combination is not quantified in this work.[^raw]
- Cross-correlations between weak-lensing mass estimates and both cluster counts and clustering are neglected and remain to be tested.[^raw]
- Effects of the survey mask and heterogeneous survey regions on the clustering and number count covariances are not yet included.[^raw]
- Higher-order clustering multipoles ($\ell > 0$) are excluded from the likelihood; because photo-$z$ uncertainties induce a non-negligible signal in these multipoles, including them could further tighten parameter constraints.[^raw]

## Key Figures
- `NC_cov_sim_z_comp.png` — Number count sample covariance terms from numerical simulations across redshift-distortion settings (undistorted, RSDs, RSDs with $\sigma_{z0}=0.005$ and $\sigma_{z0}=0.01$, and photo-$z$ only with $\sigma_{z0}=0.01$).[^raw]
- `NC_cov_rsd.png` — Comparison of numerical number count covariance terms (diagonal shot-noise, diagonal sample variance, and off-diagonal mass and redshift terms) against analytical monopole and effective power spectrum models.[^raw]
- `post_NCcov.png` — Marginalised 68% and 95% posterior contours from number counts and number counts plus clustering, with and without redshift-distortion modelling in the number count covariance.[^raw]
- `2pcf_phz.png` — Two-point correlation function figure included in the raw paper directory (detailed caption in truncated body).[^raw]
- `2pcf_rsd.png` — Two-point correlation function RSD figure included in the raw paper directory (detailed caption in truncated body).[^raw]
- `cov_diff.png` — Covariance comparison figure included in the raw paper directory (detailed caption in truncated body).[^raw]
- `cross_cov.png` — Cross-covariance figure included in the raw paper directory (detailed caption in truncated body).[^raw]
- `cross_logl.png` — Cross-likelihood / correlation figure included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_bcorr_new.png` — Posterior comparison figure included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_cosmocov.png` — Posterior constraints under cosmology-dependent covariance included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_cphzbias.png` — Posterior constraints under photo-$z$ bias included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_phz_CL_M_new.png` — Posterior constraints across photo-$z$ settings included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_probes_01_new.png` — Posterior comparison across probe combinations included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_rscales_CL_M_new.png` — Posterior constraints across clustering scale cuts included in the raw paper directory (detailed caption in truncated body).[^raw]
- `post_zdist_CL_M_new.png` — Posterior constraints under secondary redshift distortions included in the raw paper directory (detailed caption in truncated body).[^raw]

[^raw]: Fumagalli, A. (2026). "Euclid: Modelling observational effects in cluster counts and cluster clustering." 2026A&A...709A.102F.
