---
type: Entity
title: "Local Cluster Substructure Survey (LoCuSS)"
description: "A multiwavelength survey of X-ray-luminous galaxy clusters at 0.15 < z < 0.30 combining Subaru weak lensing, X-ray, Sunyaev-Zel'dovich, and optical/infrared data to calibrate cluster scaling relations and galaxy evolution."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:02Z }
sources:
  - id: "farahi-2019"
    resource: "../sources/farahi-2019.md"
    title: "Mass variance from archival X-ray properties of Dark Energy Survey Year-1 galaxy clusters"
    author: "human:farahi-a"
    last_modified: 2019-01-01T00:00:00Z
  - id: "haines-2015"
    resource: "../sources/haines-2015.md"
    title: "LoCuSS: The Slow Quenching of Star Formation in Cluster Galaxies and the Need for Pre-processing"
    author: "human:haines-c-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "mulroy-2019"
    resource: "../sources/mulroy-2019.md"
    title: "LoCuSS: Scaling relations between galaxy cluster mass, gas, and stellar content"
    author: "human:sarah-l-mulroy"
    last_modified: 2019-01-01T00:00:00Z
  - id: "palmese-2020"
    resource: "../sources/palmese-2020.md"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "textsc-okabe-2010"
    resource: "../sources/textsc-okabe-2010.md"
    title: "LoCuSS: Subaru Weak Lensing Study of 30 Galaxy Clusters"
    author: "human:nobuhiro-textsc-okabe"
    last_modified: 2010-01-01T00:00:00Z
---

# Local Cluster Substructure Survey (LoCuSS)

## Overview
The Local Cluster Substructure Survey (LoCuSS) is a multiwavelength observational program targeting X-ray-luminous galaxy clusters at $0.15 \lesssim z \le 0.30$ selected from the [ROSAT All-Sky Survey (RASS)](../entities/rass.md) (including the BCS, eBCS, and REFLEX catalogs) without selection on cluster morphology or dynamical state.[^mulroy-2019][^haines-2015][^textsc-okabe-2010] By combining wide-field [Subaru Telescope](../entities/subaru.md)/Suprime-Cam weak gravitational lensing observations with X-ray, Sunyaev-Zel'dovich (SZ), optical, near-infrared, ultraviolet, and spectroscopic datasets, LoCuSS provides an unbiased baseline for testing cold dark matter (CDM) halo structure, calibrating mass–observable scaling relations and property covariances, and tracing environmental galaxy evolution out to the cluster outskirts.[^mulroy-2019][^haines-2015][^textsc-okabe-2010]

Across the papers in this wiki, LoCuSS appears both through direct survey analyses—covering 30-cluster weak-lensing and galaxy-quenching samples as well as the 41-cluster "High-$L_X$" scaling-relation sample—and as a key external calibration dataset supplying multiwavelength property correlation priors for optical [Cluster Cosmology](../concepts/cluster-cosmology.md) studies.[^palmese-2020][^farahi-2019][^mulroy-2019][^haines-2015][^textsc-okabe-2010]

## Key Facts
- **Subtype:** survey[^mulroy-2019][^haines-2015][^textsc-okabe-2010]
- **Domain:** cluster-cosmology[^mulroy-2019][^textsc-okabe-2010]
- **Target Selection:** RASS-selected X-ray-luminous clusters blind to morphology or dynamical state, with $L_X[0.1\text{--}2.4\ \mathrm{keV}] \gtrsim 2\times 10^{44}\ \mathrm{erg\ s^{-1}}$ in the 30-cluster Subaru weak-lensing study[^textsc-okabe-2010] and $n_H < 7 \times 10^{20}\,\mathrm{cm}^{-2}$, $-25^\circ < \delta < +65^\circ$, $L_{X,\mathrm{RASS}} E(z)^{-1} > 4.4 \times 10^{44}\,\mathrm{erg\,s^{-1}}$ ($0.15 < z \le 0.24$), and $L_{X,\mathrm{RASS}} E(z)^{-1} > 7.0 \times 10^{44}\,\mathrm{erg\,s^{-1}}$ ($0.24 < z < 0.30$) in the 41-cluster "High-$L_X$" sample ($\langle z \rangle = 0.22$).[^mulroy-2019]
- **Mass Range:** In the 30-cluster galaxy-evolution sample, $M_{500}$ spans $1.613 \times 10^{14}\,M_\odot$ (ZwCl0104.4+0048) to $14.73 \times 10^{14}\,M_\odot$ (Abell 1835), with velocity dispersions $\sigma_\nu$ from $671^{+50}_{-48}\,\mathrm{km\,s^{-1}}$ to $1541^{+46}_{-46}\,\mathrm{km\,s^{-1}}$ (for $\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^haines-2015]
- **Multiwavelength Datasets:** [Subaru Telescope](../entities/subaru.md)/Suprime-Cam ($27'\times 34'$ field of view) weak lensing and optical imaging; [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) X-ray properties ($L_X$, $T_X$, $M_{\rm gas}$, $Y_X$); SZA and [Planck](../entities/planck.md) SZ measurements ($Y_{\rm SZA}$, $Y_{\rm Pl}$); UKIRT and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) optical/near-infrared observables ($L_{\rm BCG}$, $L_K$, optical richness); and [Spitzer Space Telescope](../entities/spitzer.md)/MIPS $24\,\mu\mathrm{m}$, *GALEX* NUV, and MMT/Hectospec spectroscopy from the Arizona Cluster Redshift Survey (ACReS).[^mulroy-2019][^haines-2015][^textsc-okabe-2010]

## Relevance
- **Halo Mass Profiles and Concentration:** Using [Subaru Telescope](../entities/subaru.md)/Suprime-Cam imaging of 30 LoCuSS clusters at $0.15 \le z \le 0.3$ (plus ZwCl0740.4+1740 at $z = 0.1114$), stacked weak-lensing tangential distortion profiles reject singular isothermal sphere (SIS) models at $6\sigma$ for $M_{\rm vir} < 6\times 10^{14}\,h^{-1}M_\odot$ and $11\sigma$ for $M_{\rm vir} > 6\times 10^{14}\,h^{-1}M_\odot$ in favor of **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) fits, yield an inverse mass–concentration relation $c_{\rm vir}(M_{\rm vir}) = 8.75^{+4.13}_{-2.89} \times (M_{\rm vir} / 10^{14}\,h^{-1} M_\odot)^{\alpha}$ ($\alpha \approx -0.40 \pm 0.19$), and identify $\Delta \simeq 500\text{--}2000$ as optimal for minimizing weak-lensing mass uncertainties.[^textsc-okabe-2010]
- **Multiwavelength Scaling Relations:** Hierarchical Bayesian modeling of 41 "High-$L_X$" LoCuSS clusters calibrated against Subaru weak-lensing $M_{500}$ (explicitly accounting for the RASS $L_{X,\mathrm{RASS}}$ selection function and property covariance) shows that all gas-probing scaling relations are slightly shallower than self-similar predictions ($1\text{--}2\sigma$), identifies $K$-band luminosity ($L_K$) as having the lowest intrinsic scatter (95th percentile $0.16$), and finds that the stellar fraction decreases with halo mass with a modest dependence on central entropy.[^mulroy-2019]
- **External Covariance Priors for Optical Cluster Surveys:** LoCuSS multiwavelength property correlation priors—specifically the richness–temperature covariance at fixed halo mass—are combined with Evrard et al. (2014) lognormal population modeling and Weighing the Giants $T_X$–$M$ constraints to infer total-mass scatter in [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters, yielding $\sigma_{\ln M|\lambda} = 0.30 \pm 0.04\,_{\rm (stat)} \pm 0.09\,_{\rm (sys)}$ at $\lambda_{\rm RM} \approx 70$[^farahi-2019] and constraining the scatter $\sigma_{\ln M|\mu_\star}$ of the stellar-mass proxy $\mu_\star$.[^palmese-2020]
- **Galaxy Quenching and Pre-processing:** Wide-field star-formation and spectroscopic profiles out to $2\text{--}3\,r_{200}$ across 30 LoCuSS clusters, compared with cluster orbits in the **Millennium Simulation** (`entities/millennium`, candidate), demonstrate slow star-formation quenching on a timescale $t_Q = 1.73 \pm 0.25\,\mathrm{Gyr}$ and pre-processing in infalling groups ($f_{SF}(r)$ remaining $20\text{--}30\%$ below the coeval field at $3\,r_{200}$ or $5\,r_{500}$).[^haines-2015]

## Related
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — parent X-ray catalog providing the LoCuSS luminosity selection function[^mulroy-2019][^textsc-okabe-2010]
- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam wide-field imaging used for LoCuSS weak-lensing mass measurements[^mulroy-2019][^textsc-okabe-2010]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray measurements ($L_X$, $T_X$, $M_{\rm gas}$, $Y_X$) in the High-$L_X$ scaling analysis[^mulroy-2019]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray measurements ($L_X$, $T_X$, $M_{\rm gas}$, $Y_X$) in the High-$L_X$ scaling analysis[^mulroy-2019]
- [Planck](../entities/planck.md) — SZ observable $Y_{\rm Pl}$ calibrated within the High-$L_X$ sample[^mulroy-2019]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical imaging contributing to optical richness and BCG observables in High-$L_X$[^mulroy-2019]
- [Spitzer Space Telescope](../entities/spitzer.md) — MIPS $24\,\mu\mathrm{m}$ imaging tracing obscured star formation out to $2\text{--}3\,r_{200}$[^haines-2015]
- [DES Year 1](../entities/des-y1.md) — wide-field survey whose [redMaPPer](../entities/redmapper.md) and $\mu_\star$ mass-scatter inferences adopt LoCuSS correlation priors[^palmese-2020][^farahi-2019]
- **Millennium Simulation** (`entities/millennium`, candidate) — $N$-body orbits compared with LoCuSS kinematics and star-forming radial profiles[^haines-2015]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — simultaneous calibration of 10 gas and stellar observables against Subaru weak-lensing masses[^mulroy-2019]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — optical richness scaling and fixed-mass $T_X$–$\lambda_{\rm RM}$ covariance priors[^palmese-2020][^farahi-2019][^mulroy-2019]
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness calibrated in High-$L_X$ and conditioned via LoCuSS priors in DES Y1[^farahi-2019][^mulroy-2019]
- **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) — halo density profile tested against SIS using stacked LoCuSS lensing profiles[^textsc-okabe-2010]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — slow quenching and group pre-processing measured across 30 LoCuSS clusters[^haines-2015]

## Source History
- [textsc-okabe-2010](../sources/textsc-okabe-2010.md) — presented Subaru/Suprime-Cam weak-lensing mass and concentration measurements for 30 X-ray-luminous LoCuSS clusters at $0.15 \le z \le 0.3$, rejecting SIS profiles in stacked fits and constraining $c_{\rm vir}(M_{\rm vir})$[^textsc-okabe-2010]
- [haines-2015](../sources/haines-2015.md) — combined *Spitzer* $24\,\mu\mathrm{m}$, *GALEX* NUV, and ACReS spectroscopy for 30 LoCuSS clusters with Millennium orbits to establish slow quenching ($t_Q = 1.73 \pm 0.25\,\mathrm{Gyr}$) and pre-processing[^haines-2015]
- [mulroy-2019](../sources/mulroy-2019.md) — performed hierarchical Bayesian calibration of 10 multiwavelength gas and stellar scaling relations against Subaru weak-lensing masses for 41 "High-$L_X$" LoCuSS clusters[^mulroy-2019]
- [farahi-2019](../sources/farahi-2019.md) — incorporated LoCuSS richness–temperature fixed-mass covariance priors into Evrard et al. (2014) lognormal modeling to constrain $\sigma_{\ln M|\lambda}$ for DES Y1 redMaPPer clusters[^farahi-2019]
- [palmese-2020](../sources/palmese-2020.md) — used LoCuSS multiwavelength correlation priors alongside Weighing the Giants $T_X$–$M$ constraints to infer the halo mass scatter $\sigma_{\ln M|\mu_\star}$ of DES Y1 redMaPPer clusters[^palmese-2020]

[^farahi-2019]: Mass variance from archival X-ray properties of Dark Energy Survey Year-1 galaxy clusters. human:farahi-a. 2019.
[^haines-2015]: LoCuSS: The Slow Quenching of Star Formation in Cluster Galaxies and the Need for Pre-processing. human:haines-c-p. 2015.
[^mulroy-2019]: LoCuSS: Scaling relations between galaxy cluster mass, gas, and stellar content. human:sarah-l-mulroy. 2019.
[^palmese-2020]: Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters. human:palmese-a. 2020.
[^textsc-okabe-2010]: LoCuSS: Subaru Weak Lensing Study of 30 Galaxy Clusters. human:nobuhiro-textsc-okabe. 2010.
