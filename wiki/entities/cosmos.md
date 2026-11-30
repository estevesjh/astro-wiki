---
type: Entity
title: "COSMOS"
description: "Deep multi-wavelength survey field providing high-resolution HST ACS weak-lensing imaging, 29- and 30+-band photometric redshifts, and X-ray group samples used to calibrate cluster centering, source redshift distributions, and stellar-mass proxies."
tags: ["survey", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:17Z }
sources:
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "bellagamba-2018"
    resource: "../sources/bellagamba-2018.md"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba-fabio"
    last_modified: 2018-01-01T00:00:00Z
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "castignani-2016"
    resource: "../sources/castignani-2016.md"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani-g"
    last_modified: 2016-01-01T00:00:00Z
  - id: "george-2012"
    resource: "../sources/george-2012.md"
    title: "Galaxies in X-ray Groups. II. A Weak Lensing Study of Halo Centering"
    author: "human:matthew-r-george"
    last_modified: 2012-01-01T00:00:00Z
  - id: "hoekstra-2015"
    resource: "../sources/hoekstra-2015.md"
    title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
    author: "human:hoekstra-henk"
    last_modified: 2015-01-01T00:00:00Z
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
---

# COSMOS

## Overview

The COSMOS field is a deep, multi-band astronomical survey region combining **Hubble Space Telescope (HST)** (`entities/hst`, candidate) ACS weak-lensing imaging over $1.64~{\rm deg^2}$, photometric coverage across more than thirty bands, spectroscopic follow-up, and 29-band photometric redshift catalogs incorporating deep near-infrared observations from **UltraVISTA** (`entities/ultravista`, candidate).[^george-2012][^hoekstra-2015] Its depth and multi-wavelength coverage support both high-resolution weak-lensing studies of X-ray selected galaxy groups and empirical calibration of photometric-redshift and stellar-mass pipelines used in wide-field cluster surveys.[^george-2012][^hoekstra-2015][^palmese-2020]

## Key Facts

- **Subtype:** survey[^george-2012]
- **Domain:** weak-lensing, photometric-redshifts, cluster-cosmology[^george-2012][^hoekstra-2015]
- **Key Specifications:**
  - **HST ACS lensing imaging:** $210,015$ background source galaxies ($36~{\rm arcmin^{-2}}$) over $1.64~{\rm deg^2}$ down to $\mathrm{F814W} < 26.4$, with shear dispersion $\sigma_\gamma \approx 0.25$–$0.40$.[^george-2012]
  - **Multi-band photometry and spectroscopy:** Photometric redshifts from over thirty bands yield Bayesian group membership ($P_{\rm mem} > 0.5$) with $84\%$ purity and $92\%$ completeness within $0.5 R_{\rm 200c}$ down to $\mathrm{F814W} = 24.2$, averaging $26$ members per group ($6$ with spectroscopic redshifts); separately, 29-band COSMOS catalogs incorporate deep UltraVISTA near-infrared photometry for source $n(z)$ estimation.[^george-2012][^hoekstra-2015]
  - **X-ray group sample:** $129$ X-ray selected galaxy groups spanning $0 < z < 1$ and halo masses $10^{13}$–$10^{14}~{\rm M_\odot}$.[^george-2012]

## Relevance

- **Empirical halo-centering calibration:** Stacked **Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)** (`concepts/weak-lensing-deltasigma`, candidate) measurements from $20~{\rm kpc}$ to $1~{\rm Mpc}$ around $129$ COSMOS X-ray groups demonstrate that bright or massive galaxies near the X-ray centroid trace the dark matter halo center of mass to $\lesssim 75~{\rm kpc}$, whereas extended X-ray or member-weighted centroids exhibit offsets of $\sim 50$–$150~{\rm kpc}$ and ignoring **Cluster Miscentering** (`concepts/miscentering`, candidate) biases stacked weak-lensing halo mass estimates low by $5$–$30\%$.[^george-2012]
- **Source redshift distribution calibration:** Replacing earlier redshift assumptions with 29-band COSMOS + UltraVISTA photometric redshift catalogs increases the mean source redshift for the $50$ massive clusters ($0.15 < z < 0.55$) in the **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate), lowering inferred weak-lensing cluster masses by $\sim 4\%$, while photometric redshift uncertainty remains the dominant systematic error budget ($4.2\%$ total systematic uncertainty on projected aperture masses at $z = 0.2$, rising to $8.5\%$ at $z = 0.55$).[^hoekstra-2015]
- **Stellar-mass estimation validation:** COSMOS data, alongside simulations, are used to validate the Bayesian Model Averaging (BMA) SED-fitting method for galaxy stellar masses prior to constructing the stellar-mass cluster proxy $\mu_\star$ for **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters.[^palmese-2020]

## Related

- **Hubble Space Telescope (HST)** (`entities/hst`, candidate) — provided $1.64~{\rm deg^2}$ ACS weak-lensing shear measurements in COSMOS.[^george-2012]
- **DES Year 1** (`entities/des-y1`, candidate) — received stellar-mass proxy ($\mu_\star$) measurements built with a BMA SED-fitting pipeline validated on COSMOS data and applied to **DES Year 3** (`entities/des-y3`, candidate) photometry.[^palmese-2020]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — cluster catalog on which the COSMOS-validated stellar-mass proxy $\mu_\star$ was applied and calibrated against **Chandra X-ray Observatory** (`entities/chandra`, candidate) and **XMM-Newton** (`entities/xmm-newton`, candidate) observations.[^palmese-2020]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — measured on $20~{\rm kpc}$–$1~{\rm Mpc}$ scales around COSMOS X-ray groups to evaluate centering tracers.[^george-2012]
- **Cluster miscentering** (`concepts/miscentering`, candidate) — constrained in COSMOS X-ray groups, quantifying a $5$–$30\%$ low bias in stacked weak-lensing masses when miscentering is neglected.[^george-2012]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — relies on COSMOS 29-band + UltraVISTA $n(z)$ calibration and stellar-mass proxy validation for accurate cluster mass calibration.[^hoekstra-2015][^palmese-2020]

## Source History

- [george-2012](../sources/george-2012.md) — measured stacked *HST* ACS weak-lensing profiles around $129$ COSMOS X-ray galaxy groups ($0 < z < 1$) to test eight halo-centering proxies.[^george-2012]
- [hoekstra-2015](../sources/hoekstra-2015.md) — updated CCCP source redshift distributions using 29-band COSMOS + UltraVISTA near-infrared photometric redshift catalogs, lowering inferred cluster masses by $\sim 4\%$.[^hoekstra-2015]
- [palmese-2020](../sources/palmese-2020.md) — validated the BMA SED-fitting galaxy stellar-mass estimator on COSMOS data before measuring $\mu_\star$ for DES Y1 redMaPPer clusters.[^palmese-2020]

[^george-2012]: Galaxies in X-ray Groups. II. A Weak Lensing Study of Halo Centering. Matthew R. George. 2012.
[^hoekstra-2015]: The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses. Hoekstra, Henk. 2015.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. Palmese, A. 2020.
