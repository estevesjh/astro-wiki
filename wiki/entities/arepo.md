---
type: Entity
title: "AREPO"
description: "Moving-mesh cosmological gravo-magnetohydrodynamics simulation code used to run the IllustrisTNG simulations and the IllustrisTNG subset of the CAMELS suite."
tags: ["code", "cosmological-simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "marinacci-2018"
    resource: "../sources/marinacci-2018.md"
    title: "First results from the IllustrisTNG simulations: radio haloes and magnetic fields"
    author: "human:marinacci-federico"
    last_modified: 2018-01-01T00:00:00Z
  - id: "nelson-2018"
    resource: "../sources/nelson-2018.md"
    title: "First results from the IllustrisTNG simulations: the galaxy colour bimodality"
    author: "human:nelson-dylan"
    last_modified: 2018-01-01T00:00:00Z
  - id: "pillepich-2018b"
    resource: "../sources/pillepich-2018b.md"
    title: "First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies"
    author: "human:pillepich-annalisa"
    last_modified: 2018-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
  - id: "villaescusa-navarro-2021"
    resource: "../sources/villaescusa-navarro-2021.md"
    title: "The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations"
    author: "human:villaescusa-navarro-francisco"
    last_modified: 2021-01-01T00:00:00Z
---

# AREPO

## Overview

**AREPO** is a moving-mesh cosmological gravo-magnetohydrodynamics (MHD) code used to evolve dark matter, gas, stars, supermassive black holes, and magnetic fields in galaxy formation and large-scale structure simulations.[^marinacci-2018][^nelson-2018][^springel-2018] It powers the TNG100 and TNG300 cosmological volumes of the [IllustrisTNG](../entities/illustristng.md) project—the successor to [Illustris](../entities/illustris.md)—incorporating ideal magnetohydrodynamics, revised galactic winds, and a low-accretion-state kinetic supermassive black hole feedback model.[^marinacci-2018][^nelson-2018][^pillepich-2018b]

Beyond single-cosmology flagship volumes, AREPO is also used in the **CAMELS** (`entities/camels`, candidate) simulation suite alongside **GIZMO** (`entities/gizmo`, candidate) to execute large ensembles of magnetohydrodynamic runs implementing the IllustrisTNG subgrid galaxy-formation model across broad cosmological and astrophysical feedback priors.[^villaescusa-navarro-2021]

## Key Facts

- **Subtype:** code
- **Domain:** Cosmological moving-mesh gravo-magnetohydrodynamics[^nelson-2018]
- **Key Specifications:**
  - **Physics solver:** Moving-mesh hydrodynamics coupled with gravity, ideal magnetohydrodynamics, galactic winds, and multi-mode AGN feedback including low-accretion kinetic black hole winds.[^marinacci-2018][^pillepich-2018b][^springel-2018]
  - **IllustrisTNG TNG100-1 configuration:** $L_{\rm box} = 75\,h^{-1}\,\mathrm{Mpc}$ ($110.7\,\mathrm{Mpc}$) volume with $1820^3$ dark matter particles ($m_{\rm DM} = 5.06 \times 10^6\,h^{-1}\,\mathrm{M}_\odot \simeq 7.5 \times 10^6\,\mathrm{M}_\odot$), $1820^3$ gas cells ($m_{\rm b} = 9.44 \times 10^5\,h^{-1}\,\mathrm{M}_\odot \simeq 1.4 \times 10^6\,\mathrm{M}_\odot$), $\epsilon_{\rm gas,min} = 185\,\mathrm{pc}$, and $\epsilon_{\rm DM,stars}^{z=0} = 0.74\,\mathrm{kpc}$ under a [Planck](../entities/planck.md) cosmology ($\Omega_{\rm m} = 0.3089$, $\Omega_{\rm b} = 0.0486$, $\Omega_\Lambda = 0.6911$, $h = 0.6774$, $\sigma_8 = 0.8159$, $n_s = 0.9667$).[^marinacci-2018][^nelson-2018][^pillepich-2018b][^springel-2018]
  - **IllustrisTNG TNG300-1 configuration:** $L_{\rm box} = 205\,h^{-1}\,\mathrm{Mpc}$ ($302.6\,\mathrm{Mpc}$) volume with $2500^3$ dark matter particles ($m_{\rm DM} = 3.98 \times 10^7\,h^{-1}\,\mathrm{M}_\odot \simeq 5.9 \times 10^7\,\mathrm{M}_\odot$), $2500^3$ gas cells ($m_{\rm b} = 7.44 \times 10^6\,h^{-1}\,\mathrm{M}_\odot \simeq 1.1 \times 10^7\,\mathrm{M}_\odot$), and $\epsilon_{\rm DM,stars}^{z=0} = 1.48\,\mathrm{kpc}$.[^marinacci-2018][^pillepich-2018b][^springel-2018]
  - **CAMELS configuration:** $(25\,h^{-1}\,\mathrm{Mpc})^3$ comoving boxes evolving $256^3$ dark matter particles and $256^3$ gas resolution elements from $z = 127$ to $z = 0$ across $\Omega_{\rm m} \in [0.1, 0.5]$, $\sigma_8 \in [0.6, 1.0]$, and four supernova/AGN feedback normalization parameters ($A_{\rm SN1}$, $A_{\rm SN2}$, $A_{\rm AGN1}$, $A_{\rm AGN2}$).[^villaescusa-navarro-2021]

## Relevance

AREPO underpins the [IllustrisTNG](../entities/illustristng.md) predictions connecting galaxy evolution, cluster astrophysics, and non-linear large-scale structure.[^marinacci-2018][^pillepich-2018b][^springel-2018] In TNG100 and TNG300, AREPO tracks self-consistent amplification of initial seed magnetic fields ($10^{-14}$ comoving Gauss) up to $\sim 1\text{--}10\,\mu\mathrm{G}$ in galaxies and cluster cores, reproduces the low-redshift [SDSS](../entities/sdss.md) $(g-r)$ galaxy color bimodality driven by kinetic black hole feedback, and captures the stellar mass budget and diffuse **Intracluster Light** (`concepts/intracluster-light`, candidate) across $\sim 4000$ groups and clusters.[^marinacci-2018][^nelson-2018][^pillepich-2018b]

In cosmology and machine-learning emulation, AREPO runs in TNG300 quantify [Baryonic Feedback](../concepts/baryonic-feedback.md) damping of the total matter power spectrum up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ and scale-dependent tracer bias out to [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) scales.[^springel-2018] Within **CAMELS** (`entities/camels`, candidate), comparing AREPO-based IllustrisTNG runs against **GIZMO** (`entities/gizmo`, candidate)-based **SIMBA** (`entities/simba`, candidate) runs reveals distinct halo baryon fractions and matter power spectrum suppression despite similar galaxy property distributions, demonstrating the need to marginalize over subgrid physics in non-linear cosmological inference.[^villaescusa-navarro-2021]

## Related

- [IllustrisTNG](../entities/illustristng.md) — Flagship cosmological MHD simulation suite executed with AREPO.[^marinacci-2018][^nelson-2018][^pillepich-2018b][^springel-2018]
- [Illustris](../entities/illustris.md) — Predecessor simulation suite succeeded by AREPO-based IllustrisTNG.[^marinacci-2018][^nelson-2018][^springel-2018]
- **CAMELS** (`entities/camels`, candidate) — Simulation suite using AREPO (with IllustrisTNG physics) and **GIZMO** (`entities/gizmo`, candidate) (with **SIMBA** (`entities/simba`, candidate) physics) to train machine-learning emulators.[^villaescusa-navarro-2021]
- **GIZMO** (`entities/gizmo`, candidate) — Meshless Finite Mass hydrodynamics code paired alongside AREPO in CAMELS.[^villaescusa-navarro-2021]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback processes modeled in AREPO that suppress small-scale matter clustering.[^springel-2018][^villaescusa-navarro-2021]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — Color transition and star-formation suppression reproduced in AREPO via low-accretion kinetic black hole feedback.[^nelson-2018]
- **Intracluster Light** (`concepts/intracluster-light`, candidate) — Diffuse stellar envelopes in groups and clusters modeled with AREPO in TNG100 and TNG300.[^pillepich-2018b]

## Source History

- [marinacci-2018](../sources/marinacci-2018.md) — Introduces IllustrisTNG TNG100/TNG300 runs executed with AREPO and studies magnetic field amplification and cluster radio haloes.
- [nelson-2018](../sources/nelson-2018.md) — Details TNG100 and TNG300 specifications in AREPO and shows low-accretion kinetic black hole feedback reproduces the SDSS color bimodality.
- [pillepich-2018b](../sources/pillepich-2018b.md) — Documents TNG100/TNG300 AREPO runs and quantifies stellar mass profiles and intracluster light in $\sim 4000$ groups and clusters.
- [springel-2018](../sources/springel-2018.md) — Measures matter and galaxy clustering, baryonic power-spectrum suppression, and BAO-scale bias in AREPO-based TNG100 and TNG300 simulations.
- [villaescusa-navarro-2021](../sources/villaescusa-navarro-2021.md) — Employs AREPO with IllustrisTNG subgrid physics alongside GIZMO/SIMBA in the 4,233-simulation CAMELS suite.

[^marinacci-2018]: First results from the IllustrisTNG simulations: radio haloes and magnetic fields. human:marinacci-federico. 2018.
[^nelson-2018]: First results from the IllustrisTNG simulations: the galaxy colour bimodality. human:nelson-dylan. 2018.
[^pillepich-2018b]: First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies. human:pillepich-annalisa. 2018.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. human:springel-volker. 2018.
[^villaescusa-navarro-2021]: The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations. human:villaescusa-navarro-francisco. 2021.
