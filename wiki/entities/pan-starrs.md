---
type: Entity
title: "Pan-STARRS"
description: "A wide-field ground-based optical photometric survey referenced across cluster-finding, richness-calibration, and Euclid photometric-redshift studies."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:46Z }
sources:
  - id: "aguena-2021"
    resource: "../sources/aguena-2021.md"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "andreon-2015"
    resource: "../sources/andreon-2015.md"
    title: "Making the observational parsimonious richness a working mass proxy"
    author: "human:s-andreon"
    last_modified: 2015-01-01T00:00:00Z
  - id: "bellagamba-2018"
    resource: "../sources/bellagamba-2018.md"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba-fabio"
    last_modified: 2018-01-01T00:00:00Z
  - id: "castignani-2016"
    resource: "../sources/castignani-2016.md"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani-g"
    last_modified: 2016-01-01T00:00:00Z
  - id: "laureijs-2011"
    resource: "../sources/laureijs-2011.md"
    title: "Euclid Definition Study Report"
    author: "human:laureijs-r"
    last_modified: 2011-01-01T00:00:00Z
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rykoff-2014"
    resource: "../sources/rykoff-2014.md"
    title: "redMaPPer. I. Algorithm and SDSS DR8 Catalog"
    author: "human:rykoff-e-s"
    last_modified: 2014-01-01T00:00:00Z
---

# Pan-STARRS

## Overview

**Pan-STARRS** is a wide-field, ground-based optical photometric survey cited in the galaxy cluster and cosmology literature as part of the landscape of contemporary and emerging imaging datasets.[^laureijs-2011][^rykoff-2014][^rozo-2014][^castignani-2016][^aguena-2021] Across the sources in this wiki, Pan-STARRS appears in two main contexts: as a source of complementary ground-based visible-band photometry for space-based weak-lensing photometric redshifts in **Euclid** (`entities/euclid`, candidate),[^laureijs-2011] and as a wide-field optical survey motivating the development of photometric cluster finders, membership estimators, and richness-based mass proxies.[^rykoff-2014][^andreon-2015][^castignani-2016][^bellagamba-2018][^aguena-2021]

None of the supporting sources in this wiki run their primary cluster-catalog benchmarks directly on Pan-STARRS data; instead, they cite Pan-STARRS alongside surveys such as **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate), **Dark Energy Survey (DES)** (`entities/des`, candidate), **KiDS** (`entities/kids`, candidate), **Hyper Suprime-Cam (HSC)** (`entities/hsc`, candidate), and **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) to establish the observational context for large-area photometric cluster cosmology.[^rykoff-2014][^rozo-2014][^bellagamba-2018][^aguena-2021]

## Key Facts

- **Subtype:** survey[^laureijs-2011][^aguena-2021]
- **Domain:** Optical wide-field photometric imaging, **Photometric Redshifts** (`concepts/photometric-redshifts`, candidate), and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^laureijs-2011][^rykoff-2014][^bellagamba-2018]
- **Key Specifications:** Ground-based visible-band photometric survey identified as providing complementary optical imaging to **Euclid** (`entities/euclid`, candidate) near-infrared ($Y, J, H$) observations; specific Pan-STARRS footprint area, filter passbands, and magnitude limits are not detailed in the supporting sources.[^laureijs-2011][^castignani-2016][^aguena-2021]

## Relevance

In the **Euclid** (`entities/euclid`, candidate) Phase A Definition Study Report, achieving the weak-lensing photometric redshift precision requirement of $\sigma_z / (1 + z) < 0.05$ cannot rely solely on Euclid's space-based visible ($R+I+Z$) and near-infrared ($Y, J, H$) photometry and instead depends on complementing those bands with ground-based visible-band photometry from public data or surveys such as **Dark Energy Survey (DES)** (`entities/des`, candidate), **KiDS** (`entities/kids`, candidate), and Pan-STARRS.[^laureijs-2011]

Within optical galaxy cluster studies, Pan-STARRS is repeatedly cited as one of the ongoing wide-field photometric surveys driving the need for automated cluster-detection algorithms, non-parametric membership probabilities, and low-scatter optical mass proxies.[^rykoff-2014][^rozo-2014][^andreon-2015][^castignani-2016][^bellagamba-2018][^aguena-2021] These include red-sequence matched-filter algorithms such as **redMaPPer** (`entities/redmapper`, candidate),[^rykoff-2014][^rozo-2014] optimal matched-filter methods such as **AMICO** (`entities/amico`, candidate),[^bellagamba-2018] wavelet-based photometric-redshift finders such as **WaZP** (`entities/wazp`, candidate),[^aguena-2021] Bayesian **Cluster Membership Probability** (`concepts/cluster-membership-probability`, candidate) estimators,[^castignani-2016] and self-consistent iterative **Cluster Richness** (`concepts/cluster-richness`, candidate) mass proxies.[^andreon-2015]

## Related

- **Euclid** (`entities/euclid`, candidate) — Space mission requiring complementary ground-based visible photometry from surveys such as Pan-STARRS to meet weak-lensing photo-$z$ precision.[^laureijs-2011]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — Contemporary wide-field optical survey grouped with Pan-STARRS for Euclid photo-$z$ support and optical cluster-finding motivation.[^laureijs-2011][^rozo-2014][^bellagamba-2018]
- **KiDS** (`entities/kids`, candidate) — Contemporary ground-based optical survey cited alongside Pan-STARRS for Euclid complementary optical bands and cluster searches.[^laureijs-2011][^bellagamba-2018][^aguena-2021]
- **Hyper Suprime-Cam (HSC)** (`entities/hsc`, candidate) — Wide-field optical survey cited alongside Pan-STARRS in introductions to optical cluster catalogs and richness calibration.[^rykoff-2014][^rozo-2014][^andreon-2015]
- **CFHTLS** (`entities/cfhtls`, candidate) — Wide-field optical survey mentioned alongside Pan-STARRS as a target dataset for photometric cluster-membership assignment.[^castignani-2016]
- **Photometric Redshifts** (`concepts/photometric-redshifts`, candidate) — Key observable enabled by combining space-based NIR photometry with ground-based optical imaging such as Pan-STARRS.[^laureijs-2011]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Scientific domain motivating cluster-finding and richness-calibration methods across wide-field optical surveys including Pan-STARRS.[^rykoff-2014][^andreon-2015][^bellagamba-2018]

## Source History

- [aguena-2021](../sources/aguena-2021.md) — References Pan-STARRS in the introduction as a wide-field optical survey motivating photometric-redshift cluster finding with WaZP.[^aguena-2021]
- [bellagamba-2018](../sources/bellagamba-2018.md) — Lists Pan-STARRS among the wide-field photometric surveys motivating the AMICO Optimal Filtering cluster finder.[^bellagamba-2018]
- [castignani-2016](../sources/castignani-2016.md) — Mentions Pan-STARRS as a present wide-field photometric survey for potential application of its Bayesian cluster-membership probability method.[^castignani-2016]
- [andreon-2015](../sources/andreon-2015.md) — Cites Pan-STARRS in the introduction as an optical survey motivating parsimonious richness mass proxies.[^andreon-2015]
- [rozo-2014](../sources/rozo-2014.md) — Mentions Pan-STARRS in the introduction as an ongoing photometric survey.[^rozo-2014]
- [rykoff-2014](../sources/rykoff-2014.md) — Cites Pan-STARRS as an ongoing/upcoming photometric survey in the introduction to redMaPPer.[^rykoff-2014]
- [laureijs-2011](../sources/laureijs-2011.md) — Identifies Pan-STARRS as a ground-based optical survey capable of providing complementary visible-band photometry for Euclid weak-lensing photometric redshifts ($\sigma_z/(1+z) < 0.05$).[^laureijs-2011]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^andreon-2015]: Making the observational parsimonious richness a working mass proxy. S. Andreon. 2015.
[^bellagamba-2018]: AMICO: optimized detection of galaxy clusters in photometric surveys. Bellagamba, Fabio. 2018.
[^castignani-2016]: A new method to assign galaxy cluster membership using photometric redshifts. Castignani, G. 2016.
[^laureijs-2011]: Euclid Definition Study Report. Laureijs, R. 2011.
[^rozo-2014]: redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog. Rozo, E. 2014.
[^rykoff-2014]: redMaPPer. I. Algorithm and SDSS DR8 Catalog. Rykoff, E. S. 2014.
