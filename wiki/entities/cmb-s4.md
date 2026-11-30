---
type: Entity
title: "CMB-S4"
description: "Next-generation cosmic microwave background (CMB) experiment enabling polarization-based CMB-cluster lensing mass calibration and multi-probe cross-correlations with Stage IV optical and near-infrared surveys."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:10Z }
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
- id: "ansarinejad-2024"
  resource: "../sources/ansarinejad-2024.md"
  title: "Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing"
  author: "human:ansarinejad-b"
  last_modified: 2024-01-01T00:00:00Z
- id: "bocquet-2024b"
  resource: "../sources/bocquet-2024b.md"
  title: "SPT clusters with DES and HST weak lensing. II. Cosmological constraints from the abundance of massive halos"
  author: "human:bocquet-s"
  last_modified: 2024-01-01T00:00:00Z
- id: "eifler-2021"
  resource: "../sources/eifler-2021.md"
  title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
  author: "human:eifler-tim"
  last_modified: 2021-01-01T00:00:00Z
- id: "mazoun-2025"
  resource: "../sources/mazoun-2025.md"
  title: "Interacting dark sector within ETHOS: Cosmological constraints from SPT cluster abundance with DES and HST weak lensing data"
  author: "human:mazoun-a"
  last_modified: 2025-01-01T00:00:00Z
- id: "pop-2022"
  resource: "../sources/pop-2022.md"
  title: "Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations"
  author: "human:ana-roxana-pop"
  last_modified: 2022-01-01T00:00:00Z
- id: "raghunathan-2019a"
  resource: "../sources/raghunathan-2019a.md"
  title: "Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data"
  author: "human:raghunathan-s"
  last_modified: 2019-01-01T00:00:00Z
- id: "raghunathan-2019b"
  resource: "../sources/raghunathan-2019b.md"
  title: "Detection of CMB-Cluster Lensing using Polarization Data from SPTpol"
  author: "human:raghunathan-s"
  last_modified: 2019-01-01T00:00:00Z
- id: "the-2018"
  resource: "../sources/the-2018.md"
  title: "The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document"
  author: "human:the-lsst-dark-energy-science-collaboration"
  last_modified: 2018-01-01T00:00:00Z
---

# CMB-S4

## Overview
**CMB-S4** (`entities/cmb-s4`, candidate) is a next-generation cosmic microwave background (CMB) experiment frequently referenced in cluster cosmology and multi-probe large-scale structure analyses as a successor to Stage III CMB surveys such as **SPTpol** (`entities/sptpol`, candidate), **SPT-3G** (`entities/spt-3g`, candidate), and **Planck Collaboration / CMB** (`entities/planck`, candidate)[^abbott-2023a][^raghunathan-2019b]. Within the supporting literature, it is highlighted in two primary scientific roles: (1) delivering low-foreground, polarization-based CMB-cluster lensing mass calibration for galaxy clusters[^raghunathan-2019b], and (2) enabling joint multi-probe cross-correlations with Stage IV optical and near-infrared surveys to test $\Lambda$CDM and investigate the **S_8 / sigma_8 cosmological tension** (`concepts/s8-tension`, candidate)[^abbott-2023a].

Because astrophysical foregrounds—such as thermal Sunyaev-Zel'dovich (tSZ) emission and point sources—are largely unpolarized, polarization-based CMB-cluster lensing provides a cleaner path to calibrating cluster masses than temperature-only estimators for experiments like **CMB-S4** (`entities/cmb-s4`, candidate) and **SPT-3G** (`entities/spt-3g`, candidate)[^raghunathan-2019b]. Simultaneously, cross-correlating CMB lensing maps from **CMB-S4** (`entities/cmb-s4`, candidate) and **Simons Observatory** (`entities/simons-observatory`, candidate) with galaxy clustering and weak-lensing measurements from **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), the **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate), and **Euclid** (`entities/euclid`, candidate) extends the 5x2pt and 6x2pt framework pioneered with **DES Year 3** (`entities/des-y3`, candidate), SPT, and Planck[^abbott-2023a].

## Key Facts
- **Subtype:** survey[^abbott-2023a][^raghunathan-2019b]
- **Domain:** Cosmic microwave background lensing, CMB-cluster lensing mass calibration, and multi-probe cosmology[^abbott-2023a][^raghunathan-2019b]
- **Key Specifications:** Next-generation (Stage IV) CMB experiment targeted for polarization-based CMB-cluster lensing mass calibration and joint cross-correlations with Stage IV optical/NIR surveys (specific instrumental parameters such as aperture, frequency coverage, and survey area are not specified in the provided source summaries)[^abbott-2023a][^raghunathan-2019b]

## Relevance
Across the studies in this wiki, **CMB-S4** (`entities/cmb-s4`, candidate) serves as a key next-generation benchmark motivating current methodology in CMB-cluster lensing, Sunyaev-Zel'dovich cluster cosmology, and multi-probe joint analyses:

- **Foreground-clean cluster mass calibration:** Temperature-based CMB-cluster lensing reconstructions require tSZ-nulled gradient maps or rotated-stack foreground subtraction to avoid tSZ contamination[^raghunathan-2019a][^ansarinejad-2024]. Demonstrating the first detection of CMB-cluster lensing in polarization with **SPTpol** (`entities/sptpol`, candidate) Stokes $Q$ and $U$ maps around **Dark Energy Survey (DES)** (`entities/des`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters established the methodological foundation for high-precision, foreground-clean mass calibration with **SPT-3G** (`entities/spt-3g`, candidate) and **CMB-S4** (`entities/cmb-s4`, candidate), with a pipeline systematic error budget assessed at $2\%$ ($0.22\sigma$ for a $10\times$ larger sample) and a $9\%$ mass shift if the two-halo convergence term $\kappa_{\mathrm{2h}}$ is neglected[^raghunathan-2019b].
- **Progression of CMB-cluster lensing precision:** Early **SPTpol** (`entities/sptpol`, candidate) $500\,\mathrm{deg}^2$ temperature calibration of **DES Year 3** (`entities/des-y3`, candidate) clusters was limited by statistics, with **Cluster Miscentering** (`concepts/miscentering`, candidate) contributing $\sim 3\%$ to the systematic budget[^raghunathan-2019a]. Subsequent two-year **SPT-3G** (`entities/spt-3g`, candidate) temperature measurements over $\sim 1350\,\mathrm{deg}^2$ achieved $10.2$–$12.4\sigma$ detections and $8.0\%$–$9.8\%$ mass precision (forecasted to reach $5.7\%$ with full **SPT-3G** (`entities/spt-3g`, candidate) temperature and polarization data), paving the way toward **CMB-S4** (`entities/cmb-s4`, candidate) sensitivity[^ansarinejad-2024].
- **Multi-probe Stage IV cross-correlations:** Joint 5x2pt/6x2pt analyses combining **DES Year 3** (`entities/des-y3`, candidate) galaxy clustering and weak lensing with SPT and **Planck Collaboration / CMB** (`entities/planck`, candidate) CMB lensing identify cross-correlations among **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate), **Euclid** (`entities/euclid`, candidate), **Simons Observatory** (`entities/simons-observatory`, candidate), and **CMB-S4** (`entities/cmb-s4`, candidate) as key probes for stress-testing $\Lambda$CDM and resolving potential $S_8$ tensions[^abbott-2023a]. Complementary Stage IV optical/NIR forecasts project a combined Year 10 **Dark Energy Task Force (DETF)** (`entities/detf`, candidate) Figure of Merit (FoM) of $505$ for **LSST Dark Energy Science Collaboration (DESC)** (`entities/lsst-desc`, candidate)[^the-2018] and $300.11$ for the Roman High Latitude Survey without external datasets[^eifler-2021].
- **SZ cluster abundance and baryonic/dark-sector physics:** Stage III SZ cluster surveys from SPT ($1{,}005$ clusters calibrated with **DES Year 3** (`entities/des-y3`, candidate) and **Hubble Space Telescope (HST)** (`entities/hst`, candidate) weak lensing) and **Atacama Cosmology Telescope (ACT)** (`entities/act`, candidate) DR5 ($908$ clusters with DES Y3 weak lensing) constrain $S_8^{\rm opt} = 0.805 \pm 0.016$, $\sum m_\nu < 0.18\,\mathrm{eV}$ (with *Planck*), interacting dark matter–dark radiation ($\xi_{\rm DR} < 10\%$ with *Planck*+BAO), and elastic dark matter self-interactions ($\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$)[^bocquet-2024b][^mazoun-2025][^adhikari-2025], while IllustrisTNG TNG300 simulations show AGN-feedback-driven breaks in SZ and X-ray scaling relations that must be modeled accurately for next-generation SZ cluster samples[^pop-2022].

## Related
- **SPT-3G** (`entities/spt-3g`, candidate) — Precursor South Pole Telescope Stage III survey advancing temperature and polarization CMB-cluster lensing toward **CMB-S4** (`entities/cmb-s4`, candidate) sensitivity[^raghunathan-2019b][^ansarinejad-2024]
- **SPTpol** (`entities/sptpol`, candidate) — Earlier SPT survey that achieved the first polarization detection of CMB-cluster lensing as a pathfinder for **CMB-S4** (`entities/cmb-s4`, candidate)[^raghunathan-2019b]
- **Simons Observatory** (`entities/simons-observatory`, candidate) — Contemporaneous next-generation CMB survey paired with **CMB-S4** (`entities/cmb-s4`, candidate) in Stage IV multi-probe cross-correlation forecasts[^abbott-2023a]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — Stage IV optical survey expected to cross-correlate with **CMB-S4** (`entities/cmb-s4`, candidate) to test $\Lambda$CDM and $S_8$[^abbott-2023a][^the-2018]
- **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate) — Stage IV near-infrared survey highlighted for future cross-correlations alongside **CMB-S4** (`entities/cmb-s4`, candidate)[^abbott-2023a][^eifler-2021]
- **Euclid** (`entities/euclid`, candidate) — Stage IV space optical/NIR survey highlighted for multi-probe cross-correlations with **CMB-S4** (`entities/cmb-s4`, candidate)[^abbott-2023a]
- **S_8 / sigma_8 cosmological tension** (`concepts/s8-tension`, candidate) — Key cosmological tension targeted by **CMB-S4** (`entities/cmb-s4`, candidate) cross-correlations with Stage IV weak-lensing surveys[^abbott-2023a]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — Cluster scaling relation calibrated via polarization and temperature CMB-cluster lensing[^raghunathan-2019a][^raghunathan-2019b][^ansarinejad-2024]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Cosmological framework reliant on unbiased SZ selection and CMB/weak-lensing mass calibration[^bocquet-2024b][^mazoun-2025]

## Source History
- [the-2018](../sources/the-2018.md) — Establishes Stage IV LSST DESC multi-probe dark energy forecasts (combined Y10 DETF FoM $= 505$) and calibratable systematics requirements[^the-2018].
- [raghunathan-2019a](../sources/raghunathan-2019a.md) — Calibrates DES Y3 **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster masses with a tSZ-free modified quadratic estimator on **SPTpol** (`entities/sptpol`, candidate) temperature data[^raghunathan-2019a].
- [raghunathan-2019b](../sources/raghunathan-2019b.md) — Reports the first detection of CMB-cluster lensing in polarization using **SPTpol** (`entities/sptpol`, candidate) Stokes $Q$ and $U$ maps and identifies polarization-based mass calibration as a cleaner path for **CMB-S4** (`entities/cmb-s4`, candidate) and **SPT-3G** (`entities/spt-3g`, candidate)[^raghunathan-2019b].
- [eifler-2021](../sources/eifler-2021.md) — Simulates joint multi-probe cosmological constraints for the **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate) High Latitude Survey (FoM $= 300.11$ without external datasets)[^eifler-2021].
- [pop-2022](../sources/pop-2022.md) — Quantifies AGN-feedback-driven breaks in SZ and X-ray scaling relations across $>30{,}000$ IllustrisTNG TNG300 haloes using a smoothly broken power law[^pop-2022].
- [abbott-2023a](../sources/abbott-2023a.md) — Performs a joint DES Y3 + SPT/Planck CMB lensing analysis and highlights cross-correlations among Rubin/LSST, Roman, Euclid, **Simons Observatory** (`entities/simons-observatory`, candidate), and **CMB-S4** (`entities/cmb-s4`, candidate) for resolving $S_8$ tensions[^abbott-2023a].
- [ansarinejad-2024](../sources/ansarinejad-2024.md) — Measures DES Y3 **redMaPPer cluster finder** (`entities/redmapper`, candidate) masses at $10.2$–$12.4\sigma$ using **SPT-3G** (`entities/spt-3g`, candidate) CMB cluster lensing and forecasts $5.7\%$ precision from full **SPT-3G** (`entities/spt-3g`, candidate) temperature and polarization data[^ansarinejad-2024].
- [bocquet-2024b](../sources/bocquet-2024b.md) — Derives $\Lambda$CDM, $w$CDM, and $\sum m_\nu$ constraints from $1{,}005$ SPT SZ-selected clusters calibrated with DES Y3 and HST weak lensing[^bocquet-2024b].
- [adhikari-2025](../sources/adhikari-2025.md) — Constrains elastic and dissipative dark matter self-interactions using DES Y3 weak lensing around $908$ ACT DR5 SZ-selected clusters[^adhikari-2025].
- [mazoun-2025](../sources/mazoun-2025.md) — Constrains ETHOS interacting dark matter–dark radiation models using the $1{,}005$ SPT cluster sample with DES Y3 and HST weak-lensing mass calibration[^mazoun-2025].

[^abbott-2023a]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints. Abbott, T. M. C. 2023.
[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. Adhikari, Susmita. 2025.
[^ansarinejad-2024]: Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing. Ansarinejad, B. 2024.
[^bocquet-2024b]: SPT clusters with DES and HST weak lensing. II. Cosmological constraints from the abundance of massive halos. Bocquet, S. 2024.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Eifler, Tim. 2021.
[^mazoun-2025]: Interacting dark sector within ETHOS: Cosmological constraints from SPT cluster abundance with DES and HST weak lensing data. Mazoun, A. 2025.
[^pop-2022]: Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations. Ana-Roxana Pop. 2022.
[^raghunathan-2019a]: Mass Calibration of Optically Selected DES Clusters Using a Measurement of CMB-cluster Lensing with SPTpol Data. Raghunathan, S. 2019.
[^raghunathan-2019b]: Detection of CMB-Cluster Lensing using Polarization Data from SPTpol. Raghunathan, S. 2019.
[^the-2018]: The LSST Dark Energy Science Collaboration (DESC) Science Requirements Document. The LSST Dark Energy Science Collaboration. 2018.
