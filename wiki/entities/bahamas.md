---
type: Entity
title: "BAHAMAS"
description: "Cosmological hydrodynamical simulation suite referenced as a benchmark for galaxy cluster stellar-mass scaling relations and baryonic feedback studies."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "esteves-2025"
    resource: "../sources/esteves-2025.md"
    title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
    author: "human:esteves-j-h"
    last_modified: 2025-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# BAHAMAS

## Overview
BAHAMAS is a suite of cosmological hydrodynamical simulations used as a theoretical benchmark in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) studies.[^palmese-2020] Within the provided supporting sources, BAHAMAS appears alongside **MACSIS** (`entities/macsis`, candidate) as a simulation reference for predicting the total halo mass scatter conditioned on cluster stellar mass ($\sigma_{\ln M|\mu_\star}$), providing a comparison point for observational calibrations of the stellar-mass proxy $\mu_\star$ in **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters.[^palmese-2020]

More broadly, the supporting literature connects this cluster mass-proxy and hydrodynamical simulation context to next-generation simulation suites such as **FLAMINGO** (`entities/flamingo`, candidate), **Magneticum** (`entities/magneticum`, candidate), and **IllustrisTNG** (`entities/illustristng`, candidate), as well as observational constraints on baryonic feedback from weak lensing and Sunyaev–Zel'dovich measurements.[^bigwood-2024][^schaye-2023][^to-2024b]

## Key Facts
- **Subtype:** simulation[^palmese-2020]
- **Domain:** cluster cosmology and hydrodynamical simulations[^palmese-2020][^schaye-2023]
- **Key Specifications:** Referenced together with **MACSIS** (`entities/macsis`, candidate) for theoretical predictions of halo mass scatter at fixed cluster stellar mass $\mu_\star$[^palmese-2020]; specific box sizes, particle resolutions, and subgrid parameterizations are not detailed in the provided source excerpts.

## Relevance
In **DES Year 1** (`entities/des-y1`, candidate) cluster mass-calibration work, BAHAMAS/MACSIS simulation predictions serve as a consistency benchmark for the inferred halo mass scatter $\sigma_{\ln M|\mu_\star}$ measured from $129$ **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters ($\lambda > 5$, $0.1 < z < 0.7$) matched to **Chandra X-ray Observatory** (`entities/chandra`, candidate) and **XMM-Newton** (`entities/xmm-newton`, candidate) X-ray temperatures ($\sigma_{\ln M|\mu_\star} = 0.19^{+0.15}_{-0.09}$ for *Chandra* and $0.28^{+0.16}_{-0.11}$ for *XMM*).[^palmese-2020] This agreement helps establish $\mu_\star$ as a viable mass proxy alongside **Cluster Richness** (`concepts/cluster-richness`, candidate) $\lambda$, including for non-red-sequence cluster finders such as **Copacabana** (`entities/copacabana`, candidate), which subsequently measured $\mu_\star$ scatter ($0.19\ {\rm dex}$ for DES-like photo-$z$ uncertainties) on **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate).[^esteves-2025][^palmese-2020]

Across the wider set of associated papers, hydrodynamical simulations play a central role in modeling how active galactic nuclei (AGN) feedback suppresses the small-scale non-linear matter power spectrum and modifies cluster baryon fractions.[^bigwood-2024][^schaye-2023][^to-2024b] For example, **FLAMINGO** (`entities/flamingo`, candidate) calibrates feedback to the $z=0$ galaxy stellar mass function and $z \approx 0.1\text{--}0.3$ cluster gas fractions and finds up to $\approx 20\%$ suppression in the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) and matter power spectrum[^schaye-2023], while **DES Year 3** (`entities/des-y3`, candidate) cosmic shear + **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) kSZ analyses and **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 $3\times2\mathrm{pt}$ analyses confront theoretical baryonic feedback models against small-scale weak lensing observations.[^bigwood-2024][^des-2026a]

## Related
- **MACSIS** (`entities/macsis`, candidate) — companion simulation suite paired with BAHAMAS in comparing predicted halo mass scatter at fixed $\mu_\star$ against DES Y1 observations[^palmese-2020]
- **FLAMINGO** (`entities/flamingo`, candidate) — Virgo Consortium large-volume hydrodynamical simulation suite calibrated to galaxy stellar mass functions and cluster gas fractions[^schaye-2023]
- **Magneticum** (`entities/magneticum`, candidate) — hydrodynamical simulation used to validate dark matter + baryon **Halo Model** (`concepts/halo-model`, candidate) baryonic feedback constraints from tSZ-selected clusters[^to-2024b]
- **IllustrisTNG** (`entities/illustristng`, candidate) — hydrodynamical simulation used alongside Magneticum to validate $\langle M | Y_{500c} \rangle$ baryonic feedback recovery[^to-2024b]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — cosmological inference using cluster mass proxies calibrated against simulations and multiwavelength data[^palmese-2020]
- **Mass-Observable Scaling Relation** (`concepts/mass-richness-relation`, candidate) — scaling relations and intrinsic scatter linking observables such as $\mu_\star$ and $\lambda$ to halo mass[^esteves-2025][^palmese-2020]
- **S_8 Tension** (`concepts/s8-tension`, candidate) — weak-lensing and cluster cosmological parameter constraints sensitive to small-scale baryonic feedback modeling[^bigwood-2024][^des-2026a][^to-2024b]

## Source History
- [des-2026a](../sources/des-2026a.md) — presents **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 $3\times2\mathrm{pt}$ and four-probe cosmological constraints incorporating `HMCode2020` ($\Theta_{\rm AGN} = 7.7$) baryonic feedback modeling[^des-2026a]
- [esteves-2025](../sources/esteves-2025.md) — introduces the **Copacabana** (`entities/copacabana`, candidate) membership assignment method and validates the $\mu_\star$–$M_{200c}$ scaling relation on **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate)[^esteves-2025]
- [bigwood-2024](../sources/bigwood-2024.md) — combines **DES Year 3** (`entities/des-y3`, candidate) weak lensing with **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) / **BOSS CMASS** (`entities/boss-cmass`, candidate) kSZ data to constrain baryonic feedback relative to hydrodynamical simulation predictions[^bigwood-2024]
- [to-2024b](../sources/to-2024b.md) — demonstrates baryonic feedback constraints from weak-lensing-calibrated tSZ cluster masses validated on **Magneticum** (`entities/magneticum`, candidate) and **IllustrisTNG** (`entities/illustristng`, candidate)[^to-2024b]
- [schaye-2023](../sources/schaye-2023.md) — introduces the **FLAMINGO** (`entities/flamingo`, candidate) cosmological hydrodynamical simulation suite for large-scale structure and cluster surveys[^schaye-2023]
- [palmese-2020](../sources/palmese-2020.md) — compares the inferred $\sigma_{\ln M|\mu_\star}$ mass scatter of **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters against BAHAMAS/MACSIS simulation predictions[^palmese-2020]

[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^esteves-2025]: Copacabana: a probabilistic membership assignment method for galaxy clusters. Esteves, J. H. 2025.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. Palmese, A. 2020.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. Schaye, Joop. 2023.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
