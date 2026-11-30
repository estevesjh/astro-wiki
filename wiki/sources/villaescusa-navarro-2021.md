---
type: Source
title: "The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations"
description: "Introduces the CAMELS suite of 4,233 cosmological hydrodynamic and N-body simulations spanning thousands of cosmological and feedback models to train machine-learning emulators and marginalize over baryonic effects."
tags: ["cosmology", "hydrodynamic-simulations", "machine-learning"]
aliases: ["2021ApJ...915...71V", "2010.00619"]
bibcode: "2021ApJ...915...71V"
arxiv: "2010.00619"
doi: "10.48550/arXiv.2010.00619"
year: 2021
first_author: "Villaescusa-Navarro, Francisco"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJ...915...71V"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJ...915...71V"
    title: "The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations"
    author: "human:villaescusa-navarro"
    last_modified: "2021-01-01T00:00:00Z"
---

# Villaescusa-Navarro (2021): The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations

## Summary
The Cosmology and Astrophysics with MachinE Learning Simulations (CAMELS) project presents a suite of 4,233 cosmological simulations designed to provide theoretical predictions for summary statistics and full 2D/3D fields as a function of cosmology and baryonic astrophysics.[^raw] The suite comprises 2,184 (magneto-)hydrodynamic simulations executed with the AREPO and GIZMO codes—implementing the subgrid galaxy-formation physics of IllustrisTNG and SIMBA, respectively—alongside 2,049 companion N-body simulations.[^raw] Each run evolves $256^3$ dark matter particles (and $256^3$ gas resolution elements in hydrodynamic runs) in a $(25~h^{-1}{\rm Mpc})^3$ comoving box from $z = 127$ to $z = 0$, sampling a broad prior in $\Omega_{\rm m} \in [0.1, 0.5]$, $\sigma_8 \in [0.6, 1.0]$, and four supernova and AGN feedback normalization parameters ($A_{\rm SN1}$, $A_{\rm SN2}$, $A_{\rm AGN1}$, $A_{\rm AGN2}$).[^raw]

By spanning two distinct subgrid physics implementations across thousands of parameter combinations, CAMELS enables machine learning models to marginalize over baryonic uncertainties when extracting cosmological information from mildly non-linear to non-linear scales.[^raw] Although the IllustrisTNG and SIMBA suites produce broadly similar distributions of galaxy properties across the parameter space, they exhibit significantly different halo baryon fractions and baryonic suppression of the matter power spectrum, underscoring the need to marginalize over subgrid physics in cosmological analyses.[^raw] The paper further demonstrates CAMELS across multiple machine-learning workflows, including non-linear interpolation, likelihood-free parameter inference, symbolic regression, Generative Adversarial Networks (GANs), dimensionality reduction via convolutional autoencoders, and anomaly detection.[^raw]

## Key Claims & Measurements
- **Simulation suite scale:** CAMELS comprises 4,233 simulations (2,184 hydrodynamic and 2,049 N-body) yielding 143,922 snapshots across 34 saved redshifts ($z = 6, 5, 4, 3.5$, plus 30 redshifts logarithmically spaced from $1+z = 4$ to $1+z = 1$), tracking over 100 billion particles and fluid elements across a combined volume exceeding $(400~h^{-1}{\rm Mpc})^3$.[^raw]
- **Mass resolution and box size:** Each $(25~h^{-1}{\rm Mpc})^3$ box evolves $256^3$ dark matter particles of mass $6.49\times10^7~(\Omega_{\rm m}-\Omega_{\rm b})/0.251~h^{-1}M_\odot$ and $256^3$ initial gas elements of mass $1.27\times10^7~h^{-1}M_\odot$ (in hydrodynamic runs), initialized at $z = 127$ with 2LPT.[^raw]
- **Cosmological and astrophysical parameter space:** Fixed parameters are $\Omega_{\rm b} = 0.049$, $h = 0.6711$, $n_s = 0.9624$, $M_\nu = 0.0\text{ eV}$, $w = -1$, and $\Omega_K = 0$, while $\Omega_{\rm m} \in [0.1, 0.5]$, $\sigma_8 \in [0.6, 1.0]$, and four feedback parameters ($A_{\rm SN1}$, $A_{\rm SN2}$, $A_{\rm AGN1}$, $A_{\rm AGN2}$) are varied.[^raw]
- **Neural network emulation vs. cosmic variance:** A neural network trained to predict the cosmic star formation rate density from cosmological and astrophysical parameters achieves $\simeq 30\%$ accuracy, compared to $\simeq 20\%$ intrinsic scatter from cosmic variance.[^raw]
- **Likelihood-free parameter inference:** Neural networks trained on the cosmic star formation rate density constrain $\Omega_{\rm m}$, $\sigma_8$, $A_{\rm SN1}$, and $A_{\rm SN2}$ with average errors of $0.055$, $0.051$, $0.55$, and $0.25$, respectively, limited by the small simulation volume.[^raw]
- **Symbolic regression:** Analytic expressions discovered via symbolic regression predict the cosmic star formation rate density with $\simeq 45\%$ accuracy.[^raw]
- **GAN field generation:** A DCGAN trained on 2D gas temperature maps generates synthetic fields whose power spectra and 1-point probability distribution functions (PDFs) agree with true simulation maps within $15\%$ and $25\%$, respectively.[^raw]
- **Autoencoder compression and computational trade-off:** A convolutional autoencoder compresses $64 \times 64$ 2D temperature fields into a 500-channel bottleneck and reconstructs unseen cosmologies/astrophysics with comparable accuracy while flagging out-of-distribution anomalies; training required $\sim 150$ GPU hours compared to $\sim 6,000$ CPU hours per hydrodynamic simulation.[^raw]

## Key Equations & Formalism
- **Summary-statistic mapping:** CAMELS aims to learn a general function mapping cosmological parameters $\vec{\theta}_{\rm c}$, astrophysical parameters $\vec{\theta}_{\rm a}$, and redshift $z$ to any target summary statistic $S(z)$:
  $$S(z) = f(\vec{\theta}_{\rm c}, \vec{\theta}_{\rm a}, z)$$
  where $\vec{\theta}_{\rm c}$ and $\vec{\theta}_{\rm a}$ denote the vectors of cosmological and astrophysical parameters, respectively.[^raw]
- **Field-level mapping:** Generalized to 2D or 3D spatial fields $F(\vec{x}, z)$ conditioned on initial conditions:
  $$F(\vec{x}, z) = g(\vec{\theta}_{\rm c}, \vec{\theta}_{\rm a}, \delta(\vec{x}), \delta(\vec{y}))$$
  where $\delta(\vec{x})$ and $\delta(\vec{y})$ represent the initial density field at position $\vec{x}$ and in its surrounding environment $\vec{y}$ ($\vec{y} \ne \vec{x}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S(z)$ | Generic cosmological or astrophysical summary statistic at redshift $z$ | observable-dependent |
| $F(\vec{x}, z)$ | 2D or 3D spatial density or temperature field at position $\vec{x}$ and redshift $z$ | field-dependent |
| $\vec{\theta}_{\rm c}$ | Vector of cosmological parameters ($\Omega_{\rm m}$, $\sigma_8$) | dimensionless |
| $\vec{\theta}_{\rm a}$ | Vector of astrophysical feedback parameters ($A_{\rm SN1}$, $A_{\rm SN2}$, $A_{\rm AGN1}$, $A_{\rm AGN2}$) | dimensionless normalization |
| $\delta(\vec{x})$ | Initial linear overdensity field at position $\vec{x}$ | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter today | dimensionless; varied in $[0.1, 0.5]$ |
| $\Omega_{\rm b}$ | Baryon density parameter today | dimensionless; fixed at $0.049$ |
| $\sigma_8$ | Linear matter fluctuation amplitude in $8~h^{-1}{\rm Mpc}$ spheres | dimensionless; varied in $[0.6, 1.0]$ |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\text{ km s}^{-1}\text{ Mpc}^{-1})$; fixed at $0.6711$ |
| $n_s$ | Scalar spectral index of primordial perturbations | dimensionless; fixed at $0.9624$ |
| $M_\nu$ | Sum of neutrino masses | eV; fixed at $0.0\text{ eV}$ |
| $A_{\rm SN1}, A_{\rm SN2}$ | Supernova/galactic-wind feedback normalization factors | dimensionless |
| $A_{\rm AGN1}, A_{\rm AGN2}$ | AGN kinetic feedback normalization factors | dimensionless |

## Data, Mocks & Tools Used
- **CAMELS** (`entities/camels`, candidate) — Primary 4,233-simulation suite generated and analyzed in this work.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh magneto-hydrodynamics code used for the IllustrisTNG-physics CAMELS suite.[^raw]
- **GIZMO** (`entities/gizmo`, candidate) — Meshless finite-mass hydrodynamics code used for the SIMBA-physics CAMELS suite.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Subgrid galaxy-formation physics model implemented in one half of the CAMELS hydrodynamic suite.[^raw]
- [SIMBA](../entities/simba.md) — Subgrid galaxy-formation physics model implemented in the second half of the CAMELS hydrodynamic suite.[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo and galaxy finder run on-the-fly for IllustrisTNG runs and in post-processing for SIMBA runs.[^raw]
- **Amiga Halo Finder (AHF)** (`entities/ahf`, candidate) — Secondary (sub)halo cataloger run to provide alternative halo catalogs.[^raw]
- **Pylians3** (`entities/pylians3`, candidate) — Analysis library used extensively for power spectra, bispectra, and post-processing.[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Reference cosmological hydrodynamic simulation and subgrid physics model
- [SIMBA](../entities/simba.md) — Reference cosmological hydrodynamic simulation and subgrid physics model
- [Illustris](../entities/illustris.md) — Earlier large-volume cosmological hydrodynamic simulation
- [EAGLE](../entities/eagle.md) — Large-volume cosmological hydrodynamic simulation
- [BAHAMAS](../entities/bahamas.md) — Large-volume cosmological hydrodynamic simulation for cluster/LSS baryonic effects
- [Magneticum](../entities/magneticum.md) — Large-volume cosmological hydrodynamic simulation
- **Quijote** (`entities/quijote`, candidate) — Large N-body simulation suite for quantifying non-Gaussian cosmological information
- [Planck](../entities/planck.md) — CMB cosmology benchmark
- [CMB-S4](../entities/cmb-s4.md) — Upcoming CMB survey motivating small-scale baryonic marginalization
- [DESI](../entities/desi.md) — Upcoming spectroscopic survey
- [eROSITA](../entities/erosita.md) — X-ray cluster survey
- [Euclid](../entities/euclid.md) — Upcoming wide-field weak-lensing and galaxy-clustering mission
- [Roman](../entities/roman.md) — Upcoming space-based cosmological survey
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical weak-lensing and cluster survey
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB observatory
- [SUBFIND](../entities/subfind.md) — Halo/subhalo structure finder

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback modifying small-scale matter power spectra and halo baryon fractions
- [Halo Mass Function](../concepts/halo-mass-function.md) — Abundance of dark matter halos as a function of mass across CAMELS variations
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Key galaxy-formation diagnostic characterized across the parameter space
- [Bayesian Inference](../concepts/bayesian-inference.md) — Likelihood-free inference and baryonic marginalization using neural networks
- [Cosmic Shear](../concepts/cosmic-shear.md) — Motivating non-Gaussian weak-lensing observable affected by small-scale baryonic physics
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating probe limited in CAMELS by the $(25~h^{-1}{\rm Mpc})^3$ box volume
- [Dark Energy](../concepts/dark-energy.md) — Cosmological parameter target for upcoming surveys

## Limitations & Caveats
- **Resolution floor:** Mass and spatial resolution limit resolved structures to scales above $\sim 1~h^{-1}{\rm kpc}$, and only halos above $6.5\times10^9~(\Omega_{\rm m}-\Omega_{\rm b})/0.251~h^{-1}M_\odot$ contain at least 100 dark matter particles, precluding sub-halo Milky Way dark-matter constraints.[^raw]
- **Small simulation volume:** The $(25~h^{-1}{\rm Mpc})^3$ comoving box omits long-wavelength modes, suppressing massive galaxy clusters, large voids, and full-scale matter power spectrum normalization.[^raw]
- **Restricted parameter variations:** Only two cosmological parameters ($\Omega_{\rm m}$, $\sigma_8$) and four feedback parameters ($A_{\rm SN1}$, $A_{\rm SN2}$, $A_{\rm AGN1}$, $A_{\rm AGN2}$) vary, while $\Omega_{\rm b}$, $h$, $n_s$, $M_\nu$, and $w$ remain fixed—preventing separation of $\Omega_{\rm b}/\Omega_{\rm m}$ effects from $\Omega_{\rm m}$ alone.[^raw]
- **Proof-of-concept regime:** While CAMELS is the largest hydrodynamic suite for ML, direct analysis of Stage-IV survey data will require larger-volume extensions, separate-universe runs, and broader cosmological/astrophysical parameter coverage.[^raw]

## Key Figures
- `Pk_ICs.pdf` — Initial conditions matter power spectrum check.[^raw]
- `Pk_m_z=0.pdf` — Matter power spectrum at $z = 0$ across CAMELS variations.[^raw]
- `Pk_ratio.pdf` — Ratio of hydrodynamic to N-body matter power spectra illustrating baryonic effects.[^raw]
- `Pk_ratio_new.pdf` — Updated matter power spectrum ratio comparison across suites.[^raw]
- `HMF_IllustrisTNG.pdf` — Halo mass function across the CAMELS IllustrisTNG suite.[^raw]
- `SFRH.pdf` — Cosmic star formation rate history across CAMELS models.[^raw]
- `SFRH_2_params_SIMBA.pdf` — Cosmic star formation rate density dependence on two SIMBA parameters.[^raw]
- `SFRH_NN_1parameter_SIMBA.pdf` — Neural network predictions for cosmic star formation rate density varying one SIMBA parameter.[^raw]
- `SFRH_NN_1parameter_SIMBA_vs_true.pdf` — Comparison between neural network predictions and true SIMBA star formation rate density.[^raw]
- `SFRH_NN_SIMBA.pdf` — Neural network parameter inference / emulation performance on SIMBA star formation rate history.[^raw]
- `SFRH_SG.pdf` — Symbolic regression predictions for the cosmic star formation rate history.[^raw]
- `GAN_summaries.pdf` — Power spectra and 1-point PDFs comparing GAN-generated and simulated 2D temperature fields.[^raw]
- `CAMEL_original.png` — Original input image used in the convolutional autoencoder anomaly-detection test.[^raw]
- `CAMEL_reconstructed.png` — Autoencoder-reconstructed image highlighting anomaly detection on the CAMELS logo.[^raw]
- `big_image.png` — Large-format visualization of CAMELS simulation fields.[^raw]

[^raw]: Villaescusa-Navarro, Francisco (2021). "The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations." 2021ApJ...915...71V.
