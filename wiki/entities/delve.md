---
type: Entity
title: "DECam Local Volume Exploration Survey (DELVE)"
description: "A 126-night Blanco/DECam optical imaging survey and archival co-add program mapping the southern sky, Magellanic Clouds, and Local Volume Magellanic analogs in griz."
tags: ["survey", "optical-surveys", "local-volume"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:44Z }
sources:
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2026"
    resource: "../sources/anbajagane-2026.md"
    title: "Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across <inline-formula><mml:math><mml:mn>13,000</mml:mn><mml:mtext> </mml:mtext><mml:mrow><mml:msup><mml:mrow><mml:mi>deg</mml:mi></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow></mml:math></inline-formula> of the sky"
    author: "human:anbajagane-d"
    last_modified: 2026-01-01T00:00:00Z
  - id: "drlica-wagner-2021"
    resource: "../sources/drlica-wagner-2021.md"
    title: "The DECam Local Volume Exploration Survey: Overview and First Data Release"
    author: "human:drlica-wagner-a"
    last_modified: 2021-01-01T00:00:00Z
  - id: "drlica-wagner-2022"
    resource: "../sources/drlica-wagner-2022.md"
    title: "The DECam Local Volume Exploration Survey Data Release 2"
    author: "human:drlica-wagner-a"
    last_modified: 2022-01-01T00:00:00Z
---

# DECam Local Volume Exploration Survey (DELVE)

## Overview
The DECam Local Volume Exploration Survey (DELVE) is a 126-night observing program on the 4 m Blanco Telescope at Cerro Tololo Inter-American Observatory (CTIO) in Chile designed to study faint satellite galaxies and resolved stellar substructures across diverse environments in the Local Volume.[^drlica-wagner-2021] By combining new **Dark Energy Camera (DECam)** (`entities/decam`, candidate) observations with public archival DECam exposures, DELVE assembles contiguous multi-band ($g, r, i, z$) coverage across the high Galactic latitude ($|b| > 10^\circ$) southern sky (DELVE-WIDE), alongside deeper targeted imaging around the Large and Small Magellanic Clouds (DELVE-MC) and four Local Volume Magellanic analogs—Sextans B, NGC 300, NGC 55, and IC 5152 (DELVE-DEEP).[^drlica-wagner-2021]

Wide-area DELVE exposures are processed self-consistently with the **Dark Energy Survey (DES)** (`entities/des`, candidate) Data Management (**DESDM**, `entities/desdm`, candidate) pipeline, whereas the crowded DELVE-MC and DELVE-DEEP fields are reduced using the multiepoch point-source fitting pipeline of **SMASH** (`entities/smash`, candidate).[^drlica-wagner-2021] Following the initial DELVE DR1 release of $\sim 520$ million sources over $\sim 5000\text{ deg}^2$, DELVE DR2 constructs a four-band ($g, r, i, z$) catalog-level co-add of single-epoch DECam exposures dominated by contributions from DES, **DECaLS** (`entities/decals`, candidate), and DELVE alongside archival community and Target-of-Opportunity programs, served publicly via the NOIRLab Astro Data Lab science platform.[^drlica-wagner-2021][^drlica-wagner-2022]

## Key Facts
- **Subtype:** survey[^drlica-wagner-2021]
- **Domain:** Optical wide-field imaging, Local Volume dwarf galaxies, and multi-band photometric catalogs[^drlica-wagner-2021][^drlica-wagner-2022]
- **Key Specifications:**
  - **Telescope & Camera:** 126 nights on the 4 m Blanco Telescope (CTIO) with **DECam** (`entities/decam`, candidate), which provides a $3\text{ deg}^2$ field of view and $27\text{ s}$ readout time.[^drlica-wagner-2021]
  - **Survey Components:** DELVE-WIDE ($g, r, i, z$ across $|b| > 10^\circ$ in the southern sky), DELVE-MC ($g, r, i$ around the Large and Small Magellanic Clouds), and DELVE-DEEP ($g, i$ targeting Sextans B, NGC 300, NGC 55, and IC 5152).[^drlica-wagner-2021]
  - **DELVE DR1:** 29,929 exposures covering $\sim 5000\text{ deg}^2$ with $\sim 520$ million sources and 215 columns (`MAG_PSF`, `MAG_AUTO`), calibrated to **ATLAS Refcat2** (`entities/atlas-refcat2`, candidate) in the Pan-STARRS1 system (mean zeropoint offsets $< 1\text{ mmag}$ relative to DES), referenced to Gaia-CRF2 astrometry, and accompanied by a 143,701,359-row **Gaia EDR3** (`entities/gaia-edr3`, candidate) cross-match table (`DELVE_DR1.X1P5__OBJECTS__GAIA_EDR3__GAIA_SOURCE`).[^drlica-wagner-2021]
  - **DELVE DR2:** Catalog-level $g, r, i, z$ co-add hosted in Astro Data Lab's `DELVE_DR2.OBJECTS` (`DELVE.DR2_MAIN`) table with 126 columns per object (including `SPREAD_MODEL`-based morphology flags `EXTENDED_CLASS_{G,R,I,Z}` and `EXTINCTION_{G,R,I,Z}`), five $1\farcs5$ external cross-match tables (AllWISE, Gaia EDR3, NSC DR2, SDSS DR16 `SPECOBJ`, unWISE DR1), and $\mathrm{S/N} = 5$ PSF depth maps ($\delta m = 0.2171\ \mathrm{mag}$) evaluated on $N_{\rm side} = 1024$ ($\approx 12\ \mathrm{arcmin}^2$) HEALPix pixels.[^drlica-wagner-2022]

## Relevance
DELVE-WIDE enables searches for Milky Way ultra-faint dwarf galaxies ($\lesssim 10^5\,M_\odot$) and tidal stellar streams to test $\Lambda$CDM structure formation, reionization, and dark matter physics on sub-galactic scales, while DELVE-MC and DELVE-DEEP probe satellite populations across Magellanic-scale hosts.[^drlica-wagner-2021] At the catalog level, DELVE DR1 and DR2 unify dedicated survey observations and heterogeneous archival DECam exposures through uniform photometric calibration, astrometry, and DESDM processing on Astro Data Lab.[^drlica-wagner-2021][^drlica-wagner-2022]

In parallel extragalactic cosmology, the **DECADE** (`entities/decade`, candidate) cosmic shear project similarly reprocesses public DECam survey and community exposures through the DESDM pipeline across the northern ($5,\!400\text{ deg}^2$) and southern ($3,\!400\text{ deg}^2$) Galactic caps, combining with **DES Year 3** (`entities/des-y3`, candidate) to yield 270 million galaxies over $13,\!000\text{ deg}^2$ for cosmological constraints.[^anbajagane-2025b][^anbajagane-2026]

## Related
- **Dark Energy Camera (DECam)** (`entities/decam`, candidate) — $3\text{ deg}^2$ focal-plane imager on the 4 m Blanco Telescope used for DELVE and DECADE imaging[^drlica-wagner-2021][^anbajagane-2026]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — major single-epoch exposure contributor to DELVE DR2 and provider of the DESDM processing pipeline[^drlica-wagner-2021][^drlica-wagner-2022]
- **DES Data Management (DESDM)** (`entities/desdm`, candidate) — image-processing pipeline used for wide-area DELVE exposures and DECADE cosmic shear catalogs[^drlica-wagner-2021][^anbajagane-2026]
- **DECam Legacy Survey (DECaLS)** (`entities/decals`, candidate) — major archival exposure contributor to DELVE DR2[^drlica-wagner-2022]
- **DECADE** (`entities/decade`, candidate) — companion public-DECam project assembling archival survey and community exposures via DESDM for weak lensing cosmology[^anbajagane-2025b][^anbajagane-2026]
- **Gaia EDR3** (`entities/gaia-edr3`, candidate) — external survey cross-matched within $1\farcs5$ in DELVE DR1 and DR2[^drlica-wagner-2021][^drlica-wagner-2022]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — SDSS DR16 (`SPECOBJ`) cross-matched within $1\farcs5$ in DELVE DR2[^drlica-wagner-2022]
- **SMASH** (`entities/smash`, candidate) — source of the multiepoch PSF fitting pipeline used for crowded DELVE-MC and DELVE-DEEP fields[^drlica-wagner-2021]
- **ATLAS Refcat2** (`entities/atlas-refcat2`, candidate) — Pan-STARRS1-system photometric calibration catalog used by DELVE DR1[^drlica-wagner-2021]

## Source History
- [drlica-wagner-2021](../sources/drlica-wagner-2021.md) — Introduces the 126-night DELVE survey (DELVE-WIDE, DELVE-MC, DELVE-DEEP) and presents DELVE DR1 ($\sim 520$ million sources over $\sim 5000\text{ deg}^2$).[^drlica-wagner-2021]
- [drlica-wagner-2022](../sources/drlica-wagner-2022.md) — Presents DELVE DR2, a four-band ($g, r, i, z$) catalog-level co-add combining DES, DECaLS, DELVE, and archival exposures with five $1\farcs5$ cross-match tables and $N_{\rm side}=1024$ depth maps.[^drlica-wagner-2022]
- [anbajagane-2025b](../sources/anbajagane-2025b.md) — Presents photometric redshift calibration of the 107-million-galaxy DECADE NGC catalog constructed from public DECam survey and community exposures (provided summary does not cite DELVE explicitly).[^anbajagane-2025b]
- [anbajagane-2026](../sources/anbajagane-2026.md) — Combines DECADE NGC and SGC public DECam/DESDM cosmic shear data with DES Y3 across $13,\!000\text{ deg}^2$ (provided summary does not cite DELVE explicitly).[^anbajagane-2026]

[^anbajagane-2025b]: The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample. Anbajagane, D. 2025.
[^anbajagane-2026]: Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across <inline-formula><mml:math><mml:mn>13,000</mml:mn><mml:mtext> </mml:mtext><mml:mrow><mml:msup><mml:mrow><mml:mi>deg</mml:mi></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow></mml:math></inline-formula> of the sky. Anbajagane, D. 2026.
[^drlica-wagner-2021]: The DECam Local Volume Exploration Survey: Overview and First Data Release. Drlica-Wagner, A. 2021.
[^drlica-wagner-2022]: The DECam Local Volume Exploration Survey Data Release 2. Drlica-Wagner, A. 2022.
