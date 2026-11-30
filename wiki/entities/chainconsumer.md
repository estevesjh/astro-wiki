---
type: Entity
title: "ChainConsumer"
description: "A plotting and posterior visualization package used to analyze Markov Chain Monte Carlo (MCMC) chains, credible intervals, and parameter contours in cosmology and galaxy-cluster studies."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:41:00Z }
sources:
  - id: "abbott-2018b"
    resource: "../sources/abbott-2018b.md"
    title: "Dark Energy Survey year 1 results: Cosmological constraints from galaxy clustering and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2018-01-01T00:00:00Z
  - id: "asgari-2021"
    resource: "../sources/asgari-2021.md"
    title: "KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics"
    author: "human:asgari-marika"
    last_modified: 2021-01-01T00:00:00Z
  - id: "bulbul-2019"
    resource: "../sources/bulbul-2019.md"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:esra-bulbul"
    last_modified: 2019-01-01T00:00:00Z
  - id: "dark-2023"
    resource: "../sources/dark-2023.md"
    title: "DES Y3 + KiDS-1000: Consistent cosmology combining cosmic shear surveys"
    author: "human:dark-energy-survey-and-kilo-degree-survey-collaboration"
    last_modified: 2023-01-01T00:00:00Z
  - id: "porredon-2021"
    resource: "../sources/porredon-2021.md"
    title: "Dark Energy Survey Year 3 results: Optimizing the lens sample in a combined galaxy clustering and galaxy-galaxy lensing analysis"
    author: "human:porredon-a"
    last_modified: 2021-01-01T00:00:00Z
  - id: "ramos-ceja-2026"
    resource: "../sources/ramos-ceja-2026.md"
    title: "The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere"
    author: "human:ramos-ceja-m-e"
    last_modified: 2026-01-01T00:00:00Z
  - id: "stolzner-2025"
    resource: "../sources/stolzner-2025.md"
    title: "KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes"
    author: "human:stolzner-benjamin"
    last_modified: 2025-01-01T00:00:00Z
---

# ChainConsumer

## Overview
ChainConsumer is a plotting and posterior visualization package used across cosmological and galaxy-cluster studies to display Markov Chain Monte Carlo (MCMC) chains, parameter contours, and credible intervals.[^asgari-2021][^porredon-2021][^ramos-ceja-2026] Within weak-lensing, large-scale-structure, and cluster scaling-relation workflows, it is applied downstream of likelihood and sampling frameworks—such as [CosmoSIS](../entities/cosmosis.md) and [emcee](../entities/emcee.md)—and alongside complementary chain-analysis tools such as [getdist](../entities/getdist.md) to generate publication figures and summarize parameter posteriors.[^abbott-2018b][^bulbul-2019][^dark-2023]

## Key Facts
- **Subtype:** code[^abbott-2018b][^ramos-ceja-2026]
- **Domain:** Cosmology, weak gravitational lensing, and galaxy-cluster scaling relations[^abbott-2018b][^bulbul-2019][^ramos-ceja-2026]
- **Primary Functions:** MCMC chain visualization, posterior contour plotting, and credible-interval reporting[^asgari-2021][^porredon-2021][^ramos-ceja-2026]
- **Workflow Role:** Post-processing and figure generation for parameter constraints produced by inference and sampling tools including [CosmoSIS](../entities/cosmosis.md) and [emcee](../entities/emcee.md)[^bulbul-2019][^asgari-2021][^dark-2023]

## Relevance
ChainConsumer is widely used for figure production and posterior visualization across Stage-III weak-lensing and galaxy-clustering cosmological analyses, including [DES Year 1](../entities/des-y1.md) $3\times2$pt constraints, [DES Year 3](../entities/des-y3.md) $2\times2$pt lens-sample optimization, **KiDS-1000** (`entities/kids-1000`, candidate) and joint [DES Year 3](../entities/des-y3.md) + **KiDS-1000** (`entities/kids-1000`, candidate) [Cosmic Shear](../concepts/cosmic-shear.md) constraints, and **KiDS-Legacy (DR5)** (`entities/kids-legacy`, candidate) consistency analyses.[^abbott-2018b][^asgari-2021][^porredon-2021][^dark-2023][^stolzner-2025] It is also used in X-ray cluster scaling-relation studies—including [XMM-Newton](../entities/xmm-newton.md) follow-up of [SPT-SZ](../entities/spt-sz.md) clusters and [SRG/eROSITA](../entities/erosita.md) eRASS1 group and cluster analyses—to visualize MCMC parameter posteriors.[^bulbul-2019][^ramos-ceja-2026]

## Related
- [getdist](../entities/getdist.md) — Complementary posterior-plotting and chain-analysis package used alongside ChainConsumer in the joint [DES Year 3](../entities/des-y3.md) + **KiDS-1000** (`entities/kids-1000`, candidate) analysis[^dark-2023]
- **tensiometer** (`entities/tensiometer`, candidate) — Tension-quantification package used together with ChainConsumer and [getdist](../entities/getdist.md) in the [DES Year 3](../entities/des-y3.md) + **KiDS-1000** (`entities/kids-1000`, candidate) analysis[^dark-2023]
- **CosmicFish** (`entities/cosmicfish`, candidate) — Fisher-matrix contour-plotting tool paired with ChainConsumer MCMC contour plotting[^porredon-2021]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation framework whose posterior chains are plotted with ChainConsumer[^asgari-2021][^dark-2023][^stolzner-2025]
- [emcee](../entities/emcee.md) — MCMC sampler paired with ChainConsumer for posterior visualization in X-ray cluster scaling-relation fits[^bulbul-2019]
- [Colossus](../entities/colossus.md) — Cosmological calculation package used alongside ChainConsumer in eRASS1 X-ray scaling-relation analysis[^ramos-ceja-2026]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Inference paradigm whose MCMC posterior chains and credible intervals ChainConsumer visualizes[^asgari-2021][^porredon-2021]

## Source History
- [ramos-ceja-2026](../sources/ramos-ceja-2026.md) — Used as the MCMC chain visualization package in the eRASS1 X-ray scaling-relation analysis of galaxy groups and clusters.[^ramos-ceja-2026]
- [stolzner-2025](../sources/stolzner-2025.md) — Included among the analysis tools used in the **KiDS-Legacy (DR5)** (`entities/kids-legacy`, candidate) cosmic shear consistency and joint cosmological constraints study.[^stolzner-2025]
- [dark-2023](../sources/dark-2023.md) — Used alongside [getdist](../entities/getdist.md) and **tensiometer** (`entities/tensiometer`, candidate) for posterior plotting and chain analysis in the joint [DES Year 3](../entities/des-y3.md) + **KiDS-1000** (`entities/kids-1000`, candidate) cosmic shear analysis.[^dark-2023]
- [asgari-2021](../sources/asgari-2021.md) — Used for plotting posterior chains and credible intervals in the **KiDS-1000** (`entities/kids-1000`, candidate) cosmic shear cosmology analysis.[^asgari-2021]
- [porredon-2021](../sources/porredon-2021.md) — Used for MCMC contour plotting in the [DES Year 3](../entities/des-y3.md) $2\times2$pt lens-sample optimization study.[^porredon-2021]
- [bulbul-2019](../sources/bulbul-2019.md) — Used for posterior visualization alongside [emcee](../entities/emcee.md) in the [XMM-Newton](../entities/xmm-newton.md) X-ray scaling-relation analysis of [SPT-SZ](../entities/spt-sz.md) clusters.[^bulbul-2019]
- [abbott-2018b](../sources/abbott-2018b.md) — Used as the plotting package to generate many of the figures in the [DES Year 1](../entities/des-y1.md) galaxy clustering and weak-lensing cosmological analysis.[^abbott-2018b]

[^abbott-2018b]: Dark Energy Survey year 1 results: Cosmological constraints from galaxy clustering and weak lensing. human:abbott-t-m-c. 2018.
[^asgari-2021]: KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics. human:asgari-marika. 2021.
[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. human:esra-bulbul. 2019.
[^dark-2023]: DES Y3 + KiDS-1000: Consistent cosmology combining cosmic shear surveys. human:dark-energy-survey-and-kilo-degree-survey-collaboration. 2023.
[^porredon-2021]: Dark Energy Survey Year 3 results: Optimizing the lens sample in a combined galaxy clustering and galaxy-galaxy lensing analysis. human:porredon-a. 2021.
[^ramos-ceja-2026]: The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere. human:ramos-ceja-m-e. 2026.
[^stolzner-2025]: KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes. human:stolzner-benjamin. 2025.
