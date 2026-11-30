---
type: Entity
title: "Astropy"
description: "Core Python astronomy library used across cluster cosmology, weak lensing, Sunyaev-Zel'dovich, supernova, and galaxy-evolution pipelines for cosmological distance/density calculations and general data analysis."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "bocquet-2020"
    resource: "../sources/bocquet-2020.md"
    title: "The Mira-Titan Universe. III. Emulation of the Halo Mass Function"
    author: "human:bocquet-sebastian"
    last_modified: 2020-01-01T00:00:00Z
  - id: "bulbul-2019"
    resource: "../sources/bulbul-2019.md"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:esra-bulbul"
    last_modified: 2019-01-01T00:00:00Z
  - id: "dietrich-2019"
    resource: "../sources/dietrich-2019.md"
    title: "Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters"
    author: "human:dietrich-j-p"
    last_modified: 2019-01-01T00:00:00Z
  - id: "dou-2026"
    resource: "../sources/dou-2026.md"
    title: "The dual effect of group-scale environments on galaxy quenching during cluster infall: Pre-processing and protection"
    author: "human:dou-haoran"
    last_modified: 2026-01-01T00:00:00Z
  - id: "fillingham-2016"
    resource: "../sources/fillingham-2016.md"
    title: "Under pressure: quenching star formation in low-mass satellite galaxies via stripping"
    author: "human:fillingham-sean-p"
    last_modified: 2016-01-01T00:00:00Z
  - id: "gordon-2018"
    resource: "../sources/gordon-2018.md"
    title: "Galaxy And Mass Assembly (GAMA): the effect of galaxy group environment on active galactic nuclei"
    author: "human:gordon-yjan-a"
    last_modified: 2018-01-01T00:00:00Z
  - id: "holland-2015"
    resource: "../sources/holland-2015.md"
    title: "Optical and X-ray profiles in the REXCESS sample of galaxy clusters*"
    author: "human:holland-john-g"
    last_modified: 2015-01-01T00:00:00Z
  - id: "lange-2023"
    resource: "../sources/lange-2023.md"
    title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
    author: "human:lange-johannes-u"
    last_modified: 2023-01-01T00:00:00Z
  - id: "lokken-2022"
    resource: "../sources/lokken-2022.md"
    title: "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking"
    author: "human:lokken-m"
    last_modified: 2022-01-01T00:00:00Z
  - id: "mallaby-kay-2023"
    resource: "../sources/mallaby-kay-2023.md"
    title: "Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator"
    author: "human:mallaby-kay-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "rubin-2025"
    resource: "../sources/rubin-2025.md"
    title: "Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework"
    author: "human:rubin-david"
    last_modified: 2025-01-01T00:00:00Z
  - id: "secco-2022"
    resource: "../sources/secco-2022.md"
    title: "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty"
    author: "human:secco-l-f"
    last_modified: 2022-01-01T00:00:00Z
  - id: "vitorelli-2026"
    resource: "../sources/vitorelli-2026.md"
    title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
    author: "human:vitorelli-andre-z"
    last_modified: 2026-01-01T00:00:00Z
---

# Astropy

## Overview
**Astropy** is a core Python astronomy software library used widely across observational cosmology, galaxy cluster astrophysics, galaxy evolution, and Bayesian inference workflows.[^holland-2015][^fillingham-2016][^gordon-2018][^dietrich-2019][^bulbul-2019][^bocquet-2020][^secco-2022][^lokken-2022][^mallaby-kay-2023][^lange-2023][^rubin-2025][^vitorelli-2026][^dou-2026] Within these pipelines, it provides cosmological distance and density implementations alongside general astronomical data-analysis utilities, typically paired with scientific Python packages such as **NumPy** (`entities/numpy`, candidate), **SciPy** (`entities/scipy`, candidate), and **Matplotlib** (`entities/matplotlib`, candidate).[^holland-2015][^fillingham-2016][^bocquet-2020][^lokken-2022][^lange-2023][^rubin-2025][^vitorelli-2026][^dou-2026]

Across the papers compiled in this wiki, **Astropy** appears as foundational analysis infrastructure spanning optical, X-ray, millimeter-wave Sunyaev-Zel'dovich (SZ), and Type Ia supernova (SN Ia) datasets, as well as $N$-body simulation post-processing and sampler benchmarking.[^holland-2015][^bulbul-2019][^bocquet-2020][^mallaby-kay-2023][^lange-2023][^rubin-2025]

## Key Facts
- **Subtype:** code[^vitorelli-2026][^mallaby-kay-2023]
- **Domain:** Astrophysics and cosmology data analysis, cosmological calculations, and numerical pipelines.[^dietrich-2019][^secco-2022][^mallaby-kay-2023][^vitorelli-2026]
- **Key Specifications:** Python library providing cosmological distance and density calculations (explicitly used for [Planck Collaboration](../entities/planck.md) 2018 flat $\Lambda$CDM distance and critical/matter density evaluations in individual-cluster weak-lensing fits) and core astronomical data-handling routines integrated into multi-package Python stacks.[^holland-2015][^mallaby-kay-2023][^rubin-2025][^vitorelli-2026]

## Relevance
**Astropy** serves as a common computational backbone across diverse astrophysical and cosmological analyses in the wiki:
- **Cluster Weak-Lensing & Scaling-Relation Calibration:** Used for cosmological distance and density calculations in Bayesian joint-fitting of individual cluster $\Delta\Sigma(R)$ profiles on [DES Year 3](../entities/des-y3.md) METACALIBRATION shears and DES Y6 [WaZP](../entities/wazp.md) clusters (as well as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)-like mocks),[^vitorelli-2026] and in the weak-lensing mass calibration of 32 [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) clusters observed with Magellan/Megacam and [Hubble Space Telescope (HST)](../entities/hst.md).[^dietrich-2019]
- **X-Ray & Optical Cluster Structure:** Used in [XMM-Newton](../entities/xmm-newton.md) and Wide Field Imager (WFI) optical analyses of 14 **REXCESS** (`entities/rexcess`, candidate) clusters comparing galaxy number density, intracluster medium (ICM) electron density, and [NFW Profile](../concepts/nfw-profile.md) dark matter profiles,[^holland-2015] as well as in [XMM-Newton](../entities/xmm-newton.md) X-ray ICM scaling-relation measurements ($L_X$, $M_{\mathrm{ICM}}$, $T_X$, $Y_X$) of 59 [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) clusters.[^bulbul-2019]
- **CMB × Optical SZ Cross-Correlations:** Paired with **HEALPix** (`entities/healpix`, candidate), **pixell** (`entities/pixell`, candidate), and **Mop-c-GT** (`entities/mop-c-gt`, candidate) in the $4.8\sigma$ hybrid kinematic SZ and $16.2\sigma$ thermal SZ analysis of [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR5, [DES Year 3](../entities/des-y3.md) [redMaGiC](../entities/redmagic.md), and [BOSS / eBOSS](../entities/boss.md) DR12 data,[^mallaby-kay-2023] and paired with **NumPy** (`entities/numpy`, candidate) and **COOP** (`entities/coop`, candidate) in oriented Compton-$y$ stacking of [Atacama Cosmology Telescope (ACT)](../entities/act.md) maps on [Dark Energy Survey (DES)](../entities/des.md) [redMaPPer](../entities/redmapper.md) clusters and [Buzzard](../entities/buzzard.md) mocks.[^lokken-2022]
- **Cosmic Shear, Supernova Cosmology, & Emulation:** Included in the [DES Year 3](../entities/des-y3.md) cosmic shear modeling and robustness pipeline,[^secco-2022] the Union3 SN Ia compilation and **UNITY1.5** (`entities/unity`, candidate) Bayesian hierarchical cosmology analysis,[^rubin-2025] the *Mira-Titan Universe* [Halo Mass Function](../concepts/halo-mass-function.md) Gaussian process emulator (`MiraTitanHMFemulator`) across an 8D $\nu w_0 w_a$CDM parameter space,[^bocquet-2020] and **NAUTILUS** (`entities/nautilus`, candidate) importance nested sampling benchmarks alongside **bagpipes** (`entities/bagpipes`, candidate) and **halotools** (`entities/halotools`, candidate).[^lange-2023]
- **Galaxy Quenching & Group Environments:** Used in analytic ram-pressure and turbulent viscous stripping calculations for 66 field dwarfs anchored to **ELVIS** (`entities/elvis`, candidate) subhalos,[^fillingham-2016] optical AGN suppression measurements across 695 [GAMA](../entities/gama.md) galaxy groups,[^gordon-2018] and group pre-processing and protection analyses in 25 [MCXC](../entities/mcxc.md) clusters with [SDSS](../entities/sdss.md)-DR18 spectroscopy.[^dou-2026]

## Related
- **NumPy** (`entities/numpy`, candidate) — foundational numerical array library paired with Astropy across cluster, SZ, SN Ia, simulation, and galaxy-evolution analyses.[^fillingham-2016][^bocquet-2020][^lokken-2022][^lange-2023][^rubin-2025][^dou-2026]
- **SciPy** (`entities/scipy`, candidate) — scientific computing library used alongside Astropy for numerical integration, optimization, and statistical tests.[^holland-2015][^fillingham-2016][^bocquet-2020][^lange-2023][^rubin-2025][^dou-2026]
- **Matplotlib** (`entities/matplotlib`, candidate) — plotting library routinely paired with Astropy for generating scientific figures.[^holland-2015][^fillingham-2016][^bocquet-2020][^secco-2022][^rubin-2025][^dou-2026]
- **HEALPix** (`entities/healpix`, candidate) — spherical sky pixelization library used alongside Astropy in ACT × DES SZ map processing.[^mallaby-kay-2023]
- [CAMB](../entities/camb.md) — Boltzmann code used alongside Astropy cosmology calculations to supply linear matter power spectra for two-halo cluster lensing terms.[^vitorelli-2026]
- [emcee](../entities/emcee.md) — MCMC sampler used in pipelines that also employ Astropy for X-ray scaling-relation and SZ profile modeling.[^bulbul-2019][^mallaby-kay-2023]
- **xlensing** (`entities/xlensing`, candidate) and **destacking** (`entities/destacking`, candidate) — cluster weak-lensing measurement and joint-fitting codes using Astropy for cosmological distances and densities.[^vitorelli-2026]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — overarching cosmological inference domain relying on Astropy distance, density, and analysis utilities.[^dietrich-2019][^bulbul-2019][^bocquet-2020][^lokken-2022][^mallaby-kay-2023][^vitorelli-2026]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — cluster lensing observable whose $\Sigma_{\rm crit}$ and physical radius conversions depend on cosmological distance calculations implemented via Astropy.[^dietrich-2019][^vitorelli-2026]

## Source History
- [dou-2026](../sources/dou-2026.md) — Used Astropy alongside Matplotlib, NumPy, Pandas, and SciPy in the [MCXC](../entities/mcxc.md) × [SDSS](../entities/sdss.md)-DR18 cluster infall galaxy-quenching analysis.[^dou-2026]
- [vitorelli-2026](../sources/vitorelli-2026.md) — Used Astropy's cosmology implementation for distance and density calculations in joint per-cluster weak-lensing ($\Delta\Sigma$) scaling-relation fits on mocks and [DES Year 3](../entities/des-y3.md) [WaZP](../entities/wazp.md) data.[^vitorelli-2026]
- [rubin-2025](../sources/rubin-2025.md) — Used Astropy alongside NumPy, SciPy, Matplotlib, Extinction, and PairV in the Union3 + **UNITY1.5** (`entities/unity`, candidate) Type Ia supernova cosmology analysis.[^rubin-2025]
- [lange-2023](../sources/lange-2023.md) — Used Astropy alongside **bagpipes** (`entities/bagpipes`, candidate), **halotools** (`entities/halotools`, candidate), NumPy, SciPy, and **TabCorr** (`entities/tabcorr`, candidate) in **NAUTILUS** (`entities/nautilus`, candidate) nested sampling benchmarks.[^lange-2023]
- [mallaby-kay-2023](../sources/mallaby-kay-2023.md) — Used Astropy and **HEALPix** (`entities/healpix`, candidate) as core libraries in the [ACT](../entities/act.md) DR5 × [DES Year 3](../entities/des-y3.md) × [BOSS / eBOSS](../entities/boss.md) DR12 hybrid kSZ and tSZ pipeline.[^mallaby-kay-2023]
- [lokken-2022](../sources/lokken-2022.md) — Used Astropy alongside NumPy, **COOP** (`entities/coop`, candidate), and **Healpy** (`entities/healpy`, candidate) in the [ACT](../entities/act.md) × [DES](../entities/des.md) [redMaPPer](../entities/redmapper.md) oriented tSZ stacking and [Buzzard](../entities/buzzard.md) validation study.[^lokken-2022]
- [secco-2022](../sources/secco-2022.md) — Used Astropy alongside **GetDist** (`entities/getdist`, candidate) and Matplotlib in the [DES Year 3](../entities/des-y3.md) cosmic shear cosmology and modeling-robustness analysis.[^secco-2022]
- [bocquet-2020](../sources/bocquet-2020.md) — Used Astropy in the analysis and plotting stack for the *Mira-Titan Universe* halo mass function emulator.[^bocquet-2020]
- [bulbul-2019](../sources/bulbul-2019.md) — Used Astropy alongside [emcee](../entities/emcee.md), **Sherpa** (`entities/sherpa`, candidate), **ChainConsumer** (`entities/chainconsumer`, candidate), and **TOPCAT** (`entities/topcat`, candidate) in the [XMM-Newton](../entities/xmm-newton.md) X-ray scaling-relation study of 59 [SPT-SZ](../entities/spt-sz.md) clusters.[^bulbul-2019]
- [dietrich-2019](../sources/dietrich-2019.md) — Used Astropy alongside **pyGTC** (`entities/pygtc`, candidate) in the weak-lensing mass calibration of 32 [SPT-SZ](../entities/spt-sz.md) clusters.[^dietrich-2019]
- [gordon-2018](../sources/gordon-2018.md) — Used Astropy as a core Python astronomy package in the [GAMA](../entities/gama.md) galaxy-group environmental AGN analysis.[^gordon-2018]
- [fillingham-2016](../sources/fillingham-2016.md) — Used Astropy alongside NumPy, SciPy, iPython, and Matplotlib in the analytic dwarf-satellite stripping study.[^fillingham-2016]
- [holland-2015](../sources/holland-2015.md) — Used Astropy alongside SciPy and Matplotlib in the optical (**MPG/ESO WFI** (`entities/mpg-eso-wfi`, candidate)) and [XMM-Newton](../entities/xmm-newton.md) profile comparison of 14 **REXCESS** (`entities/rexcess`, candidate) clusters.[^holland-2015]

[^bocquet-2020]: The Mira-Titan Universe. III. Emulation of the Halo Mass Function. human:bocquet-sebastian. 2020.
[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. human:esra-bulbul. 2019.
[^dietrich-2019]: Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters. human:dietrich-j-p. 2019.
[^dou-2026]: The dual effect of group-scale environments on galaxy quenching during cluster infall: Pre-processing and protection. human:dou-haoran. 2026.
[^fillingham-2016]: Under pressure: quenching star formation in low-mass satellite galaxies via stripping. human:fillingham-sean-p. 2016.
[^gordon-2018]: Galaxy And Mass Assembly (GAMA): the effect of galaxy group environment on active galactic nuclei. human:gordon-yjan-a. 2018.
[^holland-2015]: Optical and X-ray profiles in the REXCESS sample of galaxy clusters*. human:holland-john-g. 2015.
[^lange-2023]: NAUTILUS: boosting Bayesian importance nested sampling with deep learning. human:lange-johannes-u. 2023.
[^lokken-2022]: Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking. human:lokken-m. 2022.
[^mallaby-kay-2023]: Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator. human:mallaby-kay-m. 2023.
[^rubin-2025]: Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework. human:rubin-david. 2025.
[^secco-2022]: Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty. human:secco-l-f. 2022.
[^vitorelli-2026]: Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test. human:vitorelli-andre-z. 2026.
