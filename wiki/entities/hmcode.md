---
type: Entity
title: "HMCode"
description: "Halo-model code used in weak lensing cosmology pipelines to model the non-linear matter power spectrum and AGN baryonic feedback."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:46Z }
sources:
  - id: "anbajagane-2025c"
    resource: "../sources/anbajagane-2025c.md"
    title: "The DECADE cosmic shear project III: validation of analysis pipeline using spatially inhomogeneous data"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
---

# HMCode

## Overview

**HMCode** is a [Halo Model](../concepts/halo-model.md)-based modeling tool used in weak gravitational lensing and joint large-scale structure cosmology pipelines to compute the non-linear matter power spectrum and parameterize [Baryonic Feedback](../concepts/baryonic-feedback.md) from active galactic nuclei (AGN) on small scales.[^joachimi-2021][^anbajagane-2025c] Across recent Stage-III weak lensing analyses, it serves as the standard non-linear matter power spectrum component for predicting [Cosmic Shear](../concepts/cosmic-shear.md) observables alongside [Intrinsic Alignments](../concepts/intrinsic-alignments.md) and [Photometric Redshifts](../concepts/photometric-redshifts.md) uncertainty models.[^joachimi-2021][^anbajagane-2025c]

## Key Facts

- **Subtype:** code[^joachimi-2021][^anbajagane-2025c]
- **Domain:** Weak gravitational lensing and non-linear matter power spectrum modeling[^joachimi-2021][^anbajagane-2025c]
- **Key Specifications:** Implements a [Halo Model](../concepts/halo-model.md) description of non-linear structure and AGN [Baryonic Feedback](../concepts/baryonic-feedback.md) for weak lensing scales, and can be paired in hybrid pipelines with perturbation theory (such as Galilean-invariant renormalised perturbation theory, gRPT, at $k \lesssim 0.25\,h\,{\rm Mpc}^{-1}$) for galaxy clustering or with small-scale angular cuts to mitigate unmodeled baryonic effects.[^joachimi-2021][^anbajagane-2025c]

## Relevance

HMCode plays a central role in mitigating one of the primary theoretical systematics in [Cosmic Shear](../concepts/cosmic-shear.md): small-scale non-linear gravitational evolution and AGN [Baryonic Feedback](../concepts/baryonic-feedback.md).[^joachimi-2021][^anbajagane-2025c] In the [KiDS](../entities/kids.md)-1000 joint weak lensing and spectroscopic galaxy clustering methodology with [BOSS](../entities/boss.md) and **2dFLenS** (`entities/2dflens`, candidate), HMCode provides the non-linear weak lensing and AGN feedback prescription within a pipeline whose combined modelling and inference systematics are shown to bias $S_8$ by at most $0.1\sigma$.[^joachimi-2021] Building on the [DES Year 3](../entities/des-y3.md) modeling framework and [DES](../entities/des.md)+[KiDS](../entities/kids.md) updates, the **DECADE** (`entities/decade`, candidate) cosmic shear analysis of 107 million archival [DECam](../entities/decam.md) galaxies over $5,\!412 \deg^2$ adopts HMCode in its fiducial pipeline to model the non-linear matter power spectrum for tomographic two-point shear correlation functions $\xi_{\pm}^{ij}(\theta)$.[^anbajagane-2025c]

## Related

- [Halo Model](../concepts/halo-model.md) — theoretical framework underlying HMCode's non-linear matter power spectrum prescription[^joachimi-2021]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback suppression on small scales modeled with HMCode in weak lensing analyses[^joachimi-2021]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary observable modeled using HMCode's non-linear matter power spectrum[^joachimi-2021][^anbajagane-2025c]
- [Baryonic Feedback Biases Cosmic Shear](../relationships/baryonic-feedback-biases-cosmic-shear.md) — systematic effect mitigated by HMCode modeling and small-scale cuts[^joachimi-2021][^anbajagane-2025c]
- [KiDS](../entities/kids.md) — survey using HMCode in the KiDS-1000 joint weak lensing and galaxy clustering methodology[^joachimi-2021]
- [DES Year 3](../entities/des-y3.md) — modeling framework extended alongside DES+KiDS updates in the HMCode-based DECADE cosmic shear pipeline[^anbajagane-2025c]

## Source History

- [joachimi-2021](../sources/joachimi-2021.md) — Adopts HMCode within a hybrid gRPT + halo-model pipeline to model non-linear weak lensing scales and AGN baryonic feedback for the joint KiDS-1000, BOSS, and 2dFLenS analysis.[^joachimi-2021]
- [anbajagane-2025c](../sources/anbajagane-2025c.md) — Uses HMCode for the non-linear matter power spectrum in the fiducial DECADE cosmic shear pipeline modeling tomographic $\xi_{\pm}^{ij}(\theta)$ across 107 million galaxies.[^anbajagane-2025c]

[^anbajagane-2025c]: The DECADE cosmic shear project III: validation of analysis pipeline using spatially inhomogeneous data. human:anbajagane-d. 2025.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
