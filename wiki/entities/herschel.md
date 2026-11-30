---
type: Entity
title: "Herschel Space Observatory"
description: "Pointed far-infrared and submillimeter space observatory used for infrared luminosity measurements, obscured star-formation studies, and dust-contamination constraints in Sunyaev-Zel'dovich analyses."
tags: ["telescope", "far-infrared"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:39Z }
sources:
  - id: "amodeo-2021"
    resource: "../sources/amodeo-2021.md"
    title: "Atacama Cosmology Telescope: Modeling the gas thermodynamics in BOSS CMASS galaxies from kinematic and thermal Sunyaev-Zel'dovich measurements"
    author: "human:amodeo-stefania"
    last_modified: 2021-01-01T00:00:00Z
  - id: "euclid-2022"
    resource: "../sources/euclid-2022.md"
    title: "Euclid preparation. I. The Euclid Wide Survey"
    author: "human:euclid-collaboration"
    last_modified: 2022-01-01T00:00:00Z
  - id: "gorski-2005"
    resource: "../sources/gorski-2005.md"
    title: "HEALPix: A Framework for High-Resolution Discretization and Fast Analysis of Data Distributed on the Sphere"
    author: "human:gorski-k-m"
    last_modified: 2005-01-01T00:00:00Z
  - id: "lehmer-2016"
    resource: "../sources/lehmer-2016.md"
    title: "The Evolution of Normal Galaxy X-Ray Emission through Cosmic History: Constraints from the 6 MS Chandra Deep Field-South"
    author: "human:lehmer-b-d"
    last_modified: 2016-01-01T00:00:00Z
---

# Herschel Space Observatory

## Overview

The **Herschel Space Observatory** is a far-infrared and submillimeter space mission operated in a typical pointed-observatory observing mode.[^gorski-2005][^euclid-2022] Prior to launch, it was identified alongside **SAFIR** (`entities/safir`, candidate) as a target submillimeter/far-infrared application for the [HEALPix](../entities/healpix.md) spherical pixelization framework.[^gorski-2005]

Across the papers compiled in this wiki, Herschel imaging and catalogs bridge galaxy evolution and millimeter-wave cosmology. Its PACS $100\,\mu\mathrm{m}$ and $160\,\mu\mathrm{m}$ catalogs provide total infrared luminosity ($L_{\rm IR}$) constraints for deep extragalactic surveys, while its SPIRE-band H-ATLAS maps at $250\,\mu\mathrm{m}$, $350\,\mu\mathrm{m}$, and $500\,\mu\mathrm{m}$ provide high-frequency leverage to separate thermal dust emission from the [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) signal.[^lehmer-2016][^amodeo-2021]

## Key Facts
- **Subtype:** telescope[^gorski-2005][^lehmer-2016]
- **Domain:** Far-infrared and submillimeter astronomy; galaxy evolution and millimeter-wave foregrounds[^gorski-2005][^lehmer-2016][^amodeo-2021]
- **Key Specifications:** Pointed observatory mission providing PACS $100\,\mu\mathrm{m}$ and $160\,\mu\mathrm{m}$ catalogs (e.g., in GOODS-*Herschel*) and H-ATLAS submillimeter maps at $250\,\mu\mathrm{m}$ ($1200\ \mathrm{GHz}$), $350\,\mu\mathrm{m}$ ($857\ \mathrm{GHz}$), and $500\,\mu\mathrm{m}$ ($600\ \mathrm{GHz}$).[^euclid-2022][^lehmer-2016][^amodeo-2021]

## Relevance

Herschel plays two complementary roles in the multiwavelength studies in this wiki. In deep X-ray and optical/infrared galaxy evolution studies, GOODS-*Herschel* PACS $100\,\mu\mathrm{m}$ and $160\,\mu\mathrm{m}$ catalogs are combined with [Spitzer Space Telescope](../entities/spitzer.md) MIPS $24\,\mu\mathrm{m}$ photometry to measure obscured star formation and $L_{\rm IR}$ for normal galaxies spanning $z \approx 0\text{--}7$ in the $\approx 6\ \mathrm{Ms}$ [Chandra X-ray Observatory](../entities/chandra.md) Deep Field-South.[^lehmer-2016]

In circumgalactic and intracluster medium thermodynamics, stacked H-ATLAS submillimeter maps at $250$, $350$, and $500\,\mu\mathrm{m}$ around [BOSS](../entities/boss.md) DR10 CMASS galaxies ($0.4 < z < 0.7$, median $z = 0.55$) constrain thermal dust contamination in stacked thermal [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) profiles measured from [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR5 and [Planck](../entities/planck.md) temperature maps.[^amodeo-2021] Its pointed observing paradigm also serves as a baseline contrast when designing wide-field step-and-stare space surveys such as [Euclid](../entities/euclid.md).[^euclid-2022]

## Related
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — H-ATLAS $250/350/500\,\mu\mathrm{m}$ maps constrain thermal dust contamination in ACT DR5 + Planck tSZ stacks.[^amodeo-2021]
- [Planck](../entities/planck.md) — Combined with ACT DR5 maps in tSZ analyses that use Herschel/H-ATLAS dust constraints.[^amodeo-2021]
- [BOSS](../entities/boss.md) — CMASS galaxies ($0.4 < z < 0.7$) serve as stacking targets for Herschel/H-ATLAS dust measurements.[^amodeo-2021]
- [Spitzer Space Telescope](../entities/spitzer.md) — MIPS $24\,\mu\mathrm{m}$ photometry pairs with Herschel PACS $100/160\,\mu\mathrm{m}$ catalogs in GOODS-*Herschel*.[^lehmer-2016]
- [Chandra X-ray Observatory](../entities/chandra.md) — 6 Ms CDF-S X-ray stacking uses GOODS-*Herschel* $L_{\rm IR}$ estimates to trace normal-galaxy star-formation scaling.[^lehmer-2016]
- [Euclid](../entities/euclid.md) — Step-and-stare L2 survey mission contrasted against Herschel as a typical pointed observatory.[^euclid-2022]
- [HEALPix](../entities/healpix.md) — Spherical pixelization framework citing Herschel as a target submillimeter/far-infrared application.[^gorski-2005]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal SZ profiles require submillimeter Herschel/H-ATLAS constraints to control dust contamination.[^amodeo-2021]

## Source History
- [euclid-2022](../sources/euclid-2022.md) — Contrasted Herschel as a typical pointed observatory mission against Euclid's step-and-stare survey strategy.[^euclid-2022]
- [amodeo-2021](../sources/amodeo-2021.md) — Stacked Herschel/H-ATLAS $250\,\mu\mathrm{m}$, $350\,\mu\mathrm{m}$, and $500\,\mu\mathrm{m}$ maps around BOSS CMASS galaxies to constrain dust contamination in ACT + Planck tSZ profiles.[^amodeo-2021]
- [lehmer-2016](../sources/lehmer-2016.md) — Used GOODS-*Herschel* PACS $100\,\mu\mathrm{m}$ and $160\,\mu\mathrm{m}$ catalogs to estimate $L_{\rm IR}$ for CDF-S galaxies across $z \approx 0\text{--}7$.[^lehmer-2016]
- [gorski-2005](../sources/gorski-2005.md) — Cited Herschel as a future submillimeter/far-infrared mission targeted by the HEALPix framework.[^gorski-2005]

[^amodeo-2021]: Atacama Cosmology Telescope: Modeling the gas thermodynamics in BOSS CMASS galaxies from kinematic and thermal Sunyaev-Zel'dovich measurements. human:amodeo-stefania. 2021.
[^euclid-2022]: Euclid preparation. I. The Euclid Wide Survey. human:euclid-collaboration. 2022.
[^gorski-2005]: HEALPix: A Framework for High-Resolution Discretization and Fast Analysis of Data Distributed on the Sphere. human:gorski-k-m. 2005.
[^lehmer-2016]: The Evolution of Normal Galaxy X-Ray Emission through Cosmic History: Constraints from the 6 MS Chandra Deep Field-South. human:lehmer-b-d. 2016.
