---
type: Entity
title: "XSPEC"
description: "X-ray spectral fitting software package used to model thermal intracluster medium emission and measure galaxy cluster temperatures and luminosities."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T15:04:27Z }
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
  - id: "hopp-2026"
    resource: "../sources/hopp-2026.md"
    title: "X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates"
    author: "human:hopp-christopher"
    last_modified: 2026-01-01T00:00:00Z
  - id: "lovisari-2017"
    resource: "../sources/lovisari-2017.md"
    title: "X-Ray Morphological Analysis of the Planck ESZ Clusters"
    author: "human:lovisari-lorenzo"
    last_modified: 2017-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
---

# XSPEC

## Overview

XSPEC is an X-ray spectral fitting software package used in galaxy cluster analyses to fit thermal plasma models to intracluster medium (ICM) spectra and measure cluster X-ray temperatures ($T_X$) and luminosities ($L_X$).[^bulbul-2019][^hollowood-2019][^lovisari-2017] Across the papers in this wiki, it is applied to both [XMM-Newton](../entities/xmm-newton.md) (EPIC-MOS and pn) and [Chandra X-ray Observatory](../entities/chandra.md) (ACIS-I and ACIS-S) observations, typically using `apec` / absorbed `APEC` thermal plasma models (with ATOMDB v3.0.8 and *C-stat* likelihoods in v12.9.0) over the $0.3\text{--}10\text{ keV}$ or $0.3\text{--}7.9\text{ keV}$ energy bands.[^bulbul-2019][^hollowood-2019][^lovisari-2017]

In automated follow-up workflows, XSPEC serves as the spectral-fitting engine inside larger reduction pipelines such as **MATCha** (`entities/matcha`, candidate) for archival [Chandra X-ray Observatory](../entities/chandra.md) data (paired with [CIAO](../entities/ciao.md) and HEASOFT v6.17) and `XCS3P` within the [XCS](../entities/xcs.md) framework for archival [XMM-Newton](../entities/xmm-newton.md) data, as well as **XMM-SAS** (`entities/xmm-sas`, candidate)/ESAS reduction chains.[^bulbul-2019][^hollowood-2019][^hopp-2026][^palmese-2020]

## Key Facts
- **Subtype:** code
- **Domain:** X-ray spectral fitting and [Cluster Cosmology](../concepts/cluster-cosmology.md)[^bulbul-2019][^hollowood-2019]
- **Key Specifications:**
  - Version v12.9.0 is documented with HEASOFT v6.17 in archival [Chandra X-ray Observatory](../entities/chandra.md) spectral fitting ($0.3\text{--}7.9\text{ keV}$) and with ATOMDB v3.0.8, `apec` thermal plasma models, and *C-stat* in [XMM-Newton](../entities/xmm-newton.md) EPIC-MOS spectral fitting ($0.3\text{--}10\text{ keV}$).[^bulbul-2019][^hollowood-2019]
  - Absorbed `APEC` models in the $0.3\text{--}10\text{ keV}$ band are used to derive iterative $0.15\text{--}0.75\,R_{500}$ spectral temperatures (converged within $1\%$) for $Y_{X,500} = M_{\rm gas} T_{\rm init}$ mass and $R_{500}$ estimates.[^lovisari-2017]
  - Supports both core-included ($<R_{500}$, $r_{2500}$) and core-excised ($0.15\,R_{500}\text{--}R_{500}$) spectral extractions, with metallicity fixed to $0.3\,Z_\odot$ for low-count high-redshift clusters and soft X-ray foreground modeling supplemented by [ROSAT All-Sky Survey (RASS)](../entities/rass.md) spectra beyond $R_{\mathrm{vir}}$.[^bulbul-2019][^hollowood-2019]

## Relevance

XSPEC underpins [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) across Sunyaev-Zel'dovich (SZ) and optically selected galaxy cluster samples by converting reduced X-ray event spectra into calibrated $T_X$, $L_X$, and $Y_X$ mass proxies.[^bulbul-2019][^hollowood-2019][^lovisari-2017][^palmese-2020] In SZ-selected samples from [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Planck Collaboration / CMB](../entities/planck.md), XSPEC spectral fits anchor high-redshift X-ray scaling relations out to $z = 1.5$ and provide iterative $R_{500}$ and $M_{500}$ apertures for X-ray morphological studies.[^bulbul-2019][^lovisari-2017] In optically selected [redMaPPer](../entities/redmapper.md) catalogs from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [DES Year 1](../entities/des-y1.md), XSPEC-based temperatures calibrate the $T_X$–$\lambda$, $L_X$–$\lambda$, and $T_X$–$\mu_\star$ scaling relations, constrain intrinsic mass-proxy scatter, and identify temperature/luminosity excesses in merging clusters.[^hollowood-2019][^hopp-2026][^palmese-2020]

## Related
- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory whose EPIC-MOS and pn spectra are modeled with XSPEC across SZ and optical follow-up studies.[^bulbul-2019][^hopp-2026][^lovisari-2017][^palmese-2020]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival ACIS-I and ACIS-S spectra fit with XSPEC v12.9.0 inside **MATCha** (`entities/matcha`, candidate).[^hollowood-2019][^palmese-2020]
- [CIAO](../entities/ciao.md) — Chandra reduction and imaging software (`chandra_repro`, `deflare`, `wavdetect`, `dmfilth`) paired with XSPEC spectral fitting.[^hollowood-2019][^lovisari-2017]
- **MATCha** (`entities/matcha`, candidate) — Automated parallelized [Chandra X-ray Observatory](../entities/chandra.md) pipeline calling XSPEC v12.9.0 for $T_X$ and $L_X$ extraction.[^hollowood-2019][^palmese-2020]
- **XMM-SAS** (`entities/xmm-sas`, candidate) — XMM-Newton reduction software (including ESAS) preparing spectra for XSPEC fitting.[^bulbul-2019][^hopp-2026][^lovisari-2017]
- [XCS](../entities/xcs.md) — Survey pipeline (`XAPA` and `XCS3P`) using XSPEC to measure $T_X$ for [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters.[^palmese-2020]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Core application using XSPEC-derived $T_X$, $L_X$, and $Y_X$ to calibrate optical and SZ cluster samples.[^bulbul-2019][^hollowood-2019][^palmese-2020]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relations ($T_X$–$\lambda$, $L_X$–$\lambda$, $T_X$–$\mu_\star$) constrained from XSPEC spectral measurements.[^hollowood-2019][^hopp-2026][^palmese-2020]

## Source History
- [lovisari-2017](../sources/lovisari-2017.md) — Used XSPEC with an absorbed `APEC` model in $0.3\text{--}10\text{ keV}$ on [XMM-Newton](../entities/xmm-newton.md) observations of 150 [Planck Collaboration / CMB](../entities/planck.md) ESZ clusters to determine iterative spectral temperatures, $R_{500}$, and $M_{500}$ via $Y_{X,500}$.[^lovisari-2017]
- [bulbul-2019](../sources/bulbul-2019.md) — Used XSPEC v12.9.0 with ATOMDB v3.0.8 and `apec` models (*C-stat*) on [XMM-Newton](../entities/xmm-newton.md) EPIC-MOS spectra ($0.3\text{--}10\text{ keV}$) of 59 [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) clusters at $0.20 < z < 1.5$ to measure $L_X$, $M_{\mathrm{ICM}}$, $T_X$, and $Y_X$ scaling relations.[^bulbul-2019]
- [hollowood-2019](../sources/hollowood-2019.md) — Integrated XSPEC v12.9.0 (with HEASOFT v6.17) into **MATCha** (`entities/matcha`, candidate) to measure 246 $r_{2500}$ $T_X$ values and $L_X$ from archival [Chandra X-ray Observatory](../entities/chandra.md) observations of [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters.[^hollowood-2019]
- [palmese-2020](../sources/palmese-2020.md) — Used XSPEC within [XCS](../entities/xcs.md) `XCS3P` to measure [XMM-Newton](../entities/xmm-newton.md) $T_X$ values ($58$ clusters with $C_v < 0.25$) combined with [Chandra X-ray Observatory](../entities/chandra.md) `MATCha` temperatures to calibrate the $T_X$–$\mu_\star$ relation for [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters.[^palmese-2020]
- [hopp-2026](../sources/hopp-2026.md) — Used XSPEC alongside SAS/ESAS for X-ray spectral fitting of new [XMM-Newton](../entities/xmm-newton.md) EPIC observations of 12 optically selected [redMaPPer](../entities/redmapper.md) cluster merger candidates.[^hopp-2026]

[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. Esra Bulbul. 2019.
[^hollowood-2019]: Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline. Hollowood, Devon L. 2019.
[^hopp-2026]: X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates. Hopp, Christopher. 2026.
[^lovisari-2017]: X-Ray Morphological Analysis of the Planck ESZ Clusters. Lovisari, Lorenzo. 2017.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. Palmese, A. 2020.
