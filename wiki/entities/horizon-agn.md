---
type: Entity
title: "Horizon-AGN"
description: "Cosmological hydrodynamical simulation used among multi-simulation ensembles to model small-scale baryonic feedback and cooling effects in weak-lensing cosmology."
tags: ["simulation", "baryonic-feedback"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:53Z }
sources:
  - id: "huang-2021"
    resource: "../sources/huang-2021.md"
    title: "Dark energy survey year 1 results: Constraining baryonic physics in the Universe"
    author: "human:huang-hung-jin"
    last_modified: 2021-01-01T00:00:00Z
---

# Horizon-AGN

## Overview
Horizon-AGN is a cosmological hydrodynamical simulation used to model [Baryonic Feedback](../concepts/baryonic-feedback.md) suppression and cooling effects on small cosmological scales.[^huang-2021] In the [DES Year 1](../entities/des-y1.md) 3$\times$2pt small-scale analysis, Horizon-AGN serves as one of 11 hydrodynamical simulation scenarios used to construct a Principal Component Analysis (PCA) parameterization of baryonic physics down to $2.5\arcmin$ in [Cosmic Shear](../concepts/cosmic-shear.md) correlation functions $\xi_\pm$.[^huang-2021]

## Key Facts
- **Subtype:** simulation[^huang-2021]
- **Domain:** Cosmology and [Baryonic Feedback](../concepts/baryonic-feedback.md)[^huang-2021]
- **Key Specifications:** Hydrodynamical simulation included as one of 11 simulation scenarios informing a simulation-based PCA framework for small-scale baryonic suppression and cooling effects.[^huang-2021]

## Relevance
Comparing multiple independent hydrodynamical simulations is essential for marginalizing over uncertain subgrid AGN feedback and cooling prescriptions when extending [Cosmic Shear](../concepts/cosmic-shear.md) and 3$\times$2pt analyses into the non-linear, small-scale regime.[^huang-2021] By spanning the variation across Horizon-AGN and 10 companion scenarios, the PCA framework isolates a single leading principal component amplitude $Q_1$ that tracks overall feedback strength at [DES Year 1](../entities/des-y1.md) precision and enables joint constraints on cosmology ($S_8$) and baryonic physics.[^huang-2021]

## Related
- [Illustris](../entities/illustris.md) — companion hydrodynamical simulation in the 11-scenario baryonic PCA ensemble[^huang-2021]
- [IllustrisTNG](../entities/illustristng.md) — companion hydrodynamical simulation in the 11-scenario baryonic PCA ensemble[^huang-2021]
- [OWLS / cosmo-OWLS](../entities/owls.md) — companion hydrodynamical simulation suite (three runs) in the 11-scenario baryonic PCA ensemble[^huang-2021]
- [BAHAMAS](../entities/bahamas.md) — companion hydrodynamical simulation suite (three runs) in the 11-scenario baryonic PCA ensemble[^huang-2021]
- **EAGLE simulations** (`entities/eagle`, candidate) — companion hydrodynamical simulation in the 11-scenario baryonic PCA ensemble[^huang-2021]
- **MassiveBlack-II (MB2)** (`entities/massiveblack-ii`, candidate) — companion hydrodynamical simulation in the 11-scenario baryonic PCA ensemble[^huang-2021]
- [DES Year 1](../entities/des-y1.md) — survey dataset analyzed using the Horizon-AGN-informed baryonic PCA model[^huang-2021]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — physical effect parameterized by the multi-simulation PCA framework[^huang-2021]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing observable extended to $2.5\arcmin$ using the simulation-informed baryonic model[^huang-2021]

## Source History
- [huang-2021](../sources/huang-2021.md) — includes Horizon-AGN among 11 hydrodynamical simulation scenarios informing a PCA model of small-scale baryonic suppression and cooling for [DES Year 1](../entities/des-y1.md) 3$\times$2pt + external data constraints[^huang-2021]

[^huang-2021]: Dark energy survey year 1 results: Constraining baryonic physics in the Universe. human:huang-hung-jin. 2021.
