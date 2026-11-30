---
type: Entity
title: "ROSAT"
description: "X-ray observatory and source of the ROSAT All Sky Survey (RASS) used as a low-redshift X-ray cluster benchmark in optical and multiwavelength cluster studies."
tags: ["telescope", "x-ray-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:34:32Z }
sources:
  - id: "chiu-2022"
    resource: "../sources/chiu-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey"
    author: "human:chiu-i-non"
    last_modified: 2022-01-01T00:00:00Z
  - id: "chiu-2023"
    resource: "../sources/chiu-2023.md"
    title: "Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey"
    author: "human:chiu-i-non"
    last_modified: 2023-01-01T00:00:00Z
  - id: "grandis-2019"
    resource: "../sources/grandis-2019.md"
    title: "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast"
    author: "human:grandis-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "hopp-2026"
    resource: "../sources/hopp-2026.md"
    title: "X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates"
    author: "human:hopp-christopher"
    last_modified: 2026-01-01T00:00:00Z
  - id: "jeltema-2005"
    resource: "../sources/jeltema-2005.md"
    title: "The Evolution of Structure in X-Ray Clusters of Galaxies"
    author: "human:jeltema-tesla-e"
    last_modified: 2005-01-01T00:00:00Z
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "tuomainen-2026"
    resource: "../sources/tuomainen-2026.md"
    title: "Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations"
    author: "human:tuomainen-r"
    last_modified: 2026-01-01T00:00:00Z
---

# ROSAT

## Overview
ROSAT is an X-ray observatory whose ROSAT All Sky Survey (RASS) serves as an empirical X-ray reference dataset for benchmarking optically selected galaxy cluster catalogs at low redshift.[^rozo-2014] Within multiwavelength cluster validation, RASS provides all-sky X-ray detection coverage against which rich, low-redshift optical clusters from the **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) catalog are tested for X-ray counterparts.[^rozo-2014]

Across the wider X-ray cluster literature represented in this wiki, targeted archival observations and next-generation surveys—including **Chandra X-ray Observatory** (`entities/chandra`, candidate), **XMM-Newton** (`entities/xmm-newton`, candidate), and **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate)—extend X-ray cluster characterization from low-redshift all-sky benchmarks to high-redshift morphology evolution, deep merger follow-up, weak-lensing-calibrated scaling relations, and cluster cosmology.[^jeltema-2005][^grandis-2019][^chiu-2022][^chiu-2023][^hopp-2026][^tuomainen-2026]

## Key Facts
- **Subtype:** telescope[^rozo-2014]
- **Domain:** x-ray-clusters[^rozo-2014]
- **Key Specifications:** Provides the ROSAT All Sky Survey (RASS), used as a low-redshift ($z \lesssim 0.25$) X-ray detection benchmark for high-richness ($\lambda \gtrsim 100$) optical clusters in SDSS DR8.[^rozo-2014]

## Relevance
RASS plays a foundational role in establishing the completeness and physical reality of optical cluster selections by testing whether rich optical detections correspond to genuine X-ray-emitting intracluster gas.[^rozo-2014] In the **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 volume-limited regime ($z \leq 0.35$), every rich ($\lambda \gtrsim 100$), low-redshift ($z \lesssim 0.25$) **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster is detected in RASS, demonstrating that there is no large population of intrinsically X-ray-dark massive optical clusters.[^rozo-2014]

This multiwavelength cross-check complements scaling-relation and **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) benchmarks—where **redMaPPer cluster finder** (`entities/redmapper`, candidate) exhibits a mass scatter at fixed richness of $\sigma_{\ln M|\lambda} \approx 25\% \pm 5\%$ from $T_X$–$\lambda$ and $M_{\mathrm{gas}}$–$\lambda$ relations—and provides historical baseline context for modern X-ray cluster surveys such as **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) and pointed X-ray studies with **Chandra X-ray Observatory** (`entities/chandra`, candidate) and **XMM-Newton** (`entities/xmm-newton`, candidate).[^rozo-2014][^jeltema-2005][^grandis-2019][^chiu-2022][^chiu-2023][^hopp-2026][^tuomainen-2026]

## Related
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — optical imaging survey whose DR8 cluster catalog is benchmarked against RASS at $z \lesssim 0.25$.[^rozo-2014]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster catalog whose rich, low-redshift detections are 100% recovered in RASS.[^rozo-2014]
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — subsequent X-ray survey mission used for eFEDS and eRASS1 cluster cosmology, scaling relations, and optical-substructure comparisons.[^grandis-2019][^chiu-2022][^chiu-2023][^tuomainen-2026]
- **Chandra X-ray Observatory** (`entities/chandra`, candidate) — pointed X-ray telescope used to measure cluster substructure evolution out to $z = 0.89$ and archive merger candidates.[^jeltema-2005][^hopp-2026]
- **XMM-Newton** (`entities/xmm-newton`, candidate) — X-ray observatory used for merger follow-up in X-SORTER and SPT-calibrated scaling relations in eROSITA forecasts.[^grandis-2019][^hopp-2026]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — multiwavelength calibration and cross-validation methodology linking optical richness to X-ray and SZ observables.[^rozo-2014][^chiu-2023]
- [Multiwavelength Calibration Calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md) — relationship documenting X-ray and SZ benchmarking of redMaPPer.[^rozo-2014]
- [Multiwavelength Calibration Calibrates eROSITA](../relationships/multiwavelength-calibration-calibrates-erosita.md) — relationship documenting weak-lensing and optical calibration of eROSITA X-ray clusters.[^chiu-2022][^chiu-2023]

## Source History
- [rozo-2014](../sources/rozo-2014.md) — Uses the ROSAT All Sky Survey (RASS) alongside other X-ray and SZ catalogs to benchmark SDSS DR8 redMaPPer, finding all rich ($\lambda \gtrsim 100$), low-redshift ($z \lesssim 0.25$) clusters detected in RASS.[^rozo-2014]
- [jeltema-2005](../sources/jeltema-2005.md) — Quantifies the redshift evolution of X-ray cluster substructure out to $z = 0.89$ using multipole power ratios on 40 archival Chandra clusters.[^jeltema-2005]
- [grandis-2019](../sources/grandis-2019.md) — Forecasts cosmological constraints from eROSITA all-sky X-ray cluster counts calibrated with weak-lensing shear profiles from DES+HSC, Euclid, and LSST.[^grandis-2019]
- [chiu-2022](../sources/chiu-2022.md) — Calibrates X-ray observable-to-mass-and-redshift scaling relations for 434 eFEDS clusters and groups using HSC weak-lensing data.[^chiu-2022]
- [chiu-2023](../sources/chiu-2023.md) — Derives flat $\Lambda$CDM and $w$CDM cosmological constraints from 455 X-ray selected eFEDS clusters and groups with HSC weak-lensing mass calibration.[^chiu-2023]
- [hopp-2026](../sources/hopp-2026.md) — Presents XMM-Newton X-ray and Keck/DEIMOS spectroscopic follow-up of 12 optically selected redMaPPer cluster merger candidates.[^hopp-2026]
- [tuomainen-2026](../sources/tuomainen-2026.md) — Quantifies optical substructure in DESI Legacy Imaging Surveys redMaPPer clusters and cross-matches 6421 clusters with eRASS1 X-ray morphology and $L_X$–$\lambda$ scaling.[^tuomainen-2026]

[^chiu-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey. Chiu, I.-Non. 2022.
[^chiu-2023]: Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey. Chiu, I.-Non. 2023.
[^grandis-2019]: Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast. Grandis, S. 2019.
[^hopp-2026]: X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates. Hopp, Christopher. 2026.
[^jeltema-2005]: The Evolution of Structure in X-Ray Clusters of Galaxies. Jeltema, Tesla E. 2005.
[^rozo-2014]: redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog. Rozo, E. 2014.
[^tuomainen-2026]: Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations. Tuomainen, R. 2026.
