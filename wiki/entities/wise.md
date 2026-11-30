---
type: Entity
title: "Wide-field Infrared Survey Explorer (WISE)"
description: "Space-based near- and mid-infrared survey used with the Multi-Component Matched Filter (MCMF) algorithm to confirm high-redshift galaxy clusters and measure mid-infrared richness."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:36:06Z }
sources:
  - id: "adame-2025b"
    resource: "../sources/adame-2025b.md"
    title: "DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations"
    author: "human:adame-a-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "bocquet-2024a"
    resource: "../sources/bocquet-2024a.md"
    title: "SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets"
    author: "human:bocquet-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "bocquet-2024b"
    resource: "../sources/bocquet-2024b.md"
    title: "SPT clusters with DES and HST weak lensing. II. Cosmological constraints from the abundance of massive halos"
    author: "human:bocquet-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "rozo-2015a"
    resource: "../sources/rozo-2015a.md"
    title: "redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues"
    author: "human:rozo-e"
    last_modified: 2015-01-01T00:00:00Z
  - id: "vogt-2025"
    resource: "../sources/vogt-2025.md"
    title: "Constraints on <inline-formula><mml:math><mml:mrow><mml:mi>f</mml:mi><mml:mo>(</mml:mo><mml:mi>R</mml:mi><mml:mo>)</mml:mo></mml:mrow></mml:math></inline-formula> gravity from thermal-Sunyaev-Zel'dovich-effect-selected SPT galaxy clusters and weak lensing mass calibration from DES and HST"
    author: "human:vogt-s-m-l"
    last_modified: 2025-01-01T00:00:00Z
  - id: "vogt-2026"
    resource: "../sources/vogt-2026.md"
    title: "Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from <inline-formula><mml:math><mml:mi>P</mml:mi><mml:mi>l</mml:mi><mml:mi>a</mml:mi><mml:mi>n</mml:mi><mml:mi>c</mml:mi><mml:mi>k</mml:mi></mml:math></inline-formula> PR4 CMB anisotropies"
    author: "human:vogt-s-m-l"
    last_modified: 2026-01-01T00:00:00Z
---

# Wide-field Infrared Survey Explorer (WISE)

## Overview
The Wide-field Infrared Survey Explorer (WISE) provides near- and mid-infrared imaging data used for galaxy cluster confirmation and richness estimation at high redshift.[^bocquet-2024a][^vogt-2025] Within multiwavelength **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) analyses of millimeter-wave thermal Sunyaev-Zel'dovich effect (tSZE) cluster catalogs from **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **SPTpol** (`entities/sptpol`, candidate), WISE complements optical photometry from the **Dark Energy Survey (DES)** (`entities/des`, candidate) inside the Multi-Component Matched Filter (MCMF) pipeline.[^bocquet-2024a][^bocquet-2024b][^vogt-2025][^vogt-2026]

Specifically, across the $3567\,\mathrm{deg}^2$ overlap between the combined SPT footprint ($\sim 5200\,\mathrm{deg}^2$ total) and DES, MCMF uses optical data at lower redshifts and transitions to WISE mid-infrared confirmation and **Cluster Richness** (`concepts/cluster-richness`, candidate) measurements at $z > 1.1$, while targeted optical/IR follow-up (PISCO and *Spitzer*/IRAC) is used outside the DES footprint.[^bocquet-2024a][^bocquet-2024b] This optical-plus-infrared confirmation enables high-purity cluster catalogs extending up to $z = 1.78$.[^bocquet-2024a][^bocquet-2024b]

## Key Facts
- **Subtype:** survey[^vogt-2025]
- **Domain:** Infrared astronomy and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^bocquet-2024a][^vogt-2025]
- **Key Specifications:** Supplies near- and mid-infrared data used by MCMF for galaxy cluster confirmation and mid-infrared richness measurements at $z > 1.1$ over the $3567\,\mathrm{deg}^2$ SPT–DES overlap, supporting a combined SPT cluster sample spanning $0.25 < z < 1.78$ across $\sim 5200\,\mathrm{deg}^2$ ($5,270\,\mathrm{deg}^2$ across SPT-SZ, SPTpol ECS, and SPTpol 500d).[^bocquet-2024a][^bocquet-2024b][^vogt-2025][^vogt-2026]

## Relevance
WISE is critical for extending optical/infrared confirmation of SZ-selected galaxy clusters beyond the redshift reach of ground-based optical surveys alone, ensuring $>98\%$ purity for the $1005$-cluster SPT sample ($0.25 < z < 1.78$, median $z \approx 0.6$) when paired with DES and MCMF.[^bocquet-2024a][^bocquet-2024b] By enabling clean high-redshift cluster confirmation alongside **Multiwavelength Mass Calibration** (`concepts/multiwavelength-calibration`, candidate) from **DES Year 3** (`entities/des-y3`, candidate) and **Hubble Space Telescope (HST)** (`entities/hst`, candidate) weak lensing, WISE directly supports state-of-the-art cosmological and modified-gravity constraints:[^bocquet-2024b][^vogt-2025][^vogt-2026]
- **$\Lambda$CDM and **S_8 Tension** (`concepts/s8-tension`, candidate):** The WISE/DES-confirmed SPT cluster abundance + weak-lensing dataset constrains $\sigma_8(\Omega_{\rm m}/0.3)^{0.25} = 0.805 \pm 0.016$ and $S_8 = 0.795 \pm 0.029$ in flat $\Lambda$CDM, consistent with **Planck** (`entities/planck`, candidate) 2018 ($1.1\sigma$ in $S_8$).[^bocquet-2024b]
- **$f(R)$ gravity:** Combined with Planck 2018 primary CMB data, the DES- and WISE-confirmed SPT cluster sample yields $\log_{10}|f_{R0}| < -5.32$ ($95\%$ credible level) for Hu-Sawicki $f(R)$ gravity.[^vogt-2025]
- **nDGP braneworld gravity:** Combined with Planck PR4 primary CMB anisotropies under massive neutrinos ($\nu\Lambda$CDM background), the same 1,005-cluster sample constrains the nDGP parameter to $< 1.41$ at the $95\%$ credible level.[^vogt-2026]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — Provides overlapping $3567\,\mathrm{deg}^2$ optical imaging paired with WISE mid-infrared data at $z > 1.1$ in MCMF cluster confirmation.[^bocquet-2024a][^bocquet-2024b]
- **DES Year 3** (`entities/des-y3`, candidate) — Supplies weak-lensing shear profiles for empirical mass calibration of the DES/WISE-confirmed SPT cluster sample.[^bocquet-2024a][^vogt-2025][^vogt-2026]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — Contributes $2500\,\mathrm{deg}^2$ of tSZE-selected cluster candidates confirmed with DES and WISE data.[^bocquet-2024a][^vogt-2025]
- **SPTpol** (`entities/sptpol`, candidate) — Contributes the SPTpol ECS ($2800\,\mathrm{deg}^2$) and SPTpol 500d ($500\,\mathrm{deg}^2$) tSZE cluster surveys confirmed with DES and WISE.[^bocquet-2024a][^vogt-2026]
- **Hubble Space Telescope (HST)** (`entities/hst`, candidate) — Supplies weak-lensing mass calibration for 39 high-redshift clusters ($0.6 < z < 1.7$) in the DES/WISE-confirmed SPT sample.[^bocquet-2024a][^vogt-2025]
- **Planck** (`entities/planck`, candidate) — Primary CMB datasets (2018 and PR4) combined with the WISE-confirmed SPT cluster sample to tighten $\sum m_\nu$, $f(R)$, and nDGP constraints.[^bocquet-2024b][^vogt-2025][^vogt-2026]
- **Multi-Component Matched Filter (MCMF)** (`entities/mcmf`, candidate) — Cluster confirmation and richness-estimation algorithm that transitions from DES optical photometry to WISE mid-infrared data at $z > 1.1$.[^bocquet-2024a][^bocquet-2024b]
- **Cluster Richness** (`concepts/cluster-richness`, candidate) — Richness observable measured in the mid-infrared with WISE at $z > 1.1$ for SPT cluster confirmation.[^bocquet-2024b]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Primary cosmological application relying on high-purity WISE/DES-confirmed SZ cluster counts.[^bocquet-2024b][^vogt-2025][^vogt-2026]
- **Multiwavelength Mass Calibration** (`concepts/multiwavelength-calibration`, candidate) — Joint framework combining tSZE selection, DES/WISE optical-IR confirmation, and DES/HST weak lensing.[^bocquet-2024a][^bocquet-2024b]

## Source History
- [vogt-2026](../sources/vogt-2026.md) — Uses WISE near- and mid-infrared data with DES in MCMF to confirm the 1,005-cluster SPT sample ($0.25 < z < 1.78$) for nDGP modified-gravity constraints alongside Planck PR4.[^vogt-2026]
- [vogt-2025](../sources/vogt-2025.md) — Uses WISE and DES data with MCMF to confirm the 1,005 SPT tSZE-selected clusters used to derive $\log_{10}|f_{R0}| < -5.32$ ($95\%$ CL) in Hu-Sawicki $f(R)$ gravity.[^vogt-2025]
- [adame-2025b](../sources/adame-2025b.md) — Presents DESI DR1 BAO cosmological constraints across $> 6$ million extragalactic redshifts ($0.1 < z < 4.2$) over $\sim 7,500\;\mathrm{deg}^2$; WISE is not explicitly mentioned in the provided source excerpt.[^adame-2025b]
- [bocquet-2024b](../sources/bocquet-2024b.md) — Uses WISE mid-infrared richness at $z > 1.1$ within MCMF for the $3567\,\mathrm{deg}^2$ DES overlap of the 1,005 SPT cluster sample to constrain $\Lambda$CDM, $w$CDM, and $\sum m_\nu$.[^bocquet-2024b]
- [bocquet-2024a](../sources/bocquet-2024a.md) — Establishes the Bayesian population modeling framework in which MCMF transitions from DES optical confirmation to WISE mid-infrared confirmation at $z > 1.1$ across the $3567\,\mathrm{deg}^2$ SPT–DES overlap.[^bocquet-2024a]
- [rozo-2015a](../sources/rozo-2015a.md) — Compares the Planck 2013 SZ cluster catalog against **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters over $z \in [0.08, 0.6]$; WISE is not explicitly mentioned in the provided source excerpt.[^rozo-2015a]

[^adame-2025b]: DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations. Adame, A. G. 2025.
[^bocquet-2024a]: SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets. Bocquet, S. 2024.
[^bocquet-2024b]: SPT clusters with DES and HST weak lensing. II. Cosmological constraints from the abundance of massive halos. Bocquet, S. 2024.
[^rozo-2015a]: redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues. Rozo, E. 2015.
[^vogt-2025]: Constraints on <inline-formula><mml:math><mml:mrow><mml:mi>f</mml:mi><mml:mo>(</mml:mo><mml:mi>R</mml:mi><mml:mo>)</mml:mo></mml:mrow></mml:math></inline-formula> gravity from thermal-Sunyaev-Zel'dovich-effect-selected SPT galaxy clusters and weak lensing mass calibration from DES and HST. Vogt, S. M. L. 2025.
[^vogt-2026]: Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from <inline-formula><mml:math><mml:mi>P</mml:mi><mml:mi>l</mml:mi><mml:mi>a</mml:mi><mml:mi>n</mml:mi><mml:mi>c</mml:mi><mml:mi>k</mml:mi></mml:math></inline-formula> PR4 CMB anisotropies. Vogt, S. M. L. 2026.
