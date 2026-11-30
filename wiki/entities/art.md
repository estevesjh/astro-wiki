---
type: Entity
title: "Adaptive Refinement Tree (ART)"
description: "Eulerian adaptive mesh refinement cosmological N-body and gasdynamics simulation code used to produce major dark matter halo boxes and hydrodynamical galaxy cluster suites."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:24:48Z }
sources:
  - id: "allgood-2006"
    resource: "../sources/allgood-2006.md"
    title: "The shape of dark matter haloes: dependence on mass, redshift, radius and formation"
    author: "human:parbox-t-textwidth-brandon-allgood"
    last_modified: 2006-01-01T00:00:00Z
  - id: "becker-2011"
    resource: "../sources/becker-2011.md"
    title: "On the Accuracy of Weak-lensing Cluster Mass Reconstructions"
    author: "human:becker-matthew-r"
    last_modified: 2011-01-01T00:00:00Z
  - id: "behroozi-2019"
    resource: "../sources/behroozi-2019.md"
    title: "UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10"
    author: "human:behroozi-peter"
    last_modified: 2019-01-01T00:00:00Z
  - id: "conroy-2006"
    resource: "../sources/conroy-2006.md"
    title: "Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time"
    author: "human:conroy-charlie"
    last_modified: 2006-01-01T00:00:00Z
  - id: "gruen-2015"
    resource: "../sources/gruen-2015.md"
    title: "Cosmic variance of the galaxy cluster weak lensing signal"
    author: "human:gruen-d"
    last_modified: 2015-01-01T00:00:00Z
  - id: "hearin-2016"
    resource: "../sources/hearin-2016.md"
    title: "On the physical origin of galactic conformity"
    author: "human:hearin-andrew-p"
    last_modified: 2016-01-01T00:00:00Z
  - id: "hu-2003"
    resource: "../sources/hu-2003.md"
    title: "Sample Variance Considerations for Cluster Surveys"
    author: "human:hu-wayne"
    last_modified: 2003-01-01T00:00:00Z
  - id: "kravtsov-2004"
    resource: "../sources/kravtsov-2004.md"
    title: "The Dark Side of the Halo Occupation Distribution"
    author: "human:kravtsov-andrey-v"
    last_modified: 2004-01-01T00:00:00Z
  - id: "kravtsov-2006"
    resource: "../sources/kravtsov-2006.md"
    title: "A New Robust Low-Scatter X-Ray Mass Indicator for Clusters of Galaxies"
    author: "human:kravtsov-andrey-v"
    last_modified: 2006-01-01T00:00:00Z
  - id: "meneghetti-2014"
    resource: "../sources/meneghetti-2014.md"
    title: "The MUSIC of CLASH: predictions on the concentration-mass relation"
    author: "human:m-meneghetti"
    last_modified: 2014-01-01T00:00:00Z
  - id: "nagai-2007"
    resource: "../sources/nagai-2007.md"
    title: "Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium"
    author: "human:nagai-daisuke"
    last_modified: 2007-01-01T00:00:00Z
  - id: "tinker-2008"
    resource: "../sources/tinker-2008.md"
    title: "Toward a Halo Mass Function for Precision Cosmology: The Limits of Universality"
    author: "human:tinker-jeremy"
    last_modified: 2008-01-01T00:00:00Z
  - id: "tinker-2010"
    resource: "../sources/tinker-2010.md"
    title: "The Large-scale Bias of Dark Matter Halos: Numerical Calibration and Model Tests"
    author: "human:tinker-jeremy-l"
    last_modified: 2010-01-01T00:00:00Z
---

# Adaptive Refinement Tree (ART)

## Overview
The **Adaptive Refinement Tree (ART)** is an Eulerian adaptive mesh refinement (AMR) cosmological $N$-body and gasdynamics simulation code used across both collisionless structure-formation studies and hydrodynamical galaxy cluster simulations.[^nagai-2007][^tinker-2008][^tinker-2010] In dissipationless dark-matter-only mode, ART has evolved foundational cosmological boxes ranging from high-resolution galaxy-scale volumes (`L80`, `L120`, `L200`, `L250`) to gigaparsec-scale cluster volumes (`L1000W`), as well as major community simulations including [Bolshoi](../entities/bolshoi.md), *Bolshoi-Planck*, and [MultiDark](../entities/multidark.md).[^allgood-2006][^tinker-2008][^meneghetti-2014][^hearin-2016][^behroozi-2019]

In Eulerian $N$-body plus gasdynamics mode, ART couples gravitational dynamics with adaptive-mesh hydrodynamics and subgrid galaxy-formation physics—including metallicity-dependent radiative cooling and UV background heating tabulated with **Cloudy** (`entities/cloudy`, candidate), star formation, metal enrichment, and supernova thermal feedback—allowing direct comparisons between matched non-radiative and radiative ("cooling+SF") cluster runs.[^kravtsov-2006][^nagai-2007] Across its dark-matter and hydrodynamical applications, ART outputs have been analyzed with halo and subhalo finders such as **Bound Density Maxima (BDM)** (`entities/bdm`, candidate), [Rockstar](../entities/rockstar.md), [Consistent Trees](../entities/consistent-trees.md), and spherical-overdensity (SO) algorithms.[^kravtsov-2004][^tinker-2008][^becker-2011][^behroozi-2019]

## Key Facts
- **Subtype:** code[^tinker-2008][^nagai-2007]
- **Domain:** Cosmological $N$-body simulations, halo statistics, and galaxy cluster astrophysics[^hu-2003][^nagai-2007][^behroozi-2019]
- **Key Specifications:** Uses an Eulerian adaptive mesh refinement (AMR) grid architecture.[^nagai-2007][^tinker-2010] In radiative cluster simulations of 16 systems ($M_{\mathrm{vir}} \approx 7 \times 10^{13}\text{--}2 \times 10^{15}\,h^{-1}\,M_\odot$), runs employ a $128^3$ base grid with 8 refinement levels alongside **Cloudy** (`entities/cloudy`, candidate) cooling/heating tables, star formation, and supernova feedback.[^kravtsov-2006][^nagai-2007] In dissipationless runs, ART spans volumes from $80\text{--}250\,h^{-1}\,\mathrm{Mpc}$ up to $1\,h^{-1}\,\mathrm{Gpc}$ (**L1000W** (`entities/l1000w`, candidate) with $1024^3$ particles and $30\,h^{-1}\,\mathrm{kpc}$ resolution; [MultiDark](../entities/multidark.md) with $2048^3$ particles) and high-resolution $250\,h^{-1}\,\mathrm{Mpc}$ boxes ([Bolshoi](../entities/bolshoi.md) and *Bolshoi-Planck* with $2048^3$ particles and $1\,h^{-1}\,\mathrm{kpc}$ force resolution).[^tinker-2010][^meneghetti-2014][^gruen-2015][^hearin-2016][^behroozi-2019]

## Relevance
ART simulations serve as a core numerical backbone for halo statistics, cluster weak-lensing systematics, X-ray mass calibration, and galaxy–halo modeling across the literature in this wiki.[^hu-2003][^kravtsov-2006][^tinker-2008][^becker-2011][^behroozi-2019] Together with [GADGET2](../entities/gadget2.md) and **HOT** (`entities/hot`, candidate), six ART boxes (`L250`, `L120`, `L80`, `L1000W`, `L120W`, `L80W`) calibrated the spherical-overdensity [Halo Mass Function](../concepts/halo-mass-function.md) to $\le 5\%$ precision over $z \lesssim 2.5$ and calibrated a $\Delta$-adaptable large-scale halo bias fitting function across six decades in mass, building on earlier high-mass bias tests in a $512\,h^{-1}\,\mathrm{Mpc}$, $\Omega_m = 0.15$ ART box.[^hu-2003][^tinker-2008][^tinker-2010]

For cluster weak-lensing [Cluster Cosmology](../concepts/cluster-cosmology.md), Born-approximation convergence and shear maps from the $1\,h^{-1}\,\mathrm{Gpc}$ **L1000W** (`entities/l1000w`, candidate) ART simulation quantified the $\approx 5\text{--}10\%$ bias and $\approx 20\text{--}30\%$ intrinsic scatter in individual cluster [NFW Profile](../concepts/nfw-profile.md) mass reconstructions and calibrated semi-analytical models of intrinsic profile [Covariance Estimation](../concepts/covariance-estimation.md).[^becker-2011][^gruen-2015] The ART-evolved [MultiDark](../entities/multidark.md) box also supplied 1419 massive halos for **MUSIC-2** (`entities/music-2`, candidate) hydrodynamical re-simulations predicting the [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) and selection biases of [CLASH](../entities/clash.md) clusters.[^meneghetti-2014]

In galaxy-evolution and X-ray cluster studies, dissipationless ART runs underpinned the central-plus-satellite decomposition of the [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md), unified dark matter halo shape scalings with $M_{\mathrm{vir}}/M_*(z, \sigma_8)$, established subhalo abundance matching using $V_{\mathrm{max}}^{\mathrm{acc}}$ from $z \sim 5$ to $z \sim 0$, linked large-scale halo mass accretion rate correlations to 2-halo galactic conformity ([Assembly Bias](../concepts/assembly-bias.md)), and generated the 180-snapshot *Bolshoi-Planck* merger trees powering **UniverseMachine** (`entities/universemachine`, candidate) over $0 < z < 10$.[^kravtsov-2004][^allgood-2006][^conroy-2006][^hearin-2016][^behroozi-2019] Hydrodynamical ART cluster suites further benchmarked intracluster medium thermodynamics against [Chandra](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), and [ROSAT](../entities/rosat.md) observations and established $Y_{\mathrm{X}} \equiv M_{\mathrm{g}} T_{\mathrm{X}}$ as a low-scatter ($5\text{--}7\%$) X-ray mass proxy.[^kravtsov-2006][^nagai-2007]

## Related
- [Bolshoi](../entities/bolshoi.md) — $250\,h^{-1}\,\mathrm{Mpc}$, $2048^3$-particle simulation (and *Bolshoi-Planck*) run with ART[^hearin-2016][^behroozi-2019]
- [MultiDark](../entities/multidark.md) — $(1\,h^{-1}\,\mathrm{Gpc})^3$, $2048^3$-particle parent dark-matter simulation run with ART[^meneghetti-2014]
- **L1000W** (`entities/l1000w`, candidate) — $1\,h^{-1}\,\mathrm{Gpc}$, $1024^3$-particle ART box used for halo statistics and cluster weak-lensing systematics[^tinker-2008][^becker-2011][^gruen-2015]
- [GADGET2](../entities/gadget2.md) — TreePM $N$-body/SPH code paired with ART in halo mass function and bias calibration suites[^tinker-2008][^tinker-2010]
- **HOT** (`entities/hot`, candidate) — Hashed Oct-Tree $N$-body code paired with ART in the 15-simulation halo mass function and bias suite[^tinker-2008][^tinker-2010]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder applied to ART [Bolshoi](../entities/bolshoi.md) and *Bolshoi-Planck* outputs[^hearin-2016][^behroozi-2019]
- [Consistent Trees](../entities/consistent-trees.md) — Merger tree builder applied to ART [Bolshoi](../entities/bolshoi.md) and *Bolshoi-Planck* halo catalogs[^hearin-2016][^behroozi-2019]
- **Bound Density Maxima (BDM)** (`entities/bdm`, candidate) — Halo and subhalo finder used on dissipationless ART simulations[^kravtsov-2004][^allgood-2006][^conroy-2006]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Spherical-overdensity mass function calibrated to $\le 5\%$ precision using ART and companion runs[^tinker-2008]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Central and satellite occupation decomposition established with ART subhalo catalogs[^kravtsov-2004]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Cluster $c\text{--}M$ predictions built on **MUSIC-2** (`entities/music-2`, candidate) zoom-ins from ART [MultiDark](../entities/multidark.md)[^meneghetti-2014]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Sample variance, weak-lensing mass bias/covariance, and X-ray $Y_{\mathrm{X}}$ studies enabled by ART suites[^hu-2003][^kravtsov-2006][^becker-2011][^gruen-2015]

## Source History
- [behroozi-2019](../sources/behroozi-2019.md) — Used ART to run the *Bolshoi-Planck* simulation ($250\,h^{-1}\,\mathrm{Mpc}$, $2048^3$ particles, 180 snapshots) providing merger trees for **UniverseMachine** (`entities/universemachine`, candidate) over $0 < z < 10$.[^behroozi-2019]
- [hearin-2016](../sources/hearin-2016.md) — Used the ART-generated [Bolshoi](../entities/bolshoi.md) simulation ($250\,h^{-1}\,\mathrm{Mpc}$, $2048^3$ particles) to demonstrate large-scale halo mass accretion rate correlations underlying 2-halo galactic conformity.[^hearin-2016]
- [gruen-2015](../sources/gruen-2015.md) — Analyzed nearly 15,000 halos and Born-approximation convergence maps at $z = 0.24533$ from the ART **L1000W** (`entities/l1000w`, candidate) simulation to calibrate intrinsic cluster weak-lensing profile covariance.[^gruen-2015]
- [meneghetti-2014](../sources/meneghetti-2014.md) — Used ART to evolve the parent $(1\,h^{-1}\,\mathrm{Gpc})^3$, $2048^3$-particle [MultiDark](../entities/multidark.md) simulation supplying 1419 **MUSIC-2** (`entities/music-2`, candidate) cluster halos for [CLASH](../entities/clash.md) concentration-mass predictions.[^meneghetti-2014]
- [becker-2011](../sources/becker-2011.md) — Analyzed $\approx 10^4$ cluster-sized halos at $z = 0.25$ and $z = 0.50$ in the ART **L1000W** (`entities/l1000w`, candidate) simulation to quantify weak-lensing mass bias ($\approx 5\text{--}10\%$) and scatter ($\approx 20\text{--}30\%$).[^becker-2011]
- [tinker-2010](../sources/tinker-2010.md) — Included six ART simulations (`L250`, `L120`, `L80`, `L1000W`, `L120W`, `L80W`) in a 15-simulation suite calibrating spherical-overdensity large-scale halo bias across six decades in mass.[^tinker-2010]
- [tinker-2008](../sources/tinker-2008.md) — Included six ART simulations (`L250`, `L120`, `L80` in WMAP1; `L1000W`, `L120W`, `L80W` in WMAP3) to calibrate the spherical-overdensity halo mass function to $\le 5\%$ precision out to $z \lesssim 2.5$.[^tinker-2008]
- [nagai-2007](../sources/nagai-2007.md) — Ran matched non-radiative and radiative ("cooling+SF") Eulerian AMR simulations of 16 galaxy clusters with ART to compare ICM thermodynamics against [Chandra](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), and [ROSAT](../entities/rosat.md) observations.[^nagai-2007]
- [allgood-2006](../sources/allgood-2006.md) — Ran six dissipationless $\Lambda$CDM simulations ($\text{L80}_{0.75}$, $\text{L80}_{0.9a}$, $\text{L80}_{0.9b}$, $\text{L200}_{0.9}$, $\text{L120}_{0.9}$, and $\text{L120}_{0.9r}$) with ART to quantify 3D halo shapes across $z = 0\text{--}3$.[^allgood-2006]
- [conroy-2006](../sources/conroy-2006.md) — Used ART `L80` and `L120` dissipationless simulations to test non-parametric subhalo abundance matching ($V_{\mathrm{max}}^{\mathrm{acc}}$) against [SDSS](../entities/sdss.md) and [DEEP2](../entities/deep2.md) clustering.[^conroy-2006]
- [kravtsov-2006](../sources/kravtsov-2006.md) — Simulated 16 galaxy clusters with Eulerian AMR $N$-body plus gasdynamics in ART ($128^3$ base grid, 8 refinement levels, cooling, star formation, and SN feedback) to introduce and validate the $Y_{\mathrm{X}} = M_{\mathrm{g}} T_{\mathrm{X}}$ mass proxy.[^kravtsov-2006]
- [kravtsov-2004](../sources/kravtsov-2004.md) — Ran the $\Lambda\mathrm{CDM}_{60}$ and $\Lambda\mathrm{CDM}_{80}$ dissipationless simulations with ART to separate the halo occupation distribution into central and Poisson satellite components.[^kravtsov-2004]
- [hu-2003](../sources/hu-2003.md) — Used a $256^3$-particle, $512\,h^{-1}\,\mathrm{Mpc}$ ($\Omega_m = 0.15$) ART simulation to test the halo mass function and linear bias at $M > 20 M_*$ alongside the **Hubble Volume** (`entities/hubble-volume`, candidate) simulations.[^hu-2003]

[^allgood-2006]: The shape of dark matter haloes: dependence on mass, redshift, radius and formation. human:parbox-t-textwidth-brandon-allgood. 2006.
[^becker-2011]: On the Accuracy of Weak-lensing Cluster Mass Reconstructions. human:becker-matthew-r. 2011.
[^behroozi-2019]: UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10. human:behroozi-peter. 2019.
[^conroy-2006]: Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time. human:conroy-charlie. 2006.
[^gruen-2015]: Cosmic variance of the galaxy cluster weak lensing signal. human:gruen-d. 2015.
[^hearin-2016]: On the physical origin of galactic conformity. human:hearin-andrew-p. 2016.
[^hu-2003]: Sample Variance Considerations for Cluster Surveys. human:hu-wayne. 2003.
[^kravtsov-2004]: The Dark Side of the Halo Occupation Distribution. human:kravtsov-andrey-v. 2004.
[^kravtsov-2006]: A New Robust Low-Scatter X-Ray Mass Indicator for Clusters of Galaxies. human:kravtsov-andrey-v. 2006.
[^meneghetti-2014]: The MUSIC of CLASH: predictions on the concentration-mass relation. human:m-meneghetti. 2014.
[^nagai-2007]: Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium. human:nagai-daisuke. 2007.
[^tinker-2008]: Toward a Halo Mass Function for Precision Cosmology: The Limits of Universality. human:tinker-jeremy. 2008.
[^tinker-2010]: The Large-scale Bias of Dark Matter Halos: Numerical Calibration and Model Tests. human:tinker-jeremy-l. 2010.
