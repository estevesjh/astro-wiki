---
type: Entity
title: "Colossus"
description: "Python cosmology, large-scale structure, and halo-profile toolkit used for cosmological calculations, halo bias and mass function evaluations, and NFW or Diemer & Kravtsov (2014) density profile modeling across cluster studies."
tags: ["code", "cluster-cosmology", "halo-model", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:12Z }
sources:
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "chiu-2020"
    resource: "../sources/chiu-2020.md"
    title: "The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey"
    author: "human:chiu-i-non"
    last_modified: 2020-01-01T00:00:00Z
  - id: "chiu-2022"
    resource: "../sources/chiu-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey"
    author: "human:chiu-i-non"
    last_modified: 2022-01-01T00:00:00Z
  - id: "chiu-2023"
    resource: "../sources/chiu-2023.md"
    title: "Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey"
    author: "human:chiu-i-non"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2025b"
    resource: "../sources/euclid-2025b.md"
    title: "Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "murata-2019"
    resource: "../sources/murata-2019.md"
    title: "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data"
    author: "human:murata-ryoma"
    last_modified: 2019-01-01T00:00:00Z
---

# Colossus

## Overview
**Colossus** is a Python cosmology, structure-formation, and dark matter halo-profile toolkit used across galaxy cluster weak-lensing, abundance, and simulation analyses.[^adhikari-2025][^chiu-2022][^euclid-2025b] In observational cluster mass-calibration and cosmology pipelines, it provides cosmology-dependent quantities, **Halo mass function** (`concepts/halo-mass-function`, candidate) and structure calculations, and the Tinker et al. (2010) halo bias function.[^murata-2019][^chiu-2020][^chiu-2022][^chiu-2023]

In halo-structure and dark matter microphysics studies, **Colossus** is used to evaluate analytical halo density and lensing profiles.[^adhikari-2025][^euclid-2025b] Specifically, analyses employ it to compute projected surface mass density $\Sigma$ and excess surface mass density $\Delta\Sigma$ for Navarro–Frenk–White (NFW) profiles in hydrodynamic simulations, as well as Diemer & Kravtsov (2014) (DK14) cold dark matter (CDM) 3D density profiles for comparison against simulated self-interacting dark matter halos.[^adhikari-2025][^euclid-2025b]

## Key Facts
- **Subtype:** code
- **Domain:** Cluster cosmology, large-scale structure, and halo density profile modeling.[^adhikari-2025][^chiu-2023][^euclid-2025b]
- **Key Specifications:** Python package/toolkit providing cosmology-dependent calculations, halo bias (Tinker et al. 2010), halo mass function and structure calculations, NFW $\Sigma$ and $\Delta\Sigma$ profile evaluations, and Diemer & Kravtsov (2014) CDM density profiles.[^murata-2019][^chiu-2022][^chiu-2023][^adhikari-2025][^euclid-2025b]

## Relevance
**Colossus** serves as a common numerical building block in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) analyses spanning optical, X-ray, and Sunyaev–Zel'dovich cluster samples as well as cosmological simulations.[^murata-2019][^chiu-2023][^adhikari-2025][^euclid-2025b] In Subaru Hyper Suprime-Cam (**HSC**, `entities/hsc`, candidate) and **SRG/eROSITA** (`entities/erosita`, candidate) eFEDS studies, it supplies background cosmological, halo bias, and halo mass function ingredients for **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate), X-ray scaling-relation, and cluster-count likelihood pipelines.[^murata-2019][^chiu-2020][^chiu-2022][^chiu-2023]

Within halo-profile and weak-lensing systematics investigations, **Colossus** provides reference analytical profiles against which N-body and hydrodynamic simulations are benchmarked.[^adhikari-2025][^euclid-2025b] It is used to fit NFW $\Sigma$ and $\Delta\Sigma$ profiles when quantifying **Line-of-sight projection effects** (`concepts/projection-effects`, candidate) in **Magneticum** (`entities/magneticum`, candidate) for **Euclid** (`entities/euclid`, candidate), and to generate DK14 CDM profile baselines when testing elastic and dissipative **Self-Interacting Dark Matter (SIDM)** (`concepts/self-interacting-dark-matter`, candidate) models with **DES Year 3** (`entities/des-y3`, candidate) lensing around **Atacama Cosmology Telescope (ACT) DR5** (`entities/act`, candidate) clusters.[^adhikari-2025][^euclid-2025b]

## Related
- **Halo Model** (`concepts/halo-model`, candidate) — NFW and DK14 halo density profile representations evaluated with Colossus.[^adhikari-2025][^euclid-2025b]
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — cosmology-dependent mass function and structure calculations computed with Colossus in eFEDS cluster cosmology.[^chiu-2023]
- **Stacked Cluster Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate) — NFW $\Sigma$ and $\Delta\Sigma$ profiles computed with Colossus for projected lensing comparisons.[^euclid-2025b]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — cosmology-dependent and halo-bias calculations supporting cluster abundance and weak-lensing mass-calibration analyses.[^murata-2019][^chiu-2022][^chiu-2023]
- **Dark Emulator** (`entities/dark-emulator`, candidate) — complementary N-body emulator used alongside Colossus (which provides Tinker et al. 2010 halo bias) in HSC **CAMIRA** (`entities/camira`, candidate) modeling.[^murata-2019]
- **Gadget-2** (`entities/gadget-2`, candidate) — N-body SIDM simulation code whose halo density profiles are compared against Colossus DK14 CDM profiles.[^adhikari-2025]
- **Magneticum** (`entities/magneticum`, candidate) — hydrodynamic simulation suite whose projected cluster profiles are fitted with NFW $\Sigma$ and $\Delta\Sigma$ models computed via Colossus.[^euclid-2025b]

## Source History
- [adhikari-2025](../sources/adhikari-2025.md) — Used Colossus to generate Diemer & Kravtsov (2014) CDM 3D density profiles as the reference baseline for dSIDM and CDM halo profile comparisons (`figure3.png`).[^adhikari-2025]
- [euclid-2025b](../sources/euclid-2025b.md) — Used Colossus to compute $\Sigma$ and $\Delta\Sigma$ for NFW profiles in Magneticum `Box2b/hr` projection studies (`fit_colossus.pdf`).[^euclid-2025b]
- [chiu-2023](../sources/chiu-2023.md) — Used Colossus for cosmology-dependent halo mass function and structure calculations in the eFEDS cluster cosmology analysis.[^chiu-2023]
- [chiu-2022](../sources/chiu-2022.md) — Used Colossus to compute cosmology-dependent quantities in the HSC S19A weak-lensing mass calibration of eFEDS clusters and groups.[^chiu-2022]
- [chiu-2020](../sources/chiu-2020.md) — Used Colossus for cosmology-dependent calculations in the HSC s17A weak-lensing magnification calibration of CAMIRA clusters.[^chiu-2020]
- [murata-2019](../sources/murata-2019.md) — Used Colossus to compute the Tinker et al. (2010) halo bias function in the joint HSC S16A CAMIRA abundance and weak-lensing analysis.[^murata-2019]

[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. Adhikari, Susmita. 2025.
[^chiu-2020]: The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey. Chiu, I.-Non. 2020.
[^chiu-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey. Chiu, I.-Non. 2022.
[^chiu-2023]: Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey. Chiu, I.-Non. 2023.
[^euclid-2025b]: Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations. Euclid Collaboration. 2025.
[^murata-2019]: The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data. Murata, Ryoma. 2019.
