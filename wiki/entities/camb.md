---
type: Entity
title: "CAMB"
description: "Cosmological software package and CosmoSIS module used to compute linear matter power spectra for mock covariance generation, galaxy clustering, and cluster weak-lensing halo models."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "aguena-2023"
    resource: "../sources/aguena-2023.md"
    title: "Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing"
    author: "human:aguena-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "amendola-2018"
    resource: "../sources/amendola-2018.md"
    title: "Cosmology and fundamental physics with the Euclid satellite"
    author: "human:amendola-luca"
    last_modified: 2018-01-01T00:00:00Z
  - id: "beutler-2011"
    resource: "../sources/beutler-2011.md"
    title: "The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant"
    author: "human:beutler-florian"
    last_modified: 2011-01-01T00:00:00Z
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "costanzi-2026"
    resource: "../sources/costanzi-2026.md"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "despali-2016"
    resource: "../sources/despali-2016.md"
    title: "The universality of the virial halo mass function and models for non-universality of other halo definitions"
    author: "human:giulia-despali"
    last_modified: 2016-01-01T00:00:00Z
  - id: "evrard-2014"
    resource: "../sources/evrard-2014.md"
    title: "A model for multiproperty galaxy cluster statistics"
    author: "human:evrard-august-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "mcclintock-2019a"
    resource: "../sources/mcclintock-2019a.md"
    title: "The Aemulus Project. II. Emulating the Halo Mass Function"
    author: "human:mcclintock-thomas"
    last_modified: 2019-01-01T00:00:00Z
  - id: "raghunathan-2019a"
    resource: "../sources/raghunathan-2019a.md"
    title: "Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data"
    author: "human:raghunathan-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "raghunathan-2019b"
    resource: "../sources/raghunathan-2019b.md"
    title: "Detection of CMB-Cluster Lensing using Polarization Data from SPTpol"
    author: "human:raghunathan-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "salcedo-2020"
    resource: "../sources/salcedo-2020.md"
    title: "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations"
    author: "human:salcedo-andres-n"
    last_modified: 2020-01-01T00:00:00Z
  - id: "semboloni-2011"
    resource: "../sources/semboloni-2011.md"
    title: "Quantifying the effect of baryon physics on weak lensing tomography"
    author: "human:semboloni-elisabetta"
    last_modified: 2011-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "vitorelli-2026"
    resource: "../sources/vitorelli-2026.md"
    title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
    author: "human:vitorelli-andre-z"
    last_modified: 2026-11-30T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
---

# CAMB

## Overview
CAMB is a cosmology software package used across large-scale structure and galaxy cluster analyses to compute linear matter power spectra.[^beutler-2011][^vitorelli-2026] Within likelihood pipelines such as **CosmoSIS** (`entities/cosmosis`, candidate), CAMB operates as a dedicated theory module supplying cosmological predictions during Markov Chain Monte Carlo (MCMC) sampling.[^aguena-2023]

In observational analyses, CAMB linear power spectra serve both as the theoretical baseline for generating log-normal mock galaxy catalogs used in covariance estimation and as an input to two-halo terms in cluster weak-lensing halo models.[^beutler-2011][^vitorelli-2026]

## Key Facts
- **Subtype:** code[^aguena-2023]
- **Domain:** cosmology and large-scale structure[^beutler-2011][^aguena-2023][^vitorelli-2026]
- **Primary Output:** Linear matter power spectra used in galaxy clustering mocks and two-halo cluster lensing models.[^beutler-2011][^vitorelli-2026]
- **Pipeline Integration & Runtime:** Integrated as a module in **CosmoSIS** (`entities/cosmosis`, candidate), where a single evaluation takes $\sim 4\text{ s}$ on a 2 GHz Intel Core i5 processor (compared to $< 0.1\text{ s}$ without projection effects and $\sim 1.9\text{ s}$ with projection effects for a C++ cluster abundance and lensing module evaluating 12 **DES Year 1** (`entities/des-y1`, candidate) richness-redshift bins).[^aguena-2023]

## Relevance
CAMB provides the linear matter power spectrum foundation required for both mock validation and analytical forward modeling in survey cosmology:
- **BAO & Galaxy Clustering Covariance:** In the 6dF Galaxy Survey analysis of $75\,117$ $K$-selected galaxies ($z_{\rm eff} = 0.106$), a CAMB linear power spectrum with nonlinear Gaussian damping was used to build 200 log-normal mock realizations for estimating the two-point correlation function $\xi(s)$ covariance matrix.[^beutler-2011]
- **Cluster Weak-Lensing Halo Models:** In Bayesian joint-fitting analyses of individual cluster excess surface mass density profiles $\Delta\Sigma(R)$ on **DES Year 3** (`entities/des-y3`, candidate) METACALIBRATION shears and **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate)-like mocks, a CAMB linear power spectrum is paired with Tinker et al. (2010) halo bias to model the linear-bias two-halo term.[^vitorelli-2026]
- **Likelihood Performance Benchmarking:** In **CosmoSIS** (`entities/cosmosis`, candidate) cluster cosmology pipelines for the **Dark Energy Survey (DES)** (`entities/des`, candidate) and **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), CAMB runtime ($\sim 4\text{ s}$ per call) serves as a reference benchmark when optimizing cluster-count and weak-lensing likelihood modules.[^aguena-2023]

## Related
- **CosmoSIS** (`entities/cosmosis`, candidate) — cosmological inference framework that hosts a CAMB module alongside C++ cluster cosmology modules.[^aguena-2023]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — optical imaging survey whose **DES Year 1** (`entities/des-y1`, candidate) and **DES Year 3** (`entities/des-y3`, candidate) cluster cosmology and weak-lensing analyses benchmark against or incorporate CAMB linear power spectra.[^aguena-2023][^vitorelli-2026]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — next-generation survey motivating fast **CosmoSIS** (`entities/cosmosis`, candidate) likelihood pipelines and LSST-like individual cluster weak-lensing forecasts using CAMB power spectra.[^aguena-2023][^vitorelli-2026]
- **Halo Model** (`concepts/halo-model`, candidate) — combines a one-halo NFW profile with a linear-bias two-halo term built from a CAMB linear power spectrum.[^vitorelli-2026]
- **Stacked Cluster Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate) — $\Delta\Sigma(R)$ observable modeled using a CAMB-based two-halo term in individual-cluster joint scaling-relation fits.[^vitorelli-2026]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — cosmological inference domain integrating CAMB inside **CosmoSIS** (`entities/cosmosis`, candidate) MCMC pipelines.[^aguena-2023]

## Source History
- [vitorelli-2026](../sources/vitorelli-2026.md) — uses a CAMB linear power spectrum with Tinker et al. (2010) bias for the two-halo term in an individual-cluster weak-lensing ($\Delta\Sigma(R)$) Bayesian joint-fitting framework.[^vitorelli-2026]
- [aguena-2023](../sources/aguena-2023.md) — benchmarks a C++ cluster abundance and weak-lensing package in **CosmoSIS** (`entities/cosmosis`, candidate) against the $\sim 4\text{ s}$ evaluation time of the **CosmoSIS** (`entities/cosmosis`, candidate) CAMB module.[^aguena-2023]
- [beutler-2011](../sources/beutler-2011.md) — uses a CAMB linear power spectrum with nonlinear Gaussian damping to generate 200 log-normal mocks for 6dFGS BAO covariance estimation.[^beutler-2011]

[^aguena-2023]: Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing. M. Aguena et al. 2023.
[^beutler-2011]: The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant. Florian Beutler et al. 2011.
[^vitorelli-2026]: Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test. Andre Z. Vitorelli et al. 2026.
