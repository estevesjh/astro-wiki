---
type: Entity
title: "REXCESS"
description: "The Representative XMM-Newton Cluster Structure Survey, an X-ray luminosity-selected sample of 33 local (z < 0.2) galaxy clusters designed to probe intracluster medium structure and scaling relations without morphological bias."
tags: ["survey", "x-ray-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:57Z }
sources:
  - id: "holland-2015"
    resource: "../sources/holland-2015.md"
    title: "Optical and X-ray profiles in the REXCESS sample of galaxy clusters*"
    author: "human:holland-john-g"
    last_modified: 2015-01-01T00:00:00Z
  - id: "lovisari-2017"
    resource: "../sources/lovisari-2017.md"
    title: "X-Ray Morphological Analysis of the Planck ESZ Clusters"
    author: "human:lovisari-lorenzo"
    last_modified: 2017-01-01T00:00:00Z
  - id: "maughan-2012"
    resource: "../sources/maughan-2012.md"
    title: "Self-similar scaling and evolution in the galaxy cluster X-ray luminosity-temperature relation"
    author: "human:maughan-b-j"
    last_modified: 2012-01-01T00:00:00Z
  - id: "pratt-2009"
    resource: "../sources/pratt-2009.md"
    title: "Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS)"
    author: "human:pratt-g-w"
    last_modified: 2009-01-01T00:00:00Z
  - id: "rossetti-2016"
    resource: "../sources/rossetti-2016.md"
    title: "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset"
    author: "human:rossetti-m"
    last_modified: 2016-01-01T00:00:00Z
---

# REXCESS

## Overview

The Representative [XMM-Newton](../entities/xmm-newton.md) Cluster Structure Survey (REXCESS) is a sample of 33 nearby ($z < 0.2$) galaxy clusters drawn from the **REFLEX** (`entities/reflex`, candidate) catalog and observed uniformly with [XMM-Newton](../entities/xmm-newton.md).[^pratt-2009] Selected solely by X-ray luminosity to sample the local cluster luminosity function without morphological bias, REXCESS spans redshifts $0.055 \le z \le 0.183$ and masses $M_{200} = 1.36 \times 10^{14}$ to $10.8 \times 10^{14}\,M_\odot$, with cluster temperatures between $2$ and $9\ \mathrm{keV}$ in the 31-cluster main scaling-relation sample (which excludes two complex-morphology systems, RXC J0956.4-1004 and J2157.4-0747).[^pratt-2009][^holland-2015]

REXCESS serves as a local reference dataset for X-ray luminosity scaling relations, intracluster medium (ICM) radial density profiles, galaxy population gradients, and dynamical-state distributions.[^pratt-2009][^holland-2015][^rossetti-2016] Because its selection avoids explicit preference for relaxed morphologies, it is widely used both to characterize non-gravitational feedback at intermediate and low cluster masses and as an X-ray-selected benchmark against Sunyaev-Zel'dovich (SZ) cluster samples from [Planck](../entities/planck.md).[^maughan-2012][^rossetti-2016][^lovisari-2017]

## Key Facts

- **Subtype:** survey[^pratt-2009]
- **Domain:** X-ray galaxy clusters and intracluster medium astrophysics[^pratt-2009]
- **Key Specifications:** 33 local ($z < 0.2$; full redshift span $0.055 \le z \le 0.183$) X-ray luminosity-selected clusters drawn from **REFLEX** (`entities/reflex`, candidate) and observed with [XMM-Newton](../entities/xmm-newton.md), covering $M_{200} = 1.36 \times 10^{14}\text{--}10.8 \times 10^{14}\,M_\odot$ and temperatures $2\text{--}9\ \mathrm{keV}$ (in the 31-cluster scaling-relation subset, using $R_{500}$ estimated iteratively via the $M_{500}$--$Y_X$ proxy).[^pratt-2009][^holland-2015]

## Relevance

REXCESS established that local bolometric ($[0.01\text{--}100]\ \mathrm{keV}$) $L$--$T$, $L$--$Y_X$, and $L$--$M$ scaling relations have slopes steeper than self-similar gravitational collapse expectations at $>99\%$ confidence, driven predominantly by a systematic increase in gas mass fraction $f_{\rm gas,500}$ with total mass rather than large-scale structural variations outside $0.15\,R_{500}$ (where the radially averaged structure factor shows only $\sim 15\%$ scatter).[^pratt-2009] Cool-core systems populate the high-luminosity envelope and disturbed clusters the low-luminosity envelope, such that excising the central $0.15\,R_{500}$ or including central electron density $n_{e,0}$ as a third parameter halves the natural logarithmic scatter and yields Gaussian residuals suitable for mass-proxy calibration in [Planck](../entities/planck.md) and [eROSITA](../entities/erosita.md).[^pratt-2009] Comparing higher-mass [Chandra](../entities/chandra.md) clusters against the lower-mass REXCESS sample further shows that self-similarity breaks below $\sim 3.5\ \mathrm{keV}$ even for relaxed clusters, supporting central AGN [Baryonic Feedback](../concepts/baryonic-feedback.md) as a baseline entropy floor.[^maughan-2012]

Combined with optical $B$, $V$, and $R$ Wide Field Imager (WFI) observations on the 2.2m MPG/ESO telescope for a 14-cluster subset ($0.0564 \le z \le 0.1644$, $R_{500} = 688.4\text{--}1283.2\,\mathrm{kpc}$, $M_{500} = 1.04 \times 10^{14}\text{--}8.23 \times 10^{14}\,M_\odot$), REXCESS demonstrates that bright red-sequence galaxies outside $0.15\,R_{500}$ trace **NFW Profile** (`concepts/nfw-profile`, candidate) dark matter distributions ($\beta_{\mathrm{gal}} = 2.78 \pm 0.16$) whereas bright blue galaxies are shallower ($\beta_{\mathrm{gal}} = 1.79 \pm 0.26$) and ICM electron density has mean outer slope $\beta_{\mathrm{el}} = 2.936 \pm 0.026$.[^holland-2015] Suppression of blue galaxies in cool-core centers points to **Ram-Pressure Stripping** (`concepts/ram-pressure-stripping`, candidate) and tidal harassment, while the $R$-band mass-to-light ratio within $R_{200}$ has normalization $3.0(4) \times 10^2\,h\,M_\odot\,L_\odot^{-1}$ at $10^{15}\,M_\odot$ and slope $0.16 \pm 0.14$.[^holland-2015] In [Cluster Cosmology](../concepts/cluster-cosmology.md) selection studies, REXCESS—alongside **HIFLUGCS** (`entities/hiflugcs`, candidate) and **MACS** (`entities/macs`, candidate)—exhibits a $\simeq 74\%$ relaxed fraction (based on $D_{X-\mathrm{BCG}} < 0.02\,R_{500}$) compared to $52 \pm 4\%$ in [Planck](../entities/planck.md) SZ-selected clusters ($>3\sigma$ difference), confirming that X-ray flux/luminosity selection favors cool-core systems relative to SZ selection.[^rossetti-2016][^lovisari-2017]

## Related

- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing the imaging and spectral data for REXCESS.[^pratt-2009]
- **REFLEX** (`entities/reflex`, candidate) — parent X-ray catalog from which the 33 REXCESS clusters were drawn.[^pratt-2009]
- [Planck](../entities/planck.md) — SZ-selected cluster samples compared against REXCESS to quantify cool-core and dynamical-state selection biases.[^rossetti-2016][^lovisari-2017]
- [eROSITA](../entities/erosita.md) — all-sky X-ray survey motivated by core-excised luminosity mass-proxy calibrations from REXCESS.[^pratt-2009]
- [Chandra](../entities/chandra.md) — observatory used for higher-mass cluster samples compared against REXCESS to identify the $\sim 3.5\ \mathrm{keV}$ break in self-similarity.[^maughan-2012]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — X-ray flux-limited catalog sharing the $\simeq 74\%$ relaxed fraction found in REXCESS.[^rossetti-2016]
- **MACS** (`entities/macs`, candidate) — X-ray-selected cluster catalog compared alongside REXCESS against Planck SZ dynamical-state fractions.[^rossetti-2016]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — central AGN entropy-floor mechanism supported by the break in self-similarity at REXCESS mass scales.[^maughan-2012]
- **NFW Profile** (`concepts/nfw-profile`, candidate) — dark matter density profile traced outside $0.15\,R_{500}$ by bright red-sequence galaxies in REXCESS.[^holland-2015]
- **Ram-Pressure Stripping** (`concepts/ram-pressure-stripping`, candidate) — environmental mechanism inferred from blue-galaxy suppression in REXCESS cool-core centers.[^holland-2015]

## Source History

- [lovisari-2017](../sources/lovisari-2017.md) — compared X-ray morphological parameters of 150 Planck ESZ clusters against REXCESS, confirming that SZ-selected clusters tend to be more disturbed than X-ray-selected samples.[^lovisari-2017]
- [rossetti-2016](../sources/rossetti-2016.md) — contrasted the $52 \pm 4\%$ relaxed fraction in Planck SZ clusters against the $\simeq 74\%$ relaxed fraction in X-ray-selected catalogs including REXCESS.[^rossetti-2016]
- [holland-2015](../sources/holland-2015.md) — combined optical $B$, $V$, and $R$ WFI imaging with [XMM-Newton](../entities/xmm-newton.md) ICM profiles for 14 REXCESS clusters to measure galaxy-to-dark-matter profile slopes, core blue-galaxy suppression, and the $R$-band mass-to-light ratio.[^holland-2015]
- [maughan-2012](../sources/maughan-2012.md) — compared 114 [Chandra](../entities/chandra.md) clusters with the lower-mass REXCESS sample, finding that self-similarity breaks below $\sim 3.5\ \mathrm{keV}$ even for relaxed systems.[^maughan-2012]
- [pratt-2009](../sources/pratt-2009.md) — analyzed bolometric X-ray luminosity scaling relations, $f_{\rm gas,500}$ mass dependence, and core-exclusion/$n_{e,0}$ scatter reduction in 31 REXCESS clusters.[^pratt-2009]

[^holland-2015]: Optical and X-ray profiles in the REXCESS sample of galaxy clusters*. human:holland-john-g. 2015.
[^lovisari-2017]: X-Ray Morphological Analysis of the Planck ESZ Clusters. human:lovisari-lorenzo. 2017.
[^maughan-2012]: Self-similar scaling and evolution in the galaxy cluster X-ray luminosity-temperature relation. human:maughan-b-j. 2012.
[^pratt-2009]: Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS). human:pratt-g-w. 2009.
[^rossetti-2016]: Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset. human:rossetti-m. 2016.
