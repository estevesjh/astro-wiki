---
type: Entity
title: "ngmix"
description: "Multi-epoch, multi-band Bayesian weak-lensing shear measurement and star–galaxy classification code used to construct canonical Dark Energy Survey Science Verification shape and cluster-lensing catalogues."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:36Z }
sources:
  - id: "jarvis-2016"
    resource: "../sources/jarvis-2016.md"
    title: "The DES Science Verification weak lensing shear catalogues"
    author: "human:jarvis-m"
    last_modified: 2016-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
  - id: "stern-2019"
    resource: "../sources/stern-2019.md"
    title: "Weak-lensing analysis of SPT-selected galaxy clusters using Dark Energy Survey Science Verification data"
    author: "human:stern-c"
    last_modified: 2019-01-01T00:00:00Z
---

# ngmix

## Overview
`ngmix` is a multi-epoch, multi-band galaxy shape-measurement pipeline used in [Dark Energy Survey (DES)](../entities/des.md) Science Verification (SV) imaging from [DECam](../entities/decam.md) on the 4 m Blanco Telescope.[^jarvis-2016] Rather than fitting coadded images, `ngmix` performs simultaneous multi-epoch model fitting directly on single-epoch pixel data packaged via MEDS, applying a Bayesian ellipticity prior following Miller et al. (2007).[^jarvis-2016]

In DES SV weak lensing analyses, `ngmix` was validated alongside the independent single-band ($r$-band) **im3shape** (`entities/im3shape`, candidate) pipeline over the SPT-East (SPT-E) field and was recommended as the canonical shear catalogue owing to its greater depth.[^jarvis-2016] Beyond shear estimation, `ngmix` also provided star–galaxy separation for the DES SV [redMaPPer](../entities/redmapper.md) cluster catalogue and supplied the primary $riz$ tangential shear measurements for DES SV weak-lensing mass calibration of [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) galaxy clusters.[^rykoff-2016][^stern-2019]

## Key Facts
- **Subtype:** code[^jarvis-2016]
- **Domain:** Weak gravitational lensing shear measurement and star–galaxy classification[^jarvis-2016][^rykoff-2016]
- **Fitting Method:** Simultaneous multi-epoch, multi-band model fitting on MEDS single-epoch pixel cutouts using a Bayesian ellipticity prior following Miller et al. (2007)[^jarvis-2016]
- **DES SV Number Density:** $6.9\,\mathrm{galaxies}\,\mathrm{arcmin}^{-2}$ over the masked SPT-E SV footprint, compared to $4.2\,\mathrm{galaxies}\,\mathrm{arcmin}^{-2}$ for single-band ($r$-band) **im3shape** (`entities/im3shape`, candidate)[^jarvis-2016]
- **Calibration Prior:** Recommended Bayesian prior of $|m| < 0.05$ on multiplicative shear calibration uncertainty in DES SV, consistent with **im3shape** (`entities/im3shape`, candidate) across null tests[^jarvis-2016]
- **Depth & Band Coverage (DES SV):** Multi-band $riz$ shear measurements reaching $R = 24.5$ in masked `SVA1 Gold` SPT-E data ($139\,\mathrm{deg}^2$ used for SPT-SZ cluster lensing out of the $148\,\mathrm{deg}^2$ SVA1 Gold SPT-E region)[^jarvis-2016][^stern-2019]

## Relevance
`ngmix` enabled the primary DES SV weak-lensing science catalogue by delivering higher source density than single-band model fitting while passing null tests for additive and multiplicative shear systematics after single-epoch astrometric refinement, PSF modelling, and CCD exposure blacklisting.[^jarvis-2016] Its dual role in star–galaxy separation for [redMaPPer](../entities/redmapper.md) v6.3 and in $riz$ tangential shear measurements for [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) cluster mass calibration made it a foundational tool for early DES [Cluster Cosmology](../concepts/cluster-cosmology.md) pathfinder studies.[^rykoff-2016][^stern-2019]

## Related
- [Dark Energy Survey (DES)](../entities/des.md) — Survey whose Science Verification weak-lensing and cluster-finding pipelines used `ngmix`[^jarvis-2016][^rykoff-2016]
- [DECam](../entities/decam.md) — Imager providing the single-epoch $griz$ pixel data fit by `ngmix`[^jarvis-2016][^stern-2019]
- **im3shape** (`entities/im3shape`, candidate) — Independent $r$-band shear pipeline cross-checked against `ngmix` in DES SV and used to supplement five pointed cluster fields[^jarvis-2016][^stern-2019]
- [redMaPPer](../entities/redmapper.md) — Cluster finder that used `ngmix` star–galaxy separation alongside [SExtractor](../entities/sextractor.md) `MAG_AUTO` photometry in DES SVA1[^rykoff-2016]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Cluster survey whose 33 $\xi > 4.5$ clusters were mass-calibrated primarily with `ngmix` $riz$ shear profiles[^stern-2019]
- [2MASS](../entities/2mass.md) — Catalog used to mask bright stars ($J_M < 12$) in the DES SVA1 Gold footprint underlying the `ngmix` shear catalogue[^jarvis-2016][^stern-2019]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Single-epoch PSF modelling and astrometric solutions refined prior to `ngmix` multi-epoch fitting[^jarvis-2016]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used to select background source galaxies for `ngmix` cluster tangential shear profiles[^stern-2019]
- **NFW Profile** (`concepts/nfw-profile`, candidate) — Density profile model fit to `ngmix` cluster shear profiles in SPT-SZ mass calibration[^stern-2019]

## Source History
- [jarvis-2016](../sources/jarvis-2016.md) — Constructed, validated, and cross-checked the DES SV SPT-E `ngmix` multi-band shear catalogue ($6.9\,\mathrm{galaxies}\,\mathrm{arcmin}^{-2}$, $|m| < 0.05$) and recommended it as the canonical SV shear catalogue[^jarvis-2016]
- [rykoff-2016](../sources/rykoff-2016.md) — Used `ngmix` star–galaxy separation to construct the DES SVA1 [redMaPPer](../entities/redmapper.md) v6.3 catalog of 786 clusters ($\lambda > 20$, $0.2 < z < 0.9$)[^rykoff-2016]
- [stern-2019](../sources/stern-2019.md) — Used `ngmix` $riz$ shear profiles down to $R = 24.5$ as the primary weak-lensing dataset for mass calibration of 33 SPT-SZ clusters over $139\,\mathrm{deg}^2$ of DES SV data[^stern-2019]

[^jarvis-2016]: The DES Science Verification weak lensing shear catalogues. human:jarvis-m. 2016.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. human:rykoff-e-s. 2016.
[^stern-2019]: Weak-lensing analysis of SPT-selected galaxy clusters using Dark Energy Survey Science Verification data. human:stern-c. 2019.
