---
type: Entity
title: "SPT-3G"
description: "Third-generation South Pole Telescope cosmic microwave background survey providing millimeter-wave maps for CMB cluster lensing, primary CMB cosmology, and low-mass thermal Sunyaev-Zel'dovich galaxy cluster detection."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:35:09Z }
sources:
  - id: "ansarinejad-2024"
    resource: "../sources/ansarinejad-2024.md"
    title: "Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing"
    author: "human:ansarinejad-b"
    last_modified: 2024-01-01T00:00:00Z
  - id: "benoist-2025"
    resource: "../sources/benoist-2025.md"
    title: "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data"
    author: "human:benoist-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "bulbul-2019"
    resource: "../sources/bulbul-2019.md"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:esra-bulbul"
    last_modified: 2019-01-01T00:00:00Z
  - id: "de-haan-2016"
    resource: "../sources/de-haan-2016.md"
    title: "Cosmological Constraints from Galaxy Clusters in the 2500 Square-degree SPT-SZ Survey"
    author: "human:de-haan-t"
    last_modified: 2016-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026c"
    resource: "../sources/des-2026c.md"
    title: "Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "klein-2019"
    resource: "../sources/klein-2019.md"
    title: "A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region"
    author: "human:klein-m"
    last_modified: 2019-01-01T00:00:00Z
  - id: "raghunathan-2019b"
    resource: "../sources/raghunathan-2019b.md"
    title: "Detection of CMB-Cluster Lensing using Polarization Data from SPTpol"
    author: "human:raghunathan-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "schrabback-2018"
    resource: "../sources/schrabback-2018.md"
    title: "Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey"
    author: "human:schrabback-t"
    last_modified: 2018-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "vogt-2026"
    resource: "../sources/vogt-2026.md"
    title: "Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from <inline-formula><mml:math><mml:mi>P</mml:mi><mml:mi>l</mml:mi><mml:mi>a</mml:mi><mml:mi>n</mml:mi><mml:mi>c</mml:mi><mml:mi>k</mml:mi></mml:math></inline-formula> PR4 CMB anisotropies"
    author: "human:vogt-s-m-l"
    last_modified: 2026-01-01T00:00:00Z
---

# SPT-3G

## Overview

SPT-3G is the third-generation cosmic microwave background (CMB) survey on the South Pole Telescope, succeeding **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **SPTpol** (`entities/sptpol`, candidate).[^ansarinejad-2024][^raghunathan-2019b] Its Main survey covers $\sim 1500\,\mathrm{deg}^2$ in temperature and polarization across 95, 150, and 220 GHz, overlapping the $\sim 5000\,\mathrm{deg}^2$ footprint of the **Dark Energy Survey (DES)** (`entities/des`, candidate) over $\sim 1350\,\mathrm{deg}^2$ after masking point sources and survey boundaries.[^ansarinejad-2024]

Across cluster and observational cosmology, SPT-3G serves both as a primary CMB dataset (SPT-3G DR1) for joint dark energy constraints and as a deep millimeter-wave survey for CMB cluster lensing mass calibration and thermal Sunyaev-Zel'dovich (tSZ) cluster selection down to $M_{500c} > 1.13 \times 10^{14}\,M_\odot$.[^ansarinejad-2024][^des-2026c][^to-2024b] Building on **SPTpol** (`entities/sptpol`, candidate) polarization lensing demonstrations, SPT-3G also enables cleaner CMB-cluster lensing mass calibration in polarization—where tSZ and point-source foregrounds are largely unpolarized—and probes lower-mass group-scale halos below earlier SZE detection limits.[^raghunathan-2019b][^grandis-2021a]

## Key Facts
- **Subtype:** survey[^ansarinejad-2024]
- **Domain:** observational cosmology, CMB cluster lensing, and tSZ galaxy cluster surveys[^ansarinejad-2024][^des-2026c][^to-2024b]
- **Key Specifications:**
  - **Main Survey Footprint:** $\sim 1500\,\mathrm{deg}^2$, with $\sim 1350\,\mathrm{deg}^2$ overlapping **Dark Energy Survey (DES)** (`entities/des`, candidate) after point-source and boundary masking (first two years of observations taken in 2019–2020); a broader SPT-3G Main+Extended dataset is planned for combined temperature and polarization analyses.[^ansarinejad-2024]
  - **Frequency Coverage:** 95, 150, and 220 GHz maps, enabling minimum-variance combinations and Wiener-filtered tSZ-nulled internal linear combination (ILC) gradient maps.[^ansarinejad-2024]
  - **Cluster Mass Threshold:** tSZ-selected clusters reach $M_{500c} > 1.13 \times 10^{14}\,M_\odot$, representing $7\%$ of the total cosmic matter budget.[^to-2024b]
  - **CMB Cluster Lensing Precision:** Achieves $8.0\%$–$9.8\%$ total precision on stacked mean cluster mass $M_{200\mathrm{m}}$ using two-year temperature data, with forecasts of $5.7\%$ stacked mass precision from full SPT-3G Main+Extended temperature and polarization data.[^ansarinejad-2024]

## Relevance

SPT-3G plays a central role in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) and **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) by providing independent CMB-based mass estimates for optically selected clusters.[^ansarinejad-2024] Using 2019–2020 SPT-3G Main temperature maps stacked on **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters ($\lambda \ge 20$), CMB cluster lensing is detected at $12.4\sigma$ for the Flux-Limited sample (8865 clusters, $M_{200\mathrm{m}} = 1.66 \pm 0.13\text{ [stat.]} \pm 0.03\text{ [sys.]} \times 10^{14}\,\mathrm{M}_\odot$), $10.5\sigma$ for the Volume-Limited sample (5391 clusters, $M_{200\mathrm{m}} = 1.97 \pm 0.18\text{ [stat.]} \pm 0.05\text{ [sys.]} \times 10^{14}\,\mathrm{M}_\odot$), and $10.2\sigma$ for the baseline Volume&Redshift-Limited sample (4450 clusters at $0.2 < z < 0.65$, $M_{200\mathrm{m}} = 2.11 \pm 0.20\text{ [stat.]} \pm 0.05\text{ [sys.]} \times 10^{14}\,\mathrm{M}_\odot$).[^ansarinejad-2024] These measurements improve upon prior SPT CMB cluster lensing precision by a factor of $\sim 2$, yield $10$–$20\%$ mass constraints across richness and redshift sub-bins, and agree well with **Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate)-calibrated **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) results.[^ansarinejad-2024]

Beyond optical cluster mass calibration, SPT-3G bridges multiple cosmological probes and systematics tests:
- **Primary CMB & Dynamical Dark Energy:** Combining primary CMB data from **Planck Collaboration / CMB** (`entities/planck`, candidate) PR4, **ACT** (`entities/act`, candidate) DR6, and SPT-3G DR1 with All DES ($3\times2\mathrm{pt} + \mathrm{SN} + \mathrm{DES\ BAO}$) and DESI DR2 BAO doubles the Dark Energy Figure of Merit from $\mathrm{FoM} = 110$ to $\mathrm{FoM} = 222$, yielding $w_0 = -0.82 \pm 0.05$, $w_a = -0.63^{+0.21}_{-0.18}$, and a $3.0\sigma$ preference for dynamical dark energy.[^des-2026c]
- **Baryonic Feedback Constraints:** Weak-lensing-calibrated $\langle M | Y_{500c} \rangle$ scaling relations for SPT-3G tSZ-selected clusters ($M_{500c} > 1.13 \times 10^{14}\,M_\odot$) with $5\%$ mass-calibration uncertainty constrain baryonic modulation of matter clustering at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$, keeping systematic $S_8$ bias ($< 0.3\sigma$) and statistical $S_8$ error inflation ($< 0.08\sigma$) subdominant for **DES Year 3** (`entities/des-y3`, candidate) and LSST-Y1 cosmic shear.[^to-2024b]
- **Optical Contamination & Polarization Lensing:** Deeper SZE sensitivity in SPT-3G is expected to directly probe low-mass galaxy-group contaminants ($\sim 3\text{--}5 \times 10^{13}\,M_\odot$) identified in **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) catalogs, while SPT-3G polarization data will advance low-foreground polarization CMB-cluster lensing.[^grandis-2021a][^raghunathan-2019b]

## Related
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — predecessor $2500~\mathrm{deg}^2$ 95/150 GHz survey establishing tSZ cluster counts, X-ray scaling relations, high-$z$ HST weak-lensing calibration, and optical cluster cross-validation.[^de-haan-2016][^schrabback-2018][^bulbul-2019][^grandis-2021a][^benoist-2025]
- **SPTpol** (`entities/sptpol`, candidate) — second-generation SPT survey that achieved the first polarization detection of CMB-cluster lensing and combined with **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) for $5,270\,\mathrm{deg}^2$ cluster cosmology.[^raghunathan-2019b][^vogt-2026]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — optical imaging survey overlapping SPT-3G over $\sim 1350\,\mathrm{deg}^2$, providing **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) samples for SPT-3G CMB cluster lensing and multi-probe cosmology combinations.[^ansarinejad-2024][^des-2026c]
- **CMB-S4** (`entities/cmb-s4`, candidate) — next-generation CMB experiment paired with SPT-3G in polarization-based CMB-cluster lensing prospects.[^raghunathan-2019b]
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray survey expected alongside SPT-3G to probe low-mass group contaminants in optical cluster catalogs.[^grandis-2021a]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — primary scientific domain leveraging SPT-3G tSZ cluster selection and CMB lensing mass calibration.[^ansarinejad-2024][^to-2024b]
- **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) — cross-calibration linking optical **Cluster Richness** (`concepts/cluster-richness`, candidate), CMB cluster lensing, and tSZ $Y_{500c}$ scaling relations.[^ansarinejad-2024][^to-2024b]

## Source History
- [ansarinejad-2024](../sources/ansarinejad-2024.md) — uses 2019–2020 SPT-3G Main 95/150/220 GHz temperature maps over $\sim 1350\,\mathrm{deg}^2$ overlapping DES to measure mean masses of **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters at $10.2\sigma$–$12.4\sigma$ ($8.0\%$–$9.8\%$ precision) and forecasts a $5.7\%$ constraint from full Main+Extended data.[^ansarinejad-2024]
- [des-2026c](../sources/des-2026c.md) — incorporates SPT-3G DR1 primary CMB data with **Planck Collaboration / CMB** (`entities/planck`, candidate) PR4 and **ACT** (`entities/act`, candidate) DR6 alongside All DES and DESI DR2 BAO to reach $\mathrm{FoM} = 222$ and a $3.0\sigma$ preference for dynamical dark energy.[^des-2026c]
- [to-2024b](../sources/to-2024b.md) — specifies the SPT-3G tSZ cluster threshold $M_{500c} > 1.13 \times 10^{14}\,M_\odot$ and shows that $5\%$ weak-lensing mass calibration of $\langle M | Y_{500c} \rangle$ constrains baryonic modulation of matter clustering at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$.[^to-2024b]
- [grandis-2021a](../sources/grandis-2021a.md) — identifies SPT-3G as a future probe of the $\sim 3\text{--}5 \times 10^{13}\,M_\odot$ galaxy-group contaminants discovered by cross-matching **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) against **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate).[^grandis-2021a]
- [raghunathan-2019b](../sources/raghunathan-2019b.md) — highlights SPT-3G as a target next-generation experiment for foreground-clean polarization CMB-cluster lensing following the first polarization detection with **SPTpol** (`entities/sptpol`, candidate).[^raghunathan-2019b]
- [de-haan-2016](../sources/de-haan-2016.md) — establishes precursor $2500~\mathrm{deg}^2$ **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) cluster cosmology ($z > 0.25$, $\xi > 5$) calibrated with **Chandra X-ray Observatory** (`entities/chandra`, candidate) $Y_X$ and weak-lensing priors.[^de-haan-2016]
- [schrabback-2018](../sources/schrabback-2018.md) — provides high-redshift ($z_\mathrm{median} = 0.88$) **Hubble Space Telescope (HST)** (`entities/hst`, candidate) weak-lensing mass calibration for 13 predecessor **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters.[^schrabback-2018]
- [bulbul-2019](../sources/bulbul-2019.md) — constrains **XMM-Newton** (`entities/xmm-newton`, candidate) ICM X-ray scaling relations ($L_X$, $M_{\mathrm{ICM}}$, $T_X$, $Y_X$) for 59 predecessor **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters at $0.20 < z < 1.5$.[^bulbul-2019]
- [klein-2019](../sources/klein-2019.md) — applies the SPT-SZ-calibrated $L_X$–mass scaling relation from [bulbul-2019](../sources/bulbul-2019.md) within **MCMF** (`entities/mcmf`, candidate) to build the MARD-Y3 catalog in **DES Year 3** (`entities/des-y3`, candidate).[^klein-2019]
- [benoist-2025](../sources/benoist-2025.md) — validates the **DES-Y6** (`entities/des-y6`, candidate) **WaZP** (`entities/wazp`, candidate) optical cluster catalog against SZE cluster catalogs from **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **ACT** (`entities/act`, candidate).[^benoist-2025]
- [des-2026a](../sources/des-2026a.md) — compares **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 $3\times2\mathrm{pt}$ and four-probe cosmological constraints against primary CMB datasets including **Planck Collaboration / CMB** (`entities/planck`, candidate), **ACT** (`entities/act`, candidate), and SPT.[^des-2026a]
- [vogt-2026](../sources/vogt-2026.md) — constrains nDGP modified gravity using 1,005 tSZE-selected clusters across $5,270\,\mathrm{deg}^2$ of predecessor **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **SPTpol** (`entities/sptpol`, candidate) surveys with **DES Year 3** (`entities/des-y3`, candidate) and **Hubble Space Telescope (HST)** (`entities/hst`, candidate) weak-lensing mass calibration.[^vogt-2026]

[^ansarinejad-2024]: Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing. Ansarinejad, B. 2024.
[^benoist-2025]: The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data. Benoist, C. 2025.
[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. Esra Bulbul. 2019.
[^de-haan-2016]: Cosmological Constraints from Galaxy Clusters in the 2500 Square-degree SPT-SZ Survey. de Haan, T. 2016.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^des-2026c]: Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey. DES Collaboration. 2026.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. Grandis, S. 2021.
[^klein-2019]: A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region. Klein, M. 2019.
[^raghunathan-2019b]: Detection of CMB-Cluster Lensing using Polarization Data from SPTpol. Raghunathan, S. 2019.
[^schrabback-2018]: Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey. Schrabback, T. 2018.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
[^vogt-2026]: Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from Planck PR4 CMB anisotropies. Vogt, S. M. L. 2026.
