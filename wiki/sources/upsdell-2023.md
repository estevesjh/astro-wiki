---
type: Source
title: "The XMM cluster survey: exploring scaling relations and completeness of the dark energy survey year 3 redMaPPer cluster catalogue"
description: "Cross-matches DES Year 3 redMaPPer clusters against XMM Cluster Survey (XCS) detections over 57.4 deg^2 to test low-richness completeness and compare optical vs. X-ray scaling relations."
tags: ["cluster-cosmology", "scaling-relations", "x-ray-optical-crossmatch", "author-selection"]
author_selection: true
aliases: ["2023MNRAS.522.5267U", "2304.13570"]
bibcode: "2023MNRAS.522.5267U"
arxiv: "2304.13570"
doi: "10.1093/mnras/stad1220"
year: 2023
first_author: "Upsdell, E. W."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.522.5267U"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.522.5267U"
    title: "The XMM cluster survey: exploring scaling relations and completeness of the dark energy survey year 3 redMaPPer cluster catalogue"
    author: "human:upsdell"
    last_modified: "2023-01-01T00:00:00Z"
---

# Upsdell (2023): The XMM cluster survey: exploring scaling relations and completeness of the dark energy survey year 3 redMaPPer cluster catalogue

## Summary
Motivated by the cosmological parameter tension found in the [DES Year 1](../entities/des-y1.md) cluster abundance and stacked weak-lensing analysis—which weakens when clusters with $\lambda < 30$ are excluded—this paper investigates the completeness, purity, and scaling relations of low-richness optical clusters.[^raw] The authors cross-match the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) cluster catalogue against serendipitous X-ray cluster detections from the [XMM Cluster Survey (XCS)](../entities/xcs.md) across four contiguous [XMM-Newton](../entities/xmm-newton.md) fields overlapping the DES footprint (XXL-North, XXL-South, CDS, and ELAIS), spanning a total area of $57.4\text{ deg}^2$.[^raw]

Within $\lambda > 20$ and $0.1 < z < 0.9$, the X-ray selected cluster sample is 100% recovered in the DES Y3 redMaPPer catalogue, whereas only 38% (178 of 469) of redMaPPer clusters are matched to an X-ray extended source within $2\,h^{-1}\text{Mpc}$.[^raw] X-ray match rates rise to 95% for $\lambda > 60$ and 100% for $\lambda > 70$, while dropping to 25% for $\lambda < 30$.[^raw] Using the measured $L_{X}-\lambda$ relation and its scatter, the authors show that all unmatched redMaPPer clusters can be explained by insufficient *XMM* exposure times (46% directly from their richness-predicted $L_X$, and the remaining 54% once $L_X$ is reduced within the intrinsic scatter).[^raw]

Using 120 optically selected and 184 X-ray selected clusters, the authors fit the $L_{X}-T_{X}$, $L_{X}-\lambda$, and $T_{X}-\lambda$ scaling relations.[^raw] The fitted relations and their intrinsic scatters are consistent between optical and X-ray selection—contrary to previous claims of elevated scatter in X-ray selected samples—with tentative ($1.6\sigma$) evidence for a steeper $L_{X}-T_{X}$ slope at $\lambda < 20$ than at $\lambda > 40$.[^raw] They also forecast $\approx 1,500$ *XMM*-detected clusters among future [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) detections overlapping the *XMM* archive.[^raw]

## Key Claims & Measurements
- **Survey overlap:** The four contiguous *XMM* fields inside DES cover $57.4\text{ deg}^2$ in total: XXL$_{\rm North}$ ($27\text{ deg}^2$, 337 RM $\lambda>20$ clusters, $10.8\text{ ks}$ median exposure), XXL$_{\rm South}$ ($23.7\text{ deg}^2$, 180 RM clusters, $8.7\text{ ks}$), CDS ($4.6\text{ deg}^2$, 30 RM clusters, $30\text{ ks}$), and ELAIS ($2.1\text{ deg}^2$, 29 RM clusters, $28\text{ ks}$).[^raw]
- **Optical sample selection:** The full DES Y3 redMaPPer catalogue ($\lambda > 5$) contains 9,792 entries ($\text{RM}_{\rm all}$), reducing to 576 at $\lambda > 20$ and 469 at $\lambda > 20$ with $0.1 < z < 0.9$ ($\text{RM}_{\rm cut}$); 178 of these (38%) have a visually confirmed XCS extended counterpart within $2\,h^{-1}\text{Mpc}$ ($\text{RM}_{\rm XCS}$), leaving 291 unmatched.[^raw]
- **X-ray sample selection:** From 25,213 Master Source List detections ($0.5\text{--}2.0\text{ keV}$) in the $57.4\text{ deg}^2$ footprint, `xapa` identifies 1,987 extended sources (1,972 unique, $\text{XCS}_{\rm ext}$), of which 341 (17%) are visually confirmed as optical galaxy clusters ($\text{XCS}_{\rm opt}$) using OCTAVIUS.[^raw]
- **Richness-dependent X-ray recovery:** 95% of redMaPPer clusters with $\lambda > 60$ (22 clusters) and 100% with $\lambda > 70$ (11 clusters) are matched to an X-ray source, compared to only 25% at $\lambda < 30$.[^raw]
- **Optical completeness of X-ray clusters:** 100% of the X-ray selected sample above $\lambda > 20$ and $0.1 < z < 0.9$ is matched to entries in the DES Y3 redMaPPer catalogue.[^raw]
- **Origin of X-ray non-detections:** 46% of X-ray-undetected redMaPPer clusters are explained by insufficient *XMM* exposure times at their richness-predicted $L_X$, and the other 54% are explained by insufficient exposure when $L_X$ is lowered within the measured scatter of the $L_{X}-\lambda$ relation.[^raw]
- **Consistency of scaling relations:** Fitted $L_{X}-T_{X}$, $L_{X}-\lambda$, and $T_{X}-\lambda$ relations and their residual scatters (from 120 optical and 184 X-ray clusters) are consistent between optical and X-ray selection, in tension with `2022MNRAS.511.1227G` (G22a), and consistent with `2022MNRAS.516.3878G` ($L_X-\lambda$) and `2019MNRAS.490.3341F` ($T_X-\lambda$).[^raw]
- **Low-richness $L_{X}-T_{X}$ slope:** Tentative evidence ($1.6\sigma$) is found for a steeper $L_{X}-T_{X}$ slope in $\lambda < 20$ systems compared to $\lambda > 40$ in the X-ray selected sample.[^raw]
- **LSST forecast:** Approximately 1,500 *XMM*-detected clusters are expected from the overlap of LSST cluster detections with the *XMM* archive.[^raw]

## Key Equations & Formalism
- **redMaPPer scale radius:**
  $$R_{\lambda} = 1.0\,h^{-1}{\rm Mpc}\,(\lambda / 100)^{0.2}$$
  where $\lambda$ is the redMaPPer optical richness (sum of galaxy membership probabilities) and $R_{\lambda}$ is the aperture radius within which membership probabilities are summed.[^raw]
- **Fiducial cosmology:** The analysis assumes a flat $\Lambda$CDM cosmology with $\Omega_{M} = 0.3$, $\Omega_{\Lambda} = 0.7$, and $H_{0} = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$ (note: the detailed power-law parameterizations for $L_X-T_X$, $L_X-\lambda$, and $T_X-\lambda$ appear in the middle sections truncated from the source excerpt).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical richness | dimensionless |
| $R_{\lambda}$ | redMaPPer scale radius | $h^{-1}\mathrm{Mpc}$ |
| $z$ | Cluster redshift | dimensionless |
| $L_{X}$ | Cluster X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $T_{X}$ | Cluster X-ray temperature | $\mathrm{keV}$ |
| $M$ | Cluster halo mass | $M_{\odot}$ |
| $\Omega_{\rm m}$ | Matter density parameter (fiducial $0.3$) | dimensionless |
| $\Omega_{\Lambda}$ | Dark energy density parameter (fiducial $0.7$) | dimensionless |
| $H_{0}$ | Hubble constant (fiducial $70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\sigma_{8}$ | Matter fluctuation amplitude at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Optical imaging from DECam on the 4m Blanco telescope and the DES Y3 redMaPPer cluster catalogue (`RM_all`, `RM_cut`).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — *XMM* Science Archive observations over XXL-North, XXL-South, CDS, and ELAIS ($57.4\text{ deg}^2$), reduced with XMM-SAS v14.0.0 (`EPCHAIN`, `EMCHAIN`).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder (v6.4.22+2\_lgt5\_vl50) defining $\lambda$ and $R_{\lambda}$.[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — X-ray cluster pipeline including `xapa` (`wavdetect`-based source detection), OCTAVIUS visual inspection, and `xspec` spectral fitting.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent $5,000\text{ deg}^2$ optical survey.
- [DES Year 3](../entities/des-y3.md) — Primary optical cluster catalogue source.
- [DES Year 1](../entities/des-y1.md) — Prior cluster cosmology analysis (Abbott et al. 2020) motivating the $\lambda < 30$ study.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing the 4 contiguous survey fields.
- [redMaPPer](../entities/redmapper.md) — Optical cluster-finding algorithm.
- [SPT-SZ](../entities/spt-sz.md) — SZ survey (SPT-2500) used for prior $\lambda > 40$ completeness checks and cosmological tension comparisons.
- [Planck Collaboration / CMB](../entities/planck.md) — CMB cosmology benchmark ($5.6\sigma$ tension with DES Y1 clusters).
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Future all-sky X-ray survey noted for deeper, uniform X-ray coverage.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical survey for which $\approx 1,500$ *XMM* cluster matches are forecast.
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — Serendipitous *XMM* cluster survey and reduction pipeline.

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ as mass proxy and selection cut ($\lambda > 20$, $\lambda < 30$, $\lambda > 60$, $\lambda > 70$).
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — $L_X-\lambda$ and $T_X-\lambda$ scaling relations and intrinsic scatter.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-matching optical and X-ray cluster catalogues and comparing $L_X-T_X$, $L_X-\lambda$, and $T_X-\lambda$.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Testing completeness, purity, and selection-dependent scatter at low richness ($\lambda < 30$).
- [Miscentering](../concepts/miscentering.md) — $2\,h^{-1}\text{Mpc}$ matching radius chosen to cover offsets between redMaPPer and `xapa` centroids.
- [Projection Effects](../concepts/projection-effects.md) — Cited as a potential driver of optical selection bias in DES Y1 cluster cosmology.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Motivation for cluster number counts and observable-mass scatter.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological context from DES Y1 cluster counts.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked weak-lensing mass calibration in DES Y1, which loses individual observable-mass scatter information.
- [S_8 Tension](../concepts/s8-tension.md) — $\sigma_8$–$\Omega_{\rm m}$ tension between DES Y1 clusters and Planck/3x2pt/SPT-2500/WtG.

## Limitations & Caveats
- **Small high-richness sample:** Only 22 redMaPPer clusters have $\lambda > 60$ and 11 have $\lambda > 70$ within the $57.4\text{ deg}^2$ overlap.[^raw]
- **Non-uniform X-ray depth:** Median *XMM* exposure times in CDS ($30\text{ ks}$) and ELAIS ($28\text{ ks}$) are $\sim 3\times$ deeper than in XXL-North ($10.8\text{ ks}$) and XXL-South ($8.7\text{ ks}$), and off-axis vignetting further reduces sensitivity for low-$\lambda$, high-$z$ clusters.[^raw]
- **Automated X-ray extended-source contamination:** Only 17% (341 of 1,972) of unique `xapa` extended detections are optically confirmed clusters after visual inspection, because PSF-sized detections (often AGN) are frequently flagged as extended.[^raw]
- **Low-SNR spectral binning:** While including low-SNR X-ray clusters does not alter the fitted scaling relations, the `xspec` binning method at low SNR may affect extracted $L_X$ and $T_X$ values and requires further testing on degraded high-quality data.[^raw]

## Key Figures
- `Footprint_comp2.pdf` — All-sky *XMM* observations with the DES footprint (top) and the four contiguous overlap regions (XXL-North, XXL-South, CDS, ELAIS) with $\lambda > 20$, $0.1 < z < 0.9$ redMaPPer clusters (bottom).[^raw]
- `19_DES_Y3_legend.png`, `19_DES_Y3_size_6x6-with_members.png`, `19_DES_Y3_size_6x6-xmm_regions.png` — Visual inspection overlays (legend, member galaxies, and *XMM* regions) for DES Y3 cluster 19.[^raw]
- `7802_DES_Y3_legend.png`, `7802_DES_Y3_size_6x6-with_members.png`, `7802_DES_Y3_size_6x6-xmm_regions.png` — Visual inspection overlays for DES Y3 cluster 7802.[^raw]
- `9907_DES_Y3_legend.png`, `9907_DES_Y3_size_9x9-with_members.png`, `9907_DES_Y3_size_9x9-xmm_regions.png` — Visual inspection overlays for DES Y3 cluster 9907.[^raw]
- `L52_UL_correct_Ez_plots_adjusted_UL52_E2_060423.pdf`, `L52_undetected_min__production20_upper.pdf`, `Lum52Lam_0604_E2.pdf`, `ReqExp_output_UL_sig1.pdf`, `ReqExp_output_UL_sig2.pdf` — Luminosity upper-limit, $L_X$–$\lambda$, and required *XMM* exposure-time diagnostic plots for X-ray-undetected redMaPPer clusters.[^raw]

[^raw]: Upsdell, E. W. (2023). "The XMM cluster survey: exploring scaling relations and completeness of the dark energy survey year 3 redMaPPer cluster catalogue." 2023MNRAS.522.5267U.
