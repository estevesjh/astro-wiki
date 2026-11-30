---
type: Entity
title: "WaZP (Wavelet Z-Photometric)"
description: "A non-parametric (2+1)D wavelet-based optical galaxy cluster finder that uses photometric redshifts without assuming a cluster red sequence, applied across Dark Energy Survey observations."
tags: ["code", "cluster-finding", "optical-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:35:42Z }
sources:
  - id: "aguena-2021"
    resource: "../sources/aguena-2021.md"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "benoist-2025"
    resource: "../sources/benoist-2025.md"
    title: "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data"
    author: "human:benoist-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "costanzi-2026"
    resource: "../sources/costanzi-2026.md"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "vitorelli-2026"
    resource: "../sources/vitorelli-2026.md"
    title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
    author: "human:vitorelli-andre-z"
    last_modified: 2026-01-01T00:00:00Z
---

# WaZP (Wavelet Z-Photometric)

## Overview
**WaZP** is a non-parametric optical galaxy cluster finder that detects galaxy overdensities in $(2+1)\mathrm{D}$ space—Right Ascension, Declination, and photometric redshift—without assuming a cluster red sequence, luminosity function, or radial density profile.[^aguena-2021] Unlike red-sequence or parametric matched-filter finders such as the **redMaPPer cluster finder** (`entities/redmapper`, candidate), **WaZP** integrates galaxy photometric redshift probability distribution functions (PDFs) into overlapping redshift slices sized from empirical photo-$z$ scatter, pixelates weighted galaxy counts at $1/16\ \mathrm{Mpc}$ physical resolution, and applies Poisson-noise-aware B-spline wavelet filtering (`MR_FILTER` from MR/1) to isolate structures on $0.5\text{--}2\ \mathrm{Mpc}$ scales.[^aguena-2021]

Cluster candidates are extracted as wavelet peaks, merged across redshift slices, centered with an allowed shift of up to $\sim 100\ \mathrm{kpc}$ toward the brightest nearby galaxy, and assigned membership probabilities via a non-parametric local-to-background density ratio in distance, magnitude, and photo-$z$ space.[^aguena-2021] Richness ($N_{\mathrm{gals}}$ or $\lambda$) and cluster radius are jointly defined where the density reaches $200\times$ the mean background density down to $m^*(z_{\mathrm{cluster}}) + 1.5\ \mathrm{mag}$.[^aguena-2021] Applied to the **Dark Energy Survey (DES)** (`entities/des`, candidate), **WaZP** has produced major public cluster catalogs in **DES Year 1** (`entities/des-y1`, candidate) and **DES-Y6** (`entities/des-y6`, candidate).[^aguena-2021][^benoist-2025]

## Key Facts
- **Subtype:** code[^aguena-2021]
- **Domain:** Optical cluster finding and cluster cosmology[^aguena-2021][^benoist-2025]
- **Algorithmic Specifications:** $(2+1)\mathrm{D}$ B-spline wavelet density reconstruction (`MR_FILTER` from MR/1) at $1/16\ \mathrm{Mpc}$ pixel resolution targeting $0.5\text{--}2\ \mathrm{Mpc}$ cluster scales without red-sequence assumptions.[^aguena-2021]
- **DES Year 1 Catalog:** Applied to $49,927,783$ galaxies down to $m_i = 23\ \mathrm{mag}$ over $1,511.13\ \mathrm{deg}^2$, detecting $60,547$ clusters at $0.05 < z < 0.9$ with $N_{\mathrm{gals}} \ge 5$ (volume-complete richnesses up to $z = 0.60$).[^aguena-2021]
- **DES-Y6 Final Catalog:** Applied to a $z$-band magnitude-limited galaxy catalog ($z < 23.4$, mean density $15.84\text{ galaxies arcmin}^{-2}$) over $4,545\,\mathrm{deg}^2$ using **DNF** (`entities/dnf`, candidate) photo-$z$'s, yielding $417\mathrm{k}$ clusters with $\lambda \ge 5$ up to $z = 1.32$ and a depth-homogenized cosmological subset of $33\mathrm{k}$ rich ($\lambda > 25$) clusters.[^benoist-2025]
- **Redshift Precision (DES-Y6):** Over $25\mathrm{k}$ **WaZP** clusters have spectroscopic redshifts, showing a cluster redshift bias of $0.2\%$ and an average scatter of $1.4\%$; switching the reference band to $z$-band increases $z_{\max}$ by $\sim 0.14$ on average (up to $0.3$) relative to DES-Y1.[^benoist-2025]

## Relevance
**WaZP** provides a red-sequence-independent benchmark for optical cluster selection in wide-field imaging surveys, enabling direct cross-checks of completeness, fragmentation, and centering against red-sequence finders and Sunyaev-Zel'dovich Effect (SZE) catalogs.[^aguena-2021][^benoist-2025] In DES Y1A1, **WaZP** recovered all $293$ overlapping **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters and achieved $95\%$ mutual recovery with **redMaPPer cluster finder** (`entities/redmapper`, candidate) at high richness.[^aguena-2021] In DES-Y6, cross-matching against **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **ACT** (`entities/act`, candidate) SZE samples confirms optical counterparts for nearly all well-sampled SZE clusters and a two-component Rayleigh optical-SZE centering offset distribution consistent with the combined beams once multi-counterpart systems are excluded.[^benoist-2025]

Beyond catalog validation, public **DES-Y6** (`entities/des-y6`, candidate) **WaZP** clusters serve as a real-data testbed for weak-lensing scaling-relation inference when paired with **DES Year 3** (`entities/des-y3`, candidate) METACALIBRATION shear data.[^vitorelli-2026] More broadly, optical richness-selected cluster samples remain subject to line-of-sight projection effects and optical selection bias in weak-lensing mass calibration, motivating forward analytical modeling of projection-induced lensing profile boosts.[^costanzi-2026]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — primary imaging survey on which WaZP catalogs were constructed[^aguena-2021][^benoist-2025]
- **DES Year 1** (`entities/des-y1`, candidate) — Y1A1 $1,511.13\ \mathrm{deg}^2$ dataset yielding $60,547$ WaZP clusters[^aguena-2021]
- **DES-Y6** (`entities/des-y6`, candidate) — final $4,545\,\mathrm{deg}^2$ DES dataset yielding $417\mathrm{k}$ WaZP clusters[^benoist-2025]
- **DES Year 3** (`entities/des-y3`, candidate) — provides METACALIBRATION weak-lensing shears combined with DES-Y6 WaZP clusters[^vitorelli-2026]
- **DNF** (`entities/dnf`, candidate) — machine-learning photometric redshift algorithm used for the DES-Y6 WaZP run[^benoist-2025]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — red-sequence cluster finder cross-checked against WaZP ($95\%$ mutual recovery at high richness in DES-Y1)[^aguena-2021]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — SZE cluster catalog used to validate WaZP completeness and centering in DES-Y1 and DES-Y6[^aguena-2021][^benoist-2025]
- **ACT** (`entities/act`, candidate) — SZE cluster catalog cross-matched against DES-Y6 WaZP for completeness and centering tests[^benoist-2025]
- **Optical richness estimator (lambda)** (`concepts/cluster-richness`, candidate) — WaZP defines richness ($N_{\mathrm{gals}}$ or $\lambda$) non-parametrically at $200\times$ background density[^aguena-2021][^benoist-2025]
- **Cluster miscentering** (`concepts/miscentering`, candidate) — tested via WaZP optical-SZE centering offset distributions against SPT-SZ and ACT[^benoist-2025]
- **Mass-richness scaling relation** (`concepts/mass-richness-relation`, candidate) — constrained jointly with mass-concentration and magnitude gap on DES-Y6 WaZP + DES-Y3 lensing data[^vitorelli-2026]
- **Stacked cluster weak lensing excess surface mass density** (`concepts/weak-lensing-deltasigma`, candidate) — observable modeled per cluster and in stacks using DES-Y6 WaZP clusters[^vitorelli-2026]
- **Optical cluster selection bias** (`concepts/optical-selection-bias`, candidate) — systematic bias affecting richness-selected optical cluster weak-lensing profiles[^costanzi-2026]

## Source History
- [aguena-2021](../sources/aguena-2021.md) — first full algorithmic specification of WaZP and application to DES Y1A1 ($60,547$ clusters), including cross-checks against SPT-SZ and redMaPPer[^aguena-2021]
- [benoist-2025](../sources/benoist-2025.md) — final DES-Y6 WaZP catalog ($417\mathrm{k}$ clusters up to $z = 1.32$, $33\mathrm{k}$ cosmological subset) and completeness/centering comparison with SPT-SZ and ACT[^benoist-2025]
- [vitorelli-2026](../sources/vitorelli-2026.md) — joint individual-cluster vs. forward-modelled stacked weak-lensing fit of mass-richness, concentration, and magnitude-gap couplings on DES-Y6 WaZP + DES-Y3 shears[^vitorelli-2026]
- [costanzi-2026](../sources/costanzi-2026.md) — parameter-free forward analytical model of optical selection bias on weak-lensing profiles for richness-selected cluster samples[^costanzi-2026]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^benoist-2025]: The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data. Benoist, C. 2025.
[^costanzi-2026]: Forward analytical model for the optical selection bias on galaxy cluster lensing profiles. Costanzi, M. 2026.
[^vitorelli-2026]: Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test. Vitorelli, André Z. 2026.
