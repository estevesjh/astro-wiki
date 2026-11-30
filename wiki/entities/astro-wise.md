---
type: Entity
title: "Astro-WISE"
description: "Distributed astronomical data processing, calibration, lineage tracking, and live-archive system used for multi-band optical imaging in KiDS and WFI cluster weak-lensing studies."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:24:48Z }
sources:
  - id: "de-jong-2013"
    resource: "../sources/de-jong-2013.md"
    title: "The Kilo-Degree Survey"
    author: "human:de-jong-jelte-t-a"
    last_modified: 2013-01-01T00:00:00Z
  - id: "de-jong-2015"
    resource: "../sources/de-jong-2015.md"
    title: "The first and second data releases of the Kilo-Degree Survey"
    author: "human:de-jong-jelte-t-a"
    last_modified: 2015-01-01T00:00:00Z
  - id: "giblin-2021"
    resource: "../sources/giblin-2021.md"
    title: "KiDS-1000 catalogue: Weak gravitational lensing shear measurements"
    author: "human:giblin-benjamin"
    last_modified: 2021-01-01T00:00:00Z
  - id: "gruen-2014"
    resource: "../sources/gruen-2014.md"
    title: "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys"
    author: "human:gruen-d"
    last_modified: 2014-01-01T00:00:00Z
  - id: "hildebrandt-2017"
    resource: "../sources/hildebrandt-2017.md"
    title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
    author: "human:hildebrandt-h"
    last_modified: 2017-01-01T00:00:00Z
  - id: "troxel-2018"
    resource: "../sources/troxel-2018.md"
    title: "Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear"
    author: "human:troxel-m-a"
    last_modified: 2018-01-01T00:00:00Z
  - id: "von-wietersheim-kramsta-2025"
    resource: "../sources/von-wietersheim-kramsta-2025.md"
    title: "KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear"
    author: "human:von-wietersheim-kramsta-maximilian"
    last_modified: 2025-01-01T00:00:00Z
---

# Astro-WISE

## Overview
**Astro-WISE** is a distributed astronomical data processing, collaborative data reduction, lineage tracking, and live-archive system designed to manage wide-field optical imaging surveys.[^de-jong-2013][^de-jong-2015] Within the [Kilo-Degree Survey (KiDS)](../entities/kids.md) on the **VLT Survey Telescope (VST)** (`entities/vst`, candidate) and **OmegaCAM** (`entities/omegacam`, candidate), Astro-WISE serves as the primary data management, calibration, and multi-band ($u, g, r, i$) photometric reduction and co-addition pipeline.[^de-jong-2013][^de-jong-2015][^hildebrandt-2017][^giblin-2021]

Beyond KiDS, Astro-WISE has also been used alongside SCAMP and SWarp for image reduction, astrometry, and co-addition of multi-band optical imaging from the **Wide-Field Imager (WFI)** (`entities/wfi`, candidate) on the 2.2 m MPG/ESO telescope at La Silla in weak-lensing studies of Sunyaev-Zel'dovich-selected galaxy clusters.[^gruen-2014]

## Key Facts
- **Subtype:** code
- **Domain:** Optical imaging data reduction, photometric calibration, and survey archive management[^de-jong-2013][^de-jong-2015]
- **Key Specifications:** Includes quality control tools (`QualityWISE`, `DBViewer`), calibration management (`CalTS`), full data-lineage tracking, and stellar locus regression photometric calibration; pairs with SCAMP and SWarp for astrometry and co-addition in WFI cluster reductions.[^de-jong-2013][^gruen-2014][^hildebrandt-2017]

## Relevance
Astro-WISE provides the multi-band optical $ugri$ photometry backbone across successive releases of [Kilo-Degree Survey (KiDS)](../entities/kids.md), from early public releases (DR1 and DR2, covering 148 tiles) through KiDS-450 ($449.7\ \mathrm{deg}^2$ total, $360.3\ \mathrm{deg}^2$ effective) and KiDS-1000 / DR4 ($777.4\ \mathrm{deg}^2$ effective area; $773.3\ \mathrm{deg}^2$ effective shape-measurement area).[^de-jong-2015][^hildebrandt-2017][^giblin-2021][^von-wietersheim-kramsta-2025] In KiDS weak-lensing and [Cosmic Shear](../concepts/cosmic-shear.md) analyses, Astro-WISE processes the multi-colour optical photometry (and combined VST+[VIKING](../entities/viking.md) photometry) that underpins [Photometric Redshifts](../concepts/photometric-redshifts.md) via [BPZ](../entities/bpz.md), complementing the separate [THELI](../entities/theli.md) reduction of $r$-band exposures used for [lensfit](../entities/lensfit.md) shape measurements.[^hildebrandt-2017][^troxel-2018][^giblin-2021][^von-wietersheim-kramsta-2025]

## Related
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Primary ESO public survey using Astro-WISE for data management, calibration, and $ugri$ co-addition[^de-jong-2013][^de-jong-2015][^hildebrandt-2017][^giblin-2021]
- [THELI](../entities/theli.md) — Complementary $r$-band weak-lensing reduction pipeline paired with Astro-WISE multi-band photometry in KiDS-450 and KiDS-1000[^hildebrandt-2017][^troxel-2018][^giblin-2021][^von-wietersheim-kramsta-2025]
- [VIKING](../entities/viking.md) — Near-infrared partner survey ($ZYJHK_{\mathrm{s}}$) combined with Astro-WISE optical photometry in KiDS[^de-jong-2015][^giblin-2021][^von-wietersheim-kramsta-2025]
- **OmegaCAM** (`entities/omegacam`, candidate) — 268-megapixel optical imager on the **VLT Survey Telescope (VST)** (`entities/vst`, candidate) whose exposures are reduced with Astro-WISE[^de-jong-2013][^de-jong-2015][^hildebrandt-2017][^von-wietersheim-kramsta-2025]
- **Wide-Field Imager (WFI)** (`entities/wfi`, candidate) — Optical imager on the 2.2 m MPG/ESO telescope reduced with Astro-WISE, SCAMP, and SWarp for cluster weak lensing[^gruen-2014]
- [BPZ](../entities/bpz.md) — Photometric redshift template-fitting code applied to photometry derived from Astro-WISE reductions[^hildebrandt-2017][^giblin-2021][^von-wietersheim-kramsta-2025]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe enabled by Astro-WISE multi-band photometry in KiDS[^de-jong-2013][^hildebrandt-2017][^von-wietersheim-kramsta-2025]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Key derived observable relying on Astro-WISE optical co-addition and colour calibration[^de-jong-2013][^hildebrandt-2017][^giblin-2021]

## Source History
- [von-wietersheim-kramsta-2025](../sources/von-wietersheim-kramsta-2025.md) — Used alongside [THELI](../entities/theli.md) as the image processing pipeline for VST+[VIKING](../entities/viking.md) photometry in the KiDS-SBI analysis of KiDS-1000.[^von-wietersheim-kramsta-2025]
- [giblin-2021](../sources/giblin-2021.md) — Provided the multi-band optical $ugri$ co-addition pipeline for photometry in the KiDS-1000 shear catalogue.[^giblin-2021]
- [troxel-2018](../sources/troxel-2018.md) — Noted as part of the KiDS-450 processing pipeline (with [THELI](../entities/theli.md) and [lensfit](../entities/lensfit.md)) compared against [DES Year 1](../entities/des-y1.md) cosmic shear.[^troxel-2018]
- [hildebrandt-2017](../sources/hildebrandt-2017.md) — Performed multi-colour $ugri$ data reduction, co-addition, and stellar locus regression photometric calibration for KiDS-450.[^hildebrandt-2017]
- [de-jong-2015](../sources/de-jong-2015.md) — Served as the primary data processing, calibration, lineage tracking, and archive system for KiDS-ESO-DR1 and KiDS-ESO-DR2.[^de-jong-2015]
- [gruen-2014](../sources/gruen-2014.md) — Used with SCAMP and SWarp for image reduction, astrometry, and co-addition of **Wide-Field Imager (WFI)** (`entities/wfi`, candidate) observations of 8 [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Planck](../entities/planck.md) clusters.[^gruen-2014]
- [de-jong-2013](../sources/de-jong-2013.md) — Introduced as the distributed data processing, lineage tracking, quality control (`QualityWISE`, `DBViewer`), calibration management (`CalTS`), and live-archive architecture for [Kilo-Degree Survey (KiDS)](../entities/kids.md).[^de-jong-2013]

[^de-jong-2013]: The Kilo-Degree Survey. human:de-jong-jelte-t-a. 2013.
[^de-jong-2015]: The first and second data releases of the Kilo-Degree Survey. human:de-jong-jelte-t-a. 2015.
[^giblin-2021]: KiDS-1000 catalogue: Weak gravitational lensing shear measurements. human:giblin-benjamin. 2021.
[^gruen-2014]: Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys. human:gruen-d. 2014.
[^hildebrandt-2017]: KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing. human:hildebrandt-h. 2017.
[^troxel-2018]: Dark Energy Survey Year 1 results: Cosmological constraints from cosmic shear. human:troxel-m-a. 2018.
[^von-wietersheim-kramsta-2025]: KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear. human:von-wietersheim-kramsta-maximilian. 2025.
