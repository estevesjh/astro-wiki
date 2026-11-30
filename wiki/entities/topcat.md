---
type: Entity
title: "TOPCAT"
description: "Astronomical table-manipulation and Virtual Observatory catalog cross-matching tool used across multi-wavelength galaxy and cluster studies."
tags: ["code", "catalog-analysis"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:29:25Z }
sources:
  - id: "bulbul-2019"
    resource: "../sources/bulbul-2019.md"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:esra-bulbul"
    last_modified: 2019-01-01T00:00:00Z
  - id: "morgan-2024"
    resource: "../sources/morgan-2024.md"
    title: "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment"
    author: "human:morgan-c-r"
    last_modified: 2024-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "puebla-2026"
    resource: "../sources/puebla-2026.md"
    title: "Infrared-enhanced Photometric Redshifts for the Dark Energy Survey Y6 Gold catalogue"
    author: "human:puebla-m-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "rossetti-2016"
    resource: "../sources/rossetti-2016.md"
    title: "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset"
    author: "human:rossetti-m"
    last_modified: 2016-01-01T00:00:00Z
  - id: "schawinski-2014"
    resource: "../sources/schawinski-2014.md"
    title: "The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies"
    author: "human:schawinski-kevin"
    last_modified: 2014-01-01T00:00:00Z
  - id: "smethurst-2015"
    resource: "../sources/smethurst-2015.md"
    title: "Galaxy Zoo: evidence for diverse star formation histories through the green valley"
    author: "human:smethurst-r-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "weston-2017"
    resource: "../sources/weston-2017.md"
    title: "Incidence of WISE -selected obscured AGNs in major mergers and interactions from the SDSS"
    author: "human:weston-madalyn-e"
    last_modified: 2017-01-01T00:00:00Z
---

# TOPCAT

## Overview
TOPCAT is a table-manipulation and catalog cross-matching utility used across observational astrophysics workflows to join, filter, and inspect multi-wavelength astronomical datasets.[^palmese-2020][^smethurst-2015][^schawinski-2014] In multi-survey pipelines, it provides Virtual Observatory cross-matching capabilities as well as positional sky cross-matching through its `CDS Upload X-Match` interface.[^puebla-2026][^schawinski-2014]

Across the studies in this wiki, TOPCAT supports catalog preparation and matching across optical, ultraviolet, infrared, X-ray, and Sunyaev-Zel'dovich datasets, operating alongside analysis libraries such as [Astropy](../entities/astropy.md) and source-extraction tools such as [SExtractor](../entities/sextractor.md).[^morgan-2024][^palmese-2020][^bulbul-2019][^weston-2017][^rossetti-2016]

## Key Facts
- **Subtype:** code[^palmese-2020][^smethurst-2015]
- **Domain:** Multi-wavelength catalog cross-matching, Virtual Observatory matching, and table manipulation[^puebla-2026][^weston-2017][^schawinski-2014]
- **Key Capabilities:** Positional sky cross-matching via `CDS Upload X-Match` (e.g., at $1''$ matching radius), Virtual Observatory multi-wavelength catalog matching, catalog cross-matching against literature cluster catalogs, and general table manipulation and analysis support[^puebla-2026][^morgan-2024][^rossetti-2016][^schawinski-2014]

## Relevance
TOPCAT serves as a common infrastructure layer connecting heterogeneous survey catalogs in both galaxy-evolution and [Cluster Cosmology](../concepts/cluster-cosmology.md) studies.[^puebla-2026][^bulbul-2019][^smethurst-2015] In galaxy-evolution analyses, it is used to combine optical, ultraviolet, and mid-infrared surveys—such as [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [GALEX](../entities/galex.md), [2MASS](../entities/2mass.md), and [WISE](../entities/wise.md)—for [Galaxy Quenching](../concepts/galaxy-quenching.md), star-formation history, and obscured AGN studies, as well as to process table products in Virgo cluster $\mathrm{H}\alpha$ and optical imaging analyses.[^morgan-2024][^weston-2017][^smethurst-2015][^schawinski-2014]

In cluster and photometric-redshift pipelines, TOPCAT is used to cross-match [Planck Collaboration / CMB](../entities/planck.md) SZ-selected clusters with optical [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) catalogs, perform $1''$ positional cross-matching between [DES Year 6](../entities/des-y6.md) Gold and infrared surveys for [Photometric Redshifts](../concepts/photometric-redshifts.md), manipulate catalogs for stellar-mass cluster mass proxies, and support X-ray cluster scaling-relation analyses.[^puebla-2026][^palmese-2020][^bulbul-2019][^rossetti-2016]

## Related
- [Astropy](../entities/astropy.md) — Python astronomy library used alongside TOPCAT in Virgo cluster, X-ray scaling-relation, and green-valley analyses[^morgan-2024][^bulbul-2019][^smethurst-2015]
- [SExtractor](../entities/sextractor.md) — Source-detection tool paired with TOPCAT catalog manipulation in DES stellar-mass proxy construction[^palmese-2020]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Application domain supported by `CDS Upload X-Match` cross-matching between optical DES Y6 Gold and infrared catalogs[^puebla-2026]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Research area utilizing TOPCAT for multi-wavelength SDSS, GALEX, and 2MASS cross-matching[^smethurst-2015][^schawinski-2014]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Research area employing TOPCAT for SZ, optical, and X-ray cluster catalog cross-matching and analysis[^palmese-2020][^bulbul-2019][^rossetti-2016]

## Source History
- [puebla-2026](../sources/puebla-2026.md) — Used TOPCAT's `CDS Upload X-Match` tool for $1''$ positional sky cross-matching of [DES Year 6](../entities/des-y6.md) Gold with infrared catalogs (**VISTA Hemisphere Survey (VHS)** (`entities/vhs`, candidate) and [WISE](../entities/wise.md)/[DECaLS](../entities/decals.md)).[^puebla-2026]
- [morgan-2024](../sources/morgan-2024.md) — Cited TOPCAT among the analysis and table-manipulation tools used in the **VESTIGE** (`entities/vestige`, candidate) and **NGVS** (`entities/ngvs`, candidate) study of truncated star-forming disks in Virgo.[^morgan-2024]
- [palmese-2020](../sources/palmese-2020.md) — Used TOPCAT for catalog manipulation in constructing the $\mu_\star$ stellar-mass cluster mass proxy for [DES Year 1](../entities/des-y1.md) [redMaPPer cluster finder](../entities/redmapper.md) clusters.[^palmese-2020]
- [bulbul-2019](../sources/bulbul-2019.md) — Cited TOPCAT as an analysis utility in measuring [XMM-Newton](../entities/xmm-newton.md) X-ray properties of [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) clusters.[^bulbul-2019]
- [weston-2017](../sources/weston-2017.md) — Acknowledged TOPCAT for catalog cross-matching and table manipulation in combining [WISE](../entities/wise.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR4 merger samples.[^weston-2017]
- [rossetti-2016](../sources/rossetti-2016.md) — Used TOPCAT to cross-match the [Planck Collaboration / CMB](../entities/planck.md) PSZ1 cluster sample against literature BCG catalogs ([MaxBCG](../entities/maxbcg.md), [redMaPPer cluster finder](../entities/redmapper.md), and **Wen12** (`entities/wen12`, candidate)).[^rossetti-2016]
- [smethurst-2015](../sources/smethurst-2015.md) — Used TOPCAT for catalogue cross-matching and table manipulation across **Galaxy Zoo 2 (GZ2)** (`entities/galaxy-zoo-2`, candidate), [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8, and [GALEX](../entities/galex.md).[^smethurst-2015]
- [schawinski-2014](../sources/schawinski-2014.md) — Used TOPCAT for Virtual Observatory cross-matching of multi-wavelength catalogs ([Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7, [GALEX](../entities/galex.md), [2MASS](../entities/2mass.md), and **Galaxy Zoo** (`entities/galaxy-zoo`, candidate)).[^schawinski-2014]

[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. human:esra-bulbul. 2019.
[^morgan-2024]: A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment. human:morgan-c-r. 2024.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. human:palmese-a. 2020.
[^puebla-2026]: Infrared-enhanced Photometric Redshifts for the Dark Energy Survey Y6 Gold catalogue. human:puebla-m-m. 2026.
[^rossetti-2016]: Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset. human:rossetti-m. 2016.
[^schawinski-2014]: The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies. human:schawinski-kevin. 2014.
[^smethurst-2015]: Galaxy Zoo: evidence for diverse star formation histories through the green valley. human:smethurst-r-j. 2015.
[^weston-2017]: Incidence of WISE -selected obscured AGNs in major mergers and interactions from the SDSS. human:weston-madalyn-e. 2017.
