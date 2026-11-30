---
type: Entity
title: "P-GADGET3"
description: "Parallel TreePM+SPH cosmological hydrodynamical simulation code used to run the Magneticum Pathfinder simulation suite."
tags: ["code", "cosmological-simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:42:01Z }
sources:
  - id: "bocquet-2016"
    resource: "../sources/bocquet-2016.md"
    title: "Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology"
    author: "human:bocquet-sebastian"
    last_modified: 2016-01-01T00:00:00Z
  - id: "castro-2021"
    resource: "../sources/castro-2021.md"
    title: "On the impact of baryons on the halo mass function, bias, and cluster cosmology"
    author: "human:castro-tiago"
    last_modified: 2021-01-01T00:00:00Z
  - id: "marini-2024"
    resource: "../sources/marini-2024.md"
    title: "Detecting galaxy groups populating the local Universe in the eROSITA era"
    author: "human:marini-i"
    last_modified: 2024-01-01T00:00:00Z
  - id: "marini-2025"
    resource: "../sources/marini-2025.md"
    title: "The impact of assembly history on the X-ray detectability of halos: From galaxy groups to galaxy clusters"
    author: "human:marini-i"
    last_modified: 2025-01-01T00:00:00Z
  - id: "popesso-2025a"
    resource: "../sources/popesso-2025a.md"
    title: "The perils of stacking optically selected groups in eROSITA data: The Magneticum perspective"
    author: "human:popesso-p"
    last_modified: 2025-01-01T00:00:00Z
  - id: "popesso-2025b"
    resource: "../sources/popesso-2025b.md"
    title: "Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters"
    author: "human:popesso-p"
    last_modified: 2025-01-01T00:00:00Z
  - id: "seppi-2023"
    resource: "../sources/seppi-2023.md"
    title: "Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations"
    author: "human:seppi-r"
    last_modified: 2023-01-01T00:00:00Z
---

# P-GADGET3

## Overview
P-GADGET3 is a parallel TreePM plus smoothed particle hydrodynamics (SPH) cosmological simulation code[^castro-2021][^bocquet-2016]. Across the literature compiled in this wiki, it serves as the underlying simulation engine for the [Magneticum](../entities/magneticum.md) Pathfinder suite of paired full-hydrodynamical and dark-matter-only cosmological simulations[^bocquet-2016][^castro-2021][^marini-2024].

Within [Magneticum](../entities/magneticum.md), P-GADGET3 incorporates updated SPH viscosity and thermal conduction schemes alongside sub-grid baryonic physics models—including radiative cooling computed via **CLOUDY** (`entities/cloudy`, candidate) tables, star formation, chemical enrichment, and feedback from supernovae and active galactic nuclei (AGN)[^bocquet-2016][^castro-2021][^marini-2025].

## Key Facts
- **Subtype:** code[^bocquet-2016]
- **Domain:** Cosmological TreePM+SPH hydrodynamical and dark-matter-only simulations[^bocquet-2016][^castro-2021]
- **Key Specifications:** Parallel TreePM-SPH solver featuring updated viscosity and conduction schemes, coupled with metallicity-dependent **CLOUDY** (`entities/cloudy`, candidate) radiative cooling tables, star formation, chemical enrichment, and supernova and AGN feedback[^bocquet-2016][^castro-2021][^marini-2025]. Used to evolve [Magneticum](../entities/magneticum.md) boxes ranging from `Box4/uhr` ($68.1~\mathrm{Mpc}$) up to `Box0/mr` ($(3818~\mathrm{Mpc})^3$), including `Box2/hr` ($352~\mathrm{Mpc}/h$, $2 \times 1584^3$ particles, $M_{\rm DM} = 6.9 \times 10^8~M_\odot/h$)[^bocquet-2016][^seppi-2023].

## Relevance
P-GADGET3 enables the paired hydrodynamical and dark-matter-only runs of [Magneticum](../entities/magneticum.md) that are central to quantifying baryonic impacts on cluster cosmology and galaxy group astrophysics[^bocquet-2016][^castro-2021]. Its outputs—processed with [SUBFIND](../entities/subfind.md) for halo/subhalo catalogs and **PHOX** (`entities/phox`, candidate) for synthetic X-ray photon lists—are used to calibrate the [Halo Mass Function](../concepts/halo-mass-function.md) and linear halo bias, model X-ray-to-optical center offsets, and benchmark [eROSITA](../entities/erosita.md) selection functions and stacking systematics in the galaxy group regime[^bocquet-2016][^castro-2021][^seppi-2023][^marini-2024][^popesso-2025a].

## Related
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamical and dark-matter-only simulation suite run with P-GADGET3[^bocquet-2016][^castro-2021]
- [SUBFIND](../entities/subfind.md) — Friends-of-Friends and spherical-overdensity halo/subhalo finder applied to P-GADGET3 simulation outputs[^bocquet-2016][^castro-2021]
- **CLOUDY** (`entities/cloudy`, candidate) — Photo-ionization code providing pre-computed element-by-element radiative cooling tables used in P-GADGET3 Magneticum runs[^bocquet-2016][^castro-2021]
- **PHOX** (`entities/phox`, candidate) — Virtual X-ray photon simulator applied to P-GADGET3 Magneticum particle outputs[^marini-2024][^marini-2025]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Calibrated and tested for baryonic suppression using paired P-GADGET3 Hydro and DMO simulations[^bocquet-2016][^castro-2021]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Modeled via supernova and AGN feedback prescriptions in P-GADGET3 Magneticum runs[^bocquet-2016][^marini-2025]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter forecasts and selection modeling informed by P-GADGET3 Magneticum boxes[^bocquet-2016][^castro-2021]

## Source History
- [marini-2025](../sources/marini-2025.md) — Notes P-GADGET3 as the SPH code with updated viscosity and conduction schemes running the Magneticum `Box2/hr` simulation for X-ray group detectability and assembly-history studies[^marini-2025].
- [popesso-2025a](../sources/popesso-2025a.md) — Uses Magneticum Pathfinder L30 lightcone simulations run with P-GADGET3 to quantify optical group stacking systematics in mock eRASS:4 data[^popesso-2025a].
- [popesso-2025b](../sources/popesso-2025b.md) — Uses Magneticum simulations run with P-GADGET3 to calibrate halo mass proxies and interpret stacked eFEDS X-ray properties of GAMA groups[^popesso-2025b].
- [marini-2024](../sources/marini-2024.md) — Identifies P-GADGET3 as the hydrodynamical simulation code underlying Magneticum Pathfinder `Box2/hr` for eRASS:4 group completeness and contamination forecasts[^marini-2024].
- [seppi-2023](../sources/seppi-2023.md) — Uses Magneticum `Box2/hr` ($352~\mathrm{Mpc}/h$, $2 \times 1584^3$ particles) run with P-GADGET3 and its parent DMO run to compare X-ray-to-optical cluster center offsets with eROSITA[^seppi-2023].
- [castro-2021](../sources/castro-2021.md) — Uses paired Hydro and DMO Magneticum boxes (`4/uhr`, `2/hr`, `2b/hr`, `0/mr`) run with the TreePM+SPH code P-GADGET3 to study baryonic shifts in the HMF, linear bias, and Euclid forecasts[^castro-2021].
- [bocquet-2016](../sources/bocquet-2016.md) — Uses Magneticum `Box4/uhr` through `Box0/mr` simulations run with the parallel TreePM-SPH code P-GADGET3 to calibrate spherical-overdensity HMF fitting formulae and quantify baryonic impact[^bocquet-2016].

[^bocquet-2016]: Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology. human:bocquet-sebastian. 2016.
[^castro-2021]: On the impact of baryons on the halo mass function, bias, and cluster cosmology. human:castro-tiago. 2021.
[^marini-2024]: Detecting galaxy groups populating the local Universe in the eROSITA era. human:marini-i. 2024.
[^marini-2025]: The impact of assembly history on the X-ray detectability of halos: From galaxy groups to galaxy clusters. human:marini-i. 2025.
[^popesso-2025a]: The perils of stacking optically selected groups in eROSITA data: The Magneticum perspective. human:popesso-p. 2025.
[^popesso-2025b]: Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters. human:popesso-p. 2025.
[^seppi-2023]: Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations. human:seppi-r. 2023.
