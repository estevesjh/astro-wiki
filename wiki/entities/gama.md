---
type: Entity
title: "GAMA"
description: "Spectroscopic galaxy survey and group catalog (GAMA-I and GAMA DR2) used to validate cluster membership probabilities and calibrate photometric cluster redshift biases."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:21Z }
sources:
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "castignani-2016"
    resource: "../sources/castignani-2016.md"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani-g"
    last_modified: 2016-01-01T00:00:00Z
  - id: "maturi-2019"
    resource: "../sources/maturi-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi-matteo"
    last_modified: 2019-01-01T00:00:00Z
  - id: "rozo-2015b"
    resource: "../sources/rozo-2015b.md"
    title: "redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision"
    author: "human:rozo-e"
    last_modified: 2015-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
---

# GAMA

## Overview
GAMA provides spectroscopic galaxy redshifts and spectroscopic galaxy group catalogs—specifically GAMA Data Release 2 (GAMA DR2)[^rozo-2015b] and the GAMA-I ($G^3\mathrm{C}$) spectroscopic group catalog[^maturi-2019]—used as ground-truth spectroscopic benchmarks for optical galaxy cluster finders. In **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 imaging, GAMA DR2 spectroscopy is combined with SDSS DR10 redshifts to test and calibrate photometric red-galaxy membership probabilities $p_{\rm RM}$ assigned by the **redMaPPer cluster finder** (`entities/redmapper`, candidate) (v5.10) across $\approx 7000$ clusters at $z \in [0.1, 0.3]$ with at least 20 galaxy counts.[^rozo-2015b]

In **KiDS-DR3** (`entities/kids-dr3`, candidate), GAMA-I ($G^3\mathrm{C}$) spectroscopic groups serve as an external validation reference alongside SDSS-DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate), **Planck Collaboration / CMB** (`entities/planck`, candidate) SZ clusters, and **MCXC** (`entities/mcxc`, candidate) X-ray clusters for the **AMICO** (`entities/amico`, candidate) cluster catalog of $7988$ candidates at $0.1 < z < 0.8$.[^maturi-2019]

## Key Facts
- **Subtype:** survey[^rozo-2015b]
- **Domain:** cluster-cosmology[^rozo-2015b][^maturi-2019]
- **Key Specifications:** Includes GAMA DR2 spectroscopic redshifts (cross-matched within $1''$ against SDSS DR10 with a catastrophic redshift failure rate $\Delta z = |z_{\rm SDSS} - z_{\rm GAMA}| > 0.0025$ of $0.9\%$)[^rozo-2015b] and the GAMA-I ($G^3\mathrm{C}$) spectroscopic group catalog used to calibrate photometric cluster redshift biases.[^maturi-2019]

## Relevance
GAMA spectroscopy provides essential empirical calibration for photometric cluster catalogs and **Optical richness estimator (lambda)** (`concepts/cluster-richness`, candidate) measurements:
- **Membership probability and projection calibration:** Using SDSS DR10 and GAMA DR2 redshifts, the cluster velocity dispersion–richness relation $\sigma_v(\lambda, z_{\rm cen})$ is calibrated ($\sigma_p = 618.1 \pm 6.0\,\mathrm{km\,s}^{-1}$ at $\lambda_p = 33.336$ and $z_p = 0.171$, richness slope $\alpha = 0.435 \pm 0.020$, redshift slope $\beta = 0.54 \pm 0.19$, membership amplitude $p = 0.9163 \pm 0.0042$).[^rozo-2015b] After accounting for blue cluster galaxies, photometric noise bias in template $\chi^2$ values, and correlated line-of-sight structure, calibrated **redMaPPer cluster finder** (`entities/redmapper`, candidate) probabilities match spectroscopic membership rates at the $\approx 1\%$ level ($2.4\%$ overall systematic uncertainty) and yield a direct constraint on correlated **Line-of-sight projection effects (uncorrelated + correlated LSS)** (`concepts/projection-effects`, candidate) in richness ($c = 6.2\% \pm 2.2\%$).[^rozo-2015b]
- **Cluster photometric redshift bias correction:** Cross-matching **AMICO** (`entities/amico`, candidate) detections in **KiDS-DR3** (`entities/kids-dr3`, candidate) against GAMA-I ($G^3\mathrm{C}$) spectroscopic groups establishes the external user redshift correction $z_{\rm corrected} = z - 0.02\,(1+z)$ for AMICO clusters (whose redshift scatter is $\Delta z / (1+z) \sim 0.02$).[^maturi-2019] This $-0.02(1+z)$ redshift bias correction is subsequently applied in the weak-lensing mass calibration of $6962$ KiDS-DR3 AMICO clusters at $0.1 \le z < 0.6$.[^bellagamba-2019]

## Related
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — SDSS DR10 spectroscopy is combined with GAMA DR2 to calibrate redMaPPer v5.10 membership in SDSS DR8 imaging and cross-checked for redshift failure rates[^rozo-2015b]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — photometric membership probabilities $p_{\rm RM}$ are validated and calibrated against GAMA DR2 and SDSS DR10 spectroscopy[^rozo-2015b]
- **AMICO** (`entities/amico`, candidate) — KiDS-DR3 cluster catalog cross-matched against GAMA-I ($G^3\mathrm{C}$) spectroscopic groups to derive a $-0.02\,(1+z)$ redshift correction[^maturi-2019]
- **KiDS-DR3** (`entities/kids-dr3`, candidate) — imaging survey whose AMICO cluster sample is cross-checked with GAMA-I ($G^3\mathrm{C}$)[^maturi-2019] and calibrated via weak lensing after applying the $-0.02(1+z)$ correction[^bellagamba-2019]
- **Optical richness estimator (lambda)** (`concepts/cluster-richness`, candidate) — rescaled from spectroscopic membership calibration against GAMA DR2 and SDSS DR10[^rozo-2015b]
- **Line-of-sight projection effects (uncorrelated + correlated LSS)** (`concepts/projection-effects`, candidate) — correlated projection contribution to redMaPPer richness constrained at $c = 6.2\% \pm 2.2\%$ using GAMA DR2 and SDSS DR10 spectroscopy[^rozo-2015b]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — KiDS-DR3 AMICO mass calibration incorporates the GAMA-I-motivated redshift bias correction[^maturi-2019][^bellagamba-2019]

## Source History
- [rozo-2015b](../sources/rozo-2015b.md) — uses GAMA DR2 alongside SDSS DR10 spectroscopy to measure the $0.9\%$ SDSS–GAMA catastrophic redshift failure rate, calibrate $\sigma_v(\lambda, z_{\rm cen})$, validate redMaPPer v5.10 membership probabilities to $\approx 1\%$, and constrain correlated projection effects ($c = 6.2\% \pm 2.2\%$).[^rozo-2015b]
- [maturi-2019](../sources/maturi-2019.md) — cross-checks the KiDS-DR3 AMICO cluster catalog against GAMA-I ($G^3\mathrm{C}$) spectroscopic groups and derives the $z_{\rm corrected} = z - 0.02\,(1+z)$ cluster redshift correction.[^maturi-2019]
- [bellagamba-2019](../sources/bellagamba-2019.md) — applies the $-0.02(1+z)$ redshift bias correction to $6962$ KiDS-DR3 AMICO clusters at $0.1 \le z < 0.6$ for weak-lensing mass calibration.[^bellagamba-2019]
- [castignani-2016](../sources/castignani-2016.md) — develops a complementary non-parametric Bayesian photometric-redshift cluster membership method validated on *Euclid* deep-field light-cone mocks.[^castignani-2016]
- [rykoff-2016](../sources/rykoff-2016.md) — updates redMaPPer to v6.3 on **Dark Energy Survey (DES)** (`entities/des`, candidate) Science Verification and SDSS DR8 data with spectroscopic red-sequence self-calibration.[^rykoff-2016]

[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. Bellagamba, Fabio. 2019.
[^castignani-2016]: A new method to assign galaxy cluster membership using photometric redshifts. Castignani, G. 2016.
[^maturi-2019]: AMICO galaxy clusters in KiDS-DR3: sample properties and selection function. Maturi, Matteo. 2019.
[^rozo-2015b]: redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision. Rozo, E. 2015.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. Rykoff, E. S. 2016.
