---
type: Entity
title: "CIAO"
description: "X-ray data reduction and analysis software associated with archival Chandra and cluster X-ray studies in this wiki."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:10Z }
sources:
  - id: "bulbul-2019"
    resource: "../sources/bulbul-2019.md"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:esra-bulbul"
    last_modified: 2019-01-01T00:00:00Z
  - id: "hollowood-2019"
    resource: "../sources/hollowood-2019.md"
    title: "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline"
    author: "human:hollowood-devon-l"
    last_modified: 2019-01-01T00:00:00Z
  - id: "jeltema-2005"
    resource: "../sources/jeltema-2005.md"
    title: "The Evolution of Structure in X-Ray Clusters of Galaxies"
    author: "human:jeltema-tesla-e"
    last_modified: 2005-01-01T00:00:00Z
  - id: "lovisari-2017"
    resource: "../sources/lovisari-2017.md"
    title: "X-Ray Morphological Analysis of the Planck ESZ Clusters"
    author: "human:lovisari-lorenzo"
    last_modified: 2017-01-01T00:00:00Z
---

# CIAO

## Overview
CIAO is referenced across the X-ray galaxy cluster analysis corpus in this wiki alongside archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) and **XMM-Newton** (`entities/xmm-newton`, candidate) observations used to measure intracluster medium (ICM) observables, cluster centering, and morphological substructure.[^hollowood-2019][^jeltema-2005][^bulbul-2019][^lovisari-2017] In archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) studies, X-ray reduction workflows clean ACIS-I and ACIS-S exposures, filter background flares, remove point sources, locate emission centroids, and extract luminosities, temperatures, and multipole power ratios within physical or overdensity apertures.[^hollowood-2019][^jeltema-2005]

The provided excerpts from the supporting source summaries describe these cluster X-ray reduction pipelines—such as the automated **MATCha** (`entities/matcha`, candidate) pipeline for **Chandra X-ray Observatory** (`entities/chandra`, candidate) follow-up of optically selected clusters—as well as complementary **XMM-Newton** (`entities/xmm-newton`, candidate) imaging and spectral analyses of Sunyaev-Zel'dovich (SZ) selected samples.[^hollowood-2019][^bulbul-2019][^lovisari-2017]

## Key Facts
- **Subtype:** code
- **Domain:** cluster-cosmology / X-ray cluster analysis[^hollowood-2019][^jeltema-2005][^bulbul-2019][^lovisari-2017]
- **Key Specifications:** Associated with archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) ACIS-I and ACIS-S reduction in the $0.3\text{--}7.9\text{ keV}$ and $0.3\text{--}7.0\text{ keV}$ bands (including exposure cleaning, point-source masking, iterative $500\text{ kpc}$ centroiding, aperture extraction within $r_{2500}$ and $r_{500}$, and multipole power-ratio measurements), alongside **XMM-Newton** (`entities/xmm-newton`, candidate) cluster analyses spanning $0.3\text{--}2\text{ keV}$ and $0.5\text{--}2.0\text{ keV}$ observables.[^hollowood-2019][^jeltema-2005][^bulbul-2019][^lovisari-2017]

## Relevance
X-ray data reduction underpins **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) and dynamical-state studies for **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate).[^hollowood-2019][^bulbul-2019][^lovisari-2017] In **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 follow-up, **MATCha** (`entities/matcha`, candidate) processes 863 archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) pointings of **redMaPPer cluster finder** (`entities/redmapper`, candidate) v6.3.1 clusters ($\lambda > 20$), yielding 447 X-ray detections ($\mathrm{SNR} \ge 5.0$ within $500\text{ kpc}$), 246 $r_{2500}$ temperatures $T_X$, $T_X\text{--}\lambda$ and $L_X\text{--}\lambda$ scaling constraints, and a $68.3 \pm 6.5\%$ well-centered fraction at $0.1 < z < 0.35$.[^hollowood-2019]

Earlier archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) reduction of 40 X-ray selected clusters ($0.11 \le z \le 0.89$) within $R = 0.5\text{ Mpc}$ demonstrated redshift evolution in cluster substructure, finding higher $P_3/P_0$ and $P_4/P_0$ at $z > 0.5$ and a positive $P_3/P_0$ trend with redshift at $>99\%$ confidence.[^jeltema-2005] Complementary **XMM-Newton** (`entities/xmm-newton`, candidate) X-ray analyses quantify $L_X$, $M_{\mathrm{ICM}}$, $T_X$, and $Y_X$ scaling relations for 59 **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters ($0.20 < z < 1.5$) and eight morphological parameters across 150 **Planck Collaboration / CMB** (`entities/planck`, candidate) ESZ clusters ($0.01 \le z \le 0.55$).[^bulbul-2019][^lovisari-2017]

## Related
- **Chandra X-ray Observatory** (`entities/chandra`, candidate) — primary X-ray observatory for archival ACIS-I/ACIS-S cluster temperature, luminosity, centering, and substructure analyses[^hollowood-2019][^jeltema-2005]
- **MATCha** (`entities/matcha`, candidate) — automated, parallelized **Chandra X-ray Observatory** (`entities/chandra`, candidate) pipeline built for **redMaPPer cluster finder** (`entities/redmapper`, candidate) follow-up[^hollowood-2019]
- **XMM-Newton** (`entities/xmm-newton`, candidate) — complementary X-ray observatory used for ICM scaling relations and morphological classification of SZ-selected clusters[^bulbul-2019][^lovisari-2017]
- **Cluster miscentering** (`concepts/miscentering`, candidate) — calibrated by comparing X-ray centroids and peaks against optical cluster centers ([Chandra calibrates Miscentering](../relationships/chandra-calibrates-miscentering.md))[^hollowood-2019]
- **Mass-observable / richness-mass scaling relation** (`concepts/mass-richness-relation`, candidate) — constrained through X-ray $T_X\text{--}\lambda$, $L_X\text{--}\lambda$, and $M_{500}$ observable fits[^hollowood-2019][^bulbul-2019]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — links X-ray ICM observables with optical richness and SZ selection ([Multiwavelength Calibration calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md))[^hollowood-2019][^bulbul-2019][^lovisari-2017]

## Source History
- [bulbul-2019](../sources/bulbul-2019.md) — measured core-included and core-excised ICM X-ray observables ($L_X$, $M_{\mathrm{ICM}}$, $T_X$, $Y_X$) and mass/redshift scaling relations for 59 SPT-SZ clusters observed with **XMM-Newton** (`entities/xmm-newton`, candidate)[^bulbul-2019]
- [hollowood-2019](../sources/hollowood-2019.md) — introduced the **MATCha** (`entities/matcha`, candidate) pipeline for archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) follow-up of 863 SDSS DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters, constraining $T_X\text{--}\lambda$ and centering offsets[^hollowood-2019]
- [lovisari-2017](../sources/lovisari-2017.md) — derived eight X-ray morphological parameters for 150 **Planck Collaboration / CMB** (`entities/planck`, candidate) ESZ clusters with **XMM-Newton** (`entities/xmm-newton`, candidate), comparing dynamical states against **REXCESS** (`entities/rexcess`, candidate)[^lovisari-2017]
- [jeltema-2005](../sources/jeltema-2005.md) — quantified redshift evolution of X-ray cluster substructure out to $z = 0.89$ using multipole power ratios on 40 archival **Chandra X-ray Observatory** (`entities/chandra`, candidate) clusters[^jeltema-2005]

[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. Esra Bulbul. 2019.
[^hollowood-2019]: Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline. Hollowood, Devon L. 2019.
[^jeltema-2005]: The Evolution of Structure in X-Ray Clusters of Galaxies. Jeltema, Tesla E. 2005.
[^lovisari-2017]: X-Ray Morphological Analysis of the Planck ESZ Clusters. Lovisari, Lorenzo. 2017.
