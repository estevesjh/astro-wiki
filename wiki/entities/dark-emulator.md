---
type: Entity
title: "Dark Emulator"
description: "An N-body simulation-based halo emulator package that predicts nonlinear halo statistics, including the halo mass function and halo-matter correlations, for cluster and galaxy-halo cosmological analyses."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:21Z }
sources:
  - id: "miyatake-2019"
    resource: "../sources/miyatake-2019.md"
    title: "Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey"
    author: "human:miyatake-hironao"
    last_modified: 2019-01-01T00:00:00Z
  - id: "miyatake-2022"
    resource: "../sources/miyatake-2022.md"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake-hironao"
    last_modified: 2022-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "murata-2018"
    resource: "../sources/murata-2018.md"
    title: "Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters"
    author: "human:murata-ryoma"
    last_modified: 2018-01-01T00:00:00Z
  - id: "murata-2019"
    resource: "../sources/murata-2019.md"
    title: "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data"
    author: "human:murata-ryoma"
    last_modified: 2019-01-01T00:00:00Z
  - id: "park-2023"
    resource: "../sources/park-2023.md"
    title: "Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters"
    author: "human:park-youngsoo"
    last_modified: 2023-01-01T00:00:00Z
  - id: "salcedo-2025"
    resource: "../sources/salcedo-2025.md"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo-andres-n"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sunayama-2020"
    resource: "../sources/sunayama-2020.md"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama-tomomi"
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
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
---

# Dark Emulator

## Overview
**Dark Emulator** (`darkemu`) is an $N$-body simulation-trained software package that provides theoretical predictions of nonlinear halo statistics for forward-modeled **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) and galaxy-halo connection studies.[^murata-2019][^miyatake-2022][^sunayama-2024] Built from high-resolution cosmological $N$-body simulations, it predicts the **Halo mass function** (`concepts/halo-mass-function`, candidate), halo-matter cross-correlation, and nonlinear halo clustering across the 1-halo, transition, and 2-halo regimes without relying on analytical Navarro-Frenk-White (NFW) mass-concentration approximations.[^murata-2018][^murata-2019][^park-2023]

Across cluster abundance, **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate), projected clustering, and $2\times 2\mathrm{pt}$/$3\times 2\mathrm{pt}$ galaxy analyses, Dark Emulator supplies the statistically isotropic dark-matter halo baseline.[^sunayama-2020][^miyatake-2022][^miyatake-2023] Forward-modeling pipelines combine its predictions with a log-normal **Mass-richness scaling relation** (`concepts/mass-richness-relation`, candidate) or a halo occupation distribution (HOD) prescription, along with empirical systematics models such as **Cluster miscentering** (`concepts/miscentering`, candidate), photometric redshift scatter, and scale-dependent anisotropic boosts $\Pi(R)$ arising from **Line-of-sight projection effects** (`concepts/projection-effects`, candidate).[^miyatake-2022][^park-2023][^sunayama-2024]

## Key Facts
- **Subtype:** code[^miyatake-2022][^sunayama-2024]
- **Domain:** Cluster cosmology, galaxy-galaxy weak lensing, and nonlinear **Halo model** (`concepts/halo-model`, candidate) inference[^miyatake-2022][^park-2023][^sunayama-2024]
- **Key Specifications:**
  - **Software Identifier:** `Dark Emulator` (`darkemu`), trained on high-resolution $N$-body simulations.[^murata-2018][^miyatake-2022][^sunayama-2024]
  - **Predicted Quantities:** Halo mass function, halo-matter correlation (for $\Delta\Sigma$), and nonlinear halo auto-correlation / clustering statistics across the 1-halo, transition, and 2-halo regimes.[^murata-2018][^murata-2019][^park-2023]
  - **Modeling Extensions:** Paired with log-normal $P(\ln\lambda|M,z)$ or $P(\ln N|M,z)$ scaling relations for clusters, HOD prescriptions for galaxies, and empirical treatments of miscentering, photo-$z$ bias/dilution, and anisotropic boost factors $\Pi(R)$.[^murata-2018][^murata-2019][^miyatake-2023][^sunayama-2024]

## Relevance
Dark Emulator has served as a central theoretical engine for Subaru Hyper Suprime-Cam (**HSC-SSP** (`entities/hsc-ssp`, candidate)) and **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) cluster and galaxy lensing analyses, spanning mass calibration, $2\times 2\mathrm{pt}$/$3\times 2\mathrm{pt}$ cosmology, and optical cluster cosmology.[^murata-2019][^miyatake-2022][^miyatake-2023][^sunayama-2024] In **ACTPol** (`entities/actpol`, candidate) Sunyaev-Zel'dovich cluster weak-lensing mass calibration with HSC S16A data, it yielded $\langle M_{\rm WL} \rangle = 3.89^{+0.61}_{-0.57} \times 10^{14}\,\mathrm{M}_\odot$, differing by $10\%$ from a cosmological hydrodynamic baryonic simulation profile ($\langle M_{\rm WL} \rangle = 3.55^{+0.63}_{-0.48} \times 10^{14}\,\mathrm{M}_\odot$) and lying close to an analytic NFW profile ($4.02^{+0.65}_{-0.61} \times 10^{14}\,\mathrm{M}_\odot$).[^miyatake-2019]

In optical **redMaPPer cluster finder** (`entities/redmapper`, candidate) studies, Dark Emulator enabled a clear separation between isotropic halo physics and **Optical cluster selection bias** (`concepts/optical-selection-bias`, candidate).[^sunayama-2020][^park-2023] Comparing mock red-sequence cluster observables against Dark Emulator predictions evaluated with the exact underlying halo mass distribution $P(M)$ revealed that while 1-halo profiles ($R \lesssim 1$–$2\,h^{-1}\mathrm{Mpc}$) match isotropic expectations, line-of-sight filamentary projection causes large-scale (2-halo) boosts up to $\sim 1.2\times$ in $\Delta\Sigma(R)$ and $\sim 1.4\times$ in $w_{\rm p}(R)$.[^sunayama-2020] Incorporating an empirical anisotropic boost $\Pi(R)$ into a Dark Emulator forward model yielded $S_8 = 0.715_{-0.021}^{+0.024}$ with SDSS DR8 lensing and clustering, and subsequently $S_8 = 0.816^{+0.041}_{-0.039}$ when replacing SDSS shapes with deeper **HSC-Y3** (`entities/hsc-y3`, candidate) lensing, bringing optical cluster constraints within $1\sigma$ of **Planck Collaboration / CMB** (`entities/planck`, candidate) 2018 results.[^park-2023][^sunayama-2024]

Dark Emulator has also been applied to benchmark individual halo $\Delta\Sigma(r_{\rm p})$ profiles in **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) for multiwavelength **Dark Energy Survey (DES)** (`entities/des`, candidate) and **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) selection-bias forecasts, as well as to galaxy $2\times 2\mathrm{pt}$ and $3\times 2\mathrm{pt}$ constraints down to quasi-nonlinear scales ($R \simeq 2$–$3\,h^{-1}\mathrm{Mpc}$ to $30\,h^{-1}\mathrm{Mpc}$).[^miyatake-2022][^miyatake-2023][^zhou-2024] By contrast, alternative simulation-based forward-modeling approaches avoid analytical or empirical parameterizations of selection and projection biases altogether by populating suites such as **AbacusSummit simulations** (`entities/abacussummit`, candidate) with HOD galaxies and running a cosmology-dependent counts-in-cylinders cluster finder directly on the mocks.[^salcedo-2025]

## Related
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — primary low-redshift lens, clustering, and redMaPPer cluster dataset modeled with Dark Emulator[^murata-2018][^miyatake-2022][^sunayama-2024]
- **HSC-SSP** (`entities/hsc-ssp`, candidate) — deep imaging survey whose first-year (HSC-Y1 / S16A) and **HSC-Y3** (`entities/hsc-y3`, candidate) shear catalogs are modeled with Dark Emulator[^miyatake-2019][^murata-2019][^miyatake-2023][^sunayama-2024]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster catalog whose abundance, lensing, and clustering are forward-modeled using Dark Emulator[^murata-2018][^park-2023][^sunayama-2024]
- **CAMIRA** (`entities/camira`, candidate) — optical cluster finder calibrated on HSC S16A data using Dark Emulator[^murata-2019]
- **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) — simulation whose individual halo $\Delta\Sigma(r_{\rm p})$ profiles are compared against Dark Emulator mean profiles[^zhou-2024]
- **AbacusSummit simulations** (`entities/abacussummit`, candidate) — simulation suite used in an alternative forward-modeling approach for **DES Year 1** (`entities/des-y1`, candidate) clusters that models projection effects directly via counts-in-cylinders[^salcedo-2025]
- [Projection Effects Biases Weak-Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — anisotropic 2-halo lensing boost identified relative to Dark Emulator isotropic baselines[^sunayama-2020][^park-2023]
- [Weak-Lensing DeltaSigma Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — core inference application powered by Dark Emulator halo predictions[^murata-2018][^murata-2019]
- [Optical Selection Bias Biases Mass-Richness Relation](../relationships/optical-selection-bias-biases-mass-richness-relation.md) — selection systematic parameterized via $\Pi(R)$ or multiwavelength calibration alongside Dark Emulator models[^park-2023][^sunayama-2024][^zhou-2024]

## Source History
- [murata-2018](../sources/murata-2018.md) — Uses an $N$-body simulation-calibrated halo emulator to predict cluster abundances and stacked weak-lensing profiles across the 1-halo, transition, and 2-halo regimes for 8,312 SDSS DR8 redMaPPer clusters ($20 \le \lambda \le 100$, $0.10 \le z_\lambda \le 0.33$) under a fixed Planck cosmology.[^murata-2018]
- [miyatake-2019](../sources/miyatake-2019.md) — Applies an $N$-body simulation-based Dark Emulator profile alongside analytic NFW and hydrodynamic baryonic profiles to calibrate the weak-lensing mass of eight ACTPol SZ clusters in HSC S16A data, obtaining $\langle M_{\rm WL} \rangle = 3.89^{+0.61}_{-0.57} \times 10^{14}\,\mathrm{M}_\odot$.[^miyatake-2019]
- [murata-2019](../sources/murata-2019.md) — Uses Dark Emulator predictions of the halo mass function and halo-matter correlation to constrain $P(\ln N|M,z)$ for 1747 HSC-SSP S16A CAMIRA clusters ($0.1 \le z_{\rm cl} \le 1.0$) under *Planck15* and *WMAP9* cosmologies.[^murata-2019]
- [sunayama-2020](../sources/sunayama-2020.md) — Uses statistically isotropic Dark Emulator predictions evaluated with exact mock halo mass distributions $P(M)$ as the baseline to discover 2-halo projection boosts up to $\sim 1.2\times$ in $\Delta\Sigma(R)$ and $\sim 1.4\times$ in $w_{\rm p}(R)$.[^sunayama-2020]
- [miyatake-2022](../sources/miyatake-2022.md) — Couples Dark Emulator with an HOD prescription and roughly 20 nuisance parameters to model HSC-Y1 $\Delta\Sigma$ and SDSS-III/BOSS DR11 $w_{gg}$ down to $R \simeq 2$–$3\,h^{-1}\mathrm{Mpc}$ in a blinded $2\times 2\mathrm{pt}$ analysis, achieving $\sigma(S_8) \simeq 0.05$.[^miyatake-2022]
- [miyatake-2023](../sources/miyatake-2023.md) — Combines Dark Emulator with an HOD model in a blinded $3\times 2\mathrm{pt}$ joint analysis of HSC-Y3 cosmic shear, galaxy-galaxy lensing, and SDSS DR11 clustering, obtaining $S_8 = 0.763^{+0.040}_{-0.036}$ and self-calibrating residual photo-$z$ bias.[^miyatake-2023]
- [park-2023](../sources/park-2023.md) — Builds a 27-parameter forward model for joint cluster abundance, $\Delta\Sigma(R)$, and $w_{\mathrm{p}}(R)$ on Dark Emulator nonlinear halo statistics with an anisotropic boost $\Pi(R)$, validating on mocks and measuring $S_8 = 0.715_{-0.021}^{+0.024}$ on SDSS DR8 redMaPPer clusters.[^park-2023]
- [sunayama-2023](../sources/sunayama-2023.md) — Provides a cosmology-independent observational measurement of the projection-induced 2-halo boost ($\alpha \approx 20\%$, and $\alpha = 55 \pm 15\%$ for $30 \le \lambda \le 40$) using SDSS DR8 redMaPPer clusters and BOSS DR12 LOWZ galaxies via the $\pi_{\max}$ dependence of $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$.[^sunayama-2023]
- [sunayama-2024](../sources/sunayama-2024.md) — Uses Dark Emulator (`darkemu`) at $z_{\rm eff} = 0.251$ with $\Pi(R)$ to jointly fit SDSS redMaPPer abundance, $w_{\rm p}(R)$, and HSC-Y3 $\Delta\Sigma(R)$, yielding $S_8 = 0.816^{+0.041}_{-0.039}$ in agreement with Planck 2018 within $1\sigma$.[^sunayama-2024]
- [zhou-2024](../sources/zhou-2024.md) — Compares individual halo $\Delta\Sigma(r_{\rm p})$ profiles in the Cardinal simulation against Dark Emulator mean profiles while forecasting multiwavelength DES redMaPPer + SPT-SZ constraints on optical lensing selection bias to $5\%$ accuracy.[^zhou-2024]
- [salcedo-2025](../sources/salcedo-2025.md) — Presents an alternative simulation-based forward-modeling framework for DES-Y1 redMaPPer clusters down to $\lambda \ge 10$ using 53 AbacusSummit $N$-body simulations and counts-in-cylinders selection rather than analytical selection/projection parameterizations.[^salcedo-2025]

[^miyatake-2019]: Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey. Miyatake, Hironao. 2019.
[^miyatake-2022]: Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS. Miyatake, Hironao. 2022.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. Miyatake, Hironao. 2023.
[^murata-2018]: Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters. Murata, Ryoma. 2018.
[^murata-2019]: The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data. Murata, Ryoma. 2019.
[^park-2023]: Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters. Park, Youngsoo. 2023.
[^salcedo-2025]: Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling. Salcedo, Andrés N. 2025.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^sunayama-2023]: Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters. Sunayama, Tomomi. 2023.
[^sunayama-2024]: Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements. Sunayama, Tomomi. 2024.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. Zhou, Conghao. 2024.
