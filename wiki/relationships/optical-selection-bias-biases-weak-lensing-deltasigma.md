---
type: Relationship
title: "Optical Selection Bias on Cluster Weak Lensing"
description: "Optical cluster selection on observed richness preferentially picks halos aligned with line-of-sight structures, inflating stacked surface mass density and excess surface mass density profiles by 10–60% across 1-halo to 2-halo scales."
tags: ["cluster-cosmology", "optical-selection-bias", "weak-lensing"]
relation: "biases"
between: ["concepts/optical-selection-bias", "concepts/weak-lensing-deltasigma"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "costanzi-2026"
    resource: "../sources/costanzi-2026.md"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "park-2023"
    resource: "../sources/park-2023.md"
    title: "Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters"
    author: "human:park-youngsoo"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sunayama-2020"
    resource: "../sources/sunayama-2020.md"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama-tomomi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sunayama-2024"
    resource: "../sources/sunayama-2024.md"
    title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
    author: "human:sunayama-tomomi"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2021b"
    resource: "../sources/to-2021b.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological Constraints from Cluster Abundances, Weak Lensing, and Galaxy Correlations"
    author: "human:to-c"
    last_modified: 2021-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
---

# Optical Selection Bias biases Weak Lensing ΔΣ

## Summary

[Optical Selection Bias](../concepts/optical-selection-bias.md) systematically inflates stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) ($\Delta\Sigma$) profiles of richness-selected galaxy clusters relative to an isotropic, mass-selected halo sample with the same underlying halo mass distribution.[^sunayama-2020][^wu-2022] Because optical cluster finders such as [redMaPPer](../entities/redmapper.md) identify clusters as overdensities of red-sequence galaxies within photometric redshift slices, [Projection Effects](../concepts/projection-effects.md) from foreground and background structures along the line of sight simultaneously boost observed [Cluster Richness](../concepts/cluster-richness.md) ($\lambda$) and add projected mass to the surface mass density $\Sigma(R)$.[^sunayama-2020][^costanzi-2026] At fixed halo mass, residuals in $\ln\lambda$ and $\ln\Sigma$ (or $\ln\Delta\Sigma$) are positively correlated, biasing stacked lensing profiles high across mass-calibration and two-halo scales.[^wu-2022][^zhou-2024]

Unaccounted optical selection bias has been identified as a central systematic in [Cluster Cosmology](../concepts/cluster-cosmology.md): in [DES Year 1](../entities/des-y1.md), a $10\text{--}25\%$ boost in the stacked surface mass density profile lowered inferred weak-lensing masses by $\sim 20\text{--}30\%$ and contributed to an anomalously low $S_8 = 0.650 \pm 0.037$.[^abbott-2020] Subsequent simulation studies, multi-probe cross-correlations, [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md), and analytical forward models have characterized its radial shape, demonstrated its persistence out to $\sim 100\,h^{-1}\mathrm{Mpc}$, and established empirical boost parameterizations ($\Pi(R)$, $b_{\rm sel}$) that restore consistency with [Planck Collaboration / CMB](../entities/planck.md) constraints.[^sunayama-2020][^to-2021b][^zeng-2023][^sunayama-2024][^costanzi-2026]

## Key Differences

Optical selection bias alters the radial and large-scale behavior of cluster weak lensing differently across observables ($\Sigma$ vs. $\Delta\Sigma$), radial regimes, and selection axes:

- **$\Sigma(R)$ vs. $\Delta\Sigma(R)$ radial propagation:** In [Buzzard mock galaxy catalogs](../entities/buzzard.md), the selection bias in surface mass density $\Sigma(r_p)$ is $10\text{--}20\%$, peaking near $r_p \approx 1\,\mathrm{pMpc}$ (the one-halo to two-halo transition) and vanishing by $r_p \gtrsim 20\,\mathrm{pMpc}$.[^wu-2022] Because $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ integrates over all interior radii, the inner $\Sigma$ excess propagates outward, amplifying the fractional bias in $\Delta\Sigma(r_p)$ to $20\text{--}60\%$ at large scales ($r_p > 10\,\mathrm{pMpc}$).[^wu-2022]
- **1-halo vs. 2-halo regimes:** While [Sunayama (2020)](../sources/sunayama-2020.md) found that mock stacked $\Delta\Sigma(R)$ profiles agree with isotropic [Dark Emulator](../entities/dark-emulator.md) predictions on small 1-halo scales ($R \lesssim 1\text{--}2\,h^{-1}\mathrm{Mpc}$) and exhibit up to a $\sim 1.2\times$ ($\approx 20\%$) boost on 2-halo scales, [Euclid Collaboration (2026)](../sources/euclid-2026.md) and [Costanzi (2026)](../sources/costanzi-2026.md) find a bell-shaped or peaked surface-density enhancement of $10\text{--}40\%$ centered near the 1-halo to 2-halo transition ($R \sim 1\,h^{-1}\mathrm{Mpc}$), alongside non-trivial coupling with [Cluster Miscentering](../concepts/miscentering.md) and [Baryonic Feedback](../concepts/baryonic-feedback.md) on inner scales ($r \lesssim 0.1\text{--}0.5\,h^{-1}\mathrm{Mpc}$).[^sunayama-2020][^costanzi-2026][^euclid-2026]
- **Lensing vs. projected clustering boost:** On large scales, the anisotropic boost in projected cluster clustering $w_{\rm p}(R)$ scales quadratically relative to the linear surface-density boost ($\Pi^2(R)$ vs. $\Pi(R)$), making the fractional clustering boost ($\sim 40\%$) roughly twice the fractional lensing boost ($\sim 20\%$).[^sunayama-2020][^park-2023]
- **Richness vs. SZE selection:** Richness-selected samples exhibit upward lensing bias ($b_{\rm sel} > 1$) due to positive correlated scatter with $\Delta\Sigma$, whereas clusters selected with high Sunyaev–Zel'dovich significance and low richness ($\xi \ge 5$, $\lambda \in [20, 50)$) exhibit an inverted bias ($b_{\rm sel} < 1$) because they preferentially occupy underdense lines of sight.[^zhou-2024]

## Evidence

- **DES Y1 post-unblinding discovery:** The [DES Year 1](../entities/des-y1.md) cluster abundance and weak-lensing analysis ($6{,}464$ [redMaPPer](../entities/redmapper.md) v6.4.17 clusters over $1{,}451\,\mathrm{deg}^2$, $\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$, $R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$) yielded $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$, in $4.0\sigma$ $S_8$ tension with [Planck Collaboration / CMB](../entities/planck.md) 2018.[^abbott-2020] Post-unblinding tests on [Buzzard mock galaxy catalogs](../entities/buzzard.md) revealed a $\approx 10\text{--}25\%$ selection boost in $\bar{\Sigma}(R)$, biasing inferred weak-lensing masses low by $\sim 20\text{--}30\%$.[^abbott-2020]
- **Anisotropic 2-halo boost in N-body mocks:** Applying a `redMaPPer`-like cylindrical percolation finder ($d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$) to $N$-body mocks at $z \approx 0.25$ produces up to a $\sim 1.2\times$ ($\approx 20\%$) boost in $\Delta\Sigma(R)$ and $\sim 1.4\times$ ($\approx 40\%$) in $w_{\rm p}(R)$ relative to isotropic [Dark Emulator](../entities/dark-emulator.md) predictions with the exact $P(M)$, with a minority subsample ($\sim 30\%$) of heavily projected clusters responsible for the entire large-scale boost.[^sunayama-2020]
- **Multi-probe DES Y1 calibration:** Combining [DES Year 1](../entities/des-y1.md) cluster counts with all six two-point correlation functions of galaxy density, weak-lensing shear, and cluster density on scales $> 8\,h^{-1}\mathrm{Mpc}$ constrains the mass-dependent large-scale selection bias $b_{\rm sel}(M)$ to $b_{s0} = 1.15^{+0.11}_{-0.09}$ and $b_{s1} = -0.029^{+0.056}_{-0.062}$ ($\sim 15\text{--}20\%$ boost), yielding $S_8 = 0.788^{+0.024}_{-0.023}$ in $1.42\sigma$ agreement with [Planck Collaboration / CMB](../entities/planck.md).[^to-2021b]
- **Buzzard isolation of $\Sigma$ and $\Delta\Sigma$ bias:** Centering [redMaPPer](../entities/redmapper.md) v6.4.22 on true halo centers in [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md) shows a $10\text{--}20\%$ bias in $\Sigma(r_p)$ peaking at $r_p \approx 1\,\mathrm{pMpc}$ and a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$, accurately captured by a bivariate log-normal model in $(\ln\lambda, \ln\Sigma)$.[^wu-2022]
- **Persistence to $100\,h^{-1}\mathrm{Mpc}$ and $3\times2\mathrm{pt}$ self-calibration:** In **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) mocks at $z = 0.3$, projection effects boost the 3D cluster–matter correlation $\xi_{\mathrm{cm}}(r)$ out to $\sim 100\,h^{-1}\mathrm{Mpc}$ (shifting linear cluster bias from $b_h = 3.89$ for mass-selected halos to $b_c = 4.06$ for abundance-matched richness-selected clusters at $r > 10\,h^{-1}\mathrm{Mpc}$).[^zeng-2023] Jointly fitting projected $w_{p,\mathrm{cm}}$, $w_{p,\mathrm{cg}}$, and $w_{p,\mathrm{gg}}$ over $10\text{--}100\,h^{-1}\mathrm{Mpc}$ self-calibrates $b_c$ at the $10\%$ level for a $5000\,\mathrm{deg}^2$ [DES](../entities/des.md)-like survey.[^zeng-2023]
- **Observational constraints in SDSS and HSC-Y3:** Cross-correlating $8{,}648$ [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters with [BOSS](../entities/boss.md) DR12 LOWZ galaxies over $10 \le R \le 42\,h^{-1}\mathrm{Mpc}$ directly measures an asymptotic anisotropic 2-halo boost of $\alpha \approx 20\%$ across richness bins, rising to $\alpha = 55 \pm 15\%$ for $30 \le \lambda \le 40$.[^sunayama-2023] In full cosmological fits with [Dark Emulator](../entities/dark-emulator.md), omitting the boost factor $\Pi(R)$ biases mock cosmologies by $>3\sigma$, whereas forward-modeling $\Pi(R)$ on SDSS clusters with deeper [HSC-Y3](../entities/hsc-y3.md) weak lensing yields $S_8 = 0.816^{+0.041}_{-0.039}$ within $1\sigma$ of [Planck Collaboration / CMB](../entities/planck.md) (in contrast to $S_8 = 0.715_{-0.021}^{+0.024}$ obtained with SDSS shape catalogs).[^park-2023][^sunayama-2024]
- **Multiwavelength joint-selection forecasts:** Binning $\Delta\Sigma(r_{\rm p})$ jointly in optical richness $\lambda$ and SZE significance $\xi$ over a $1300\,\mathrm{deg}^2$ overlapping [DES](../entities/des.md) [redMaPPer](../entities/redmapper.md) and [SPT-SZ](../entities/spt-sz.md) footprint ($0.2 < z < 0.65$) breaks the selection degeneracy and constrains the average optical lensing selection bias to $5\%$ precision.[^zhou-2024]
- **Analytical and Euclid-era forward modeling:** [Costanzi (2026)](../sources/costanzi-2026.md) reproduces the bell-shaped lensing bias near $R \sim 1\,h^{-1}\mathrm{Mpc}$ and $10\text{--}20\%$ profile inflation in [DES Year 3](../entities/des-y3.md)-like [Buzzard mock galaxy catalogs](../entities/buzzard.md) with zero free parameters, predicting a $2.1\times$ enhanced small-scale optical cluster bias ($5\%$ on large scales) for $\lambda^{\rm ob} = 20$ at $z^{\rm ob} = 0.5$.[^costanzi-2026] For [Euclid](../entities/euclid.md), **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) calibrated on **Flagship2** (`entities/flagship2`, candidate) and [Magneticum](../entities/magneticum.md) finds a $20\text{--}40\%$ enhancement at $R \simeq 1\,h^{-1}\,\mathrm{Mpc}$ that is mild at $z \lesssim 0.7$ and grows substantially at $z \gtrsim 0.7$.[^euclid-2026]

## Tradeoffs / Physical Mechanism

- **Line-of-sight projection vs. halo triaxiality:** Controlled conditioning tests in [Buzzard mock galaxy catalogs](../entities/buzzard.md) show that correlated large-scale structure and interloper galaxies within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the line of sight (outside the halo virial radius) dominate the lensing selection bias, whereas conditioning simultaneously on halo mass, concentration $c_{\mathrm{vir}}$, and triaxial orientation $\cos i$ leaves the bias virtually intact.[^wu-2022] [Sunayama (2020)](../sources/sunayama-2020.md) similarly attributes the anisotropic 2-halo boost to preferential selection of cosmic filaments aligned along the line of sight, with halo triaxiality playing a secondary role.[^sunayama-2020]
- **Mass–bias degeneracy in lensing-only analyses:** Because $\Delta\Sigma(R)$ depends on both true halo mass and the projection-induced boost, stacked lensing alone cannot easily separate a genuine mass shift from an anisotropic 2-halo boost, motivating joint fits with projected clustering $w_{\rm p}(R)$, cluster–galaxy–shear cross-correlations, or SZE/X-ray proxies that are insensitive to optical projection scatter.[^sunayama-2023][^zeng-2023][^zhou-2024]
- **Scale-cut and modeling tradeoffs:** Restricting cluster clustering and lensing cross-correlations to large scales ($> 8\,h^{-1}\mathrm{Mpc}$ or $10\text{--}100\,h^{-1}\mathrm{Mpc}$) avoids small-scale [Cluster Miscentering](../concepts/miscentering.md) and [Baryonic Feedback](../concepts/baryonic-feedback.md) uncertainties but still requires modeling scale-dependent or asymptotic selection bias ($b_{\rm sel}$ or $b_c$) because projection effects persist out to $\sim 100\,h^{-1}\mathrm{Mpc}$.[^to-2021b][^zeng-2023] Conversely, modeling inner and transition scales ($R \sim 0.1\text{--}5\,h^{-1}\mathrm{Mpc}$) requires either empirical scale-dependent boosts $\Pi(R)$, analytical projections of off-axis miscentered halo profiles $\langle \Sigma^{\rm prj}(R)\rangle$, or particle-level forward simulations that self-consistently couple projection, miscentering, and baryonic feedback.[^park-2023][^costanzi-2026][^euclid-2026]

## Related

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — source concept representing the richness-driven selection distortion
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — target lensing observable $\Delta\Sigma(R)$ biased by optical selection
- [Projection Effects biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) — underlying line-of-sight interloper mechanism generating selection bias
- [Projection Effects biases Weak Lensing ΔΣ](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — direct projection contamination of lensing profiles
- [Optical Selection Bias biases Mass-Richness Relation](../relationships/optical-selection-bias-biases-mass-richness-relation.md) — downstream impact on calibrated cluster masses
- [Optical Selection Bias validates on Buzzard](../relationships/optical-selection-bias-validates-on-buzzard.md) — mock catalog validation of lensing selection bias models
- [Weak Lensing ΔΣ calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — calibration link degraded by selection bias
- [Cluster Miscentering](../concepts/miscentering.md) — inner-profile ($r \lesssim 0.5\,h^{-1}\mathrm{Mpc}$) systematic coupling with selection and baryonic effects
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — SZE/X-ray joint selection strategy for breaking the optical lensing degeneracy

## Source History

- [abbott-2020](../sources/abbott-2020.md) — Exposed an $\approx 10\text{--}25\%$ selection boost in Buzzard $\bar{\Sigma}(R)$ and $\sim 20\text{--}30\%$ downward mass bias underlying the DES Y1 $S_8 = 0.650 \pm 0.037$ tension.
- [sunayama-2020](../sources/sunayama-2020.md) — Identified the anisotropic 2-halo boost ($\sim 1.2\times$ in $\Delta\Sigma$, $\sim 1.4\times$ in $w_{\rm p}$) driven by $\sim 30\%$ of clusters aligned with line-of-sight filaments.
- [to-2021b](../sources/to-2021b.md) — Jointly constrained large-scale DES Y1 selection bias ($b_{s0} = 1.15^{+0.11}_{-0.09}$, $\sim 15\text{--}20\%$ boost) via cluster counts and six two-point correlations.
- [wu-2022](../sources/wu-2022.md) — Separated $\Sigma$ ($10\text{--}20\%$ near $1\,\mathrm{pMpc}$) from integrated $\Delta\Sigma$ ($20\text{--}60\%$ at $r_p > 10\,\mathrm{pMpc}$) bias in Buzzard and demonstrated $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ LSS projection dominance over halo triaxiality.
- [park-2023](../sources/park-2023.md) — Introduced forward modeling of the scale-dependent anisotropic boost $\Pi(R)$ for joint $N_{\rm c} + w_{\rm p} + \Delta\Sigma$ fits on mocks and SDSS redMaPPer.
- [sunayama-2023](../sources/sunayama-2023.md) — Measured the 2-halo anisotropic boost ($\alpha \approx 20\%$; $55 \pm 15\%$ in $\lambda \in [30, 40]$) directly from SDSS redMaPPer $\times$ BOSS LOWZ $\pi_{\max}$ scaling.
- [zeng-2023](../sources/zeng-2023.md) — Showed 3D $\xi_{\mathrm{cm}}(r)$ boosts persist to $\sim 100\,h^{-1}\mathrm{Mpc}$ and forecasted $10\%$ self-calibration of $b_c$ from DES-like $w_{p,\mathrm{cm}} + w_{p,\mathrm{cg}} + w_{p,\mathrm{gg}}$.
- [sunayama-2024](../sources/sunayama-2024.md) — Combined SDSS redMaPPer clustering and abundances with HSC-Y3 weak lensing and $\Pi(R)$ forward modeling to recover $S_8 = 0.816^{+0.041}_{-0.039}$.
- [zhou-2024](../sources/zhou-2024.md) — Forecasted $5\%$ constraints on optical lensing selection bias by binning $\Delta\Sigma$ jointly in DES richness and SPT-SZ significance.
- [costanzi-2026](../sources/costanzi-2026.md) — Derived a parameter-free analytical model linking projection richness $\Delta^{\rm prj}$ and sigmoid $b_{\lambda^{\rm ob}}(\theta)$ to two-halo $\Sigma(R)$ distortions near $R \sim 1\,h^{-1}\mathrm{Mpc}$.
- [euclid-2026](../sources/euclid-2026.md) — Developed `CosmoPostProcess` for Euclid DR1, quantifying a $20\text{--}40\%$ transition-scale enhancement growing at $z \gtrsim 0.7$ and coupling with miscentering and baryonic feedback.

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2026]: Forward analytical model for the optical selection bias on galaxy cluster lensing profiles. Costanzi, M. 2026.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^park-2023]: Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters. Park, Youngsoo. 2023.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^sunayama-2023]: Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters. Sunayama, Tomomi. 2023.
[^sunayama-2024]: Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements. Sunayama, Tomomi. 2024.
[^to-2021b]: Dark Energy Survey Year 1 Results: Cosmological Constraints from Cluster Abundances, Weak Lensing, and Galaxy Correlations. To, C. 2021.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. Zeng, Chenxiao. 2023.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. Zhou, Conghao. 2024.
