---
type: Entity
title: "Metacalibration"
description: "Weak-lensing galaxy shape measurement and shear-calibration pipeline and catalog suite used across Dark Energy Survey (DES) and DECADE imaging for cosmic shear, joint CMB-lensing, and cluster mass calibration analyses."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:40Z }
sources:
  - id: "abbott-2023a"
    resource: "../sources/abbott-2023a.md"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
    author: "human:abbott-t-m-c"
    last_modified: 2023-01-01T00:00:00Z
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2025d"
    resource: "../sources/anbajagane-2025d.md"
    title: "The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "fu-2026"
    resource: "../sources/fu-2026.md"
    title: "Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order"
    author: "human:fu-shenming"
    last_modified: 2026-01-01T00:00:00Z
  - id: "pereira-2020"
    resource: "../sources/pereira-2020.md"
    title: "μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses"
    author: "human:pereira-m-e-s"
    last_modified: 2020-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
---

# Metacalibration

## Overview

`Metacalibration` (also styled `METACALIBRATION` or `MetaCalibration`) is the galaxy shape measurement and shear-calibration method and associated shear catalog suite used across **DES Year 1** (`entities/des-y1`, candidate), **DES Year 3** (`entities/des-y3`, candidate), and the Dark Energy Camera All Data Everywhere (**DECADE**, `entities/decade`, candidate) project.[^pereira-2020][^abbott-2023a][^anbajagane-2025d] Across these analyses, it provides calibrated source galaxy shapes and single-epoch photometric inputs that are paired with tomographic or Bayesian photometric redshift estimates—such as BPZ, Directional Neighborhood Fitting (DNF), and SOMPZ—and marginalized over residual multiplicative shear biases in cosmological and cluster weak-lensing likelihoods.[^pereira-2020][^abbott-2023a][^anbajagane-2025d][^fu-2026]

Within the **Dark Energy Survey (DES)** (`entities/des`, candidate) and DECam community imaging programs, `Metacalibration` catalogs serve as the primary weak-lensing source data for stacked cluster mass calibration, cluster triaxiality measurements, dark matter self-interaction tests, 5x2pt/6x2pt galaxy-CMB lensing cross-correlations, and wide-field cosmic shear cosmology.[^pereira-2020][^abbott-2023a][^adhikari-2025][^anbajagane-2025d][^fu-2026] In the DECADE project, running `Metacalibration` through the DES Y6 image processing pipeline on 107 million galaxies across $5{,}412\,\mathrm{deg}^2$ of inhomogeneous northern Galactic cap DECam imaging demonstrated robustness across 46 end-to-end catalog and survey-property split tests.[^anbajagane-2025d]

## Key Facts
- **Subtype:** code[^pereira-2020][^anbajagane-2025d]
- **Domain:** weak-lensing[^pereira-2020][^abbott-2023a][^anbajagane-2025d]
- **Key Specifications:**
  - **DES Y1 shape catalog:** Effective source density of $6.28\,\mathrm{arcmin}^{-2}$ in the $1{,}321\,\mathrm{deg}^2$ SPT region, paired with single-epoch `METACALIBRATION` and multi-epoch MOF BPZ photometric redshift catalogs.[^pereira-2020]
  - **DES Y3 shape catalog:** Four tomographic source galaxy redshift bins calibrated using `MetaCalibration` in the DES Y3 5x2pt/6x2pt baseline,[^abbott-2023a] and shape coverage over $\sim 4{,}100\,\mathrm{deg}^2$ within the $\sim 4{,}600\,\mathrm{deg}^2$ DES–ACT overlap (and $4{,}552\,\mathrm{deg}^2$ ACT DR5 overlap).[^adhikari-2025][^shin-2026]
  - **DECADE shape catalog:** $107$ million galaxies with `Metacalibration` shape measurements across $5{,}412\,\mathrm{deg}^2$ in the northern Galactic cap processed with the DES Y6 image processing pipeline, yielding $\approx 10{,}000\,\mathrm{deg}^2$ of combined weak-lensing area when joined with **DES Year 3** (`entities/des-y3`, candidate).[^anbajagane-2025d]

## Relevance

`Metacalibration` underpins both cluster-scale and cosmological-scale weak-lensing science across the papers in this wiki:
- **Cluster mass and scaling-relation calibration:** In **DES Year 1** (`entities/des-y1`, candidate), the `METACALIBRATION` shape catalog enables stacked weak-lensing calibration of the stellar-mass proxy $\mu_\star$ for 6,124 **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters, yielding $M_0 = (1.14 \pm 0.07) \times 10^{14}\,\mathrm{M}_\odot$, $F_{\mu_\star} = 0.76 \pm 0.06$, and $G_z = -1.14 \pm 0.37$.[^pereira-2020] In **DES Year 3** (`entities/des-y3`, candidate), DES Y3 weak-lensing shear data calibrate 443 **Atacama Cosmology Telescope (ACT) DR5** (`entities/act`, candidate) Sunyaev-Zel'dovich clusters across $\sim 4{,}100\,\mathrm{deg}^2$, constraining the hydrostatic mass bias $1 - b = 0.74^{+0.06}_{-0.05}$ and finding redshift evolution at $99.95\%$ significance.[^shin-2026]
- **Cluster structure and dark matter microphysics:** Cross-correlating `Metacalibration` shapes from **DES Year 3** (`entities/des-y3`, candidate) with 908 **Atacama Cosmology Telescope (ACT) DR5** (`entities/act`, candidate) clusters over $0.2\,h^{-1}\mathrm{Mpc} \le R \le 10\,h^{-1}\mathrm{Mpc}$ constrains elastic self-interacting dark matter to $\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ ($95\%$ CL) and tests dissipative dark-matter core-collapse models.[^adhikari-2025] Combining **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters with the `metacalibration` shear catalog and DNF photo-$z$s via **CLMM** (`entities/clmm`, candidate) yields the first ensemble projected cluster ellipticity measurement, $\epsilon = 0.307^{+0.013}_{-0.014}$ ($q = 0.530^{+0.016}_{-0.015}$), in preparation for **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^fu-2026]
- **Cosmic shear and joint-probe cosmology:** `Metacalibration`-calibrated source bins in **DES Year 3** (`entities/des-y3`, candidate) are combined with **MagLim** (`entities/maglim`, candidate) galaxy clustering and CMB lensing from **South Pole Telescope (SPT)** (`entities/spt-sz`, candidate) and **Planck Collaboration / CMB** (`entities/planck`, candidate) in 5x2pt/6x2pt analyses.[^abbott-2023a] In DECADE, `Metacalibration` delivers $S_8 = 0.791^{+0.027}_{-0.032}$ ($\Lambda$CDM) alone and $S_8 = 0.791 \pm 0.023$ when combined with DES Y3, showing that Stage-III weak-lensing methodology remains robust on inhomogeneous community imaging and could expand usable survey area by $\mathcal{O}(30\%)$ in upcoming experiments.[^anbajagane-2025d]

## Related
- **DES Year 1** (`entities/des-y1`, candidate) — early DES weak-lensing catalog release used for cluster mass calibration and **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) studies.[^pereira-2020][^salcedo-2024]
- **DES Year 3** (`entities/des-y3`, candidate) — wide-field DES weak-lensing shape catalog used in 5x2pt/6x2pt cosmology, ACT DR5 calibration, SIDM constraints, and cluster triaxiality measurements.[^abbott-2023a][^adhikari-2025][^fu-2026][^shin-2026]
- **DECADE** (`entities/decade`, candidate) — $5{,}412\,\mathrm{deg}^2$ northern Galactic cap DECam cosmic shear dataset measuring 107 million galaxy shapes with `Metacalibration`.[^anbajagane-2025d]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster catalog calibrated and studied using `Metacalibration` weak-lensing shear catalogs.[^pereira-2020][^salcedo-2024][^fu-2026]
- **Atacama Cosmology Telescope (ACT) DR5** (`entities/act`, candidate) — SZ-selected cluster catalog cross-correlated with DES Y3 `Metacalibration` shapes for hydrostatic mass bias and SIDM constraints.[^adhikari-2025][^shin-2026]
- **CLMM** (`entities/clmm`, candidate) — **LSST Dark Energy Science Collaboration (DESC)** (`entities/lsst-desc`, candidate) software used to model DES Y3 `metacalibration` shear profiles around clusters beyond leading order in ellipticity.[^fu-2026]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — primary cluster-lensing observable constructed from `Metacalibration` galaxy shapes.[^pereira-2020][^salcedo-2024][^adhikari-2025]
- **S_8 / sigma_8 cosmological tension** (`concepts/s8-tension`, candidate) — cosmological parameter plane probed by `Metacalibration` cosmic shear and joint 5x2pt/6x2pt analyses.[^abbott-2023a][^anbajagane-2025d]
- [Weak Lensing DeltaSigma Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — mass-calibration framework supported by DES weak-lensing shear catalogs.[^pereira-2020][^salcedo-2024]

## Source History
- [pereira-2020](../sources/pereira-2020.md) — Used the DES Y1 `METACALIBRATION` shape catalog ($6.28\,\mathrm{arcmin}^{-2}$) and single-epoch `METACALIBRATION` BPZ photo-$z$s to calibrate the $\mu_\star$ stellar-mass proxy for 6,124 DES Y1 redMaPPer clusters.[^pereira-2020]
- [abbott-2023a](../sources/abbott-2023a.md) — Used four `MetaCalibration`-calibrated DES Y3 source galaxy redshift bins in the joint DES Y3 + SPT + Planck 5x2pt/6x2pt cosmological analysis.[^abbott-2023a]
- [salcedo-2024](../sources/salcedo-2024.md) — Forward-modeled stacked weak-lensing $\Delta\Sigma(r_p)$ profiles and abundances of 6,504 DES Y1 redMaPPer clusters at fixed *Planck* cosmology, resolving the $5.6\sigma$ DES-Y1 cluster tension.[^salcedo-2024]
- [adhikari-2025](../sources/adhikari-2025.md) — Cross-correlated DES Y3 `Metacalibration` galaxy shapes with 908 ACT DR5 SZ clusters to place 95% CL bounds on elastic SIDM ($\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$) and test dissipative SIDM models.[^adhikari-2025]
- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Measured `Metacalibration` shapes for 107 million galaxies across $5{,}412\,\mathrm{deg}^2$ in DECADE via the DES Y6 pipeline, validating robustness across 46 split tests and combining with DES Y3 for $S_8 = 0.791 \pm 0.023$.[^anbajagane-2025d]
- [fu-2026](../sources/fu-2026.md) — Combined the DES Y3 `metacalibration` shear catalog with DNF photo-$z$s and redMaPPer clusters via CLMM to measure ensemble projected cluster ellipticity $\epsilon = 0.307^{+0.013}_{-0.014}$.[^fu-2026]
- [shin-2026](../sources/shin-2026.md) — Used the DES Y3 weak-lensing shape catalog ($\sim 4{,}100\,\mathrm{deg}^2$ shape footprint) to calibrate the hydrostatic mass bias ($1 - b = 0.74^{+0.06}_{-0.05}$) and redshift evolution of 443 ACT DR5 SZ clusters.[^shin-2026]

[^abbott-2023a]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints. Abbott, T. M. C. 2023.
[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. Adhikari, Susmita. 2025.
[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. Anbajagane, D. 2025.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. Fu, Shenming. 2026.
[^pereira-2020]: μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses. Pereira, M. E. S. 2020.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. Salcedo, Andrés N. 2024.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. Shin, T. 2026.
