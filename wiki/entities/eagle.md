---
type: Entity
title: "EAGLE simulations"
description: "Cosmological hydrodynamical simulation suite calibrated to z=0 galaxy properties and extended to massive galaxy clusters via the Cluster-EAGLE and Hydrangea zoom-in projects."
tags: ["simulation", "galaxy-formation"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:11Z }
sources:
  - id: "bahe-2017"
    resource: "../sources/bahe-2017.md"
    title: "The Hydrangea simulations: galaxy formation in and around massive clusters"
    author: "human:bahe-yannick-m"
    last_modified: 2017-01-01T00:00:00Z
  - id: "barnes-2017"
    resource: "../sources/barnes-2017.md"
    title: "The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies"
    author: "human:barnes-david-j"
    last_modified: 2017-01-01T00:00:00Z
  - id: "davies-2026"
    resource: "../sources/davies-2026.md"
    title: "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations"
    author: "human:davies-jonathan-j"
    last_modified: 2026-01-01T00:00:00Z
  - id: "huang-2021"
    resource: "../sources/huang-2021.md"
    title: "Dark energy survey year 1 results: Constraining baryonic physics in the Universe"
    author: "human:huang-hung-jin"
    last_modified: 2021-01-01T00:00:00Z
  - id: "popesso-2025b"
    resource: "../sources/popesso-2025b.md"
    title: "Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters"
    author: "human:popesso-p"
    last_modified: 2025-01-01T00:00:00Z
---

# EAGLE simulations

## Overview
The EAGLE simulations are a suite of cosmological hydrodynamical galaxy formation simulations whose largest periodic volume is `Ref-L100N1504` (`barnes-2017`)[^barnes-2017]. Its `AGNdT9` subgrid galaxy formation model was calibrated to match the $z=0$ field galaxy stellar mass function, the galaxy size–mass relation, and the black hole mass–stellar mass relation[^barnes-2017][^popesso-2025b]. EAGLE also serves as the predecessor to the **COLIBRE** (`entities/colibre`, candidate) simulation suite, which replaces EAGLE's subgrid interstellar medium (ISM) and feedback prescriptions with a cold, multiphase ISM down to $\approx 10\,\mathrm{K}$ via the `CHIMES` non-equilibrium chemical network coupled to dust grain evolution, alongside updated supernova and AGN feedback models[^davies-2026].

To study massive galaxy clusters without recalibrating subgrid physics on cluster scales, the **Cluster-EAGLE (C-EAGLE)** (`entities/c-eagle`, candidate) and **Hydrangea** (`entities/hydrangea`, candidate) projects apply the EAGLE `AGNdT9` model to zoom-in simulations of 30 clusters ($10^{14} < M_{200}/\mathrm{M}_{\odot} < 10^{15.4}$) selected from a $3.2\,\mathrm{Gpc}$ parent box at the same mass and spatial resolution as `Ref-L100N1504`[^bahe-2017][^barnes-2017].

## Key Facts
- **Subtype:** simulation[^huang-2021][^barnes-2017]
- **Domain:** galaxy formation and cluster astrophysics[^bahe-2017][^barnes-2017]
- **Key Specifications:** Largest periodic volume `Ref-L100N1504` has baryon particle mass $m_{\mathrm{baryon}} = 1.81 \times 10^6\,M_\odot$ and gravitational softening length $\epsilon = 0.7\,\mathrm{pkpc}$ at $z < 2.8$[^bahe-2017][^barnes-2017]. The `AGNdT9` subgrid AGN feedback model uses heating temperature $\Delta T_{\mathrm{AGN}} = 10^9\,\mathrm{K}$ and viscosity parameter $C_{\mathrm{visc}} = 2\pi \times 10^2$ in a flat [Planck Collaboration / CMB](../entities/planck.md) $\Lambda$CDM cosmology[^bahe-2017][^barnes-2017].

## Relevance
Within the wiki's cosmology and cluster astrophysics literature, EAGLE serves both as a benchmark for [Baryonic Feedback](../concepts/baryonic-feedback.md) on small scales and as a diagnostic test of galaxy-calibrated subgrid physics in galaxy groups and clusters[^huang-2021][^barnes-2017][^popesso-2025b]. In [DES Year 1](../entities/des-y1.md) cosmic shear analyses extending down to $2.5\arcmin$, EAGLE is included among the 11 hydrodynamical simulation scenarios used to train the Principal Component Analysis (PCA) model of small-scale baryonic suppression of the matter power spectrum[^huang-2021].

In cluster-scale tests via **Cluster-EAGLE (C-EAGLE)** (`entities/c-eagle`, candidate) and **Hydrangea** (`entities/hydrangea`, candidate), EAGLE's `AGNdT9` model reproduces cluster stellar mass fractions, satellite stellar mass functions, black hole–stellar mass scaling, global spectroscopic temperatures, soft-band X-ray luminosities, $Y_{\mathrm{SZ}}$–mass scaling, and intracluster medium iron abundance profiles[^bahe-2017][^barnes-2017]. However, simulated clusters are overly gas rich by $\approx 30\%$, exhibit hotter, lower-density cores with larger-than-observed entropy cores and no cool-core clusters, and host overly massive **Brightest Cluster Galaxies** (`concepts/brightest-cluster-galaxy`, candidate) (by up to $0.6\,\mathrm{dex}$) with quenched fractions of only $\sim 70\%$ at $M_\star \approx 10^{11}\,M_\odot$[^bahe-2017][^barnes-2017]. Consistent with this gas over-prediction, stacking of [eROSITA](../entities/erosita.md) eFEDS observations around [GAMA](../entities/gama.md) galaxy groups shows that simulations calibrated on $z=0$ galaxy properties—such as EAGLE and [IllustrisTNG](../entities/illustristng.md)—fail to reproduce the observed hot gas distribution across the full group-to-cluster mass range, unlike [Magneticum](../entities/magneticum.md)[^popesso-2025b].

## Related
- [Magneticum](../entities/magneticum.md) — reproduces observed [eROSITA](../entities/erosita.md) group-to-cluster gas distributions where galaxy-calibrated models like EAGLE fail[^popesso-2025b]
- [IllustrisTNG](../entities/illustristng.md) — fellow $z=0$ galaxy-calibrated hydrodynamical suite included alongside EAGLE in [DES Year 1](../entities/des-y1.md) baryonic PCA modelling and [eROSITA](../entities/erosita.md) group comparisons[^huang-2021][^popesso-2025b]
- [Illustris](../entities/illustris.md) — hydrodynamical suite included alongside EAGLE in the [DES Year 1](../entities/des-y1.md) baryonic feedback PCA framework[^huang-2021]
- [BAHAMAS](../entities/bahamas.md) — cluster-gas-calibrated simulation suite included alongside EAGLE in the [DES Year 1](../entities/des-y1.md) baryonic feedback PCA framework[^huang-2021]
- [OWLS / cosmo-OWLS](../entities/owls.md) — hydrodynamical simulation runs included alongside EAGLE in the [DES Year 1](../entities/des-y1.md) baryonic feedback PCA framework[^huang-2021]
- **MassiveBlack-II (MB2)** (`entities/massiveblack-ii`, candidate) — hydrodynamical simulation included alongside EAGLE in the [DES Year 1](../entities/des-y1.md) baryonic feedback PCA framework[^huang-2021]
- **Horizon-AGN** (`entities/horizon-agn`, candidate) — hydrodynamical simulation included alongside EAGLE in the [DES Year 1](../entities/des-y1.md) baryonic feedback PCA framework[^huang-2021]
- **Cluster-EAGLE (C-EAGLE)** (`entities/c-eagle`, candidate) — 30-cluster zoom-in suite applying EAGLE `AGNdT9` physics at `Ref-L100N1504` resolution[^barnes-2017]
- **Hydrangea** (`entities/hydrangea`, candidate) — 24-cluster zoom-in subset of C-EAGLE extending to $10\,r_{200}$[^bahe-2017][^barnes-2017]
- **COLIBRE** (`entities/colibre`, candidate) — successor simulation suite updating EAGLE's ISM and feedback physics[^davies-2026]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — EAGLE is used to bound small-scale feedback suppression in [Cosmic Shear](../concepts/cosmic-shear.md) and tested against cluster gas profiles[^huang-2021][^barnes-2017]
- [Cosmic Shear](../concepts/cosmic-shear.md) — EAGLE informs the PCA baryonic mitigation model in [DES Year 1](../entities/des-y1.md) small-scale shear analyses[^huang-2021]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — quantified via mock X-ray observations of clusters simulated with the EAGLE `AGNdT9` model[^barnes-2017]
- **Galaxy Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) — primary $z=0$ calibration target for EAGLE and benchmark for Hydrangea satellite populations[^bahe-2017][^barnes-2017]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — satellite quenching mechanisms and massive-galaxy quenched fractions tested in Hydrangea[^bahe-2017]
- **Brightest Cluster Galaxies** (`concepts/brightest-cluster-galaxy`, candidate) — over-predicted in stellar mass by up to $0.6\,\mathrm{dex}$ under the EAGLE `AGNdT9` cluster model[^bahe-2017]

## Source History
- [barnes-2017](../sources/barnes-2017.md) — applies the EAGLE `AGNdT9` model at `Ref-L100N1504` resolution to 30 C-EAGLE clusters, evaluating X-ray/SZ scaling relations, gas fractions, and core entropy excesses[^barnes-2017]
- [bahe-2017](../sources/bahe-2017.md) — introduces the 24-cluster Hydrangea zoom-in suite built on the EAGLE `AGNdT9` model and tests cluster stellar mass fractions, satellite GSMFs, and quenched fractions[^bahe-2017]
- [huang-2021](../sources/huang-2021.md) — includes EAGLE among 11 hydrodynamical scenarios informing the PCA model of small-scale baryonic feedback in [DES Year 1](../entities/des-y1.md) $3\times 2\mathrm{pt}$ data[^huang-2021]
- [popesso-2025b](../sources/popesso-2025b.md) — contrasts EAGLE and other $z=0$ galaxy-calibrated simulations against [eROSITA](../entities/erosita.md) stacked group and cluster hot gas distributions[^popesso-2025b]
- [davies-2026](../sources/davies-2026.md) — contrasts COLIBRE's multiphase ISM, dust, and updated SN/AGN feedback prescriptions against its predecessor EAGLE[^davies-2026]

[^bahe-2017]: The Hydrangea simulations: galaxy formation in and around massive clusters. human:bahe-yannick-m. 2017.
[^barnes-2017]: The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies. human:barnes-david-j. 2017.
[^davies-2026]: The influence of feedback on the baryonic content of haloes in the COLIBRE simulations. human:davies-jonathan-j. 2026.
[^huang-2021]: Dark energy survey year 1 results: Constraining baryonic physics in the Universe. human:huang-hung-jin. 2021.
[^popesso-2025b]: Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters. human:popesso-p. 2025.
