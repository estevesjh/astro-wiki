---
type: Entity
title: "Bolshoi Simulation"
description: "A cosmological N-body dark matter simulation widely used to study halo structure, mass accretion, splashback boundaries, and the galaxy-halo connection."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "adhikari-2014"
    resource: "../sources/adhikari-2014.md"
    title: "Splashback in accreting dark matter halos"
    author: "human:adhikari-susmita"
    last_modified: 2014-01-01T00:00:00Z
  - id: "behroozi-2013a"
    resource: "../sources/behroozi-2013a.md"
    title: "The ROCKSTAR Phase-space Temporal Halo Finder and the Velocity Offsets of Cluster Cores"
    author: "human:behroozi-peter-s"
    last_modified: 2013-01-01T00:00:00Z
  - id: "behroozi-2013b"
    resource: "../sources/behroozi-2013b.md"
    title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
    author: "human:behroozi-peter-s"
    last_modified: 2013-01-01T00:00:00Z
  - id: "diemer-2013a"
    resource: "../sources/diemer-2013a.md"
    title: "The Pseudo-evolution of Halo Mass"
    author: "human:diemer-benedikt"
    last_modified: 2013-01-01T00:00:00Z
  - id: "hearin-2015"
    resource: "../sources/hearin-2015.md"
    title: "Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias"
    author: "human:hearin-andrew-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "vladimir-2025"
    resource: "../sources/vladimir-2025.md"
    title: "Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning"
    author: "human:vladimir-ze-ev"
    last_modified: 2025-01-01T00:00:00Z
---

# Bolshoi Simulation

## Overview
The **Bolshoi Simulation** is a cosmological dissipationless $N$-body dark matter simulation used across structure-formation and galaxy–halo connection studies to resolve dark matter halos and subhalos from galaxy scales ($M \lesssim 10^{12}\,h^{-1}\,M_\odot$) up to massive galaxy clusters ($M \sim 3 \times 10^{14}\,M_\odot$) and redshifts as high as $z = 8$[^behroozi-2013a][^behroozi-2013b][^diemer-2013a]. Halo catalogs extracted from Bolshoi—including phase-space catalogs constructed with [ROCKSTAR](../entities/rockstar.md)—have served as a standard benchmark for testing halo boundary definitions, dynamical core-velocity offsets, empirical stellar mass–halo mass modeling, and mock galaxy catalogs[^behroozi-2013a][^behroozi-2013b][^hearin-2015].

In the papers compiled in this wiki, Bolshoi is frequently analyzed alongside complementary $N$-body suites such as **MultiDark (MDR1)** (`entities/multidark`, candidate) and **Consuelo Simulation** (`entities/consuelo`, candidate) to span broader halo mass and volume regimes[^behroozi-2013a][^behroozi-2013b][^adhikari-2014]. A Bolshoi `L0063` halo slice is also used as an illustrative visualization in particle-orbit classification studies[^vladimir-2025].

## Key Facts
- **Subtype:** simulation
- **Domain:** Cosmology, dark matter halo dynamics, and the galaxy–halo connection[^behroozi-2013a][^hearin-2015]
- **Key Specifications:** Cosmological $N$-body simulation resolving dark matter halos and subhalos across $z = 0$–$8$ and mass scales from $M_{200\bar{\rho}} \lesssim 10^{12}\,h^{-1}\,M_\odot$ to $3 \times 10^{14}\,M_\odot$, supporting [ROCKSTAR](../entities/rockstar.md) phase-space halo finding and subhalo abundance matching (SHAM) down to stellar masses $M_* > 10^{9.8}\,M_\odot$[^behroozi-2013a][^behroozi-2013b][^diemer-2013a][^hearin-2015]

## Relevance
Bolshoi underpins several foundational diagnostics of dark matter halo definitions and galaxy–halo statistics in this corpus:

- **Halo Boundaries & Pseudo-Evolution:** Halos tracked in Bolshoi between $z = 1$ and $z = 0$ demonstrated that spherical overdensity (SO) mass growth at galaxy scales ($M_{200\bar{\rho}} \lesssim 10^{12}\,h^{-1}\,M_\odot$) is dominated by reference-density *pseudo-evolution* rather than physical accretion, matching a static **NFW Profile** (`concepts/nfw-profile`, candidate) model to a few percent on average (e.g., a static halo pseudo-evolving from $9.6 \times 10^{11}\,h^{-1}\,M_\odot$ at $z = 1$ to $2 \times 10^{12}\,h^{-1}\,M_\odot$ at $z = 0$)[^diemer-2013a]. Bolshoi and **MultiDark (MDR1)** (`entities/multidark`, candidate) halos across $M_{\rm vir} \sim 10^{12}$–$4 \times 10^{14}\,h^{-1}\,M_\odot$ ($\nu \sim 0.9$–$2.5$) were subsequently used to validate the analytical spherical-collapse prediction for the [Splashback Radius](../concepts/splashback-radius.md) over $0.5 < \Gamma < 3.5$ at $z = 0$ and $z = 1$[^adhikari-2014].
- **Phase-Space Structure & Merger Rates:** Applied to Bolshoi and **Consuelo Simulation** (`entities/consuelo`, candidate), [ROCKSTAR](../entities/rockstar.md) revealed systematic core-to-bulk velocity offsets within $r < 0.1\text{--}0.2\,R_{\rm vir}$: across the complete $z = 0$ Bolshoi sample with $10^{14} \le M/M_\odot \le 3 \times 10^{14}$, $\ll 1\%$ of halos have any radial shell matching the bulk velocity to within $20\ \mathrm{km\ s^{-1}}$, showing typical offsets of $\sim 100\ \mathrm{km\ s^{-1}}$ ($\sim 0.3\ \mathrm{dex}$ scatter)[^behroozi-2013a]. Together with MultiDark and Consuelo, Bolshoi also supplied recalibrated [Halo Mass Function](../concepts/halo-mass-function.md), accretion history, and subhalo merger/disruption rates out to $z = 8$ for empirical star formation history and **Intracluster Light** (`concepts/intracluster-light`, candidate) constraints[^behroozi-2013b].
- **Assembly Bias & Galactic Conformity:** SHAM mock catalogs built on Bolshoi ($M_* > 10^{9.8}\,M_\odot$) tested three star-formation-rate prescriptions and established that observed 2-halo galactic conformity on $1\text{--}5\ \mathrm{Mpc}$ scales cannot be produced by standard [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) or satellite **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) models alone, instead acting as a signature of central galaxy [Assembly Bias](../concepts/assembly-bias.md) (erased when shuffling central SFRs in $0.1\ \mathrm{dex}$ $\log_{10} M_{\rm vir}$ bins)[^hearin-2015].

## Related
- [ROCKSTAR](../entities/rockstar.md) — phase-space temporal halo finder applied to Bolshoi to measure halo catalogs and core-bulk velocity offsets[^behroozi-2013a]
- **MultiDark (MDR1)** (`entities/multidark`, candidate) — companion larger-volume $N$-body simulation paired with Bolshoi for splashback validation and $z = 0$–$8$ halo mass function and merger recalibrations[^behroozi-2013b][^adhikari-2014]
- **Consuelo Simulation** (`entities/consuelo`, candidate) — companion $N$-body simulation analyzed alongside Bolshoi for halo velocity offsets and high-redshift merger/disruption calibrations[^behroozi-2013a][^behroozi-2013b]
- [Splashback Radius](../concepts/splashback-radius.md) — physical outer halo boundary validated against Bolshoi halos across mass, redshift, and accretion rate[^adhikari-2014]
- [Halo Mass Function](../concepts/halo-mass-function.md) — mass-function and pseudo-evolution behavior calibrated and interpreted using Bolshoi halos[^behroozi-2013b][^diemer-2013a]
- [Assembly Bias](../concepts/assembly-bias.md) — central-galaxy SFR correlation established with Bolshoi SHAM mock catalogs via 2-halo galactic conformity[^hearin-2015]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — $M_{\rm vir}$-only galaxy occupation framework tested against Bolshoi age-matching mocks[^hearin-2015]
- **NFW Profile** (`concepts/nfw-profile`, candidate) — static analytical density profile benchmarked against Bolshoi halo pseudo-evolution between $z = 1$ and $z = 0$[^diemer-2013a]
- **Intracluster Light** (`concepts/intracluster-light`, candidate) — disrupted-satellite stellar component modeled using Bolshoi-calibrated subhalo disruption rates[^behroozi-2013b]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — delayed-then-rapid satellite quenching vs. age-matching prescriptions evaluated on Bolshoi SHAM mocks[^hearin-2015]

## Source History
- [vladimir-2025](../sources/vladimir-2025.md) — uses a Bolshoi `L0063` halo slice as an illustrative example in machine-learning classification of orbiting vs. infalling particles[^vladimir-2025]
- [hearin-2015](../sources/hearin-2015.md) — builds SHAM mock galaxy catalogs ($M_* > 10^{9.8}\,M_\odot$) on Bolshoi to demonstrate that 2-halo galactic conformity arises from central galaxy assembly bias[^hearin-2015]
- [adhikari-2014](../sources/adhikari-2014.md) — validates the analytical spherical-collapse splashback overdensity model against cosmological halos from Bolshoi and MultiDark (MDR1) at $z = 0$ and $z = 1$[^adhikari-2014]
- [behroozi-2013a](../sources/behroozi-2013a.md) — introduces ROCKSTAR and uses $z = 0$ Bolshoi halos ($10^{14} \le M/M_\odot \le 3 \times 10^{14}$) to quantify systematic halo core-bulk velocity offsets[^behroozi-2013a]
- [behroozi-2013b](../sources/behroozi-2013b.md) — uses Bolshoi, MultiDark, and Consuelo to recalibrate halo mass functions, accretion histories, and subhalo merger/disruption rates out to $z = 8$[^behroozi-2013b]
- [diemer-2013a](../sources/diemer-2013a.md) — analyzes Bolshoi halos from $z = 1$ to $z = 0$ to quantify SO mass pseudo-evolution versus physical accretion across galaxy and cluster mass scales[^diemer-2013a]

[^adhikari-2014]: Splashback in accreting dark matter halos. human:adhikari-susmita. 2014.
[^behroozi-2013a]: The ROCKSTAR Phase-space Temporal Halo Finder and the Velocity Offsets of Cluster Cores. human:behroozi-peter-s. 2013.
[^behroozi-2013b]: The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8. human:behroozi-peter-s. 2013.
[^diemer-2013a]: The Pseudo-evolution of Halo Mass. human:diemer-benedikt. 2013.
[^hearin-2015]: Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias. human:hearin-andrew-p. 2015.
[^vladimir-2025]: Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning. human:vladimir-ze-ev. 2025.
