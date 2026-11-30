---
type: Entity
title: "mangle"
description: "Spherical-polygon masking and sky-pixelization software used in galaxy surveys to construct angular windows, bright-star masks, depth maps, and survey property maps."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:33Z }
sources:
  - id: "bechtol-2026"
    resource: "../sources/bechtol-2026.md"
    title: "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology"
    author: "human:bechtol-k"
    last_modified: 2026-01-01T00:00:00Z
  - id: "drlica-wagner-2018"
    resource: "../sources/drlica-wagner-2018.md"
    title: "Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology"
    author: "human:drlica-wagner-a"
    last_modified: 2018-01-01T00:00:00Z
  - id: "morganson-2018"
    resource: "../sources/morganson-2018.md"
    title: "The Dark Energy Survey Image Processing Pipeline"
    author: "human:morganson-e"
    last_modified: 2018-01-01T00:00:00Z
  - id: "ross-2015"
    resource: "../sources/ross-2015.md"
    title: "The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15"
    author: "human:ross-ashley-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "rykoff-2014"
    resource: "../sources/rykoff-2014.md"
    title: "redMaPPer. I. Algorithm and SDSS DR8 Catalog"
    author: "human:rykoff-e-s"
    last_modified: 2014-01-01T00:00:00Z
  - id: "sevilla-2011"
    resource: "../sources/sevilla-2011.md"
    title: "The Dark Energy Survey Data Management System"
    author: "human:sevilla-i"
    last_modified: 2011-01-01T00:00:00Z
  - id: "sevilla-noarbe-2021"
    resource: "../sources/sevilla-noarbe-2021.md"
    title: "Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology"
    author: "human:sevilla-noarbe-i"
    last_modified: 2021-01-01T00:00:00Z
---

# mangle

## Overview
**mangle** is a spherical-polygon masking and sky-pixelization software suite used across wide-field optical imaging and spectroscopic surveys to represent angular footprints, boundaries, and spatial survey properties.[^morganson-2018][^sevilla-2011] Within the [Dark Energy Survey (DES)](../entities/des.md) data management system (**DESDM**, `entities/desdm`, candidate), it constructs polygon-based survey masks tracking spatial depth, color terms, and bright-star masking, and provides base polygon masks and weight maps for downstream rasterized survey property maps.[^sevilla-2011][^morganson-2018][^sevilla-noarbe-2021]

Beyond footprint masking, `mangle` is used in large-scale structure and cluster-finding workflows to construct angular windows for down-sampling random catalogs by completeness and to pixelize large sky areas into overlapping regions for parallel execution.[^rykoff-2014][^ross-2015] Across DES Gold releases, `mangle` base polygons are paired with [HEALPix](../entities/healpix.md) and **HEALSparse** (`entities/healsparse`, candidate) pixelization to produce survey property maps for static-sky cosmological analyses.[^drlica-wagner-2018][^sevilla-noarbe-2021][^bechtol-2026]

## Key Facts
- **Subtype:** code[^morganson-2018][^sevilla-2011]
- **Domain:** cosmology, survey pipelines, and large-scale structure[^ross-2015][^morganson-2018][^sevilla-noarbe-2021]
- **Key Specifications:** Constructs spherical-polygon masks, spatial depth maps, weight maps, and `FRACDET` coverage maps; tracks color terms and bright-star masking; builds angular windows to down-sample random catalogs by completeness; pixelizes wide-field catalogs with overlapping borders ($1.5^\circ$ overlap borders for [redMaPPer](../entities/redmapper.md)); and supplies base polygon masks converted into [HEALPix](../entities/healpix.md) ($\mathrm{NSIDE}=4096$, `NESTED`) and **HEALSparse** (`entities/healsparse`, candidate) survey property maps.[^sevilla-2011][^rykoff-2014][^ross-2015][^morganson-2018][^sevilla-noarbe-2021][^bechtol-2026]

## Relevance
In wide-field imaging surveys such as [DES](../entities/des.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), tracking spatial depth variations, bright-star masks, and survey geometry is critical for photometric catalog validation and cosmological inference.[^sevilla-2011][^drlica-wagner-2018][^rykoff-2014] Across [DES Year 1](../entities/des-y1.md), [DES Year 3](../entities/des-y3.md), and [DES Year 6](../entities/des-y6.md), `mangle` underpinned survey coverage, depth, and `FRACDET` maps, with `mangle`-to-[HEALPix](../entities/healpix.md) map conventions established in `Y3 GOLD` and extended into `Y6` Gold.[^drlica-wagner-2018][^sevilla-noarbe-2021][^bechtol-2026]

In clustering and cluster-catalog construction, `mangle` provides the angular selection functions and spatial partitioning needed at survey scale. For the [SDSS](../entities/sdss.md) DR7 Main Galaxy Sample isotropic [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) analysis over $6813\,\mathrm{deg}^2$, `mangle` defined the angular window used to down-sample random catalogs by completeness, while for [redMaPPer](../entities/redmapper.md) across $10,400\,\mathrm{deg}^2$ of SDSS DR8 imaging, `mangle` pixelization enabled parallel cluster finding.[^ross-2015][^rykoff-2014]

## Related
- [HEALPix](../entities/healpix.md) — sky rasterization scheme ($\mathrm{NSIDE}=4096$, `NESTED`) paired with `mangle` base polygon masks for DES depth, `FRACDET`, and survey property maps[^drlica-wagner-2018][^sevilla-noarbe-2021][^bechtol-2026]
- **HEALSparse** (`entities/healsparse`, candidate) — sky-pixelization tool used alongside `mangle`, [HEALPix](../entities/healpix.md), and **decasu** (`entities/decasu`, candidate) for [DES Year 6](../entities/des-y6.md) survey property map generation[^bechtol-2026]
- **decasu** (`entities/decasu`, candidate) — survey property map generation tool used alongside `mangle` and [HEALPix](../entities/healpix.md) in [DES Year 6](../entities/des-y6.md)[^bechtol-2026]
- **DESDM** (`entities/desdm`, candidate) — Dark Energy Survey Data Management pipeline using `mangle` for offline polygon masking and spatial depth-map construction[^sevilla-2011][^drlica-wagner-2018][^morganson-2018]
- [Dark Energy Survey (DES)](../entities/des.md) — imaging survey using `mangle` across its [DES Year 1](../entities/des-y1.md), [DES Year 3](../entities/des-y3.md), and [DES Year 6](../entities/des-y6.md) Gold photometric releases[^drlica-wagner-2018][^sevilla-noarbe-2021][^bechtol-2026]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — imaging and spectroscopic survey using `mangle` for DR7 BAO angular windows and DR8 [redMaPPer](../entities/redmapper.md) pixelization[^rykoff-2014][^ross-2015]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder parallelized via `mangle` pixelization with $1.5^\circ$ overlap borders[^rykoff-2014]
- **NYU-VAGC** (`entities/nyu-vagc`, candidate) — value-added galaxy catalog supplying angular masks paired with `mangle` for the SDSS DR7 Main Galaxy Sample[^ross-2015]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — distance-scale measurement relying on `mangle` angular windows for completeness-weighted random catalogs[^ross-2015]

## Source History
- [sevilla-2011](../sources/sevilla-2011.md) — documents `mangle` as DESDM's offline polygon-based survey mask generator tracking depth, color terms, and bright-star masking[^sevilla-2011]
- [rykoff-2014](../sources/rykoff-2014.md) — uses `mangle` pixelization with $1.5^\circ$ overlap borders to parallelize [redMaPPer](../entities/redmapper.md) across $10,400\,\mathrm{deg}^2$ of SDSS DR8 imaging[^rykoff-2014]
- [ross-2015](../sources/ross-2015.md) — uses `mangle` to build the angular window and down-sample random catalogs by completeness for the $6813\,\mathrm{deg}^2$ SDSS DR7 Main Galaxy Sample BAO measurement[^ross-2015]
- [drlica-wagner-2018](../sources/drlica-wagner-2018.md) — uses `mangle` alongside [HEALPix](../entities/healpix.md) to construct survey coverage and depth maps for DES `Y1A1 GOLD`[^drlica-wagner-2018]
- [morganson-2018](../sources/morganson-2018.md) — documents `mangle` in the DES Y1–Y3 image processing pipeline for spherical-polygon masking and spatial depth-map construction[^morganson-2018]
- [sevilla-noarbe-2021](../sources/sevilla-noarbe-2021.md) — uses `mangle` base polygon masks and weight maps to generate $\mathrm{NSIDE}=4096$ (`NESTED`) [HEALPix](../entities/healpix.md) survey property and `FRACDET` maps for DES `Y3 GOLD`[^sevilla-noarbe-2021]
- [bechtol-2026](../sources/bechtol-2026.md) — extends `Y3 GOLD` `mangle`-to-[HEALPix](../entities/healpix.md) survey property map conventions to [DES Year 6](../entities/des-y6.md) Gold alongside **HEALSparse** (`entities/healsparse`, candidate) and **decasu** (`entities/decasu`, candidate)[^bechtol-2026]

[^bechtol-2026]: Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology. human:bechtol-k. 2026.
[^drlica-wagner-2018]: Dark Energy Survey Year 1 Results: The Photometric Data Set for Cosmology. human:drlica-wagner-a. 2018.
[^morganson-2018]: The Dark Energy Survey Image Processing Pipeline. human:morganson-e. 2018.
[^ross-2015]: The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15. human:ross-ashley-j. 2015.
[^rykoff-2014]: redMaPPer. I. Algorithm and SDSS DR8 Catalog. human:rykoff-e-s. 2014.
[^sevilla-2011]: The Dark Energy Survey Data Management System. human:sevilla-i. 2011.
[^sevilla-noarbe-2021]: Dark Energy Survey Year 3 Results: Photometric Data Set for Cosmology. human:sevilla-noarbe-i. 2021.
