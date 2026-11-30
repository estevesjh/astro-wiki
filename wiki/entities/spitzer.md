---
type: Entity
title: "Spitzer"
description: "Space-based infrared observatory whose IRAC instrument provides targeted follow-up imaging to confirm high-redshift and out-of-footprint galaxy clusters detected in Sunyaev-Zel'dovich surveys."
tags: ["telescope", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:35:03Z }
sources:
  - id: "benson-2013"
    resource: "../sources/benson-2013.md"
    title: "Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey"
    author: "human:benson-b-a"
    last_modified: 2013-01-01T00:00:00Z
  - id: "bleem-2015"
    resource: "../sources/bleem-2015.md"
    title: "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the 2500-Square-Degree SPT-SZ Survey"
    author: "human:bleem-l-e"
    last_modified: 2015-01-01T00:00:00Z
  - id: "bocquet-2015"
    resource: "../sources/bocquet-2015.md"
    title: "Mass Calibration and Cosmological Analysis of the SPT-SZ Galaxy Cluster Sample Using Velocity Dispersion σ<SUB> v </SUB> and X-Ray Y <SUB>X</SUB> Measurements"
    author: "human:bocquet-s"
    last_modified: 2015-01-01T00:00:00Z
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
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
---

# Spitzer

## Overview
*Spitzer* (including its IRAC instrument) is a space-based infrared observatory used for targeted optical/infrared follow-up imaging to confirm galaxy clusters detected via the thermal Sunyaev-Zel'dovich (SZ) effect.[^bleem-2015][^bocquet-2024a][^bocquet-2024b] Across South Pole Telescope (SPT) surveys, *Spitzer* follow-up enables confirmation of high-redshift cluster candidates ($z > 1.5$) in the $2500\ \mathrm{deg}^2$ **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) catalog and provides targeted confirmation outside the **Dark Energy Survey (DES)** (`entities/des`, candidate) footprint in the combined $\sim 5200\,\mathrm{deg}^2$ SPT sample.[^bleem-2015][^bocquet-2024a][^bocquet-2024b]

## Key Facts
- **Subtype:** telescope
- **Domain:** cluster-cosmology[^bleem-2015][^bocquet-2024a][^bocquet-2024b]
- **Key Specifications:** Space-based infrared imaging utilizing *Spitzer*/IRAC for targeted optical/IR follow-up confirmation of SZ-selected galaxy clusters (used alongside ground-based follow-up such as PISCO outside DES, and identifying clusters at $z > 1.5$ in SPT-SZ).[^bleem-2015][^bocquet-2024a][^bocquet-2024b]

## Relevance
Because the thermal SZ surface brightness is independent of redshift, SPT surveys detect massive clusters out to $z > 1.4$–$1.78$, where space-based and infrared follow-up becomes critical for confirming galaxy overdensities.[^bleem-2015][^bocquet-2024a][^bocquet-2024b] In the $2500\ \mathrm{deg}^2$ SPT-SZ catalog, *Spitzer* identified three newly reported high-redshift systems at $z > 1.5$: SPT-CL J0459$-$4947 ($\xi = 6.29$), SPT-CL J0446$-$4606 ($\xi = 5.71$), and SPT-CL J0334$-$4645 ($\xi = 4.83$).[^bleem-2015]

In the combined $\sim 5200\,\mathrm{deg}^2$ SPT-SZ, SPTpol ECS, and SPTpol 500d cosmological dataset ($1005$ confirmed clusters across $0.25 < z < 1.78$, median $z \approx 0.6$), clusters inside the $3567\,\mathrm{deg}^2$ DES overlap are confirmed with MCMF and WISE mid-IR richness at $z > 1.1$, whereas clusters outside the DES footprint ($\xi \ge 5.0$, $z \ge 0.25$) rely on targeted optical/IR follow-up from PISCO and *Spitzer*/IRAC.[^bocquet-2024a][^bocquet-2024b]

## Related
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — $2500\ \mathrm{deg}^2$ SZ survey whose $z > 1.5$ clusters were confirmed with *Spitzer* imaging.[^bleem-2015][^bocquet-2024a][^bocquet-2024b]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — $3567\,\mathrm{deg}^2$ optical overlap with SPT; *Spitzer*/IRAC provides targeted follow-up confirmation outside this footprint.[^bocquet-2024a][^bocquet-2024b]
- **Hubble Space Telescope (HST)** (`entities/hst`, candidate) — space-based observatory providing weak-lensing mass calibration for $39$ high-redshift ($0.6 < z < 1.7$) clusters in the multiwavelength SPT dataset.[^bocquet-2024a][^bocquet-2024b]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — cosmological abundance analyses supported by confirmed high-redshift SZ cluster samples.[^bleem-2015][^bocquet-2024a][^bocquet-2024b]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — multiwavelength dataset combining SZ detection, targeted optical/IR confirmation, and DES/HST weak lensing.[^bocquet-2024a][^bocquet-2024b]

## Source History
- [bleem-2015](../sources/bleem-2015.md) — Reports three newly *Spitzer*-identified SPT-SZ clusters at $z > 1.5$ (SPT-CL J0459$-$4947, SPT-CL J0446$-$4606, and SPT-CL J0334$-$4645) in the $2500\ \mathrm{deg}^2$ catalog.[^bleem-2015]
- [bocquet-2024a](../sources/bocquet-2024a.md) — Incorporates *Spitzer*/IRAC (with PISCO) for targeted optical/IR confirmation of SPT clusters outside the DES footprint in the multiwavelength weak-lensing and population modeling framework.[^bocquet-2024a]
- [bocquet-2024b](../sources/bocquet-2024b.md) — Uses the *Spitzer*/IRAC-confirmed non-DES clusters within the $1005$-cluster SPT + DES Year 3 + HST cosmological abundance analysis.[^bocquet-2024b]
- [benson-2013](../sources/benson-2013.md) — Analyzes $18$ SPT-SZ clusters ($z > 0.3$) in $178\ \mathrm{deg}^2$ with Chandra and XMM-Newton X-ray $Y_X$ calibration (no *Spitzer* observations are detailed in the provided summary).[^benson-2013]
- [bocquet-2015](../sources/bocquet-2015.md) — Performs velocity dispersion ($\sigma_v$) and X-ray ($Y_X$) mass calibration on $100$ SPT-SZ clusters in $720\ \mathrm{deg}^2$ (no *Spitzer* observations are detailed in the provided summary).[^bocquet-2015]
- [eifler-2021](../sources/eifler-2021.md) — Simulates multiprobe cosmological forecasts for the Roman Space Telescope (WFIRST) High Latitude Survey (no *Spitzer* observations are detailed in the provided summary).[^eifler-2021]

[^benson-2013]: Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey. Benson, B. A. 2013.
[^bleem-2015]: Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the 2500-Square-Degree SPT-SZ Survey. Bleem, L. E. 2015.
[^bocquet-2015]: Mass Calibration and Cosmological Analysis of the SPT-SZ Galaxy Cluster Sample Using Velocity Dispersion σ<SUB> v </SUB> and X-Ray Y <SUB>X</SUB> Measurements. Bocquet, S. 2015.
[^bocquet-2024a]: SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets. Bocquet, S. 2024.
[^bocquet-2024b]: SPT clusters with DES and HST weak lensing. II. Cosmological constraints from the abundance of massive halos. Bocquet, S. 2024.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Eifler, Tim. 2021.
