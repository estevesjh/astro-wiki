---
type: Entity
title: "Directional Neighborhood Fitting (DNF)"
description: "Machine learning photometric redshift algorithm used in Dark Energy Survey (DES) galaxy catalogs for cluster detection and weak-lensing measurements."
tags: ["code", "photometric-redshifts"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:31:19Z }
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
  - id: "fu-2026"
    resource: "../sources/fu-2026.md"
    title: "Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order"
    author: "human:fu-shenming"
    last_modified: 2026-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
---

# Directional Neighborhood Fitting (DNF)

## Overview
Directional Neighborhood Fitting (DNF) is a machine learning photometric redshift algorithm used to estimate galaxy redshifts in the **Dark Energy Survey (DES)** (`entities/des`, candidate).[^benoist-2025][^fu-2026] In **DES-Y6** (`entities/des-y6`, candidate), DNF is trained on $592,269$ spectroscopic galaxies extending up to $z = 2.0$ and applied to deeper Single-Object Fitting (SOF) photometry, delivering substantial accuracy gains over **DES Year 1** (`entities/des-y1`, candidate).[^benoist-2025]

Within cluster cosmology and weak-lensing studies, DNF photometric redshifts provide source galaxy redshift inputs alongside shear and cluster catalogs—for example, when combining **DES Year 3** (`entities/des-y3`, candidate) `metacalibration` shear measurements with **redMaPPer** (`entities/redmapper`, candidate) clusters to constrain ensemble cluster ellipticity,[^fu-2026] and when constructing the magnitude-limited galaxy catalog used by the **WaZP** (`entities/wazp`, candidate) cluster finder in **DES-Y6** (`entities/des-y6`, candidate).[^benoist-2025]

## Key Facts
- **Subtype:** code[^benoist-2025]
- **Domain:** photometric-redshifts[^benoist-2025][^fu-2026]
- **Key Specifications:**
  - **DES-Y6 training sample:** $592,269$ spectroscopic galaxies up to $z = 2.0$ (a sixfold larger training sample than in **DES Year 1** (`entities/des-y1`, candidate)), paired with SOF photometry down to $z < 23.4$ (average density $15.84\text{ galaxies arcmin}^{-2}$ over $4,545\,\mathrm{deg}^2$).[^benoist-2025]
  - **DES-Y6 performance ($0 < z < 1$):** Photometric redshift bias of $0.3\%$, scatter of $3.2\%$, catastrophic failure fraction ($|\delta_z| > 0.15$) of $3.4\%$, and reduced $\chi_r^2 = 1.02$ for $z_{\rm phot} \ge 0.25$.[^benoist-2025]
  - **DES-Y1 performance ($0 < z < 1$):** Photometric redshift bias of $0.7\%$, scatter of $4.9\%$, and catastrophic failure fraction ($|\delta_z| > 0.15$) of $6.8\%$ *(superseded by **DES-Y6** (`entities/des-y6`, candidate) in [benoist-2025](../sources/benoist-2025.md))*.[^benoist-2025]

## Relevance
Accurate photometric redshifts are essential for both optical cluster detection and weak-lensing mass and shape calibration across **Dark Energy Survey (DES)** (`entities/des`, candidate) releases.[^benoist-2025][^fu-2026] In **DES-Y6** (`entities/des-y6`, candidate), improved DNF photometric redshifts enable the **WaZP** (`entities/wazp`, candidate) finder to detect $417\mathrm{k}$ clusters with richness $\lambda \ge 5$ up to $z = 1.32$ and achieve a cluster redshift bias of $0.2\%$ and average scatter of $1.4\%$ against more than $25\mathrm{k}$ spectroscopic cluster redshifts, extending the earlier **DES Year 1** (`entities/des-y1`, candidate) photo-$z$ PDF-based **WaZP** (`entities/wazp`, candidate) sample ($60,547$ clusters over $0.05 < z < 0.9$).[^aguena-2021][^benoist-2025]

In **DES Year 3** (`entities/des-y3`, candidate) weak-lensing analyses, DNF photometric redshifts are paired with the `metacalibration` shear catalog and **redMaPPer** (`entities/redmapper`, candidate) clusters ($9,076$ baseline clusters at $0.2 < z < 0.65$) to measure an ensemble projected cluster ellipticity of $\epsilon = 0.307^{+0.013}_{-0.014}$ ($q = 0.530^{+0.016}_{-0.015}$) via **CLMM** (`entities/clmm`, candidate) in preparation for **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^fu-2026] Photometric redshift uncertainties and tomographic source redshift bins from **DES Year 3** (`entities/des-y3`, candidate) are likewise marginalized in forward-modeled weak-lensing mass calibrations of **ACT** (`entities/act`, candidate) DR5 Sunyaev-Zel'dovich clusters ($1 - b = 0.74^{+0.06}_{-0.05}$ assuming constant bias).[^shin-2026]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — parent imaging survey for which DNF provides galaxy photometric redshifts[^benoist-2025][^fu-2026]
- **DES Year 1** (`entities/des-y1`, candidate) — earlier DES release whose $0 < z < 1$ DNF photo-$z$ performance ($0.7\%$ bias, $4.9\%$ scatter) serves as the baseline improved in DES-Y6[^benoist-2025]
- **DES Year 3** (`entities/des-y3`, candidate) — DES data release pairing DNF photometric redshifts with `metacalibration` shear for cluster weak-lensing studies[^fu-2026]
- **DES-Y6** (`entities/des-y6`, candidate) — final six-year DES dataset using DNF trained on $592,269$ spectroscopic galaxies[^benoist-2025]
- **WaZP** (`entities/wazp`, candidate) — non-red-sequence cluster finder run on DES-Y6 DNF photo-$z$ catalogs (and earlier DES-Y1 photo-$z$ PDFs)[^aguena-2021][^benoist-2025]
- **redMaPPer** (`entities/redmapper`, candidate) — optical cluster catalog combined with DES-Y3 DNF photometric redshifts for weak-lensing triaxiality measurements[^fu-2026]
- **CLMM** (`entities/clmm`, candidate) — **LSST Dark Energy Science Collaboration (DESC)** (`entities/lsst-desc`, candidate) weak-lensing modeling software used alongside DES-Y3 DNF photo-$z$s[^fu-2026]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — cosmological inference and cluster mass/shape calibration relying on photometric redshift accuracy[^benoist-2025][^fu-2026][^shin-2026]

## Source History
- [aguena-2021](../sources/aguena-2021.md) — Applies the **WaZP** (`entities/wazp`, candidate) cluster finder to galaxy photometric redshift PDFs in the **DES Year 1** (`entities/des-y1`, candidate) coadd catalog ($49,927,783$ galaxies over $1,511.13\ \mathrm{deg}^2$), establishing the DES-Y1 cluster photo-$z$ baseline later compared against DES-Y6 DNF.[^aguena-2021][^benoist-2025]
- [benoist-2025](../sources/benoist-2025.md) — Computes **DES-Y6** (`entities/des-y6`, candidate) photometric redshifts with DNF trained on $592,269$ spectroscopic galaxies up to $z = 2.0$ and quantifies its bias, scatter, and catastrophic failure improvements over **DES Year 1** (`entities/des-y1`, candidate).[^benoist-2025]
- [fu-2026](../sources/fu-2026.md) — Combines DNF photometric redshifts with **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters and `metacalibration` shapes to measure ensemble projected cluster ellipticity via **CLMM** (`entities/clmm`, candidate).[^fu-2026]
- [shin-2026](../sources/shin-2026.md) — Uses **DES Year 3** (`entities/des-y3`, candidate) $3\times2$-point tomographic source redshift bins and marginalizes over photometric redshift biases in weak-lensing mass calibration of $443$ **ACT** (`entities/act`, candidate) DR5 clusters.[^shin-2026]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^benoist-2025]: The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data. Benoist, C. 2025.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. Fu, Shenming. 2026.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. Shin, T. 2026.
