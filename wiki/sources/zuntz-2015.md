---
type: Source
title: "CosmoSIS: Modular cosmological parameter estimation"
description: "Presents CosmoSIS, a modular, multi-language cosmological parameter estimation framework that decouples physics pipelines, a C++ datablock, and samplers to enable reproducible multi-probe inference."
tags: ["cosmology", "bayesian-inference", "software"]
aliases: ["2015A&C....12...45Z", "1409.3409"]
bibcode: "2015A&C....12...45Z"
arxiv: "1409.3409"
doi: "10.48550/arXiv.1409.3409"
year: 2015
first_author: "Zuntz, J."
journal: "A&C"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015A&C....12...45Z"
sources:
  - id: "raw"
    resource: "../../raw/2015A&C....12...45Z"
    title: "CosmoSIS: Modular cosmological parameter estimation"
    author: "human:zuntz"
    last_modified: "2015-01-01T00:00:00Z"
---

# Zuntz (2015): CosmoSIS: Modular cosmological parameter estimation

## Summary
Cosmological parameter estimation (CPE) for Stage III and future surveys faces non-linear scales, correlated multi-probe systematics (such as photometric redshift errors and baryonic effects), high-dimensional nuisance spaces, and alternative cosmological models beyond $\Lambda$CDM.[^raw] To address these challenges, this paper introduces [CosmoSIS](../entities/cosmosis.md), a modular parameter estimation framework designed to connect, share, and advance existing inference tools rather than re-implement physical calculations from scratch.[^raw]

In [CosmoSIS](../entities/cosmosis.md), a likelihood evaluation is structured as a pipeline of loosely coupled modules that communicate exclusively through a shared C++ `datablock` object, while a Python runtime coordinates configuration, execution, output logging, and sampling.[^raw] Modules can be written in C, C++, Fortran, or Python and loaded via Python `ctypes` with minimal overhead, allowing individual physical models, systematic parameterizations, or samplers (such as grid, Nelder-Mead optimization, [emcee](../entities/emcee.md), and [MultiNest](../entities/multinest.md)) to be swapped via configuration files.[^raw]

The framework ships with the CosmoSIS Standard Library (CSL), a version-controlled collection of common modules including [CAMB](../entities/camb.md), [Planck](../entities/planck.md) and [CFHTLenS](../entities/cfhtlens.md) likelihoods, mass functions, bias parameterizations, and source redshift distributions, alongside seven out-of-the-box demonstration pipelines.[^raw]

## Key Claims & Measurements
- **Modular architecture:** Decouples pipelines, interchangeable multi-language modules (C, C++, Fortran, Python via `ctypes`), a fast C++ `datablock`, and samplers under a Python runtime.[^raw]
- **Systematics dimensionality:** Notes that [Planck](../entities/planck.md) required about 20 nuisance parameters for physical and instrumental systematics, motivating flexible modular frameworks as parameter spaces grow.[^raw]
- **Reproducibility:** Pipeline outputs record all runtime options and module assumptions so analyses can be regenerated and verified later.[^raw]
- **Demonstration suite:** Demonstrates 7 working examples covering [CAMB](../entities/camb.md) theory outputs (Demo 1), [Planck](../entities/planck.md) + **BICEP2** (`entities/bicep2`, candidate) likelihoods (Demo 2), 1D grid slicing of tensor-to-scalar ratio $r$ on **BICEP2** (Demo 3), Nelder-Mead maximum-likelihood optimization on [Planck](../entities/planck.md) (Demo 4), [emcee](../entities/emcee.md) MCMC on **JLA Supernovae** (`entities/jla`, candidate) in $(h, \Delta M)$ (Demo 5), a 6-module [CFHTLenS](../entities/cfhtlens.md) cosmic shear pipeline (Demo 6), and 2D grid sampling of [BOSS](../entities/boss.md) DR9 $f\sigma_8$ constraints in $(\Omega_m, \sigma_8)$ (Demo 7).[^raw]

## Key Equations & Formalism
- **Modular galaxy power spectrum calculation:**
  $$P_g(k,z) = b^2(k,z)P_{\mathrm{NL}}(k,z)$$
  where $b(k,z)$ is the galaxy bias model and $P_{\mathrm{NL}}(k,z)$ is the non-linear matter power spectrum (e.g., from [Halofit](../entities/halofit.md)).[^raw]
- **Grid sampler scaling:**
  $$N_{\mathrm{samples}} = (n_{\mathrm{grid}})^{n_{\mathrm{dim}}}$$
  where $n_{\mathrm{grid}}$ is the number of grid points per dimension and $n_{\mathrm{dim}}$ is the parameter-space dimensionality, making grid sampling unfeasible above $\sim 4$ dimensions.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(k,z)$ | Linear matter power spectrum | function of wavenumber $k$ and redshift $z$ |
| $P_{\mathrm{NL}}(k,z)$ | Non-linear matter power spectrum | function of wavenumber $k$ and redshift $z$ |
| $b(k,z)$ | Galaxy bias model | dimensionless |
| $P_g(k,z)$ | Galaxy power spectrum | $b^2(k,z)P_{\mathrm{NL}}(k,z)$ |
| $r$ | Primordial tensor-to-scalar ratio | dimensionless |
| $D_A(z)$ | Angular diameter distance | background cosmology function |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $\Delta M$ | Supernova magnitude nuisance parameter | mag |
| $\sigma_8$ | RMS matter fluctuation amplitude | dimensionless |
| $\Omega_m$ | Matter density parameter | dimensionless |
| $f\sigma_8$ | Linear growth rate times $\sigma_8$ | dimensionless |
| $w(z)$ | Dynamical dark energy equation of state | dimensionless |
| $n_{\mathrm{grid}}$ | Grid points per dimension in grid sampler | integer count |
| $n_{\mathrm{dim}}$ | Number of sampled parameter dimensions | integer count |

## Data, Mocks & Tools Used
- [CosmoSIS](../entities/cosmosis.md) — modular parameter estimation framework and standard library (CSL) presented in this paper.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code wrapped as a CosmoSIS module for CMB spectra, $P(k,z)$, and background $D_A(z)$.[^raw]
- [Halofit](../entities/halofit.md) — non-linear matter power spectrum module used in the [CFHTLenS](../entities/cfhtlens.md) pipeline.[^raw]
- [emcee](../entities/emcee.md) — parallel MCMC sampler used in the JLA supernova demonstration.[^raw]
- [MultiNest](../entities/multinest.md) — parallel nested sampler supported for complex pipelines such as [CFHTLenS](../entities/cfhtlens.md).[^raw]
- [Planck](../entities/planck.md) — CMB likelihood module used in Demos 2 and 4.[^raw]
- **BICEP2** (`entities/bicep2`, candidate) — B-mode likelihood module used in Demos 2 and 3.[^raw]
- **JLA Supernovae** (`entities/jla`, candidate) — [SDSS](../entities/sdss.md) supernova sample likelihood used in Demo 5.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — cosmic shear likelihood pipeline used in Demo 6.[^raw]
- [BOSS](../entities/boss.md) — DR9 $f\sigma_8$ growth-rate measurements used in Demo 7.[^raw]

## Entities Mentioned
- [CosmoSIS](../entities/cosmosis.md) — core framework introduced.[^raw]
- [CAMB](../entities/camb.md), [CLASS](../entities/class.md), [Halofit](../entities/halofit.md), [CosmoLike](../entities/cosmolike.md) — cosmological theory, Boltzmann, and covariance codes discussed or wrapped.[^raw]
- [CosmoMC](../entities/cosmomc.md), **MontePython** (`entities/montepython`, candidate), **CosmoHammer** (`entities/cosmohammer`, candidate), **CosmoPMC** (`entities/cosmopmc`, candidate) — existing parameter estimation frameworks compared in Section 1.[^raw]
- [emcee](../entities/emcee.md), [MultiNest](../entities/multinest.md) — parallel samplers integrated into CosmoSIS.[^raw]
- [Planck](../entities/planck.md), [CFHTLenS](../entities/cfhtlens.md), [BOSS](../entities/boss.md), [SDSS](../entities/sdss.md), [Dark Energy Survey (DES)](../entities/des.md), [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md), **BICEP2** (`entities/bicep2`, candidate), **JLA Supernovae** (`entities/jla`, candidate) — surveys, datasets, and collaborations referenced in examples and acknowledgements.[^raw]

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — likelihood evaluation, priors, MCMC, nested sampling, and kernel density estimation post-processing.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — 6-module [CFHTLenS](../entities/cfhtlens.md) shear spectra and correlation pipeline.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — $b(k,z)$ modeling in galaxy power spectrum pipelines.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — dynamical dark energy $w(z)$ and modified gravity extensions beyond $\Lambda$CDM.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — background expansion probe contrasted with non-linear multi-probe regimes.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — baryonic effects on the matter power spectrum as a correlated systematic.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — photometric redshift errors as a correlated multi-probe systematic.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — growth rate $f\sigma_8$ constraints from [BOSS](../entities/boss.md) DR9.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fisher matrix approximations and late-time covariance calculations.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — mass functions adapted from the Komatsu Cosmology Routine Library in the CSL.[^raw]

## Limitations & Caveats
- **Wrapper and interpolation overhead:** Connecting modules introduces wrapper code overhead, potential bugs at module boundaries, and interpolation inaccuracies when modules expect different grid samplings.[^raw]
- **Speed vs. monolithic coupling:** Tightly coupled shortcuts and optimizations available in monolithic codes may not be available in a modular architecture.[^raw]
- **Consistency and pipeline complexity risks:** Modularity can be misused if cosmology-dependent errors are not tracked consistently, and ease of assembly can tempt users to build overly complex, hard-to-converge pipelines.[^raw]
- **Legacy code adaptation:** Existing cosmology codes are rarely written modularly and require modification to fit the CosmoSIS datablock interface.[^raw]
- **Grid sampler dimensionality:** Grid sampling scales as $(n_{\mathrm{grid}})^{n_{\mathrm{dim}}}$ and becomes unfeasible above $\sim 4$ dimensions.[^raw]

## Key Figures
- `galaxy_power.png` — Schematic of the modular calculations for a galaxy power spectrum likelihood.[^raw]
- `demo1.png` — CMB spectra and cosmology theory values saved from the `camb` CosmoSIS module (Demo 1).[^raw]
- `demo3.png` — Constraints on the primordial tensor-to-scalar ratio $r$ from BICEP2 B-mode data with 68% and 95% contours (Demo 3).[^raw]
- `emcee_example.png` — Constraints from the JLA SDSS supernova sample on $h$ and $\Delta M$ using the `emcee` sampler (Demo 5).[^raw]
- `cfhtls_example.png` — Cosmic shear spectra generated for the CFHTLenS redshift bins (Demo 6).[^raw]
- `grid_example.png` — 2D grid constraints on $\Omega_m$ and $\sigma_8$ from BOSS measurements of $f\sigma_8$ (Demo 7).[^raw]
- `repositories.png` — Structure of CosmoSIS showing core and per-user module repositories.[^raw]
- `datablock.png` — Present in raw directory (architecture/datablock diagram; corresponding section truncated in provided text).[^raw]
- `cfhtlens_pipeline.png` — Present in raw directory (CFHTLenS pipeline diagram; corresponding appendix truncated in provided text).[^raw]
- `gg-lensing-diagram.pdf` — Present in raw directory (corresponding appendix truncated in provided text).[^raw]

[^raw]: Zuntz, J. (2015). "CosmoSIS: Modular cosmological parameter estimation." 2015A&C....12...45Z.
