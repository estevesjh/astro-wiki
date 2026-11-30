---
type: Entity
title: "Rockstar"
description: "Dark matter halo finder used in cosmological N-body simulations to construct virial and spherical-overdensity halo catalogs for halo mass function calibration, halo bias studies, and optical cluster-halo matching."
tags: ["code", "n-body-simulations", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:34:24Z }
sources:
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "dietrich-2014"
    resource: "../sources/dietrich-2014.md"
    title: "Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses"
    author: "human:dietrich-jorg-p"
    last_modified: 2014-01-01T00:00:00Z
  - id: "euclid-2023"
    resource: "../sources/euclid-2023.md"
    title: "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2024c"
    resource: "../sources/euclid-2024c.md"
    title: "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "mcclintock-2019a"
    resource: "../sources/mcclintock-2019a.md"
    title: "The Aemulus Project. II. Emulating the Halo Mass Function"
    author: "human:mcclintock-thomas"
    last_modified: 2019-01-01T00:00:00Z
  - id: "salcedo-2020"
    resource: "../sources/salcedo-2020.md"
    title: "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations"
    author: "human:salcedo-andres-n"
    last_modified: 2020-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sunayama-2024"
    resource: "../sources/sunayama-2024.md"
    title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
    author: "human:sunayama-tomomi"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zhang-2023"
    resource: "../sources/zhang-2023.md"
    title: "Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses"
    author: "human:zhang-zhuowen"
    last_modified: 2023-01-01T00:00:00Z
---

# Rockstar

## Overview

Rockstar is a dark matter halo finder used across cosmological $N$-body simulations and synthetic galaxy lightcones to construct halo catalogs for theoretical calibration and observational systematic studies.[^salcedo-2020][^euclid-2023][^cao-2025] Within the cluster cosmology literature in this wiki, Rockstar is applied to extract both virial ($M_{\mathrm{vir}}$) and strict $M_{200b}$ spherical overdensity halo catalogs from simulation suites such as **Abacus** (`entities/abacus`, candidate), **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate), **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate), and **Euclid** (`entities/euclid`, candidate) calibration runs.[^salcedo-2020][^euclid-2023][^zhang-2023][^cao-2025]

Its halo catalogs serve two main roles: calibrating fundamental large-scale structure statistics—specifically the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) and halo linear bias—and providing ground-truth 3D halo centers, masses, and shapes for matching against optically selected galaxy clusters from the **redMaPPer cluster finder** (`entities/redmapper`, candidate).[^euclid-2023][^zhang-2023][^euclid-2024c][^cao-2025]

## Key Facts

- **Subtype:** code
- **Domain:** N-body simulations and cluster cosmology[^salcedo-2020][^euclid-2023]
- **Key Specifications:** Identifies isolated and host dark matter halos under virial ($M_{\mathrm{vir}}$) and strict $M_{200b}$ spherical overdensity mass definitions, applied down to mass thresholds such as $M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}M_\odot$ in Cardinal and $M_{200b} > 5 \times 10^{13}~h^{-1}M_\odot$ in Buzzard cluster-matching analyses.[^salcedo-2020][^zhang-2023][^cao-2025]

## Relevance

Rockstar is central to both theoretical model calibration and mock-based systematic validation in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate):

- **Halo Mass Function Calibration and Halo-Finder Systematics:** In the Euclid HMF calibration across nine $\Lambda$CDM cosmologies, Rockstar is one of four halo finders (alongside **AHF** (`entities/ahf`, candidate), **Subfind** (`entities/subfind`, candidate), and **VELOCIraptor** (`entities/velociraptor`, candidate)) used to calibrate the analytic HMF to better than $1\%$ precision for virial halos above $3 \times 10^{13}\,M_\odot$ (and above $4 \times 10^{13}\,M_\odot$ in massive-neutrino cosmologies with $\sum m_\nu \in [0.0, 0.6]\,\mathrm{eV}$).[^euclid-2023] Forecasted idealized Euclid cluster counts indicate that differences among halo-finder definitions can introduce cosmological parameter biases comparable to formal uncertainties once the **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) is calibrated to better than $3\%$.[^euclid-2023]
- **Halo Linear Bias Robustness:** Comparisons between Rockstar and **Subfind** (`entities/subfind`, candidate) halo catalogs show that although peak-background split (PBS) models generally underestimate simulation halo linear bias at higher redshifts, the impact of choosing between Rockstar and Subfind on PBS performance is almost negligible.[^euclid-2024c]
- **HOD Mock Forecasts:** In the `Abacus` $N$-body suite ($L = 1100.0\;h^{-1}\,\mathrm{Mpc}$, $1440^3$ particles), Rockstar $M_{200b}$ halos are populated with a 5-parameter Halo Occupation Distribution (HOD) model (extended with satellite profile and environmental assembly-bias parameters) to forecast joint constraints from **Stacked Cluster Weak Lensing (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) and cluster–galaxy cross-correlations.[^salcedo-2020]
- **Triaxiality and Orientation Bias:** Across 18 **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) realizations, $23,658$ of $24,243$ ($97\%$) initial **redMaPPer cluster finder** (`entities/redmapper`, candidate) candidates ($\lambda > 20$, $z < 0.90$) are uniquely matched to Rockstar halos ($M_{200b} > 5 \times 10^{13}~h^{-1}M_\odot$, with $63\%$ centered on the halo central galaxy), enabling shape measurements that quantify **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) from halo triaxiality ($1\text{--}5\%$ positive stacked weak-lensing mass bias).[^zhang-2023]
- **Cluster–Halo Membership Association and Projections:** In the **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate), matching redMaPPer cluster member galaxies against isolated Rockstar virial halos ($M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}M_\odot$) via summed membership probabilities ($\lambda_{\mathrm{h}} = \sum_i p_{\mathrm{mem},i}$) quantifies **Projection Effects** (`concepts/projection-effects`, candidate), halo completeness for $\lambda \geq 20$, and **Cluster Miscentering** (`concepts/miscentering`, candidate).[^cao-2025]

## Related

- **AHF** (`entities/ahf`, candidate) — Co-analyzed halo finder in the Euclid HMF calibration.[^euclid-2023]
- **Subfind** (`entities/subfind`, candidate) — Co-analyzed halo finder compared against Rockstar in Euclid HMF and halo linear bias calibrations.[^euclid-2023][^euclid-2024c]
- **VELOCIraptor** (`entities/velociraptor`, candidate) — Co-analyzed halo finder in the Euclid HMF calibration.[^euclid-2023]
- **Abacus** (`entities/abacus`, candidate) — $N$-body simulation suite whose $M_{200b}$ halos were identified with Rockstar for HOD lensing/clustering forecasts.[^salcedo-2020]
- **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) — Mock catalog suite providing Rockstar $M_{200b}$ halos for redMaPPer triaxiality and orientation-bias studies.[^zhang-2023]
- **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) — DES-Y6 mock lightcone providing isolated Rockstar virial halos for redMaPPer membership matching.[^cao-2025]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — Optical cluster finder whose detections and members are matched to Rockstar halos to study triaxiality, projections, completeness, and miscentering.[^zhang-2023][^cao-2025]
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — Calibrated across cosmologies using Rockstar and three other halo finders.[^euclid-2023]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Quantified via Rockstar halo matching and shape measurements in Buzzard.[^zhang-2023]
- **Projection Effects** (`concepts/projection-effects`, candidate) — Quantified via membership-weighted matching to Rockstar virial halos in Cardinal.[^cao-2025]
- **Cluster Miscentering** (`concepts/miscentering`, candidate) — Measured relative to true Rockstar halo centers in Buzzard and Cardinal.[^zhang-2023][^cao-2025]

## Source History

- [cao-2025](../sources/cao-2025.md) — Matched redMaPPer cluster member galaxies to isolated Rockstar virial halos ($M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}M_\odot$) in Cardinal to quantify projection effects, completeness, and miscentering.[^cao-2025]
- [euclid-2024c](../sources/euclid-2024c.md) — Compared Rockstar and Subfind halo catalogs for Euclid halo linear bias calibration, finding negligible impact of halo-finder choice on PBS performance.[^euclid-2024c]
- [euclid-2023](../sources/euclid-2023.md) — Used Rockstar alongside AHF, Subfind, and VELOCIraptor to calibrate the Euclid HMF and quantified cosmological biases from halo-finder definitions.[^euclid-2023]
- [zhang-2023](../sources/zhang-2023.md) — Matched $97\%$ of Buzzard redMaPPer candidates to Rockstar halos ($M_{200b} > 5 \times 10^{13}~h^{-1}M_\odot$) to model halo triaxiality and orientation selection bias.[^zhang-2023]
- [salcedo-2020](../sources/salcedo-2020.md) — Identified strict $M_{200b}$ halos in `Abacus` simulations with Rockstar for HOD-based weak lensing and cluster–galaxy cross-correlation forecasts.[^salcedo-2020]

[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Cao, Shulei. 2025.
[^euclid-2023]: Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies. Euclid Collaboration. 2023.
[^euclid-2024c]: Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies. Euclid Collaboration. 2024.
[^salcedo-2020]: Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations. Salcedo, Andrés N. 2020.
[^zhang-2023]: Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses. Zhang, Zhuowen. 2023.
