---
type: Entity
title: "2-degree Field Lensing Survey (2dFLenS)"
description: "Wide-area spectroscopic galaxy survey used in overlap with KiDS-1000 and BOSS for galaxy-galaxy lensing and low-redshift clustering-redshift calibration."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "heymans-2021"
    resource: "../sources/heymans-2021.md"
    title: "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints"
    author: "human:heymans-catherine"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
  - id: "troster-2021"
    resource: "../sources/troster-2021.md"
    title: "KiDS-1000 Cosmology: Constraints beyond flat ΛCDM"
    author: "human:troster-tilman"
    last_modified: 2021-01-01T00:00:00Z
---

# 2-degree Field Lensing Survey (2dFLenS)

## Overview
The 2-degree Field Lensing Survey (2dFLenS) is a wide-area spectroscopic galaxy survey used in combination with the Kilo-Degree Survey ([KiDS](../entities/kids.md)) fourth data release (KiDS-1000) and the Baryon Oscillation Spectroscopic Survey ([BOSS](../entities/boss.md)) for multi-probe large-scale structure cosmology.[^heymans-2021][^hildebrandt-2021][^joachimi-2021] Within the KiDS-1000 $3\times2\mathrm{pt}$ analyses, 2dFLenS provides overlapping spectroscopic foreground coverage alongside [BOSS](../entities/boss.md) for galaxy-galaxy lensing (GGL) measurements with KiDS-1000 weak-lensing source shapes.[^heymans-2021][^joachimi-2021][^troster-2021]

In addition to serving as a spectroscopic lens sample for galaxy-galaxy lensing, 2dFLenS contributes to the photometric redshift calibration of KiDS-1000.[^hildebrandt-2021] Together with other wide-area spectroscopic surveys, it provides low-redshift ($0.1 < z_\mathrm{B} \le 0.7$) reference samples for angular cross-correlation clustering-redshift (CZ) validation of the KiDS-1000 self-organising map (SOM) source redshift distributions.[^hildebrandt-2021]

## Key Facts
- **Subtype:** survey[^hildebrandt-2021]
- **Domain:** cosmology[^heymans-2021]
- **Key Specifications:** Wide-area spectroscopic survey overlapping the KiDS-1000 imaging footprint ($1006\,\mathrm{deg}^2$ raw area; $777.4\,\mathrm{deg}^2$ effective unmasked area) and providing low-redshift ($0.1 < z_\mathrm{B} \le 0.7$) spectroscopic coverage for clustering-redshift cross-correlations and galaxy-galaxy lensing foregrounds.[^heymans-2021][^hildebrandt-2021][^joachimi-2021]

## Relevance
Combining KiDS-1000 [Cosmic Shear](../concepts/cosmic-shear.md) with [BOSS](../entities/boss.md) DR12 anisotropic galaxy clustering and galaxy-galaxy lensing in the overlapping KiDS-1000, [BOSS](../entities/boss.md), and 2dFLenS footprints breaks single-probe parameter degeneracies and enables self-calibration of astrophysical and observational systematics.[^heymans-2021][^joachimi-2021] Relative to the earlier KiDS+BOSS analysis, the joint KiDS-1000, [BOSS](../entities/boss.md), and 2dFLenS methodology is forecast to tighten $S_8$ constraints by $29\%$ for the joint clustering and weak lensing analysis.[^joachimi-2021] In flat $\Lambda$CDM, the joint $3\times2\mathrm{pt}$ analysis constrains $\sigma_8 = 0.760^{+0.021}_{-0.023}$ and achieves $S_8 = \sigma_8\sqrt{\Omega_{\rm m}/0.3}$ precision comparable to full-sky [Planck](../entities/planck.md) CMB observations, yielding a $\sim 2\sigma$ to $\sim 3\sigma$ tension with [Planck](../entities/planck.md).[^heymans-2021]

The same KiDS-1000, [BOSS](../entities/boss.md) DR12, and 2dFLenS $3\times2\mathrm{pt}$ dataset also underpins tests of extensions beyond flat $\Lambda$CDM independently of primary CMB anisotropies, yielding $\Omega_K = 0.011^{+0.054}_{-0.057}$ ($o\Lambda$CDM), $\sum m_\nu < 1.76\,\mathrm{eV}$ at $95\%$ CL ($\nu\Lambda$CDM), and $w = -0.99^{+0.11}_{-0.13}$ ($w$CDM), while finding that a $3.2\sigma$ tension with [Planck](../entities/planck.md) TTTEEE+lowE persists in the joint $S_8$--$w$ parameter space.[^troster-2021] Furthermore, clustering-redshift cross-correlations incorporating 2dFLenS confirm no significant bias in the KiDS-1000 SOM source redshift distributions across $0.1 < z_\mathrm{B} \le 0.7$.[^hildebrandt-2021]

## Related
- [KiDS](../entities/kids.md) — overlapping weak-lensing imaging survey (KiDS-1000) paired with 2dFLenS for galaxy-galaxy lensing and clustering-redshift validation[^heymans-2021][^hildebrandt-2021]
- [BOSS](../entities/boss.md) — companion spectroscopic galaxy survey providing full-area anisotropic clustering wedges and overlapping galaxy-galaxy lensing coverage in the KiDS-1000 $3\times2\mathrm{pt}$ analyses[^heymans-2021][^joachimi-2021]
- [GAMA](../entities/gama.md) — companion wide-area low-redshift spectroscopic survey used alongside 2dFLenS for KiDS-1000 clustering-redshift validation[^hildebrandt-2021]
- **WiggleZ** (`entities/wigglez`, candidate) — companion wide-area low-redshift spectroscopic survey used alongside 2dFLenS for KiDS-1000 clustering-redshift validation[^hildebrandt-2021]
- [Cosmic Shear](../concepts/cosmic-shear.md) — combined with KiDS–BOSS–2dFLenS galaxy-galaxy lensing and BOSS clustering in $3\times2\mathrm{pt}$ cosmological inference[^heymans-2021]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — validated at $0.1 < z_\mathrm{B} \le 0.7$ via clustering redshifts against 2dFLenS and other wide-area spectroscopic surveys[^hildebrandt-2021]
- [S8 Tension](../concepts/s8-tension.md) — $2\sigma$–$3\sigma$ discrepancy with [Planck](../entities/planck.md) measured by the joint KiDS-1000, BOSS, and 2dFLenS $3\times2\mathrm{pt}$ analyses[^heymans-2021][^troster-2021]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — constrained to $w = -0.99^{+0.11}_{-0.13}$ by the joint KiDS-1000, BOSS DR12, and 2dFLenS $3\times2\mathrm{pt}$ analysis[^troster-2021]

## Source History
- [heymans-2021](../sources/heymans-2021.md) — incorporates KiDS-1000–BOSS–2dFLenS galaxy-galaxy lensing into the flat-$\Lambda$CDM $3\times2\mathrm{pt}$ analysis yielding $\sigma_8 = 0.760^{+0.021}_{-0.023}$[^heymans-2021]
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — uses 2dFLenS in low-redshift ($0.1 < z_\mathrm{B} \le 0.7$) clustering-redshift cross-correlations to validate KiDS-1000 SOM redshift distributions[^hildebrandt-2021]
- [joachimi-2021](../sources/joachimi-2021.md) — establishes the hybrid modelling, band-power estimator, covariance, and inference methodology for the joint KiDS-1000, BOSS, and 2dFLenS analysis[^joachimi-2021]
- [troster-2021](../sources/troster-2021.md) — uses the joint KiDS-1000, BOSS DR12, and 2dFLenS $3\times2\mathrm{pt}$ dataset to constrain cosmological extensions beyond flat $\Lambda$CDM[^troster-2021]

[^heymans-2021]: KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints. human:heymans-catherine. 2021.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
[^troster-2021]: KiDS-1000 Cosmology: Constraints beyond flat ΛCDM. human:troster-tilman. 2021.
