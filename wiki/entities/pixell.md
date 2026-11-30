---
type: Entity
title: "pixell"
description: "Python library for rectangular-pixel sky map manipulation and curved-sky map and spectrum operations, widely used across Atacama Cosmology Telescope analyses."
tags: ["code", "cmb"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:13Z }
sources:
  - id: "aiola-2020"
    resource: "../sources/aiola-2020.md"
    title: "The Atacama Cosmology Telescope: DR4 maps and cosmological parameters"
    author: "human:aiola-simone"
    last_modified: 2020-01-01T00:00:00Z
  - id: "andreon-2025"
    resource: "../sources/andreon-2025.md"
    title: "Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation"
    author: "human:andreon-s"
    last_modified: 2025-01-01T00:00:00Z
  - id: "choi-2020"
    resource: "../sources/choi-2020.md"
    title: "The Atacama Cosmology Telescope: a measurement of the Cosmic Microwave Background power spectra at 98 and 150 GHz"
    author: "human:choi-steve-k"
    last_modified: 2020-01-01T00:00:00Z
  - id: "hadzhiyska-2025b"
    resource: "../sources/hadzhiyska-2025b.md"
    title: "Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing"
    author: "human:hadzhiyska-boryana"
    last_modified: 2025-01-01T00:00:00Z
  - id: "louis-2025"
    resource: "../sources/louis-2025.md"
    title: "The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters"
    author: "human:louis-thibaut"
    last_modified: 2025-01-01T00:00:00Z
  - id: "mallaby-kay-2023"
    resource: "../sources/mallaby-kay-2023.md"
    title: "Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator"
    author: "human:mallaby-kay-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "mccarthy-2026"
    resource: "../sources/mccarthy-2026.md"
    title: "The Atacama Cosmology Telescope: Cross-correlation of kSZ and continuity equation velocity reconstruction with photometric DESI LRGs"
    author: "human:mccarthy-fiona"
    last_modified: 2026-01-01T00:00:00Z
---

# pixell

## Overview
**pixell** is a Python software library for manipulating rectangular-pixel sky maps and performing curved-sky map and power spectrum operations.[^mallaby-kay-2023][^andreon-2025][^choi-2020] It is a core component of [Atacama Cosmology Telescope (ACT)](../entities/act.md) data processing pipelines because it handles the rectangular map projections used in ACT temperature, polarization, Compton-$y$, and CMB lensing convergence ($\kappa$) maps.[^aiola-2020][^choi-2020][^andreon-2025][^hadzhiyska-2025b]

Across ACT Data Releases 4, 5, and 6, **pixell** supports curved-sky angular power spectrum estimation, coordinate and pixelization conversions such as CAR-to-HEALPix projection, tangential cutout reprojection (`reproject`) for stacking analyses, and aperture flux extraction on rectangular grids.[^choi-2020][^mallaby-kay-2023][^andreon-2025][^hadzhiyska-2025b][^louis-2025][^mccarthy-2026]

## Key Facts
- **Subtype:** code[^andreon-2025]
- **Domain:** Cosmic microwave background (CMB) map processing, curved-sky power spectra, and cluster/galaxy stacking analyses[^choi-2020][^hadzhiyska-2025b][^louis-2025]
- **Key Specifications:** Python package tailored to rectangular-pixel projections (including CAR maps), supporting CAR-to-HEALPix reprojection, `reproject` tangential cutout extraction, aperture flux integration, and curved-sky map/spectrum operations.[^andreon-2025][^hadzhiyska-2025b][^mccarthy-2026][^choi-2020]

## Relevance
**pixell** underpins map-level and cross-correlation analyses across multiple generations of ACT datasets and joint optical/CMB studies:
- **ACT DR4 maps and curved-sky spectra:** Used in DR4 map processing and the curved-sky CMB temperature and polarization ($TT$, $TE$, $EE$, $BB$, $EB$) power spectrum pipeline over $5400\;\mathrm{deg}^2$ at $98$ and $150\;\mathrm{GHz}$.[^aiola-2020][^choi-2020]
- **ACT DR6 power spectra:** Included in the DR6 map and spectrum estimation software suite for temperature and polarization spectra at 98, 150, and 220 GHz.[^louis-2025]
- **Cluster Sunyaev-Zel'dovich and kSZ stacking:** Used to process ACT DR5 maps for hybrid kSZ aperture photometry stacking with [DES Year 3](../entities/des-y3.md) and [BOSS / eBOSS](../entities/boss.md),[^mallaby-kay-2023] to extract aperture Compton $Y$ fluxes ($Y_{\mathrm{cyl},200}$ and $Y_{\mathrm{sph},200}$) from ACT Compton-$y$ maps for [Hyper Suprime-Cam (HSC)](../entities/hsc.md) shear-selected clusters,[^andreon-2025] and to perform CAR-to-HEALPix projection on ACT DR6+[Planck](../entities/planck.md) temperature maps for tomographic kSZ velocity reconstruction with [DESI](../entities/desi.md) LRGs.[^mccarthy-2026]
- **CMB lensing stacking:** Used via `reproject` for tangential cutout reprojection when stacking ACT DR6 CMB lensing $\kappa$ maps around [DESI](../entities/desi.md) Main LRG, Extended LRG, and BGS galaxies.[^hadzhiyska-2025b]

## Related
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary CMB experiment whose DR4, DR5, DR6, lensing, and Compton-$y$ maps are processed with **pixell**[^aiola-2020][^mallaby-kay-2023][^andreon-2025][^hadzhiyska-2025b][^louis-2025]
- [HEALPix](../entities/healpix.md) — Spherical pixelization library used alongside **pixell**, including CAR-to-HEALPix projections[^choi-2020][^mccarthy-2026]
- [Astropy](../entities/astropy.md) — Core Python astronomy library paired with **pixell** in ACT map and spectrum pipelines[^aiola-2020][^choi-2020][^mallaby-kay-2023][^louis-2025]
- **libsharp** (`entities/libsharp`, candidate) — Spherical harmonic transform library used alongside **pixell** in ACT DR4 analyses[^aiola-2020][^choi-2020]
- **pspy** (`entities/pspy`, candidate) — Power spectrum estimation package used alongside **pixell** in ACT DR6[^louis-2025]
- **pymaster / NaMaster** (`entities/pymaster`, candidate) — Pseudo-$C_\ell$ estimation library paired with **pixell** CAR-to-HEALPix projections in ACT DR6+[Planck](../entities/planck.md) kSZ cross-correlations[^mccarthy-2026]
- [CMB Lensing](../concepts/cmb-lensing.md) — Observable stacked with **pixell** `reproject` cutouts on ACT DR6 $\kappa$ maps[^hadzhiyska-2025b]
- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal and kinematic SZ measurements extracted from ACT maps using **pixell**[^mallaby-kay-2023][^andreon-2025][^mccarthy-2026]

## Source History
- [mccarthy-2026](../sources/mccarthy-2026.md) — Used **pixell** for CAR-to-HEALPix projection of ACT DR6+[Planck](../entities/planck.md) component-separated temperature maps in kSZ velocity reconstruction.[^mccarthy-2026]
- [andreon-2025](../sources/andreon-2025.md) — Used **pixell** to extract aperture Compton $Y$ fluxes while accounting for the rectangular projection of ACT maps.[^andreon-2025]
- [hadzhiyska-2025b](../sources/hadzhiyska-2025b.md) — Used **pixell** (`reproject`) for tangential cutout reprojection in ACT DR6 $\kappa$ map stacking around [DESI](../entities/desi.md) galaxies.[^hadzhiyska-2025b]
- [louis-2025](../sources/louis-2025.md) — Used **pixell** in map and spectrum estimation for ACT DR6 CMB temperature and polarization power spectra.[^louis-2025]
- [mallaby-kay-2023](../sources/mallaby-kay-2023.md) — Used **pixell** for rectangular-pixel ACT DR5 map processing in hybrid kSZ stacking.[^mallaby-kay-2023]
- [aiola-2020](../sources/aiola-2020.md) — Used **pixell** for ACT DR4 map and data processing.[^aiola-2020]
- [choi-2020](../sources/choi-2020.md) — Used **pixell** for curved-sky map and power spectrum operations in ACT DR4.[^choi-2020]

[^aiola-2020]: The Atacama Cosmology Telescope: DR4 maps and cosmological parameters. human:aiola-simone. 2020.
[^andreon-2025]: Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation. human:andreon-s. 2025.
[^choi-2020]: The Atacama Cosmology Telescope: a measurement of the Cosmic Microwave Background power spectra at 98 and 150 GHz. human:choi-steve-k. 2020.
[^hadzhiyska-2025b]: Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing. human:hadzhiyska-boryana. 2025.
[^louis-2025]: The Atacama Cosmology Telescope: DR6 power spectra, likelihoods and ΛCDM parameters. human:louis-thibaut. 2025.
[^mallaby-kay-2023]: Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator. human:mallaby-kay-m. 2023.
[^mccarthy-2026]: The Atacama Cosmology Telescope: Cross-correlation of kSZ and continuity equation velocity reconstruction with photometric DESI LRGs. human:mccarthy-fiona. 2026.
