---
type: Entity
title: "DECam Legacy Survey (DECaLS)"
description: "An optical imaging survey conducted with the Dark Energy Camera (DECam) that forms part of the DESI Legacy Surveys and provides major archival exposure contributions to DELVE DR2."
tags: ["survey", "optical-surveys"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:23Z }
sources:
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
  - id: "fu-2024"
    resource: "../sources/fu-2024.md"
    title: "Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions"
    author: "human:fu-shenming"
    last_modified: 2024-01-01T00:00:00Z
  - id: "liu-2026b"
    resource: "../sources/liu-2026b.md"
    title: "Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect"
    author: "human:liu-r-henry"
    last_modified: 2026-01-01T00:00:00Z
---

# DECam Legacy Survey (DECaLS)

## Overview
The DECam Legacy Survey (DECaLS) is an optical imaging program using the **Dark Energy Camera (DECam)** (`entities/decam`, candidate) as part of the DESI Legacy Surveys.[^drlica-wagner-2022][^fu-2024] Within multi-band DECam compilations, DECaLS serves alongside the **Dark Energy Survey (DES)** (`entities/des`, candidate) and the **DECam Local Volume Exploration Survey (DELVE)** (`entities/delve`, candidate) as one of the largest single exposure contributors to the four-band ($g, r, i, z$) catalog-level co-add in DELVE Data Release 2 (DR2).[^drlica-wagner-2022]

Beyond wide-field photometric catalog compilation, DESI Legacy Surveys (DECaLS) Data Release 9 (DR9) imaging is used in galaxy cluster weak-lensing and galaxy-distribution analyses.[^fu-2024] In particular, DECaLS DR9 provides background weak-lensing shear and galaxy number density data stacked around **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters out to physical radii of $40\text{ Mpc}$ to measure halo triaxiality signatures.[^fu-2024]

## Key Facts
- **Subtype:** survey[^drlica-wagner-2022][^fu-2024]
- **Domain:** optical-surveys / cluster-cosmology[^drlica-wagner-2022][^fu-2024]
- **Key Specifications:** Contributes single-epoch **DECam** (`entities/decam`, candidate) exposures across the $g, r, i, z$ bands to the DELVE DR2 catalog-level co-add; DECaLS DR9 is used for stacked cluster weak lensing and excess galaxy number density profiles out to $40\text{ Mpc}$.[^drlica-wagner-2022][^fu-2024]

## Relevance
DECaLS plays a dual role across the studies represented in this wiki: as a major source of archival DECam exposures for wide-area multi-band photometry, and as an independent imaging dataset for testing anisotropic cluster structure.[^drlica-wagner-2022][^fu-2024] In DELVE DR2, combining DECaLS exposures with **Dark Energy Survey (DES)** (`entities/des`, candidate) and **DELVE** (`entities/delve`, candidate) observations yields the `DELVE_DR2.OBJECTS` (`DELVE.DR2_MAIN`) catalog hosted at Astro Data Lab, comprising 126 columns and $1\farcs5$ cross-match tables to AllWISE, Gaia EDR3, NSC DR2, **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR16, and unWISE DR1.[^drlica-wagner-2022]

In cluster weak-lensing studies, DECaLS DR9 is analyzed jointly with **DES Year 3** (`entities/des-y3`, candidate) / DR2 around 4,300 nearly relaxed **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters ($\max\{\texttt{P\_CEN}\} \ge 0.8$, $20 < \lambda < 235$, $0.2 < z < 0.86$).[^fu-2024] Across both surveys, profiles stacked along the central galaxy major and minor axes ($\pm 30^\circ$ sectors) reveal a $\gtrsim 2\text{--}3\sigma$ split per radial bin—corresponding to $\sim \pm 10\text{--}20\%$ deviations from the azimuthal average—in both **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) and excess galaxy number density ($\Delta n$), extending from cluster cores ($\sim 0.4\text{ Mpc}$) into the large-scale structure regime ($\sim 10\text{--}20\text{ Mpc}$) with a "necking" feature near the effective **Splashback radius** (`concepts/splashback-radius`, candidate) ($\sim 2\text{--}4\text{ Mpc}$).[^fu-2024]

## Related
- **Dark Energy Camera (DECam)** (`entities/decam`, candidate) — Instrument whose single-epoch exposures form DECaLS and feed into DELVE DR2.[^drlica-wagner-2022]
- **DECam Local Volume Exploration Survey (DELVE)** (`entities/delve`, candidate) — Wide-field DECam survey whose DR2 co-add draws heavily on DECaLS exposures.[^drlica-wagner-2022]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — Companion DECam survey contributing to DELVE DR2 alongside DECaLS.[^drlica-wagner-2022]
- **DES Year 1** (`entities/des-y1`, candidate) — Source of the relaxed redMaPPer cluster catalog stacked on DECaLS DR9 imaging.[^fu-2024]
- **DES Year 3** (`entities/des-y3`, candidate) — Parallel weak-lensing and galaxy dataset analyzed alongside DECaLS DR9 for cluster triaxiality.[^fu-2024]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — Optical cluster catalog used to select clusters for DECaLS DR9 triaxiality stacking.[^fu-2024]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — External survey (SDSS DR16) cross-matched at $1\farcs5$ against the DELVE DR2 co-add containing DECaLS exposures.[^drlica-wagner-2022]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — Weak-lensing observable measured out to $40\text{ Mpc}$ using DECaLS DR9 and DES Y3/DR2.[^fu-2024]
- **Splashback radius** (`concepts/splashback-radius`, candidate) — Physical halo boundary scale ($\sim 2\text{--}4\text{ Mpc}$) near which the DECaLS and DES axis-aligned profiles exhibit a "necking" feature.[^fu-2024]

## Source History
- [drlica-wagner-2021](../sources/drlica-wagner-2021.md) — Introduces the DELVE program and DELVE DR1, which combines new DECam observations with public archival DECam exposures (specific DECaLS discussion lies outside the provided excerpt).[^drlica-wagner-2021]
- [drlica-wagner-2022](../sources/drlica-wagner-2022.md) — Identifies DECaLS as one of the largest single exposure contributors (alongside DES and DELVE) to the four-band ($g, r, i, z$) DELVE DR2 catalog-level co-add.[^drlica-wagner-2022]
- [fu-2024](../sources/fu-2024.md) — Uses DESI Legacy Surveys (DECaLS) DR9 data alongside DES Y3/DR2 to measure axis-aligned weak lensing and galaxy number density profiles around DES Y1 redMaPPer clusters out to $40\text{ Mpc}$, detecting a $\sim \pm 10\text{--}20\%$ triaxiality split.[^fu-2024]
- [liu-2026b](../sources/liu-2026b.md) — Measures baryon gas fraction profiles around DESI DR2 BGS and LRG lens samples using ACT DR6 kSZ and HSC Y3 galaxy-galaxy lensing (specific DECaLS discussion lies outside the provided excerpt).[^liu-2026b]

[^drlica-wagner-2021]: The DECam Local Volume Exploration Survey: Overview and First Data Release. Drlica-Wagner, A. 2021.
[^drlica-wagner-2022]: The DECam Local Volume Exploration Survey Data Release 2. Drlica-Wagner, A. 2022.
[^fu-2024]: Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions. Fu, Shenming. 2024.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. Liu, R. Henry. 2026.
