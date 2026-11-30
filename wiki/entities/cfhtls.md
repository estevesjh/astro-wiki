---
type: Entity
title: "Canada-France-Hawaii Telescope Legacy Survey (CFHTLS)"
description: "An optical imaging survey whose public and Deep photometry is used for weak lensing mass calibration of galaxy clusters and empirical calibration of photometric redshift biases from intracluster light."
tags: ["survey", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:58Z }
sources:
  - id: "castignani-2016"
    resource: "../sources/castignani-2016.md"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani-g"
    last_modified: 2016-01-01T00:00:00Z
  - id: "clampitt-2016"
    resource: "../sources/clampitt-2016.md"
    title: "Lensing measurements of the ellipticity of luminous red galaxies dark matter haloes"
    author: "human:joseph-clampitt"
    last_modified: 2016-01-01T00:00:00Z
  - id: "gruen-2014"
    resource: "../sources/gruen-2014.md"
    title: "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys"
    author: "human:gruen-d"
    last_modified: 2014-01-01T00:00:00Z
  - id: "gruen-2019"
    resource: "../sources/gruen-2019.md"
    title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
    author: "human:gruen-d"
    last_modified: 2019-01-01T00:00:00Z
---

# Canada-France-Hawaii Telescope Legacy Survey (CFHTLS)

## Overview
The Canada-France-Hawaii Telescope Legacy Survey (CFHTLS) provides public optical imaging and deep multi-band photometry utilized in cluster weak gravitational lensing analyses and photometric redshift (photo-$z$) systematic studies.[^gruen-2014][^gruen-2019] Within the compiled literature, public CFHTLS imaging enables direct weak lensing mass measurements of Sunyaev-Zel'dovich (SZ)-selected galaxy clusters discovered or detected by **Planck Collaboration / CMB** (`entities/planck`, candidate).[^gruen-2014]

In addition to direct cluster lensing follow-up, CFHTLS Deep photometry serves as an empirical calibration dataset for modeling how diffuse intracluster light (ICL) perturbs background source galaxy colors and photometric redshift estimates in weak lensing mass calibration.[^gruen-2019]

## Key Facts
- **Subtype:** survey[^gruen-2014]
- **Domain:** weak-lensing, cluster-cosmology, photometric-redshifts[^gruen-2014][^gruen-2019]
- **Key Specifications:** Public CFHTLS imaging provides optical data for four *Planck* SZ clusters in the 12-cluster WISCy weak lensing sample ($0.10 < z < 0.69$, masses $\sim 10^{14}\,M_\odot$ to several $10^{15}\,M_\odot$), while CFHTLS Deep photometry provides the empirical reference for calibrating ICL-induced photo-$z$ bias prescriptions applicable down to $i' \le 23.5$ (DES-like) and $i' = 25$ (LSST-like) source depths.[^gruen-2014][^gruen-2019]

## Relevance
CFHTLS plays a dual role across the cluster weak lensing studies in this wiki as both a direct imaging archive for cluster mass calibration and a photometric benchmark for systematic error modeling.[^gruen-2014][^gruen-2019] In the WISCy analysis, public CFHTLS data for four *Planck* clusters—combined with Wide-Field Imager (WFI) observations of eight additional clusters—helps establish consistency between weak lensing masses, hydrostatic X-ray masses, and **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) scaling, while revealing a $2.5\sigma$ tension with the *Planck* 2013 SZ mass-observable relation.[^gruen-2014]

Later work leverages CFHTLS Deep photometry to quantify the impact of passive-galaxy-like ICL flux adding a mild cluster rest-frame D4000 break to background star-forming galaxies, shifting inferred source redshift distributions and the lensing distance ratio $\beta = D_{ds}/D_s$.[^gruen-2019] This CFHTLS-calibrated prescription demonstrates that ICL photo-$z$ biases remain below $1\%$–$2\%$ outside $200\ \mathrm{kpc}$ for **DES Year 1** (`entities/des-y1`, candidate)-depth catalogs ($i' \le 23.5$), whereas $1\%$ biases extend roughly twice as far in radius for deeper **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate)-like catalogs ($i' = 25$).[^gruen-2019]

## Related
- **Planck Collaboration / CMB** (`entities/planck`, candidate) — public CFHTLS imaging is used for weak lensing mass calibration of four *Planck* SZ-selected clusters[^gruen-2014]
- **DES Year 1** (`entities/des-y1`, candidate) — **redMaPPer cluster finder** (`entities/redmapper`, candidate) ICL measurements are combined with a CFHTLS Deep-calibrated photo-$z$ bias prescription[^gruen-2019]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — CFHTLS Deep-calibrated ICL photo-$z$ bias modeling is extrapolated to LSST-like ($i' = 25$) depths[^gruen-2019]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — part of the joint WISCy SZ cluster weak lensing comparison alongside CFHTLS-imaged *Planck* clusters[^gruen-2014]
- **Multiwavelength Mass Calibration** (`concepts/multiwavelength-calibration`, candidate) — CFHTLS weak lensing masses calibrate SZ and X-ray cluster observables[^gruen-2014]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — domain of cluster mass-observable calibration and lensing systematic control supported by CFHTLS data[^gruen-2014][^gruen-2019]

## Source History
- [gruen-2019](../sources/gruen-2019.md) — uses CFHTLS Deep photometry to calibrate an empirical photo-$z$ bias prescription for evaluating diffuse intracluster light contamination in DES-like and LSST-like weak lensing surveys.[^gruen-2019]
- [gruen-2014](../sources/gruen-2014.md) — analyzes public CFHTLS imaging for four *Planck* SZ-selected clusters in the 12-cluster WISCy weak lensing mass calibration study.[^gruen-2014]

[^gruen-2014]: Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys. Gruen, D. 2014.
[^gruen-2019]: Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing. Gruen, D. 2019.
