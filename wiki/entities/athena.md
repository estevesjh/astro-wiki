---
type: Entity
title: "Athena"
description: "Entity slug encompassing the Athena weak-lensing tree code for two-point correlation functions, the next-generation Athena X-ray observatory, and the ATHENA machine-learning particle classifier."
tags: ["code", "weak-lensing", "x-ray-astronomy", "simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:14Z }
sources:
  - id: "hamana-2020"
    resource: "../sources/hamana-2020.md"
    title: "Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data"
    author: "human:hamana-takashi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "hildebrandt-2017"
    resource: "../sources/hildebrandt-2017.md"
    title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
    author: "human:hildebrandt-h"
    last_modified: 2017-01-01T00:00:00Z
  - id: "ruppin-2023"
    resource: "../sources/ruppin-2023.md"
    title: "Redshift Evolution of the Feedback-Cooling Equilibrium in the Core of 48 SPT Galaxy Clusters: A Joint Chandra-SPT-ATCA Analysis"
    author: "human:ruppin-f"
    last_modified: 2023-01-01T00:00:00Z
  - id: "vladimir-2025"
    resource: "../sources/vladimir-2025.md"
    title: "Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning"
    author: "human:vladimir-ze-ev"
    last_modified: 2025-01-01T00:00:00Z
---

# Athena

## Overview
Across the sources compiled in this wiki, the name **Athena** (`ATHENA` / `athena`) refers to three distinct astrophysics entities that share the `entities/athena` identifier: a tree code used to measure weak-lensing two-point correlation functions[^hildebrandt-2017][^hamana-2020], a next-generation X-ray observatory[^ruppin-2023], and a machine-learning codebase for classifying dark matter particle orbits in simulations[^vladimir-2025].

In weak-lensing cosmology, **Athena** (`athena`) is a correlation-function measurement tree code used to compute real-space cosmic shear two-point correlation functions ($\xi_\pm$) in Stage-III imaging surveys such as [KiDS](../entities/kids.md) and [Hyper Suprime-Cam (HSC)](../entities/hsc.md)[^hildebrandt-2017][^hamana-2020]. Separately, in X-ray cluster astrophysics, **Athena** is a planned next-generation X-ray observatory noted for enabling future high-redshift ($z$) AGN feedback studies[^ruppin-2023]. Finally, in cosmological $N$-body simulations, **ATHENA** is the publicly released codebase and trained **XGBoost** (`entities/xgboost`, candidate) classifier from Vladimir et al. (2025) that separates orbiting and infalling dark matter particles using six phase-space variables across two simulation snapshots[^vladimir-2025].

## Key Facts
- **Subtype:** code (weak-lensing tree code and dark matter orbit classifier) / telescope (next-generation X-ray observatory)[^hildebrandt-2017][^hamana-2020][^ruppin-2023][^vladimir-2025]
- **Domain:** Weak gravitational lensing ([Cosmic Shear](../concepts/cosmic-shear.md)), X-ray cluster astrophysics, and dark matter halo structure simulations[^hamana-2020][^ruppin-2023][^vladimir-2025]
- **Key Specifications:**
  - *Correlation function tree code:* Computes real-space two-point correlation functions ($\xi_\pm$) on large galaxy shape catalogs, including $14{,}640{,}774$ galaxies in KiDS-450 ($360.3\ \mathrm{deg}^2$ effective unmasked area) and $\sim 9.6$ million galaxies in HSC Year 1 ($136.9\ \mathrm{deg}^2$)[^hildebrandt-2017][^hamana-2020].
  - *X-ray observatory:* Next-generation X-ray facility noted for future high-$z$ studies of AGN mechanical feedback and intracluster medium (ICM) cooling beyond the reach of current X-ray cavity imaging[^ruppin-2023].
  - *ML orbit classifier (`ATHENA`):* Publicly released codebase and **XGBoost** (`entities/xgboost`, candidate) model achieving 97% accuracy relative to full-trajectory tracking with [SPARTA](../entities/sparta.md), trained and validated on $1024^3$-particle $\Lambda$CDM $N$-body simulations using [WMAP](../entities/wmap.md) and [Planck](../entities/planck.md) cosmologies[^vladimir-2025].

## Relevance
As a tree code, Athena provides the real-space two-point correlation function measurements underlying flagship Stage-III [Cosmic Shear](../concepts/cosmic-shear.md) cosmological constraints, including the KiDS-450 constraint of $S_8 = 0.745 \pm 0.039$ (a $2.3\sigma$ tension with Planck 2015) and the HSC first-year constraint of $S_8 = 0.823^{+0.032}_{-0.028}$ in flat $\Lambda$CDM[^hildebrandt-2017][^hamana-2020].

In galaxy cluster astrophysics, the future Athena X-ray observatory is highlighted as a pathway for extending studies of AGN radio-mode feedback and ICM radiative cooling equilibrium to higher redshifts where cosmological surface brightness dimming limits direct X-ray cavity detections with current facilities beyond $z \sim 0.8$[^ruppin-2023].

In simulation analysis, the ATHENA codebase offers a fast, cosmology-generalizable alternative to trajectory-based halo-boundary algorithms such as [SPARTA](../entities/sparta.md), avoiding the need for densely stored simulation snapshots while separating orbiting halo particles from infalling material without spherical overdensity artifacts[^vladimir-2025].

## Related
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak-lensing survey whose first-year cosmic shear correlation functions were measured with the Athena tree code[^hamana-2020].
- [KiDS](../entities/kids.md) — Optical weak-lensing survey whose KiDS-450 cosmic shear analysis used `athena` for correlation function measurements[^hildebrandt-2017].
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing two-point observable measured by the Athena tree code[^hamana-2020].
- [Chandra X-ray Observatory](../entities/chandra.md) — Current X-ray observatory used for $0.4 < z < 1.3$ SPT cluster feedback studies, motivating future high-$z$ observations with Athena[^ruppin-2023].
- [SPARTA](../entities/sparta.md) — Full-trajectory orbital tracking framework used to generate fiducial orbiting/infalling labels for training the ATHENA XGBoost classifier[^vladimir-2025].
- **XGBoost** (`entities/xgboost`, candidate) — Gradient-boosted decision tree library underlying the ATHENA particle classifier[^vladimir-2025].
- [Rockstar](../entities/rockstar.md) and [Consistent-Trees](../entities/consistent-trees.md) — Halo finder and merger-tree code used alongside ATHENA in the **Erebos** (`entities/erebos`, candidate) simulations[^vladimir-2025].

## Source History
- [vladimir-2025](../sources/vladimir-2025.md) — Introduces and publicly releases ATHENA, an XGBoost decision-tree classifier and codebase distinguishing orbiting and infalling dark matter particles at 97% accuracy relative to SPARTA[^vladimir-2025].
- [ruppin-2023](../sources/ruppin-2023.md) — Notes the Athena next-generation X-ray observatory for future high-redshift AGN feedback studies in galaxy clusters[^ruppin-2023].
- [hamana-2020](../sources/hamana-2020.md) — Uses the Athena tree code to measure real-space cosmic shear two-point correlation functions ($\xi_\pm$) in the HSC SSP first-year weak-lensing analysis[^hamana-2020].
- [hildebrandt-2017](../sources/hildebrandt-2017.md) — Uses the `athena` correlation-function software in the KiDS-450 tomographic cosmic shear analysis[^hildebrandt-2017].

[^hamana-2020]: Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data. human:hamana-takashi. 2020.
[^hildebrandt-2017]: KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing. human:hildebrandt-h. 2017.
[^ruppin-2023]: Redshift Evolution of the Feedback-Cooling Equilibrium in the Core of 48 SPT Galaxy Clusters: A Joint Chandra-SPT-ATCA Analysis. human:ruppin-f. 2023.
[^vladimir-2025]: Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning. human:vladimir-ze-ev. 2025.
