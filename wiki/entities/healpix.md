---
type: Entity
title: "HEALPix"
description: "Spherical pixelization and harmonic analysis framework used across CMB power-spectrum pipelines, weak-lensing survey footprint masks, and full-sky simulation lightcone maps."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:46Z }
sources:
  - id: "anbajagane-2025a"
    resource: "../sources/anbajagane-2025a.md"
    title: "The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "camphuis-2026"
    resource: "../sources/camphuis-2026.md"
    title: "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field"
    author: "human:camphuis-e"
    last_modified: 2026-01-01T00:00:00Z
  - id: "mccarthy-2025"
    resource: "../sources/mccarthy-2025.md"
    title: "FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure"
    author: "human:mccarthy-ian-g"
    last_modified: 2025-01-01T00:00:00Z
---

# HEALPix

## Overview
HEALPix is used in cosmological data analysis and simulations as a spherical map representation for curved-sky harmonic transforms, binary survey footprint masking, and full-sky lightcone projections.[^camphuis-2026][^anbajagane-2025a][^mccarthy-2025] Across the studies in this wiki, it supports both high-resolution cosmic microwave background (CMB) angular power spectrum measurements and large-area optical weak-lensing and hydrodynamical simulation workflows.[^camphuis-2026][^anbajagane-2025a][^mccarthy-2025]

## Key Facts
- **Subtype:** code
- **Domain:** Cosmology, CMB power spectra, weak lensing survey masking, and hydrodynamical simulation lightcones[^camphuis-2026][^anbajagane-2025a][^mccarthy-2025]
- **Key Specifications:** Supports curved-sky spherical-harmonic pipelines for CMB temperature and polarization power spectra ($TT$, $TE$, $EE$),[^camphuis-2026] pixelized binary survey masks at resolutions such as `NSIDE=4096` for area measurements,[^anbajagane-2025a] and full-sky lightcone map outputs from cosmological hydrodynamical simulations.[^mccarthy-2025]

## Relevance
HEALPix provides a common spherical-map infrastructure connecting observational survey geometry, CMB harmonic analysis, and synthetic simulation observables.[^camphuis-2026][^anbajagane-2025a][^mccarthy-2025] In [SPT-3G](../entities/spt-3g.md) D1, a curved-sky spherical-harmonic pipeline built on HEALPix enables $TT$, $TE$, and $EE$ power-spectrum measurements over the $1500\,\mathrm{deg}^2$ SPT-3G Main field (`~4%` of the sky) down to white-noise levels of $3.3\,\mu\mathrm{K\text{-}arcmin}$ in temperature and $5.1\,\mu\mathrm{K\text{-}arcmin}$ in polarization.[^camphuis-2026] In the **DECADE** (`entities/decade`, candidate) [Cosmic Shear](../concepts/cosmic-shear.md) catalog, an `NSIDE=4096` HEALPix binary mask measures the $5{,}412\,\mathrm{deg}^2$ northern Galactic cap footprint containing $107$ million galaxies, exceeding [DES Year 3](../entities/des-y3.md) in area by $\approx 1{,}000\,\mathrm{deg}^2$.[^anbajagane-2025a] In the [FLAMINGO](../entities/flamingo.md) simulation suite, full-sky lightcone-based HEALPix maps allow like-with-like comparisons of [Baryonic Feedback](../concepts/baryonic-feedback.md) prescriptions against [Planck](../entities/planck.md) and [Atacama Cosmology Telescope (ACT)](../entities/act.md) stacked kinetic Sunyaev-Zel'dovich (kSZ) measurements around [SDSS](../entities/sdss.md) [BOSS](../entities/boss.md) galaxies.[^mccarthy-2025]

## Related
- [SPT-3G](../entities/spt-3g.md) — Uses HEALPix in its curved-sky spherical-harmonic pipeline for SPT-3G D1 CMB power spectra[^camphuis-2026]
- **DECADE** (`entities/decade`, candidate) — Uses a HEALPix binary mask at `NSIDE=4096` to define its $5{,}412\,\mathrm{deg}^2$ weak-lensing footprint[^anbajagane-2025a]
- [FLAMINGO](../entities/flamingo.md) — Produces full-sky lightcone-based HEALPix maps for mock kSZ and feedback studies[^mccarthy-2025]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Relies on HEALPix footprint masks for catalog area characterization in DECADE[^anbajagane-2025a]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Tested using full-sky FLAMINGO HEALPix lightcone maps matched to stacked kSZ observations[^mccarthy-2025]

## Source History
- [camphuis-2026](../sources/camphuis-2026.md) — Employs HEALPix in a curved-sky spherical-harmonic pipeline to measure SPT-3G D1 CMB $TT$, $TE$, and $EE$ power spectra.[^camphuis-2026]
- [anbajagane-2025a](../sources/anbajagane-2025a.md) — Uses an `NSIDE=4096` HEALPix map with a binary mask to measure the $5{,}412\,\mathrm{deg}^2$ DECADE cosmic shear shape-catalog footprint.[^anbajagane-2025a]
- [mccarthy-2025](../sources/mccarthy-2025.md) — Uses full-sky lightcone-based HEALPix maps from the FLAMINGO simulations to test baryonic feedback models against Planck + ACT kSZ data.[^mccarthy-2025]

[^anbajagane-2025a]: The DECADE cosmic shear project I: A new weak lensing shape catalog of 107 million galaxies. human:anbajagane-d. 2025.
[^camphuis-2026]: SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field. human:camphuis-e. 2026.
[^mccarthy-2025]: FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure. human:mccarthy-ian-g. 2025.
