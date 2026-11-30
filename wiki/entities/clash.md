---
type: Entity
title: "Cluster Lensing And Supernova survey with Hubble (CLASH)"
description: "A Hubble Space Telescope multi-band cluster survey combining space-based strong lensing and wide-field ground-based weak lensing to measure cluster mass profiles and test LCDM structure formation."
tags: ["survey", "cluster-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:22:36Z }
sources:
  - id: "lotz-2019"
    resource: "../sources/lotz-2019.md"
    title: "Gone after one orbit: How cluster environments quench galaxies"
    author: "human:lotz-marcel"
    last_modified: 2019-01-01T00:00:00Z
  - id: "meneghetti-2014"
    resource: "../sources/meneghetti-2014.md"
    title: "The MUSIC of CLASH: predictions on the concentration-mass relation"
    author: "human:m-meneghetti"
    last_modified: 2014-01-01T00:00:00Z
  - id: "palmese-2016"
    resource: "../sources/palmese-2016.md"
    title: "Comparing Dark Energy Survey and HST-CLASH observations of the galaxy cluster RXC J2248.7-4431: implications for stellar mass versus dark matter"
    author: "human:palmese-a"
    last_modified: 2016-01-01T00:00:00Z
  - id: "umetsu-2014"
    resource: "../sources/umetsu-2014.md"
    title: "CLASH: Weak-Lensing Shear-and-Magnification Analysis of 20 Galaxy Clusters"
    author: "human:keiichi-umetsu"
    last_modified: 2014-01-01T00:00:00Z
  - id: "umetsu-2017"
    resource: "../sources/umetsu-2017.md"
    title: "Lensing Constraints on the Mass Profile Shape and the Splashback Radius of Galaxy Clusters"
    author: "human:umetsu-keiichi"
    last_modified: 2017-01-01T00:00:00Z
---

# Cluster Lensing And Supernova survey with Hubble (CLASH)

## Overview
The Cluster Lensing And Supernova survey with Hubble (CLASH) is a galaxy cluster survey conducted with the [Hubble Space Telescope (HST)](../entities/hst.md) that targets massive clusters at intermediate redshifts ($0.19 \lesssim z \lesssim 0.69$)[^umetsu-2014][^palmese-2016]. Its primary weak- and strong-lensing sample consists of 20 galaxy clusters divided into 16 X-ray-regular (X-ray-selected) systems and 4 high-magnification systems[^umetsu-2014].

By pairing deep 17-band HST imaging in cluster cores with wide-field multi-color ground-based imaging—primarily from Suprime-Cam on the [Subaru Telescope](../entities/subaru.md)—CLASH enables joint strong-lensing, weak-lensing shear, and count-depletion magnification reconstructions of individual and stacked cluster mass density profiles from core scales out to and beyond the virial radius[^umetsu-2014][^palmese-2016][^umetsu-2017].

## Key Facts
- **Subtype:** survey[^umetsu-2014]
- **Domain:** cluster-lensing[^umetsu-2014][^umetsu-2017]
- **Key Specifications:**
  - **Cluster Sample:** 20 massive clusters across $0.19 \lesssim z \lesssim 0.69$, comprising 16 X-ray-selected regular clusters ($T_X > 5\,\mathrm{keV}$, effective redshift $z_\mathrm{l}^\mathrm{eff} = 0.337$, median $\overline{z}_\mathrm{l} = 0.352$, $5 \lesssim M_\mathrm{vir}/(10^{14}\,M_\odot\,h^{-1}) \lesssim 30$) and 4 high-magnification clusters[^umetsu-2014][^umetsu-2017].
  - **Imaging & Depth:** 17-band HST photometry spanning $2000\text{--}17000\,\mathrm{\AA}$ (yielding $3\,471$ sources over $\sim 5'\times 4'$ at $\gtrsim 2$ mag deeper $10\sigma$ sensitivity than [Dark Energy Survey (DES)](../entities/des.md) Science Verification imaging for RXC J2248.7--4431), complemented by wide-field Subaru/Suprime-Cam multi-color imaging[^umetsu-2014][^palmese-2016].
  - **Selection & Morphology:** X-ray morphological regularity selection yields an expected relaxed fraction of $\sim 70\%$ with minimal orientation bias, though line-of-sight un-relaxed systems shift the average 2D concentration upward by $\sim 11 \pm 3\%$ relative to an unbiased halo sample[^meneghetti-2014][^umetsu-2017].

## Relevance
CLASH provides a benchmark dataset for testing $\Lambda$CDM predictions of the halo concentration–mass ($c$–$M$) relation and outer halo density profiles[^umetsu-2014][^meneghetti-2014][^umetsu-2017]. Stacked tangential-shear profiles of the 16 X-ray-selected CLASH clusters ($200\text{--}3500\,\mathrm{kpc}\,h^{-1}$) reach a total signal-to-noise ratio of $\simeq 25$, yielding a **Navarro–Frenk–White (NFW) density profile** (`concepts/nfw-profile`, candidate) concentration of $c_{200{\rm c}} = 4.01^{+0.35}_{-0.32}$ at $M_{200{\rm c}} = 1.34^{+0.10}_{-0.09} \times 10^{15}\,M_\odot\,h_{70}^{-1}$ and an Einasto shape parameter $\alpha_{\rm E} = 0.191^{+0.071}_{-0.068}$[^umetsu-2014]. Forward-modeling radially rescaled strong-lensing, weak-lensing shear, and magnification profiles of the same 16 clusters tightens the concentration constraint to $c_\mathrm{200c} = 3.66 \pm 0.11$ at $M_\mathrm{200c} \simeq 1.0 \times 10^{15}\,M_\odot\,h^{-1}$ and places a 68% confidence lower limit on the [Splashback Radius](../concepts/splashback-radius.md) of $R_\mathrm{sp}/r_\mathrm{200m} > 0.89$ ($R_\mathrm{sp} > 1.83\,\mathrm{Mpc}\,h^{-1}$)[^umetsu-2017].

Beyond lensing mass profiles, CLASH serves as an empirical validation and simulation benchmark across cluster astrophysics[^palmese-2016][^lotz-2019]. Its 17-band HST catalogue of RXC J2248.7--4431 ($z = 0.3475$) acts as a deeper space-based truth table to calibrate star/galaxy separation, [Photometric Redshifts](../concepts/photometric-redshifts.md), and stellar mass estimates in ground-based [Dark Energy Survey (DES)](../entities/des.md) imaging[^palmese-2016], while CLASH observations of MACS J1206.2-0847 ($z = 0.44$) provide velocity-anisotropy benchmarks for testing satellite orbital kinematics and **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) in [Magneticum Pathfinder](../entities/magneticum.md) hydrodynamical simulations[^lotz-2019].

## Related
- [Hubble Space Telescope (HST)](../entities/hst.md) — primary space-based observatory providing 17-band core imaging for CLASH[^umetsu-2014][^palmese-2016].
- [Subaru Telescope](../entities/subaru.md) — provides wide-field Suprime-Cam multi-color imaging for CLASH weak-lensing shear and magnification reconstructions[^umetsu-2014].
- [Chandra X-ray Observatory](../entities/chandra.md) — basis for X-ray morphological regularity selection modeling of the CLASH sample[^meneghetti-2014].
- [Dark Energy Survey (DES)](../entities/des.md) — wide-field ground-based survey validated against deeper 17-band HST-CLASH observations in RXC J2248.7--4431[^palmese-2016].
- [Magneticum Pathfinder](../entities/magneticum.md) — cosmological hydrodynamical simulation compared against CLASH velocity-anisotropy measurements of MACS J1206.2-0847[^lotz-2019].
- **MUSIC-2** (`entities/music-2`, candidate) — non-radiative N-body/SPH re-simulations used to predict the CLASH $c$–$M$ relation and selection biases[^meneghetti-2014].
- [Halo Model](../concepts/halo-model.md) — theoretical framework (including the two-halo term) tested against stacked CLASH mass profiles[^umetsu-2014].
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight structure and orientation effects accounted for when interpreting CLASH concentrations[^umetsu-2014][^meneghetti-2014].
- [Splashback Radius](../concepts/splashback-radius.md) — outer profile steepening feature constrained to $R_\mathrm{sp}/r_\mathrm{200m} > 0.89$ using radially rescaled CLASH lensing profiles[^umetsu-2017].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — DES photo-$z$ performance calibrated against 17-band CLASH photometry[^palmese-2016].

## Source History
- [umetsu-2014](../sources/umetsu-2014.md) — performs joint Subaru weak-lensing shear and magnification analysis of 20 CLASH clusters and measures the stacked $c$–$M$ relation of the 16 X-ray-selected clusters.
- [meneghetti-2014](../sources/meneghetti-2014.md) — uses **MUSIC-2** (`entities/music-2`, candidate) halos and synthetic Chandra images to quantify X-ray selection, projection, and orientation biases for CLASH.
- [palmese-2016](../sources/palmese-2016.md) — uses 17-band HST-CLASH observations of RXC J2248.7--4431 to validate DES Science Verification completeness, star/galaxy separation, photo-$z$ accuracy, and stellar masses.
- [umetsu-2017](../sources/umetsu-2017.md) — forward-models radially rescaled strong- and weak-lensing profiles of 16 X-ray-selected CLASH clusters to tighten $c_\mathrm{200c}$ and bound $R_\mathrm{sp}/r_\mathrm{200m}$.
- [lotz-2019](../sources/lotz-2019.md) — compares stacked [Magneticum Pathfinder](../entities/magneticum.md) satellite velocity-anisotropy profiles at $z = 0.44$ against CLASH observations of MACS J1206.2-0847.

[^lotz-2019]: Gone after one orbit: How cluster environments quench galaxies. human:lotz-marcel. 2019.
[^meneghetti-2014]: The MUSIC of CLASH: predictions on the concentration-mass relation. human:m-meneghetti. 2014.
[^palmese-2016]: Comparing Dark Energy Survey and HST-CLASH observations of the galaxy cluster RXC J2248.7-4431: implications for stellar mass versus dark matter. human:palmese-a. 2016.
[^umetsu-2014]: CLASH: Weak-Lensing Shear-and-Magnification Analysis of 20 Galaxy Clusters. human:keiichi-umetsu. 2014.
[^umetsu-2017]: Lensing Constraints on the Mass Profile Shape and the Splashback Radius of Galaxy Clusters. human:umetsu-keiichi. 2017.
