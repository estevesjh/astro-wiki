---
type: Source
title: "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82"
description: "First stacked weak-lensing mass calibration of the stellar-mass-based cluster mass proxy mu_star for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82 using CS82 shear data."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2018MNRAS.474.1361P", "1708.03329"]
bibcode: "2018MNRAS.474.1361P"
arxiv: "1708.03329"
doi: "10.48550/arXiv.1708.03329"
year: 2018
first_author: "Pereira, Maria E. S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.474.1361P"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.474.1361P"
    title: "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82"
    author: "human:pereira"
    last_modified: "2018-01-01T00:00:00Z"
---

# Pereira (2018): Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82

## Summary

This paper presents the first stacked weak-lensing mass calibration of $\mu_{\star}$, a physically motivated galaxy cluster mass proxy defined as the membership-probability-weighted sum of stellar masses of both red and blue cluster member galaxies.[^raw] Using shear measurements from the CFHT Stripe 82 Survey (CS82; $127\,\mathrm{deg}^2$ effective area) and BPZ photometric redshifts, the authors calibrate the $M_{200m}$--$\mu_{\star}$ power-law scaling relation for two optical cluster samples in SDSS Stripe 82: 230 redMaPPer v6.3 clusters at $0.1 \leq z < 0.33$ and 136 Voronoi Tessellation (VT) clusters at $0.1 \leq z < 0.6$.[^raw]

To prepare the VT catalogue for weak-lensing mass calibration, the authors introduce a probabilistic membership assignment scheme ($P_{\mathrm{mem}} = P_z \cdot P_r \cdot P_c$) applied to a volume-limited galaxy subsample ($M_r < -19$), Bayesian model averaging (BMA) stellar mass estimates via FSPS, a defragmentation algorithm to remove split cluster candidates ($\sim 16\%$ of VT clusters), and a probabilistic redefinition of the VT central galaxy.[^raw] Assuming a flat $\Lambda$CDM cosmology ($\Omega_m = 0.3$, $H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) and applying miscentring corrections, they measure consistent mass-observable relations across both cluster finders and find no statistically significant redshift evolution in the VT sample between $z_{\mathrm{low}}$ ($0.1 \leq z < 0.33$) and $z_{\mathrm{high}}$ ($0.33 \leq z < 0.6$).[^raw]

## Key Claims & Measurements

- **redMaPPer $M_{200m}$--$\mu_{\star}$ calibration ($0.1 \leq z < 0.33$, 230 clusters):** At pivot $\mu_{\star}^0 = 5.16 \times 10^{12}\,M_{\odot}$, the best-fit power-law parameters are $M_0 = (1.77 \pm 0.36) \times 10^{14}\,h^{-1}\,M_{\odot}$ and $\alpha = 1.74 \pm 0.62$, with uncertainty comparable to the $M_{200m}$--$\lambda$ relation on the same sample.[^raw]
- **VT $M_{200m}$--$\mu_{\star}$ calibration ($z_{\mathrm{low}}$, $0.1 \leq z < 0.33$):** At pivot $\mu_{\star}^0 = 7.30 \times 10^{12}\,M_{\odot}$, the best-fit parameters are $M_0 = (4.31 \pm 0.89) \times 10^{14}\,h^{-1}\,M_{\odot}$ and $\alpha = 0.59 \pm 0.54$, consistent within $1.5\sigma$ with the redMaPPer $z_{\mathrm{low}}$ calibration.[^raw]
- **VT $M_{200m}$--$\mu_{\star}$ calibration ($z_{\mathrm{high}}$, $0.33 \leq z < 0.6$):** At pivot $\mu_{\star}^0 = 6.30 \times 10^{12}\,M_{\odot}$, the best-fit parameters are $M_0 = (3.67 \pm 0.56) \times 10^{14}\,h^{-1}\,M_{\odot}$ and $\alpha = 0.68 \pm 0.49$, showing no detectable redshift evolution at the precision of the dataset.[^raw]
- **VT cluster defragmentation:** Cross-matching VT against redMaPPer ($\theta < 1\;\mathrm{arcmin}$, $\Delta z < 0.05$) revealed cluster fragmentation; applying the $P_{\mathrm{mem}}$-based defragmentation algorithm removes $\sim 16\%$ of VT candidates in $0.1 \leq z < 0.6$.[^raw]
- **redMaPPer $M_{200m}$--$\lambda$ consistency:** The measured $M_{200m}$--$\lambda$ relation in $z_{\mathrm{low}}$ agrees with literature calibrations from Simet et al. (2017), Melchior et al. (2017; $0.2 \leq z < 0.4$), and Oguri et al. (2014; $0.1 < z < 0.3$).[^raw]

## Key Equations & Formalism

- **Probabilistic cluster membership:**
  $$P_{\mathrm{mem}} = P_z \cdot P_r \cdot P_c$$
  where $P_z$ is the galaxy redshift PDF integrated within $\Delta z = 0.1$ of the cluster, $P_r$ assumes a projected Navarro-Frenk-White (NFW) profile within $3\;\mathrm{Mpc}$, and $P_c$ is the sum of red-sequence and blue-cloud probabilities from a two-component Gaussian mixture model.[^raw]

- **Stellar-mass proxy $\mu_{\star}$:**
  $$\mu_{\star} = \sum_{i} P_{\mathrm{mem},i} M_{\star,i}$$
  where $M_{\star,i}$ is the BMA stellar mass of member galaxy $i$ evaluated at the host cluster redshift $z_j$ for galaxies with $M_r < -19$.[^raw]

- **VT defragmentation overlap fractions:**
  $$f_{ij} = \frac{P_{\mathrm{match}}}{P_i}, \quad f_{ji} = \frac{P_{\mathrm{match}}}{P_j}$$
  where $P_i = \sum P_{\mathrm{mem}}^i$, $P_j = \sum P_{\mathrm{mem}}^j$, and $P_{\mathrm{match}}$ is the summed membership probability of shared members for pairs separated by less than the larger $R_{200}$ and $\Delta z < 0.05$; cluster $i$ is retained if $f_{ij} \leq f_{ji}$.[^raw]

- **Redefined VT central galaxy probability proxy:**
  $$P_{\mathrm{cen}}^{\star} \propto \max(P_{\mathrm{mem}})$$
  defining the cluster centre as the member galaxy with maximum membership probability rather than the highest-density VT cell.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mu_{\star}$ | Total membership-weighted cluster stellar mass proxy | $M_{\odot}$ |
| $\mu_{\star}^{0}$ | Pivot value of $\mu_{\star}$ in the mass-observable relation | $M_{\odot}$ |
| $\lambda$ | redMaPPer optical richness ($\sum p_{\mathrm{mem}}$) | dimensionless |
| $P_{\mathrm{mem}}$ | Galaxy cluster membership probability ($P_z \cdot P_r \cdot P_c$) | dimensionless |
| $M_{\star,i}$ | Individual galaxy stellar mass evaluated at host cluster redshift | $M_{\odot}$ |
| $M_{200m}$ | Cluster halo mass within $R_{200}$ relative to mean matter density | $h^{-1}\,M_{\odot}$ |
| $M_0$ | Normalization of the $M_{200m}$--$\mu_{\star}$ power-law at $\mu_{\star}^{0}$ | $10^{14}\,h^{-1}\,M_{\odot}$ |
| $\alpha$ | Power-law slope of the $M_{200m}$--$\mu_{\star}$ relation | dimensionless |
| $N_{\mathrm{VT}}$ | Raw number of Voronoi Tessellation member cells | dimensionless |
| $P_{\mathrm{cen}}^{\star}$ | Unnormalized centring probability proxy for redefined VT central galaxy | dimensionless |
| $f_{ij}$ | Defragmentation member-overlap fraction ($P_{\mathrm{match}} / P_i$) | dimensionless |
| $\Delta\Sigma$ | Stacked weak-lensing excess surface mass density profile | physical coordinates |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 single-epoch $ugriz$ photometry for redMaPPer v6.3 clusters and Stripe 82 co-add imaging for VT v1.10 clusters.[^raw]
- **CFHT Stripe 82 Survey (CS82)** (`entities/cs82`, candidate) — $i^{\prime}$-band MegaCam weak-lensing shear catalog covering $127\,\mathrm{deg}^2$ effective area ($i^{\prime} < 24$, mean seeing $0.6\;\mathrm{arcsec}$).[^raw]
- [redMaPPer](../entities/redmapper.md) — Public SDSS DR8 v6.3 red-sequence cluster catalog (230 clusters in CS82 footprint at $0.1 \leq z_{\lambda} < 0.33$).[^raw]
- **Voronoi Tessellation (VT) cluster finder** (`entities/voronoi-tessellation`, candidate) — Geometric, colour-agnostic cluster finder applied to the SDSS Stripe 82 co-add (136 clusters with $N_{\mathrm{VT}} > 20$ at $0.1 \leq z < 0.6$).[^raw]
- **UKIRT Infrared Deep Sky Survey (UKIDSS)** (`entities/ukidss`, candidate) — $YJHK$ NIR photometry combined with SDSS co-add for CS82 photometric redshifts.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift code used for CS82 galaxy photo-$z$s.[^raw]
- [Lensfit](../entities/lensfit.md) — Bayesian surface-brightness profile-fitting code used to measure CS82 galaxy shapes.[^raw]
- [kcorrect](../entities/kcorrect.md) — Template-fitting code (`v4_2`) used for $K$-corrections to rest-frame $M_r$.[^raw]
- **FSPS** (`entities/fsps`, candidate) — Stellar population synthesis code (with Padova isochrones and Miles libraries) used in BMA stellar mass estimation.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging survey for Stripe 82 co-add and DR8 cluster catalogs.[^raw]
- [redMaPPer](../entities/redmapper.md) — Benchmark red-sequence optical cluster finder and richness estimator $\lambda$.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Referenced for wide-field weak-lensing cluster mass calibration and companion $\mu_{\star}$ X-ray validation.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Referenced via companion $T_X$--$\mu_{\star}$ and $M$--$\lambda$ X-ray calibration studies.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Referenced via literature X-ray richness-mass scatter comparisons.[^raw]
- **CFHT Stripe 82 Survey (CS82)** (`entities/cs82`, candidate) — Weak-lensing shear catalog defining the analysis footprint.[^raw]
- **Voronoi Tessellation (VT) cluster finder** (`entities/voronoi-tessellation`, candidate) — Geometric cluster finder calibrated with $\mu_{\star}$.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Referenced as wide-field lensing precursor whose pipeline informed CS82.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Referenced among ongoing wide-field weak-lensing surveys.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Referenced as deeper ongoing survey covering Stripe 82.[^raw]

## Concepts Covered

- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked $\Delta\Sigma$ profiles in $\lambda$ and $\mu_{\star}$ bins used to estimate $M_{200m}$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Power-law calibration of $M_{200m}$ against both $\lambda$ and $\mu_{\star}$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Comparison between red-sequence richness $\lambda$, raw $N_{\mathrm{VT}}$, and stellar-mass proxy $\mu_{\star}$.[^raw]
- [Miscentering](../concepts/miscentering.md) — Applied in mass estimation and addressed via probabilistic redefinition of the VT central galaxy ($P_{\mathrm{cen}}^{\star}$).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Handled in 2D VT cell construction via photo-$z$ shells and galaxy two-point correlation density thresholds.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for unbiased, selection-agnostic cluster mass proxies for cosmological constraints.[^raw]
- [Percolation](../concepts/percolation.md) — Contrast between redMaPPer probabilistic percolation and VT cluster fragmentation/defragmentation.[^raw]

## Limitations & Caveats

- The redMaPPer sample is limited to $0.1 \leq z_{\lambda} < 0.33$ because single-epoch SDSS DR8 imaging is most reliable at low redshift, whereas the VT sample extends to $0.33 \leq z_{\mathrm{high}} < 0.6$ using the deeper SDSS Stripe 82 co-add.[^raw]
- The VT sample is restricted to $N_{\mathrm{VT}} > 20$ to exclude poorly detected galaxy groups, yielding 136 clusters in the $127\,\mathrm{deg}^2$ unmasked CS82 footprint.[^raw]
- Approximately $16\%$ of VT clusters in $0.1 \leq z < 0.6$ were affected by fragmentation into multiple components prior to applying the $P_{\mathrm{mem}}$-based defragmentation step.[^raw]
- Statistical uncertainties on the VT slope ($\alpha = 0.59 \pm 0.54$ at $z_{\mathrm{low}}$ and $\alpha = 0.68 \pm 0.49$ at $z_{\mathrm{high}}$) preclude detecting redshift evolution in the mass--$\mu_{\star}$ relation at the current precision.[^raw]
- At low redshift ($z < 0.33$), most cluster galaxies already lie on the red sequence, so differences between $\lambda$ and $\mu_{\star}$ driven by blue star-forming members are expected to become more pronounced only at higher redshifts.[^raw]

## Key Figures

- `mass_richness_lowz_lambda_Simetpivot40_x_melchiorpivot30_x_MEpivot40Misc200mV2Oguri.pdf` — Comparison of the redMaPPer $M_{200m}$--$\lambda$ relation in $z_{\mathrm{low}}$ with literature results from Simet et al. (2017), Melchior et al. (2017), and Oguri et al. (2014).[^raw]
- `mass_richness_lowz_mustar_MEpivotMedianMiscV2.pdf` — Miscentring-corrected $M_{200m}$--$\mu_{\star}$ calibration with $2\sigma$ confidence intervals for redMaPPer clusters in $z_{\mathrm{low}}$ ($\mu_{\star}^0 = 5.16 \times 10^{12}\,M_{\odot}$).[^raw]
- `mass_richness_VT_lowz_mustar_MEpivotMedianMiscV2_joinedplots.pdf` — Miscentring-corrected $M_{200m}$--$\mu_{\star}$ calibration for VT clusters in $z_{\mathrm{low}}$ ($\mu_{\star}^0 = 7.30 \times 10^{12}\,M_{\odot}$) overlaid with redMaPPer $z_{\mathrm{low}}$ $2\sigma$ confidence intervals.[^raw]
- `mass_richness_VT_midz_mustar_MEpivotMedianMiscV2.pdf` — Miscentring-corrected $M_{200m}$--$\mu_{\star}$ calibration for VT clusters in $z_{\mathrm{high}}$ ($\mu_{\star}^0 = 6.30 \times 10^{12}\,M_{\odot}$).[^raw]
- `DS_rm_lowz_lambda_and_mu_star_final.pdf` — Stacked $\Delta\Sigma$ profile figure present in the raw archive for redMaPPer $z_{\mathrm{low}}$ binned in $\lambda$ and $\mu_{\star}$.[^raw]
- `DS_vt_lowz_mu_star_final.pdf` — Stacked $\Delta\Sigma$ profile figure present in the raw archive for VT $z_{\mathrm{low}}$ binned in $\mu_{\star}$.[^raw]
- `DS_vt_midz_mu_star_final.pdf` — Stacked $\Delta\Sigma$ profile figure present in the raw archive for VT $z_{\mathrm{high}}$ binned in $\mu_{\star}$.[^raw]
- `redshift_dist_vt_x_rm_final.pdf` — Redshift distribution comparison figure present in the raw archive for VT and redMaPPer clusters.[^raw]

[^raw]: Pereira, Maria E. S. (2018). "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82." 2018MNRAS.474.1361P.
