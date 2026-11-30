---
type: Entity
title: "VISTA Kilo-Degree Infrared Galaxy Survey (VIKING)"
description: "Five-band near-infrared imaging survey paired with the optical Kilo-Degree Survey (KiDS) to provide nine-band photometry for tomographic weak-lensing cosmology."
tags: ["survey", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:31Z }
sources:
  - id: "giblin-2021"
    resource: "../sources/giblin-2021.md"
    title: "KiDS-1000 catalogue: Weak gravitational lensing shear measurements"
    author: "human:giblin-benjamin"
    last_modified: 2021-01-01T00:00:00Z
  - id: "heymans-2021"
    resource: "../sources/heymans-2021.md"
    title: "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints"
    author: "human:heymans-catherine"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hildebrandt-2017"
    resource: "../sources/hildebrandt-2017.md"
    title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
    author: "human:hildebrandt-h"
    last_modified: 2017-01-01T00:00:00Z
  - id: "hildebrandt-2020"
    resource: "../sources/hildebrandt-2020.md"
    title: "KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data"
    author: "human:hildebrandt-h"
    last_modified: 2020-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "stolzner-2025"
    resource: "../sources/stolzner-2025.md"
    title: "KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes"
    author: "human:stolzner-benjamin"
    last_modified: 2025-01-01T00:00:00Z
  - id: "wright-2025"
    resource: "../sources/wright-2025.md"
    title: "KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey"
    author: "human:wright-angus-h"
    last_modified: 2025-01-01T00:00:00Z
---

# VISTA Kilo-Degree Infrared Galaxy Survey (VIKING)

## Overview
The VISTA Kilo-Degree Infrared Galaxy Survey (VIKING) is a five-band near-infrared (NIR) imaging survey covering the $Z, Y, J, H, K_{\rm s}$ passbands that is combined with four-band optical ($ugri$) imaging from the [Kilo-Degree Survey (KiDS)](../entities/kids.md) to deliver joint nine-band ($ugriZYJHK_{\rm s}$) forced matched-aperture photometry.[^hildebrandt-2020][^hildebrandt-2021] Adding VIKING NIR coverage to KiDS improves [Photometric Redshifts](../concepts/photometric-redshifts.md), halving high-redshift ($z > 1$) photo-$z$ scatter and outlier rates relative to optical-only KiDS-450 imaging and extending weak gravitational lensing tomography to higher redshifts across successive KiDS data releases.[^hildebrandt-2020][^wright-2025]

## Key Facts
- **Subtype:** survey
- **Domain:** Weak gravitational lensing and photometric redshifts[^hildebrandt-2020][^hildebrandt-2021]
- **Key Specifications:** Five NIR bands ($Z, Y, J, H, K_{\rm s}$) matched with optical $ugri$ imaging across $450~\mathrm{deg}^2$ ($341.3~\mathrm{deg}^2$ effective unmasked nine-band area in KV450),[^hildebrandt-2020] $1006~\mathrm{deg}^2$ ($777.4~\mathrm{deg}^2$ effective nine-band area in KiDS-1000 / DR4.1),[^giblin-2021][^heymans-2021] and $1347~\mathrm{deg}^2$ across the North Galactic Cap and South Galactic Pole stripes ($967~\mathrm{deg}^2$ masked lensing footprint in KiDS-Legacy / DR5).[^wright-2025][^stolzner-2025]

## Relevance
Optical-only four-band ($ugri$) KiDS-450 [Cosmic Shear](../concepts/cosmic-shear.md) analyses were restricted to four tomographic bins spanning $0.1 < z_{\rm B} \le 0.9$.[^hildebrandt-2017] Combining $450~\mathrm{deg}^2$ of optical KiDS imaging with VIKING NIR data in KV450 reduced $z > 1$ photometric redshift scatter and outlier rates by a factor of $\sim 2$, enabling five-bin tomography out to $z \sim 1.2$ across $\sim 12 \times 10^6$ galaxies while reducing the effective unmasked area from $360.3~\mathrm{deg}^2$ to $341.3~\mathrm{deg}^2$ due to the nine-band coverage requirement.[^hildebrandt-2020]

In KiDS-1000 (DR4), nine-band KiDS+VIKING photometry enabled [BPZ](../entities/bpz.md) redshift binning over $0.1 < z_{\rm B} \leq 1.2$ and a self-organising map (SOM) `gold` selection of $21\,262\,011$ galaxies ($n_{\rm eff,gold} = 6.17\,\mathrm{arcmin}^{-2}$) confined to the nine-dimensional magnitude volume covered by spectroscopic calibration catalogues, reducing mean-redshift calibration uncertainties compared to direct calibration.[^giblin-2021][^hildebrandt-2021] This dataset anchored the KiDS-1000 $3\times 2\mathrm{pt}$ joint analysis with [BOSS](../entities/boss.md) and **2dFLenS** (`entities/2dflens`, candidate), which found a $\sim 2\sigma$–$3\sigma$ offset in [$S_8$ Tension](../concepts/s8-tension.md) against [Planck](../entities/planck.md).[^heymans-2021]

In the completed KiDS-Legacy (DR5) release, pairing the full $1347~\mathrm{deg}^2$ of nine-band KiDS+VIKING imaging with $23~\mathrm{deg}^2$ of deep spectroscopic calibration fields (**KiDZ** (`entities/kidz`, candidate), containing $2.4$–$5.0\times$ more spectra than KiDS-1000) extended the lensed source sample to six tomographic bins across $0.1 < z_{\rm B} \leq 2.0$ ($\approx 43$ million masked sources with $n_{\rm eff} = 8.79\,\mathrm{arcmin}^{-2}$), yielding $S_8 = 0.815^{+0.016}_{-0.021}$ in $0.76\sigma$ agreement with [Planck](../entities/planck.md).[^wright-2025][^stolzner-2025]

## Related
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — optical $ugri$ survey combined with VIKING for nine-band $ugriZYJHK_{\rm s}$ forced matched-aperture photometry[^hildebrandt-2020][^wright-2025]
- [BPZ](../entities/bpz.md) — photometric redshift code applied to nine-band KiDS+VIKING photometry to define tomographic source bins[^giblin-2021][^hildebrandt-2021]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — improved at $z > 1$ by a factor of $\sim 2$ in scatter and outlier rate through VIKING NIR bands[^hildebrandt-2020]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary weak-lensing probe enabled across KV450, KiDS-1000, and KiDS-Legacy[^hildebrandt-2020][^wright-2025]
- [$S_8$ Tension](../concepts/s8-tension.md) — structure growth constraints probed across successive KiDS+VIKING releases relative to [Planck](../entities/planck.md)[^hildebrandt-2020][^heymans-2021][^wright-2025]

## Source History
- [wright-2025](../sources/wright-2025.md) — combines $1347~\mathrm{deg}^2$ of nine-band KiDS DR5 + VIKING imaging with KiDZ calibration out to $z_{\rm B} \leq 2.0$
- [stolzner-2025](../sources/stolzner-2025.md) — tests internal and external consistency of the nine-band $ugriZYJHK_{\rm s}$ KiDS-Legacy (DR5) cosmic shear dataset
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — calibrates SOM and clustering redshift distributions in nine-dimensional KiDS+VIKING magnitude space for KiDS-1000
- [heymans-2021](../sources/heymans-2021.md) — uses nine-band KiDS+VIKING imaging over $1006~\mathrm{deg}^2$ ($777~\mathrm{deg}^2$ effective) in the KiDS-1000 $3\times 2\mathrm{pt}$ analysis
- [giblin-2021](../sources/giblin-2021.md) — validates the KiDS-1000 shear catalogue across the nine-band $ugriZYJHK_{\rm s}$ effective footprint
- [hildebrandt-2020](../sources/hildebrandt-2020.md) — introduces KV450, combining $450~\mathrm{deg}^2$ of optical KiDS and five-band VIKING NIR imaging
- [hildebrandt-2017](../sources/hildebrandt-2017.md) — establishes the four-band optical-only KiDS-450 baseline preceding the addition of VIKING NIR data

[^giblin-2021]: KiDS-1000 catalogue: Weak gravitational lensing shear measurements. human:giblin-benjamin. 2021.
[^heymans-2021]: KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints. human:heymans-catherine. 2021.
[^hildebrandt-2017]: KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing. human:hildebrandt-h. 2017.
[^hildebrandt-2020]: KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data. human:hildebrandt-h. 2020.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^stolzner-2025]: KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes. human:stolzner-benjamin. 2025.
[^wright-2025]: KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey. human:wright-angus-h. 2025.
