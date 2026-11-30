---
type: Relationship
title: "Intracluster Light Extends Brightest Cluster Galaxy Evolution"
description: "Intracluster light forms the outer, late-time accretion envelope of brightest central galaxies, extending BCG stellar-mass growth and the stellar mass–halo mass relation into the surrounding cluster halo."
tags: ["relationship", "extends"]
relation: "extends"
between: ["concepts/intracluster-light", "concepts/brightest-cluster-galaxy"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:26Z }
sources:
  - id: "golden-marx-2022"
    resource: "../sources/golden-marx-2022.md"
    title: "The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies"
    author: "human:golden-marx-jesse-b"
    last_modified: 2022-01-01T00:00:00Z
  - id: "golden-marx-2025"
    resource: "../sources/golden-marx-2025.md"
    title: "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap"
    author: "human:golden-marx-jesse-b"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sampaio-santos-2021"
    resource: "../sources/sampaio-santos-2021.md"
    title: "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?"
    author: "human:sampaio-santos-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "zhang-2026b"
    resource: "../sources/zhang-2026b.md"
    title: "A Splashback-like Feature of Central Galaxies in Galaxy Clusters"
    author: "human:zhang-yuanyuan"
    last_modified: 2026-01-01T00:00:00Z
---

# Intracluster Light Extends Brightest Cluster Galaxy Evolution

## Summary

In galaxy clusters, [Intracluster Light](../concepts/intracluster-light.md) (ICL) and [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) (BCGs, or central galaxies, CGs) form a physically continuous, hierarchically assembled stellar system rather than two cleanly separable components.[^zhang-2026b][^golden-marx-2025][^sampaio-santos-2021] Because observationally disentangling the central galaxy from the surrounding diffuse stellar envelope is ambiguous, wide-field cluster analyses frequently treat BCG+ICL as a single linked system—either partitioned by fixed radial apertures or evaluated via the combined surface brightness profile.[^golden-marx-2025][^sampaio-santos-2021]

Across low- to intermediate-redshift cluster samples ($0.03 \le z \le 0.60$), late-time ICL growth extends BCG evolution outward in radius and forward in cosmic time: it drives the observed redshift evolution of the cluster-scale stellar mass–halo mass (SMHM) relation, correlates strongly with the cluster magnitude gap $\mathrm{M14}$, and produces a splashback-like radial transition at $40$–$60\text{ kpc}$ marking the onset of the ICL accretion regime.[^zhang-2026b][^golden-marx-2025][^golden-marx-2022]

## Key Differences

Rather than acting as an independent stellar population, the ICL extends the outer envelope and late-time assembly history of the BCG through distinct physical and observational regimes:

- **Radial Regime and Transition Scale:** Combined CG+ICL surface brightness profiles $S(r)$ exhibit a prominent local minimum ("dip") in their logarithmic radial gradient $g(r)$ at $40$–$60\text{ kpc}$ from the CG center, physically marking the transition from the bound central galaxy to outer ICL stellar accretion shells.[^zhang-2026b]
- **Assembly Epoch and SMHM Evolution:** Across $0.03 \le z \le 0.60$, redshift evolution in the cluster-scale BCG stellar mass–halo mass relation is driven by late-time ICL growth and traced by the magnitude gap $\mathrm{M14}$.[^golden-marx-2022]
- **Latent Structure in Mass–Halo Scaling:** When BCG+ICL is analyzed jointly across radial apertures, $\mathrm{M14}$ acts as a latent variable in the BCG+ICL stellar mass–halo mass relation and correlates strongly with the ICL fraction.[^golden-marx-2025]
- **Matter-Tracing Scope:** When operationally combined with the central galaxy, diffuse ICL profiles can be stacked across richness bins and compared directly against cluster weak-lensing total-matter profiles and hydrodynamic diffuse stellar mass distributions.[^sampaio-santos-2021]

## Evidence

- **Radial CG-to-ICL Transition in DES Y6:** Using stacked [Dark Energy Survey (DES)](../entities/des.md) [DES Year 6](../entities/des-y6.md) imaging of over 4,000 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda \ge 20$, $0.2 \le z \le 0.5$, $\sim 80\%$ centering success rate), computing the logarithmic radial gradient $g(r)$ of the combined CG+ICL surface brightness profile $S(r)$ reveals a splashback-like dip at $40$–$60\text{ kpc}$ from the CG center.[^zhang-2026b]
- **Hydrodynamic Accretion Shells:** Comparison with [IllustrisTNG](../entities/illustristng.md) simulations (TNG50-1, TNG50-2, TNG50-3, and TNG300-1) links this $40$–$60\text{ kpc}$ dip to stellar accretion shells defining the CG-to-ICL transition, after accounting for resolution and PSF effects.[^zhang-2026b]
- **Magnitude Gap and BCG+ICL Hierarchical Growth:** In 2,800 [DES](../entities/des.md) [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.20 < z < 0.60$) with deep [DES Year 6](../entities/des-y6.md) $riz$ co-added imaging, the $r$-band magnitude gap $\mathrm{M14}$ serves as a latent variable in the aperture-partitioned BCG+ICL stellar mass–halo mass relation and correlates strongly with the ICL fraction.[^golden-marx-2025]
- **Redshift Evolution of the BCG SMHM Relation:** Combining 2,323 clusters ($\log_{10}(M_{\mathrm{halo}} / (M_\odot/h)) \ge 14.0$) over $0.03 \le z \le 0.60$ from [SDSS](../entities/sdss.md) DR12 (C4 and [redMaPPer](../entities/redmapper.md), with overlapping [BOSS](../entities/boss.md) spectroscopy at $z < 0.1$) and [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) shows that evolution in the BCG SMHM relation is driven by $\mathrm{M14}$ and late-time ICL growth, and is tested against [IllustrisTNG](../entities/illustristng.md) TNG300-1 predictions.[^golden-marx-2022]
- **Combined CG+ICL as a Cluster Matter Tracer:** Stacking $r$-band single-epoch [DES Year 3](../entities/des-y3.md) images for 528 [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($0.2 \leq z \leq 0.35$) across four richness bins enables direct comparison between combined CG+ICL diffuse light profiles, weak-lensing matter profiles, and [IllustrisTNG](../entities/illustristng.md) TNG300 diffuse stellar mass profiles.[^sampaio-santos-2021]

## Tradeoffs / Physical Mechanism

- **Physical Continuity vs. Observational Partitioning:** Because there is no sharp photometric boundary separating a BCG from the surrounding ICL, treating BCG+ICL as a linked system partitioned by fixed radial apertures or analyzing the combined surface brightness profile $S(r)$ and its gradient $g(r)$ avoids arbitrary profile-decomposition degeneracies.[^zhang-2026b][^golden-marx-2025][^sampaio-santos-2021]
- **Accretion Transition Scale:** Stellar material accreted onto central galaxies builds outer stellar shells whose radial density steepening produces the $40$–$60\text{ kpc}$ splashback-like gradient dip, physically demarcating where central-galaxy light gives way to the extended ICL envelope.[^zhang-2026b]
- **Sky-Subtraction Sensitivity:** Preserving the faint outer ICL extension around BCGs requires specialized global field-of-view background subtraction (e.g., full-FOV PCA sky subtraction or disabling internal background subtraction in [SWarp](../entities/swarp.md)) rather than standard local background estimation tools such as [Source Extractor](../entities/sextractor.md), which otherwise oversubtract diffuse outer light.[^zhang-2026b][^golden-marx-2025][^sampaio-santos-2021]

## Related

- [Intracluster Light](../concepts/intracluster-light.md) — diffuse outer stellar component extending the central galaxy envelope
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — central cluster galaxy whose hierarchical growth continues into the ICL
- [Brightest Cluster Galaxy vs. Intracluster Light](../relationships/brightest-cluster-galaxy-vs-intracluster-light.md) — direct comparison of BCG and ICL definitions, separations, and properties
- [Splashback Radius](../concepts/splashback-radius.md) — analogous dynamical caustic motivating the $40$–$60\text{ kpc}$ CG-to-ICL slope dip
- [IllustrisTNG](../entities/illustristng.md) — hydrodynamic simulations (TNG50 and TNG300) used to interpret stellar accretion shells, SMHM evolution, and diffuse stellar mass profiles

## Source History

- [zhang-2026b](../sources/zhang-2026b.md) — detected the $40$–$60\text{ kpc}$ splashback-like gradient dip in stacked DES CG+ICL profiles and linked it via IllustrisTNG to the CG-to-ICL accretion transition.
- [golden-marx-2025](../sources/golden-marx-2025.md) — treated BCG+ICL as an aperture-partitioned system in 2,800 DES clusters and showed that $\mathrm{M14}$ is a latent variable in the BCG+ICL SMHM relation correlated with the ICL fraction.
- [golden-marx-2022](../sources/golden-marx-2022.md) — measured BCG SMHM evolution over $0.03 \le z \le 0.60$ in SDSS and DES Y3, attributing the evolution to $\mathrm{M14}$ and late-time ICL growth.
- [sampaio-santos-2021](../sources/sampaio-santos-2021.md) — operationally combined ICL and the central galaxy in 528 DES Y1 clusters to test diffuse stellar light against weak-lensing matter profiles and TNG300.

[^golden-marx-2022]: The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies. human:golden-marx-jesse-b. 2022.
[^golden-marx-2025]: The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap. human:golden-marx-jesse-b. 2025.
[^sampaio-santos-2021]: Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?. human:sampaio-santos-h. 2021.
[^zhang-2026b]: A Splashback-like Feature of Central Galaxies in Galaxy Clusters. human:zhang-yuanyuan. 2026.
