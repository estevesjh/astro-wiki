---
type: Entity
title: "maxBCG"
description: "An optically selected SDSS galaxy group and cluster catalog and richness estimator widely used to calibrate the cluster mass-richness relation, halo miscentering, and stacked weak-lensing profiles."
tags: ["catalog", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:29Z }
sources:
  - id: "aguena-2021"
    resource: "../sources/aguena-2021.md"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "andreon-2015"
    resource: "../sources/andreon-2015.md"
    title: "Making the observational parsimonious richness a working mass proxy"
    author: "human:s-andreon"
    last_modified: 2015-01-01T00:00:00Z
  - id: "bellagamba-2018"
    resource: "../sources/bellagamba-2018.md"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba-fabio"
    last_modified: 2018-01-01T00:00:00Z
  - id: "campa-2017"
    resource: "../sources/campa-2017.md"
    title: "Measuring the Scatter of the Mass-Richness Relation in Galaxy Clusters in Photometric Imaging Surveys by Means of Their Correlation Function"
    author: "human:campa-julia"
    last_modified: 2017-01-01T00:00:00Z
  - id: "dietrich-2014"
    resource: "../sources/dietrich-2014.md"
    title: "Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses"
    author: "human:dietrich-jorg-p"
    last_modified: 2014-01-01T00:00:00Z
  - id: "george-2012"
    resource: "../sources/george-2012.md"
    title: "Galaxies in X-ray Groups. II. A Weak Lensing Study of Halo Centering"
    author: "human:matthew-r-george"
    last_modified: 2012-01-01T00:00:00Z
  - id: "johnston-2007"
    resource: "../sources/johnston-2007.md"
    title: "Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation"
    author: "human:johnston-david-e"
    last_modified: 2007-01-01T00:00:00Z
  - id: "planck-2014b"
    resource: "../sources/planck-2014b.md"
    title: "Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck-collaboration"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rozo-2009"
    resource: "../sources/rozo-2009.md"
    title: "Constraining the Scatter in the Mass-richness Relation of maxBCG Clusters with Weak Lensing and X-ray Data"
    author: "human:rozo-eduardo"
    last_modified: 2009-01-01T00:00:00Z
---

# maxBCG

## Overview

**maxBCG** is an optically selected galaxy group and cluster catalog constructed from **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) imaging, together with its associated **optical richness estimator** (`concepts/cluster-richness`, candidate) $N_{200}$ and $i$-band luminosity $L_{200}$ defined within a galaxy-based aperture $r_{200}^{\mathrm{gals}} = 0.156\,N_{\mathrm{gal}}^{0.6}\,h^{-1}\,\mathrm{Mpc}$ around a brightest cluster galaxy (BCG).[^johnston-2007][^rozo-2009] The broader group-and-cluster catalog analyzed with stacked **weak-lensing excess surface mass density** (`concepts/weak-lensing-deltasigma`, candidate) profiles comprises $\sim 130{,}000$ systems extending down to $N_{200} = 3$, whereas the public maxBCG cluster catalog contains nearly $14{,}000$ clusters over $z \in [0.1, 0.3]$ (median $z = 0.23$) across $7500\ \mathrm{deg}^2$ of SDSS imaging.[^johnston-2007][^rozo-2009]

Because cluster halos in maxBCG are not always centered on the identified BCG, modeling **cluster miscentering** (`concepts/miscentering`, candidate) is integral to interpreting both its stacked weak-lensing density profiles and dynamical velocity-dispersion measurements.[^johnston-2007][^rozo-2009] Across the literature in this wiki, maxBCG serves as an empirical benchmark for calibrating the **mass-richness relation** (`concepts/mass-richness-relation`, candidate), quantifying mass-observable scatter, and parameterizing mock cluster populations for later optical surveys.[^rozo-2009][^andreon-2015][^campa-2017]

## Key Facts

- **Subtype:** catalog[^johnston-2007][^rozo-2009]
- **Domain:** cluster-cosmology[^rozo-2009]
- **Key Specifications:**
  - **Parent Survey & Footprint:** $7500\ \mathrm{deg}^2$ of **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) optical imaging.[^rozo-2009]
  - **Sample Size & Redshift Range:** $\sim 130{,}000$ groups and clusters down to $N_{200} = 3$ (58,788 objects at $N_{200} = 3$ up to 47 clusters at $N_{200} = 71\text{--}220$) for stacked weak lensing, and nearly $14{,}000$ clusters over $z \in [0.1, 0.3]$ (median $z = 0.23$) in the public cluster catalog.[^johnston-2007][^rozo-2009]
  - **Richness & Aperture Definition:** Optical richness $N_{200}$ and $i$-band luminosity $L_{200}$ (spanning $5\text{--}450 \times 10^{10}\,h^{-2}\,L_{\odot}$ across 16 bins) measured within $r_{200}^{\mathrm{gals}} = 0.156\,N_{\mathrm{gal}}^{0.6}\,h^{-1}\,\mathrm{Mpc}$, which approximates lensing-determined $r_{200}$ to within $\sim 5\%$.[^johnston-2007]
  - **Calibrated Mass-Richness Precision & Scatter:** Mean virial mass $M_{200}(N_{200})$ is calibrated via stacked weak lensing over two orders of magnitude in mass to $\sim 13\%$ total precision, with an intrinsic logarithmic mass scatter at fixed richness of $\sigma_{\ln M|N_{200}} = 0.45^{+0.20}_{-0.18}$ ($95\%$ CL, natural logarithm) at pivot richness $N_{200} \approx 40$.[^johnston-2007][^rozo-2009]

## Relevance

maxBCG established the observational framework for calibrating optical cluster **mass-richness relations** (`concepts/mass-richness-relation`, candidate) with stacked **weak-lensing $\Delta\Sigma$** (`concepts/weak-lensing-deltasigma`, candidate) profiles out to $R_{\max} = 30\,h^{-1}\,\mathrm{Mpc}$, jointly fitting a BCG term, an NFW dark matter halo, a 2-halo clustering term, non-linear shear, and **cluster miscentering** (`concepts/miscentering`, candidate).[^johnston-2007] Combining maxBCG weak-lensing masses with ROSAT All-Sky Survey X-ray stacking ($0.5\text{--}2.0\ \mathrm{keV}$ within $1\ h^{-1}\ \mathrm{Mpc}$) and 400d X-ray priors also yielded the first observational constraint on the correlation coefficient between two cluster mass tracers at fixed richness ($r_{L,M|N} \ge 0.85$ at $95\%$ CL), demonstrated that X-ray luminosity is a tighter mass proxy than maxBCG richness, and enabled a $z = 0.23$ **halo mass function** (`concepts/halo-mass-function`, candidate) consistent with WMAP5 cosmology.[^rozo-2009]

As a baseline optical catalog, maxBCG also anchors later systematic and methodological comparisons:
- **Miscentering & Orientation Bias:** Miscentering in maxBCG boosts satellite velocity dispersions by $\sqrt{2}$ relative to a stationary BCG and requires explicit modeling in lensing mass fits, consistent with broader weak-lensing studies of X-ray groups showing that ignoring miscentering biases stacked halo masses low by $5\text{--}30\%$.[^johnston-2007][^rozo-2009][^george-2012] Conversely, **optical cluster selection bias** (`concepts/optical-selection-bias`, candidate) from prolate haloes aligned along the line of sight ($q \sim 1.1$) overestimates stacked spherical weak-lensing masses by $3\text{--}6\%$, a bias that was subdominant to statistical uncertainties in SDSS maxBCG cosmology constraints but becomes significant in larger surveys such as the **Dark Energy Survey (DES)** (`entities/des`, candidate).[^dietrich-2014]
- **Richness Benchmarks & Mock Calibration:** On an X-ray flux-selected sample of 39 HECS clusters ($0.10 < z \lesssim 0.22$) with caustic masses, maxBCG richness exhibits a total mass scatter of $0.26\ \mathrm{dex}$ with $\sim 40\%$ of the sample unmatched, motivating tighter self-consistent aperture richnesses ($0.16 \pm 0.02\ \mathrm{dex}$) and next-generation photometric cluster finders such as **redMaPPer** (`entities/redmapper`, candidate), **WaZP** (`entities/wazp`, candidate), and **AMICO** (`entities/amico`, candidate).[^andreon-2015][^dietrich-2014][^aguena-2021][^bellagamba-2018] Meanwhile, clustering forecasts for DES-like ($5{,}000\ \mathrm{deg}^2$) and LSST/Euclid-like ($20{,}000\ \mathrm{deg}^2$) surveys still adopt log-normal mass-richness relations calibrated on maxBCG $N_{200}$ to populate simulated dark matter halos, while **cluster cosmology** (`concepts/cluster-cosmology`, candidate) analyses across wavelengths—including **Planck** (`entities/planck`, candidate) Sunyaev-Zel'dovich cluster counts—continue to confront mass-observable calibration as a dominant systematic.[^campa-2017][^planck-2014b]

## Related

- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — Parent imaging survey providing the $7500\ \mathrm{deg}^2$ footprint and galaxy photometry for the maxBCG catalog.[^johnston-2007][^rozo-2009]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate), **WaZP** (`entities/wazp`, candidate), and **AMICO** (`entities/amico`, candidate) — Subsequent photometric cluster finders applied to surveys such as **Dark Energy Survey (DES)** (`entities/des`, candidate) and **DES Year 1** (`entities/des-y1`, candidate).[^dietrich-2014][^aguena-2021][^bellagamba-2018]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — Primary scaling relation calibrated on maxBCG $N_{200}$ via weak lensing and X-ray data, and used to populate simulated halos in clustering forecasts.[^johnston-2007][^rozo-2009][^campa-2017]
- **Weak Lensing $\Delta\Sigma$** (`concepts/weak-lensing-deltasigma`, candidate) — Stacked tangential shear observable used to calibrate maxBCG mean halo masses $M_{200}(N_{200})$ (see also [Weak Lensing Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md)).[^johnston-2007]
- **Cluster Miscentering** (`concepts/miscentering`, candidate) — Offset between identified BCGs and halo gravitational potential centers modeled in maxBCG weak-lensing and velocity-dispersion analyses (see also [Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md)).[^johnston-2007][^rozo-2009][^george-2012]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Line-of-sight halo orientation bias affecting stacked weak-lensing masses of optically selected clusters (see also [Optical Selection Bias Biases Mass-Richness Relation](../relationships/optical-selection-bias-biases-mass-richness-relation.md)).[^dietrich-2014]
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — Derived at $z = 0.23$ from maxBCG cluster counts and $P(M|N_{200})$ in agreement with WMAP5 cosmology.[^rozo-2009]

## Source History

- [aguena-2021](../sources/aguena-2021.md) — Presents the (2+1)D wavelet cluster finder **WaZP** (`entities/wazp`, candidate) on **DES Year 1** (`entities/des-y1`, candidate) data, benchmarking optical cluster detection against **redMaPPer** (`entities/redmapper`, candidate) and SPT-SZ.[^aguena-2021]
- [campa-2017](../sources/campa-2017.md) — Calibrates a log-normal mass-richness relation on maxBCG ($N_{200}$) to populate simulated halos in a $5{,}000\ \mathrm{deg}^2$ light-cone and forecast linear-bias constraints on $\sigma_{\ln M}$.[^campa-2017]
- [bellagamba-2018](../sources/bellagamba-2018.md) — Introduces the **AMICO** (`entities/amico`, candidate) optimal matched-filter photometric cluster finder with iterative probabilistic membership cleaning.[^bellagamba-2018]
- [andreon-2015](../sources/andreon-2015.md) — Compares an iterative self-consistent aperture richness estimator ($0.16 \pm 0.02\ \mathrm{dex}$ total mass scatter) against maxBCG richness ($0.26\ \mathrm{dex}$ scatter, $\sim 40\%$ unmatched) on 39 HECS clusters.[^andreon-2015]
- [dietrich-2014](../sources/dietrich-2014.md) — Quantifies the $3\text{--}6\%$ stacked weak-lensing mass overestimation from optical orientation bias ($q \sim 1.1$) and notes it was subdominant to statistical errors in SDSS maxBCG cosmology constraints.[^dietrich-2014]
- [planck-2014b](../sources/planck-2014b.md) — Derives cosmological constraints from 189 Planck Sunyaev-Zel'dovich clusters and highlights the dominance of mass-observable calibration systematics.[^planck-2014b]
- [george-2012](../sources/george-2012.md) — Tests eight halo-centering proxies in 129 COSMOS X-ray groups with HST weak lensing, showing that ignoring miscentering biases stacked halo masses low by $5\text{--}30\%$.[^george-2012]
- [rozo-2009](../sources/rozo-2009.md) — Constrains $\sigma_{\ln M|N_{200}} = 0.45^{+0.20}_{-0.18}$ ($95\%$ CL) and $r_{L,M|N} \ge 0.85$ for the public $\sim 14{,}000$-cluster maxBCG catalog ($z \in [0.1, 0.3]$) and derives the $z = 0.23$ halo mass function.[^rozo-2009]
- [johnston-2007](../sources/johnston-2007.md) — Models stacked SDSS maxBCG weak-lensing profiles across $\sim 130{,}000$ groups and clusters—including BCG miscentering, non-linear shear, and 2-halo terms—to calibrate $M_{200}(N_{200})$ and $M_{200}(L_{200})$ to $\sim 13\%$ precision.[^johnston-2007]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^andreon-2015]: Making the observational parsimonious richness a working mass proxy. S. Andreon. 2015.
[^bellagamba-2018]: AMICO: optimized detection of galaxy clusters in photometric surveys. Bellagamba, Fabio. 2018.
[^campa-2017]: Measuring the Scatter of the Mass-Richness Relation in Galaxy Clusters in Photometric Imaging Surveys by Means of Their Correlation Function. Campa, Julia. 2017.
[^dietrich-2014]: Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses. Dietrich, Jörg P. 2014.
[^george-2012]: Galaxies in X-ray Groups. II. A Weak Lensing Study of Halo Centering. Matthew R. George. 2012.
[^johnston-2007]: Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation. Johnston, David E. 2007.
[^planck-2014b]: Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts. Planck Collaboration. 2014.
[^rozo-2009]: Constraining the Scatter in the Mass-richness Relation of maxBCG Clusters with Weak Lensing and X-ray Data. Rozo, Eduardo. 2009.
