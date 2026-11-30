---
type: Entity
title: "VISTA"
description: "ESO's wide-field near-infrared survey telescope providing multi-band NIR imaging across cosmological lensing, deep-field photometry, and galaxy cluster studies."
tags: ["telescope", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:29:28Z }
sources:
  - id: "de-jong-2013"
    resource: "../sources/de-jong-2013.md"
    title: "The Kilo-Degree Survey"
    author: "human:de-jong-jelte-t-a"
    last_modified: 2013-01-01T00:00:00Z
  - id: "erickson-2011"
    resource: "../sources/erickson-2011.md"
    title: "Influence of Projection in Cluster Cosmology Studies"
    author: "human:brandon-m-s-erickson"
    last_modified: 2011-01-01T00:00:00Z
  - id: "hartley-2022"
    resource: "../sources/hartley-2022.md"
    title: "Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue"
    author: "human:hartley-w-g"
    last_modified: 2022-01-01T00:00:00Z
  - id: "megias-homar-2024"
    resource: "../sources/megias-homar-2024.md"
    title: "The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom"
    author: "human:megias-homar-guillem"
    last_modified: 2024-01-01T00:00:00Z
  - id: "toy-2023"
    resource: "../sources/toy-2023.md"
    title: "Rates and properties of Type Ia supernovae in galaxy clusters within the dark energy survey"
    author: "human:toy-m"
    last_modified: 2023-01-01T00:00:00Z
---

# VISTA

## Overview
**VISTA** is ESO's wide-field infrared survey telescope used to conduct large-area and deep near-infrared (NIR) imaging surveys for extragalactic astronomy and cosmology.[^de-jong-2013][^megias-homar-2024] By supplying NIR photometry ($Z, Y, J, H, K$ / $JHKs$) that complements ground-based optical imaging, VISTA enables multi-band [Photometric Redshifts](../concepts/photometric-redshifts.md), [Cosmic Shear](../concepts/cosmic-shear.md) mass mapping, and stellar-mass measurements across major cosmological survey footprints.[^de-jong-2013][^hartley-2022][^toy-2023]

From an instrumentation standpoint, VISTA is also a wide-field active-optics telescope noted in optical control studies for exhibiting a secondary-tilt/primary-astigmatism degeneracy and for excluding degenerate bending modes during wavefront control.[^megias-homar-2024]

## Key Facts
- **Subtype:** telescope[^de-jong-2013][^megias-homar-2024]
- **Domain:** cosmology, near-infrared wide-field and deep imaging[^de-jong-2013][^hartley-2022]
- **Key Specifications:** Hosts the [VIKING](../entities/viking.md) survey ($Z, Y, J, H, K$) matched to the $1500\,\mathrm{deg}^2$ [Kilo-Degree Survey (KiDS)](../entities/kids.md) footprint,[^de-jong-2013] as well as the **VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate) $JHKs$ deep-field surveys;[^hartley-2022] in active-optics modeling, noted for secondary-tilt/primary-astigmatism degeneracy and bending-mode exclusion.[^megias-homar-2024]

## Relevance
Across the studies in this wiki, VISTA provides essential NIR coverage that anchors optical cosmological and astrophysical analyses:
- **9-band lensing and photo-$z$ surveys:** Pairing VISTA's [VIKING](../entities/viking.md) ($Z, Y, J, H, K$) observations with optical $u, g, r, i$ imaging from [Kilo-Degree Survey (KiDS)](../entities/kids.md) creates a 9-band dataset designed for [Cosmic Shear](../concepts/cosmic-shear.md) and [Photometric Redshifts](../concepts/photometric-redshifts.md).[^de-jong-2013]
- **DES Year 3 Deep Fields calibration:** NIR $JHKs$ imaging from **VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate) on VISTA in fields SN-C3, SN-X3, SN-E2, and [COSMOS](../entities/cosmos.md) combines with [Dark Energy Camera (DECam)](../entities/decam.md) $ugrizY$ data to form the 8-band ($ugrizJHKs$) [DES Year 3](../entities/des-y3.md) Deep Fields 1.6-million-source catalogue used by [Balrog](../entities/balrog.md), `SOMPZ`, and shear-prior calibrations.[^hartley-2022]
- **Cluster cosmology forecasting and supernova host rates:** Combined [Dark Energy Survey (DES)](../entities/des.md) and VISTA survey geometry ($5000\,\mathrm{deg}^2$, $z_{\rm max}=1.1$) served as the reference forecast for modeling line-of-sight [Projection Effects](../concepts/projection-effects.md) in optical-IR [Cluster Cosmology](../concepts/cluster-cosmology.md),[^erickson-2011] and VISTA NIR imaging (alongside **ZFOURGE** (`entities/zfourge`, candidate)) supports passive field Type Ia supernova rate comparisons against [DES](../entities/des.md) cluster supernovae.[^toy-2023]
- **Active optics precedent:** VISTA's handling of secondary-tilt/primary-astigmatism degeneracy and bending-mode exclusion provides a relevant wide-field precedent for controlling the 50-degree-of-freedom Active Optics System of the [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^megias-homar-2024]

## Related
- [VIKING](../entities/viking.md) — VISTA near-infrared ($Z, Y, J, H, K$) survey complementing [KiDS](../entities/kids.md).[^de-jong-2013]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — $1500\,\mathrm{deg}^2$ optical survey paired with VISTA/[VIKING](../entities/viking.md) for 9-band lensing and photo-$z$ coverage.[^de-jong-2013]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — Optical survey utilizing VISTA **VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate) $JHKs$ imaging in its Deep Fields, passive SN Ia field rate comparisons, and joint cluster forecast geometry.[^hartley-2022][^toy-2023][^erickson-2011]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Wide-field survey telescope whose active-optics degeneracy control references VISTA's bending-mode exclusion precedent.[^megias-homar-2024]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Core application enabled by combining VISTA NIR photometry with optical imaging.[^de-jong-2013][^hartley-2022]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe supported by joint optical–VISTA datasets.[^de-jong-2013][^hartley-2022]

## Source History
- [megias-homar-2024](../sources/megias-homar-2024.md) — Cites VISTA as a wide-field telescope with secondary-tilt/primary-astigmatism degeneracy and bending-mode exclusion in active optics.[^megias-homar-2024]
- [toy-2023](../sources/toy-2023.md) — Uses VISTA NIR imaging (with **ZFOURGE** (`entities/zfourge`, candidate)) for passive field SN Ia rate comparisons against DES cluster SNe Ia.[^toy-2023]
- [hartley-2022](../sources/hartley-2022.md) — Incorporates VISTA **VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate) $JHKs$ imaging into the 8-band DES Y3 Deep Fields catalogue.[^hartley-2022]
- [de-jong-2013](../sources/de-jong-2013.md) — Describes VISTA as ESO's infrared survey telescope hosting [VIKING](../entities/viking.md) across the [KiDS](../entities/kids.md) footprint.[^de-jong-2013]
- [erickson-2011](../sources/erickson-2011.md) — Uses combined DES and VISTA geometry ($5000\,\mathrm{deg}^2$, $z_{\rm max}=1.1$) as the reference cluster cosmology forecast.[^erickson-2011]

[^de-jong-2013]: The Kilo-Degree Survey. human:de-jong-jelte-t-a. 2013.
[^erickson-2011]: Influence of Projection in Cluster Cosmology Studies. human:brandon-m-s-erickson. 2011.
[^hartley-2022]: Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue. human:hartley-w-g. 2022.
[^megias-homar-2024]: The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom. human:megias-homar-guillem. 2024.
[^toy-2023]: Rates and properties of Type Ia supernovae in galaxy clusters within the dark energy survey. human:toy-m. 2023.
