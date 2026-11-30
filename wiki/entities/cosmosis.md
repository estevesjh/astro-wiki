---
type: Entity
title: "CosmoSIS"
description: "Modular cosmological parameter estimation and MCMC likelihood sampling framework used to integrate forward-modeling pipelines for galaxy cluster counts, weak lensing, and survey calibration products."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:18Z }
sources:
  - id: "aguena-2023"
    resource: "../sources/aguena-2023.md"
    title: "Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing"
    author: "human:aguena-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "bocquet-2019"
    resource: "../sources/bocquet-2019.md"
    title: "Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope"
    author: "human:bocquet-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "park-2023"
    resource: "../sources/park-2023.md"
    title: "Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters"
    author: "human:park-youngsoo"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sunayama-2024"
    resource: "../sources/sunayama-2024.md"
    title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
    author: "human:sunayama-tomomi"
    last_modified: 2024-01-01T00:00:00Z
  - id: "yin-2025"
    resource: "../sources/yin-2025.md"
    title: "Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies"
    author: "human:yin-b"
    last_modified: 2025-01-01T00:00:00Z
---

# CosmoSIS

## Overview
CosmoSIS is a modular cosmological inference framework that hosts forward-modeling likelihood pipelines and Markov Chain Monte Carlo (MCMC) sampling workflows over high-dimensional parameter spaces.[^aguena-2023] Within galaxy cluster cosmology, Aguena et al. (2023) integrate a modular C++ package into CosmoSIS that couples **CUBA** (`entities/cuba`, candidate) multidimensional numerical integration (up to eight dimensions) with callable C++ classes for physical ingredients such as the **Halo mass function dn/dM** (`concepts/halo-mass-function`, candidate), **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate), redshift uncertainties, **Cluster miscentering offset P(R_mis) and f_cen** (`concepts/miscentering`, candidate), and **Line-of-sight projection effects (uncorrelated + correlated LSS)** (`concepts/projection-effects`, candidate).[^aguena-2023]

This modular architecture allows alternative theoretical prescriptions to be swapped without modifying the integration infrastructure and enables likelihood evaluations across $\sim 10^6$ MCMC steps for wide-field imaging surveys such as the **Dark Energy Survey (DES)** (`entities/des`, candidate) and the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^aguena-2023]

## Key Facts
- **Subtype:** code[^aguena-2023]
- **Domain:** cluster-cosmology, weak-lensing, likelihood-inference[^aguena-2023]
- **Key Specifications:** Supports modular C++ physics classes integrated with **CUBA** (`entities/cuba`, candidate) multidimensional integration and an automated testing and validation suite; computes cluster abundance and weak-lensing mass predictions across 12 richness-redshift bins in less than $0.1\ \mathrm{s}$ per likelihood evaluation on a single 2 GHz Intel Core i5 core.[^aguena-2023]

## Relevance
CosmoSIS serves as a host inference environment for fast, reproducible cluster abundance and weak-lensing mass calibration pipelines needed as survey volumes grow from **DES Year 1** (`entities/des-y1`, candidate) to **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^aguena-2023] In an independent 14-parameter reanalysis of the **DES Year 1** (`entities/des-y1`, candidate) cluster abundance and weak-lensing mass data vector (excluding projection effects in the richness-mass relation), the C++ CosmoSIS module yields $\Omega_{\mathrm{m}} = 0.210 \pm 0.046$ and $\sigma_8 = 0.813 \pm 0.057$, consistent within $0.5\sigma$ with the fiducial Fortran-based **PolyChord** (`entities/polychord`, candidate) reanalysis ($\Omega_{\mathrm{m}} = 0.191 \pm 0.043$, $\sigma_8 = 0.834 \pm 0.059$), or within $0.3\sigma$ under alternative prior choices.[^aguena-2023] The package also recovers all 12 input parameters within $1\sigma$ on synthetic mocks and forward-models stacked weak-lensing **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) profiles.[^aguena-2023]

Across the broader cluster and weak-lensing cosmology analyses indexed with this entity, multi-parameter likelihood pipelines similarly combine cluster abundances, weak-lensing mass calibration, projected clustering, and calibrated source redshift posteriors—such as the 27-parameter **Dark Emulator** (`entities/dark-emulator`, candidate) forward models on **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters,[^park-2023][^sunayama-2024] joint Sunyaev-Zel'dovich, weak-lensing, and X-ray inference on **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate),[^bocquet-2019] and compressed $M = 7$ redshift mode-projection inputs for **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 weak lensing.[^yin-2025]

## Related
- **CUBA** (`entities/cuba`, candidate) — multidimensional numerical integration library used inside the CosmoSIS C++ cluster-cosmology package[^aguena-2023]
- **PolyChord** (`entities/polychord`, candidate) — sampler used in the fiducial **DES Year 1** (`entities/des-y1`, candidate) reanalysis benchmarked against the CosmoSIS C++ pipeline[^aguena-2023]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — survey whose Year 1 cluster data vector validates the CosmoSIS cluster module and whose Year 6 source redshift calibration feeds weak-lensing likelihoods[^aguena-2023][^yin-2025]
- **DES Year 1** (`entities/des-y1`, candidate) — cluster abundance and weak-lensing dataset reanalyzed with the CosmoSIS C++ module[^aguena-2023]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — upcoming wide-field survey motivating fast cluster forward-modeling pipelines in CosmoSIS[^aguena-2023]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — primary scientific application of the CosmoSIS cluster forward-modeling package[^aguena-2023]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — lensing observable forward-modeled alongside cluster counts in the CosmoSIS module[^aguena-2023]
- **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate) — modular physical component parameterized and sampled within the CosmoSIS cluster likelihood[^aguena-2023]

## Source History
- [aguena-2023](../sources/aguena-2023.md) — Introduces and validates a modular C++ cluster-cosmology forward-modeling package built into CosmoSIS using **CUBA** (`entities/cuba`, candidate), demonstrating $<0.1\ \mathrm{s}$ likelihood evaluations and agreement within $0.3\text{--}0.5\sigma$ with fiducial **DES Year 1** (`entities/des-y1`, candidate) constraints.[^aguena-2023]
- [bocquet-2019](../sources/bocquet-2019.md) — Presents joint multiwavelength cosmological and scaling-relation likelihood inference for 365 **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters ($\xi > 5$, $0.25 < z < 1.75$) calibrated with Magellan/Megacam and **Hubble Space Telescope (HST)** (`entities/hst`, candidate) weak lensing plus **Chandra X-ray Observatory** (`entities/chandra`, candidate) X-ray data.[^bocquet-2019]
- [park-2023](../sources/park-2023.md) — Performs a 27-parameter forward-modeling likelihood analysis of **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) abundance, projected clustering, and weak lensing with **Dark Emulator** (`entities/dark-emulator`, candidate) and an anisotropic boost $\Pi(R)$, finding $S_8 = 0.715_{-0.021}^{+0.024}$ in $>3.5\sigma$ tension with **Planck Collaboration / CMB** (`entities/planck`, candidate) 2018.[^park-2023]
- [sunayama-2024](../sources/sunayama-2024.md) — Conducts a blind joint forward-modeling likelihood analysis of 8,379 **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters with HSC-Y3 weak lensing using **Dark Emulator** (`entities/dark-emulator`, candidate), yielding $S_8 = 0.816^{+0.041}_{-0.039}$ consistent within $1\sigma$ with **Planck Collaboration / CMB** (`entities/planck`, candidate) 2018.[^sunayama-2024]
- [yin-2025](../sources/yin-2025.md) — Calibrates the **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 weak-lensing source redshift distributions ($\langle z \rangle = [0.414, 0.538, 0.846, 1.157]$) and compresses SOMPZ, eBOSS clustering-redshift, and image-simulation blending posteriors into $M = 7$ mode-projection components for cosmological likelihood analyses.[^yin-2025]

[^aguena-2023]: Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing. Aguena, M. 2023.
[^bocquet-2019]: Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope. Bocquet, S. 2019.
[^park-2023]: Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters. Park, Youngsoo. 2023.
[^sunayama-2024]: Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements. Sunayama, Tomomi. 2024.
[^yin-2025]: Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies. Yin, B. 2025.
