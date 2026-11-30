---
type: Entity
title: "BCS (Blanco Cosmology Survey / ROSAT Brightest Cluster Sample)"
description: "Acronym shared in this corpus by two distinct cluster-cosmology datasets: the ~80 deg^2 optical Blanco Cosmology Survey (BCS) and the northern-sky X-ray ROSAT Brightest Cluster Sample (BCS)."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:20Z }
sources:
  - id: "bohringer-2000"
    resource: "../sources/bohringer-2000.md"
    title: "The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources"
    author: "human:bohringer-h"
    last_modified: 2000-01-01T00:00:00Z
  - id: "cunha-2009b"
    resource: "../sources/cunha-2009b.md"
    title: "Constraining dark energy with clusters: Complementarity with other probes"
    author: "human:cunha-carlos"
    last_modified: 2009-01-01T00:00:00Z
  - id: "desai-2012"
    resource: "../sources/desai-2012.md"
    title: "The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release"
    author: "human:desai-s"
    last_modified: 2012-01-01T00:00:00Z
  - id: "ebeling-2001"
    resource: "../sources/ebeling-2001.md"
    title: "MACS: A Quest for the Most Massive Galaxy Clusters in the Universe"
    author: "human:ebeling-h"
    last_modified: 2001-01-01T00:00:00Z
  - id: "ehlert-2015"
    resource: "../sources/ehlert-2015.md"
    title: "X-ray bright active galactic nuclei in massive galaxy clusters - III. New insights into the triggering mechanisms of cluster AGN"
    author: "human:ehlert-s"
    last_modified: 2015-01-01T00:00:00Z
  - id: "mantz-2010b"
    resource: "../sources/mantz-2010b.md"
    title: "The observed growth of massive galaxy clusters - II. X-ray scaling relations"
    author: "human:mantz-a"
    last_modified: 2010-01-01T00:00:00Z
  - id: "mohr-2012"
    resource: "../sources/mohr-2012.md"
    title: "The Dark Energy Survey data processing and calibration system"
    author: "human:mohr-joseph-j"
    last_modified: 2012-01-01T00:00:00Z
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
  - id: "vanderlinde-2010"
    resource: "../sources/vanderlinde-2010.md"
    title: "Galaxy Clusters Selected with the Sunyaev-Zel'dovich Effect from 2008 South Pole Telescope Observations"
    author: "human:vanderlinde-k"
    last_modified: 2010-01-01T00:00:00Z
---

# BCS (Blanco Cosmology Survey / ROSAT Brightest Cluster Sample)

## Overview

In the astrophysics literature compiled in this wiki, the acronym **BCS** refers to two distinct surveys/catalogs that play prominent roles in [cluster cosmology](../concepts/cluster-cosmology.md) and multiwavelength cluster follow-up:

1. **Blanco Cosmology Survey (optical imaging survey):** A 60-night $griz$ optical imaging survey covering $\sim 80\text{ deg}^2$ of the southern sky, conducted between 2005 and 2008 with the Mosaic2 imager on the CTIO Blanco 4m telescope.[^desai-2012] Designed to overlap millimeter-wave [Sunyaev-Zel'dovich effect](../concepts/sunyaev-zeldovich-effect.md) surveys, it comprises two fields centered near $(\alpha, \delta) = (5.5\text{ hr}, -52^\circ)$ ($\sim 45\text{ deg}^2$, 138 coadded tiles) and $(23.5\text{ hr}, -55^\circ)$ ($\sim 35\text{ deg}^2$, 104 coadded tiles).[^desai-2012]
2. **ROSAT Brightest Cluster Sample (X-ray cluster catalog):** An earlier northern-sky ($z < 0.3$) X-ray flux-limited galaxy cluster sample (Ebeling et al. 1998) constructed from the [ROSAT All-Sky Survey (RASS)](../entities/rass.md).[^bohringer-2000][^ebeling-2001][^mantz-2010b] Along with its extension (`BCS-E` / `eBCS`), it serves as a foundational low-redshift X-ray reference sample for cluster luminosity functions, scaling relations, and meta-catalogs.[^ebeling-2001][^mantz-2010b][^piffaretti-2011]

## Key Facts

- **Subtype:** survey (Blanco Cosmology Survey) / catalog (ROSAT Brightest Cluster Sample)[^desai-2012][^mantz-2010b]
- **Domain:** Optical wide-field imaging and photometric redshifts (Blanco Cosmology Survey); X-ray cluster selection and scaling relations (ROSAT Brightest Cluster Sample)[^desai-2012][^mantz-2010b]
- **Key Specifications (Blanco Cosmology Survey):** $\sim 80\text{ deg}^2$ in $griz$ using the **Blanco 4m Telescope / Mosaic2** (`entities/blanco-mosaic2`, candidate) 8-CCD prime-focus imager ($0.27''\text{ pixel}^{-1}$, $\sim 0.4\text{ deg}^2$ FOV); processed with **DESDM** (`entities/desdm`, candidate), **PSFEx** (`entities/psfex`, candidate), [SExtractor](../entities/sextractor.md), and **ANNz** (`entities/annz`, candidate), with [2MASS](../entities/2mass.md) $J$-band stellar-locus photometric calibration and **USNO-B** (`entities/usno-b`, candidate) astrometric calibration ($\sim 45\text{ mas}$ accuracy).[^desai-2012]
- **Key Specifications (ROSAT Brightest Cluster Sample):** Northern-sky ($z < 0.3$) [RASS](../entities/rass.md) X-ray flux-limited cluster sample (including the `BCS-E` / `eBCS` extension) used alongside [REFLEX](../entities/reflex.md) and **MAssive Cluster Survey (MACS)** (`entities/macs`, candidate).[^ebeling-2001][^mantz-2010b][^piffaretti-2011]

## Relevance

The **Blanco Cosmology Survey** served both as an optical follow-up dataset for early millimeter-wave cluster discoveries and as a real-sky testbed for Dark Energy Survey data processing. It provided Mosaic2 optical imaging and [photometric redshifts](../concepts/photometric-redshifts.md) for the first cosmologically significant catalog of 21 SZ-selected clusters (plus 1 unconfirmed candidate) at $0.15 \le z > 1$ (median $z = 0.74$) detected in $178\,\mathrm{deg}^2$ of 2008 [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) observations.[^vanderlinde-2010] Its footprint overlaps [SPT-SZ](../entities/spt-sz.md) (15 cluster candidates and [CMB lensing](../concepts/cmb-lensing.md) cross-correlations), [SPTpol](../entities/sptpol.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md) (23 hr field), and **ACBAR** (`entities/acbar`, candidate) (5 hr field).[^desai-2012] In addition, the $\sim 10^2\ \mathrm{deg}^2$ BCS Mosaic2 dataset was used to validate **DESDM** (`entities/desdm`, candidate) photometry, deblending, and `SPREAD_MODEL` star-galaxy classification ahead of DES operations.[^desai-2012][^mohr-2012]

The **ROSAT Brightest Cluster Sample** is a cornerstone input to wide-area X-ray cluster compilations and cosmological analyses. It served as a completeness and calibration benchmark for **NORAS** (`entities/noras`, candidate)[^bohringer-2000] and provided the local ($z < 0.3$) X-ray luminosity function and hardness-ratio calibration for **MAssive Cluster Survey (MACS)** (`entities/macs`, candidate).[^ebeling-2001] BCS also supplied candidate clusters to the 63-cluster flux-limited **HIFLUGCS** (`entities/hiflugcs`, candidate) sample[^reiprich-2002], contributed 78 northern-sky clusters (37 with pointed follow-up) to the 238-cluster joint cosmology and X-ray scaling-relation analysis of Mantz et al.[^mantz-2010b], was homogenized into the 1,743-cluster [MCXC](../entities/mcxc.md) meta-catalog[^piffaretti-2011], and supplied low-redshift parent clusters for [Chandra X-ray Observatory](../entities/chandra.md) studies of cluster AGN triggering.[^ehlert-2015]

## Related

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Southern mm-wave SZ survey overlapping the optical BCS footprint and using BCS for photometric redshifts.[^vanderlinde-2010][^desai-2012]
- [SPTpol](../entities/sptpol.md) — Deep mm-wave survey targeting the optical BCS footprint.[^desai-2012]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — mm-wave SZ survey overlapping the 23 hr optical BCS field.[^desai-2012]
- **DESDM** (`entities/desdm`, candidate) — Pipeline used to process optical BCS data and validated against BCS photometry, deblending, and `SPREAD_MODEL`.[^desai-2012][^mohr-2012]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Parent X-ray survey underlying the ROSAT Brightest Cluster Sample.[^bohringer-2000][^mantz-2010b]
- [REFLEX](../entities/reflex.md) — Complementary southern-sky [RASS](../entities/rass.md) cluster survey paired with the northern-sky X-ray BCS in scaling-relation and meta-catalog studies.[^mantz-2010b][^piffaretti-2011]
- [MCXC](../entities/mcxc.md) — Homogenized X-ray cluster meta-catalog incorporating `BCS/eBCS`.[^piffaretti-2011]
- **MAssive Cluster Survey (MACS)** (`entities/macs`, candidate) — Higher-redshift ($z > 0.3$) [RASS](../entities/rass.md) cluster survey calibrated against the local XLF and hardness ratios from `BCS / BCS-E`.[^ebeling-2001]

## Source History

- [desai-2012](../sources/desai-2012.md) — Presents the $\sim 80\text{ deg}^2$ $griz$ optical Blanco Cosmology Survey observations, **DESDM** (`entities/desdm`, candidate) processing, calibration, and public data release.[^desai-2012]
- [mohr-2012](../sources/mohr-2012.md) — Uses the optical BCS Mosaic2 dataset ($\sim 10^2\ \mathrm{deg}^2$) to test **DESDM** (`entities/desdm`, candidate) photometry, deblending, and `SPREAD_MODEL`.[^mohr-2012]
- [vanderlinde-2010](../sources/vanderlinde-2010.md) — Uses optical BCS Mosaic II imaging for photometric redshifts of 2008 [SPT-SZ](../entities/spt-sz.md) SZ-selected clusters.[^vanderlinde-2010]
- [cunha-2009b](../sources/cunha-2009b.md) — Mentions the Blanco Cosmology Survey (BCS) in the context of optical and SZ cluster survey forecasts.[^cunha-2009b]
- [ehlert-2015](../sources/ehlert-2015.md) — Draws part of its 135-cluster sample ($0.2 < z < 0.9$) from the X-ray ROSAT Brightest Cluster Sample for [Chandra X-ray Observatory](../entities/chandra.md) AGN analysis.[^ehlert-2015]
- [piffaretti-2011](../sources/piffaretti-2011.md) — Incorporates and homogenizes `BCS/eBCS` into the 1,743-cluster [MCXC](../entities/mcxc.md) meta-catalog.[^piffaretti-2011]
- [mantz-2010b](../sources/mantz-2010b.md) — Uses 78 clusters (37 with follow-up) from the northern-sky ROSAT BCS in a joint cosmological and X-ray scaling-relation analysis.[^mantz-2010b]
- [reiprich-2002](../sources/reiprich-2002.md) — Uses the X-ray BCS as one of nine input candidate catalogs for the 63-cluster **HIFLUGCS** (`entities/hiflugcs`, candidate) sample.[^reiprich-2002]
- [ebeling-2001](../sources/ebeling-2001.md) — Uses `BCS / BCS-E` ($z < 0.3$) for local X-ray luminosity function and hardness-ratio calibration of **MACS** (`entities/macs`, candidate).[^ebeling-2001]
- [bohringer-2000](../sources/bohringer-2000.md) — Compares the **NORAS** (`entities/noras`, candidate) northern [RASS](../entities/rass.md) cluster survey against the earlier ROSAT Brightest Cluster Sample.[^bohringer-2000]

[^bohringer-2000]: The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources. human:bohringer-h. 2000.
[^cunha-2009b]: Constraining dark energy with clusters: Complementarity with other probes. human:cunha-carlos. 2009.
[^desai-2012]: The Blanco Cosmology Survey: Data Acquisition, Processing, Calibration, Quality Diagnostics, and Data Release. human:desai-s. 2012.
[^ebeling-2001]: MACS: A Quest for the Most Massive Galaxy Clusters in the Universe. human:ebeling-h. 2001.
[^ehlert-2015]: X-ray bright active galactic nuclei in massive galaxy clusters - III. New insights into the triggering mechanisms of cluster AGN. human:ehlert-s. 2015.
[^mantz-2010b]: The observed growth of massive galaxy clusters - II. X-ray scaling relations. human:mantz-a. 2010.
[^mohr-2012]: The Dark Energy Survey data processing and calibration system. human:mohr-joseph-j. 2012.
[^piffaretti-2011]: The MCXC: a meta-catalogue of x-ray detected clusters of galaxies. human:piffaretti-r. 2011.
[^reiprich-2002]: The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters. human:reiprich-thomas-h. 2002.
[^vanderlinde-2010]: Galaxy Clusters Selected with the Sunyaev-Zel'dovich Effect from 2008 South Pole Telescope Observations. human:vanderlinde-k. 2010.
