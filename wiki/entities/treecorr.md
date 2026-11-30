---
type: Entity
title: "TreeCorr"
description: "Fast ball-tree software package used across weak lensing, galaxy clustering, and cluster cosmology surveys to measure two-point angular correlation functions and construct jackknife sky patches."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:25Z }
sources:
  - id: "abbott-2025"
    resource: "../sources/abbott-2025.md"
    title: "Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering"
    author: "human:abbott-t-m-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "giblin-2021"
    resource: "../sources/giblin-2021.md"
    title: "KiDS-1000 catalogue: Weak gravitational lensing shear measurements"
    author: "human:giblin-benjamin"
    last_modified: 2021-01-01T00:00:00Z
  - id: "heymans-2021"
    resource: "../sources/heymans-2021.md"
    title: "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints"
    author: "human:heymans-catherine"
    last_modified: 2021-01-01T00:00:00Z
  - id: "huang-2021"
    resource: "../sources/huang-2021.md"
    title: "Dark energy survey year 1 results: Constraining baryonic physics in the Universe"
    author: "human:huang-hung-jin"
    last_modified: 2021-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
  - id: "li-2022"
    resource: "../sources/li-2022.md"
    title: "The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey"
    author: "human:li-xiangchong"
    last_modified: 2022-01-01T00:00:00Z
  - id: "pandey-2022b"
    resource: "../sources/pandey-2022b.md"
    title: "Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample"
    author: "human:pandey-s"
    last_modified: 2022-01-01T00:00:00Z
  - id: "semenaite-2026"
    resource: "../sources/semenaite-2026.md"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "wu-2019"
    resource: "../sources/wu-2019.md"
    title: "Covariance matrices for galaxy cluster weak lensing: from virial regime to uncorrelated large-scale structure"
    author: "human:wu-hao-yi"
    last_modified: 2019-01-01T00:00:00Z
---

# TreeCorr

## Overview
TreeCorr is a fast ball-tree correlation function software package widely used in Stage-III weak gravitational lensing and large-scale structure analyses to compute two-point angular correlation statistics from galaxy catalogs and simulation maps.[^li-2022][^pandey-2022b] Across observational pipelines, it measures cosmic shear two-point correlation functions ($\xi_\pm(\theta)$), galaxy-galaxy and cluster tangential shear profiles ($\gamma_{\mathrm{t}}(\theta)$ / $\gamma_c$), angular galaxy and cluster clustering ($w(\theta)$, $w_{cc}$, $w_{cg}$, $w_{gg}$), and star-galaxy cross-correlation null tests.[^abbott-2025][^huang-2021][^li-2022][^semenaite-2026]

Beyond direct two-point catalog measurements, TreeCorr is used to cross-correlate dark matter halos and random points with simulated weak-lensing shear map pixels on the sky and to perform K-means sky patching for jackknife covariance estimation in mock catalog validation.[^to-2024a][^wu-2019]

## Key Facts
- **Subtype:** code[^li-2022]
- **Domain:** weak-lensing, galaxy-clustering, cluster-cosmology[^abbott-2025][^heymans-2021][^li-2022]
- **Key Specifications:** Ball-tree correlation function code capable of computing shear-shear ($\xi_\pm$), position-shear tangential shear ($\gamma_{\mathrm{t}}$), position-position angular clustering, star-galaxy systematic cross-correlations ($\xi_{\rm sys}$ and $\rho_2$), halo-pixel shear cross-correlations on $\mathrm{HEALPix}$ maps, and K-means sky patching for jackknife covariances.[^huang-2021][^li-2022][^to-2024a][^wu-2019]

## Relevance
TreeCorr serves as a core two-point measurement engine across all three Stage-III weak lensing collaborations—the [Dark Energy Survey (DES)](../entities/des.md), [KiDS](../entities/kids.md), and [HSC](../entities/hsc.md)—as well as joint cross-survey analyses with [DESI](../entities/desi.md).[^heymans-2021][^huang-2021][^li-2022][^semenaite-2026] In [DES Year 1](../entities/des-y1.md), it binned $\xi_\pm$, $\gamma_{\mathrm{t}}$, and clustering over $2.5' < \theta < 250'$ to extend cosmic shear constraints down to small scales sensitive to baryonic feedback.[^huang-2021] In [DES Year 3](../entities/des-y3.md), it measured $2\times2\mathrm{pt}$ correlations ($w(\theta)$ and $\gamma_{\mathrm{t}}$) for [redMaGiC](../entities/redmagic.md) lenses[^pandey-2022b] and the four two-point angular correlation functions ($\gamma_c$, $w_{cc}$, $w_{cg}$, $w_{gg}$) in the $16,491$-cluster [redMaPPer](../entities/redmapper.md) cosmology likelihood.[^abbott-2025]

In [KiDS](../entities/kids.md) (KiDS-1000) and [HSC-Y3](../entities/hsc-y3.md), TreeCorr underpins both cosmological shear measurements—including correlation-function-derived band powers over $\ell \in [100, 1500]$ and joint [DESI](../entities/desi.md)-DR1 $\gamma_t(\theta)$ measurements in 15 logarithmic bins over $0.3 < \theta < 300\,\mathrm{arcmin}$—and shear-catalog null tests for PSF residuals and star-galaxy leakage.[^giblin-2021][^heymans-2021][^joachimi-2021][^li-2022][^semenaite-2026] In simulation and covariance studies, TreeCorr cross-correlated [Rockstar](../entities/rockstar.md) halos and random points against $\mathrm{HEALPix}$ ($N_{\rm side}=4096$) shear maps in the **Takahashi Ray-Tracing Simulations** (`entities/takahashi-2017`, candidate)[^wu-2019] and provided K-means sky patching for jackknife covariance estimation in the [Cardinal](../entities/cardinal.md) mock catalogs.[^to-2024a]

## Related
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter inference framework paired with TreeCorr data vectors in KiDS-1000 and DES analyses[^heymans-2021][^pandey-2022b]
- **CosmoLike** (`entities/cosmolike`, candidate) — Analytical covariance and likelihood modeling code paired with TreeCorr measurements in DES Y1 and DES Y3 analyses[^huang-2021][^pandey-2022b]
- **pycorr** (`entities/pycorr`, candidate) & **Corrfunc** (`entities/corrfunc`, candidate) — Spectroscopic pair-counting tools used alongside TreeCorr for DESI-DR1 clustering multipoles in joint shear$\times$RSD fits[^semenaite-2026]
- [DES Year 3](../entities/des-y3.md) — Survey dataset whose $2\times2\mathrm{pt}$, cluster cosmology, and DESI cross-correlation measurements use TreeCorr[^abbott-2025][^pandey-2022b][^semenaite-2026]
- [KiDS](../entities/kids.md) — Survey (KiDS-1000) using TreeCorr for null tests and $3\times2\mathrm{pt}$ weak lensing two-point measurements[^giblin-2021][^heymans-2021][^joachimi-2021]
- [HSC-Y3](../entities/hsc-y3.md) — Survey shear catalog validated with TreeCorr two-point shear and star-galaxy correlations and cross-correlated with DESI-DR1[^li-2022][^semenaite-2026]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary two-point shear observable ($\xi_\pm(\theta)$) computed with TreeCorr[^huang-2021][^li-2022]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Cluster and galaxy-galaxy tangential shear observable ($\gamma_{\mathrm{t}}$) measured and validated with TreeCorr[^abbott-2025][^semenaite-2026][^wu-2019]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Systematics tested via TreeCorr star-galaxy and PSF residual correlation functions ($\rho_2$, $\xi_{\rm sys}$)[^giblin-2021][^li-2022]
- **Covariance Estimation** (`concepts/covariance-estimation`, candidate) — Jackknife K-means patching and simulation cross-checks implemented using TreeCorr[^to-2024a][^wu-2019]

## Source History
- [semenaite-2026](../sources/semenaite-2026.md) — Uses TreeCorr to measure $\gamma_t(\theta)$ in 15 logarithmic bins over $0.3 < \theta < 300\,\mathrm{arcmin}$ for [DES-Y3](../entities/des-y3.md), [KiDS](../entities/kids.md), and [HSC-Y3](../entities/hsc-y3.md) sources around [DESI](../entities/desi.md)-DR1 BGS and LRG lenses.[^semenaite-2026]
- [abbott-2025](../sources/abbott-2025.md) — Uses TreeCorr to measure the two-point angular correlation functions ($\gamma_c$, $w_{cc}$, $w_{cg}$, $w_{gg}$) across [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters, `MagLim` lenses, and [METACALIBRATION](../entities/metacalibration.md) sources.[^abbott-2025]
- [to-2024a](../sources/to-2024a.md) — Uses TreeCorr for K-means sky patching and jackknife covariance estimation in validating the [Cardinal](../entities/cardinal.md) mock galaxy catalogs.[^to-2024a]
- [li-2022](../sources/li-2022.md) — Uses TreeCorr as a fast ball-tree code to compute two-point shear and star-galaxy correlation functions ($\rho_2$, $\xi_{\rm sys}$) for the [HSC-Y3](../entities/hsc-y3.md) S19A shear catalog null tests.[^li-2022]
- [pandey-2022b](../sources/pandey-2022b.md) — Uses TreeCorr to measure angular galaxy clustering $w(\theta)$ and tangential shear $\gamma_{\rm t}$ for the [DES Year 3](../entities/des-y3.md) [redMaGiC](../entities/redmagic.md) $2\times2\mathrm{pt}$ analysis.[^pandey-2022b]
- [giblin-2021](../sources/giblin-2021.md) — Uses TreeCorr in the KiDS-1000 shear-catalogue null-test analyses, including PSF, E/B-mode, and [BOSS](../entities/boss.md) shear-ratio consistency tests.[^giblin-2021]
- [heymans-2021](../sources/heymans-2021.md) — Identifies TreeCorr alongside [CosmoSIS](../entities/cosmosis.md) as a core two-point correlation software package for the KiDS-1000 + [BOSS](../entities/boss.md) + **2dFLenS** (`entities/2dflens`, candidate) $3\times2\mathrm{pt}$ cosmological analysis.[^heymans-2021]
- [huang-2021](../sources/huang-2021.md) — Uses TreeCorr to bin $\xi_\pm$, $\gamma_{\mathrm{t}}$, and galaxy clustering over $2.5' < \theta < 250'$ in [DES Year 1](../entities/des-y1.md) baryonic-feedback constraints.[^huang-2021]
- [joachimi-2021](../sources/joachimi-2021.md) — Acknowledges TreeCorr as the weak-lensing two-point correlation measurement code underlying the KiDS-1000 band-power methodology.[^joachimi-2021]
- [wu-2019](../sources/wu-2019.md) — Uses TreeCorr to cross-correlate [Rockstar](../entities/rockstar.md) halos and random points with $\mathrm{HEALPix}$ shear map pixels in the **Takahashi Ray-Tracing Simulations** (`entities/takahashi-2017`, candidate) for cluster lensing covariance validation.[^wu-2019]

[^abbott-2025]: Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering. human:abbott-t-m-c. 2025.
[^giblin-2021]: KiDS-1000 catalogue: Weak gravitational lensing shear measurements. human:giblin-benjamin. 2021.
[^heymans-2021]: KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints. human:heymans-catherine. 2021.
[^huang-2021]: Dark energy survey year 1 results: Constraining baryonic physics in the Universe. human:huang-hung-jin. 2021.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
[^li-2022]: The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey. human:li-xiangchong. 2022.
[^pandey-2022b]: Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample. human:pandey-s. 2022.
[^semenaite-2026]: Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space. human:semenaite-a. 2026.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. human:to-chun-hao. 2024.
[^wu-2019]: Covariance matrices for galaxy cluster weak lensing: from virial regime to uncorrelated large-scale structure. human:wu-hao-yi. 2019.
