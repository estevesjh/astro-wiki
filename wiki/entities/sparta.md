---
type: Entity
title: "SPARTA"
description: "MPI-parallelized C framework that tracks dark matter particle and subhalo trajectories in cosmological N-body simulations to measure splashback boundaries, orbiting populations, and lost subhalo ghosts."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:11Z }
sources:
  - id: "aung-2021"
    resource: "../sources/aung-2021.md"
    title: "The phase-space structure of dark matter haloes"
    author: "human:aung-han"
    last_modified: 2021-01-01T00:00:00Z
  - id: "diemer-2017b"
    resource: "../sources/diemer-2017b.md"
    title: "The Splashback Radius of Halos from Particle Dynamics. II. Dependence on Mass, Accretion Rate, Redshift, and Cosmology"
    author: "human:diemer-benedikt"
    last_modified: 2017-01-01T00:00:00Z
  - id: "diemer-2017c"
    resource: "../sources/diemer-2017c.md"
    title: "The Splashback Radius of Halos from Particle Dynamics. I. The SPARTA Algorithm"
    author: "human:diemer-benedikt"
    last_modified: 2017-01-01T00:00:00Z
  - id: "diemer-2020a"
    resource: "../sources/diemer-2020a.md"
    title: "Universal at Last? The Splashback Mass Function of Dark Matter Halos"
    author: "human:diemer-benedikt"
    last_modified: 2020-01-01T00:00:00Z
  - id: "diemer-2020b"
    resource: "../sources/diemer-2020b.md"
    title: "The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations"
    author: "human:diemer-benedikt"
    last_modified: 2020-01-01T00:00:00Z
  - id: "diemer-2021"
    resource: "../sources/diemer-2021.md"
    title: "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary"
    author: "human:diemer-benedikt"
    last_modified: 2021-01-01T00:00:00Z
  - id: "diemer-2024"
    resource: "../sources/diemer-2024.md"
    title: "Haunted haloes: tracking the ghosts of subhaloes lost by halo finders"
    author: "human:diemer-benedikt"
    last_modified: 2024-01-01T00:00:00Z
  - id: "mansfield-2017"
    resource: "../sources/mansfield-2017.md"
    title: "Splashback Shells of Cold Dark Matter Halos"
    author: "human:mansfield-philip"
    last_modified: 2017-01-01T00:00:00Z
  - id: "shin-2023"
    resource: "../sources/shin-2023.md"
    title: "What sets the splashback radius of dark matter haloes: accretion history or other properties?"
    author: "human:shin-tae-hyeon"
    last_modified: 2023-01-01T00:00:00Z
  - id: "vladimir-2025"
    resource: "../sources/vladimir-2025.md"
    title: "Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning"
    author: "human:vladimir-ze-ev"
    last_modified: 2025-01-01T00:00:00Z
  - id: "xhakaj-2020"
    resource: "../sources/xhakaj-2020.md"
    title: "How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?"
    author: "human:xhakaj-enia"
    last_modified: 2020-01-01T00:00:00Z
---

# SPARTA

## Overview

**SPARTA** (Subhalo and PARticle Trajectory Analysis) is an MPI-parallelized C framework designed to track the trajectories of individual dark matter particles and subhalos across cosmological $N$-body simulations.[^diemer-2017c] Originally developed to identify the infall, pericenter, and first apocenter (splashback) of particle orbits in host halos in a time-forward manner using only four stored time bins in memory, SPARTA measures individual halo [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp}$) and enclosed splashback mass ($M_{\rm sp}$) definitions without relying solely on spherical overdensity (SO) boundaries.[^diemer-2017c]

Through its **MORIA** (`entities/moria`, candidate) extension, SPARTA combines dynamically measured splashback and SO properties with [Rockstar](../entities/rockstar.md) halo catalogs and **Consistent-Trees** (`entities/consistent-trees`, candidate) merger trees to produce unified halo catalogs, boundary-specific host–subhalo relations, and compressed 2D HDF5 merger trees.[^diemer-2020b] Its particle-tracking machinery has subsequently been expanded into a halo-finder-independent post-processing algorithm that continues tracking heavily stripped "ghost" subhalos dropped by phase-space halo finders.[^diemer-2024]

## Key Facts

- **Subtype:** code[^diemer-2017c]
- **Domain:** Cosmological $N$-body simulations and dark matter halo structure[^diemer-2017c]
- **Implementation & Memory Design:** MPI-parallelized C framework that tracks individual particle orbits in a time-forward manner using four stored time bins in memory.[^diemer-2017c]
- **Splashback Extraction Method:** Excludes particles bound to large subhalos with subhalo mass ratio $\mathrm{SMR} \geq 0.01$ (to avoid dynamical-friction bias) and smooths the particle apocenter distribution in time with a Gaussian filter to compute mean and percentile splashback radii such as $R_{\rm sp,mn}$, $R_{\rm sp,50\%}$, $R_{\rm sp,75\%}$, $R_{\rm sp,87\%}$, and $R_{\rm sp,90\%}$.[^diemer-2017c][^diemer-2020b]
- **Completeness & Convergence:** Recovers $R_{\rm sp}$ for $95\%$ of host halos with $\geq 1000$ particles within $R_{\rm 200m}$ (the remaining $\sim 5\%$ being recent backsplash halos) and achieves better than $5\%$ convergence in average splashback radii and masses for halos with $\geq 1000$ particles in simulations with $\gtrsim 100$ snapshots, converging up to roughly the 85th apocenter percentile.[^diemer-2017c]
- **Ghost Subhalo Tracking:** Computes subhalo positions, velocities, and tracer masses ($M_{\rm \Delta,tcr}$) directly from tracked particles without gravitational unbinding, continuing to follow dropped subhalos as "ghosts" until fewer than $10$ particles remain within $R_{\rm 200m}$ or the subhalo center overlaps the host center for a significant fraction of a dynamical time.[^diemer-2020b][^diemer-2024]

## Relevance

SPARTA serves as the primary dynamical benchmark across studies of physical halo boundaries, halo mass functions, and subhalo populations:

- **Physical Splashback Calibration & Fitting Functions:** Applied across 12 dissipationless $N$-body simulations spanning $WMAP$, $Planck$, and self-similar cosmologies from $M_{\rm 200m} > 1.7 \times 10^7\,h^{-1}M_\odot$ up to $z = 8$, SPARTA measurements yielded $\le 5\%$-accurate fitting functions for $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ implemented in [Colossus](../entities/colossus.md).[^diemer-2017b] Compared against the single-snapshot 3D shell finder **SHELLFISH** (`entities/shellfish`, candidate), SPARTA yields the closest agreement at the 87th percentile of particle apocenters ($R_{\rm sp}^{87\%}$).[^diemer-2017c][^mansfield-2017]
- **Connecting Steepest-Slope Profiles & Phase-Space Edges to Orbits:** In comparisons with steepest-slope density estimators and kinematic boundaries, the steepest slope of 3D matter density profiles shifts from $R^{75}_{\rm SPARTA}$ at high accretion rates ($\Gamma_{\rm dyn} > 2.5$) to $R^{87}_{\rm SPARTA}$ at low accretion rates ($\Gamma_{\rm dyn} < 2.5$), while DESI Y1-like subhalo profiles trace $R^{63}_{\rm SPARTA}$[^xhakaj-2020] and the kinematic halo edge radius satisfies $r_{\rm edge} \approx 1.6\,r_{\rm sp,87\%}$.[^aung-2021]
- **Universality of the Halo Mass Function & Accretion Physics:** Using **Erebos** (`entities/erebos`, candidate) catalogs generated by SPARTA and **MORIA** (`entities/moria`, candidate), splashback-based [Halo Mass Function](../concepts/halo-mass-function.md) definitions (such as $R_{\rm sp,90\%}$) are shown to be universal to better than $10\%$ at $z \lesssim 2$ in $\Lambda$CDM and $40\%$–$60\%$ across extreme self-similar power spectra,[^diemer-2020a] while $R_{\rm sp,75\%}/R_{\rm 200m}$ is governed primarily by mass accretion over the past crossing time ($t_{\rm dyn,200m}$).[^shin-2023]
- **Subhalo Abundance, Clustering & Machine-Learning Surrogates:** Adopting SPARTA's $R_{\rm sp}$ boundary increases low-mass subhalo fractions by $50\%$–$100\%$ relative to $R_{\rm vir}$ and reclassifies most flyby halos as subhalos.[^diemer-2021] Restoring ghost subhalos in seven [WMAP](../entities/wmap.md) $\Lambda$CDM **Erebos** (`entities/erebos`, candidate) boxes boosts the subhalo mass function by $\sim 40$–$50\%$ and small-scale halo clustering by up to a factor of two ($\approx 75\%$ when selecting by stellar mass), reducing reliance on ad-hoc orphan galaxy models.[^diemer-2024] SPARTA's trajectory-based orbiting vs. infalling particle labels also provide the ground-truth training set for the two-snapshot **ATHENA** (`entities/athena`, candidate) XGBoost classifier, which reproduces SPARTA classifications for $97\%$ of particles and stacked orbiting density profiles within $5\%$ out to $R_{\rm 200m}$.[^vladimir-2025]

## Related

- **MORIA** (`entities/moria`, candidate) — Extension to SPARTA that packages dynamical splashback, SO, tracer-mass, and ghost-subhalo properties into public catalogs and 2D HDF5 merger trees.[^diemer-2020b][^diemer-2024]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder whose catalogs (with **Consistent-Trees** (`entities/consistent-trees`, candidate)) are ingested by SPARTA/MORIA and augmented with ghost tracking.[^diemer-2020b][^diemer-2024]
- **Erebos** (`entities/erebos`, candidate) — Suite of 14 production $1024^3$-particle $N$-body simulations extensively processed with SPARTA and MORIA.[^diemer-2020a][^diemer-2020b][^diemer-2021][^shin-2023][^diemer-2024][^vladimir-2025]
- **SHELLFISH** (`entities/shellfish`, candidate) — Single-snapshot 3D splashback shell finder benchmarked against SPARTA's particle-apocenter percentiles ($R_{\rm sp}^{87\%}$).[^mansfield-2017][^diemer-2017c]
- [Colossus](../entities/colossus.md) — Public Python package implementing SPARTA-calibrated fitting functions for $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$.[^diemer-2017b]
- **ATHENA** (`entities/athena`, candidate) — Public two-snapshot XGBoost classifier trained on SPARTA orbiting vs. infalling particle labels.[^vladimir-2025]
- [Splashback Radius](../concepts/splashback-radius.md) — Primary physical halo boundary measured from SPARTA particle apocenters.[^diemer-2017c]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Universality testbed evaluated using SPARTA splashback masses $M_{\rm sp}$.[^diemer-2020a]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy–halo modeling framework affected by SPARTA boundary definitions and ghost subhalos.[^diemer-2020b][^diemer-2021][^diemer-2024]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Observable profile used to test steepest-slope $R_{\rm sp}$ recovery against SPARTA apocenters.[^xhakaj-2020]

## Source History

- [diemer-2017c](../sources/diemer-2017c.md) — Introduces the SPARTA MPI-parallelized C framework, particle-apocenter splashback algorithm, convergence tests, and comparison with SHELLFISH.
- [mansfield-2017](../sources/mansfield-2017.md) — Introduces the single-snapshot Shellfish splashback shell algorithm compared against SPARTA in Paper I.
- [diemer-2017b](../sources/diemer-2017b.md) — Uses SPARTA across 12 $N$-body simulations to calibrate $5\%$-accurate fitting functions for $R_{\rm sp}$ and $M_{\rm sp}$ implemented in Colossus.
- [diemer-2020b](../sources/diemer-2020b.md) — Introduces the MORIA extension to SPARTA, generating public Erebos halo catalogs, tracer masses, and 2D HDF5 merger trees.
- [diemer-2020a](../sources/diemer-2020a.md) — Applies SPARTA splashback masses across Erebos $\Lambda$CDM and self-similar runs to test halo mass function universality.
- [xhakaj-2020](../sources/xhakaj-2020.md) — Uses SPARTA particle apocenters in L500-Planck to calibrate steepest-slope $R_{\rm sp}$ measurements in 3D density, subhalo, and weak lensing profiles.
- [diemer-2021](../sources/diemer-2021.md) — Uses SPARTA and MORIA catalogs to quantify how splashback vs. spherical overdensity boundaries change subhalo and flyby fractions.
- [aung-2021](../sources/aung-2021.md) — Relates the phase-space kinematic halo edge radius $r_{\rm edge}$ in MDPL2 to SPARTA's $r_{\rm sp,87\%}$.
- [shin-2023](../sources/shin-2023.md) — Uses SPARTA and MORIA splashback catalogs in Erebos to establish mass accretion over one crossing time as the primary driver of $R_{\rm sp,75\%}/R_{\rm 200m}$.
- [diemer-2024](../sources/diemer-2024.md) — Implements halo-finder-independent ghost subhalo tracking in SPARTA and integrates ghosts into MORIA.
- [vladimir-2025](../sources/vladimir-2025.md) — Uses SPARTA orbiting vs. infalling particle labels in Erebos as ground truth to train the two-snapshot ATHENA XGBoost classifier.

[^aung-2021]: The phase-space structure of dark matter haloes. human:aung-han. 2021.
[^diemer-2017b]: The Splashback Radius of Halos from Particle Dynamics. II. Dependence on Mass, Accretion Rate, Redshift, and Cosmology. human:diemer-benedikt. 2017.
[^diemer-2017c]: The Splashback Radius of Halos from Particle Dynamics. I. The SPARTA Algorithm. human:diemer-benedikt. 2017.
[^diemer-2020a]: Universal at Last? The Splashback Mass Function of Dark Matter Halos. human:diemer-benedikt. 2020.
[^diemer-2020b]: The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations. human:diemer-benedikt. 2020.
[^diemer-2021]: Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary. human:diemer-benedikt. 2021.
[^diemer-2024]: Haunted haloes: tracking the ghosts of subhaloes lost by halo finders. human:diemer-benedikt. 2024.
[^mansfield-2017]: Splashback Shells of Cold Dark Matter Halos. human:mansfield-philip. 2017.
[^shin-2023]: What sets the splashback radius of dark matter haloes: accretion history or other properties?. human:shin-tae-hyeon. 2023.
[^vladimir-2025]: Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning. human:vladimir-ze-ev. 2025.
[^xhakaj-2020]: How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?. human:xhakaj-enia. 2020.
