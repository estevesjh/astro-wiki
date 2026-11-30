---
type: Entity
title: "Cardinal Mock Galaxy Catalogs"
description: "Quarter-sky cosmological mock galaxy lightcone catalogs updated from Buzzard to reproduce small-scale clustering, galaxy colors, and redMaPPer cluster abundances for DES, DESI, and Rubin/LSST."
tags: ["simulation", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "abbott-2025"
    resource: "../sources/abbott-2025.md"
    title: "Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering"
    author: "human:abbott-t-m-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
---

# Cardinal Mock Galaxy Catalogs

## Overview
Cardinal is a suite of synthetic galaxy lightcone catalogs developed as an upgraded successor to the **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) to support wide-field imaging and spectroscopic surveys including the **Dark Energy Survey (DES)** (`entities/des`, candidate), **DESI** (`entities/desi`, candidate), and the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^to-2024a] Built on three nested cosmological simulation boxes spanning one-quarter of the sky out to $z = 2.35$ and depth $m_r = 27$, Cardinal was designed to remedy Buzzard v2.0's suppressed small-scale galaxy clustering ($< 1\,h^{-1}\mathrm{Mpc}$), which had produced a factor of $3\text{--}4$ underabundance of **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters at fixed richness relative to **DES Year 1** (`entities/des-y1`, candidate) observations.[^to-2024a]

To match observed clustering and cluster counts, Cardinal introduces an extended **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) framework with semi-analytically tracked orphan subhalos and luminosity/mass-dependent scatter constrained jointly by projected galaxy clustering ($w_{\rm gg}$) and group–galaxy cross-correlations ($w_{\rm cg}$) in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR7.[^to-2024a] It further adds an environmentally dependent color model, Poisson photometric flux noise, an empirical correction to small-scale weak-lensing shears below the ray-tracing resolution, and a **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) afterburner calibrated on **DES Year 3** (`entities/des-y3`, candidate) photometry, bringing mock **redMaGiC** (`entities/redmagic`, candidate) lens galaxies and **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster abundances into agreement with DES-Y3 data.[^to-2024a]

## Key Facts
- **Subtype:** simulation[^to-2024a]
- **Domain:** cluster-cosmology, mock-catalogs[^to-2024a]
- **Key Specifications:**
  - **Sky coverage and depth:** One-quarter of the sky out to redshift $z = 2.35$ to an apparent magnitude depth of $m_r = 27$.[^to-2024a]
  - **Lightcone boxes:** Constructed from three simulation volumes: `L1` ($z < 0.315$, $L_{\rm box} = 1.05\,h^{-1}\mathrm{Gpc}$), `L2` ($0.315 < z < 0.955$, $L_{\rm box} = 2.6\,h^{-1}\mathrm{Gpc}$), and `L3` ($0.955 < z < 2.35$, $L_{\rm box} = 4\,h^{-1}\mathrm{Gpc}$).[^to-2024a]
  - **Galaxy–halo connection:** Orphan-augmented **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) with luminosity/mass-dependent scatter, environmentally dependent color assignment (halo-size-normalized distance with nonlinear transform and low-mass central color parameter), and a **DES Year 3** (`entities/des-y3`, candidate) **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) color afterburner overriding `kcorrect` SED biases.[^to-2024a]
  - **Observational realism:** Incorporates Poisson flux noise, survey masks, and empirical corrections to small-scale weak-lensing shears below ray-tracing resolution.[^to-2024a][^cao-2025]
  - **Halo catalog pairing:** Matched against isolated Rockstar virial halos ($M_{\mathrm{h}} \equiv M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}M_\odot$) for cluster-halo association studies.[^cao-2025]

## Relevance
Cardinal serves as a primary synthetic testbed for calibrating and validating optical **cluster cosmology** (`concepts/cluster-cosmology`, candidate) systematics in **Dark Energy Survey (DES)** (`entities/des`, candidate) and upcoming Stage-IV analyses.[^to-2024a][^cao-2025] Because it reproduces both **redMaPPer cluster finder** (`entities/redmapper`, candidate) richness abundances and small-scale clustering, it enables realistic mock investigations of **line-of-sight projection effects** (`concepts/projection-effects`, candidate), **cluster miscentering** (`concepts/miscentering`, candidate), and **optical cluster selection bias** (`concepts/optical-selection-bias`, candidate) where Buzzard previously lacked sufficient cluster density.[^to-2024a][^cao-2025][^zhou-2024]

In a Cardinal lightcone mimicking DES-Y6 photometric noise and masks, membership-weighted matching to Rockstar halos demonstrates strong richness- and redshift-dependent projection contamination: at $z \in [0.2, 0.35)$, the top-ranked halo supplies a median $91.73^{+4.09}_{-9.70}\%$ of cluster richness for $\lambda > 60$ ($100\%$ clean clusters with $f_{\mathrm{h,top}} \geq 50\%$) versus $66.86^{+20.91}_{-29.25}\%$ for $\lambda \in [20, 30)$ ($73\%$ clean at $\lambda \approx 20$), whereas by $z \in [0.5, 0.65)$ the median main-halo fraction falls to $73.67^{+12.25}_{-26.57}\%$ for $\lambda > 60$ and $26.29^{+26.57}_{-11.32}\%$ for $\lambda \in [20, 30)$ ($\approx 20\%$ clean).[^cao-2025] Three halos typically account for $> 80\%$ of a cluster's richness, while unresolved host halos contribute $19\%$ of richness at $z = 0.3$ and $\approx 40\%$ for $z \geq 0.5$ and $\lambda < 60$.[^cao-2025] Individual halo **stacked cluster weak lensing excess surface mass density ($\Delta\Sigma$)** (`concepts/weak-lensing-deltasigma`, candidate) profiles in Cardinal are also compared against **Dark Emulator** (`entities/dark-emulator`, candidate) mean profiles to study weak-lensing selection bias, complementing multi-probe **DES Year 3** (`entities/des-y3`, candidate) cluster cosmology (`CL+GC`, `CL+3x2pt`) and Rubin/LSST baryonic-feedback forecasting efforts.[^zhou-2024][^abbott-2025][^to-2024b]

## Related
- **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) — predecessor mock catalogs whose small-scale clustering deficit and $3\text{--}4\times$ cluster count underabundance Cardinal resolves.[^to-2024a]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) and **DES Year 3** (`entities/des-y3`, candidate) — primary calibration surveys whose photometry and **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster abundances anchor Cardinal's CAM afterburner.[^to-2024a][^abbott-2025]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster finder evaluated on Cardinal to validate richness counts and quantify cluster–halo association.[^to-2024a][^cao-2025]
- **Dark Emulator** (`entities/dark-emulator`, candidate) — halo weak-lensing emulator whose mean $\Delta\Sigma(r_{\rm p})$ profiles are compared against Cardinal individual halo profiles.[^zhou-2024]
- **Line-of-sight projection effects** (`concepts/projection-effects`, candidate) — primary systematic quantified in Cardinal via membership-weighted halo matching and $P(\lambda \mid \lambda_{\mathrm{top}}; z)$ modeling ([Projection Effects Biases Cluster Richness](../relationships/projection-effects-biases-cluster-richness.md)).[^cao-2025]
- **Cluster miscentering** (`concepts/miscentering`, candidate) — systematic offset relative to true Rockstar halo centers quantified in Cardinal ([Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md)).[^cao-2025]
- **Optical cluster selection bias** (`concepts/optical-selection-bias`, candidate) — weak-lensing selection bias investigated using Cardinal $\Delta\Sigma(r_{\rm p})$ profiles ([Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md)).[^zhou-2024]

## Source History
- [to-2024a](../sources/to-2024a.md) — Introduces Cardinal, detailing its three lightcone boxes, orphan-augmented SHAM, environmentally dependent color assignment, Poisson flux noise, small-scale lensing shear correction, and DES-Y3 CAM calibration.[^to-2024a]
- [zhou-2024](../sources/zhou-2024.md) — Uses individual halo $\Delta\Sigma(r_{\rm p})$ profiles in Cardinal against **Dark Emulator** (`entities/dark-emulator`, candidate) mean profiles in a study of optical selection bias and projection effects.[^zhou-2024]
- [to-2024b](../sources/to-2024b.md) — Examines weak-lensing-calibrated tSZ cluster constraints on baryonic feedback for **DES Year 3** (`entities/des-y3`, candidate) and LSST-Y1 surveys.[^to-2024b]
- [abbott-2025](../sources/abbott-2025.md) — Presents the flagship **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster cosmology analysis ($16,491$ clusters over $4,143\,\mathrm{deg}^2$, $S_8 = 0.811^{+0.022}_{-0.020}$ for `CL+3x2pt`), providing the DES-Y3 observational regime targeted by Cardinal's calibration.[^abbott-2025][^to-2024a]
- [cao-2025](../sources/cao-2025.md) — Applies a DES-Y6-like Cardinal lightcone to measure **redMaPPer cluster finder** (`entities/redmapper`, candidate)–Rockstar halo membership association, multi-halo projection contamination, unresolved-halo richness contributions, halo completeness, and miscentering, releasing the `CHM` code.[^cao-2025]

[^abbott-2025]: Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering. Abbott, T. M. C. 2025.
[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Cao, Shulei. 2025.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. To, Chun-Hao. 2024.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. Zhou, Conghao. 2024.
