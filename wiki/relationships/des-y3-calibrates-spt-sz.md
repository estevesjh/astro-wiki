---
type: Relationship
title: "DES Y3 Weak Lensing Calibrates SPT SZ Clusters"
description: "DES Year 3 weak-lensing shear measurements and optical confirmation calibrate the masses, redshifts, and purity of SPT-SZ and SPTpol thermal Sunyaev-Zel'dovich-selected galaxy clusters."
tags: ["relationship", "calibrates"]
relation: "calibrates"
between: ["entities/des-y3", "entities/spt-sz"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:26Z }
sources:
  - id: "singh-2025"
    resource: "../sources/singh-2025.md"
    title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
    author: "human:singh-a"
    last_modified: 2025-01-01T00:00:00Z
  - id: "vogt-2025"
    resource: "../sources/vogt-2025.md"
    title: "Constraints on <inline-formula><mml:math><mml:mrow><mml:mi>f</mml:mi><mml:mo>(</mml:mo><mml:mi>R</mml:mi><mml:mo>)</mml:mo></mml:mrow></mml:math></inline-formula> gravity from thermal-Sunyaev-Zel'dovich-effect-selected SPT galaxy clusters and weak lensing mass calibration from DES and HST"
    author: "human:vogt-s-m-l"
    last_modified: 2025-01-01T00:00:00Z
  - id: "vogt-2026"
    resource: "../sources/vogt-2026.md"
    title: "Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from <inline-formula><mml:math><mml:mi>P</mml:mi><mml:mi>l</mml:mi><mml:mi>a</mml:mi><mml:mi>n</mml:mi><mml:mi>c</mml:mi><mml:mi>k</mml:mi></mml:math></inline-formula> PR4 CMB anisotropies"
    author: "human:vogt-s-m-l"
    last_modified: 2026-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
---

# DES Y3 Weak Lensing Calibrates SPT SZ Clusters

## Summary

[DES Year 3](../entities/des-y3.md) provides weak gravitational lensing mass calibration and optical confirmation for thermal [Sunyaev-Zel'dovich effect](../concepts/sunyaev-zeldovich-effect.md) (tSZE)-selected galaxy cluster catalogs from the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) surveys.[^vogt-2025][^vogt-2026] Across the $3,567\,\mathrm{deg}^2$ overlap between the [Dark Energy Survey (DES)](../entities/des.md) optical imaging footprint and the $5,270\,\mathrm{deg}^2$ combined SPT-SZ, SPTpol ECS, and SPTpol 500d survey area, [DES Year 3](../entities/des-y3.md) [Metacalibration](../entities/metacalibration.md) shape measurements supply weak-lensing shear and excess surface mass density ($\Delta\Sigma$) profiles that anchor the tSZE observable-mass scaling relation for [cluster cosmology](../concepts/cluster-cosmology.md).[^singh-2025][^vogt-2025][^vogt-2026]

In addition to direct gravitational shear calibration, DES optical imaging powers [MCMF](../entities/mcmf.md) follow-up to confirm SPT cluster candidates, measure photometric redshifts and optical richness $\hat{\lambda}$, define optical centers, and suppress sample contamination below $2\%$.[^singh-2025][^vogt-2025][^vogt-2026] Conversely, joint forward modeling of [SPT-SZ](../entities/spt-sz.md) tSZE selection with DES optical richness demonstrates how multiwavelength cross-matching isolates [optical selection bias](../concepts/optical-selection-bias.md) in stacked weak lensing.[^zhou-2024]

## Key Differences

Because this relationship is calibrational rather than a head-to-head comparison, the interaction operates as a complementary division of observables across wavelengths:

- **Mass-scale anchoring via weak lensing:** Millimeter-wave tSZE detection significance ($\hat\zeta$ or $\xi$) efficiently identifies massive clusters over wide areas without strong projection-driven selection bias, while [DES Year 3](../entities/des-y3.md) weak lensing provides an empirical, model-independent gravitational probe of total cluster mass at $z < 0.95$.[^singh-2025][^vogt-2026][^zhou-2024]
- **Optical confirmation and redshift coverage:** DES optical photometry enables [MCMF](../entities/mcmf.md) cluster confirmation, richness estimation, and centering up to $z \le 1.1$, whereas higher-redshift SPT clusters ($z > 1.1$ for confirmation and $0.6 < z < 1.7$ for weak lensing) rely on [WISE](../entities/wise.md) near-infrared data and targeted [Hubble Space Telescope (HST)](../entities/hst.md) weak-lensing observations.[^vogt-2025][^vogt-2026]
- **Self-similar profile calibration:** Exploiting the approximate self-similarity of rescaled cluster excess surface mass density profiles $\widetilde{\Delta\Sigma}$ enables Bayesian weak-lensing mass calibration and validation of the SPT observable-mass relation using cluster mass posteriors.[^singh-2025]

## Evidence

- **1,005-cluster SPT sample calibration ($z > 0.25$):** Within the $5,270\,\mathrm{deg}^2$ SPT-SZ, SPTpol ECS, and SPTpol 500d catalog of 1,005 tSZE-selected clusters, [DES Year 3](../entities/des-y3.md) provides weak-lensing shear profiles for 688 clusters at $z < 0.95$ and optical imaging for [MCMF](../entities/mcmf.md) confirmation at $z \le 1.1$, complemented by [HST](../entities/hst.md) weak lensing for 39 clusters at $0.6 < z < 1.7$.[^vogt-2025][^vogt-2026]
- **Cosmological and modified-gravity constraints:** Calibrating the 1,005 SPT clusters with [DES Year 3](../entities/des-y3.md) and [HST](../entities/hst.md) weak lensing and combining cluster counts with [Planck Collaboration / CMB](../entities/planck.md) 2018 primary CMB anisotropies yields $\log_{10}|f_{R0}| < -5.32$ (95% credible level) in Hu-Sawicki $f(R)$ gravity (with **FORGE simulations** (`entities/forge`, candidate) calibrating the [halo mass function](../concepts/halo-mass-function.md) enhancement).[^vogt-2025] Extending this DES Y3- and HST-calibrated SPT dataset with Planck PR4 primary CMB anisotropies and **BRIDGE simulations** (`entities/bridge`, candidate) HMF models constrains the normal branch of DGP braneworld gravity.[^vogt-2026]
- **Bayesian mass calibration on 698 SPT$\times$DES clusters:** Combining the $2,500\,\mathrm{deg}^2$ [SPT-SZ](../entities/spt-sz.md) catalog ($\hat\zeta > 4.5$), [SPTpol](../entities/sptpol.md) ECS ($2,770\,\mathrm{deg}^2$), and SPTpol-500d ($500\,\mathrm{deg}^2$) with the [DES Year 3](../entities/des-y3.md) [Metacalibration](../entities/metacalibration.md) catalog ($\sim 100$M galaxies in $r,i,z$ over $4,143\,\mathrm{deg}^2$, SOMPZ source redshift bins 2–4, and [DNF](../entities/dnf.md) photo-$z$) yields a Bayesian mass calibration across 698 SPT$\times$DES clusters validated against [Magneticum](../entities/magneticum.md) and [IllustrisTNG](../entities/illustristng.md) hydrodynamical simulations.[^singh-2025]
- **Cross-survey selection-bias forecast:** A multiwavelength forward-modeling forecast over $1,300\,\mathrm{deg}^2$ of DES $\times$ [SPT-SZ](../entities/spt-sz.md) overlap ($0.2 < z < 0.65$), calibrated with [Cardinal](../entities/cardinal.md), [Dark Emulator](../entities/dark-emulator.md), and **AbacusCosmos** (`entities/abacus-cosmos`, candidate), shows that pairing [redMaPPer](../entities/redmapper.md) richness $\lambda$ with the uncorrelated SZE observable $\xi$ constrains [optical selection bias](../concepts/optical-selection-bias.md) in stacked weak lensing to $5\%$ precision and recovers unbiased $\Delta\Sigma(r_{\rm p})$ profiles.[^zhou-2024]

## Tradeoffs / Physical Mechanism

- **Redshift ceiling of ground-based optical lensing:** Ground-based [DES Year 3](../entities/des-y3.md) shape and photometric catalogs calibrate SPT clusters up to $z < 0.95$ (weak lensing) and $z \le 1.1$ ([MCMF](../entities/mcmf.md) confirmation), requiring [WISE](../entities/wise.md) near-infrared photometry and space-based [HST](../entities/hst.md) weak lensing to calibrate the high-redshift tail ($z > 0.95$–$1.7$).[^vogt-2025][^vogt-2026]
- **Photometric redshift and member contamination control:** Accurate [weak-lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) calibration requires tomographic source [photometric redshifts](../concepts/photometric-redshifts.md) (SOMPZ bins 2–4) and [DNF](../entities/dnf.md) photo-$z$ accounting for cluster-member contamination, alongside hydrodynamical profile modeling from [Magneticum](../entities/magneticum.md) and [IllustrisTNG](../entities/illustristng.md).[^singh-2025]
- **Correlated scatter and projection mitigation:** Optically selected samples exhibit correlated scatter ($\rho > 0$) between richness $\lambda$ and $\Delta\Sigma(r_{\rm p})$ due to [projection effects](../concepts/projection-effects.md) and halo triaxiality, whereas tSZE selection ($\xi$) provides a gas-based observable uncorrelated with optical projection, making DES $\times$ SPT joint calibration robust against optical selection biases.[^zhou-2024]

## Related

- [DES Year 3](../entities/des-y3.md) — Optical imaging, [Metacalibration](../entities/metacalibration.md) shape catalog, and SOMPZ/[DNF](../entities/dnf.md) photo-$z$ dataset supplying the weak-lensing calibration.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter-wave tSZE cluster survey calibrated by DES weak lensing.
- [SPTpol](../entities/sptpol.md) — SPTpol ECS and SPTpol 500d tSZE surveys combined with SPT-SZ in the calibrated cluster sample.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Framework combining tSZE selection with optical weak lensing and confirmation.
- [Weak-Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked lensing observable used for Bayesian mass calibration.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Statistical framework linking cluster mass posteriors, rescaled $\Delta\Sigma$ profiles, and cosmological constraints.
- [DES Y1 vs. SPT-SZ](../relationships/des-y1-vs-spt-sz.md) — Comparison between DES Y1 optical cluster counts and SPT-SZ tSZE clusters.
- [SPT-SZ Calibrates redMaPPer](../relationships/spt-sz-calibrates-redmapper.md) — Complementary calibration direction using SPT-SZ to constrain optical richness selection bias.
- [DES Y3 Calibrates eROSITA](../relationships/des-y3-calibrates-erosita.md) — Parallel DES Y3 weak-lensing mass calibration of X-ray-selected clusters.
- [Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md) — Broader synthesis of joint optical/SZ/X-ray cluster mass calibration.

## Source History

- [vogt-2026](../sources/vogt-2026.md) — Used DES Y3 weak lensing (688 clusters at $z < 0.95$) and MCMF confirmation ($z < 1.1$) with HST and Planck PR4 to constrain nDGP modified gravity from 1,005 SPT clusters.
- [singh-2025](../sources/singh-2025.md) — Introduced Bayesian weak-lensing mass calibration using self-similar rescaled $\widetilde{\Delta\Sigma}$ profiles and cluster mass posteriors for 698 SPT$\times$DES Y3 clusters.
- [vogt-2025](../sources/vogt-2025.md) — Derived Hu-Sawicki $f(R)$ gravity limits ($\log_{10}|f_{R0}| < -5.32$) from 1,005 SPT clusters calibrated with DES Y3 and HST weak lensing and Planck 2018 CMB data.
- [zhou-2024](../sources/zhou-2024.md) — Forecasted 5% constraints on optical selection bias in stacked weak lensing from joint DES redMaPPer and SPT-SZ selection over $1,300\,\mathrm{deg}^2$.

[^singh-2025]: Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors. human:singh-a. 2025.
[^vogt-2025]: Constraints on <inline-formula><mml:math><mml:mrow><mml:mi>f</mml:mi><mml:mo>(</mml:mo><mml:mi>R</mml:mi><mml:mo>)</mml:mo></mml:mrow></mml:math></inline-formula> gravity from thermal-Sunyaev-Zel'dovich-effect-selected SPT galaxy clusters and weak lensing mass calibration from DES and HST. human:vogt-s-m-l. 2025.
[^vogt-2026]: Constraints on the normal branch of DGP gravity from SPT galaxy clusters with DES and HST weak-lensing mass calibration and from <inline-formula><mml:math><mml:mi>P</mml:mi><mml:mi>l</mml:mi><mml:mi>a</mml:mi><mml:mi>n</mml:mi><mml:mi>c</mml:mi><mml:mi>k</mml:mi></mml:math></inline-formula> PR4 CMB anisotropies. human:vogt-s-m-l. 2026.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. human:zhou-conghao. 2024.
