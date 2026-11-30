---
type: Entity
title: "ROSAT All-Sky Survey (RASS)"
description: "All-sky X-ray survey providing X-ray-selected galaxy cluster targets and stacked X-ray luminosity measurements for multiwavelength cluster mass calibration."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:55Z }
sources:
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
  - id: "rozo-2009"
    resource: "../sources/rozo-2009.md"
    title: "Constraining the Scatter in the Mass-richness Relation of maxBCG Clusters with Weak Lensing and X-ray Data"
    author: "human:rozo-eduardo"
    last_modified: 2009-01-01T00:00:00Z
  - id: "von-der-linden-2014b"
    resource: "../sources/von-der-linden-2014b.md"
    title: "Robust weak-lensing mass calibration of Planck galaxy clusters"
    author: "human:von-der-linden-anja"
    last_modified: 2014-01-01T00:00:00Z
---

# ROSAT All-Sky Survey (RASS)

## Overview
The **ROSAT All-Sky Survey (RASS)** is an X-ray survey used in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) both to supply X-ray-selected galaxy cluster samples for weak-lensing follow-up and to measure stacked X-ray luminosities ($L_X$) of optically selected clusters.[^von-der-linden-2014b][^rozo-2009] Across the optical cluster sample of nearly $14,000$ maxBCG clusters at $z \in [0.1, 0.3]$ over $7500\ \deg^2$ of **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) imaging, RASS provides measurements of the mean and scatter of X-ray luminosity at fixed optical richness ($L_X - N$) in the rest-frame $0.5\text{--}2.0\ \mathrm{keV}$ band within $1\ h^{-1}\ \mathrm{Mpc}$.[^rozo-2009]

RASS also serves as the parent selection survey for the **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) project, which targets 51 massive, X-ray-selected clusters from RASS to establish an ensemble weak-lensing mass calibration accurate to a systematic precision of 7 per cent.[^von-der-linden-2014b]

## Key Facts
- **Subtype:** survey
- **Domain:** cluster-cosmology[^rozo-2009][^von-der-linden-2014b]
- **Key Specifications:** Supplies X-ray-selected massive clusters (including the 51-cluster **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) sample) and rest-frame $0.5\text{--}2.0\ \mathrm{keV}$ X-ray luminosity measurements within $1\ h^{-1}\ \mathrm{Mpc}$ for optical richness stacking.[^von-der-linden-2014b][^rozo-2009]

## Relevance
RASS plays a foundational role in **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) across optical, X-ray, and Sunyaev-Zel'dovich (SZ) cluster samples:[^rozo-2009][^von-der-linden-2014b]

- **Constraining mass-richness scatter:** Combining RASS $L_X - N$ mean and scatter measurements with weak-lensing constraints on $\langle M | N \rangle$ and independent $L_X - M$ priors from the flux-limited 400d X-ray cluster survey for a mass-limited sample ($M \ge 3 \times 10^{14}\ M_\odot$) yields a cosmology-independent constraint on the logarithmic mass-richness scatter of $\sigma_{\ln M|N_{200}} = 0.45^{+0.20}_{-0.18}$ ($95\%$ CL) at pivot richness $N_{200} \approx 40$ and a mass-luminosity correlation at fixed richness of $r_{L,M|N} \ge 0.85$ ($95\%$ CL), demonstrating that X-ray luminosity (even without core exclusion) is a tighter mass tracer than maxBCG richness.[^rozo-2009]
- **Calibrating Planck SZ cluster masses:** Through the 51 RASS-selected clusters in WtG, RASS anchors the weak-lensing comparison against **Planck Collaboration / CMB** (`entities/planck`, candidate) SZ mass estimates across 38 overlapping clusters (including 22 clusters in the Planck cosmology sample), yielding $\langle M_{Planck}/M_{\rm WtG} \rangle = 0.688 \pm 0.072$ for the 22 cosmology clusters ($0.698 \pm 0.062$ across all 38 overlapping clusters).[^von-der-linden-2014b] This mass ratio is $\sim 1.6\sigma$ below Planck's fiducial hydrostatic mass bias $(1-b) \equiv 0.8$, raising the cluster-inferred $\sigma_8$ and eliminating the need for $\Sigma m_\nu = (0.58 \pm 0.20)\ \mathrm{eV}$ to reconcile Planck cluster counts with CMB anisotropies.[^von-der-linden-2014b]

## Related
- **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) — weak-lensing mass calibration project targeting 51 massive, X-ray-selected RASS clusters[^von-der-linden-2014b]
- **Planck Collaboration / CMB** (`entities/planck`, candidate) — SZ cluster masses calibrated via RASS-selected WtG weak-lensing masses[^von-der-linden-2014b]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — optical survey hosting the maxBCG cluster sample stacked in RASS X-ray luminosity[^rozo-2009]
- **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate) — scatter $\sigma_{\ln M|N_{200}}$ constrained using RASS $L_X - N$ measurements[^rozo-2009]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — multiwavelength calibration framework combining RASS X-ray observations with weak lensing, optical richness, and SZ masses[^rozo-2009][^von-der-linden-2014b]

## Source History
- [rozo-2009](../sources/rozo-2009.md) — Uses RASS measurements of the mean and scatter of $0.5\text{--}2.0\ \mathrm{keV}$ X-ray luminosity within $1\ h^{-1}\ \mathrm{Mpc}$ at fixed maxBCG richness, together with weak lensing and 400d priors, to constrain $\sigma_{\ln M|N_{200}}$ and $r_{L,M|N}$.
- [von-der-linden-2014b](../sources/von-der-linden-2014b.md) — Uses the WtG weak-lensing sample of 51 massive, X-ray-selected RASS clusters to calibrate Planck SZ cluster masses and evaluate the hydrostatic mass bias $(1-b)$.

[^rozo-2009]: Constraining the Scatter in the Mass-richness Relation of maxBCG Clusters with Weak Lensing and X-ray Data. Rozo, Eduardo. 2009.
[^von-der-linden-2014b]: Robust weak-lensing mass calibration of Planck galaxy clusters. von der Linden, Anja. 2014.
