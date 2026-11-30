---
type: Entity
title: "MagLim"
description: "Magnitude-limited foreground lens galaxy sample developed for Dark Energy Survey Year 3 and Year 6 (MagLim++) weak-lensing, clustering, and large-scale structure analyses."
tags: ["catalog", "large-scale-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:31Z }
sources:
  - id: "abbott-2023a"
    resource: "../sources/abbott-2023a.md"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
    author: "human:abbott-t-m-c"
    last_modified: 2023-01-01T00:00:00Z
  - id: "abbott-2023b"
    resource: "../sources/abbott-2023b.md"
    title: "Dark Energy Survey Year 3 results: Constraints on extensions to Λ CDM with weak lensing and galaxy clustering"
    author: "human:abbott-t-m-c"
    last_modified: 2023-01-01T00:00:00Z
  - id: "giannini-2026"
    resource: "../sources/giannini-2026.md"
    title: "Dark Energy Survey Year 6 results: Galaxy-galaxy lensing"
    author: "human:giannini-g"
    last_modified: 2026-01-01T00:00:00Z
  - id: "gouin-2026"
    resource: "../sources/gouin-2026.md"
    title: "Cluster connectivity in DES Y3 data: impact on galaxy properties"
    author: "human:gouin-c"
    last_modified: 2026-01-01T00:00:00Z
  - id: "pandey-2022b"
    resource: "../sources/pandey-2022b.md"
    title: "Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample"
    author: "human:pandey-s"
    last_modified: 2022-01-01T00:00:00Z
  - id: "sanchez-2022"
    resource: "../sources/sanchez-2022.md"
    title: "Dark Energy Survey Year 3 results: Exploiting small-scale information with lensing shear ratios"
    author: "human:sanchez-c"
    last_modified: 2022-01-01T00:00:00Z
  - id: "to-2025"
    resource: "../sources/to-2025.md"
    title: "Dark energy survey: Modeling strategy for multiprobe cluster cosmology and validation for the full six-year dataset"
    author: "human:to-chun-hao"
    last_modified: 2025-01-01T00:00:00Z
---

# MagLim

## Overview

`MagLim` is a magnitude-limited foreground lens galaxy catalog constructed within the [Dark Energy Survey (DES)](../entities/des.md) for cosmological and large-scale structure analyses.[^abbott-2023a][^gouin-2026] In [DES Year 3](../entities/des-y3.md), `MagLim` spans a $4132~\mathrm{deg}^2$ footprint with photometric redshift uncertainties of $\sigma_z \sim 0.016\text{--}0.035$ and serves as the fiducial lens sample for joint multi-probe clustering and lensing analyses.[^abbott-2023a][^gouin-2026]

For the final six-year [DES Year 6](../entities/des-y6.md) dataset, the catalog was updated to `MagLim++`, incorporating near-infrared (NIR) star-galaxy separation and self-organizing-map (SOM)-based contamination removal across an effective area of $4031~\mathrm{deg}^2$.[^giannini-2026] Synthetic `MagLim` lens samples are also constructed in end-to-end [Cardinal](../entities/cardinal.md) mock catalogs using [DNF](../entities/dnf.md) photometric redshifts to validate [DES Year 6](../entities/des-y6.md) multiprobe modeling pipelines.[^to-2025]

## Key Facts

- **Subtype:** catalog[^giannini-2026][^gouin-2026]
- **Domain:** large-scale-structure, weak-lensing[^abbott-2023b][^gouin-2026]
- **Key Specifications:**
  - **DES Y3 (`MagLim`) footprint & photo-$z$:** $4132~\mathrm{deg}^2$ footprint with photometric redshift uncertainties $\sigma_z \sim 0.016\text{--}0.035$ up to $z < 0.9$, using [DNF](../entities/dnf.md) redshifts ($z_{\rm DNF}$) with higher-precision [redMaGiC](../entities/redmagic.md) photo-$z$ replacements for $\sim 14\%$ of galaxies.[^gouin-2026]
  - **Tomographic binning:** Four fiducial lens redshift bins are used in [DES Year 3](../entities/des-y3.md) joint $5\times2$pt/$6\times2$pt analyses with [CMB Lensing](../concepts/cmb-lensing.md).[^abbott-2023a]
  - **DES Y6 (`MagLim++`) upgrades:** Effective area of $4031~\mathrm{deg}^2$ with NIR star-galaxy separation and SOM-based contamination removal.[^giannini-2026]

## Relevance

`MagLim` functions as a primary foreground lens galaxy sample across [DES Year 3](../entities/des-y3.md) and [DES Year 6](../entities/des-y6.md) cosmological probes, anchoring $3\times 2$pt analyses of $\Lambda$CDM extensions, small-scale [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) shear ratios for source [Photometric Redshifts](../concepts/photometric-redshifts.md) and [Intrinsic Alignments](../concepts/intrinsic-alignments.md) calibration, and $5\times2$pt/$6\times2$pt cross-correlations with [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Planck](../entities/planck.md) [CMB Lensing](../concepts/cmb-lensing.md).[^abbott-2023a][^abbott-2023b][^sanchez-2022] It also serves as a consistency benchmark alongside [redMaGiC](../entities/redmagic.md) in $2\times 2$pt galaxy-bias studies and as a high-precision GGL lens sample in `MagLim++`, where pairing with **Metadetection** (`entities/metadetection`, candidate) yields a total galaxy-galaxy lensing signal-to-noise ratio of 173.[^giannini-2026][^pandey-2022b] Beyond cosmological parameter inference, `MagLim` traces 2D cosmic web filaments extracted with **DisPerSE** (`entities/disperse`, candidate) to measure cluster connectivity and its correlation with member [Galaxy Quenching](../concepts/galaxy-quenching.md) and morphology.[^gouin-2026]

## Related

- [Dark Energy Survey (DES)](../entities/des.md) — Parent imaging survey and collaboration producing `MagLim` and `MagLim++`.[^giannini-2026][^gouin-2026]
- [DES Year 3](../entities/des-y3.md) — Survey release hosting the baseline `MagLim` lens catalog.[^abbott-2023a][^gouin-2026]
- [DES Year 6](../entities/des-y6.md) — Final six-year release hosting `MagLim++` and `CL+3x2pt` mock validation.[^giannini-2026][^to-2025]
- [redMaGiC](../entities/redmagic.md) — Complementary luminous red galaxy lens sample used for consistency comparisons and photo-$z$ replacements in $\sim 14\%$ of `MagLim` galaxies.[^gouin-2026][^pandey-2022b]
- [DNF](../entities/dnf.md) — Photometric redshift estimator used for `MagLim` galaxies in data and [Cardinal](../entities/cardinal.md) mocks.[^gouin-2026][^to-2025]
- [Cardinal](../entities/cardinal.md) — Mock catalog suite in which synthetic `MagLim` lens samples are generated for [DES Year 6](../entities/des-y6.md) validation.[^to-2025]
- [Metacalibration](../entities/metacalibration.md) — [DES Year 3](../entities/des-y3.md) weak-lensing source shape catalog paired with `MagLim` in $3\times 2$pt and $5\times2$pt/$6\times2$pt analyses.[^abbott-2023a][^abbott-2023b]
- **Metadetection** (`entities/metadetection`, candidate) — [DES Year 6](../entities/des-y6.md) source shape catalog paired with `MagLim++` for legacy galaxy-galaxy lensing.[^giannini-2026]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Key cosmological and shear-ratio probe measured around `MagLim` and `MagLim++` lenses.[^giannini-2026][^sanchez-2022]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Multiprobe `CL+3x2pt` framework incorporating `MagLim` galaxy clustering and lensing in [Cardinal](../entities/cardinal.md) validation.[^to-2025]

## Source History

- [giannini-2026](../sources/giannini-2026.md) — Combines [DES Year 6](../entities/des-y6.md) `MagLim++` lenses (with NIR star-galaxy separation and SOM contamination removal over $4031~\mathrm{deg}^2$) with **Metadetection** (`entities/metadetection`, candidate) sources to achieve a galaxy-galaxy lensing signal-to-noise ratio of 173.[^giannini-2026]
- [gouin-2026](../sources/gouin-2026.md) — Uses the [DES Year 3](../entities/des-y3.md) `MagLim` sample ($4132~\mathrm{deg}^2$, augmented with [redMaGiC](../entities/redmagic.md) photo-$z$ replacements for $\sim 14\%$ of galaxies) to extract 2D cosmic filaments across 15 tomographic slices up to $z < 0.9$.[^gouin-2026]
- [to-2025](../sources/to-2025.md) — Constructs synthetic `MagLim` lens samples with [DNF](../entities/dnf.md) in [Cardinal](../entities/cardinal.md) mocks to validate the [DES Year 6](../entities/des-y6.md) `CL+3x2pt` modeling pipeline.[^to-2025]
- [abbott-2023a](../sources/abbott-2023a.md) — Adopts the first four redshift bins of `MagLim` as the fiducial lens sample in the [DES Year 3](../entities/des-y3.md) + SPT + [Planck](../entities/planck.md) 5x2pt/6x2pt [CMB Lensing](../concepts/cmb-lensing.md) analysis.[^abbott-2023a]
- [abbott-2023b](../sources/abbott-2023b.md) — Uses `MagLim` as the lens catalog in the [DES Year 3](../entities/des-y3.md) $3\times 2$pt analysis constraining extensions to $\Lambda$CDM.[^abbott-2023b]
- [pandey-2022b](../sources/pandey-2022b.md) — Uses `MagLim` as an alternative [DES Year 3](../entities/des-y3.md) lens sample for consistency comparisons against the [redMaGiC](../entities/redmagic.md) $2\times 2$pt analysis.[^pandey-2022b]
- [sanchez-2022](../sources/sanchez-2022.md) — Uses `MagLim` alongside [redMaGiC](../entities/redmagic.md) in the [DES Year 3](../entities/des-y3.md) $3\times 2$pt and small-scale lensing shear-ratio likelihood analysis.[^sanchez-2022]

[^abbott-2023a]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints. human:abbott-t-m-c. 2023.
[^abbott-2023b]: Dark Energy Survey Year 3 results: Constraints on extensions to Λ CDM with weak lensing and galaxy clustering. human:abbott-t-m-c. 2023.
[^giannini-2026]: Dark Energy Survey Year 6 results: Galaxy-galaxy lensing. human:giannini-g. 2026.
[^gouin-2026]: Cluster connectivity in DES Y3 data: impact on galaxy properties. human:gouin-c. 2026.
[^pandey-2022b]: Dark Energy Survey year 3 results: Constraints on cosmological parameters and galaxy-bias models from galaxy clustering and galaxy-galaxy lensing using the redMaGiC sample. human:pandey-s. 2022.
[^sanchez-2022]: Dark Energy Survey Year 3 results: Exploiting small-scale information with lensing shear ratios. human:sanchez-c. 2022.
[^to-2025]: Dark energy survey: Modeling strategy for multiprobe cluster cosmology and validation for the full six-year dataset. human:to-chun-hao. 2025.
