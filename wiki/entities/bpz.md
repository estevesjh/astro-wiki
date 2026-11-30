---
type: Entity
title: "Bayesian Photometric Redshift (BPZ)"
description: "Bayesian template-fitting photometric redshift method and code combining SED likelihoods with magnitude-type-redshift priors and marginalization."
tags: ["code", "photometric-redshifts"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "benitez-2000"
    resource: "../sources/benitez-2000.md"
    title: "Bayesian Photometric Redshift Estimation"
    author: "human:benitez-narciso"
    last_modified: 2000-01-01T00:00:00Z
  - id: "gonzalez-2021"
    resource: "../sources/gonzalez-2021.md"
    title: "Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing"
    author: "human:gonzalez-elizabeth-j"
    last_modified: 2021-01-01T00:00:00Z
  - id: "maturi-2019"
    resource: "../sources/maturi-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi-matteo"
    last_modified: 2019-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "pereira-2018"
    resource: "../sources/pereira-2018.md"
    title: "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82"
    author: "human:pereira-maria-e-s"
    last_modified: 2018-01-01T00:00:00Z
  - id: "pereira-2020"
    resource: "../sources/pereira-2020.md"
    title: "μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses"
    author: "human:pereira-m-e-s"
    last_modified: 2020-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2021a"
    resource: "../sources/to-2021a.md"
    title: "Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey"
    author: "human:to-chun-hao"
    last_modified: 2021-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
---

# Bayesian Photometric Redshift (BPZ)

## Overview

Bayesian Photometric Redshift (BPZ) is a Bayesian template-fitting photometric redshift estimation framework and code introduced to overcome the limitations of empirical training-set fits and maximum-likelihood spectral energy distribution (SED) fitting.[^benitez-2000] By combining SED template likelihoods with prior probabilities—such as apparent-magnitude-dependent redshift distributions and galaxy morphological type fractions—and marginalizing over nuisance parameters and templates, BPZ resolves color-redshift degeneracies and provides full redshift probability distribution functions $P(z)$ alongside an intrinsic reliability metric (odds / $p_{\Delta z}$).[^benitez-2000][^maturi-2019]

Across galaxy cluster surveys, BPZ supplies individual galaxy redshift estimates and $P(z)$ distributions used both for color-independent optical cluster finding and for selecting and weighting background source galaxies in stacked weak-lensing mass calibrations.[^bellagamba-2019][^maturi-2019][^pereira-2020][^werner-2023]

## Key Facts

- **Subtype:** code[^benitez-2000]
- **Domain:** **Photometric Redshifts** (`concepts/photometric-redshifts`, candidate), **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^benitez-2000][^pereira-2020]
- **Key Specifications:**
  - **Algorithm:** Bayesian marginalization over SED templates with apparent-magnitude- and morphology-dependent priors (calibratable directly from data) and an odds ($p_{\Delta z}$) reliability parameter.[^benitez-2000]
  - **Hubble Deep Field Benchmark:** $\Delta z_B / (1 + z_{\rm spec}) = 0.08$ rms up to $z < 6$ on $\sim 100$ spectroscopic galaxies without biases or catastrophic outliers, outperforming non-Bayesian $UBVI+JHK$ methods even when restricted to optical $UBVI$ filters.[^benitez-2000]
  - **Survey Performance:** Achieves $\Delta_{\rm gal} z / (1+z) \sim 0.044$ in four-band ($ugri$) **KiDS-DR3** (`entities/kids-dr3`, candidate) imaging, and bias $= 0.003$, $\delta_z/(1+z) = 0.026$, and $2.9\%$ outliers at $z < 0.4$ in 12-band S-PLUS DR1 (improving to bias $= -0.001$, $\delta_z/(1+z) = 0.018$, and $0.5\%$ outliers for red galaxies).[^maturi-2019][^werner-2023]

## Relevance

BPZ plays a central role in **Weak Lensing DeltaSigma** (`concepts/weak-lensing-deltasigma`, candidate) mass calibration and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) analyses by delivering calibrated source redshift distributions and quality cuts that control foreground and cluster-member dilution.[^bellagamba-2019][^pereira-2020] In **DES Year 1** (`entities/des-y1`, candidate), single-epoch METACALIBRATION and multi-epoch Multi-Object Fitting (MOF) BPZ catalogues underpin the weak-lensing mass calibration of **redMaPPer** (`entities/redmapper`, candidate) clusters using the stellar-mass proxy $\mu_\star$, while in **CS82** (`entities/cs82`, candidate) BPZ redshifts support $\mu_\star$ calibration for both **redMaPPer** (`entities/redmapper`, candidate) and Voronoi Tessellation clusters in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) Stripe 82.[^pereira-2018][^pereira-2020]

For non-red-sequence cluster detection, full BPZ $P(z)$ distributions allow algorithms such as **AMICO** (`entities/amico`, candidate) in **KiDS-DR3** (`entities/kids-dr3`, candidate) and PzWav in S-PLUS DR1 to construct galaxy density fields in redshift space without imposing galaxy color cuts.[^maturi-2019][^werner-2023] Propagating BPZ photo-$z$ uncertainties alongside **Miscentering** (`concepts/miscentering`, candidate), boost factors, and **Projection Effects** (`concepts/projection-effects`, candidate) is essential for unbiased **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) calibration and combined-probe cluster cosmology pipelines.[^bellagamba-2019][^pereira-2020][^to-2021a]

## Related

- **DES Year 1** (`entities/des-y1`, candidate) — utilizes single-epoch METACALIBRATION and multi-epoch MOF BPZ catalogues for cluster weak-lensing mass calibration[^pereira-2020]
- **DES** (`entities/des`, candidate) — incorporates photometric-redshift membership probabilities and weak-lensing photo-$z$ pipelines in DES cluster studies[^palmese-2020][^to-2021a]
- **redMaPPer** (`entities/redmapper`, candidate) — optical cluster finder whose DES Y1 and SDSS Stripe 82 samples are weak-lensing calibrated with BPZ source redshifts[^pereira-2018][^pereira-2020]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — hosts Stripe 82 optical cluster catalogues weak-lensing calibrated using CS82 shear and BPZ redshifts[^pereira-2018]
- **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) — mock **DES Year 1** (`entities/des-y1`, candidate) realizations incorporating photometric redshift estimation for combined-probe validation[^to-2021a]
- **Weak Lensing DeltaSigma** (`concepts/weak-lensing-deltasigma`, candidate) — stacked shear observable whose background selection and error budget depend on BPZ photo-$z$ estimates[^bellagamba-2019][^pereira-2020]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — calibrated against weak lensing using BPZ redshifts for richness, amplitude, and $\mu_\star$ mass proxies[^bellagamba-2019][^pereira-2018][^pereira-2020]

## Source History

- [benitez-2000](../sources/benitez-2000.md) — Introduces BPZ, formulates its Bayesian SED likelihood and prior marginalization framework, demonstrates $\Delta z_B/(1+z_{\rm spec}) = 0.08$ on Hubble Deep Field galaxies, and outlines applications to cluster detection and weak-lensing mass reconstruction.[^benitez-2000]
- [pereira-2018](../sources/pereira-2018.md) — Uses BPZ photometric redshifts with CS82 shear data to perform the first weak-lensing calibration of the $M_{200m}$--$\mu_\star$ relation for SDSS Stripe 82 redMaPPer and Voronoi Tessellation clusters.[^pereira-2018]
- [bellagamba-2019](../sources/bellagamba-2019.md) — Uses four-band ($ugri$) BPZ photo-$z$ cuts for background galaxy selection and error propagation in the KiDS-DR3 weak-lensing mass calibration of 6962 AMICO clusters.[^bellagamba-2019]
- [maturi-2019](../sources/maturi-2019.md) — Employs full BPZ $p_i(z)$ distributions across $\sim 32$ million KiDS-DR3 galaxies to build a color-independent AMICO catalog of 7988 cluster candidates.[^maturi-2019]
- [palmese-2020](../sources/palmese-2020.md) — Uses photometric-redshift membership probabilities with DES Y3 MOF photometry to construct $\mu_\star$ for DES Y1 redMaPPer clusters and calibrate $T_X$–$\mu_\star$ against Chandra and XMM-Newton.[^palmese-2020]
- [pereira-2020](../sources/pereira-2020.md) — Pairs DES Y1 METACALIBRATION and MOF BPZ catalogues with weak-lensing shear to calibrate the $M$–$\mu_\star$–$z$ scaling relation for 6,124 DES Y1 redMaPPer clusters.[^pereira-2020]
- [gonzalez-2021](../sources/gonzalez-2021.md) — Stacks weak-lensing shear catalogues from CFHTLenS, CS82, RCSLenS, and KiDS-450 around 2,275 SDSS redMaPPer clusters to measure projected surface mass density ellipticity.[^gonzalez-2021]
- [to-2021a](../sources/to-2021a.md) — Validates a combined-probe cluster cosmology pipeline on Buzzard mocks incorporating photometric redshift estimation for a DES Y1-like survey.[^to-2021a]
- [werner-2023](../sources/werner-2023.md) — Applies 12-band S-PLUS DR1 BPZ $P(z)$ distributions in PzWav to detect 4499 groups and clusters and quantifies BPZ bias, precision, and outlier fractions at $z < 0.4$.[^werner-2023]
- [salcedo-2024](../sources/salcedo-2024.md) — Forward-models DES Y1 redMaPPer cluster abundances and weak-lensing $\Delta\Sigma$ profiles in AbacusSummit at fixed Planck cosmology.[^salcedo-2024]

[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. Bellagamba, Fabio. 2019.
[^benitez-2000]: Bayesian Photometric Redshift Estimation. Benítez, Narciso. 2000.
[^gonzalez-2021]: Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing. Gonzalez, Elizabeth J. 2021.
[^maturi-2019]: AMICO galaxy clusters in KiDS-DR3: sample properties and selection function. Maturi, Matteo. 2019.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. Palmese, A. 2020.
[^pereira-2018]: Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82. Pereira, Maria E. S. 2018.
[^pereira-2020]: μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses. Pereira, M. E. S. 2020.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. Salcedo, Andrés N. 2024.
[^to-2021a]: Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey. To, Chun-Hao. 2021.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. Werner, S. V. 2023.
