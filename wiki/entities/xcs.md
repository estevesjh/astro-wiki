---
type: Entity
title: "XMM Cluster Survey (XCS)"
description: "A serendipitous X-ray galaxy cluster survey constructed from archival XMM-Newton observations and widely used to test optical cluster completeness, purity, and mass-observable scaling relations."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:36:11Z }
sources:
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "sartoris-2016"
    resource: "../sources/sartoris-2016.md"
    title: "Next generation cosmology: constraints from the Euclid galaxy cluster survey"
    author: "human:sartoris-b"
    last_modified: 2016-01-01T00:00:00Z
  - id: "upsdell-2023"
    resource: "../sources/upsdell-2023.md"
    title: "The XMM cluster survey: exploring scaling relations and completeness of the dark energy survey year 3 redMaPPer cluster catalogue"
    author: "human:upsdell-e-w"
    last_modified: 2023-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
  - id: "wetzell-2022"
    resource: "../sources/wetzell-2022.md"
    title: "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue"
    author: "human:wetzell-v"
    last_modified: 2022-01-01T00:00:00Z
---

# XMM Cluster Survey (XCS)

## Overview
The **XMM Cluster Survey (XCS)** provides serendipitous X-ray galaxy cluster detections extracted from archival **XMM-Newton** (`entities/xmm-newton`, candidate) observations.[^upsdell-2023] Because X-ray emission traces the hot intracluster medium rather than projected optical galaxy overdensities, XCS serves as an independent empirical benchmark for validating optical cluster finders and calibrating X-ray–optical scaling relations.[^rozo-2014][^upsdell-2023]

Within the **Dark Energy Survey (DES)** (`entities/des`, candidate) footprint, XCS coverage includes four contiguous *XMM-Newton* fields—XXL-North, XXL-South, CDS, and ELAIS—spanning a combined area of $57.4\text{ deg}^2$ with median exposure times ranging from $8.7\text{ ks}$ to $30\text{ ks}$.[^upsdell-2023] Across these fields and in earlier **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) overlap, XCS cluster detections and X-ray observables ($L_X$ and $T_X$) have been used to quantify completeness, scatter, and selection effects in **redMaPPer** (`entities/redmapper`, candidate) cluster catalogs.[^rozo-2014][^upsdell-2023]

## Key Facts
- **Subtype:** survey[^upsdell-2023]
- **Domain:** X-ray galaxy clusters and multiwavelength **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^rozo-2014][^upsdell-2023]
- **Key Specifications:** Serendipitous X-ray cluster detections from **XMM-Newton** (`entities/xmm-newton`, candidate); the four contiguous fields overlapping **DES Year 3** (`entities/des-y3`, candidate) cover $57.4\text{ deg}^2$ in total: XXL$_{\rm North}$ ($27\text{ deg}^2$, $10.8\text{ ks}$ median exposure), XXL$_{\rm South}$ ($23.7\text{ deg}^2$, $8.7\text{ ks}$), CDS ($4.6\text{ deg}^2$, $30\text{ ks}$), and ELAIS ($2.1\text{ deg}^2$, $28\text{ ks}$).[^upsdell-2023]

## Relevance
XCS plays a central role in **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) and validation of optical cluster catalogs:
- **SDSS redMaPPer Benchmarking:** Combining $T_X$–$\lambda$ scaling relations measured from XCS and ACCEPT ($\sigma_{\ln M|\lambda} \approx 26\%$) with $M_{\rm gas}$–$\lambda$ scaling from the Mantz sample ($\sigma_{\ln M|\lambda} \approx 21\%$) yields an estimated mass scatter at fixed richness of $\sigma_{\ln M|\lambda} \approx 25\% \pm 5\%$ for **SDSS** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters.[^rozo-2014]
- **DES Y3 Completeness at Low Richness:** Cross-matching **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters ($\lambda > 20$, $0.1 < z < 0.9$) against XCS over $57.4\text{ deg}^2$ shows 100% recovery of the XCS X-ray selected sample by redMaPPer, while 38% (178 of 469) of redMaPPer clusters match an X-ray extended source within $2\,h^{-1}\text{Mpc}$ (rising from 25% at $\lambda < 30$ to 95% at $\lambda > 60$ and 100% at $\lambda > 70$).[^upsdell-2023] Unmatched optical clusters are fully accounted for by insufficient *XMM* exposure times given the $L_X$–$\lambda$ relation and its intrinsic scatter (46% directly from richness-predicted $L_X$, and the remaining 54% within intrinsic scatter).[^upsdell-2023]
- **Optical vs. X-Ray Scaling Relations:** Joint fits to 120 optically selected and 184 X-ray selected clusters from DES Y3 and XCS find consistent $L_X$–$T_X$, $L_X$–$\lambda$, and $T_X$–$\lambda$ relations and intrinsic scatters between the two selections, with tentative ($1.6\sigma$) evidence for a steeper $L_X$–$T_X$ slope at $\lambda < 20$ than at $\lambda > 40$.[^upsdell-2023]
- **Next-Generation Forecasts and Archival Synergy:** Future overlap between the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) and the *XMM* archive is forecast to yield $\approx 1,500$ *XMM*-detected clusters.[^upsdell-2023] Archival **XMM-Newton** (`entities/xmm-newton`, candidate) and **Chandra X-ray Observatory** (`entities/chandra`, candidate) follow-up, together with broader X-ray/SZ reference catalogs and external multiwavelength surveys, also remains essential for diagnosing **Projection Effects** (`concepts/projection-effects`, candidate) in optical samples and calibrating scaling relations for **Euclid** (`entities/euclid`, candidate).[^sartoris-2016][^wetzell-2022][^werner-2023]

## Related
- **XMM-Newton** (`entities/xmm-newton`, candidate) — X-ray observatory whose archival observations form the XCS survey[^upsdell-2023]
- **DES Year 3** (`entities/des-y3`, candidate) — optical survey whose **redMaPPer** (`entities/redmapper`, candidate) catalog is cross-matched against XCS over $57.4\text{ deg}^2$[^upsdell-2023]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — optical survey whose DR8 redMaPPer richness–temperature scaling is benchmarked with XCS[^rozo-2014]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — upcoming optical survey forecast to overlap $\approx 1,500$ *XMM*-detected clusters[^upsdell-2023]
- **Multiwavelength calibration** (`concepts/mass-richness-relation`, candidate) — calibration of $L_X$–$T_X$, $L_X$–$\lambda$, and $T_X$–$\lambda$ scaling relations and mass scatter at fixed richness[^rozo-2014][^upsdell-2023]
- **Cluster richness** (`concepts/cluster-richness`, candidate) — optical richness proxy $\lambda$ tested for completeness and X-ray luminosity correspondence down to $\lambda < 30$[^upsdell-2023]
- [Multiwavelength Calibration Calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md) — relationship covering X-ray/SZ calibration of redMaPPer catalogs

## Source History
- [rozo-2014](../sources/rozo-2014.md) — Uses XCS $T_X$–$\lambda$ scaling alongside ACCEPT and Mantz $M_{\rm gas}$–$\lambda$ measurements to establish $\sigma_{\ln M|\lambda} \approx 25\% \pm 5\%$ for SDSS DR8 redMaPPer clusters.[^rozo-2014]
- [sartoris-2016](../sources/sartoris-2016.md) — Highlights the role of external multiwavelength cluster surveys in complementing internal weak-lensing and spectroscopic scaling-relation calibration for next-generation surveys such as **Euclid** (`entities/euclid`, candidate).[^sartoris-2016]
- [wetzell-2022](../sources/wetzell-2022.md) — Uses archival **XMM-Newton** (`entities/xmm-newton`, candidate) and **Chandra X-ray Observatory** (`entities/chandra`, candidate) measurements of 62 DES Y3 redMaPPer clusters to show that most high-velocity-dispersion outliers are X-ray faint or undetected, indicating **Projection Effects** (`concepts/projection-effects`, candidate).[^wetzell-2022]
- [werner-2023](../sources/werner-2023.md) — Benchmarks the S-PLUS DR1 PzWav cluster catalogue in Stripe 82 against known X-ray and SZ cluster samples, recovering $\sim 80\%$ of them.[^werner-2023]
- [upsdell-2023](../sources/upsdell-2023.md) — Cross-matches DES Y3 redMaPPer against XCS over $57.4\text{ deg}^2$, finding 100% redMaPPer recovery of XCS clusters, explaining unmatched low-richness optical clusters via *XMM* exposure limits, and demonstrating consistent optical and X-ray scaling relations.[^upsdell-2023]

[^rozo-2014]: redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog. Rozo, E. 2014.
[^sartoris-2016]: Next generation cosmology: constraints from the Euclid galaxy cluster survey. Sartoris, B. 2016.
[^upsdell-2023]: The XMM cluster survey: exploring scaling relations and completeness of the dark energy survey year 3 redMaPPer cluster catalogue. Upsdell, E. W. 2023.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. Werner, S. V. 2023.
[^wetzell-2022]: Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue. Wetzell, V. 2022.
