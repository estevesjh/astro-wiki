---
type: Entity
title: "CosmoLike"
description: "Software framework for multi-probe cosmological likelihood analyses and analytical non-Gaussian covariance calculations in photometric galaxy surveys."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:22:45Z }
sources:
  - id: "fang-2020a"
    resource: "../sources/fang-2020a.md"
    title: "Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing"
    author: "human:fang-xiao"
    last_modified: 2020-01-01T00:00:00Z
  - id: "fang-2020b"
    resource: "../sources/fang-2020b.md"
    title: "2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing"
    author: "human:fang-xiao"
    last_modified: 2020-01-01T00:00:00Z
  - id: "krause-2017"
    resource: "../sources/krause-2017.md"
    title: "cosmolike - cosmological likelihood analyses for photometric galaxy surveys"
    author: "human:krause-elisabeth"
    last_modified: 2017-01-01T00:00:00Z
  - id: "to-2025"
    resource: "../sources/to-2025.md"
    title: "Dark energy survey: Modeling strategy for multiprobe cluster cosmology and validation for the full six-year dataset"
    author: "human:to-chun-hao"
    last_modified: 2025-01-01T00:00:00Z
  - id: "troxel-2018"
    resource: "../sources/troxel-2018.md"
    title: "Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear"
    author: "human:troxel-m-a"
    last_modified: 2018-01-01T00:00:00Z
---

# CosmoLike

## Overview
**CosmoLike** is a cosmological likelihood and covariance software framework designed for joint multi-probe analyses of photometric galaxy surveys such as the [Dark Energy Survey (DES)](../entities/des.md) and the [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)[^krause-2017][^to-2025]. Originally introduced to model [Cosmic Shear](../concepts/cosmic-shear.md), galaxy–galaxy lensing, galaxy clustering, photometric [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md), galaxy cluster number counts, and cluster weak lensing simultaneously, the framework computes analytical non-Gaussian covariances that capture connected higher-order moments of the density field and all cross-correlations within and across probes[^krause-2017].

Since its initial release, CosmoLike has served as an independent inference pipeline in [DES Year 1](../entities/des-y1.md) cosmology analyses[^troxel-2018] and has been expanded with fast FFTLog-based algorithms for non-Limber angular power spectra (`FFTLog-and-Beyond`)[^fang-2020a] and real-space bin-averaged covariance matrices (`2D-FFTLog` / `CosmoCov`)[^fang-2020b]. For the full six-year [DES Year 6](../entities/des-y6.md) dataset, its multiprobe cluster cosmology implementation separates the general curved-sky projected-field formalism from specific empirical parameterization choices such as `HMcode2020` and point-mass / $\mathbf{Y}$-matrix transformations[^to-2025].

## Key Facts
- **Subtype:** code[^krause-2017]
- **Domain:** Multi-probe cosmology, weak lensing, and [Cluster Cosmology](../concepts/cluster-cosmology.md)[^krause-2017][^to-2025]
- **Modeled Probes:** [Cosmic Shear](../concepts/cosmic-shear.md), galaxy–galaxy lensing, galaxy clustering, cluster clustering, cluster–galaxy cross-correlations, cluster lensing, galaxy cluster number counts, and photometric [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md)[^krause-2017][^to-2025]
- **Key Specifications:** Analytical non-Gaussian [Covariance Estimation](../concepts/covariance-estimation.md) across probes[^krause-2017]; integrated Python/C `FFTLog-and-Beyond` non-Limber angular power spectrum evaluation including [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) and Doppler terms[^fang-2020a]; integrated `2D-FFTLog` / `CosmoCov` real-space $3\times 2$pt covariance computation in $\mathcal{O}(N^2 \log N)$ operations (and $\mathcal{O}(N \log N)$ for Gaussian terms)[^fang-2020b]; and curved-sky projected-field multiprobe modeling for [DES Year 6](../entities/des-y6.md) (`CL+3x2pt`, `CL+GC`, `CL+3x2pt+BAO+SN`)[^to-2025]

## Relevance
CosmoLike underpins both forecasting and survey likelihood validation across Stage III and Stage IV photometric weak-lensing and cluster experiments[^krause-2017][^to-2025]. In an LSST-like baseline configuration ($\Omega_{\mathrm{s}} = 18,000\text{ deg}^2$) jointly varying cosmological parameters alongside up to 54 systematic and nuisance parameters, CosmoLike demonstrated that incorporating small-scale clustering and galaxy–galaxy lensing via [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) modeling or adding cluster weak lensing substantially improves dark energy constraints when higher source densities are systematics-limited[^krause-2017]. In [DES Year 1](../entities/des-y1.md), CosmoLike provided an independent cross-check of the [CosmoSIS](../entities/cosmosis.md) parameter inference pipeline for cosmic shear over 26 million galaxies and $1321\ \mathrm{deg}^2$[^troxel-2018].

Subsequent algorithmic upgrades integrated into CosmoLike directly address accuracy and runtime bottlenecks for precision $2\times 2$pt and $3\times 2$pt surveys[^fang-2020a][^fang-2020b]. Incorporating `FFTLog-and-Beyond` avoids $\sim 1\sigma$ shifts in $\Omega_{\mathrm{m}}$ and $\sigma_8$ caused by the Limber approximation in simulated LSST Y1 and DES Y6 $3\times 2$pt analyses[^fang-2020a], while integrating `2D-FFTLog` via `CosmoCov` yields numerically stable flat-sky $3\times 2$pt covariances up to $900\ \mathrm{arcmin}$ separation for [DES Year 3](../entities/des-y3.md)-like and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) Y1-like surveys[^fang-2020b]. In [DES Year 6](../entities/des-y6.md), CosmoLike's updated multiprobe cluster cosmology pipeline passes simulated likelihood misspecification tests within $0.3\sigma$ on $S_8$ and $\Omega_m$ and recovers input cosmologies within $1\sigma$ on end-to-end [Cardinal](../entities/cardinal.md) mock catalogs[^to-2025].

## Related
- [CosmoSIS](../entities/cosmosis.md) — independent parameter inference pipeline cross-checked against CosmoLike in [DES Year 1](../entities/des-y1.md) cosmic shear[^troxel-2018]
- [Dark Energy Survey (DES)](../entities/des.md) — survey whose Y1, Y3-like, and Y6 cosmic shear, $3\times 2$pt, and `CL+3x2pt` analyses use or benchmark CosmoLike[^troxel-2018][^fang-2020b][^to-2025]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV photometric survey targeted by CosmoLike multi-probe forecasts, non-Limber modeling, and `2D-FFTLog` covariances[^krause-2017][^fang-2020a][^fang-2020b]
- [Cardinal](../entities/cardinal.md) — mock catalog suite used for end-to-end validation of the [DES Year 6](../entities/des-y6.md) CosmoLike cluster cosmology pipeline[^to-2025]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — joint abundance and multi-probe weak-lensing modeling implemented in CosmoLike[^krause-2017][^to-2025]
- [Covariance Estimation](../concepts/covariance-estimation.md) — analytical non-Gaussian and `2D-FFTLog` real-space covariance methods implemented in CosmoLike[^krause-2017][^fang-2020b]
- [Cosmic Shear](../concepts/cosmic-shear.md) — core weak-lensing two-point observable modeled and cross-checked with CosmoLike[^krause-2017][^troxel-2018][^fang-2020b][^to-2025]

## Source History
- [to-2025](../sources/to-2025.md) — updates and validates CosmoLike's multiprobe cluster cosmology (`CL+3x2pt`) modeling and covariance pipeline for [DES Year 6](../entities/des-y6.md) using simulated likelihoods and [Cardinal](../entities/cardinal.md) mocks[^to-2025]
- [fang-2020b](../sources/fang-2020b.md) — integrates the `2D-FFTLog` algorithm and updated `CosmoCov` real-space $3\times 2$pt covariance code into CosmoLike[^fang-2020b]
- [fang-2020a](../sources/fang-2020a.md) — integrates Python and C `FFTLog-and-Beyond` non-Limber angular power spectrum routines into CosmoLike[^fang-2020a]
- [troxel-2018](../sources/troxel-2018.md) — uses CosmoLike alongside [CosmoSIS](../entities/cosmosis.md) as an independent parameter inference pipeline for [DES Year 1](../entities/des-y1.md) cosmic shear[^troxel-2018]
- [krause-2017](../sources/krause-2017.md) — introduces the CosmoLike framework for joint non-Gaussian multi-probe likelihood analyses of photometric galaxy surveys[^krause-2017]

[^fang-2020a]: Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing. human:fang-xiao. 2020.
[^fang-2020b]: 2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing. human:fang-xiao. 2020.
[^krause-2017]: cosmolike - cosmological likelihood analyses for photometric galaxy surveys. human:krause-elisabeth. 2017.
[^to-2025]: Dark energy survey: Modeling strategy for multiprobe cluster cosmology and validation for the full six-year dataset. human:to-chun-hao. 2025.
[^troxel-2018]: Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear. human:troxel-m-a. 2018.
