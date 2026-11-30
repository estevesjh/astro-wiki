---
type: Entity
title: "4-meter Multi-Object Spectroscopic Telescope (4MOST)"
description: "Upcoming Stage-IV spectroscopic survey and follow-up program supporting photometric redshift calibration, eROSITA X-ray cluster and AGN identification, optical cluster calibration, and multi-probe cosmology."
tags: ["survey", "spectroscopy"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "biffi-2018"
    resource: "../sources/biffi-2018.md"
    title: "AGN contamination of galaxy-cluster thermal X-ray emission: predictions for eRosita from cosmological simulations"
    author: "human:biffi-v"
    last_modified: 2018-01-01T00:00:00Z
  - id: "bulbul-2024"
    resource: "../sources/bulbul-2024.md"
    title: "The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere"
    author: "human:bulbul-e"
    last_modified: 2024-01-01T00:00:00Z
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
  - id: "heymans-2021"
    resource: "../sources/heymans-2021.md"
    title: "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints"
    author: "human:heymans-catherine"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
  - id: "myles-2025"
    resource: "../sources/myles-2025.md"
    title: "Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI"
    author: "human:myles-j"
    last_modified: 2025-01-01T00:00:00Z
  - id: "the-2018"
    resource: "../sources/the-2018.md"
    title: "The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document"
    author: "human:the-lsst-dark-energy-science-collaboration"
    last_modified: 2018-01-01T00:00:00Z
---

# 4-meter Multi-Object Spectroscopic Telescope (4MOST)

## Overview
The 4-meter Multi-Object Spectroscopic Telescope (4MOST) is an upcoming Stage-IV multi-object spectrograph and spectroscopic follow-up survey referenced across weak lensing, X-ray cluster, and multi-probe cosmology studies[^myles-2025][^bulbul-2024][^joachimi-2021]. Across the supporting literature, 4MOST is positioned alongside [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) and **PFS** (`entities/pfs`, candidate) as a next-generation spectroscopic facility providing redshifts for photometric calibration, galaxy clustering, and cluster follow-up[^myles-2025][^hildebrandt-2021][^joachimi-2021].

Within the cosmological and cluster-astrophysics surveys covered in this wiki, 4MOST serves three recurring functions: (1) supplying spectroscopic training and cross-correlation calibration samples for [Photometric Redshifts](../concepts/photometric-redshifts.md) in wide-field weak lensing surveys[^the-2018][^hildebrandt-2021], (2) delivering optical spectroscopic follow-up for [SRG/eROSITA (eRASS1)](../entities/erosita.md) X-ray galaxy clusters and active galactic nuclei (AGN)[^biffi-2018][^bulbul-2024], and (3) enabling future calibration of optical cluster [Line-of-Sight Projection Effects](../concepts/projection-effects.md) and joint $6\times2\mathrm{pt}$ large-scale structure analyses[^myles-2025][^heymans-2021].

## Key Facts
- **Subtype:** survey[^bulbul-2024][^joachimi-2021]
- **Domain:** Extragalactic spectroscopy, photometric redshift calibration, X-ray cluster/AGN follow-up, and multi-probe cosmology[^myles-2025][^biffi-2018][^the-2018]
- **Key Specifications:** Upcoming Stage-IV 4-meter multi-object spectroscopic survey planned for wide-field cosmological redshift calibration and X-ray/optical cluster follow-up (specific instrumental parameters such as fiber count, spectral resolution, wavelength range, and footprint area are not detailed in the provided source summaries)[^myles-2025][^bulbul-2024][^biffi-2018]

## Relevance
Across the studies in this wiki, 4MOST represents a key forthcoming spectroscopic dataset for mitigating observational and astrophysical systematics in Stage-IV cosmology:

- **Photometric redshift training and clustering-redshift calibration:** In the [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) Science Requirements Document, 4MOST—together with [DESI](../entities/desi.md) and **C3R2** (`entities/c3r2`, candidate)—is assumed to supply spectroscopic samples for [Photometric Redshifts](../concepts/photometric-redshifts.md) training and angular cross-correlation calibration for [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) Y1 ($12{,}300\ \mathrm{deg}^2$) and Y10 ($14{,}300\ \mathrm{deg}^2$) analyses targeting a combined [Dark Energy Task Force (DETF)](../entities/detf.md) Figure of Merit above $500$[^the-2018]. Similarly, following Stage-III [KiDS](../entities/kids.md) (KiDS-1000, $777.4\ \mathrm{deg}^2$ effective area) calibration using **Self-Organising Map (SOM)** (`concepts/self-organising-map`, candidate) re-weighting and **Clustering Redshifts (CZ)** (`concepts/clustering-redshifts`, candidate), 4MOST is identified alongside [DESI](../entities/desi.md), **WEAVE** (`entities/weave`, candidate), **PFS** (`entities/pfs`, candidate), **C3R2** (`entities/c3r2`, candidate), **PAUS** (`entities/paus`, candidate), and **J-PAS** (`entities/j-pas`, candidate) as a key upcoming calibration survey needed to meet Stage-IV weak-lensing redshift precision requirements[^hildebrandt-2021].
- **eROSITA X-ray AGN and cluster follow-up:** Using synthetic pointed eROSITA observations built from [Magneticum](../entities/magneticum.md) simulations with **PHOX** (`entities/phox`, candidate) and **SIXTE** (`entities/sixte`, candidate), Biffi et al. show that central or projected AGN frequently dominate soft X-ray ($0.5\text{--}2\ \mathrm{keV}$) fluxes in low- and intermediate-mass clusters at $z \sim 1\text{--}1.5$ and in $15\text{--}25\%$ of massive clusters ($M_{500} > 10^{14}\,h^{-1}\,M_\odot$) at $z \sim 1\text{--}1.2$, highlighting 4MOST (alongside SDSS-V in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md)) as a planned spectroscopic follow-up survey for eROSITA X-ray AGN identification[^biffi-2018]. In the first [SRG/eROSITA (eRASS1)](../entities/erosita.md) Western Galactic Hemisphere catalog of $12{,}247$ optically confirmed galaxy groups and clusters over $13{,}116\ \mathrm{deg}^2$ (including a $5{,}259$-cluster cosmology sample at $\sim 95\%$ purity), 4MOST is likewise noted as a spectroscopic optical follow-up program supporting [Cluster Cosmology](../concepts/cluster-cosmology.md) and [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md)[^bulbul-2024].
- **Optical cluster projection and dynamical calibration:** Combining [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 [redMaPPer cluster finder](../entities/redmapper.md) clusters with [DESI](../entities/desi.md) DR2 and SDSS DR17 spectra demonstrates that projected member fractions $f_{\mathrm{proj}}$ are more than twice as large at low [Cluster Richness](../concepts/cluster-richness.md) as at high richness and increase by up to $25\%$ between $z \sim 0.1$ and $z \sim 0.2$[^myles-2025]. Extending these spectroscopic calibrations of [Line-of-Sight Projection Effects](../concepts/projection-effects.md) and cluster velocity dispersions to deeper Stage-IV imaging surveys such as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) motivates future follow-up with 4MOST and **PFS** (`entities/pfs`, candidate)[^myles-2025].
- **Stage-IV multi-probe ($3\times2\mathrm{pt}$ and $6\times2\mathrm{pt}$) cosmology:** In KiDS-1000 $3\times2\mathrm{pt}$ analyses combining [KiDS](../entities/kids.md) [Cosmic Shear](../concepts/cosmic-shear.md) with [BOSS](../entities/boss.md) and **2dFLenS** (`entities/2dflens`, candidate) clustering and galaxy-galaxy lensing ($\sigma_8 = 0.760^{+0.021}_{-0.023}$, in $2\sigma\text{--}3\sigma$ tension with [Planck Collaboration / CMB](../entities/planck.md) on [S8 Tension](../concepts/s8-tension.md)), 4MOST is cited alongside [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [DESI](../entities/desi.md), and the [Nancy Grace Roman Space Telescope](../entities/roman.md) as a next-generation survey motivating future $6\times2\mathrm{pt}$ joint analyses[^heymans-2021], and is similarly noted within the forthcoming Stage-IV survey landscape of weak-lensing and multi-probe methodology studies[^joachimi-2021][^eifler-2021].

## Related
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Contemporaneous Stage-IV spectroscopic survey paired with 4MOST for photo-$z$ calibration, cluster spectroscopy, and multi-probe cosmology[^myles-2025][^hildebrandt-2021][^the-2018]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray all-sky survey whose AGN and cluster catalogs motivate planned 4MOST optical spectroscopic follow-up[^bulbul-2024][^biffi-2018]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV optical imaging survey (and [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md)) relying on 4MOST for photo-$z$ calibration and future $6\times2\mathrm{pt}$ synergies[^heymans-2021][^the-2018]
- [KiDS](../entities/kids.md) — Stage-III weak lensing survey whose KiDS-1000 redshift-calibration and $3\times2\mathrm{pt}$ methodology point to 4MOST for future calibration and $6\times2\mathrm{pt}$ studies[^heymans-2021][^hildebrandt-2021][^joachimi-2021]
- **PFS** (`entities/pfs`, candidate) — Upcoming Stage-IV spectrograph frequently paired with 4MOST in cluster-calibration, redshift-calibration, and multi-probe survey landscapes[^myles-2025][^eifler-2021][^hildebrandt-2021][^joachimi-2021]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Key weak-lensing systematic calibrated via spectroscopic training and clustering cross-correlations using 4MOST[^hildebrandt-2021][^the-2018]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological framework supported by 4MOST follow-up of eROSITA X-ray clusters/AGN and optical cluster projection calibration[^myles-2025][^bulbul-2024][^biffi-2018]

## Source History
- [biffi-2018](../sources/biffi-2018.md) — Identifies 4MOST as a planned spectroscopic follow-up survey for eROSITA X-ray AGN identification in the context of AGN contamination of galaxy-cluster thermal X-ray emission[^biffi-2018].
- [the-2018](../sources/the-2018.md) — Assumes 4MOST alongside [DESI](../entities/desi.md) and **C3R2** (`entities/c3r2`, candidate) for photometric redshift training and cross-correlation calibration in LSST DESC dark energy forecasts[^the-2018].
- [eifler-2021](../sources/eifler-2021.md) — References 4MOST within the contemporary and upcoming multi-wavelength survey landscape alongside [Nancy Grace Roman Space Telescope](../entities/roman.md) High Latitude Survey forecasts[^eifler-2021].
- [heymans-2021](../sources/heymans-2021.md) — Cites 4MOST among next-generation imaging and spectroscopic surveys motivating future $6\times2\mathrm{pt}$ multi-probe cosmological analyses beyond KiDS-1000 $3\times2\mathrm{pt}$[^heymans-2021].
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — Highlights 4MOST as an upcoming spectroscopic calibration survey for future tomographic SOM and clustering-redshift calibration beyond KiDS-1000[^hildebrandt-2021].
- [joachimi-2021](../sources/joachimi-2021.md) — Notes 4MOST as a forthcoming spectroscopic survey relevant to future joint weak lensing and galaxy clustering analyses[^joachimi-2021].
- [bulbul-2024](../sources/bulbul-2024.md) — References 4MOST as a spectroscopic optical follow-up program in connection with the eRASS1 galaxy cluster and group catalog[^bulbul-2024].
- [myles-2025](../sources/myles-2025.md) — Notes 4MOST as an upcoming Stage-IV spectrograph for future optical cluster projection and dynamical mass calibration[^myles-2025].

[^biffi-2018]: AGN contamination of galaxy-cluster thermal X-ray emission: predictions for eRosita from cosmological simulations. human:biffi-v. 2018.
[^bulbul-2024]: The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere. human:bulbul-e. 2024.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. human:eifler-tim. 2021.
[^heymans-2021]: KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints. human:heymans-catherine. 2021.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
[^myles-2025]: Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI. human:myles-j. 2025.
[^the-2018]: The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document. human:the-lsst-dark-energy-science-collaboration. 2018.
