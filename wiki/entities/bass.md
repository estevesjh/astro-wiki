---
type: Entity
title: "Beijing-Arizona Sky Survey (BASS)"
description: "Optical g- and r-band imaging survey of the northern Galactic cap conducted on the 2.3 m Bok Telescope as a core component of the DESI Legacy Imaging Surveys."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:15Z }
sources:
  - id: "bulbul-2024"
    resource: "../sources/bulbul-2024.md"
    title: "The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere"
    author: "human:bulbul-e"
    last_modified: 2024-01-01T00:00:00Z
  - id: "dey-2019"
    resource: "../sources/dey-2019.md"
    title: "Overview of the DESI Legacy Imaging Surveys"
    author: "human:dey-arjun"
    last_modified: 2019-01-01T00:00:00Z
  - id: "hadzhiyska-2025a"
    resource: "../sources/hadzhiyska-2025a.md"
    title: "Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies"
    author: "human:hadzhiyska-b"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sailer-2025"
    resource: "../sources/sailer-2025.md"
    title: "Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6"
    author: "human:sailer-noah"
    last_modified: 2025-01-01T00:00:00Z
  - id: "wen-2024"
    resource: "../sources/wen-2024.md"
    title: "A Catalog of 1.58 Million Clusters of Galaxies Identified from the DESI Legacy Imaging Surveys"
    author: "human:wen-z-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "yang-2021"
    resource: "../sources/yang-2021.md"
    title: "An Extended Halo-based Group/Cluster Finder: Application to the DESI Legacy Imaging Surveys DR8"
    author: "human:yang-xiaohu"
    last_modified: 2021-01-01T00:00:00Z
  - id: "zhou-2023a"
    resource: "../sources/zhou-2023a.md"
    title: "Target Selection and Validation of DESI Luminous Red Galaxies"
    author: "human:zhou-rongpu"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zou-2022"
    resource: "../sources/zou-2022.md"
    title: "Photometric Redshifts and Galaxy Clusters for DES DR2, DESI DR9, and HSC-SSP PDR3 Data"
    author: "human:zou-hu"
    last_modified: 2022-01-01T00:00:00Z
---

# Beijing-Arizona Sky Survey (BASS)

## Overview
The Beijing-Arizona Sky Survey (BASS) is a public optical imaging survey providing $g$- and $r$-band observations across the northern Galactic cap ($\delta \gtrsim 32^\circ$) as one of three optical components of the [DESI](../entities/desi.md) Legacy Imaging Surveys.[^dey-2019][^zhou-2023a][^wen-2024] Carried out with the 90Prime camera on the University of Arizona Steward Observatory 2.3 m (90-inch) Bart Bok Telescope at Kitt Peak National Observatory (KPNO), BASS pairs with the **Mayall z-band Legacy Survey (MzLS)** (`entities/mzls`, candidate) in the northern hemisphere and the [Dark Energy Camera Legacy Survey (DECaLS)](../entities/decals.md) in the southern and equatorial sky to jointly map $\approx 14,000\,\mathrm{deg}^2$ of the extragalactic sky in $g$, $r$, and $z$.[^dey-2019][^zhou-2023a] Together with mid-infrared forced photometry from [WISE](../entities/wise.md) modeled consistently via **The Tractor** (`entities/tractor`, candidate), BASS forms the northern optical foundation of the Legacy Surveys data releases (DR8, DR9, and DR10) used for [DESI](../entities/desi.md) spectroscopic target selection and wide-field cosmological analyses.[^dey-2019][^yang-2021][^zhou-2023a][^wen-2024]

## Key Facts
- **Subtype:** survey[^dey-2019]
- **Domain:** cosmology / wide-field optical imaging[^dey-2019]
- **Key Specifications:** Optical $g$- and $r$-band imaging conducted with the 90Prime camera on the 2.3 m Bok Telescope at KPNO over the northern footprint ($\mathrm{Dec.} \ge 32^\circ$); paired with **MzLS** (`entities/mzls`, candidate) $z$-band imaging, the northern Legacy Surveys footprint reaches depths of $g = 24.0$, $r = 23.5$, and $z_{\rm m} = 22.9$.[^dey-2019][^zhou-2023a][^wen-2024]

## Relevance
BASS provides the northern optical ($g, r$) photometry essential for uniform, wide-area galaxy and cluster catalogs across the [DESI](../entities/desi.md) Legacy Imaging Surveys.[^dey-2019][^zhou-2023a] Its imaging underpins [DESI](../entities/desi.md) Luminous Red Galaxy (LRG) target selection in DR9[^zhou-2023a], large-scale [Photometric Redshifts](../concepts/photometric-redshifts.md) and stellar-mass catalogs[^zou-2022], and optical galaxy group and cluster catalogs spanning DR8 through DR10.[^yang-2021][^zou-2022][^wen-2024] Beyond pure optical catalogs, BASS imaging enables multi-probe cosmology through optical confirmation of [SRG/eROSITA](../entities/erosita.md) eRASS1 X-ray clusters[^bulbul-2024], tomographic LRG $\times$ [CMB Lensing](../concepts/cmb-lensing.md) cross-correlations with [Planck](../entities/planck.md) PR4 and [ACT](../entities/act.md) DR6[^sailer-2025], and $13\sigma$ stacked kinematic Sunyaev-Zel'dovich constraints on [Baryonic Feedback](../concepts/baryonic-feedback.md) using [ACT](../entities/act.md) DR6 and [DESI](../entities/desi.md) photometric LRGs.[^hadzhiyska-2025a]

## Related
- [DESI](../entities/desi.md) — Primary spectroscopic survey whose target selection relies on BASS and the Legacy Imaging Surveys.[^dey-2019][^zhou-2023a]
- **Mayall z-band Legacy Survey (MzLS)** (`entities/mzls`, candidate) — Companion northern Legacy Surveys project supplying $z$-band imaging over the same $\delta \gtrsim 32^\circ$ footprint.[^dey-2019][^zhou-2023a][^wen-2024]
- [DECaLS](../entities/decals.md) — Southern and equatorial ($\delta < 32^\circ$) $grz$ imaging counterpart in the [DESI](../entities/desi.md) Legacy Imaging Surveys.[^dey-2019][^wen-2024]
- [WISE](../entities/wise.md) — Mid-infrared ($W1, W2$) imaging combined with BASS optical data via forced photometry.[^dey-2019][^zhou-2023a]
- **The Tractor** (`entities/tractor`, candidate) — Forward-modeling inference code used to measure consistent optical and [WISE](../entities/wise.md) fluxes across BASS and companion surveys.[^dey-2019][^yang-2021]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Derived across Legacy Surveys DR8–DR10 using BASS $g,r$ photometry alongside MzLS, [DECaLS](../entities/decals.md), and [WISE](../entities/wise.md).[^yang-2021][^zou-2022][^wen-2024]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Supported via optical cluster/group finding and optical confirmation of [SRG/eROSITA](../entities/erosita.md) X-ray clusters.[^yang-2021][^bulbul-2024][^wen-2024]

## Source History
- [hadzhiyska-2025a](../sources/hadzhiyska-2025a.md) — Uses DESI DR9/DR10 photometric LRG catalogs built from parent Legacy Imaging Surveys including BASS for $13\sigma$ kSZ baryonic feedback constraints with [ACT](../entities/act.md) DR6.[^hadzhiyska-2025a]
- [sailer-2025](../sources/sailer-2025.md) — Uses the Legacy Survey DR9 Main LRG sample (including BASS northern optical imaging) for tomographic cross-correlation with [Planck](../entities/planck.md) PR4 and [ACT](../entities/act.md) DR6 CMB lensing.[^sailer-2025]
- [bulbul-2024](../sources/bulbul-2024.md) — Uses BASS northern optical imaging in DESI Legacy Surveys DR9/DR10 for optical confirmation of [SRG/eROSITA](../entities/erosita.md) eRASS1 galaxy clusters and groups.[^bulbul-2024]
- [wen-2024](../sources/wen-2024.md) — Incorporates BASS ($\mathrm{Dec.} \ge 32^\circ$, $g=24.0$, $r=23.5$) within DESI Legacy Imaging Surveys DR9/DR10 to identify 1.58 million galaxy clusters up to $z \sim 1.5$.[^wen-2024]
- [zhou-2023a](../sources/zhou-2023a.md) — Details BASS Bok 90Prime $g, r$ imaging ($\delta > \sim 32^\circ$) in Legacy Imaging Surveys DR9 for [DESI](../entities/desi.md) LRG target selection and validation.[^zhou-2023a]
- [zou-2022](../sources/zou-2022.md) — Uses DESI DR9 imaging combining BASS, **MzLS** (`entities/mzls`, candidate), [DECaLS](../entities/decals.md), and [WISE](../entities/wise.md) to produce photo-$z$, stellar mass, and cluster catalogs for 320,060,206 galaxies.[^zou-2022]
- [yang-2021](../sources/yang-2021.md) — Applies an extended halo-based group finder to 129.35 million galaxies in Legacy Imaging Surveys DR8 compiled from BASS, **MzLS** (`entities/mzls`, candidate), [DECaLS](../entities/decals.md), [DES](../entities/des.md), and [WISE](../entities/wise.md).[^yang-2021]
- [dey-2019](../sources/dey-2019.md) — Overview paper introducing BASS on the KPNO 2.3 m Bok Telescope as the northern $g/r$ component of the [DESI](../entities/desi.md) Legacy Imaging Surveys.[^dey-2019]

[^bulbul-2024]: The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere. human:bulbul-e. 2024.
[^dey-2019]: Overview of the DESI Legacy Imaging Surveys. human:dey-arjun. 2019.
[^hadzhiyska-2025a]: Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies. human:hadzhiyska-b. 2025.
[^sailer-2025]: Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6. human:sailer-noah. 2025.
[^wen-2024]: A Catalog of 1.58 Million Clusters of Galaxies Identified from the DESI Legacy Imaging Surveys. human:wen-z-l. 2024.
[^yang-2021]: An Extended Halo-based Group/Cluster Finder: Application to the DESI Legacy Imaging Surveys DR8. human:yang-xiaohu. 2021.
[^zhou-2023a]: Target Selection and Validation of DESI Luminous Red Galaxies. human:zhou-rongpu. 2023.
[^zou-2022]: Photometric Redshifts and Galaxy Clusters for DES DR2, DESI DR9, and HSC-SSP PDR3 Data. human:zou-hu. 2022.
