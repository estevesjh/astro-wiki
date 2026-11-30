---
type: Entity
title: "AbacusSummit"
description: "An N-body cosmological simulation suite used to build all-sky halo light-cones, HOD mocks, and simulation-based forward models for cluster and galaxy-lensing analyses."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "hadzhiyska-2025b"
    resource: "../sources/hadzhiyska-2025b.md"
    title: "Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing"
    author: "human:hadzhiyska-boryana"
    last_modified: 2025-01-01T00:00:00Z
  - id: "roper-2026"
    resource: "../sources/roper-2026.md"
    title: "Mass dependence of halo baryon fractions from the kinetic Sunyaev-Zeldovich effect"
    author: "human:roper-finn-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "salcedo-2025"
    resource: "../sources/salcedo-2025.md"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo-andres-n"
    last_modified: 2025-01-01T00:00:00Z
---

# AbacusSummit

## Overview

**AbacusSummit** is a suite of $N$-body cosmological simulations widely used to construct synthetic galaxy and halo catalogs for forward-modeling large-scale structure, galaxy cluster, and CMB-lensing observables.[^salcedo-2024][^hadzhiyska-2025b][^salcedo-2025][^roper-2026] Individual realizations in the suite span boxes of $L_{\mathrm{box}} = 2.0 \, h^{-1} \, \mathrm{Gpc}$ with $N_{\mathrm{part}} = 6192^3$ particles and particle mass $M_{\mathrm{part}} \sim 2 \times 10^9 \, h^{-1} \, M_\odot$, resolving dark matter halos identified with the **CompaSO** (`entities/compaso`, candidate) halo finder.[^salcedo-2024][^salcedo-2025]

Across the studies in this wiki, AbacusSummit provides both fixed-cosmology realizations—such as six fiducial [Planck](../entities/planck.md)-cosmology boxes—and multi-cosmology simulation ensembles (up to 53 simulations) for simulation-based inference.[^salcedo-2024][^salcedo-2025] The suite also supplies all-sky halo light-cone catalogs used to generate synthetic kinetic Sunyaev–Zel'dovich (kSZ) template skies incorporating survey masks, photometric redshift errors, and [Redshift-Space Distortions](../concepts/redshift-space-distortions.md).[^roper-2026]

## Key Facts

- **Subtype:** simulation[^salcedo-2025]
- **Domain:** Cosmology, large-scale structure, and [Cluster Cosmology](../concepts/cluster-cosmology.md)[^salcedo-2024][^hadzhiyska-2025b][^salcedo-2025]
- **Key Specifications:** $L_{\mathrm{box}} = 2.0 \, h^{-1} \, \mathrm{Gpc}$, $N_{\mathrm{part}} = 6192^3$, $M_{\mathrm{part}} \sim 2 \times 10^9 \, h^{-1} \, M_\odot$; supports cleaned **CompaSO** (`entities/compaso`, candidate) halo catalogs, multi-cosmology ensembles (53 simulations), fiducial [Planck](../entities/planck.md)-cosmology realizations, and all-sky halo light-cones.[^salcedo-2024][^salcedo-2025][^roper-2026]

## Relevance

AbacusSummit serves as a foundational $N$-body backbone for simulation-based forward modeling of optically selected galaxy clusters and joint baryon/matter profile measurements.[^salcedo-2024][^hadzhiyska-2025b][^salcedo-2025][^roper-2026] By populating AbacusSummit halos via [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) prescriptions and applying cosmology-dependent counts-in-cylinders percolation, analyses of [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters self-consistently capture [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Projection Effects](../concepts/projection-effects.md), resolving the $5.6\sigma$ DES-Y1 cluster tension with [Planck](../entities/planck.md) and extending cosmological inference down to richness $\lambda \geq 10$ ($\chi^2/\mathrm{dof} = 190.51/188$).[^salcedo-2024][^salcedo-2025]

In extragalactic gas and mass-calibration studies, AbacusSummit underpins both the `AbacusHOD` five-parameter HOD model used to calibrate host halo masses of photometric [DESI](../entities/desi.md) LRG and BGS galaxies from [ACT](../entities/act.md) DR6 **CMB Lensing** (`concepts/cmb-lensing`, candidate) convergence stacks ($\log(M_{\rm halo}/(M_\odot/h)) \approx 13.02$–$13.18$) and the synthetic kSZ sky templates used to constrain the halo-mass dependence of virial baryon depletion in DESI Legacy Imaging Survey DR9 groups.[^hadzhiyska-2025b][^roper-2026]

## Related

- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy–halo connection model applied to AbacusSummit halos (including `AbacusHOD`)[^salcedo-2024][^hadzhiyska-2025b][^salcedo-2025]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Modeled in AbacusSummit via counts-in-cylinders percolation around HOD-populated halos[^salcedo-2024][^salcedo-2025]
- [Projection Effects](../concepts/projection-effects.md) — Forward-modeled self-consistently alongside [Cluster Richness](../concepts/cluster-richness.md) proxies in AbacusSummit boxes[^salcedo-2024][^salcedo-2025]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Stacked cluster lensing profiles emulated from HOD-populated AbacusSummit realizations[^salcedo-2024][^salcedo-2025]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Probed via AbacusSummit halo light-cone kSZ templates and `AbacusHOD` CMB-lensing mass calibration[^hadzhiyska-2025b][^roper-2026]
- [DES Year 1](../entities/des-y1.md) — Survey whose [redMaPPer](../entities/redmapper.md) abundances and lensing profiles are forward-modeled on AbacusSummit[^salcedo-2024][^salcedo-2025]
- [DESI](../entities/desi.md) — Spectroscopic/photometric target samples whose host halo masses are modeled with AbacusSummit-based HODs[^hadzhiyska-2025b]
- [ACT](../entities/act.md) — CMB experiment whose DR6 lensing and 220 GHz kSZ stacks are interpreted with AbacusSummit models[^hadzhiyska-2025b][^roper-2026]

## Source History

- [roper-2026](../sources/roper-2026.md) — Uses an all-sky AbacusSummit halo light-cone catalog to generate synthetic kSZ template skies with photo-$z$ errors, [Redshift-Space Distortions](../concepts/redshift-space-distortions.md), and survey masks.[^roper-2026]
- [hadzhiyska-2025b](../sources/hadzhiyska-2025b.md) — Uses an AbacusSummit-based five-parameter HOD (`AbacusHOD`) to calibrate [DESI](../entities/desi.md) LRG and BGS host halo masses from [ACT](../entities/act.md) DR6 CMB lensing stacks.[^hadzhiyska-2025b]
- [salcedo-2025](../sources/salcedo-2025.md) — Uses 53 AbacusSummit simulations ($L_{\mathrm{box}} = 2.0 \, h^{-1} \, \mathrm{Gpc}$, $N_{\mathrm{part}} = 6192^3$) for simulation-based cosmological inference from [DES Year 1](../entities/des-y1.md) clusters down to $\lambda \geq 10$.[^salcedo-2025]
- [salcedo-2024](../sources/salcedo-2024.md) — Populates cleaned **CompaSO** (`entities/compaso`, candidate) halos in six [Planck](../entities/planck.md)-cosmology AbacusSummit realizations to resolve the $5.6\sigma$ [DES Year 1](../entities/des-y1.md) cluster tension with [Planck](../entities/planck.md).[^salcedo-2024]

[^hadzhiyska-2025b]: Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing. human:hadzhiyska-boryana. 2025.
[^roper-2026]: Mass dependence of halo baryon fractions from the kinetic Sunyaev-Zeldovich effect. human:roper-finn-a. 2026.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. human:salcedo-andres-n. 2024.
[^salcedo-2025]: Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling. human:salcedo-andres-n. 2025.
