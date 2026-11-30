---
type: Entity
title: "THELI"
description: "Image processing pipeline used to compute a patch-wide global astrometric solution for the KiDS-450 weak gravitational lensing survey."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:22Z }
sources:
  - id: "hildebrandt-2017"
    resource: "../sources/hildebrandt-2017.md"
    title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
    author: "human:hildebrandt-h"
    last_modified: 2017-01-01T00:00:00Z
---

# THELI

## Overview

THELI is an astronomical image processing pipeline used in the **KiDS-450** (`entities/kids-450`, candidate) tomographic [Cosmic Shear](../concepts/cosmic-shear.md) analysis of the [Kilo-Degree Survey (KiDS)](../entities/kids.md) to compute a patch-wide global astrometric solution across four-band ($ugri$) optical imaging.[^hildebrandt-2017] Introduced as a major pipeline upgrade over earlier KiDS-DR1/2 reductions, it provides the astrometric solution underlying weak-lensing analyses across 454 survey tiles covering $449.7\ \mathrm{deg}^2$ ($360.3\ \mathrm{deg}^2$ effective unmasked area).[^hildebrandt-2017]

## Key Facts

- **Subtype:** code[^hildebrandt-2017]
- **Domain:** Weak gravitational lensing and astrometric calibration[^hildebrandt-2017]
- **Key Specifications:** Produces a patch-wide global astrometric solution over $ugri$ imaging tiles (454 tiles covering $449.7\ \mathrm{deg}^2$ total and $360.3\ \mathrm{deg}^2$ effective unmasked area in **KiDS-450** (`entities/kids-450`, candidate)), supporting shear measurements for $14{,}640{,}774$ galaxies.[^hildebrandt-2017]

## Relevance

A patch-wide global astrometric solution in THELI forms part of the upgraded **KiDS-450** (`entities/kids-450`, candidate) reduction and calibration workflow alongside tile-by-tile stellar locus regression (SLR) photometric calibration in **Astro-WISE** (`entities/astro-wise`, candidate), a self-calibrating version of **lensfit** (`entities/lensfit`, candidate) for galaxy shape measurement, and direct [Photometric Redshifts](../concepts/photometric-redshifts.md) calibration using deep spectroscopic surveys.[^hildebrandt-2017] Together, these pipeline upgrades support tomographic [Cosmic Shear](../concepts/cosmic-shear.md) measurements in flat $\Lambda$CDM yielding $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.745 \pm 0.039$, exhibiting a $2.3\sigma$ tension with [Planck](../entities/planck.md) 2015.[^hildebrandt-2017]

## Related

- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — parent weak-lensing survey utilizing THELI for its KiDS-450 global astrometric solution[^hildebrandt-2017]
- **Astro-WISE** (`entities/astro-wise`, candidate) — companion pipeline performing tile-by-tile stellar locus regression (SLR) photometric calibration in KiDS-450[^hildebrandt-2017]
- **lensfit** (`entities/lensfit`, candidate) — self-calibrating galaxy shape measurement pipeline applied in KiDS-450[^hildebrandt-2017]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary cosmological probe enabled by the KiDS-450 astrometric and shear pipeline[^hildebrandt-2017]

## Source History

- [hildebrandt-2017](../sources/hildebrandt-2017.md) — introduces THELI for the patch-wide global astrometric solution in the blinded KiDS-450 tomographic weak-lensing analysis across $449.7\ \mathrm{deg}^2$ of $ugri$ imaging.[^hildebrandt-2017]

[^hildebrandt-2017]: KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing. human:hildebrandt-h. 2017.
