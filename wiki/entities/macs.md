---
type: Entity
title: "MAssive Cluster Survey (MACS)"
description: "An X-ray-selected survey compiling a statistically complete sample of the most X-ray luminous, massive galaxy clusters at z > 0.3 from the ROSAT All-Sky Survey."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:16Z }
sources:
  - id: "andrade-santos-2017"
    resource: "../sources/andrade-santos-2017.md"
    title: "The Fraction of Cool-core Clusters in X-Ray versus SZ Samples Using Chandra Observations"
    author: "human:andrade-santos-felipe"
    last_modified: 2017-01-01T00:00:00Z
  - id: "ebeling-2001"
    resource: "../sources/ebeling-2001.md"
    title: "MACS: A Quest for the Most Massive Galaxy Clusters in the Universe"
    author: "human:ebeling-h"
    last_modified: 2001-01-01T00:00:00Z
  - id: "ehlert-2015"
    resource: "../sources/ehlert-2015.md"
    title: "X-ray bright active galactic nuclei in massive galaxy clusters - III. New insights into the triggering mechanisms of cluster AGN"
    author: "human:ehlert-s"
    last_modified: 2015-01-01T00:00:00Z
  - id: "limousin-2010"
    resource: "../sources/limousin-2010.md"
    title: "MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54"
    author: "human:limousin-m"
    last_modified: 2010-01-01T00:00:00Z
  - id: "piffaretti-2011"
    resource: "../sources/piffaretti-2011.md"
    title: "The MCXC: a meta-catalogue of x-ray detected clusters of galaxies"
    author: "human:piffaretti-r"
    last_modified: 2011-01-01T00:00:00Z
  - id: "rossetti-2016"
    resource: "../sources/rossetti-2016.md"
    title: "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset"
    author: "human:rossetti-m"
    last_modified: 2016-01-01T00:00:00Z
  - id: "rossetti-2017"
    resource: "../sources/rossetti-2017.md"
    title: "The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias"
    author: "human:rossetti-m"
    last_modified: 2017-01-01T00:00:00Z
  - id: "von-der-linden-2014a"
    resource: "../sources/von-der-linden-2014a.md"
    title: "Weighing the Giants - I. Weak-lensing masses for 51 massive galaxy clusters: project overview, data analysis methods and cluster images"
    author: "human:von-der-linden-anja"
    last_modified: 2014-01-01T00:00:00Z
---

# MAssive Cluster Survey (MACS)

## Overview

The MAssive Cluster Survey (MACS) is an X-ray-selected galaxy cluster survey designed to compile a statistically complete sample of the most X-ray luminous—and therefore most massive—galaxy clusters at $z > 0.3$.[^ebeling-2001] It bridges the gap between well-studied local cluster samples ($z \lesssim 0.3$) and smaller, often conflicting serendipitous high-redshift X-ray cluster surveys.[^ebeling-2001] By targeting the rarest, fastest-evolving high-mass tail of the [Halo Mass Function](../concepts/halo-mass-function.md), MACS was constructed to constrain cosmological parameters such as $\Omega_0$ and $\sigma_8$ alongside the astrophysics of cluster evolution, mergers, and intracluster gas.[^ebeling-2001]

Constructed from [ROSAT](../entities/rosat.md) / [ROSAT All-Sky Survey (RASS)](../entities/rass.md) PSPC data starting with the 18,811 X-ray sources in the **RASS Bright Source Catalogue (RASS-BSC)** (`entities/rass-bsc`, candidate), MACS combines X-ray selection with optical screening and spectroscopic follow-up.[^ebeling-2001] Its cluster subsamples and extended catalogs—including the high-redshift ($z > 0.5$) subsample[^limousin-2010] and the extended ME-MACS sample[^rossetti-2017]—have subsequently served as foundational targets for [Chandra X-ray Observatory](../entities/chandra.md) follow-up, weak-lensing mass calibration, AGN population studies, and dynamical-state comparisons with [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) cluster catalogs.[^limousin-2010][^piffaretti-2011][^von-der-linden-2014a][^ehlert-2015][^rossetti-2016][^rossetti-2017]

## Key Facts

- **Subtype:** survey[^ebeling-2001]
- **Domain:** cluster-cosmology[^ebeling-2001]
- **Parent X-Ray Survey:** Drawn from [RASS](../entities/rass.md) PSPC observations (median exposure $360\text{ s}$ in the MACS footprint) and the 18,811-source **RASS-BSC** (`entities/rass-bsc`, candidate) down to a count-rate threshold of $0.05\text{ ct s}^{-1}$.[^ebeling-2001]
- **Redshift Focus:** Targets high-redshift, X-ray luminous clusters at $z > 0.3$, including a $z > 0.5$ subsample.[^ebeling-2001][^limousin-2010]
- **Flux Calibration & Optical Follow-Up:** Count rates are converted to fluxes in [XSPEC](../entities/xspec.md) using a Raymond-Smith plasma model ($Z = 0.3$, $kT = 8\text{ keV}$) with Galactic absorption; candidate screening used **APM** (`entities/apm`, candidate) and the **Digitized Sky Survey (DSS)** (`entities/dss`, candidate), followed by CCD imaging and spectroscopy on the **University of Hawaii 2.2m** (`entities/uh-2.2m`, candidate) and **Keck Telescopes** (`entities/keck`, candidate).[^ebeling-2001]
- **Extended Sample (ME-MACS):** Selected from the **RASS-BSC** (`entities/rass-bsc`, candidate) above $f_{\mathrm{RASS}}[0.1\text{--}2.4\,\mathrm{keV}] > 10^{-12}\,\mathrm{erg\,cm^{-2}\,s^{-1}}$, with 104 clusters imaged in the $0.7\text{--}2\,\mathrm{keV}$ band by [Chandra X-ray Observatory](../entities/chandra.md) and missing $L_{500}$ values supplemented from [MCXC](../entities/mcxc.md).[^rossetti-2017]

## Relevance

MACS provides a primary high-mass, intermediate-to-high-redshift ($z > 0.3$) anchor for X-ray cluster compilations and multi-wavelength mass calibration. Its sub-catalogues were incorporated into the homogenized 1,743-cluster [MCXC](../entities/mcxc.md) meta-catalogue alongside other contiguous [RASS](../entities/rass.md) surveys, with [Chandra X-ray Observatory](../entities/chandra.md) follow-up supplying $L_{500}$ and $M_{500}$ estimates.[^piffaretti-2011] Together with **Brightest Cluster Sample (BCS)** (`entities/bcs`, candidate) and [REFLEX](../entities/reflex.md), MACS supplied the target pool for *Weighing the Giants*, which measured blind weak-lensing masses for 51 X-ray-luminous clusters at $0.15 \lesssim z_{\rm Cl} \lesssim 0.7$ (half at $z > 0.4$) using [Subaru Telescope](../entities/subaru.md) Suprime-Cam and **CFHT MegaPrime / MegaCam** (`entities/cfht-megaprime`, candidate) imaging.[^von-der-linden-2014a]

Beyond mass calibration, MACS clusters are heavily used in cluster astrophysics and selection-bias studies. Individual systems such as MACS J1423.8+2404 ($z = 0.545$) have enabled joint strong- and weak-lensing tests of cluster relaxation at $z > 0.5$ with [Hubble Space Telescope (HST)](../entities/hst.md), [Subaru Telescope](../entities/subaru.md), **CFHT** (`entities/cfht`, candidate), **Keck Telescopes** (`entities/keck`, candidate), and [Chandra X-ray Observatory](../entities/chandra.md).[^limousin-2010] MACS also contributes to the 135-cluster ($0.2 < z < 0.9$) [Chandra X-ray Observatory](../entities/chandra.md) sample used to study merger-triggered X-ray AGN in massive clusters.[^ehlert-2015] Crucially, the extended ME-MACS sample serves as a benchmark X-ray-selected reference against [Planck Collaboration / CMB](../entities/planck.md) PSZ1-cosmo and ESZ samples, revealing lower cool-core and relaxed fractions in SZ-selected clusters relative to X-ray-selected samples due to X-ray cool-core and Malmquist selection biases.[^rossetti-2016][^rossetti-2017][^andrade-santos-2017]

## Related

- [ROSAT](../entities/rosat.md) / [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — parent X-ray observatory and all-sky survey underlying MACS and ME-MACS.[^ebeling-2001][^rossetti-2017]
- **RASS Bright Source Catalogue (RASS-BSC)** (`entities/rass-bsc`, candidate) — 18,811-source parent catalog from which MACS and ME-MACS candidates are selected.[^ebeling-2001][^rossetti-2017]
- [Chandra X-ray Observatory](../entities/chandra.md) — primary high-resolution X-ray follow-up facility providing MACS centroids, $L_{500}$/$M_{500}$, AGN point-source catalogs, and concentration measurements.[^limousin-2010][^piffaretti-2011][^von-der-linden-2014a][^ehlert-2015][^rossetti-2016][^rossetti-2017]
- [MCXC](../entities/mcxc.md) — meta-catalogue incorporating MACS sub-catalogues and supplying $L_{500}$ values for missing ME-MACS clusters.[^piffaretti-2011][^rossetti-2017]
- [REFLEX](../entities/reflex.md) & **Brightest Cluster Sample (BCS)** (`entities/bcs`, candidate) — complementary contiguous [RASS](../entities/rass.md) surveys used alongside MACS in [MCXC](../entities/mcxc.md), *Weighing the Giants*, and cluster AGN studies.[^ebeling-2001][^piffaretti-2011][^von-der-linden-2014a][^ehlert-2015]
- **EMSS** (`entities/emss`, candidate) — serendipitous X-ray survey serving as the primary $z > 0.3$ comparison sample for MACS.[^ebeling-2001]
- [Planck Collaboration / CMB](../entities/planck.md) — SZ cluster catalogs (PSZ1-cosmo, ESZ) compared against MACS and ME-MACS to quantify X-ray cool-core selection bias.[^rossetti-2016][^rossetti-2017][^andrade-santos-2017]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — primary cosmological application motivating MACS selection-function modeling and mass calibration.[^ebeling-2001][^von-der-linden-2014a]

## Source History

- [ebeling-2001](../sources/ebeling-2001.md) — introduces the MACS survey design, [RASS](../entities/rass.md) X-ray selection function, [XSPEC](../entities/xspec.md) flux conversion, and optical/spectroscopic follow-up strategy.[^ebeling-2001]
- [limousin-2010](../sources/limousin-2010.md) — performs joint strong- and weak-lensing, optical, spectroscopic, and X-ray analysis of MACS J1423.8+2404 ($z = 0.545$) from the $z > 0.5$ MACS subsample.[^limousin-2010]
- [piffaretti-2011](../sources/piffaretti-2011.md) — incorporates MACS sub-catalogues (with [Chandra X-ray Observatory](../entities/chandra.md) $L_{500}$/$M_{500}$ estimates) into the homogenized [MCXC](../entities/mcxc.md) meta-catalogue.[^piffaretti-2011]
- [von-der-linden-2014a](../sources/von-der-linden-2014a.md) — draws X-ray-luminous targets at $0.15 \lesssim z_{\rm Cl} \lesssim 0.7$ from MACS, **BCS** (`entities/bcs`, candidate), and [REFLEX](../entities/reflex.md) for *Weighing the Giants* weak-lensing mass calibration.[^von-der-linden-2014a]
- [ehlert-2015](../sources/ehlert-2015.md) — includes MACS clusters in a 135-cluster ($0.2 < z < 0.9$) [Chandra X-ray Observatory](../entities/chandra.md) study of X-ray-bright cluster AGN and merger triggering.[^ehlert-2015]
- [rossetti-2016](../sources/rossetti-2016.md) — references MACS [Chandra X-ray Observatory](../entities/chandra.md) follow-up and X-ray comparison samples in measuring X-ray peak–[BCG](../concepts/brightest-cluster-galaxy.md) offsets for [Planck Collaboration / CMB](../entities/planck.md) SZ clusters.[^rossetti-2016]
- [rossetti-2017](../sources/rossetti-2017.md) — uses the 104-cluster extended MACS sample (ME-MACS) as the X-ray comparison baseline against [Planck Collaboration / CMB](../entities/planck.md) PSZ1-cosmo, demonstrating X-ray cool-core bias.[^rossetti-2017]
- [andrade-santos-2017](../sources/andrade-santos-2017.md) — cites MACS cool-core comparisons from Rossetti et al. (2016, 2017) alongside [Planck Collaboration](../entities/planck.md) ESZ and [ROSAT](../entities/rosat.md) / **HIFLUGCS** (`entities/hiflugcs`, candidate) samples.[^andrade-santos-2017]

[^andrade-santos-2017]: The Fraction of Cool-core Clusters in X-Ray versus SZ Samples Using Chandra Observations. human:andrade-santos-felipe. 2017.
[^ebeling-2001]: MACS: A Quest for the Most Massive Galaxy Clusters in the Universe. human:ebeling-h. 2001.
[^ehlert-2015]: X-ray bright active galactic nuclei in massive galaxy clusters - III. New insights into the triggering mechanisms of cluster AGN. human:ehlert-s. 2015.
[^limousin-2010]: MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54. human:limousin-m. 2010.
[^piffaretti-2011]: The MCXC: a meta-catalogue of x-ray detected clusters of galaxies. human:piffaretti-r. 2011.
[^rossetti-2016]: Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset. human:rossetti-m. 2016.
[^rossetti-2017]: The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias. human:rossetti-m. 2017.
[^von-der-linden-2014a]: Weighing the Giants - I. Weak-lensing masses for 51 massive galaxy clusters: project overview, data analysis methods and cluster images. human:von-der-linden-anja. 2014.
