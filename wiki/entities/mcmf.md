---
type: Entity
title: "Multi-Component Matched Filter (MCMF)"
description: "An automated optical and near-infrared matched-filter follow-up algorithm that confirms X-ray and Sunyaev-Zel'dovich galaxy cluster candidates, estimates redshifts and richnesses, and quantifies line-of-sight contamination probability."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:34Z }
sources:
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
  - id: "chiu-2023"
    resource: "../sources/chiu-2023.md"
    title: "Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey"
    author: "human:chiu-i-non"
    last_modified: 2023-01-01T00:00:00Z
  - id: "grandis-2019"
    resource: "../sources/grandis-2019.md"
    title: "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast"
    author: "human:grandis-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "grandis-2020"
    resource: "../sources/grandis-2020.md"
    title: "Validation of selection function, sample contamination and mass calibration in galaxy cluster samples"
    author: "human:grandis-s"
    last_modified: 2020-01-01T00:00:00Z
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "grandis-2025"
    resource: "../sources/grandis-2025.md"
    title: "Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections"
    author: "human:grandis-s"
    last_modified: 2025-01-01T00:00:00Z
  - id: "klein-2019"
    resource: "../sources/klein-2019.md"
    title: "A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region"
    author: "human:klein-m"
    last_modified: 2019-01-01T00:00:00Z
  - id: "mazoun-2025"
    resource: "../sources/mazoun-2025.md"
    title: "Interacting dark sector within ETHOS: Cosmological constraints from SPT cluster abundance with DES and HST weak lensing data"
    author: "human:mazoun-a"
    last_modified: 2025-01-01T00:00:00Z
  - id: "singh-2025"
    resource: "../sources/singh-2025.md"
    title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
    author: "human:singh-a"
    last_modified: 2025-01-01T00:00:00Z
  - id: "srinivasan-2026"
    resource: "../sources/srinivasan-2026.md"
    title: "Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters"
    author: "human:srinivasan-radhakrishnan"
    last_modified: 2026-01-01T00:00:00Z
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

# Multi-Component Matched Filter (MCMF)

## Overview

The Multi-Component Matched Filter (MCMF; also written as Multi-wavelength Matched Filter) is an automated optical and near-infrared follow-up algorithm designed to confirm intracluster-medium-selected galaxy cluster candidates from X-ray and thermal Sunyaev-Zel'dovich effect (tSZE) surveys, assign photometric redshifts and richnesses, and suppress false-positive detections.[^klein-2019][^grandis-2020][^bocquet-2024a] Given an X-ray or millimeter-wave candidate position and detection observable, MCMF estimates a redshift-dependent physical aperture $r_{500}(z)$ from an observable–mass scaling relation and measures a background-subtracted red-sequence galaxy richness $\lambda_{\rm MCMF}(z)$ along the line of sight using spatial and multi-band color-magnitude matched filters.[^klein-2019]

By comparing the richness distribution observed along candidate lines of sight $f_{\rm obs}(\lambda \mid z)$ against that measured along random lines of sight $f_{\rm rand}(\lambda \mid z)$, MCMF assigns each peak a contamination probability $f_{\rm cont}$, enabling well-controlled sample purity via redshift-dependent richness cuts $\lambda_{\rm min}(z)$ across wide-field imaging datasets such as the **Dark Energy Survey (DES)** (`entities/des`, candidate), **DES Year 3** (`entities/des-y3`, candidate), **DESI Legacy Imaging Survey** (`entities/desi-legacy-imaging-survey`, candidate), **Hyper Suprime-Cam (HSC)** (`entities/hsc`, candidate), and **WISE** (`entities/wise`, candidate).[^klein-2019][^chiu-2023][^bocquet-2024a]

## Key Facts

- **Subtype:** code[^klein-2019][^bocquet-2024a]
- **Domain:** Galaxy cluster confirmation, multiwavelength selection functions, and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^klein-2019][^grandis-2020][^bocquet-2024b]
- **Key Specifications:** In the **MARD-Y3** (`entities/mard-y3`, candidate) implementation on **2RXS** (`entities/2rxs`, candidate) and **DES Year 3** (`entities/des-y3`, candidate) $g, r, i, z$ Single-Object Fitting (`SOF`) photometry, MCMF converts $0.1\text{--}2.4\,\mathrm{keV}$ X-ray count rates ($5\arcmin$ aperture, `APEC` plasma model with $k_B T = 5.0\,\mathrm{keV}$ and $Z = 0.4\,Z_\odot$) to $M_{500}$ and $r_{500}$ via an $L_X$–mass scaling relation, applies a projected NFW radial filter ($R_s = R_{500}/6$, core cutoff $0.15\,\mathrm{Mpc}$) and a three-color ($g-r$, $r-i$, $i-z$) Gaussian color-magnitude filter calibrated on $\sim 2,500$ spectroscopic clusters, and outputs richness $\lambda_{\rm MCMF}(z)$ and contamination estimator $f_{\rm cont}$.[^klein-2019]

## Relevance

MCMF serves as the standard optical/near-infrared confirmation and purity-control backbone for major X-ray and tSZE cluster cosmology samples overlapping modern optical imaging surveys.[^klein-2019][^chiu-2023][^bocquet-2024a] In X-ray surveys where point-source AGN and spurious noise dominate raw candidate lists, MCMF reduces **2RXS** (`entities/2rxs`, candidate) contamination in **MARD-Y3** (`entities/mard-y3`, candidate) to $2.6\%$ at $f_{\rm cont} \le 0.05$ ($1,086$ clusters, $0.02 < z < 1.1$) or $9.6\%$ at $f_{\rm cont} \le 0.20$ ($2,171$ clusters), and reduces **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) **eFEDS** (`entities/efeds`, candidate) point-source/AGN contamination from $\approx 20\%$ ($542$ raw candidates) to $\approx 6\%$ at $f_{\rm cont} < 0.3$ ($477$ systems, yielding $455$ cosmological clusters at $0.1 < z_{\rm cl} < 1.2$).[^klein-2019][^chiu-2023] Because strict $f_{\rm cont}$ cuts introduce a redshift-dependent optical completeness threshold $\lambda_{\rm min}(z)$, joint X-ray–optical selection modeling is required and has been validated against **SPT-SZ** (`entities/spt-sz`, candidate) cross-calibration and multi-observable number counts.[^grandis-2020]

In millimeter-wave tSZE surveys, MCMF provides the primary confirmation and richness catalog for the combined **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **SPTpol** (`entities/sptpol`, candidate) cosmology sample across $3,567\,\mathrm{deg}^2$ of **DES** (`entities/des`, candidate) overlap (transitioning to **WISE** (`entities/wise`, candidate) mid-IR richness at $z > 1.1$), achieving $>98\%$ catalog purity across $1,005$ clusters at $0.25 < z < 1.78$ (with $<2\%$ contamination across the $698$-cluster $0.25 < z < 0.94$ **DES Year 3** (`entities/des-y3`, candidate) weak-lensing overlap).[^bocquet-2024a][^bocquet-2024b][^singh-2025] This MCMF-confirmed SPT sample—calibrated with **DES Year 3** (`entities/des-y3`, candidate) and **Hubble Space Telescope (HST)** (`entities/hst`, candidate) weak lensing—anchors $\Lambda$CDM, $w$CDM, and neutrino-mass constraints, self-similar matter profile calibration, ETHOS interacting dark matter–dark radiation limits, Hu–Sawicki $f(R)$ gravity bounds, and normal-branch DGP gravity constraints, while also enabling cross-validation of **redMaPPer cluster finder** (`entities/redmapper`, candidate) contamination in **DES Year 1** (`entities/des-y1`, candidate) with $< 2.5\%$ MCMF optical incompleteness at $\hat{\lambda} > 40$ ($f_{\rm cont} < 0.1$).[^grandis-2021a][^bocquet-2024b][^mazoun-2025][^singh-2025][^vogt-2025][^vogt-2026]

## Related

- **DES Year 3** (`entities/des-y3`, candidate) — Primary $g,r,i,z$ optical imaging footprint for MCMF confirmation of **2RXS** (`entities/2rxs`, candidate) and SPT clusters[^klein-2019][^bocquet-2024a]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — Millimeter-wave tSZE cluster survey confirmed with MCMF over the DES footprint and used to cross-calibrate MARD-Y3[^grandis-2020][^grandis-2021a][^bocquet-2024a]
- **SPTpol** (`entities/sptpol`, candidate) — SPTpol ECS and SPTpol 500d tSZE cluster surveys confirmed with MCMF in the 1,005-cluster cosmology sample[^bocquet-2024a][^bocquet-2024b]
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray survey whose eFEDS cluster catalog uses MCMF confirmation with DESI Legacy Imaging Survey and HSC photometry[^chiu-2023]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — Optical cluster finder whose **DES Year 1** (`entities/des-y1`, candidate) purity is audited against MCMF-cleaned SPT-SZ catalogs ([DES Y1 vs SPT-SZ](../relationships/des-y1-vs-spt-sz.md))[^grandis-2021a]
- **Cluster richness** (`concepts/cluster-richness`, candidate) — MCMF computes background-subtracted red-sequence richness $\lambda_{\rm MCMF}(z)$ within $r_{500}(z)$ for purity selection and scaling-relation modeling[^klein-2019][^singh-2025]
- **Multiwavelength calibration** (`concepts/multiwavelength-calibration`, candidate) — MCMF pairs X-ray or tSZE detections with optical richness to enable joint selection-function and weak-lensing mass calibration[^grandis-2020][^bocquet-2024a]

## Source History

- [klein-2019](../sources/klein-2019.md) — Applies MCMF to 20,152 2RXS X-ray sources in DES Y3A2 GOLD to construct the MARD-Y3 catalog ($1,086\text{--}2,171$ clusters, $0.02 < z < 1.1$, $2.6\%\text{--}9.6\%$ contamination).[^klein-2019]
- [grandis-2019](../sources/grandis-2019.md) — Forecasts cosmological parameter constraints from $13\text{k}\text{--}43\text{k}$ eROSITA-DE X-ray clusters calibrated with DES+HSC, Euclid, and LSST weak lensing.[^grandis-2019]
- [grandis-2020](../sources/grandis-2020.md) — Constructs and validates the joint X-ray and MCMF optical selection function of MARD-Y3 ($f_{\rm cont} < 0.05$, $2.5\%$ contamination) against SPT-SZ cross-calibration.[^grandis-2020]
- [grandis-2021a](../sources/grandis-2021a.md) — Uses DES Y3 MCMF-cleaned SPT-SZ clusters ($f_{\rm cont} < 0.1$, $<2.5\%$ optical incompleteness at $\hat{\lambda} > 40$) to measure low-mass contamination in DES-Y1 redMaPPer.[^grandis-2021a]
- [chiu-2023](../sources/chiu-2023.md) — Applies MCMF with DESI Legacy Imaging Survey and HSC photometry to eFEDS X-ray candidates, cutting contamination from $\approx 20\%$ to $\approx 6\%$ ($f_{\rm cont} < 0.3$) for 455 cosmological clusters.[^chiu-2023]
- [bocquet-2024a](../sources/bocquet-2024a.md) — Confirms SPT-SZ, SPTpol ECS, and SPTpol 500d candidates in the $3567\,\mathrm{deg}^2$ DES overlap (and WISE at $z > 1.1$) with MCMF to build the 1,005-cluster sample ($>98\%$ purity) and Bayesian WL calibration pipeline.[^bocquet-2024a]
- [bocquet-2024b](../sources/bocquet-2024b.md) — Derives flat $\Lambda$CDM, $w$CDM, and $\sum m_\nu$ cosmological constraints from the 1,005 MCMF-confirmed SPT clusters with DES Y3 and HST-39 weak lensing.[^bocquet-2024b]
- [grandis-2025](../sources/grandis-2025.md) — Cross-matches 13,354 DES Y3 redMaPPer clusters with SPTpol-500d, SPT-SZ, and SPTpol-ECS detections (418 confirmed matches) to constrain richness scatter and projection effects.[^grandis-2025]
- [mazoun-2025](../sources/mazoun-2025.md) — Uses the 1,005 MCMF-confirmed SPT clusters with DES Y3 (688 clusters) and HST (39 clusters) weak lensing to constrain ETHOS $n=0$ interacting dark matter–dark radiation models.[^mazoun-2025]
- [singh-2025](../sources/singh-2025.md) — Analyzes 698 MCMF-confirmed SPT$\times$DES Y3 clusters ($<2\%$ contamination via $\hat{\lambda}_{\rm min}(z)$) to validate self-similar rescaled WL matter profiles and observable–mass scaling relations.[^singh-2025]
- [vogt-2025](../sources/vogt-2025.md) — Uses the 1,005 MCMF-confirmed (DES+WISE) SPT clusters with DES Y3 and HST weak lensing and Planck 2018 CMB to constrain Hu–Sawicki $f(R)$ gravity ($\log_{10}|f_{R0}| < -5.32$).[^vogt-2025]
- [vogt-2026](../sources/vogt-2026.md) — Uses the 1,005 MCMF-confirmed (DES+WISE) SPT clusters with DES Y3 and HST weak lensing and Planck PR4 CMB anisotropies to constrain normal-branch DGP gravity ($< 1.41$ at 95% CL).[^vogt-2026]
- [srinivasan-2026](../sources/srinivasan-2026.md) — Matches SZ-selected SPT and ACT clusters to DES Y3 redMaPPer ($0.15 \le z \le 0.7$) using BCG ellipticity to detect a $\sim 10\%$ orientation richness boost and 2-halo assembly bias.[^srinivasan-2026]

[^bocquet-2024a]: SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets. Bocquet, S.. 2024.
[^bocquet-2024b]: SPT clusters with DES and HST weak lensing. II. Cosmological constraints from the abundance of massive halos. Bocquet, S.. 2024.
[^chiu-2023]: Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey. Chiu, I.-Non. 2023.
[^grandis-2019]: Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast. Grandis, S.. 2019.
[^grandis-2020]: Validation of selection function, sample contamination and mass calibration in galaxy cluster samples. Grandis, S.. 2020.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. Grandis, S.. 2021.
[^grandis-2025]: Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections. Grandis, S.. 2025.
[^klein-2019]: A new RASS galaxy cluster catalogue with low contamination extending to z ∼ 1 in the DES overlap region. Klein, M.. 2019.
[^mazoun-2025]: Interacting dark sector within ETHOS: Cosmological constraints from SPT cluster abundance with DES and HST weak lensing data. Mazoun, A.. 2025.
[^singh-2025]: Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors. Singh, A.. 2025.
[^srinivasan-2026]: Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters. Srinivasan, Radhakrishnan. 2026.
[^vogt-2025]: Constraints on <inline-formula><mml:math><mml:mrow><mml:mi>f</mml:mi><mml:mo>(</mml:mo><mml:mi>R</mml:mi><mml:mo>)</mml:mo></mml:mrow></mml:math></inline-formula> gravity from thermal-Sunyaev-Zel'dovich-effect-selected SPT galaxy clusters and weak lensing mass calibration from DES and HST. Vogt, S. M. L.. 2025.
[^vogt-2026]: Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from <inline-formula><mml:math><mml:mi>P</mml:mi><mml:mi>l</mml:mi><mml:mi>a</mml:mi><mml:mi>n</mml:mi><mml:mi>c</mml:mi><mml:mi>k</mml:mi></mml:math></inline-formula> PR4 CMB anisotropies. Vogt, S. M. L.. 2026.
