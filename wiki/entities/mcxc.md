---
type: Entity
title: "MCXC"
description: "An X-ray galaxy cluster reference catalog used across optical and Sunyaev-Zel'dovich cluster surveys for sample cross-checking and selection-function validation."
tags: ["catalog", "cluster-cosmology", "x-ray"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:36Z }
sources:
  - id: "klein-2019"
    resource: "../sources/klein-2019.md"
    title: "A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region"
    author: "human:klein-m"
    last_modified: 2019-01-01T00:00:00Z
  - id: "maturi-2019"
    resource: "../sources/maturi-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi-matteo"
    last_modified: 2019-01-01T00:00:00Z
  - id: "planck-2016b"
    resource: "../sources/planck-2016b.md"
    title: "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck-collaboration"
    last_modified: 2016-01-01T00:00:00Z
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rozo-2015a"
    resource: "../sources/rozo-2015a.md"
    title: "redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues"
    author: "human:rozo-e"
    last_modified: 2015-01-01T00:00:00Z
---

# MCXC

## Overview

MCXC is an X-ray-selected galaxy cluster catalog used as an external empirical reference across optical and Sunyaev-Zel'dovich (SZ) cluster surveys.[^maturi-2019][^planck-2016b] In **Planck** (`entities/planck`, candidate) 2015 cluster-count cosmology, MCXC serves alongside **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) catalogs as a truth table to validate the SZ cluster selection function.[^planck-2016b]

In wide-field optical imaging surveys, MCXC is used to cross-check newly constructed optical cluster catalogs—such as the **AMICO** (`entities/amico`, candidate) catalog of $7988$ candidates over $0.1 < z < 0.8$ in KiDS-DR3—alongside **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate), **Planck** (`entities/planck`, candidate) SZ clusters, and GAMA-I ($G^3\mathrm{C}$) spectroscopic groups.[^maturi-2019]

## Key Facts

- **Subtype:** catalog[^planck-2016b]
- **Domain:** X-ray galaxy cluster surveys and **cluster cosmology** (`concepts/cluster-cosmology`, candidate)[^maturi-2019][^planck-2016b]
- **Key Specifications:** X-ray cluster reference catalog used as an external truth table for SZ selection-function validation and as an X-ray cross-match benchmark for optical cluster finders.[^maturi-2019][^planck-2016b]

## Relevance

Across the compiled literature, MCXC provides a standardized X-ray baseline for verifying detection efficiency and catalog purity in multiwavelength cluster studies.[^maturi-2019][^planck-2016b] Specifically, **Planck** (`entities/planck`, candidate) reports that external selection-function validation using MCXC and **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) agrees with both internal catalog-construction simulations and a noise-dominated analytical model for its 439-cluster ($\mathrm{S/N} \ge 6$) cosmology sample.[^planck-2016b]

More broadly, benchmarking optical and SZ catalogs against X-ray reference samples underpins **joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) and completeness studies in **SDSS** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate),[^rozo-2014][^rozo-2015a] as well as the identification of $52\%\text{--}65\%$ newly discovered clusters in newer RASS-based optical follow-up catalogs such as MARD-Y3 in **DES Year 3** (`entities/des-y3`, candidate).[^klein-2019]

## Related

- **Planck Collaboration / CMB** (`entities/planck`, candidate) — validates its 2015 SZ selection function against MCXC as an external truth table[^planck-2016b]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — paired with MCXC as an external truth table for Planck SZ selection validation[^planck-2016b]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — benchmarked alongside MCXC and X-ray/SZ reference catalogs in SDSS and KiDS cross-checks[^maturi-2019][^rozo-2014]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — broader cross-survey calibration context ([Multiwavelength Calibration calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md), [Multiwavelength Calibration calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md))[^rozo-2014][^planck-2016b]

## Source History

- [klein-2019](../sources/klein-2019.md) — constructs the MARD-Y3 RASS/DES Y3 cluster catalog ($1,086$–$2,171$ clusters at $0.02 < z < 1.1$, with $52\%\text{--}65\%$ newly discovered) in the broader context of RASS X-ray cluster catalogs.[^klein-2019]
- [maturi-2019](../sources/maturi-2019.md) — cross-checks the $7988$-cluster AMICO KiDS-DR3 optical catalog against MCXC X-ray clusters alongside SDSS-DR8 redMaPPer, Planck SZ clusters, and GAMA-I ($G^3\mathrm{C}$).[^maturi-2019]
- [planck-2016b](../sources/planck-2016b.md) — uses MCXC and SPT catalogs as external truth tables to validate the Planck 2015 SZ selection function for its 439-cluster cosmology sample.[^planck-2016b]
- [rozo-2014](../sources/rozo-2014.md) — benchmarks SDSS DR8 redMaPPer completeness, photo-$z$ accuracy, centering, and richness-mass scatter ($\sigma_{\ln M|\lambda} \approx 25\% \pm 5\%$) against overlapping X-ray and SZ reference catalogs.[^rozo-2014]
- [rozo-2015a](../sources/rozo-2015a.md) — compares the Planck 2013 SZ catalog with SDSS DR8 redMaPPer over $z \in [0.08, 0.6]$, diagnosing catalog and external-database redshift failures.[^rozo-2015a]

[^klein-2019]: A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region. Klein, M. 2019.
[^maturi-2019]: AMICO galaxy clusters in KiDS-DR3: sample properties and selection function. Maturi, Matteo. 2019.
[^planck-2016b]: Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts. Planck Collaboration. 2016.
[^rozo-2014]: redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog. Rozo, E. 2014.
[^rozo-2015a]: redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues. Rozo, E. 2015.
