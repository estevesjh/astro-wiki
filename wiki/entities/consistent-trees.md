---
type: Entity
title: "Consistent Trees"
description: "Merger-tree code paired with Rockstar halo catalogs to construct halo evolutionary histories and host–subhalo relations in cosmological N-body simulations."
tags: ["code", "simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:22:43Z }
sources:
  - id: "diemer-2020b"
    resource: "../sources/diemer-2020b.md"
    title: "The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations"
    author: "human:diemer-benedikt"
    last_modified: 2020-01-01T00:00:00Z
  - id: "diemer-2021"
    resource: "../sources/diemer-2021.md"
    title: "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary"
    author: "human:diemer-benedikt"
    last_modified: 2021-01-01T00:00:00Z
  - id: "diemer-2024"
    resource: "../sources/diemer-2024.md"
    title: "Haunted haloes: tracking the ghosts of subhaloes lost by halo finders"
    author: "human:diemer-benedikt"
    last_modified: 2024-01-01T00:00:00Z
---

# Consistent Trees

## Overview

Consistent Trees is a merger-tree code used alongside the phase-space friends-of-friends halo finder [Rockstar](../entities/rockstar.md) to trace dark matter halos and subhalos across cosmological $N$-body simulation snapshots.[^diemer-2020b][^diemer-2024] Across the **Erebos** (`entities/erebos`, candidate) simulation suite, Consistent Trees merger trees and [Rockstar](../entities/rockstar.md) catalogs serve as the foundational input combined with particle-tracking measurements from **SPARTA** (`entities/sparta`, candidate) via the **MORIA** (`entities/moria`, candidate) extension.[^diemer-2020b][^diemer-2021]

Because standard halo catalogs and merger trees typically provide a single boundary definition and one set of host–subhalo relations, **MORIA** (`entities/moria`, candidate) merges [Rockstar](../entities/rockstar.md) catalogs and Consistent Trees merger trees with dynamical **SPARTA** (`entities/sparta`, candidate) quantities into public catalogs and compressed two-dimensional HDF5 merger trees.[^diemer-2020b] In subhalo-tracking studies, [Rockstar](../entities/rockstar.md) and Consistent Trees also serve as the benchmark against which particle-tracking recovery of lost "ghost" subhaloes is evaluated.[^diemer-2024]

## Key Facts

- **Subtype:** code[^diemer-2020b]
- **Domain:** Cosmological $N$-body simulations, halo catalogs, and merger trees[^diemer-2020b][^diemer-2024]
- **Key Specifications:** Paired with [Rockstar](../entities/rockstar.md) catalogs to supply baseline merger trees and host–subhalo relations; integrated into **MORIA** (`entities/moria`, candidate) compressed 2D HDF5 merger trees across $14$ production $1024^3$-particle simulations (plus three $256^3$ convergence test runs) of the **Erebos** (`entities/erebos`, candidate) suite.[^diemer-2020b][^diemer-2021]

## Relevance

Consistent Trees underpins large-scale comparisons between conventional spherical overdensity boundaries ($R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, $R_{\rm 200m}$) and the dynamical [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp}$), enabling systematic studies of how boundary choices alter the subhalo fraction $f_{\rm sub}$, flyby fraction $f_{\rm fb}$, and host–subhalo classifications used in [Halo Mass Function](../concepts/halo-mass-function.md), [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md), and [Assembly Bias](../concepts/assembly-bias.md) modeling.[^diemer-2020b][^diemer-2021]

Benchmarking [Rockstar](../entities/rockstar.md) and Consistent Trees in seven [WMAP](../entities/wmap.md) $\Lambda$CDM simulations of the **Erebos** (`entities/erebos`, candidate) suite demonstrates that subhaloes prematurely disappear from halo catalogs and merger trees primarily because tidal distortion makes heavily stripped structures undetectable against the host background and dense, unbound tidal streams, rather than because of low particle counts—an effect that persists across arbitrary particle numbers.[^diemer-2024] Recovering these lost subhaloes as tracked "ghosts" in **SPARTA** (`entities/sparta`, candidate) and re-integrating them into **MORIA** (`entities/moria`, candidate) catalogs and merger trees increases the subhalo mass function by roughly $40$–$50\%$ and boosts the halo auto-correlation function by up to a factor of two at megaparsec scales (and $\approx 75\%$ when selecting by stellar mass).[^diemer-2024]

## Related

- [Rockstar](../entities/rockstar.md) — phase-space friends-of-friends halo finder paired with Consistent Trees merger trees[^diemer-2020b][^diemer-2024]
- **SPARTA** (`entities/sparta`, candidate) — particle-tracking algorithm that measures dynamical splashback radii and recovers tidally lost "ghost" subhaloes benchmarked against Consistent Trees[^diemer-2020b][^diemer-2024]
- **MORIA** (`entities/moria`, candidate) — extension combining [Rockstar](../entities/rockstar.md) catalogs, Consistent Trees merger trees, and **SPARTA** (`entities/sparta`, candidate) tracking into public catalogs and 2D HDF5 merger trees[^diemer-2020b][^diemer-2024]
- **Erebos** (`entities/erebos`, candidate) — $N$-body simulation suite on which Consistent Trees, **SPARTA** (`entities/sparta`, candidate), and **MORIA** (`entities/moria`, candidate) are applied[^diemer-2020b][^diemer-2021][^diemer-2024]
- [Splashback Radius](../concepts/splashback-radius.md) — physical halo boundary compared against spherical overdensity host–subhalo relations from Consistent Trees and [Rockstar](../entities/rockstar.md)[^diemer-2020b][^diemer-2021]

## Source History

- [diemer-2024](../sources/diemer-2024.md) — Benchmarks [Rockstar](../entities/rockstar.md) and Consistent Trees to show that tidal distortion drives premature subhalo loss, and integrates **SPARTA** (`entities/sparta`, candidate) ghost subhaloes into **MORIA** (`entities/moria`, candidate) catalogs and merger trees.[^diemer-2024]
- [diemer-2021](../sources/diemer-2021.md) — Uses Consistent Trees alongside [Rockstar](../entities/rockstar.md), **SPARTA** (`entities/sparta`, candidate), and **MORIA** (`entities/moria`, candidate) catalogs on **Erebos** (`entities/erebos`, candidate) to quantify how halo boundaries alter subhalo and flyby fractions.[^diemer-2021]
- [diemer-2020b](../sources/diemer-2020b.md) — Combines Consistent Trees merger trees and [Rockstar](../entities/rockstar.md) catalogs with **SPARTA** (`entities/sparta`, candidate) particle tracking via **MORIA** (`entities/moria`, candidate) across $14$ **Erebos** (`entities/erebos`, candidate) simulations.[^diemer-2020b]

[^diemer-2020b]: The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations. human:diemer-benedikt. 2020.
[^diemer-2021]: Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary. human:diemer-benedikt. 2021.
[^diemer-2024]: Haunted haloes: tracking the ghosts of subhaloes lost by halo finders. human:diemer-benedikt. 2024.
