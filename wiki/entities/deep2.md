---
type: Entity
title: "DEEP2"
description: "Deep high-redshift spectroscopic pencil-beam galaxy survey used for clustering-redshift calibration, photometric redshift anchoring, and z ~ 1 galaxy clustering tests."
tags: ["survey", "galaxy-clustering"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:22:47Z }
sources:
  - id: "conroy-2006"
    resource: "../sources/conroy-2006.md"
    title: "Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time"
    author: "human:conroy-charlie"
    last_modified: 2006-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "mandelbaum-2005"
    resource: "../sources/mandelbaum-2005.md"
    title: "Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing"
    author: "human:mandelbaum-rachel"
    last_modified: 2005-01-01T00:00:00Z
---

# DEEP2

## Overview
DEEP2 is a deep, pencil-beam spectroscopic galaxy survey probing galaxies at $z \sim 1$ and covering the high-redshift regime $0.7 < z_\mathrm{B} \le 1.2$.[^hildebrandt-2021][^conroy-2006][^mandelbaum-2005] Across the papers in this wiki, DEEP2 serves both as a spectroscopic reference sample for calibrating [photometric redshifts](../concepts/photometric-redshifts.md) in wide-field weak-lensing surveys and as an observational clustering benchmark for testing galaxy–halo connection models at intermediate redshift.[^hildebrandt-2021][^conroy-2006][^mandelbaum-2005]

## Key Facts
- **Subtype:** survey[^hildebrandt-2021]
- **Domain:** Extragalactic spectroscopy, galaxy clustering, and weak-lensing redshift calibration[^hildebrandt-2021][^conroy-2006][^mandelbaum-2005]
- **Key Specifications:** Deep pencil-beam spectroscopic survey providing redshift coverage at $z \sim 1$ and spanning $0.7 < z_\mathrm{B} \le 1.2$ for high-redshift angular cross-correlation measurements, with overlapping spectroscopy used alongside **2SLAQ** (`entities/2slaq`, candidate) and **COMBO-17** (`entities/combo-17`, candidate) for [SDSS](../entities/sdss.md) source calibration.[^hildebrandt-2021][^conroy-2006][^mandelbaum-2005]

## Relevance
DEEP2 supports both redshift-distribution calibration in weak-lensing cosmology and tests of galaxy clustering evolution across cosmic time:[^hildebrandt-2021][^conroy-2006][^mandelbaum-2005]
- **Clustering-redshift validation in KiDS-1000:** In the fourth data release of [KiDS](../entities/kids.md) (KiDS-DR4 / KiDS-1000), DEEP2 is used alongside **zCOSMOS** (`entities/zcosmos`, candidate) and **VVDS-Deep** (`entities/vvds-deep`, candidate) at high redshift ($0.7 < z_\mathrm{B} \le 1.2$) in a clustering-redshift (CZ) angular cross-correlation analysis that independently validates self-organising map (SOM) ensemble redshift distributions $n(z)$ across five [BPZ](../entities/bpz.md) tomographic bins.[^hildebrandt-2021]
- **Photometric redshift anchoring in SDSS weak lensing:** Overlapping spectroscopy from DEEP2, together with **2SLAQ** (`entities/2slaq`, candidate) and **COMBO-17** (`entities/combo-17`, candidate), anchors source redshift distributions and [photometric redshifts](../concepts/photometric-redshifts.md) calibrations for [SDSS](../entities/sdss.md) galaxy-galaxy weak-lensing measurements of [$\Delta\Sigma(r)$](../concepts/weak-lensing-deltasigma.md) across $r < 21$, $r > 21$, and luminous red galaxy (LRG) source subsamples.[^mandelbaum-2005]
- **Benchmarking $z \sim 1$ galaxy clustering:** DEEP2 clustering measurements at $z \sim 1$ provide a key intermediate-redshift test for non-parametric $L$–$V_{\rm max}$ abundance-matching models in dissipationless $\Lambda$CDM $N$-body simulations, which reproduce the shape, amplitude, luminosity dependence, and small-scale one-halo upturn of the projected two-point correlation function over $0.1 < r_p / (h^{-1}\,{\rm Mpc}) < 10.0$.[^conroy-2006]

## Related
- [KiDS](../entities/kids.md) — uses DEEP2 in clustering-redshift validation of KiDS-1000 SOM redshift distributions over $0.7 < z_\mathrm{B} \le 1.2$[^hildebrandt-2021]
- [SDSS](../entities/sdss.md) — anchors galaxy-galaxy weak-lensing source redshift distributions with overlapping DEEP2 spectroscopy and serves as the $z \sim 0$ counterpart to DEEP2 ($z \sim 1$) in clustering comparisons[^mandelbaum-2005][^conroy-2006]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — calibrated and validated using overlapping DEEP2 spectroscopy and angular cross-correlations[^hildebrandt-2021][^mandelbaum-2005]
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — relies on DEEP2-anchored source redshift calibrations in SDSS geometric ratio systematics tests[^mandelbaum-2005]
- [Halo Model](../concepts/halo-model.md) — tested at $z \sim 1$ against DEEP2 luminosity-dependent clustering and its small-scale one-halo upturn[^conroy-2006]
- **zCOSMOS** (`entities/zcosmos`, candidate) — companion high-redshift pencil-beam spectroscopic survey used with DEEP2 in KiDS-1000 clustering-redshift validation[^hildebrandt-2021]
- **VVDS-Deep** (`entities/vvds-deep`, candidate) — companion high-redshift pencil-beam spectroscopic survey used with DEEP2 in KiDS-1000 clustering-redshift validation[^hildebrandt-2021]

## Source History
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — uses DEEP2 (with zCOSMOS and VVDS-Deep) at $0.7 < z_\mathrm{B} \le 1.2$ for clustering-redshift validation of KiDS-1000 SOM $n(z)$ distributions[^hildebrandt-2021]
- [conroy-2006](../sources/conroy-2006.md) — compares $L$–$V_{\rm max}$ abundance-matching predictions against DEEP2 galaxy clustering at $z \sim 1$ across $0.1 < r_p / (h^{-1}\,{\rm Mpc}) < 10.0$[^conroy-2006]
- [mandelbaum-2005](../sources/mandelbaum-2005.md) — uses overlapping DEEP2 spectroscopy to anchor source redshift distributions and photo-$z$ calibrations for SDSS galaxy-galaxy weak lensing[^mandelbaum-2005]

[^conroy-2006]: Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time. human:conroy-charlie. 2006.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^mandelbaum-2005]: Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing. human:mandelbaum-rachel. 2005.
