---
type: Entity
title: "SExtractor"
description: "Source-extraction and photometry software providing automatic aperture (`MAG_AUTO`) and related catalog measurements used in DES and DELVE imaging pipelines."
tags: ["code", "photometry"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:34:39Z }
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
  - id: "gruen-2019"
    resource: "../sources/gruen-2019.md"
    title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
    author: "human:gruen-d"
    last_modified: 2019-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
  - id: "zuntz-2018"
    resource: "../sources/zuntz-2018.md"
    title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
    author: "human:zuntz-j"
    last_modified: 2018-01-01T00:00:00Z
---

# SExtractor

## Overview
`SExtractor` is used within wide-field optical imaging pipelines to extract object catalogs and automatic aperture photometry (`MAG_AUTO`) for galaxy cluster finding and photometric survey releases.[^rykoff-2016] In **Dark Energy Survey (DES)** (`entities/des`, candidate) Science Verification (SV / SVA1) imaging, `SExtractor` `MAG_AUTO` photometry is paired with `ngmix` star/galaxy separation as the photometric input to **redMaPPer cluster finder** (`entities/redmapper`, candidate) (`v6.3`).[^rykoff-2016]

Across the broader DES and **DELVE** (`entities/delve`, candidate) ecosystem represented in the supporting sources, wide-area **DECam** (`entities/decam`, candidate) exposures processed through the **DESDM** (`entities/desdm`, candidate) pipeline deliver `MAG_AUTO` and `MAG_PSF` photometry along with `SPREAD_MODEL`-based morphology flags (`EXTENDED_CLASS_{G,R,I,Z}`).[^drlica-wagner-2021][^drlica-wagner-2022] Downstream DES Year 1 (Y1) object catalogs (`Gold`) and multi-band photometry similarly underpin weak lensing shape measurements, intracluster light (ICL) photo-$z$ bias assessments, and stellar-mass cluster proxy calibration.[^zuntz-2018][^gruen-2019][^palmese-2020] *(Note: among the supporting source summaries, `rykoff-2016` names `SExtractor` explicitly, whereas the other five summaries describe the shared DES/DELVE catalog outputs, astrometric/photometric pipelines, or downstream cluster and lensing catalogs.)*[^rykoff-2016][^drlica-wagner-2021][^drlica-wagner-2022][^zuntz-2018][^gruen-2019][^palmese-2020]

## Key Facts
- **Subtype:** code
- **Domain:** photometry / optical-surveys[^rykoff-2016][^drlica-wagner-2021]
- **Key Specifications:** Provides `MAG_AUTO` automatic aperture photometry in DES SVA1 over a $148\,\mathrm{deg}^2$ fiducial footprint ($\sim 100\,\mathrm{deg}^2$ effective area after masking), used alongside `ngmix` star/galaxy separation for **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster finding.[^rykoff-2016] In **DELVE** (`entities/delve`, candidate) DR1 and DR2 (`DESDM`-processed **DECam** (`entities/decam`, candidate) imaging), catalog columns include `MAG_AUTO`, `MAG_PSF`, interstellar extinction (`EXTINCTION_b`), and `SPREAD_MODEL`-based morphology classes (`EXTENDED_CLASS_{G,R,I,Z}` taking values $-9, 0, 1, 2, 3$).[^drlica-wagner-2021][^drlica-wagner-2022]

## Relevance
Accurate object detection, aperture photometry, and star/galaxy separation are foundational inputs for both optical cluster selection and weak gravitational lensing analyses in DES and DELVE.[^rykoff-2016][^drlica-wagner-2021][^zuntz-2018] In DES SVA1, `SExtractor` `MAG_AUTO` photometry enabled **redMaPPer cluster finder** (`entities/redmapper`, candidate) `v6.3` to construct a locally volume-limited catalog of 786 clusters with richness $\lambda > 20$ over $0.2 < z < 0.9$, achieving photometric redshift uncertainties of $\sigma_z/(1+z) \sim 0.01$ for $z \lesssim 0.7$.[^rykoff-2016]

In **DES Year 1** (`entities/des-y1`, candidate) and DELVE releases, downstream analyses depend critically on photometric completeness, deblending limits, and star–galaxy classification: DELVE DR1 compiles 215 columns for $\sim 520$ million sources over $\sim 5000\,\mathrm{deg}^2$ and DELVE DR2 compiles 126 columns per object with $\mathrm{S/N}=5$ PSF depth defined at median uncertainty $\delta m = 0.2171\ \mathrm{mag}$ on $N_{\rm side} = 1024$ HEALPix pixels.[^drlica-wagner-2021][^drlica-wagner-2022] Meanwhile, DES Y1 weak lensing shape catalogs (`METACALIBRATION` with 34.8 million objects and `IM3SHAPE` with 21.9 million objects over $1500\,\mathrm{deg}^2$) start from the DES Y1 `Gold` object catalog (`SCAMP` single-epoch astrometry at 200–300 mas RMS vs. UCAC-4), ICL photo-$z$ biases remain $< 1\%$–$2\%$ outside $200\ \mathrm{kpc}$ down to DES member deblending limits ($i' = 22.5$), and DES Y1/Y3 photometry supports stellar-mass proxy ($\mu_\star$) calibration across 87,297 redMaPPer clusters and 129 X-ray-matched systems.[^zuntz-2018][^gruen-2019][^palmese-2020]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — primary survey whose SVA1 imaging uses `SExtractor` `MAG_AUTO` photometry and whose `DESDM` pipeline processes wide-area DECam data[^rykoff-2016][^drlica-wagner-2021]
- **DES Year 1** (`entities/des-y1`, candidate) — survey release whose `Gold` object catalog, ICL deblending limits, and Y1A1 photometry underpin lensing and cluster mass-proxy studies[^zuntz-2018][^gruen-2019][^palmese-2020]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster finder fed by `SExtractor` `MAG_AUTO` photometry in DES SVA1[^rykoff-2016]
- **DECam** (`entities/decam`, candidate) — wide-field imager ($3\,\mathrm{deg}^2$ field of view) supplying the $g, r, i, z$ exposures for DES and DELVE catalogs[^drlica-wagner-2021][^zuntz-2018]
- **DESDM** (`entities/desdm`, candidate) — data management pipeline used to process wide-area DELVE and DES exposures consistently[^drlica-wagner-2021]
- **DELVE** (`entities/delve`, candidate) — DECam survey releasing `MAG_AUTO`, `MAG_PSF`, and `SPREAD_MODEL`-based catalog products in DR1 and DR2[^drlica-wagner-2021][^drlica-wagner-2022]
- **Cluster Richness** (`concepts/cluster-richness`, candidate) — optical richness $\lambda$ measured on photometric member catalogs in DES SVA1 and Y1[^rykoff-2016][^palmese-2020]

## Source History
- [rykoff-2016](../sources/rykoff-2016.md) — Explicitly uses `SExtractor` `MAG_AUTO` photometry (with `ngmix` star/galaxy separation) in DES SVA1 ($148\,\mathrm{deg}^2$) as input to redMaPPer `v6.3` (786 clusters, $\lambda > 20$).[^rykoff-2016]
- [zuntz-2018](../sources/zuntz-2018.md) — Builds DES Y1 weak lensing shape catalogs (`METACALIBRATION` and `IM3SHAPE`) over $1500\,\mathrm{deg}^2$ from the DES Y1 `Gold` object catalog and `SCAMP` astrometry.[^zuntz-2018]
- [gruen-2019](../sources/gruen-2019.md) — Evaluates ICL contamination of background-galaxy photometry and photo-$z$ estimates for DES Y1 redMaPPer lensing ($i' \le 23.5$ sources, deblending to $i' = 22.5$) and LSST-like depth ($i' = 25$).[^gruen-2019]
- [palmese-2020](../sources/palmese-2020.md) — Uses DES Y1 redMaPPer clusters and deeper DES Y3 Multi-Object Fitting (MOF) photometry (relative to the DES Y1A1 gold limit $i = 22.9$) to calibrate the stellar-mass proxy $\mu_\star$.[^palmese-2020]
- [drlica-wagner-2021](../sources/drlica-wagner-2021.md) — Presents DELVE DR1 ($\sim 520$ million sources over $\sim 5000\,\mathrm{deg}^2$) processed with `DESDM`, providing 215 columns including `MAG_PSF` and `MAG_AUTO`.[^drlica-wagner-2021]
- [drlica-wagner-2022](../sources/drlica-wagner-2022.md) — Presents DELVE DR2 (`DELVE_DR2.OBJECTS`, 126 columns in $g, r, i, z$) including `MAG_AUTO`, `MAG_PSF`, and `SPREAD_MODEL`-based `EXTENDED_CLASS_{G,R,I,Z}` morphology classification.[^drlica-wagner-2022]

[^drlica-wagner-2021]: The DECam Local Volume Exploration Survey: Overview and First Data Release. Drlica-Wagner, A. 2021.
[^drlica-wagner-2022]: The DECam Local Volume Exploration Survey Data Release 2. Drlica-Wagner, A. 2022.
[^gruen-2019]: Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing. Gruen, D. 2019.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. Palmese, A. 2020.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. Rykoff, E. S. 2016.
[^zuntz-2018]: Dark Energy Survey Year 1 results: weak lensing shape catalogues. Zuntz, J. 2018.
