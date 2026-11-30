---
type: Entity
title: "redMaGiC"
description: "A red-sequence-selected galaxy catalog used as a photometric lens and clustering tracer sample in wide-field cosmological surveys such as the Dark Energy Survey."
tags: ["catalog", "cosmology", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:34:10Z }
sources:
  - id: "abbott-2023a"
    resource: "../sources/abbott-2023a.md"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
    author: "human:abbott-t-m-c"
    last_modified: 2023-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
  - id: "to-2021a"
    resource: "../sources/to-2021a.md"
    title: "Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey"
    author: "human:to-chun-hao"
    last_modified: 2021-01-01T00:00:00Z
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
---

# redMaGiC

## Overview
**redMaGiC** is a red-sequence galaxy sample used as a lens and clustering tracer catalog in optical cosmological analyses, including **DES Year 3** (`entities/des-y3`, candidate) multi-probe studies and mock-catalog validations.[^abbott-2023a][^to-2024a][^zeng-2023] Unlike general cluster member selections in **redMaPPer cluster finder** (`entities/redmapper`, candidate) ($\chi_{\rm color}^2 < 20$) or central galaxy selections ($\chi_{\rm color}^2 < 100$), redMaGiC imposes a much stricter red-sequence color selection of $\chi_{\rm color}^2 \lesssim 2$.[^lee-2025]

In cosmological pipelines and simulations, redMaGiC samples serve both as lens galaxies for galaxy clustering and galaxy–galaxy/CMB lensing analyses and as galaxy tracers in cluster–galaxy cross-correlations.[^abbott-2023a][^to-2024a][^zeng-2023] In **DES Year 3** (`entities/des-y3`, candidate) 5x2pt and 6x2pt joint analyses with South Pole Telescope and **Planck Collaboration / CMB** (`entities/planck`, candidate) lensing, a five-bin redMaGiC sample was evaluated alongside **MagLim** (`entities/maglim`, candidate), though the five-bin redMaGiC sample was excluded from the fiducial baseline in favor of the first four **MagLim** (`entities/maglim`, candidate) redshift bins.[^abbott-2023a]

## Key Facts
- **Subtype:** catalog
- **Domain:** Cosmology, galaxy clustering, and optical cluster cross-correlations[^abbott-2023a][^zeng-2023]
- **Key Specifications:** Uses a stringent red-sequence color threshold of $\chi_{\rm color}^2 \lesssim 2$;[^lee-2025] configured into five redshift bins in **DES Year 3** (`entities/des-y3`, candidate) lens analyses;[^abbott-2023a] exhibits a large-scale ($r > 10\,h^{-1}\mathrm{Mpc}$) 3D linear galaxy bias of $b_g \approx 1.62\text{--}1.63$ in $z = 0.3$ **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) HOD mocks tailored to **Dark Energy Survey (DES)** (`entities/des`, candidate)-like surveys.[^zeng-2023]

## Relevance
Across the literature in this wiki, redMaGiC plays a central role in two areas: validating realistic red-sequence colors in cosmological simulations and self-calibrating optical cluster selection bias.[^to-2024a][^zeng-2023] In the **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate), an empirical **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) afterburner calibrated on **DES Year 3** (`entities/des-y3`, candidate) photometry overcomes `kcorrect` SED template color biases so that mock redMaGiC lens galaxies match **DES Year 3** (`entities/des-y3`, candidate) observations.[^to-2024a]

In cluster cosmology forecasts, combining projected galaxy auto-correlations ($w_{p,\mathrm{gg}}$) and cluster–galaxy cross-correlations ($w_{p,\mathrm{cg}}$) of mock redMaGiC-like galaxies with cluster weak lensing ($w_{p,\mathrm{cm}}$) on scales $10\text{--}100\,h^{-1}\mathrm{Mpc}$ self-calibrates **Optical cluster selection bias (b_sel / DeltaSigma boost)** (`concepts/optical-selection-bias`, candidate), recovering galaxy bias $b_g$ and cluster bias $b_c$ at the $10\%$ level and constraining $\Omega_m$ ($4.1\%$) and $\sigma_8$ ($12.4\%$) for a $5000\,\mathrm{deg}^2$ **Dark Energy Survey (DES)** (`entities/des`, candidate)-like survey ($0.2 < z < 0.35$).[^zeng-2023] Meanwhile, in **DES Year 3** (`entities/des-y3`, candidate) 5x2pt/6x2pt cosmology, the fiducial baseline adopted four **MagLim** (`entities/maglim`, candidate) lens bins rather than the five-bin redMaGiC sample.[^abbott-2023a]

## Related
- **DES Year 3** (`entities/des-y3`, candidate) — survey dataset for which a five-bin redMaGiC lens sample was constructed and against whose observations mock redMaGiC catalogs are calibrated.[^abbott-2023a][^to-2024a]
- **MagLim** (`entities/maglim`, candidate) — alternative **DES Year 3** (`entities/des-y3`, candidate) lens galaxy sample whose first four bins formed the fiducial 5x2pt/6x2pt baseline instead of the five-bin redMaGiC sample.[^abbott-2023a]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — companion red-sequence cluster finder using looser color cuts ($\chi_{\rm color}^2 < 20$ for members, $< 100$ for centrals) and cross-correlated with redMaGiC-like galaxies for selection-bias self-calibration.[^lee-2025][^zeng-2023]
- **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) — mock galaxy catalog that calibrates red-sequence colors via **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) to match **DES Year 3** (`entities/des-y3`, candidate) redMaGiC lens galaxies.[^to-2024a]
- **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) — N-body simulation suite used to build mock redMaGiC-like galaxy catalogs at $z = 0.3$ for cluster–galaxy–shear cross-correlation tests.[^zeng-2023]
- **Optical cluster selection bias (b_sel / DeltaSigma boost)** (`concepts/optical-selection-bias`, candidate) — large-scale cluster bias effect self-calibrated by combining redMaGiC-like $w_{p,\mathrm{gg}}$ and $w_{p,\mathrm{cg}}$ with cluster weak lensing $w_{p,\mathrm{cm}}$.[^zeng-2023]

## Source History
- [abbott-2023a](../sources/abbott-2023a.md) — notes that a five-bin redMaGiC lens sample is excluded from the fiducial **DES Year 3** (`entities/des-y3`, candidate) 5x2pt/6x2pt baseline in favor of four **MagLim** (`entities/maglim`, candidate) bins.[^abbott-2023a]
- [zeng-2023](../sources/zeng-2023.md) — constructs HOD-based mock redMaGiC-like galaxy catalogs on **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) at $z = 0.3$ ($b_g \approx 1.62\text{--}1.63$) to test large-scale self-calibration of cluster selection bias.[^zeng-2023]
- [to-2024a](../sources/to-2024a.md) — calibrates mock redMaGiC lens galaxies in **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) to match **DES Year 3** (`entities/des-y3`, candidate) observations using a CAM afterburner.[^to-2024a]
- [lee-2025](../sources/lee-2025.md) — contrasts the tight redMaGiC color selection cut ($\chi_{\rm color}^2 \lesssim 2$) with **redMaPPer cluster finder** (`entities/redmapper`, candidate) member ($\chi_{\rm color}^2 < 20$) and central ($\chi_{\rm color}^2 < 100$) color thresholds.[^lee-2025]

[^abbott-2023a]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints. Abbott, T. M. C. 2023.
[^lee-2025]: Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters. Lee, Andy. 2025.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. To, Chun-Hao. 2024.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. Zeng, Chenxiao. 2023.
