---
type: Entity
title: "NORAS"
description: "Northern ROSAT All-Sky X-ray-selected galaxy cluster survey and catalog comprising 378 clusters across the northern extragalactic sky."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:44Z }
sources:
  - id: "bohringer-2000"
    resource: "../sources/bohringer-2000.md"
    title: "The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources"
    author: "human:bohringer-h"
    last_modified: 2000-01-01T00:00:00Z
  - id: "de-carvalho-2017"
    resource: "../sources/de-carvalho-2017.md"
    title: "Investigating the Relation between Galaxy Properties and the Gaussianity of the Velocity Distribution of Groups and Clusters"
    author: "human:de-carvalho-r-r"
    last_modified: 2017-01-01T00:00:00Z
  - id: "eckmiller-2011"
    resource: "../sources/eckmiller-2011.md"
    title: "Testing the Low-Mass End of X-Ray Scaling Relations with a Sample of Chandra Galaxy Groups"
    author: "human:h-j-eckmiller"
    last_modified: 2011-01-01T00:00:00Z
  - id: "koester-2007b"
    resource: "../sources/koester-2007b.md"
    title: "A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey"
    author: "human:koester-b-p"
    last_modified: 2007-01-01T00:00:00Z
  - id: "lovisari-inst-1-2015"
    resource: "../sources/lovisari-inst-1-2015.md"
    title: "Scaling properties of a complete X-ray selected galaxy group sample"
    author: "human:l-lovisari-inst-1"
    last_modified: 2015-01-01T00:00:00Z
  - id: "piffaretti-2011"
    resource: "../sources/piffaretti-2011.md"
    title: "The MCXC: a meta-catalogue of x-ray detected clusters of galaxies"
    author: "human:piffaretti-r"
    last_modified: 2011-01-01T00:00:00Z
  - id: "reiprich-2002"
    resource: "../sources/reiprich-2002.md"
    title: "The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters"
    author: "human:reiprich-thomas-h"
    last_modified: 2002-01-01T00:00:00Z
  - id: "szabo-2011"
    resource: "../sources/szabo-2011.md"
    title: "An Optical Catalog of Galaxy Clusters Obtained from an Adaptive Matched Filter Finder Applied to Sloan Digital Sky Survey Data Release 6"
    author: "human:szabo-t"
    last_modified: 2011-01-01T00:00:00Z
---

# NORAS

## Overview

The Northern [ROSAT All-Sky Survey (RASS)](../entities/rass.md) (NORAS) Galaxy Cluster Survey is an X-ray-selected sample of galaxy clusters in the northern celestial hemisphere ($\delta \ge 0^\circ$, $|b_{II}| \ge 20^\circ$) constructed for cosmological large-scale structure studies.[^bohringer-2000] Starting from 49,441 sources with detection likelihood $L > 10$ in the first processing of RASS (RASS I), the survey assembled a primary sample of 495 extended X-ray sources with count rates $\ge 0.06\ \mathrm{counts\ s^{-1}}$ in the $0.1\text{--}2.4\ \mathrm{keV}$ band using the [ROSAT](../entities/rosat.md) Position Sensitive Proportional Counter (PSPC).[^bohringer-2000] Reanalysis of the RASS II photon database with Growth Curve Analysis yielded the NORAS catalog of 378 X-ray-selected galaxy clusters and 117 non-cluster sources.[^bohringer-2000]

Together with its southern-hemisphere counterpart [REFLEX](../entities/reflex.md), NORAS provides homogeneous all-sky X-ray cluster coverage from [RASS](../entities/rass.md) and serves as a foundational parent sample for X-ray cluster cosmology, group scaling-relation studies, meta-catalogs, and optical cluster validation.[^piffaretti-2011][^eckmiller-2011][^koester-2007b]

## Key Facts
- **Subtype:** survey[^bohringer-2000]
- **Domain:** X-ray galaxy clusters and cluster cosmology[^bohringer-2000][^piffaretti-2011]
- **Key Specifications:** Northern extragalactic sky ($\delta \ge 0^\circ$, $|b_{II}| \ge 20^\circ$); 378 galaxy clusters and 117 non-cluster sources drawn from 495 extended RASS I candidates with PSPC count rates $\ge 0.06\ \mathrm{counts\ s^{-1}}$ in the $0.1\text{--}2.4\ \mathrm{keV}$ band, measured via Growth Curve Analysis on RASS II data.[^bohringer-2000]

## Relevance

NORAS underpins several widely used X-ray and multiwavelength cluster compilations across the literature:

- **Flux-limited cosmology and meta-catalogs:** NORAS contributed 25 clusters (plus 4 from NORAS II) to the 63-cluster flux-limited **HIFLUGCS** (`entities/hiflugcs`, candidate) sample ($f_X(0.1\text{--}2.4\ \mathrm{keV}) \ge 2.0 \times 10^{-11}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$) used to measure the local [Halo Mass Function](../concepts/halo-mass-function.md).[^reiprich-2002] Combined with [REFLEX](../entities/reflex.md), NORAS also serves as the cornerstone input to the homogenized 1,743-cluster [MCXC](../entities/mcxc.md) meta-catalog.[^piffaretti-2011]
- **Low-mass group scaling relations:** Along with [REFLEX](../entities/reflex.md) and **HIFLUGCS** (`entities/hiflugcs`, candidate), NORAS supplied candidates and luminosities for a statistically complete 112-group parent sample ($z > 0.01$, $L_{\text{x}} < 2.55 \times 10^{43}\,h_{70}^{-2}\,\mathrm{erg\,s^{-1}}$) tested with [Chandra](../entities/chandra.md),[^eckmiller-2011] as well as a complete flux-limited sample ($f_{\mathrm{lim}}(0.1\text{--}2.4\ \mathrm{keV}) = 5 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$, $0.010 \le z \le 0.035$) of 23 galaxy groups (20 analyzed) observed with [XMM-Newton](../entities/xmm-newton.md) to probe [Baryonic Feedback](../concepts/baryonic-feedback.md).[^lovisari-inst-1-2015]
- **Optical cluster validation and X-ray counterparts:** NORAS is routinely cross-matched with optical group and cluster catalogs in [SDSS](../entities/sdss.md), including centering validation for [maxBCG](../entities/maxbcg.md) (99 combined NORAS and [REFLEX](../entities/reflex.md) clusters in the footprint and redshift range),[^koester-2007b] optical–X-ray scaling-relation tests for the **AMF Cluster Finder** (`entities/amf`, candidate),[^szabo-2011] and X-ray counterpart identification for massive groups from the **Yang et al. (2007) Group Catalog** (`entities/yang-2007-catalog`, candidate).[^de-carvalho-2017]

## Related
- [ROSAT](../entities/rosat.md) — Space X-ray observatory and PSPC instrument used for the survey.[^bohringer-2000]
- [RASS](../entities/rass.md) — All-sky survey (RASS I and RASS II) from which NORAS was selected and measured.[^bohringer-2000]
- [REFLEX](../entities/reflex.md) — Complementary southern-hemisphere RASS cluster survey used as a completeness benchmark and paired with NORAS in joint X-ray and optical studies.[^bohringer-2000][^piffaretti-2011][^koester-2007b]
- [MCXC](../entities/mcxc.md) — Homogenized X-ray meta-catalog built with NORAS and [REFLEX](../entities/reflex.md) as its cornerstone.[^piffaretti-2011]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — All-sky bright flux-limited cluster sample incorporating 25 NORAS clusters and 4 NORAS II clusters.[^reiprich-2002]
- **ROSAT Brightest Cluster Sample (BCS)** (`entities/bcs`, candidate) — Earlier northern RASS cluster sample compared against NORAS.[^bohringer-2000]
- **Abell / ACO Catalog** (`entities/abell-catalog`, candidate) — Optical catalog cross-matched with NORAS for completeness and extent-likelihood diagnostics.[^bohringer-2000]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary scientific motivation for constructing the NORAS cluster sample.[^bohringer-2000]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-matching of NORAS X-ray clusters with optical cluster finders and follow-up X-ray observatories.[^koester-2007b][^szabo-2011]
- [Miscentering](../concepts/miscentering.md) — Optical cluster centering validated against NORAS and [REFLEX](../entities/reflex.md) X-ray centers.[^koester-2007b]

## Source History
- [bohringer-2000](../sources/bohringer-2000.md) — Presented the NORAS catalog of 378 X-ray-selected galaxy clusters and 117 non-cluster sources from RASS using Growth Curve Analysis.[^bohringer-2000]
- [reiprich-2002](../sources/reiprich-2002.md) — Drew 25 clusters from NORAS (and 4 from NORAS II) to construct the 63-cluster HIFLUGCS flux-limited sample.[^reiprich-2002]
- [koester-2007b](../sources/koester-2007b.md) — Combined NORAS and [REFLEX](../entities/reflex.md) catalogs (99 clusters in overlap) for cross-matching and centering validation of [maxBCG](../entities/maxbcg.md).[^koester-2007b]
- [piffaretti-2011](../sources/piffaretti-2011.md) — Incorporated NORAS alongside [REFLEX](../entities/reflex.md) as the cornerstone of the homogenized [MCXC](../entities/mcxc.md) meta-catalog.[^piffaretti-2011]
- [szabo-2011](../sources/szabo-2011.md) — Cross-matched NORAS with the [SDSS](../entities/sdss.md) DR6 **AMF Cluster Finder** (`entities/amf`, candidate) catalog to test optical–X-ray scaling relations.[^szabo-2011]
- [eckmiller-2011](../sources/eckmiller-2011.md) — Used NORAS as a parent catalog for a 112-group complete sample to test low-mass X-ray scaling relations with [Chandra](../entities/chandra.md).[^eckmiller-2011]
- [lovisari-inst-1-2015](../sources/lovisari-inst-1-2015.md) — Selected a complete, flux-limited sample of local galaxy groups from NORAS and [REFLEX](../entities/reflex.md) for [XMM-Newton](../entities/xmm-newton.md) scaling-relation analysis.[^lovisari-inst-1-2015]
- [de-carvalho-2017](../sources/de-carvalho-2017.md) — Used NORAS alongside **BAX** (`entities/bax`, candidate) and [REFLEX](../entities/reflex.md) to identify X-ray counterparts for [SDSS](../entities/sdss.md)-DR7 groups.[^de-carvalho-2017]

[^bohringer-2000]: The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources. human:bohringer-h. 2000.
[^de-carvalho-2017]: Investigating the Relation between Galaxy Properties and the Gaussianity of the Velocity Distribution of Groups and Clusters. human:de-carvalho-r-r. 2017.
[^eckmiller-2011]: Testing the Low-Mass End of X-Ray Scaling Relations with a Sample of Chandra Galaxy Groups. human:h-j-eckmiller. 2011.
[^koester-2007b]: A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey. human:koester-b-p. 2007.
[^lovisari-inst-1-2015]: Scaling properties of a complete X-ray selected galaxy group sample. human:l-lovisari-inst-1. 2015.
[^piffaretti-2011]: The MCXC: a meta-catalogue of x-ray detected clusters of galaxies. human:piffaretti-r. 2011.
[^reiprich-2002]: The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters. human:reiprich-thomas-h. 2002.
[^szabo-2011]: An Optical Catalog of Galaxy Clusters Obtained from an Adaptive Matched Filter Finder Applied to Sloan Digital Sky Survey Data Release 6. human:szabo-t. 2011.
