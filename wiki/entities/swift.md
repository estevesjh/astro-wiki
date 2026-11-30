---
type: Entity
title: "SWIFT"
description: "Open-source cosmological gravity and smoothed particle hydrodynamics (SPH) simulation code used to run large-volume hydrodynamical suites such as FLAMINGO and COLIBRE."
tags: ["code", "cosmological-simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:13Z }
sources:
  - id: "davies-2026"
    resource: "../sources/davies-2026.md"
    title: "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations"
    author: "human:davies-jonathan-j"
    last_modified: 2026-01-01T00:00:00Z
  - id: "kugel-2023"
    resource: "../sources/kugel-2023.md"
    title: "FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning"
    author: "human:kugel-roi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
---

# SWIFT

## Overview

SWIFT is an open-source N-body gravity and hydrodynamics solver used to execute large-volume cosmological hydrodynamical simulations for large-scale structure and galaxy formation studies.[^schaye-2023][^kugel-2023] Using the SPHENIX smoothed particle hydrodynamics (SPH) scheme, SWIFT serves as the core simulation code for both the [FLAMINGO](../entities/flamingo.md) project and the **COLIBRE** (`entities/colibre`, candidate) simulation suite.[^kugel-2023][^davies-2026]

In [FLAMINGO](../entities/flamingo.md), SWIFT evolves 3-fluid initial conditions comprising cold dark matter (CDM), baryons, and massive neutrinos modeled with the $\delta f$ particle method to reduce shot noise, while generating on-the-fly full-sky lightcones and **HEALPix** (`entities/healpix`, candidate) maps for gravitational lensing, X-ray emission, thermal and kinematic Sunyaev-Zel'dovich effects (SZE), and dispersion measures for up to eight observers.[^schaye-2023] In **COLIBRE** (`entities/colibre`, candidate), SWIFT with SPHENIX is paired with the `chimes` non-equilibrium chemical network and a dust grain evolution model to resolve a cold, multiphase interstellar medium (ISM) down to $\approx 10\ {\rm K}$ alongside updated supernova and active galactic nuclei (AGN) feedback prescriptions.[^davies-2026]

## Key Facts

- **Subtype:** code[^schaye-2023]
- **Domain:** Cosmological hydrodynamical simulations and large-scale structure[^schaye-2023]
- **Key Specifications:** Open-source gravity and SPHENIX SPH solver supporting 3-fluid CDM/baryon/$\delta f$-neutrino initial conditions, on-the-fly full-sky lightcones and **HEALPix** (`entities/healpix`, candidate) maps, machine-learning subgrid calibration via `swift-emulator` on 32-run Latin hypercubes across resolutions spanning a factor of 64 in particle mass (`m10` to `m8` in [FLAMINGO](../entities/flamingo.md)), and volumes up to $(1~\mathrm{Gpc})^3$ in [FLAMINGO](../entities/flamingo.md) and $400\ {\rm cMpc}$ (`m7` to `m5`) in **COLIBRE** (`entities/colibre`, candidate).[^schaye-2023][^kugel-2023][^davies-2026]

## Relevance

SWIFT enables self-consistent hydrodynamical modeling across cosmological volumes large enough to calibrate and test [Baryonic Feedback](../concepts/baryonic-feedback.md) prescriptions against galaxy survey and cluster observables.[^schaye-2023][^kugel-2023] Through [FLAMINGO](../entities/flamingo.md), SWIFT simulations quantify baryonic suppression of the [Halo Mass Function](../concepts/halo-mass-function.md) and matter power spectrum by up to $\approx 20\%$ relative to matched dark-matter-only runs, and calibrate thermal and kinetic jet AGN feedback models against [GAMA](../entities/gama.md) stellar mass functions and X-ray/weak-lensing cluster gas fractions while accounting for [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md).[^schaye-2023][^kugel-2023] Through **COLIBRE** (`entities/colibre`, candidate), SWIFT further extends feedback comparisons across halo masses against [Chandra](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), and [eROSITA](../entities/erosita.md) group and cluster gas fraction measurements.[^davies-2026]

## Related

- [FLAMINGO](../entities/flamingo.md) — Large-volume cosmological hydrodynamical simulation suite executed with SWIFT and calibrated with `swift-emulator`[^schaye-2023][^kugel-2023]
- **COLIBRE** (`entities/colibre`, candidate) — Successor cosmological hydrodynamical simulation suite to **EAGLE** (`entities/eagle`, candidate) run with SWIFT and SPHENIX[^davies-2026]
- [DES Y3](../entities/des-y3.md) — Provides the fiducial `3x2pt + all` $\Lambda$CDM cosmology adopted by SWIFT runs in both [FLAMINGO](../entities/flamingo.md) and **COLIBRE** (`entities/colibre`, candidate)[^kugel-2023][^davies-2026]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Subgrid stellar and AGN feedback physics calibrated and varied in SWIFT simulations[^kugel-2023][^schaye-2023][^davies-2026]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Suppressed by up to $\approx 20\%$ by baryonic feedback in SWIFT-based [FLAMINGO](../entities/flamingo.md) simulations[^schaye-2023]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Application domain of SWIFT's on-the-fly lightcones, SZE/X-ray maps, and calibrated cluster gas fractions[^schaye-2023][^kugel-2023]
- **Galaxy Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) — Primary $z=0$ observable used to calibrate SWIFT subgrid feedback parameters in [FLAMINGO](../entities/flamingo.md) and **COLIBRE** (`entities/colibre`, candidate)[^kugel-2023][^davies-2026]

## Source History

- [davies-2026](../sources/davies-2026.md) — Runs the **COLIBRE** (`entities/colibre`, candidate) simulations using SWIFT and SPHENIX with `chimes` ISM chemistry and updated thermal and hybrid jet AGN feedback models to predict the $f_{\rm gas}^{200}$–$M_{200}$ relation.[^davies-2026]
- [kugel-2023](../sources/kugel-2023.md) — Calibrates stellar and AGN feedback subgrid parameters for SWIFT/SPHENIX simulations in [FLAMINGO](../entities/flamingo.md) across three mass resolutions using Gaussian process emulators on 32-run Latin hypercubes.[^kugel-2023]
- [schaye-2023](../sources/schaye-2023.md) — Introduces [FLAMINGO](../entities/flamingo.md) executed with the open-source SWIFT gravity and hydrodynamics solver, including 3-fluid massive neutrino initial conditions and on-the-fly full-sky lightcones.[^schaye-2023]

[^davies-2026]: The influence of feedback on the baryonic content of haloes in the COLIBRE simulations. human:davies-jonathan-j. 2026.
[^kugel-2023]: FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning. human:kugel-roi. 2023.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. human:schaye-joop. 2023.
