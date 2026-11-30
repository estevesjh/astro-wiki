---
type: Entity
title: "monofonIC"
description: "Initial-conditions generator used to produce starting particle distributions—including massive-neutrino implementations—for cosmological N-body and hydrodynamical simulations."
tags: ["code", "cosmological-simulations"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:41:29Z }
sources:
  - id: "davies-2026"
    resource: "../sources/davies-2026.md"
    title: "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations"
    author: "human:davies-jonathan-j"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2023"
    resource: "../sources/euclid-2023.md"
    title: "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2024c"
    resource: "../sources/euclid-2024c.md"
    title: "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "kugel-2023"
    resource: "../sources/kugel-2023.md"
    title: "FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning"
    author: "human:kugel-roi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "mccarthy-2025"
    resource: "../sources/mccarthy-2025.md"
    title: "FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure"
    author: "human:mccarthy-ian-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "mcdonald-2026"
    resource: "../sources/mcdonald-2026.md"
    title: "The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure"
    author: "human:mcdonald-william"
    last_modified: 2026-01-01T00:00:00Z
---

# monofonIC

## Overview

`monofonIC` (also written `MONOFONIC`) is a cosmological initial-conditions generator used to initialize large-volume $N$-body and smoothed-particle hydrodynamics (SPH) simulations.[^davies-2026][^euclid-2026][^euclid-2024c][^euclid-2023][^kugel-2023] Across the simulations in this wiki, it provides the starting density and velocity fields for both dark-matter-only suites and full-physics hydrodynamical runs, including extensions modified to treat massive neutrinos.[^kugel-2023][^mccarthy-2025]

In hydrodynamical galaxy-formation and large-scale structure projects, `monofonIC` is paired with the [SWIFT](../entities/swift.md) simulation code to initialize [FLAMINGO](../entities/flamingo.md) and **COLIBRE simulations** (`entities/colibre`, candidate).[^davies-2026][^mcdonald-2026][^kugel-2023] In dark-matter-only calibration work for [Euclid](../entities/euclid.md), it supplies initial conditions for high-resolution $N$-body suites such as **PICCOLO** (`entities/piccolo`, candidate).[^euclid-2026][^euclid-2024c][^euclid-2023]

## Key Facts

- **Subtype:** code
- **Domain:** Cosmological $N$-body and hydrodynamical simulations[^davies-2026][^euclid-2026][^kugel-2023]
- **Key Specifications:** Generates cosmological initial conditions (for example starting at $z=63$ in **COLIBRE simulations** (`entities/colibre`, candidate));[^davies-2026] supports massive-neutrino extensions, including the $\delta f$ neutrino implementation used in [FLAMINGO](../entities/flamingo.md);[^mccarthy-2025][^kugel-2023] used to initialize $4 \times 2560^3$ particles in a $1290\,h^{-1}\,\mathrm{Mpc}$ box for **PICCOLO** (`entities/piccolo`, candidate).[^euclid-2026]

## Relevance

`monofonIC` underpins the initial setups of several flagship simulation suites used to calibrate cosmological probes and test [Baryonic Feedback](../concepts/baryonic-feedback.md).[^davies-2026][^mcdonald-2026][^mccarthy-2025][^kugel-2023] In [FLAMINGO](../entities/flamingo.md), its massive-neutrino modifications enable $(1\,\mathrm{Gpc})^3$ hydrodynamical runs across `D3A`, `Planck`, `PlanckNu0p24Fix`, `PlanckNu0p48Fix`, and `LS8` cosmologies that are compared against kinetic Sunyaev–Zel'dovich, galaxy–galaxy lensing, and soft X-ray–cosmic-shear cross-correlation data.[^mcdonald-2026][^mccarthy-2025][^kugel-2023] In **COLIBRE simulations** (`entities/colibre`, candidate), it provides the $z=63$ starting conditions for studying halo gas mass fractions across fiducial thermal and hybrid AGN feedback models.[^davies-2026]

Within [Euclid](../entities/euclid.md) cluster-cosmology preparation, `monofonIC` supports the $N$-body simulation infrastructure used to calibrate the [Halo Mass Function](../concepts/halo-mass-function.md) and halo linear bias in $\Lambda(\nu)$CDM cosmologies, as well as the **PICCOLO** (`entities/piccolo`, candidate) simulations used by **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) to forward-model [Optical Selection Bias](../concepts/optical-selection-bias.md).[^euclid-2026][^euclid-2024c][^euclid-2023]

## Related

- [FLAMINGO](../entities/flamingo.md) — Cosmological hydrodynamical simulation suite initialized with `monofonIC` across massive-neutrino and feedback variations[^mcdonald-2026][^mccarthy-2025][^kugel-2023]
- [SWIFT](../entities/swift.md) — $N$-body and SPHENIX SPH simulation code run from `monofonIC` initial conditions in [FLAMINGO](../entities/flamingo.md) and **COLIBRE simulations** (`entities/colibre`, candidate)[^davies-2026][^mcdonald-2026][^kugel-2023]
- **COLIBRE simulations** (`entities/colibre`, candidate) — Cosmological hydrodynamical suite initialized by `monofonIC` at $z=63$[^davies-2026]
- **PICCOLO** (`entities/piccolo`, candidate) — $N$-body suite evolved with `OpenGadget3` from `monofonIC` initial conditions for [Euclid](../entities/euclid.md) calibrations[^euclid-2026][^euclid-2023]
- [Euclid](../entities/euclid.md) — Survey whose [Halo Mass Function](../concepts/halo-mass-function.md), halo linear bias, and [Optical Selection Bias](../concepts/optical-selection-bias.md) calibrations use simulations initialized with `monofonIC`[^euclid-2026][^euclid-2024c][^euclid-2023]
- **MUSIC** (`entities/music`, candidate) — Initial-conditions code acknowledged alongside `monofonIC` in [Euclid](../entities/euclid.md) halo mass function simulation setups[^euclid-2023]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Feedback physics constrained using [FLAMINGO](../entities/flamingo.md) and **COLIBRE simulations** (`entities/colibre`, candidate) initialized with `monofonIC`[^davies-2026][^mcdonald-2026][^mccarthy-2025]

## Source History

- [davies-2026](../sources/davies-2026.md) — Used `monofonIC` to generate $z=63$ initial conditions for the **COLIBRE simulations** (`entities/colibre`, candidate) run with [SWIFT](../entities/swift.md).[^davies-2026]
- [euclid-2026](../sources/euclid-2026.md) — Evolved `monofonIC` initial conditions with `OpenGadget3` for the **PICCOLO** (`entities/piccolo`, candidate) $N$-body suite ($4 \times 2560^3$ particles in a $1290\,h^{-1}\,\mathrm{Mpc}$ box) in `C0` and `C1` cosmologies.[^euclid-2026]
- [mcdonald-2026](../sources/mcdonald-2026.md) — Used `monofonIC` as the initial-conditions generator for [FLAMINGO](../entities/flamingo.md) `L1_m9` simulations and full-sky lightcones.[^mcdonald-2026]
- [mccarthy-2025](../sources/mccarthy-2025.md) — Used `monofonIC` with a $\delta f$ neutrino implementation to initialize [FLAMINGO](../entities/flamingo.md) simulations.[^mccarthy-2025]
- [euclid-2024c](../sources/euclid-2024c.md) — Acknowledged `MONOFONIC` for supporting the simulation setup used to calibrate halo linear bias in $\Lambda$CDM and $\Lambda(\nu)$CDM cosmologies for [Euclid](../entities/euclid.md).[^euclid-2024c]
- [euclid-2023](../sources/euclid-2023.md) — Acknowledged `MONOFONIC` alongside **PKDGRAV3** (`entities/pkdgrav3`, candidate) and **MUSIC** (`entities/music`, candidate) for simulation setup in [Euclid](../entities/euclid.md) [Halo Mass Function](../concepts/halo-mass-function.md) calibration.[^euclid-2023]
- [kugel-2023](../sources/kugel-2023.md) — Used `monofonIC` modified for massive neutrinos to generate initial conditions for [FLAMINGO](../entities/flamingo.md).[^kugel-2023]

[^davies-2026]: The influence of feedback on the baryonic content of haloes in the COLIBRE simulations. human:davies-jonathan-j. 2026.
[^euclid-2023]: Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies. human:euclid-collaboration. 2023.
[^euclid-2024c]: Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies. human:euclid-collaboration. 2024.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. human:euclid-collaboration. 2026.
[^kugel-2023]: FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning. human:kugel-roi. 2023.
[^mccarthy-2025]: FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure. human:mccarthy-ian-g. 2025.
[^mcdonald-2026]: The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure. human:mcdonald-william. 2026.
