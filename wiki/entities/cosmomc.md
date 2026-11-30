---
type: Entity
title: "CosmoMC"
description: "Metropolis-Hastings Markov Chain Monte Carlo software package and plotting suite widely used for cosmological parameter estimation."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:14Z }
sources:
  - id: "aiola-2020"
    resource: "../sources/aiola-2020.md"
    title: "The Atacama Cosmology Telescope: DR4 maps and cosmological parameters"
    author: "human:aiola-simone"
    last_modified: 2020-01-01T00:00:00Z
  - id: "battaglia-2012"
    resource: "../sources/battaglia-2012.md"
    title: "On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum"
    author: "human:n-battaglia"
    last_modified: 2012-01-01T00:00:00Z
  - id: "choi-2020"
    resource: "../sources/choi-2020.md"
    title: "The Atacama Cosmology Telescope: a measurement of the Cosmic Microwave Background power spectra at 98 and 150 GHz"
    author: "human:choi-steve-k"
    last_modified: 2020-01-01T00:00:00Z
  - id: "efstathiou-2021"
    resource: "../sources/efstathiou-2021.md"
    title: "A Detailed Description of the CAMSPEC Likelihood Pipeline and a Reanalysis of the Planck High Frequency Maps"
    author: "human:efstathiou-george"
    last_modified: 2021-01-01T00:00:00Z
  - id: "feroz-2009"
    resource: "../sources/feroz-2009.md"
    title: "MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics"
    author: "human:feroz-f"
    last_modified: 2009-01-01T00:00:00Z
  - id: "planck-2016b"
    resource: "../sources/planck-2016b.md"
    title: "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck-collaboration"
    last_modified: 2016-01-01T00:00:00Z
  - id: "planck-2020b"
    resource: "../sources/planck-2020b.md"
    title: "Planck 2018 results. V. CMB power spectra and likelihoods"
    author: "human:planck-collaboration"
    last_modified: 2020-01-01T00:00:00Z
  - id: "ross-2015"
    resource: "../sources/ross-2015.md"
    title: "The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15"
    author: "human:ross-ashley-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "torrado-2021"
    resource: "../sources/torrado-2021.md"
    title: "Cobaya: code for Bayesian analysis of hierarchical physical models"
    author: "human:torrado-jesus"
    last_modified: 2021-01-01T00:00:00Z
  - id: "van-uitert-2018"
    resource: "../sources/van-uitert-2018.md"
    title: "KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering"
    author: "human:van-uitert-edo"
    last_modified: 2018-01-01T00:00:00Z
  - id: "zuntz-2015"
    resource: "../sources/zuntz-2015.md"
    title: "CosmoSIS: Modular cosmological parameter estimation"
    author: "human:zuntz-j"
    last_modified: 2015-01-01T00:00:00Z
---

# CosmoMC

## Overview
**CosmoMC** is a Markov Chain Monte Carlo (MCMC) cosmological parameter estimation package and plotting suite used to derive posterior parameter constraints from cosmic microwave background (CMB), cluster, and large-scale structure likelihoods.[^feroz-2009][^planck-2016b][^efstathiou-2021] Implementing Metropolis–Hastings MCMC sampling, it serves as standard inference infrastructure across CMB and multi-probe analyses and has been extended via plugins and custom likelihood modules for nested sampling, Sunyaev-Zel'dovich cluster counts, and joint weak-lensing and clustering analyses.[^feroz-2009][^planck-2016b][^van-uitert-2018]

In modern Python cosmological inference ecosystems, **CosmoMC** is recognized as a foundational predecessor framework alongside **MontePython** (`entities/montepython`, candidate), **CosmoHammer** (`entities/cosmohammer`, candidate), and **CosmoPMC** (`entities/cosmopmc`, candidate), and its adaptive MCMC algorithms directly informed the sampler implementation in [Cobaya](../entities/cobaya.md).[^zuntz-2015][^torrado-2021]

## Key Facts
- **Subtype:** code[^feroz-2009]
- **Domain:** Cosmology and [Bayesian Inference](../concepts/bayesian-inference.md)[^feroz-2009][^planck-2016b]
- **Key Specifications:** Metropolis–Hastings MCMC parameter estimation package and plotting suite; supports plugin integration with [MultiNest](../entities/multinest.md), operates alongside Boltzmann solvers such as [CAMB](../entities/camb.md), and underpins adaptive MCMC methods adapted into [Cobaya](../entities/cobaya.md).[^feroz-2009][^aiola-2020][^efstathiou-2021][^torrado-2021]

## Relevance
Across the literature in this wiki, **CosmoMC** has been a primary engine for deriving CMB and multi-probe cosmological constraints:
- **CMB Power Spectra and Likelihoods:** Used for cosmological parameter inference in [Planck](../entities/planck.md) 2018 (PR3) likelihoods, the **CamSpec** (`entities/camspec`, candidate) reanalysis of Planck high-frequency ($\nu \ge 100\,\mathrm{GHz}$) maps, and [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR4 temperature and polarization parameter constraints (both standalone and combined with [WMAP](../entities/wmap.md), [Planck](../entities/planck.md), [BOSS](../entities/boss.md), [SDSS](../entities/sdss.md), and **6dFGS** (`entities/6dfgs`, candidate)).[^planck-2020b][^choi-2020][^aiola-2020][^efstathiou-2021]
- **Sunyaev-Zel'dovich Cluster Cosmology:** Modified to constrain cosmological parameters and the thermal SZ amplitude $A_{\mathrm{tSZ}}$ from [WMAP](../entities/wmap.md), [ACT](../entities/act.md), and [SPT-SZ](../entities/spt-sz.md) data, and used to implement the two-dimensional redshift–signal-to-noise likelihood for 439 [Planck](../entities/planck.md) 2015 SZ galaxy clusters.[^battaglia-2012][^planck-2016b]
- **Large-Scale Structure and Joint 3x2pt Probes:** Applied to BAO + CMB parameter likelihoods for the [SDSS](../entities/sdss.md) DR7 Main Galaxy Sample and extended to simultaneously model [KiDS](../entities/kids.md)-450 [cosmic shear](../concepts/cosmic-shear.md), KiDS-[GAMA](../entities/gama.md) [galaxy-galaxy lensing](../concepts/galaxy-galaxy-lensing.md), and [GAMA](../entities/gama.md) angular clustering.[^ross-2015][^van-uitert-2018]
- **Algorithmic Lineage:** Benchmarked against [MultiNest](../entities/multinest.md) (48,000- and 3,200-evaluation runs), referenced as an existing cosmological inference framework in the design of [CosmoSIS](../entities/cosmosis.md), and adapted for adaptive MCMC sampling in [Cobaya](../entities/cobaya.md).[^feroz-2009][^zuntz-2015][^torrado-2021]

## Related
- [Cobaya](../entities/cobaya.md) — Modular Python Bayesian framework whose adaptive MCMC algorithms are adapted from **CosmoMC** (`entities/cosmomc`, candidate)
- [CosmoSIS](../entities/cosmosis.md) — Comparable modular multi-probe cosmological parameter estimation framework
- [MultiNest](../entities/multinest.md) — Nested sampling library integrated with **CosmoMC** (`entities/cosmomc`, candidate) via plugin and benchmarked against it
- [CAMB](../entities/camb.md) — Boltzmann solver commonly paired with **CosmoMC** (`entities/cosmomc`, candidate) in CMB and BAO parameter analyses
- [Planck](../entities/planck.md) — CMB and SZ cluster mission using **CosmoMC** (`entities/cosmomc`, candidate) for legacy and cluster-count inference
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — High-resolution CMB experiment using **CosmoMC** (`entities/cosmomc`, candidate) for DR4 cosmological parameter constraints
- [Bayesian Inference](../concepts/bayesian-inference.md) — Statistical inference domain implemented by **CosmoMC** (`entities/cosmomc`, candidate)
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Application domain including the 2D Planck SZ cluster likelihood and tSZ power spectrum fits
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing probe modeled in extended KiDS+GAMA **CosmoMC** (`entities/cosmomc`, candidate) pipelines

## Source History
- [efstathiou-2021](../sources/efstathiou-2021.md) — Used as the MCMC sampler and plotting suite for all cosmological parameter constraints in the CamSpec Planck high-frequency reanalysis
- [torrado-2021](../sources/torrado-2021.md) — Documented as the predecessor cosmological MCMC code whose algorithms were adapted into Cobaya
- [aiola-2020](../sources/aiola-2020.md) — Used for MCMC sampling of ACT DR4 maps and combined CMB + BAO parameter constraints
- [choi-2020](../sources/choi-2020.md) — Used for MCMC sampling in the ACT DR4 98 and 150 GHz CMB power spectrum likelihood analysis
- [planck-2020b](../sources/planck-2020b.md) — Cited as part of the MCMC sampling and likelihood infrastructure for Planck 2018 (PR3) CMB power spectra
- [van-uitert-2018](../sources/van-uitert-2018.md) — Extended to simultaneously model KiDS-450 cosmic shear, KiDS+GAMA galaxy-galaxy lensing, and GAMA angular clustering
- [planck-2016b](../sources/planck-2016b.md) — Implemented the 2D redshift–signal-to-noise likelihood for Planck 2015 SZ cluster counts
- [ross-2015](../sources/ross-2015.md) — Used to derive cosmological parameter likelihoods from SDSS DR7 MGS BAO and CMB data
- [zuntz-2015](../sources/zuntz-2015.md) — Discussed as an existing parameter estimation framework motivating CosmoSIS's modular architecture
- [battaglia-2012](../sources/battaglia-2012.md) — Modified to constrain cosmological parameters and $A_{\mathrm{tSZ}}$ from WMAP7, ACT, and SPT data
- [feroz-2009](../sources/feroz-2009.md) — Integrated with MultiNest via plugin and benchmarked on WMAP5 cosmological parameter estimation

[^aiola-2020]: The Atacama Cosmology Telescope: DR4 maps and cosmological parameters. human:aiola-simone. 2020.
[^battaglia-2012]: On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum. human:n-battaglia. 2012.
[^choi-2020]: The Atacama Cosmology Telescope: a measurement of the Cosmic Microwave Background power spectra at 98 and 150 GHz. human:choi-steve-k. 2020.
[^efstathiou-2021]: A Detailed Description of the CAMSPEC Likelihood Pipeline and a Reanalysis of the Planck High Frequency Maps. human:efstathiou-george. 2021.
[^feroz-2009]: MULTINEST: an efficient and robust Bayesian inference tool for cosmology and particle physics. human:feroz-f. 2009.
[^planck-2016b]: Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts. human:planck-collaboration. 2016.
[^planck-2020b]: Planck 2018 results. V. CMB power spectra and likelihoods. human:planck-collaboration. 2020.
[^ross-2015]: The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15. human:ross-ashley-j. 2015.
[^torrado-2021]: Cobaya: code for Bayesian analysis of hierarchical physical models. human:torrado-jesus. 2021.
[^van-uitert-2018]: KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering. human:van-uitert-edo. 2018.
[^zuntz-2015]: CosmoSIS: Modular cosmological parameter estimation. human:zuntz-j. 2015.
