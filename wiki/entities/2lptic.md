---
type: Entity
title: "2LPTic"
description: "Initial-conditions code implementing second-order Lagrangian Perturbation Theory (2LPT) for cosmological N-body simulations."
tags: ["code", "simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "despali-2016"
    resource: "../sources/despali-2016.md"
    title: "The universality of the virial halo mass function and models for non-universality of other halo definitions"
    author: "human:giulia-despali"
    last_modified: 2016-01-01T00:00:00Z
---

# 2LPTic

## Overview
2LPTic is the initial-conditions generator associated with second-order Lagrangian Perturbation Theory (2LPT) setups for cosmological dark-matter-only $N$-body simulations.[^despali-2016] In the provided source summaries, 2LPT initial conditions are explicitly examined in [despali-2016](../sources/despali-2016.md), where systematic differences between Zel'dovich Approximation (ZA) and 2LPT initial conditions are tested alongside finite simulation box size and random-seed variations when measuring the [Halo Mass Function](../concepts/halo-mass-function.md).[^despali-2016]

## Key Facts
- **Subtype:** code
- **Domain:** simulations[^despali-2016]
- **Key Specifications:** Implements second-order Lagrangian Perturbation Theory (2LPT) initial conditions as an alternative to the Zel'dovich Approximation (ZA), evaluated in the **Le SBARBINE simulations** (`entities/le-sbarbine`, candidate) spanning $1024^3$-particle boxes from $62.5$ to $2000\,h^{-1}{\rm Mpc}$ and $512^3$-particle cosmology runs of $150$ and $1000\,h^{-1}{\rm Mpc}$.[^despali-2016]

## Relevance
Accurate initial-condition generation is a core systematic check for calibrating the universality and overdensity dependence of the dark matter [Halo Mass Function](../concepts/halo-mass-function.md) across redshifts and cosmological models.[^despali-2016] Within the **Le SBARBINE simulations** (`entities/le-sbarbine`, candidate) in a [Planck Collaboration / CMB](../entities/planck.md) 2013 cosmology, comparing ZA and 2LPT initial conditions helps isolate numerical initialization effects from physical non-universality across virial and fixed overdensity definitions ($2000\rho_c$, $1000\rho_c$, $500\rho_c$, $200\rho_c$, and $200\rho_b$).[^despali-2016]

## Related
- **Le SBARBINE simulations** (`entities/le-sbarbine`, candidate) — $N$-body suite used to evaluate ZA versus 2LPT initial-condition systematics[^despali-2016]
- [Planck Collaboration / CMB](../entities/planck.md) — provides the 2013 cosmological parameters for the primary simulation suite[^despali-2016]
- [Halo Mass Function](../concepts/halo-mass-function.md) — summary statistic tested for sensitivity to 2LPT initial conditions[^despali-2016]

## Source History
- [despali-2016](../sources/despali-2016.md) — evaluated systematic effects of 2LPT versus Zel'dovich Approximation initial conditions on spherical-overdensity halo mass functions[^despali-2016]

[^despali-2016]: The universality of the virial halo mass function and models for non-universality of other halo definitions. human:giulia-despali. 2016.
