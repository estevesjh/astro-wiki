---
type: Entity
title: "FABLE"
description: "X-ray-calibrated cosmological hydrodynamical simulation suite in a (100 h^-1 Mpc)^3 volume combining thermal and kinetic AGN feedback."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:39Z }
sources:
  - id: "bigwood-2026"
    resource: "../sources/bigwood-2026.md"
    title: "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT"
    author: "human:bigwood-leah"
    last_modified: 2026-01-01T00:00:00Z
  - id: "donnari-2021b"
    resource: "../sources/donnari-2021b.md"
    title: "Quenched fractions in the IllustrisTNG simulations: comparison with observations and other theoretical models"
    author: "human:donnari-martina"
    last_modified: 2021-01-01T00:00:00Z
  - id: "mccarthy-2025"
    resource: "../sources/mccarthy-2025.md"
    title: "FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure"
    author: "human:mccarthy-ian-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "siegel-2026b"
    resource: "../sources/siegel-2026b.md"
    title: "The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing"
    author: "human:siegel-jared"
    last_modified: 2026-01-01T00:00:00Z
---

# FABLE

## Overview

FABLE (along with its companion variant **XFABLE** (`entities/xfable`, candidate)) is an X-ray-calibrated cosmological hydrodynamical simulation suite.[^mccarthy-2025][^bigwood-2026] It models a $(100~h^{-1}\,\mathrm{Mpc})^3$ cosmological volume in a [Planck](../entities/planck.md) 2018 cosmology, incorporating both thermal and kinetic active galactic nuclei (AGN) feedback.[^bigwood-2026]

## Key Facts

- **Subtype:** simulation[^bigwood-2026][^mccarthy-2025]
- **Domain:** Cosmology, baryonic feedback, and galaxy evolution[^bigwood-2026][^mccarthy-2025][^donnari-2021b]
- **Key Specifications:** $(100~h^{-1}\,\mathrm{Mpc})^3$ box volume, [Planck](../entities/planck.md) 2018 cosmology, X-ray calibration, and combined thermal and kinetic AGN feedback (with the related **XFABLE** (`entities/xfable`, candidate) variant).[^bigwood-2026][^mccarthy-2025][^siegel-2026b]

## Relevance

Within this wiki, FABLE and **XFABLE** (`entities/xfable`, candidate) serve as key benchmarks for testing [Baryonic Feedback](../concepts/baryonic-feedback.md) models against kinetic [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) (kSZ) and multiwavelength probes.[^bigwood-2026][^siegel-2026b][^mccarthy-2025] In [bigwood-2026](../sources/bigwood-2026.md), FABLE and **XFABLE** (`entities/xfable`, candidate) are included in the systematic comparison of stacked kSZ predictions against [DESI](../entities/desi.md) Y1 + [ACT](../entities/act.md) measurements alongside [FLAMINGO](../entities/flamingo.md), **ANTILLES** (`entities/antilles`, candidate), [BAHAMAS](../entities/bahamas.md), and [SIMBA](../entities/simba.md), showing that fiducial AGN feedback models are disfavoured at $>3\sigma$ while strong-feedback variants and [SIMBA](../entities/simba.md) agree within $<2\sigma$.[^bigwood-2026]

In [siegel-2026b](../sources/siegel-2026b.md), FABLE and **XFABLE** (`entities/xfable`, candidate) are used for velocity reconstruction benchmarking and feedback comparison alongside [AbacusSummit](../entities/abacussummit.md), [FLAMINGO](../entities/flamingo.md), [BAHAMAS](../entities/bahamas.md), and [SIMBA](../entities/simba.md) in a joint analysis of [eROSITA](../entities/erosita.md) and [HSC](../entities/hsc.md)–[XXL](../entities/xxl.md) X-ray gas mass fractions, [SDSS](../entities/sdss.md)/[DESI](../entities/desi.md) + [ACT](../entities/act.md)/[Planck](../entities/planck.md) kSZ profiles, and [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md).[^siegel-2026b] FABLE is also referenced in comparative studies of [Galaxy Quenching](../concepts/galaxy-quenching.md) across cosmological hydrodynamical simulations.[^donnari-2021b]

## Related

- **XFABLE** (`entities/xfable`, candidate) — companion variant compared alongside FABLE in kSZ and feedback studies[^bigwood-2026][^siegel-2026b]
- [FLAMINGO](../entities/flamingo.md) — larger-volume hydrodynamical simulation suite compared with FABLE in kSZ and feedback benchmarks[^bigwood-2026][^siegel-2026b][^mccarthy-2025]
- [BAHAMAS](../entities/bahamas.md) — precursor X-ray-calibrated cosmological hydrodynamical simulation suite[^mccarthy-2025]
- [SIMBA](../entities/simba.md) — cosmological hydrodynamical simulation compared alongside FABLE in kSZ and quenching studies[^bigwood-2026][^siegel-2026b][^donnari-2021b]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN-driven gas expulsion modeled by FABLE's thermal and kinetic feedback[^bigwood-2026][^siegel-2026b]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — kinetic SZ observable used to test FABLE feedback predictions[^bigwood-2026][^siegel-2026b]

## Source History

- [bigwood-2026](../sources/bigwood-2026.md) — compares $(100~h^{-1}\,\mathrm{Mpc})^3$ FABLE and **XFABLE** (`entities/xfable`, candidate) runs ([Planck](../entities/planck.md) 2018 cosmology, thermal and kinetic AGN feedback) against [DESI](../entities/desi.md) Y1 + [ACT](../entities/act.md) stacked kSZ measurements[^bigwood-2026]
- [siegel-2026b](../sources/siegel-2026b.md) — uses FABLE and **XFABLE** (`entities/xfable`, candidate) for velocity reconstruction benchmarking and feedback comparison against X-ray gas fractions, kSZ profiles, and galaxy–galaxy lensing[^siegel-2026b]
- [mccarthy-2025](../sources/mccarthy-2025.md) — cites FABLE as an X-ray-calibrated cosmological hydrodynamical simulation suite[^mccarthy-2025]
- [donnari-2021b](../sources/donnari-2021b.md) — references FABLE in a comparative study of galaxy quenched fractions across hydrodynamical simulations[^donnari-2021b]

[^bigwood-2026]: The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT. human:bigwood-leah. 2026.
[^donnari-2021b]: Quenched fractions in the IllustrisTNG simulations: comparison with observations and other theoretical models. human:donnari-martina. 2021.
[^mccarthy-2025]: FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure. human:mccarthy-ian-g. 2025.
[^siegel-2026b]: The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing. human:siegel-jared. 2026.
