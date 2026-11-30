---
type: Source
title: "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue"
description: "Measures spectroscopic velocity dispersions for 126 DES Y3 redMaPPer clusters, revealing a bimodal velocity dispersion–richness relation driven by high-velocity-dispersion outliers from line-of-sight projection effects at low richness and high redshift."
tags: ["cluster-cosmology", "velocity-dispersion", "projection-effects", "author-selection"]
author_selection: true
aliases: ["2022MNRAS.514.4696W", "2107.07631"]
bibcode: "2022MNRAS.514.4696W"
arxiv: "2107.07631"
doi: "10.1093/mnras/stac1623"
year: 2022
first_author: "Wetzell, V."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:02Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.514.4696W"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.514.4696W"
    title: "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue"
    author: "human:wetzell"
    last_modified: "2022-01-01T00:00:00Z"
---

# Wetzell (2022): Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue

## Summary
This paper investigates cluster selection and optical richness estimation ($\lambda$) in the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) v6.4.22+2 catalog (covering 4946 deg$^2$ in $griz$ with $\lambda > 20$) by measuring individual spectroscopic velocity dispersions for 126 galaxy clusters.[^raw] Using archival spectroscopy from [SDSS](../entities/sdss.md) DR14, [OzDES](../entities/ozdes.md), and DES photometric redshift calibration catalogs, the authors select clusters with at least 15 spectroscopic member galaxies after interloper rejection and compute cluster redshifts via the biweight location estimator and velocity dispersions via both the biweight scale ($\sigma_{BI}$) and gapper ($\sigma_G$) estimators with 10,000 bootstrap resamplings.[^raw]

The resulting $\sigma_G$--$\lambda$ relation exhibits a bimodal distribution: while the majority of clusters follow a power-law scaling consistent with previous [SDSS](../entities/sdss.md) studies ($\sigma \propto \lambda^{0.44}$), a significant outlier population exhibits high velocity dispersions for their richness.[^raw] These outliers constitute 17% of the full sample, 22% of clusters with $\lambda < 70$, and 55% of $\lambda < 70$ clusters at $z > 0.5$.[^raw] Cross-referencing with archival [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) data for 62 unique clusters shows that while a couple of outliers are genuinely hot, X-ray bright systems (including Abell 209, which was miscentered due to DES survey masking), most outliers have low X-ray temperatures/luminosities or are X-ray undetected, indicating that line-of-sight [Projection Effects](../concepts/projection-effects.md) significantly impact [redMaPPer](../entities/redmapper.md) selection at low richness and high redshift.[^raw]

## Key Claims & Measurements
- **Sample size and spectroscopic completeness:** 126 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) ($\lambda > 20$) clusters have $\ge 15$ spectroscopic member galaxies after velocity-offset interloper rejection, and 76 clusters have $\ge 20$ spectroscopic members.[^raw]
- **Estimator agreement:** The biweight scale estimates ($\sigma_{BI}$) for 125 of the 126 clusters lie within the 68% bootstrap confidence intervals of the gapper velocity dispersion estimates ($\sigma_G$).[^raw]
- **Bimodal $\sigma_G$--$\lambda$ residual distribution:** Relative to the [SDSS](../entities/sdss.md) redMaPPer trend line ($\sigma \propto \lambda^{0.44}$, $z_p = 0.171$, $\beta = 0.54$), a double Gaussian fit to the velocity dispersion residuals yields a main population peaked at $-131\textrm{ km s}^{-1}$ with width $126\textrm{ km s}^{-1}$ and an outlier population peaked at $492\textrm{ km s}^{-1}$ with width $333\textrm{ km s}^{-1}$.[^raw]
- **Outlier fraction:** Clusters whose 68% lower confidence limit on $\sigma_G$ exceeds $1\sigma$ above the main population relation account for 17% of the total sample, 22% of systems with $\lambda < 70$, and 55% of $\lambda < 70$ systems at $z > 0.5$.[^raw]
- **Redshift and central galaxy velocity offsets:** The standard deviation of the offset between the [redMaPPer](../entities/redmapper.md) photometric cluster redshift and the spectroscopic biweight location is $\sigma/(1+z) = 0.0067$, while central galaxy velocity offsets have a standard deviation of $0.0018$ (with tails reaching up to $2000\textrm{ km s}^{-1}$ due to miscentering or mergers).[^raw]
- **X-ray properties of outliers:** Among 62 clusters with archival [Chandra X-ray Observatory](../entities/chandra.md) (30) or [XMM-Newton](../entities/xmm-newton.md) (43; 11 in common) data, 6 of 10 X-ray detected outliers are miscentered by $\ge 100$ kpc.[^raw] Excluding `MEM_MATCH_ID = 1688` (Abell 209 at $z=0.206$, miscentered due to masked DES data and assigned $\lambda = 27$), all other X-ray detected outliers are miscentered by $<1$ Mpc with $\lambda$ changing by $<15\%$ when recentered on the X-ray peak.[^raw]

## Key Equations & Formalism
- **Peculiar velocity of potential member galaxies:**
  $$v = c\ \frac{z_i - C_{BI}}{1 + C_{BI}}$$
  where $c$ is the speed of light in $\textrm{km s}^{-1}$, $z_i$ is the galaxy spectroscopic redshift, and $C_{BI}$ is the cluster redshift from the biweight location estimator.[^raw]
- **Richness-dependent interloper rejection cut:**
  $$|v| \leq (3000\textrm{ km s}^{-1})\left(\frac{\lambda}{20}\right)^{0.45}$$
  where $\lambda$ is the [redMaPPer](../entities/redmapper.md) optical richness of the cluster.[^raw]
- **Biweight location estimator:**
  $$C_{BI}(Z) = M + \frac{\sum_{|u_i|<1}(z_i-M)(1-u_i^2)^2}{\sum_{|u_i|<1}(1-u_i^2)^2}, \quad u_i = \frac{z_i - M}{C\,\mathrm{MAD}(z_i)}$$
  where $M$ is the sample median, $\mathrm{MAD}(z_i) = \mathrm{median}(|z_i - M|)$, and $C=6$ is the tuning constant (iterated 10 times).[^raw]
- **Biweight scale estimator:**
  $$\sigma_{BI}^2 = N_{\rm members}\frac{\sum_{|u_i|<1}(1-u_i^2)^4(v_i-\overline{v})^2}{D(D-1)}, \quad D = \sum_{|u_i|<1}(1-u_i^2)(1-5u_i^2)$$
  where $\overline{v}$ is the mean peculiar velocity, $u_i = (v_i - \overline{v}) / (C\,\mathrm{MAD}(v_i))$ with tuning constant $C=9$, iterated with $3\sigma$ clipping.[^raw]
- **Gapper scale estimator:**
  $$\sigma_G = \frac{\sqrt{\pi}}{n(n-1)}\sum_{i=1}^{n-1} w_i g_i, \quad g_i = v_{i+1} - v_i, \quad w_i = i(n-i)$$
  where $v_i$ are the ordered peculiar velocities of the $n = N_{\rm members}$ cluster galaxies.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical cluster richness | dimensionless |
| $P_{\rm MEM}$ | redMaPPer galaxy membership probability | dimensionless |
| $C_{BI}$ | Cluster redshift from biweight location estimator | dimensionless |
| $v$ | Galaxy line-of-sight peculiar velocity | $\textrm{km s}^{-1}$ |
| $\sigma_{BI}$ | Cluster velocity dispersion from biweight scale estimator | $\textrm{km s}^{-1}$ |
| $\sigma_G$ | Cluster velocity dispersion from gapper scale estimator | $\textrm{km s}^{-1}$ |
| $N_{\rm members}$ | Number of spectroscopic member galaxies in a cluster | dimensionless |
| $T_X$ | X-ray gas temperature within $r_{2500}$ | keV |
| $L_X$ | X-ray luminosity within $r_{2500}$ (or 500 kpc aperture upper limit) | $\textrm{erg s}^{-1}$ |
| $R_\lambda$ | redMaPPer cluster radius | arcmin / physical |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — DES Y3 Gold $griz$ optical imaging catalog (4946 deg$^2$) from which clusters are selected.[^raw]
- [redMaPPer](../entities/redmapper.md) — Version 6.4.22+2 red-sequence cluster finder ($\lambda > 20$ full and volume-limited catalogs).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Archival DR14 spectroscopic redshifts for cluster member galaxies.[^raw]
- [OzDES](../entities/ozdes.md) — OzDES Global Redshift Catalog providing archival member spectroscopy in the DES supernova fields.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray observations for 30 clusters, reduced with **MATCha** (`entities/matcha`, candidate).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray observations for 43 clusters, reduced with [XCS](../entities/xcs.md).[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent wide-area optical imaging survey.
- [DES Year 3](../entities/des-y3.md) — Primary optical cluster and member dataset.
- [DES Year 1](../entities/des-y1.md) — Baseline comparison for survey area ($\sim 2.7\times$ increase in Y3).
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm evaluated dynamically and via X-ray cross-matching.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of archival spectroscopy and baseline $\sigma_v$--$\lambda$ scaling relation.
- [Chandra X-ray Observatory](../entities/chandra.md) — Source of archival X-ray temperatures and luminosities.
- [XMM-Newton](../entities/xmm-newton.md) — Source of archival X-ray temperatures, luminosities, and imaging.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced for SZ-selected [Mass-Richness Relation](../concepts/mass-richness-relation.md) contamination comparisons.
- [Planck](../entities/planck.md) — Referenced in the introduction for CMB/cluster cosmological context.

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Probed via $\lambda$--$\sigma_G$ scaling and X-ray consistency.
- [Projection Effects](../concepts/projection-effects.md) — Identified as the primary driver of high-$\sigma_G$ outliers at $\lambda < 70$ and $z > 0.5$.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Examined via redMaPPer selection of low-mass systems boosted by line-of-sight structure.
- [Miscentering](../concepts/miscentering.md) — Quantified against X-ray peaks ($\ge 100$ kpc offsets in 6/10 X-ray detected outliers) and central galaxy velocity offsets.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Evaluated indirectly using velocity dispersion and $T_X$/$L_X$ as dynamical and X-ray mass proxies.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint comparison of optical richness, spectroscopic kinematics, and X-ray $T_X$/$L_X$.
- [Percolation](../concepts/percolation.md) — Inherent to the redMaPPer red-sequence matched-filter algorithm.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating context for calibrating optical cluster selection and mass systematics.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Referenced for cosmological sensitivity of cluster counts.

## Limitations & Caveats
- **Archival spectroscopic selection:** Spectroscopic redshifts come from heterogeneous archival surveys without modeling target-selection biases.[^raw]
- **Sparse member sampling:** Requiring $\ge 15$ spectroscopic members restricts the sample to 126 clusters and leaves individual velocity dispersion estimates susceptible to sparse sampling or unrejected interlopers/mergers.[^raw]
- **Shallow X-ray coverage:** Only 62 of 126 clusters have archival X-ray data, and several velocity dispersion outliers are X-ray undetected with $3\sigma$ $L_X$ upper limits too shallow to definitively distinguish low-mass virialized clusters from filamentary projections.[^raw]
- **No $P_{\rm MEM}$ cut applied:** Filtering members by $P_{\rm MEM}$ was avoided because it severely reduced sample size without substantially lowering the outlier fraction.[^raw]

## Key Figures
- `1688_XMM.png` — [XMM-Newton](../entities/xmm-newton.md) image of Abell 209 ($z=0.206$) showing the offset [redMaPPer](../entities/redmapper.md) position and radius ($R_\lambda = 5$ arcmin) for `MEM_MATCH_ID = 1688` ($\lambda = 27$, $z = 0.21$).[^raw]
- `1688_rband_overlay.png` — DES Y3A2 $r$-band image of `MEM_MATCH_ID = 1688` with X-ray contours and [redMaPPer](../entities/redmapper.md) region overlaid, illustrating missing-data masking at the Abell 209 center.[^raw]
- `All_stacked_narrow.png` — Stacked velocity distribution across clusters.[^raw]
- `bootstrap_gallery_1.png` — Gallery of bootstrap velocity dispersion distributions for individual clusters.[^raw]
- `bootstrap_gallery_2.png` — Gallery of bootstrap velocity dispersion distributions for individual clusters.[^raw]
- `bootstrap_gallery_3.png` — Gallery of bootstrap velocity dispersion distributions for individual clusters.[^raw]
- `center_offsets.png` — Distribution of central galaxy velocity/redshift offsets.[^raw]
- `high_z_pmem_hist.png` — Membership probability ($P_{\rm MEM}$) histogram for high-redshift clusters.[^raw]
- `lambda_z_vs_sigma_z_vel_disp_outlier.png` — Comparison of richness and redshift distributions for velocity dispersion outliers.[^raw]
- `low_z_pmem_hist.png` — Membership probability ($P_{\rm MEM}$) histogram for low-redshift clusters.[^raw]
- `lx_lambda_new_04_22.png` — X-ray luminosity ($L_X$) versus richness ($\lambda$) relation.[^raw]
- `lx_sigma_new_04_22.png` — X-ray luminosity ($L_X$) versus velocity dispersion ($\sigma_G$) relation.[^raw]
- `main_pmem_hist.png` — Membership probability ($P_{\rm MEM}$) histogram for the main cluster population.[^raw]
- `out_pmem_hist.png` — Membership probability ($P_{\rm MEM}$) histogram for the outlier cluster population.[^raw]
- `outlier_hist.png` — Histogram of velocity dispersion outlier properties.[^raw]

[^raw]: Wetzell, V. (2022). "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue." 2022MNRAS.514.4696W.
