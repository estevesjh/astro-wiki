---
type: Entity
title: "CLOUDY"
description: "Photoionization code used to pre-compute radiative cooling and heating rate tables for cosmological hydrodynamical simulations and to perform photoionization analysis of ionized gas in galaxy surveys."
tags: ["code", "baryonic-feedback"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:44Z }
sources:
  - id: "barnes-2017"
    resource: "../sources/barnes-2017.md"
    title: "The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies"
    author: "human:barnes-david-j"
    last_modified: 2017-01-01T00:00:00Z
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
  - id: "crain-2015"
    resource: "../sources/crain-2015.md"
    title: "The EAGLE simulations of galaxy formation: calibration of subgrid physics and model variations"
    author: "human:crain-robert-a"
    last_modified: 2015-01-01T00:00:00Z
  - id: "kravtsov-2006"
    resource: "../sources/kravtsov-2006.md"
    title: "A New Robust Low-Scatter X-Ray Mass Indicator for Clusters of Galaxies"
    author: "human:kravtsov-andrey-v"
    last_modified: 2006-01-01T00:00:00Z
  - id: "kugel-2023"
    resource: "../sources/kugel-2023.md"
    title: "FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning"
    author: "human:kugel-roi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "le-brun-2014"
    resource: "../sources/le-brun-2014.md"
    title: "Towards a realistic population of simulated galaxy groups and clusters"
    author: "human:le-brun-amandine-m-c"
    last_modified: 2014-01-01T00:00:00Z
  - id: "mccarthy-2011"
    resource: "../sources/mccarthy-2011.md"
    title: "Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters"
    author: "human:mccarthy-i-g"
    last_modified: 2011-01-01T00:00:00Z
  - id: "nagai-2007"
    resource: "../sources/nagai-2007.md"
    title: "Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium"
    author: "human:nagai-daisuke"
    last_modified: 2007-01-01T00:00:00Z
  - id: "poggianti-2017"
    resource: "../sources/poggianti-2017.md"
    title: "GASP. I. Gas Stripping Phenomena in Galaxies with MUSE"
    author: "human:poggianti-bianca-m"
    last_modified: 2017-01-01T00:00:00Z
  - id: "van-daalen-2011"
    resource: "../sources/van-daalen-2011.md"
    title: "The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology"
    author: "human:van-daalen-marcel-p"
    last_modified: 2011-01-01T00:00:00Z
---

# CLOUDY

## Overview
CLOUDY is a photoionization and radiative cooling code widely used in cosmological hydrodynamical simulations to pre-compute radiative cooling and heating tables[^kravtsov-2006][^nagai-2007][^kugel-2023]. Across both Eulerian adaptive mesh refinement (AMR) and smoothed particle hydrodynamics (SPH) simulation pipelines, CLOUDY provides metallicity-dependent and element-by-element cooling tables calculated in the presence of the cosmic microwave background (CMB) and UV/X-ray ionizing backgrounds[^nagai-2007][^mccarthy-2011][^crain-2015].

In addition to generating subgrid cooling tables for simulations, CLOUDY is used in observational integral-field spectroscopic (IFS) studies for photoionization analysis of emission-line gas in galaxies[^poggianti-2017].

## Key Facts
- **Subtype:** code
- **Domain:** baryonic physics, radiative cooling, and photoionization modeling[^kravtsov-2006][^poggianti-2017]
- **Key Specifications:** Cited at version 96b4 in Eulerian AMR cluster simulations[^kravtsov-2006][^nagai-2007] and version 07.02 in [EAGLE](../entities/eagle.md) and **C-EAGLE simulations** (`entities/c-eagle`, candidate)[^crain-2015][^barnes-2017]; tabulates element-by-element radiative cooling and heating rates for 11 elements (H, He, C, N, O, Ne, Mg, Si, S, Ca, Fe) in the presence of the CMB and UV/X-ray background[^mccarthy-2011][^van-daalen-2011][^crain-2015][^barnes-2017].

## Relevance
CLOUDY provides the radiative cooling physics underlying multiple generations of cosmological hydrodynamical simulations, including **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) cluster runs[^kravtsov-2006][^nagai-2007], [OWLS](../entities/owls.md)[^mccarthy-2011][^van-daalen-2011], **cosmo-OWLS** (`entities/cosmo-owls`, candidate)[^le-brun-2014], [EAGLE](../entities/eagle.md)[^crain-2015], **C-EAGLE simulations** (`entities/c-eagle`, candidate)[^barnes-2017], [Magneticum](../entities/magneticum.md)[^bocquet-2016][^castro-2021], and [FLAMINGO](../entities/flamingo.md)[^kugel-2023]. Through these simulations, its cooling tables underpin studies of intracluster and intragroup medium thermodynamics, X-ray mass proxies, [Baryonic Feedback](../concepts/baryonic-feedback.md) impacts on the matter power spectrum and [Halo Mass Function](../concepts/halo-mass-function.md), and [Cluster Cosmology](../concepts/cluster-cosmology.md) forecasts[^kravtsov-2006][^van-daalen-2011][^bocquet-2016][^castro-2021]. In observational galaxy-evolution studies, CLOUDY supports photoionization diagnostics of stripped gas in the **GASP** (`entities/gasp`, candidate) **VLT/MUSE** (`entities/vlt-muse`, candidate) survey[^poggianti-2017].

## Related
- [FLAMINGO](../entities/flamingo.md) — simulation suite using CLOUDY radiative cooling tables in [SWIFT](../entities/swift.md) runs[^kugel-2023]
- [Magneticum](../entities/magneticum.md) — simulation suite using CLOUDY metallicity-dependent, element-by-element cooling tables in [P-Gadget3](../entities/p-gadget3.md) runs[^bocquet-2016][^castro-2021]
- [EAGLE](../entities/eagle.md) — galaxy formation suite using CLOUDY v07.02 element-by-element radiative cooling and heating tables for 11 species[^crain-2015]
- **C-EAGLE simulations** (`entities/c-eagle`, candidate) — cluster zoom suite using CLOUDY v07.02 radiative cooling tables for 11 elements[^barnes-2017]
- [OWLS](../entities/owls.md) — [GADGET-3](../entities/gadget-3.md) simulation suite using CLOUDY pre-computed 11-element radiative cooling tables[^mccarthy-2011][^van-daalen-2011]
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — [GADGET-3](../entities/gadget-3.md) cluster simulation suite using CLOUDY element-by-element cooling tables[^le-brun-2014]
- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — Eulerian AMR cluster simulations using CLOUDY v96b4 cooling and UV heating tables[^kravtsov-2006][^nagai-2007]
- **GASP** (`entities/gasp`, candidate) — **VLT/MUSE** (`entities/vlt-muse`, candidate) survey using CLOUDY for photoionization analysis alongside **pyqz** (`entities/pyqz`, candidate)[^poggianti-2017]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — radiative cooling from CLOUDY tables is coupled with star formation and feedback prescriptions across hydrodynamical suites[^mccarthy-2011][^crain-2015][^kugel-2023]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — physical process studied in **GASP** (`entities/gasp`, candidate) with CLOUDY photoionization analysis[^poggianti-2017]

## Source History
- [kugel-2023](../sources/kugel-2023.md) — used CLOUDY to compute radiative cooling tables for the [FLAMINGO](../entities/flamingo.md) simulation calibration suite.[^kugel-2023]
- [castro-2021](../sources/castro-2021.md) — used CLOUDY metallicity-dependent cooling tables in [Magneticum](../entities/magneticum.md) simulations of baryonic effects on the halo mass function and bias.[^castro-2021]
- [barnes-2017](../sources/barnes-2017.md) — used CLOUDY v07.02 to tabulate element-by-element radiative cooling rates for 11 elements in **C-EAGLE simulations** (`entities/c-eagle`, candidate).[^barnes-2017]
- [poggianti-2017](../sources/poggianti-2017.md) — used CLOUDY for photoionization analysis in the **GASP** (`entities/gasp`, candidate) **VLT/MUSE** (`entities/vlt-muse`, candidate) survey.[^poggianti-2017]
- [bocquet-2016](../sources/bocquet-2016.md) — used CLOUDY to pre-compute element-by-element radiative cooling rates for [Magneticum](../entities/magneticum.md) halo mass function calibrations.[^bocquet-2016]
- [crain-2015](../sources/crain-2015.md) — used CLOUDY v07.02 to tabulate element-by-element radiative cooling and heating rates for 11 species in [EAGLE](../entities/eagle.md).[^crain-2015]
- [le-brun-2014](../sources/le-brun-2014.md) — used CLOUDY to pre-compute element-by-element radiative cooling tables for **cosmo-OWLS** (`entities/cosmo-owls`, candidate).[^le-brun-2014]
- [van-daalen-2011](../sources/van-daalen-2011.md) — used CLOUDY to pre-compute element-by-element radiative cooling rates for 11 elements in [OWLS](../entities/owls.md) matter power spectrum runs.[^van-daalen-2011]
- [mccarthy-2011](../sources/mccarthy-2011.md) — used CLOUDY to generate pre-computed radiative cooling tables for 11 elements (H, He, C, N, O, Ne, Mg, Si, S, Ca, Fe) in the presence of the CMB and UV/X-ray background for [OWLS](../entities/owls.md).[^mccarthy-2011]
- [nagai-2007](../sources/nagai-2007.md) — used CLOUDY v96b4 for metallicity-dependent radiative cooling and UV background heating tables in **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) cluster simulations.[^nagai-2007]
- [kravtsov-2006](../sources/kravtsov-2006.md) — used CLOUDY v96b4 to tabulate metallicity-dependent cooling and UV heating rates for **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) cluster simulations.[^kravtsov-2006]

[^barnes-2017]: The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies. human:barnes-david-j. 2017.
[^bocquet-2016]: Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology. human:bocquet-sebastian. 2016.
[^castro-2021]: On the impact of baryons on the halo mass function, bias, and cluster cosmology. human:castro-tiago. 2021.
[^crain-2015]: The EAGLE simulations of galaxy formation: calibration of subgrid physics and model variations. human:crain-robert-a. 2015.
[^kravtsov-2006]: A New Robust Low-Scatter X-Ray Mass Indicator for Clusters of Galaxies. human:kravtsov-andrey-v. 2006.
[^kugel-2023]: FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning. human:kugel-roi. 2023.
[^le-brun-2014]: Towards a realistic population of simulated galaxy groups and clusters. human:le-brun-amandine-m-c. 2014.
[^mccarthy-2011]: Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters. human:mccarthy-i-g. 2011.
[^nagai-2007]: Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium. human:nagai-daisuke. 2007.
[^poggianti-2017]: GASP. I. Gas Stripping Phenomena in Galaxies with MUSE. human:poggianti-bianca-m. 2017.
[^van-daalen-2011]: The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology. human:van-daalen-marcel-p. 2011.
