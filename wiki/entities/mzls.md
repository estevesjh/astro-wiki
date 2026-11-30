---
type: Entity
title: "Mayall z-band Legacy Survey (MzLS)"
description: "Northern hemisphere z-band optical imaging survey conducted on the Mayall 4m telescope as a core component of the DESI Legacy Imaging Surveys."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:34Z }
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

# Mayall z-band Legacy Survey (MzLS)

## Overview

The **Mayall z-band Legacy Survey (MzLS)** is a public optical imaging survey conducted in the $z$ band on the Mayall 4m telescope at Kitt Peak National Observatory (KPNO) using the Mosaic-3 camera.[^dey-2019][^zhou-2023a] Alongside **BASS (Beijing-Arizona Sky Survey)** (`entities/bass`, candidate)—which provides $g$- and $r$-band imaging from the Bok 2.3m telescope in the northern Galactic cap—and the southern [DECaLS](../entities/decals.md) project on the Blanco telescope, MzLS forms one of the three optical imaging pillars of the [DESI](../entities/desi.md) Legacy Imaging Surveys.[^dey-2019][^zhou-2023a]

Together, DECaLS, BASS, and MzLS map $\approx 14,000\,\mathrm{deg}^2$ of the northern-accessible extragalactic sky in $g$, $r$, and $z$ optical bands, combined with mid-infrared forced photometry from [WISE](../entities/wise.md), primarily to select spectroscopic targets for [DESI](../entities/desi.md).[^dey-2019] Within this footprint, MzLS and BASS supply the northern hemisphere coverage ($\mathrm{Dec.} \ge 32^\circ$), complementing DECaLS and [DES](../entities/des.md) imaging in the south ($\mathrm{Dec.} < 32^\circ$).[^wen-2024][^zhou-2023a]

## Key Facts

- **Subtype:** survey
- **Domain:** Optical wide-field imaging / observational cosmology[^dey-2019]
- **Telescope & Instrument:** Mayall 4m telescope at Kitt Peak National Observatory (KPNO) with the Mosaic-3 camera[^dey-2019][^zhou-2023a]
- **Bandpass & Footprint:** $z$-band optical imaging in the northern hemisphere ($\mathrm{Dec.} \ge 32^\circ$), pairing with $g$- and $r$-band imaging from **BASS** (`entities/bass`, candidate) across the northern Galactic cap portion of the $\approx 14,000\,\mathrm{deg}^2$ [DESI](../entities/desi.md) Legacy Imaging Surveys[^dey-2019][^zhou-2023a][^wen-2024]
- **Imaging Depth:** In the northern hemisphere ($\mathrm{Dec.} \ge 32^\circ$), the combined BASS and MzLS Legacy Surveys imaging reaches depths of $g=24.0$, $r=23.5$, and $z_{\rm m}=22.9$[^wen-2024]
- **Catalog Processing:** Combined with optical $g,r$ and [WISE](../entities/wise.md) $W1$–$W4$ mid-infrared image stacks via **The Tractor** (`entities/tractor`, candidate) forward-modeling forced photometry and astrometrically calibrated against [Gaia](../entities/gaia.md)[^dey-2019]

## Relevance

Because MzLS supplies the $z$-band photometry across the northern declination cap of the [DESI](../entities/desi.md) Legacy Imaging Surveys (DR8, DR9, and DR10), it underpins wide-area target selection, [photometric redshifts](../concepts/photometric-redshifts.md), and cluster identification across roughly $18,200\text{--}24,000\,\mathrm{deg}^2$ of combined northern and southern extragalactic sky.[^yang-2021][^zhou-2023a][^wen-2024][^sailer-2025] Specifically, MzLS photometry supports the [DESI](../entities/desi.md) Luminous Red Galaxy (LRG) sample ($0.4 < z < \sim 1.0$) used for [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md), [Redshift-Space Distortions](../concepts/redshift-space-distortions.md), [CMB Lensing](../concepts/cmb-lensing.md) cross-correlations with [Planck](../entities/planck.md) PR4 and [ACT](../entities/act.md) DR6, and $13\sigma$ stacked kinematic [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) constraints on [Baryonic Feedback](../concepts/baryonic-feedback.md).[^zhou-2023a][^sailer-2025][^hadzhiyska-2025a] It is also a key input to optical galaxy group and cluster catalogs—yielding 5.2 million DR8 groups, unified DR9 photo-$z$/cluster catalogs, and 1.58 million DR9/DR10 clusters—as well as optical confirmation of X-ray clusters in [SRG/eROSITA](../entities/erosita.md) eRASS1.[^yang-2021][^zou-2022][^wen-2024][^bulbul-2024]

## Related

- [DESI](../entities/desi.md) — Primary spectroscopic survey whose target selection motivates MzLS and the Legacy Imaging Surveys[^dey-2019]
- **BASS (Beijing-Arizona Sky Survey)** (`entities/bass`, candidate) — Partner northern survey providing $g$- and $r$-band imaging across the same $\mathrm{Dec.} \ge 32^\circ$ footprint[^dey-2019][^zhou-2023a][^wen-2024]
- [DECaLS](../entities/decals.md) — Southern ($\mathrm{Dec.} < 32^\circ$) $grz$ optical imaging partner in the DESI Legacy Imaging Surveys[^dey-2019][^wen-2024]
- [WISE](../entities/wise.md) — Mid-infrared ($W1$–$W4$) imaging combined with MzLS via forced photometry[^dey-2019]
- **The Tractor** (`entities/tractor`, candidate) — Inference-based photometry and morphological modeling code applied to MzLS and partner imaging[^dey-2019]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Downstream redshift catalogs trained on MzLS + BASS + DECaLS + WISE photometry[^zou-2022][^wen-2024]

## Source History

- [hadzhiyska-2025a](../sources/hadzhiyska-2025a.md) — Uses DESI DR9/DR10 photometric LRG catalogs built from MzLS, BASS, and DECaLS for a $13\sigma$ ACT DR6 kSZ measurement[^hadzhiyska-2025a]
- [sailer-2025](../sources/sailer-2025.md) — Cross-correlates Legacy Survey DR9 Main LRGs (including MzLS northern imaging) with Planck PR4 and ACT DR6 CMB lensing[^sailer-2025]
- [bulbul-2024](../sources/bulbul-2024.md) — Uses MzLS and partner DESI Legacy Survey DR9/DR10 imaging for optical confirmation of eRASS1 X-ray clusters[^bulbul-2024]
- [wen-2024](../sources/wen-2024.md) — Reports northern BASS+MzLS depths ($g=24.0$, $r=23.5$, $z_{\rm m}=22.9$) in constructing a 1.58-million cluster catalog from DR9/DR10[^wen-2024]
- [zhou-2023a](../sources/zhou-2023a.md) — Uses MzLS Mayall Mosaic-3 $z$-band imaging in Legacy Surveys DR9 for DESI LRG target selection and validation[^zhou-2023a]
- [zou-2022](../sources/zou-2022.md) — Incorporates MzLS within DESI DR9 $grzW1W2$ data (320,060,206 galaxies) for unified photo-$z$, stellar mass, and cluster catalogs[^zou-2022]
- [yang-2021](../sources/yang-2021.md) — Applies an extended halo-based group finder to DESI Legacy Imaging Surveys DR8 (129.35 million galaxies from MzLS, BASS, DECaLS, DES, and WISE)[^yang-2021]
- [dey-2019](../sources/dey-2019.md) — Defines the DESI Legacy Imaging Surveys architecture combining MzLS on the Mayall 4m telescope with BASS and DECaLS[^dey-2019]

[^bulbul-2024]: The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere. human:bulbul-e. 2024.
[^dey-2019]: Overview of the DESI Legacy Imaging Surveys. human:dey-arjun. 2019.
[^hadzhiyska-2025a]: Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies. human:hadzhiyska-b. 2025.
[^sailer-2025]: Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6. human:sailer-noah. 2025.
[^wen-2024]: A Catalog of 1.58 Million Clusters of Galaxies Identified from the DESI Legacy Imaging Surveys. human:wen-z-l. 2024.
[^yang-2021]: An Extended Halo-based Group/Cluster Finder: Application to the DESI Legacy Imaging Surveys DR8. human:yang-xiaohu. 2021.
[^zhou-2023a]: Target Selection and Validation of DESI Luminous Red Galaxies. human:zhou-rongpu. 2023.
[^zou-2022]: Photometric Redshifts and Galaxy Clusters for DES DR2, DESI DR9, and HSC-SSP PDR3 Data. human:zou-hu. 2022.
