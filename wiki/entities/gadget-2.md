---
type: Entity
title: "GADGET-2"
description: "Massively parallel TreePM-SPH cosmological simulation code for collisionless N-body dark matter and smoothed particle hydrodynamics gas evolution."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:14Z }
sources:
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "battaglia-2012"
    resource: "../sources/battaglia-2012.md"
    title: "On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum"
    author: "human:n-battaglia"
    last_modified: 2012-01-01T00:00:00Z
  - id: "springel-2005a"
    resource: "../sources/springel-2005a.md"
    title: "The cosmological simulation code GADGET-2"
    author: "human:springel-volker"
    last_modified: 2005-01-01T00:00:00Z
---

# GADGET-2

## Overview
GADGET-2 is a massively parallel TreeSPH cosmological simulation code designed to evolve both a collisionless component (dark matter and stars) via the $N$-body method and an ideal gas via smoothed particle hydrodynamics (SPH) in an expanding or Newtonian background.[^springel-2005a] Representing a complete algorithmic rewrite of the original public GADGET release, it delivers higher force and time-integration accuracy, substantially faster tree construction, domain decomposition, and neighbour search, lower memory consumption, and modular extensibility including 2-level zoom TreePM and 2D gas dynamics.[^springel-2005a]

For gravitational interactions, GADGET-2 computes forces through a hierarchical multipole expansion that can optionally operate in a hybrid TreePM mode, combining Fourier particle-mesh (PM) techniques for long-range forces with a tree algorithm for short-range interactions.[^springel-2005a] Time integration uses a quasi-symplectic scheme supporting separate long-range and short-range timesteps alongside individual adaptive short-range timesteps, while parallelisation uses a space-filling-curve domain decomposition that keeps tree force errors independent of domain boundaries.[^springel-2005a] For gas dynamics, it employs an entropy-conserving SPH formulation that evolves the entropic function $A \equiv P/\rho^\gamma$ with fully adaptive smoothing lengths defined by constant mass within the kernel volume and a signal-velocity artificial viscosity.[^springel-2005a]

## Key Facts
- **Subtype:** code[^springel-2005a]
- **Domain:** Cosmological $N$-body and hydrodynamic simulations[^springel-2005a]
- **Key Specifications:** Hybrid TreePM gravity solver, quasi-symplectic adaptive time integration, space-filling-curve parallel domain decomposition, and entropy-conserving SPH.[^springel-2005a]
- **Benchmark Scale:** Executed the **Millennium** (`entities/millennium`, candidate)-scale cosmological $N$-body run with $2160^3 \simeq 1.0078 \times 10^{10}$ dark matter particles in a $500\,h^{-1}\,\mathrm{Mpc}$ periodic box ($10^5$ spatial dynamic range per dimension in slightly under $350{,}000$ wall-clock hours on $512$ processors), as well as cosmological SPH runs with radiative cooling and star formation exceeding $250$ million total particles.[^springel-2005a]
- **Weak Scaling:** Across five $\Lambda$CDM dark matter simulations increasing from $10^6$ to $10^8$ particles at fixed $10^9\,h^{-1}\,M_\odot$ mass resolution and $\epsilon = 5\,h^{-1}\,\mathrm{kpc}$ softening on IBM p690 systems, wall-clock time scales as a power law with slope $n = 0.52$.[^springel-2005a]

## Relevance
GADGET-2 serves both as a foundational production solver for large-volume dark-matter-only structure formation and as an extensible platform modified to test baryon physics and dark matter microphysics in galaxy cluster cosmology.[^springel-2005a][^battaglia-2012][^adhikari-2025] Modified versions of its TreePM-SPH implementation incorporating radiative cooling, star formation, supernova feedback, and AGN feedback coupled to global cluster star formation rates have been used to calibrate cluster thermal pressure profiles and thermal Sunyaev-Zel'dovich (tSZ) angular power spectrum templates against [WMAP](../entities/wmap.md) and [ACT](../entities/act.md) measurements.[^battaglia-2012] In addition, dark-matter-only runs with a modified GADGET-2 implementing elastic self-interacting dark matter (eSIDM) have been used to forward-model stacked cluster weak-lensing $\Delta\Sigma(R)$ profiles for [DES Year 3](../entities/des-y3.md) and [ACT](../entities/act.md) DR5 clusters, constraining the elastic scattering cross section to $\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ at 95% confidence level.[^adhikari-2025]

## Related
- **Millennium / Millennium-XXL simulations** (`entities/millennium`, candidate) — $2160^3$-particle ($>10^{10}$ particles) cosmological $N$-body run executed with GADGET-2[^springel-2005a]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — application domain for simulated tSZ templates and cluster dark-matter modeling[^battaglia-2012][^adhikari-2025]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback prescriptions implemented in modified GADGET-2 cluster simulations[^battaglia-2012]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — observable modeled with modified GADGET-2 CDM and eSIDM simulations[^adhikari-2025]
- [ACT](../entities/act.md) — CMB/SZ survey whose cluster weak-lensing and tSZ power spectrum analyses compare against modified GADGET-2 simulations[^battaglia-2012][^adhikari-2025]
- [DES Year 3](../entities/des-y3.md) — weak-lensing dataset forward-modeled with modified GADGET-2 CDM/eSIDM simulations[^adhikari-2025]

## Source History
- [springel-2005a](../sources/springel-2005a.md) — introduced the public GADGET-2 TreePM-SPH code, algorithms, and $>10^{10}$-particle benchmarks
- [battaglia-2012](../sources/battaglia-2012.md) — used a modified TreePM-SPH GADGET-2 suite with AGN feedback ($10$ boxes of $165\,h^{-1}\,\mathrm{Mpc}$, $256^3$ DM and gas particles) to model cluster pressure profiles and the tSZ power spectrum
- [adhikari-2025](../sources/adhikari-2025.md) — used a modified GADGET-2 DMO code for CDM and eSIDM ($\sigma/m \in \{0.2, 0.5, 1.0, 2.0\}\,\mathrm{cm}^2\,\mathrm{g}^{-1}$) simulations to constrain dark matter self-interactions with DES Y3 $\times$ ACT DR5 weak lensing

[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. human:adhikari-susmita. 2025.
[^battaglia-2012]: On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum. human:n-battaglia. 2012.
[^springel-2005a]: The cosmological simulation code GADGET-2. human:springel-volker. 2005.
