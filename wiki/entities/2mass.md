---
type: Entity
title: "2MASS"
description: "Homogeneous infrared JHK survey and bright-star catalog used in cluster cosmology studies for stellar-locus photometric calibration, geometric masking, and prior richness-mass studies."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T15:03:49Z }
sources:
  - id: "dietrich-2019"
    resource: "../sources/dietrich-2019.md"
    title: "Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters"
    author: "human:dietrich-j-p"
    last_modified: 2019-01-01T00:00:00Z
  - id: "gruen-2014"
    resource: "../sources/gruen-2014.md"
    title: "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys"
    author: "human:gruen-d"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rozo-2009"
    resource: "../sources/rozo-2009.md"
    title: "Constraining the Scatter in the Mass-richness Relation of maxBCG Clusters with Weak Lensing and X-ray Data"
    author: "human:rozo-eduardo"
    last_modified: 2009-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
---

# 2MASS

## Overview

2MASS is a homogeneous infrared survey providing *JHK* magnitudes and a bright-star catalog used across optical and multiwavelength galaxy cluster studies.[^gruen-2014][^rozo-2009][^rykoff-2016] In weak lensing follow-up of Sunyaev-Zel'dovich-selected clusters, 2MASS photometry serves as an external reference for stellar locus regression to calibrate optical photometric zero-points, particularly in fields lacking dedicated standard-star observations.[^dietrich-2019][^gruen-2014]

In wide-field optical cluster finding, 2MASS is used as a bright-star catalog ($J < 13$) to define geometric survey masks.[^rykoff-2016] It is also referenced as a homogeneous survey in prior cluster richness-mass tracer studies.[^rozo-2009]

## Key Facts

- **Subtype:** survey[^rozo-2009]
- **Domain:** Infrared photometry and bright-star reference for cluster cosmology[^gruen-2014][^rykoff-2016]
- **Key Specifications:** Homogeneous survey providing *JHK* infrared magnitudes for stellar-locus photometric zero-point calibration and a bright-star catalog ($J < 13$) for geometric masking.[^gruen-2014][^rozo-2009][^rykoff-2016]

## Relevance

Across the cluster-cosmology papers in this wiki, 2MASS functions primarily as an auxiliary calibration and masking resource rather than a primary cluster-detection survey. In ground-based weak lensing mass calibration of [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Planck Collaboration / CMB](../entities/planck.md) clusters using **Wide-Field Imager (WFI)** (`entities/wfi`, candidate) and **Megacam (Magellan Clay)** (`entities/megacam`, candidate) imaging, cross-matching optical stars against 2MASS *JHK* photometry with stellar locus regression anchors photometric zero-points needed for consistent optical magnitudes and background galaxy selection.[^dietrich-2019][^gruen-2014]

For optical cluster catalogs built with the [redMaPPer cluster finder](../entities/redmapper.md) on [Dark Energy Survey (DES)](../entities/des.md) Science Verification (SVA1 Gold) data, the 2MASS $J < 13$ bright-star catalog defines geometric star masks that enter the effective survey area and completeness scale factor $S$.[^rykoff-2016] Earlier homogeneous cluster richness-mass tracer studies based on 2MASS also provide context for constraints on the [maxBCG](../entities/maxbcg.md) mass-richness scatter.[^rozo-2009]

## Related

- [Dark Energy Survey (DES)](../entities/des.md) — Uses the 2MASS $J < 13$ bright-star catalog for geometric masking in SVA1 Gold.[^rykoff-2016]
- [redMaPPer cluster finder](../entities/redmapper.md) — Incorporates 2MASS bright-star masks into its geometric mask fraction $f_{\rm mask}$ and richness completeness correction $S$.[^rykoff-2016]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Optical weak lensing follow-up of SPT-SZ clusters cross-matches with 2MASS via stellar locus regression for photometric calibration.[^dietrich-2019][^gruen-2014]
- [Planck Collaboration / CMB](../entities/planck.md) — WFI optical follow-up of *Planck* clusters uses 2MASS *JHK* magnitudes for photometric zero-point calibration.[^gruen-2014]
- [maxBCG](../entities/maxbcg.md) — Compared against prior homogeneous 2MASS cluster richness-mass tracer studies.[^rozo-2009]
- **Megacam (Magellan Clay)** (`entities/megacam`, candidate) — Optical weak lensing imaging calibrated via cross-matching with 2MASS and stellar locus regression.[^dietrich-2019]
- **Wide-Field Imager (WFI)** (`entities/wfi`, candidate) — Optical imaging whose zero-points are calibrated using 2MASS *JHK* magnitudes and stellar locus colors in fields lacking standard-star observations.[^gruen-2014]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Relies on calibrated optical photometry anchored with 2MASS stellar-locus cross-matching for cluster lensing analyses.[^dietrich-2019][^gruen-2014]
- [Cluster Finder Percolation and Masking](../concepts/percolation.md) — Evaluates cluster richness completeness under geometric masks informed by 2MASS $J < 13$ bright stars.[^rykoff-2016]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Contextualized by prior homogeneous 2MASS richness-mass tracer studies.[^rozo-2009]

## Source History

- [rozo-2009](../sources/rozo-2009.md) — References 2MASS as a homogeneous survey used in prior cluster richness-mass tracer studies.[^rozo-2009]
- [gruen-2014](../sources/gruen-2014.md) — Uses 2MASS *JHK* infrared magnitudes with stellar locus colors for photometric zero-point calibration in WFI fields lacking standard-star observations.[^gruen-2014]
- [rykoff-2016](../sources/rykoff-2016.md) — Uses the 2MASS bright-star catalog ($J < 13$) for geometric masking in the DES SVA1 Gold catalog.[^rykoff-2016]
- [dietrich-2019](../sources/dietrich-2019.md) — Cross-matches Magellan/Megacam photometry with 2MASS and stellar locus regression for optical photometric calibration of SPT-SZ clusters.[^dietrich-2019]

[^dietrich-2019]: Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters. Dietrich, J. P. 2019.
[^gruen-2014]: Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys. Gruen, D. 2014.
[^rozo-2009]: Constraining the Scatter in the Mass-richness Relation of maxBCG Clusters with Weak Lensing and X-ray Data. Rozo, Eduardo. 2009.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. Rykoff, E. S. 2016.
