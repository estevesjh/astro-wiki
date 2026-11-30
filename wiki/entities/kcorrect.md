---
type: Entity
title: "kcorrect"
description: "Public C and IDL spectral energy distribution (SED) fitting code using nonnegative matrix factorization templates for K-corrections, filter transformations, and stellar mass estimation."
tags: ["code", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:09Z }
sources:
  - id: "bamford-2009"
    resource: "../sources/bamford-2009.md"
    title: "Galaxy Zoo: the dependence of morphology and colour on environment*"
    author: "human:bamford-steven-p"
    last_modified: 2009-01-01T00:00:00Z
  - id: "behroozi-2010"
    resource: "../sources/behroozi-2010.md"
    title: "A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4"
    author: "human:behroozi-peter-s"
    last_modified: 2010-01-01T00:00:00Z
  - id: "blanton-2007"
    resource: "../sources/blanton-2007.md"
    title: "K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared"
    author: "human:blanton-michael-r"
    last_modified: 2007-01-01T00:00:00Z
  - id: "derose-2019b"
    resource: "../sources/derose-2019b.md"
    title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "kauffmann-2003"
    resource: "../sources/kauffmann-2003.md"
    title: "Stellar masses and star formation histories for 10<SUP>5</SUP> galaxies from the Sloan Digital Sky Survey"
    author: "human:kauffmann-guinevere"
    last_modified: 2003-01-01T00:00:00Z
  - id: "kravtsov-2018"
    resource: "../sources/kravtsov-2018.md"
    title: "Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos"
    author: "human:kravtsov-a-v"
    last_modified: 2018-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "pereira-2018"
    resource: "../sources/pereira-2018.md"
    title: "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82"
    author: "human:pereira-maria-e-s"
    last_modified: 2018-01-01T00:00:00Z
  - id: "yang-2007"
    resource: "../sources/yang-2007.md"
    title: "Galaxy Groups in the SDSS DR4. I. The Catalog and Basic Properties"
    author: "human:yang-xiaohu"
    last_modified: 2007-01-01T00:00:00Z
  - id: "yang-2021"
    resource: "../sources/yang-2021.md"
    title: "An Extended Halo-based Group/Cluster Finder: Application to the DESI Legacy Imaging Surveys DR8"
    author: "human:yang-xiaohu"
    last_modified: 2021-01-01T00:00:00Z
---

# kcorrect

## Overview

`kcorrect` is a public C and IDL software package (`v4_1_4` in its canonical release, alongside `NMF_SPARSE` in `idlutils`) developed by Blanton & Roweis (2007) to model galaxy spectral energy distributions (SEDs) across the ultraviolet, optical, and near-infrared at redshifts $0 < z < 1.5$[^blanton-2007]. Unlike standard principal component analysis (PCA), its underlying method uses nonnegative matrix factorization (NMF) to construct a compact set of five SED templates constrained to have nonnegative coefficients on a physical basis of stellar population synthesis and nebular emission models[^blanton-2007].

These templates enable template fitting, $K$-corrections, filter conversions, and stellar mass estimation from heterogeneous spectroscopic and broadband photometric data[^blanton-2007]. Across extragalactic surveys and cluster cosmology pipelines, versions from `v1_11` through `v4_3` have become a standard utility for computing rest-frame luminosities, multiband synthetic photometry, and baseline stellar-population parameters[^kauffmann-2003][^yang-2007][^yang-2021].

## Key Facts

- **Subtype:** code
- **Domain:** galaxy-evolution, photometry, cluster-cosmology[^blanton-2007][^palmese-2020]
- **Key Specifications:** Implements a five-template NMF SED basis trained on ultraviolet, optical, and near-infrared datasets spanning $0 < z < 1.5$ from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [GALEX](../entities/galex.md), [2MASS](../entities/2mass.md), [DEEP2](../entities/deep2.md), and **GOODS** (`entities/goods`, candidate) cross-matched via **NYU-VAGC** (`entities/nyu-vagc`, candidate); distributed in C and IDL across releases including `v1_11`, `v4_1_4`, `v4_2`, and `v4_3`[^kauffmann-2003][^blanton-2007][^pereira-2018][^yang-2021].

## Relevance

In low-redshift and wide-field galaxy surveys, `kcorrect` serves as a workhorse for converting observed magnitudes into consistent rest-frame absolute magnitudes for group finding and morphological studies[^yang-2007][^bamford-2009]. Early SDSS DR1 stellar-mass work used `v1_11` to $K$-correct Petrosian photometry to $z = 0.1$[^kauffmann-2003], while subsequent SDSS DR4 and DR6 group and **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) catalogs relied on `v4` and `v4_1_4` for rest-frame luminosities[^yang-2007][^bamford-2009], and the **DESI Legacy Imaging Surveys DR8** (`entities/desi-legacy-surveys-dr8`, candidate) halo-based group catalog applied `v4_3` for $z$-band $K$-corrections across 129.35 million galaxies[^yang-2021].

In cluster mass calibration and stellar-mass-halo-mass studies, `kcorrect` supports both individual galaxy $K$-corrections (e.g., `v4.1.4` on SDSS DR8 clusters and `v4_2` on Stripe 82 and [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters for the $\mu_{\star}$ proxy)[^kravtsov-2018][^pereira-2018][^palmese-2020] and baseline age/dust/stellar-mass modeling in abundance-matching uncertainty budgets[^behroozi-2010]. Its five-template representation is also used in forward-modeling synthetic skies: the [Buzzard](../entities/buzzard.md) mock catalogs map SDSS VAGC SEDs represented in `kcorrect` onto embedded **ADDGALS** (`entities/addgals`, candidate) galaxies to generate DES Y1 multiband photometry[^derose-2019b].

## Related

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical training dataset for `kcorrect` templates and ubiquitous survey application for DR1, DR4, DR6, and DR8 $K$-corrections[^kauffmann-2003][^blanton-2007][^yang-2007][^bamford-2009].
- [Buzzard](../entities/buzzard.md) — Uses `kcorrect` five-template SED fits to SDSS VAGC galaxies to synthesize multiband photometry for DES Y1 mocks[^derose-2019b].
- [redMaPPer](../entities/redmapper.md) — Cluster catalogs in SDSS DR8 and DES Y1 whose member galaxy $K$-corrections for $\mu_{\star}$ mass calibration use `kcorrect` `v4_2`[^pereira-2018][^palmese-2020].
- **NYU-VAGC** (`entities/nyu-vagc`, candidate) — Cross-matched SDSS/GALEX/2MASS catalog used in building and applying `kcorrect`[^blanton-2007][^yang-2007].
- **ADDGALS** (`entities/addgals`, candidate) — Empirical galaxy-embedding algorithm pairing `kcorrect` SED templates with dark matter light-cones in Buzzard[^derose-2019b].
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Observable whose systematic uncertainties depend on SED-fitting assumptions such as those in `kcorrect`[^behroozi-2010].
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Cluster mass-observable scaling studies (e.g., $\mu_{\star}$) relying on `kcorrect` rest-frame magnitudes[^pereira-2018][^palmese-2020].
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Environmental galaxy studies using `kcorrect` $k$-corrected absolute magnitudes[^bamford-2009].

## Source History

- [kauffmann-2003](../sources/kauffmann-2003.md) — Applied `kcorrect v1_11` to compute $K$-corrections to $z = 0.1$ for 122,808 SDSS DR1 galaxies[^kauffmann-2003].
- [blanton-2007](../sources/blanton-2007.md) — Introduced the NMF five-template SED method and released `kcorrect` `v4_1_4` for $K$-corrections, filter transformations, and stellar masses across $0 < z < 1.5$[^blanton-2007].
- [yang-2007](../sources/yang-2007.md) — Used `kcorrect` `v4` for galaxy $K$-corrections in the SDSS DR4 halo-based group catalog[^yang-2007].
- [bamford-2009](../sources/bamford-2009.md) — Used `kcorrect` `v4_1_4` to compute $k$-corrected absolute magnitudes for Galaxy Zoo SDSS DR6 galaxies[^bamford-2009].
- [behroozi-2010](../sources/behroozi-2010.md) — Adopted `kcorrect` as a baseline age/dust SED-fitting model in abundance-matching uncertainty quantification for $0 < z < 4$[^behroozi-2010].
- [kravtsov-2018](../sources/kravtsov-2018.md) — Used `kcorrect` `v4.1.4` for individual galaxy $K$-corrections from SDSS $u, g, r, i, z$ `model` magnitudes in nearby clusters[^kravtsov-2018].
- [pereira-2018](../sources/pereira-2018.md) — Used `kcorrect` `v4_2` to compute rest-frame $M_r$ $K$-corrections for SDSS Stripe 82 cluster $\mu_{\star}$ weak-lensing calibration[^pereira-2018].
- [derose-2019b](../sources/derose-2019b.md) — Used `kcorrect` five-template SED representations to generate multiband photometry in the Buzzard synthetic sky catalogs[^derose-2019b].
- [palmese-2020](../sources/palmese-2020.md) — Used `kcorrect` `v4.2` templates for $i$-to-rest-frame-$r$ $K$-corrections in DES Y1 redMaPPer $\mu_{\star}$ cluster mass proxy measurements[^palmese-2020].
- [yang-2021](../sources/yang-2021.md) — Applied `kcorrect` `v4_3` to compute $z$-band $K$-corrections for 129.35 million galaxies in the DESI Legacy Imaging Surveys DR8 group catalog[^yang-2021].

[^bamford-2009]: Galaxy Zoo: the dependence of morphology and colour on environment*. human:bamford-steven-p. 2009.
[^behroozi-2010]: A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4. human:behroozi-peter-s. 2010.
[^blanton-2007]: K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared. human:blanton-michael-r. 2007.
[^derose-2019b]: The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs. human:derose-joseph. 2019.
[^kauffmann-2003]: Stellar masses and star formation histories for 10<SUP>5</SUP> galaxies from the Sloan Digital Sky Survey. human:kauffmann-guinevere. 2003.
[^kravtsov-2018]: Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos. human:kravtsov-a-v. 2018.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. human:palmese-a. 2020.
[^pereira-2018]: Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82. human:pereira-maria-e-s. 2018.
[^yang-2007]: Galaxy Groups in the SDSS DR4. I. The Catalog and Basic Properties. human:yang-xiaohu. 2007.
[^yang-2021]: An Extended Halo-based Group/Cluster Finder: Application to the DESI Legacy Imaging Surveys DR8. human:yang-xiaohu. 2021.
