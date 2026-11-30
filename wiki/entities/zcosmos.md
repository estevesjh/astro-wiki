---
type: Entity
title: "zCOSMOS"
description: "An intermediate-redshift, narrow deep-field spectroscopic survey in the COSMOS field used to study galaxy evolution, quenching, and AGN populations out to z ~ 1."
tags: ["survey", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:45Z }
sources:
  - id: "haggard-2010"
    resource: "../sources/haggard-2010.md"
    title: "The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey"
    author: "human:haggard-daryl"
    last_modified: 2010-01-01T00:00:00Z
  - id: "peng-2010"
    resource: "../sources/peng-2010.md"
    title: "Mass and Environment as Drivers of Galaxy Evolution in SDSS and zCOSMOS and the Origin of the Schechter Function"
    author: "human:peng-ying-jie"
    last_modified: 2010-01-01T00:00:00Z
---

# zCOSMOS

## Overview
zCOSMOS is a narrow, deep-field spectroscopic redshift survey conducted in the [COSMOS](../entities/cosmos.md) field, providing intermediate-redshift galaxy spectroscopy out to $z \sim 1$.[^peng-2010][^haggard-2010] In this wiki, it serves both as an intermediate-redshift galaxy sample paired with local [SDSS](../entities/sdss.md) DR7 data to measure mass- and environment-driven quenching, and as a deep-field benchmark for comparing X-ray active galactic nucleus (AGN) fractions across redshift and survey selection regimes.[^peng-2010][^haggard-2010]

## Key Facts
- **Subtype:** survey[^peng-2010][^haggard-2010]
- **Domain:** Extragalactic galaxy evolution and AGN demographics[^peng-2010][^haggard-2010]
- **Key Specifications:** Narrow, deep-field spectroscopic survey located within the [COSMOS](../entities/cosmos.md) field, sampling intermediate-redshift galaxies out to $z \sim 1$ and supporting 5th-nearest-neighbor (5NN) projected Mpc-scale over-density ($\delta$) measurements.[^peng-2010][^haggard-2010]

## Relevance
zCOSMOS bridges low-redshift wide-field spectroscopic datasets such as [SDSS](../entities/sdss.md) and higher-redshift extragalactic evolution out to $z \sim 1$.[^peng-2010] Pairing zCOSMOS with [SDSS](../entities/sdss.md) DR7 via a consistent 5NN projected density estimator demonstrated that the effects of stellar mass and Mpc-scale environment on the quenched galaxy fraction $f_{\mathrm{red}}(m, \rho)$ are completely separable out to $z \sim 1$, with environment quenching operating without evolution at fixed over-density on $30\%$–$70\%$ of satellite galaxies and mass quenching naturally producing single and double Schechter stellar mass functions for star-forming and passive galaxies, respectively.[^peng-2010] In X-ray AGN studies, zCOSMOS also provides a narrow, deep-field reference against wider-field surveys such as ChaMP/[SDSS](../entities/sdss.md), revealing broad agreement in AGN incidence alongside systematic offsets driven by optical selection, redshift weighting, and cosmic variance.[^haggard-2010]

## Related
- [COSMOS](../entities/cosmos.md) — parent extragalactic survey field targeted by zCOSMOS spectroscopy[^peng-2010]
- [SDSS](../entities/sdss.md) — local wide-field optical survey paired with zCOSMOS for $z \sim 0$–$1$ quenching studies and wide-vs-deep AGN fraction comparisons[^peng-2010][^haggard-2010]
- [Chandra X-ray Observatory](../entities/chandra.md) — source of ChaMP X-ray AGN measurements benchmarked against zCOSMOS[^haggard-2010]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — separability of mass quenching and environment quenching established out to $z \sim 1$ using SDSS and zCOSMOS[^peng-2010]
- **Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) — empirical single and double Schechter forms explained via mass and environment quenching in SDSS and zCOSMOS[^peng-2010]

## Source History
- [peng-2010](../sources/peng-2010.md) — pairs zCOSMOS spectroscopy in [COSMOS](../entities/cosmos.md) out to $z \sim 1$ with [SDSS](../entities/sdss.md) DR7 to demonstrate the separability of mass and environment quenching and derive the origin of Schechter stellar mass functions[^peng-2010]
- [haggard-2010](../sources/haggard-2010.md) — compares the $z \le 0.7$ ChaMP/[SDSS](../entities/sdss.md) field X-ray AGN fraction against narrow, deep-field results from zCOSMOS[^haggard-2010]

[^haggard-2010]: The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey. human:haggard-daryl. 2010.
[^peng-2010]: Mass and Environment as Drivers of Galaxy Evolution in SDSS and zCOSMOS and the Origin of the Schechter Function. human:peng-ying-jie. 2010.
