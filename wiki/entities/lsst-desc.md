---
type: Entity
title: "LSST Dark Energy Science Collaboration (DESC)"
description: "International dark-energy science collaboration preparing cosmological forecasts, simulation benchmarks, systematics requirements, and open-source analysis software for the Vera C. Rubin Observatory Legacy Survey of Space and Time (LSST)."
tags: ["collaboration", "cluster-cosmology", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:05Z }
sources:
  - id: "chisari-2019"
    resource: "../sources/chisari-2019.md"
    title: "Core Cosmology Library: Precision Cosmological Predictions for LSST"
    author: "human:chisari-nora-elisa"
    last_modified: 2019-01-01T00:00:00Z
  - id: "derose-2019b"
    resource: "../sources/derose-2019b.md"
    title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "fu-2024"
    resource: "../sources/fu-2024.md"
    title: "Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions"
    author: "human:fu-shenming"
    last_modified: 2024-01-01T00:00:00Z
  - id: "fu-2026"
    resource: "../sources/fu-2026.md"
    title: "Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order"
    author: "human:fu-shenming"
    last_modified: 2026-01-01T00:00:00Z
  - id: "giles-2022"
    resource: "../sources/giles-2022.md"
    title: "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations"
    author: "human:giles-p-a"
    last_modified: 2022-01-01T00:00:00Z
  - id: "grandis-2021b"
    resource: "../sources/grandis-2021b.md"
    title: "Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing"
    author: "human:grandis-sebastian"
    last_modified: 2021-01-01T00:00:00Z
  - id: "sheldon-2023"
    resource: "../sources/sheldon-2023.md"
    title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
    author: "human:sheldon-erin-s"
    last_modified: 2023-01-01T00:00:00Z
  - id: "the-2018"
    resource: "../sources/the-2018.md"
    title: "The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document"
    author: "human:the-lsst-dark-energy-science-collaboration"
    last_modified: 2018-01-01T00:00:00Z
---

# LSST Dark Energy Science Collaboration (DESC)

## Overview

The **LSST Dark Energy Science Collaboration (DESC)** is the scientific collaboration responsible for establishing dark-energy constraints, systematics requirements, simulation benchmarks, and analysis pipelines for the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^the-2018] Through its Science Requirements Document (DESC SRD v1, with v1.0.2 updated in 2021), DESC defines baseline Year 1 (Y1; $12{,}300\text{ deg}^2$) and Year 10 (Y10; $14{,}300\text{ deg}^2$) Fisher forecasts across five dark-energy probes—galaxy clusters (CL), large-scale structure (LSS), weak lensing $3\times2$pt (WL+LSS), supernovae (SN), and strong lensing (SL)—to translate a Stage IV **Dark Energy Task Force (DETF)** (`entities/detf`, candidate) Figure of Merit (FoM) target of $500$ into quantitative software and calibration tolerances.[^the-2018]

To meet these Stage IV precision goals, DESC develops and validates shared open-source infrastructure and simulated datasets. Key software products include the **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) for numerically validated cosmological theory predictions[^chisari-2019] and the **Cluster Lensing Mass Modeling (CLMM)** (`entities/clmm`, candidate) library for cluster weak-lensing analyses.[^fu-2026] DESC also supports Data Challenge 2 (DC2) simulated catalogs and the `descwl-shear-sims` image-simulation suite used to validate shear measurement algorithms such as `metadetection` on LSST Science Pipelines data products.[^sheldon-2023]

## Key Facts

- **Subtype:** collaboration[^the-2018]
- **Domain:** cluster-cosmology, weak-lensing, dark-energy[^the-2018]
- **Key Specifications:**
  - **Survey footprint and baseline cosmology:** Forecasts cover Y1 ($12{,}300\text{ deg}^2$) and Y10 ($14{,}300\text{ deg}^2$) in a 7-parameter flat $w_0w_a$CDM cosmology with fiducial $\Omega_m = 0.3156$ and $\sigma_8 = 0.831$.[^the-2018]
  - **Dark-energy constraining power:** Combining all five probes with Stage III priors achieves a Y10 DETF FoM of $505$ (target: $500$; ceiling without calibratable systematics: $711$) with $\sigma(w_0) = 0.02$ and $\sigma(w_a) = 0.14$, and a Y1 FoM of $142$ (ceiling: $156$).[^the-2018]
  - **Galaxy cluster baseline:** Combines cluster number counts $N(\lambda, z)$ and stacked 1-halo cluster–shear angular power spectra $C_\ell$ ($3382 \le \ell \le 15000$) over richness $\lambda \ge 20$ and $0.2 \le z \le 1.0$ (dropping $0.8 < z \le 1.0$ at Y1), yielding a standalone CL DETF FoM of $9$ (ceiling: $11$) at Y1 and $17$ at Y10 with Stage III priors (excluding $w_0, w_a$).[^the-2018]
  - **Systematics budget and shear requirements:** Allocates a calibratable systematics error budget of $f_{\rm sys} = 0.62$ for non-SN probes flowing down to `PZCalibrate`, `shearMeasurementPipe`, and `WLNullTest`,[^the-2018] while LSST shear recovery requires multiplicative bias $|m| < 2 \times 10^{-3}$ (achieved at $99.7\%$ confidence by `metadetection` in `descwl-shear-sims` v0.4.2 using $250 \times 250$-pixel cell coadds and DC2 stars).[^sheldon-2023]
  - **Core software packages:** Develops **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) v1.0.0 in C/Python under a BSD 3-Clause license for background, growth, matter power spectrum, halo-model, and 2-point predictions validated against independent implementations,[^chisari-2019] and **Cluster Lensing Mass Modeling (CLMM)** (`entities/clmm`, candidate) for Rubin cluster weak-lensing preparation.[^fu-2026]

## Relevance

DESC sets the benchmark requirements and builds the core theoretical and pipeline tools needed to advance **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) from Stage III surveys to LSST scale. In the DESC SRD v1 cluster forecast, the **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) is treated as a self-calibrated astrophysical systematic, whereas **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate), **Cluster Miscentering** (`concepts/miscentering`, candidate), **Halo Mass Function** (`concepts/halo-mass-function`, candidate) uncertainty, and baryonic effects were left unmodeled ("None") and deferred to future updates.[^the-2018]

Precursor Stage III analyses and simulation studies in this wiki directly address those deferred systematics and exercise DESC tooling prior to Rubin first light. Using DESC's **Cluster Lensing Mass Modeling (CLMM)** (`entities/clmm`, candidate) package on 9,076 **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters, Fu et al. (2026) measure an ensemble projected halo ellipticity of $\epsilon = 0.307^{+0.013}_{-0.014}$ ($q = 0.530^{+0.016}_{-0.015}$), demonstrating that unmodeled triaxiality induces $\sim 20\%$ individual weak-lensing mass scatter and percent-level biases in stacked analyses.[^fu-2026] Earlier central-galaxy-aligned stacking on **DES Year 1** (`entities/des-y1`, candidate) and Legacy Surveys data similarly revealed $\pm 10\text{--}20\%$ triaxiality splits extending into the large-scale structure regime with a feature near the **Splashback Radius** (`concepts/splashback-radius`, candidate).[^fu-2024]

Complementing DESC software validation—such as `metadetection` shear tests against blending and star-mask ringing on DC2-based simulations[^sheldon-2023] and **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) theory benchmarks[^chisari-2019]—Stage III empirical and simulation calibrations constrain the remaining cluster error budget: **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) validate DES Y1 weak-lensing and `redMaPPer` observables,[^derose-2019b] paired hydrodynamical/gravity-only Magneticum simulations provide $O(10{,}000)$-cluster systematic posteriors folding baryonic effects and miscentering into weak-lensing mass calibration,[^grandis-2021b] and X-ray follow-up of **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 `redMaPPer` clusters with **XMM-Newton** (`entities/xmm-newton`, candidate) quantifies intrinsic scaling-relation scatter and selection biases.[^giles-2022]

## Related

- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — Target Stage IV imaging survey whose dark-energy science requirements, theory predictions, and weak-lensing pipelines DESC develops.[^the-2018][^chisari-2019][^sheldon-2023]
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — Open-source C/Python theory prediction library developed and validated by DESC.[^chisari-2019]
- **Cluster Lensing Mass Modeling (CLMM)** (`entities/clmm`, candidate) — DESC software package applied to DES Y3 `redMaPPer` cluster ellipticity measurements in preparation for Rubin data.[^fu-2026]
- **Dark Energy Task Force (DETF)** (`entities/detf`, candidate) — Defines the Figure of Merit (FoM) metric targeted at $> 500$ for Y10 in the DESC SRD.[^the-2018]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Primary science probe whose Y1/Y10 forecasts and self-calibrated systematics are specified in the DESC SRD.[^the-2018]
- **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) — Core mass-calibration observable modeled with DESC's CLMM and shear pipelines.[^fu-2026][^sheldon-2023]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — Self-calibrated cluster systematic in DESC SRD forecasts and calibrated via simulations and multiwavelength data.[^the-2018][^grandis-2021b][^giles-2022]

## Source History

- [the-2018](../sources/the-2018.md) — Publishes the DESC Science Requirements Document (v1 / v1.0.2), quantifying five-probe Y1 and Y10 $w_0w_a$CDM Fisher forecasts, the Y10 DETF FoM target of $500$ (achieving $505$), and pipeline systematics tolerances.[^the-2018]
- [chisari-2019](../sources/chisari-2019.md) — Introduces and numerically validates version `1.0.0` of the DESC **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) for LSST cosmological observables.[^chisari-2019]
- [derose-2019b](../sources/derose-2019b.md) — Presents the 18-realization **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) suite validating DES Y1 weak-lensing, `redMaGiC`, and `redMaPPer` cluster observables.[^derose-2019b]
- [grandis-2021b](../sources/grandis-2021b.md) — Establishes a paired hydrodynamical and gravity-only simulation framework to calibrate weak-lensing cluster mass bias, scatter, and systematic posteriors for $O(10{,}000)$-cluster surveys.[^grandis-2021b]
- [giles-2022](../sources/giles-2022.md) — Analyzes 1,189 SDSS DR8 `redMaPPer` clusters in the XMM Cluster Survey footprint to measure X-ray scaling-relation scatter, selection biases, and sky isotropy.[^giles-2022]
- [sheldon-2023](../sources/sheldon-2023.md) — Implements and validates `metadetection` weak-lensing shear measurement on LSST Science Pipelines using `descwl-shear-sims` and Milky Way stars from DESC Data Challenge 2 (DC2).[^sheldon-2023]
- [fu-2024](../sources/fu-2024.md) — Detects $\pm 10\text{--}20\%$ triaxiality splits out to $40\text{ Mpc}$ in central-galaxy-aligned weak-lensing and galaxy overdensity profiles of DES and Legacy Surveys `redMaPPer` clusters.[^fu-2024]
- [fu-2026](../sources/fu-2026.md) — Applies DESC's **Cluster Lensing Mass Modeling (CLMM)** (`entities/clmm`, candidate) software to DES Y3 `redMaPPer` clusters to measure ensemble projected ellipticity $\epsilon = 0.307^{+0.013}_{-0.014}$ in preparation for Rubin/LSST.[^fu-2026]

[^chisari-2019]: Core Cosmology Library: Precision Cosmological Predictions for LSST. Chisari, Nora Elisa. 2019.
[^derose-2019b]: The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs. DeRose, Joseph. 2019.
[^fu-2024]: Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions. Fu, Shenming. 2024.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. Fu, Shenming. 2026.
[^giles-2022]: The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations. Giles, P. A. 2022.
[^grandis-2021b]: Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing. Grandis, Sebastian. 2021.
[^sheldon-2023]: Metadetection Weak Lensing for the Vera C. Rubin Observatory. Sheldon, Erin S. 2023.
[^the-2018]: The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document. The LSST Dark Energy Science Collaboration. 2018.
