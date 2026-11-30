---
type: Relationship
title: "Optical Selection Bias Validated on Buzzard Simulations"
description: "Synthetic redMaPPer cluster catalogs on Buzzard mock galaxy simulations expose and quantify optical cluster selection bias in stacked weak-lensing profiles and explain its origin in line-of-sight projection effects."
tags: ["cluster-cosmology", "selection-bias", "weak-lensing", "projection-effects"]
relation: "validates-on"
between: ["concepts/optical-selection-bias", "entities/buzzard"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "costanzi-2019"
    resource: "../sources/costanzi-2019.md"
    title: "Modelling projection effects in optically selected cluster catalogues"
    author: "human:costanzi-m"
    last_modified: 2019-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
---

# Optical Selection Bias Validated on Buzzard Simulations

## Summary

[Optical Selection Bias](../concepts/optical-selection-bias.md) is directly diagnosed, quantified, and traced to its physical origin using [Buzzard mock galaxy catalogs](../entities/buzzard.md) populated with simulated [redMaPPer cluster finder](../entities/redmapper.md) catalogs.[^abbott-2020][^wu-2022] Following the unblinding of the [DES Year 1](../entities/des-y1.md) cluster abundance and weak-lensing analysis, post-unblinding tests on [Buzzard mock galaxy catalogs](../entities/buzzard.md) revealed that optical selection induces a $\approx 10\text{--}25\%$ boost in the stacked surface mass density profile $\bar{\Sigma}(R)$, biasing derived weak-lensing masses low by $\sim 20\text{--}30\%$ and identifying selection bias as a central systematic in [Cluster Cosmology](../concepts/cluster-cosmology.md).[^abbott-2020]

Dedicated validation on [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md) using `redMaPPer` v6.4.22 centered on true dark matter halo centers isolates this effect from [Cluster Miscentering](../concepts/miscentering.md) and confirms that positively correlated residuals between logarithmic richness $\ln\lambda$ and logarithmic surface mass density $\ln\Sigma(r_p)$ at fixed halo mass $M_{\mathrm{vir}}$ drive a scale-dependent lensing boost.[^wu-2022] While earlier probabilistic modeling avoided full mock galaxy color-assignment prescriptions by calibrating richness perturbations empirically and analytically in $N$-body light-cones, [Buzzard mock galaxy catalogs](../entities/buzzard.md) enabled end-to-end validation of how [Line-of-sight projection effects](../concepts/projection-effects.md) bias stacked weak-lensing observables.[^costanzi-2019][^wu-2022]

## Key Differences

Validating [Optical Selection Bias](../concepts/optical-selection-bias.md) on [Buzzard mock galaxy catalogs](../entities/buzzard.md) bridges forward-modeled survey cosmology, analytic richness-perturbation modeling, and particle-level weak-lensing diagnostics:

- **End-to-end cluster-finder impact vs. analytic projection modeling:** In [DES Year 1](../entities/des-y1.md) data, ignoring [Line-of-sight projection effects](../concepts/projection-effects.md) in the [Mass-Richness Relation](../concepts/mass-richness-relation.md) can bias $S_8$ by $\Delta S_8 = 0.05$, and `redMaPPer` selection on [Buzzard mock galaxy catalogs](../entities/buzzard.md) directly demonstrates the resulting $\approx 10\text{--}25\%$ boost in $\bar{\Sigma}(R)$ and $\sim 20\text{--}30\%$ underestimate in weak-lensing masses.[^costanzi-2019][^abbott-2020]
- **Isolating selection bias from miscentering:** Running [redMaPPer cluster finder](../entities/redmapper.md) v6.4.22 on [Buzzard mock galaxy catalogs](../entities/buzzard.md) centered on true dark matter halo centers and measuring $\Sigma(r_p)$ and [Stacked Cluster Weak Lensing](../concepts/weak-lensing-deltasigma.md) $\Delta\Sigma(r_p)$ from dark matter particles within $\pm 100\,h^{-1}\mathrm{Mpc}$ cylinders separates pure richness-selection bias from centering systematics.[^wu-2022]
- **Distinguishing $\Sigma(r_p)$ and $\Delta\Sigma(r_p)$ scale dependence:** On [Buzzard mock galaxy catalogs](../entities/buzzard.md), the selection bias in $\Sigma(r_p)$ peaks near $r_p \approx 1\,\mathrm{pMpc}$ and vanishes by $r_p \gtrsim 20\,\mathrm{pMpc}$, whereas $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ integrates interior radii and amplifies the large-scale bias to $20\text{--}60\%$ at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]

## Evidence

- **DES Y1 post-unblinding Buzzard test:** After the [DES Year 1](../entities/des-y1.md) analysis of $6{,}464$ `redMaPPer` ($v6.4.17$) clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$) over $1{,}451\,\mathrm{deg}^2$ yielded $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$—a $2.4\sigma$ ($2.9\sigma$ in $S_8$) tension with DES Y1 $3\times2\mathrm{pt}$ and a $4.0\sigma$ tension in $S_8$ ($6.7\sigma$ in $\sigma_8\text{--}\Omega_{\rm m}$) with [Planck Collaboration / CMB](../entities/planck.md)—post-unblinding investigations on [Buzzard mock galaxy catalogs](../entities/buzzard.md) showed a $\approx 10\text{--}25\%$ boost in $\bar{\Sigma}(R)$ that lowers derived weak-lensing masses by $\sim 20\text{--}30\%$.[^abbott-2020]
- **Amplitude in $\Sigma(r_p)$ on Buzzard:** Using `redMaPPer` v6.4.22 mocks on [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md), the optical selection bias in $\Sigma(r_p)$ is $10\text{--}20\%$, peaking at $r_p \approx 1\,\mathrm{pMpc}$ and vanishing at $r_p \gtrsim 20\,\mathrm{pMpc}$.[^wu-2022]
- **Amplification in $\Delta\Sigma(r_p)$ on Buzzard:** Because $\Delta\Sigma(r_p)$ depends on the cumulative interior surface density $\bar{\Sigma}(< r_p)$, the inner $\Sigma(r_p)$ boost propagates outward in [Buzzard mock galaxy catalogs](../entities/buzzard.md) to produce a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]
- **Bivariate log-normal model match:** An analytical bivariate log-normal model parameterized by the residual correlation coefficient $r(r_p)$ between $\ln\lambda$ and $\ln\Sigma(r_p)$ at fixed $M_{\mathrm{vir}}$ and the lensing scatter $\sigma_{\ln\Sigma|M}(r_p)$ reproduces the full [Buzzard mock galaxy catalogs](../entities/buzzard.md) selection bias across scales and richness bins.[^wu-2022]

## Tradeoffs / Physical Mechanism

- **Correlated line-of-sight projections as the dominant driver:** Tests on [Buzzard mock galaxy catalogs](../entities/buzzard.md) establish that [Line-of-sight projection effects](../concepts/projection-effects.md) from correlated large-scale structure and spurious member galaxies within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the line of sight—outside the halo virial radius—are the primary physical cause of [Optical Selection Bias](../concepts/optical-selection-bias.md).[^wu-2022]
- **Rejection of halo orientation and concentration as primary drivers:** Conditioning simultaneously on halo mass $M_{\mathrm{vir}}$, concentration $c_{\mathrm{vir}}$, and triaxial orientation $\cos i$ in [Buzzard mock galaxy catalogs](../entities/buzzard.md) leaves the selection bias virtually intact, ruling out halo orientation bias as the dominant mechanism.[^wu-2022]
- **Sensitivity to mock galaxy color prescriptions vs. empirical calibration:** Full mock galaxy catalogs depend on galaxy color-assignment prescriptions, which motivated complementary frameworks that decompose observed [Cluster Richness](../concepts/cluster-richness.md) $\lambda^{\rm ob}$ perturbations into uncorrelated background/photometric noise $\Delta^{\rm bkg}$ (calibrated at $10{,}000$ random locations in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md)) and analytic halo projection $\Delta^{\rm prj}$ in $N$-body light-cone simulations.[^costanzi-2019]

## Related

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Target systematic effect characterized and modeled via mock cluster lensing profiles.[^abbott-2020][^wu-2022]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Synthetic galaxy and dark-matter simulation suite used to validate the amplitude, scale dependence, and origin of the bias.[^abbott-2020][^wu-2022]
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Dominant physical driver of optical selection bias within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ and richness perturbations $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$.[^costanzi-2019][^wu-2022]
- [Stacked Cluster Weak Lensing](../concepts/weak-lensing-deltasigma.md) — Weak-lensing observable ($\Delta\Sigma(r_p)$ and $\Sigma(r_p)$) boosted by richness selection in Buzzard mocks.[^wu-2022]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical red-sequence cluster finder ($v6.4.17$ and $v6.4.22$) whose richness selection induces the bias.[^abbott-2020][^costanzi-2019][^wu-2022]
- [S_8 Tension](../concepts/s8-tension.md) — Low-$S_8$ discrepancy in DES Y1 clusters ($S_8 = 0.650 \pm 0.037$) partly linked to optical selection bias and projection effects.[^abbott-2020][^costanzi-2019]

## Source History

- [abbott-2020](../sources/abbott-2020.md) — Reported post-unblinding Buzzard tests showing a $\approx 10\text{--}25\%$ boost in $\bar{\Sigma}(R)$ and $\sim 20\text{--}30\%$ mass underestimate in DES Y1 `redMaPPer` clusters.[^abbott-2020]
- [costanzi-2019](../sources/costanzi-2019.md) — Developed the empirical and $N$-body light-cone projection model $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ and quantified the $\Delta S_8 = 0.05$ bias from unmodeled projection effects.[^costanzi-2019]
- [wu-2022](../sources/wu-2022.md) — Validated optical selection bias across scales and richness bins on DES Y1 and DES Y3 Buzzard mocks, reproducing it with a bivariate log-normal model and tracing it to projections within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$.[^wu-2022]

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2019]: Modelling projection effects in optically selected cluster catalogues. Costanzi, M. 2019.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
