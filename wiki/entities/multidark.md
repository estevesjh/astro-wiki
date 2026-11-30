---
type: Entity
title: "MultiDark"
description: "A suite of dissipationless cosmological N-body dark matter simulations, including the 1 h^-1 Gpc MDR1 volume accessible via the CosmoSim database, used to calibrate halo structure, mass functions, splashback radii, and cluster re-simulations."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:22Z }
sources:
  - id: "adhikari-2014"
    resource: "../sources/adhikari-2014.md"
    title: "Splashback in accreting dark matter halos"
    author: "human:adhikari-susmita"
    last_modified: 2014-01-01T00:00:00Z
  - id: "adhikari-2021"
    resource: "../sources/adhikari-2021.md"
    title: "Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock"
    author: "human:adhikari-susmita"
    last_modified: 2021-01-01T00:00:00Z
  - id: "behroozi-2013b"
    resource: "../sources/behroozi-2013b.md"
    title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
    author: "human:behroozi-peter-s"
    last_modified: 2013-01-01T00:00:00Z
  - id: "diemer-2019a"
    resource: "../sources/diemer-2019a.md"
    title: "An Accurate Physical Model for Halo Concentrations"
    author: "human:diemer-benedikt"
    last_modified: 2019-01-01T00:00:00Z
  - id: "meneghetti-2014"
    resource: "../sources/meneghetti-2014.md"
    title: "The MUSIC of CLASH: predictions on the concentration-mass relation"
    author: "human:m-meneghetti"
    last_modified: 2014-01-01T00:00:00Z
---

# MultiDark

## Overview

MultiDark is a suite of cold dark matter (CDM)-only cosmological $N$-body simulations—including the $(1\,h^{-1}\,\mathrm{Gpc})^3$ MultiDark Run 1 (`MDR1`) volume—whose halo and subhalo catalogs are distributed in part through the **CosmoSim** (`entities/cosmosim`, candidate) database.[^adhikari-2014][^meneghetti-2014][^adhikari-2021] Across the literature compiled in this wiki, MultiDark provides large-volume cosmological dark matter halo and subhalo samples covering wide ranges of halo mass, redshift, and mass accretion history.[^behroozi-2013b][^adhikari-2014]

MultiDark has been used both directly as a reference $N$-body benchmark—for testing analytical models of the [Splashback Radius](../concepts/splashback-radius.md), halo concentration–mass relations, and the [Halo Mass Function](../concepts/halo-mass-function.md)—and as the parent cosmological volume for zoomed non-radiative hydrodynamical cluster re-simulations such as **MUSIC-2** (`entities/music-2`, candidate).[^behroozi-2013b][^adhikari-2014][^meneghetti-2014][^diemer-2019a]

## Key Facts

- **Subtype:** simulation
- **Domain:** cosmology, dark matter halos, and cluster astrophysics[^behroozi-2013b][^adhikari-2021]
- **Key Specifications:**
  - Includes the $(1\,h^{-1}\,\mathrm{Gpc})^3$ `MDR1` cosmological $N$-body volume accessed via the **CosmoSim** (`entities/cosmosim`, candidate) database.[^adhikari-2014][^meneghetti-2014][^adhikari-2021]
  - Serves as the parent volume for the non-radiative **MUSIC-2** (`entities/music-2`, candidate) $N$-body/SPH cluster re-simulations (1,419 halos with $M_{\mathrm{vir}} > 2 \times 10^{14}\,h^{-1}\,M_\odot$ at $z = 0.250, 0.333, 0.429, 0.667$), run in a [WMAP](../entities/wmap.md)7+BAO+SNIa cosmology ($\Omega_M = 0.27$, $\Omega_b = 0.0469$, $\Omega_\Lambda = 0.73$, $\sigma_8 = 0.82$, $n = 0.95$, $h = 0.7$).[^meneghetti-2014]
  - Used in combination with **Bolshoi** (`entities/bolshoi`, candidate) and **Consuelo** (`entities/consuelo`, candidate) to cover halo mass functions, accretion histories, and subhalo merger/disruption rates out to $z = 8$.[^behroozi-2013b]

## Relevance

MultiDark underpins key theoretical calibrations and observational interpretations across halo structure, galaxy evolution, and [Cluster Cosmology](../concepts/cluster-cosmology.md):

- **Splashback radius and galaxy quenching:** Halos from `MDR1` (together with **Bolshoi** (`entities/bolshoi`, candidate)) validated the parameter-free spherical collapse prediction for the outer density steepening at the [Splashback Radius](../concepts/splashback-radius.md) over accretion rates $0.5 < \Gamma < 3.5$ at $z = 0$ and $z = 1$.[^adhikari-2014] Subsequently, subhalos split by infall time in the MultiDark / **CosmoSim** (`entities/cosmosim`, candidate) database enabled mapping color-selected galaxy density slope minima in [ACT](../entities/act.md) DR5 and [DES](../entities/des.md) clusters onto cluster residence times to constrain **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) timescales.[^adhikari-2021]
- **Halo mass function and galaxy–halo connection:** Alongside **Bolshoi** (`entities/bolshoi`, candidate) and **Consuelo** (`entities/consuelo`, candidate), MultiDark was used to recalibrate the [Halo Mass Function](../concepts/halo-mass-function.md), halo mass accretion histories, and subhalo merger/disruption rates to $z = 8$, supporting empirical MCMC constraints on the stellar mass–halo mass relation, star formation histories, and **Intracluster Light** (`concepts/intracluster-light`, candidate).[^behroozi-2013b]
- **Halo concentration–mass relation and cluster selection biases:** The $(1\,h^{-1}\,\mathrm{Gpc})^3$ MultiDark volume supplied the 1,419 massive halos re-simulated in **MUSIC-2** (`entities/music-2`, candidate) with synthetic [Chandra](../entities/chandra.md) X-ray imaging to predict **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate), gNFW, and Einasto concentrations as well as orientation and [Projection Effects](../concepts/projection-effects.md) for the CLASH cluster sample.[^meneghetti-2014] In addition, the MultiDark suite serves as an independent comparison set for the [Colossus](../entities/colossus.md)-implemented concentration–mass model of Diemer & Joyce (2019), agreeing to roughly 15% accuracy, with the offset attributed to numerical time-stepping.[^diemer-2019a]

## Related

- **Bolshoi** (`entities/bolshoi`, candidate) — companion $N$-body simulation paired with MultiDark in calibrating the halo mass function, accretion histories, and splashback overdensities.[^behroozi-2013b][^adhikari-2014]
- **Consuelo** (`entities/consuelo`, candidate) — companion $N$-body simulation used alongside MultiDark and Bolshoi for $z = 0\text{--}8$ halo recalibrations.[^behroozi-2013b]
- **CosmoSim** (`entities/cosmosim`, candidate) — database hosting MultiDark CDM-only $N$-body subhalo catalogs used for infall-time mapping.[^adhikari-2021]
- **MUSIC-2** (`entities/music-2`, candidate) — non-radiative $N$-body/SPH zoom-in re-simulations of 1,419 massive halos drawn from the $(1\,h^{-1}\,\mathrm{Gpc})^3$ MultiDark volume.[^meneghetti-2014]
- [Colossus](../entities/colossus.md) — Python toolkit implementing the Diemer & Joyce (2019) concentration–mass model benchmarked against MultiDark.[^diemer-2019a]
- [Splashback Radius](../concepts/splashback-radius.md) — halo boundary feature validated on MultiDark (`MDR1`) halos and calibrated with MultiDark subhalo infall times.[^adhikari-2014][^adhikari-2021]
- [Halo Mass Function](../concepts/halo-mass-function.md) — recalibrated out to $z = 8$ using MultiDark, Bolshoi, and Consuelo.[^behroozi-2013b]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — constrained via MultiDark subhalo infall-time mapping in ACT + DES clusters.[^adhikari-2021]

## Source History

- [adhikari-2021](../sources/adhikari-2021.md) — uses subhalos split by infall time from the MultiDark / CosmoSim database to calibrate the splashback feature as a cosmic clock for galaxy quenching in ACT and DES clusters.[^adhikari-2021]
- [diemer-2019a](../sources/diemer-2019a.md) — tests the six-parameter semianalytical halo concentration–mass model against the MultiDark suite, reporting ~15% agreement attributed to numerical time-stepping.[^diemer-2019a]
- [adhikari-2014](../sources/adhikari-2014.md) — validates the parameter-free spherical collapse splashback model against cosmological $N$-body halos from MultiDark (`MDR1`) and Bolshoi.[^adhikari-2014]
- [meneghetti-2014](../sources/meneghetti-2014.md) — draws 1,419 cluster halos from the $(1\,h^{-1}\,\mathrm{Gpc})^3$ MultiDark volume for the `MUSIC-2` non-radiative re-simulations to model CLASH concentration–mass and selection biases.[^meneghetti-2014]
- [behroozi-2013b](../sources/behroozi-2013b.md) — recalibrates the halo mass function, mass accretion histories, and subhalo merger/disruption rates out to $z = 8$ using MultiDark, Bolshoi, and Consuelo.[^behroozi-2013b]

[^adhikari-2014]: Splashback in accreting dark matter halos. human:adhikari-susmita. 2014.
[^adhikari-2021]: Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock. human:adhikari-susmita. 2021.
[^behroozi-2013b]: The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8. human:behroozi-peter-s. 2013.
[^diemer-2019a]: An Accurate Physical Model for Halo Concentrations. human:diemer-benedikt. 2019.
[^meneghetti-2014]: The MUSIC of CLASH: predictions on the concentration-mass relation. human:m-meneghetti. 2014.
