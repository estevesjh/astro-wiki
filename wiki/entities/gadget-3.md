---
type: Entity
title: "GADGET-3"
description: "Cosmological N-body and hydrodynamical simulation code used to model dark matter and baryonic structure formation with radiative cooling, star formation, and feedback."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:15Z }
sources:
  - id: "cui-2014"
    resource: "../sources/cui-2014.md"
    title: "The effect of AGN feedback on the halo mass function"
    author: "human:weiguang-cui"
    last_modified: 2014-01-01T00:00:00Z
---

# GADGET-3

## Overview
GADGET-3 is a cosmological $N$-body and hydrodynamical simulation code used to evolve large-volume dark-matter-only and baryonic boxes from high-redshift initial conditions.[^cui-2014] In cluster-cosmology studies, it supports coupled simulations incorporating radiative cooling, star formation, kinetic supernova feedback, and thermal Active Galactic Nuclei (AGN) feedback from gas accretion onto super-massive black holes, together with an on-the-fly Friends-of-Friends (FoF) halo finder.[^cui-2014]

## Key Facts
- **Subtype:** code
- **Domain:** cosmology[^cui-2014]
- **Key Specifications:** Supports collisionless dark-matter-only $N$-body runs and radiative hydrodynamical runs with cooling, star formation, kinetic supernova feedback, and thermal AGN feedback; includes an on-the-fly FoF ($b = 0.16$) halo finder and has been used to evolve $L = 410\,\mathrm{Mpc}$ comoving boxes with $1024^3$ dark matter particles ($m_{\rm DM} \simeq 3.54 \times 10^9\,h^{-1}\,M_\odot$) and $1024^3$ gas particles ($m_g \simeq 7.36 \times 10^8\,h^{-1}\,M_\odot$) from $z = 49$ with Plummer-equivalent softening $\epsilon_{\rm Pl} = 7.5\,h^{-1}\,\mathrm{kpc}$.[^cui-2014]

## Relevance
Within this wiki, GADGET-3 underpins matched multi-physics simulation suites run from identical initial conditions to isolate baryonic effects on the [Halo Mass Function](../concepts/halo-mass-function.md).[^cui-2014] Simulations evolved with GADGET-3 show that while radiative cooling and supernova feedback alone steepen inner halo density profiles via adiabatic contraction and raise the halo mass function above dark-matter-only levels, adding thermal AGN feedback expels gas from halo interiors, lowers enclosed halo masses, and suppresses the mass function—most strongly at higher overdensities ($\Delta_c = 2500$ and $500$) and lower halo masses.[^cui-2014] Matched GADGET-3 runs also provide the calibration set for redshift-independent sigmoid mass-correction functions that recover hydrodynamical halo mass functions from dark-matter-only counterparts to within $\lesssim 5\%$ random scatter for $M > 10^{13}\,h^{-1}\,M_\odot$.[^cui-2014]

## Related
- [Halo Mass Function](../concepts/halo-mass-function.md) — baryonic suppression from AGN feedback quantified in matched GADGET-3 simulations[^cui-2014]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — kinetic supernova and thermal AGN feedback prescriptions modeled in GADGET-3 hydrodynamical runs[^cui-2014]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — mass-correction fitting functions derived from GADGET-3 suites for $M > 10^{13}\,h^{-1}\,M_\odot$ applications[^cui-2014]
- **PIAO** (`entities/piao`, candidate) — parallel Python spherical overdensity halo finder applied alongside GADGET-3's on-the-fly FoF finder[^cui-2014]

## Source History
- [cui-2014](../sources/cui-2014.md) — evolved three matched $410\,\mathrm{Mpc}$ ($1024^3$ dark matter and $1024^3$ gas particles) dark-matter-only, CSF, and AGN-feedback cosmological simulations with GADGET-3 to quantify baryonic impacts on the halo mass function[^cui-2014]

[^cui-2014]: The effect of AGN feedback on the halo mass function. human:weiguang-cui. 2014.
