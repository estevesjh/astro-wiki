---
type: Entity
title: "APM Galaxy Survey"
description: "Wide-field photographic galaxy survey and catalogue constructed from scanned UK Schmidt Telescope Southern Sky Survey plates, used for early large-scale clustering measurements and target selection."
tags: ["survey", "large-scale-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:24:48Z }
sources:
  - id: "colless-2001"
    resource: "../sources/colless-2001.md"
    title: "The 2dF Galaxy Redshift Survey: spectra and redshifts"
    author: "human:colless-matthew"
    last_modified: 2001-01-01T00:00:00Z
  - id: "ebeling-2001"
    resource: "../sources/ebeling-2001.md"
    title: "MACS: A Quest for the Most Massive Galaxy Clusters in the Universe"
    author: "human:ebeling-h"
    last_modified: 2001-01-01T00:00:00Z
  - id: "kravtsov-2004"
    resource: "../sources/kravtsov-2004.md"
    title: "The Dark Side of the Halo Occupation Distribution"
    author: "human:kravtsov-andrey-v"
    last_modified: 2004-01-01T00:00:00Z
  - id: "peacock-2000"
    resource: "../sources/peacock-2000.md"
    title: "Halo occupation numbers and galaxy bias"
    author: "human:peacock-j-a"
    last_modified: 2000-01-01T00:00:00Z
  - id: "postman-1996"
    resource: "../sources/postman-1996.md"
    title: "The Palomar Distant Clusters Survey. I. The Cluster Catalog"
    author: "human:postman-marc"
    last_modified: 1996-01-01T00:00:00Z
  - id: "springel-2005b"
    resource: "../sources/springel-2005b.md"
    title: "Simulations of the formation, evolution and clustering of galaxies and quasars"
    author: "human:springel-volker"
    last_modified: 2005-01-01T00:00:00Z
  - id: "wechsler-2018"
    resource: "../sources/wechsler-2018.md"
    title: "The Connection Between Galaxies and Their Dark Matter Halos"
    author: "human:wechsler-risa-h"
    last_modified: 2018-01-01T00:00:00Z
---

# APM Galaxy Survey

## Overview
The Automated Plate Measuring (APM) Galaxy Survey and catalogue is an early wide-field photographic survey covering $\sim 10^4\,\text{deg}^2$ down to $b_J = 20.5$, built by scanning 390 plates from the **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) Southern Sky Survey.[^colless-2001] In its revised and extended form, the APM galaxy catalogue defines photometry in the $b_J$ (or $B_J$) magnitude system and serves as both a foundational local clustering dataset and an input photometric target catalog for follow-up spectroscopic observations.[^colless-2001][^peacock-2000]

Across galaxy-halo connection and cosmological structure studies, APM measurements of the $z \simeq 0$ galaxy two-point correlation function and power spectrum serve as observational benchmarks for [Halo Model](../concepts/halo-model.md) and [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) predictions as well as $N$-body simulations.[^wechsler-2018][^peacock-2000][^kravtsov-2004][^springel-2005b] APM optical colors are also used alongside the **Digitized Sky Survey (DSS)** (`entities/dss`, candidate) for X-ray cluster candidate screening,[^ebeling-2001] and the associated APM Cluster Catalog serves as a reference in optical cluster catalog comparisons.[^postman-1996]

## Key Facts
- **Subtype:** survey
- **Domain:** Large-scale structure, galaxy clustering, and optical cluster screening[^wechsler-2018][^ebeling-2001]
- **Key Specifications:** Revised and extended photometric catalogue derived from 390 **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) Southern Sky Survey plates, covering $\sim 10^4\,\text{deg}^2$ down to $b_J = 20.5$;[^colless-2001] down to an extinction-corrected limit of $b_J = 19.45$, the galaxy surface density is $\approx 165\,\text{deg}^{-2}$.[^colless-2001]

## Relevance
- **Spectroscopic Target Selection:** The revised and extended APM galaxy catalogue provides the input target sample for the [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) down to an extinction-corrected magnitude limit of $b_J = 19.45$ over roughly $2000\,\text{deg}^2$.[^colless-2001]
- **Galaxy Clustering and [Galaxy Bias](../concepts/galaxy-bias.md) Benchmarks:** The APM galaxy power spectrum (in the $B_J$ magnitude system) and two-point correlation function at $z = 0$ are used to test [Halo Model](../concepts/halo-model.md) and [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) prescriptions in $\Lambda\mathrm{CDM}$ and $\tau\mathrm{CDM}$ cosmologies,[^peacock-2000][^kravtsov-2004][^wechsler-2018] as well as simulated galaxy clustering in the [Millennium Simulation](../entities/millennium.md).[^springel-2005b]
- **Cluster Screening and Catalog Comparisons:** APM optical colors assist candidate screening of [ROSAT](../entities/rosat.md)/[RASS](../entities/rass.md) X-ray sources in the **MAssive Cluster Survey (MACS)** (`entities/macs`, candidate),[^ebeling-2001] while the APM Cluster Catalog is cited in optical cluster catalog comparisons for the **Palomar Distant Cluster Survey (PDCS)** (`entities/pdcs`, candidate).[^postman-1996]

## Related
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — spectroscopic survey selecting galaxy targets down to $b_J = 19.45$ from the revised and extended APM galaxy catalogue[^colless-2001]
- **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) — telescope acquiring the 390 Southern Sky Survey plates scanned by APM[^colless-2001]
- [Millennium Simulation](../entities/millennium.md) — $\Lambda\mathrm{CDM}$ $N$-body simulation compared against APM $z = 0$ galaxy clustering[^springel-2005b]
- **MAssive Cluster Survey (MACS)** (`entities/macs`, candidate) — X-ray cluster survey using APM optical colors and **Digitized Sky Survey (DSS)** (`entities/dss`, candidate) imaging for candidate screening[^ebeling-2001]
- **Palomar Distant Cluster Survey (PDCS)** (`entities/pdcs`, candidate) — optical/near-IR cluster survey referencing the APM Cluster Catalog[^postman-1996]
- [Galaxy Bias](../concepts/galaxy-bias.md) — clustering and scale-dependent bias models compared against APM galaxy power-spectrum and correlation-function measurements[^peacock-2000][^kravtsov-2004]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — halo-based galaxy occupation prescriptions tested against APM clustering[^peacock-2000][^kravtsov-2004]

## Source History
- [wechsler-2018](../sources/wechsler-2018.md) — notes the APM Galaxy Survey as an early wide-field survey measuring the galaxy two-point correlation function[^wechsler-2018]
- [springel-2005b](../sources/springel-2005b.md) — cites APM as a galaxy survey used for $z = 0$ clustering comparisons[^springel-2005b]
- [kravtsov-2004](../sources/kravtsov-2004.md) — cites the APM Galaxy Survey for earlier $z = 0$ halo versus galaxy correlation function comparisons[^kravtsov-2004]
- [colless-2001](../sources/colless-2001.md) — describes the revised and extended APM galaxy catalogue ($\sim 10^4\,\text{deg}^2$, $b_J = 20.5$, 390 UKST plates) used for [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) target selection down to $b_J = 19.45$ ($\approx 165\,\text{deg}^{-2}$)[^colless-2001]
- [ebeling-2001](../sources/ebeling-2001.md) — uses APM optical colors alongside **Digitized Sky Survey (DSS)** (`entities/dss`, candidate) imaging for **MAssive Cluster Survey (MACS)** (`entities/macs`, candidate) candidate screening[^ebeling-2001]
- [peacock-2000](../sources/peacock-2000.md) — plots the APM Survey galaxy power spectrum and references the $B_J$ magnitude system against $\Lambda\mathrm{CDM}$ and $\tau\mathrm{CDM}$ predictions[^peacock-2000]
- [postman-1996](../sources/postman-1996.md) — references the APM Cluster Catalog in comparisons with the **Palomar Distant Cluster Survey (PDCS)** (`entities/pdcs`, candidate)[^postman-1996]

[^colless-2001]: The 2dF Galaxy Redshift Survey: spectra and redshifts. human:colless-matthew. 2001.
[^ebeling-2001]: MACS: A Quest for the Most Massive Galaxy Clusters in the Universe. human:ebeling-h. 2001.
[^kravtsov-2004]: The Dark Side of the Halo Occupation Distribution. human:kravtsov-andrey-v. 2004.
[^peacock-2000]: Halo occupation numbers and galaxy bias. human:peacock-j-a. 2000.
[^postman-1996]: The Palomar Distant Clusters Survey. I. The Cluster Catalog. human:postman-marc. 1996.
[^springel-2005b]: Simulations of the formation, evolution and clustering of galaxies and quasars. human:springel-volker. 2005.
[^wechsler-2018]: The Connection Between Galaxies and Their Dark Matter Halos. human:wechsler-risa-h. 2018.
