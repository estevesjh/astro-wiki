---
type: Relationship
title: "Projection Effects Bias Weak-Lensing DeltaSigma"
description: "Line-of-sight projection effects correlate optical richness with excess projected matter along the line of sight, biasing stacked cluster weak-lensing DeltaSigma profiles high across 1-halo and 2-halo scales."
tags: ["cluster-cosmology", "projection-effects", "weak-lensing", "selection-bias"]
relation: "biases"
between: ["concepts/projection-effects", "concepts/weak-lensing-deltasigma"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "sunayama-2020"
    resource: "../sources/sunayama-2020.md"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama-tomomi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
---

# Projection Effects Bias Weak-Lensing DeltaSigma

## Summary

[Line-of-sight projection effects](../concepts/projection-effects.md) arise in optical galaxy cluster surveys because photometric redshift uncertainties ($\Delta z \sim 0.02$) allow galaxies in unassociated halos along the line of sight to be mistaken for cluster members by red-sequence percolation finders such as [redMaPPer cluster finder](../entities/redmapper.md).[^sunayama-2020] Because both optical [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ and weak gravitational lensing probe projected matter along the same line-of-sight column, selecting clusters above a richness threshold preferentially picks out systems with positive correlated large-scale structure projections, biasing stacked [Weak-Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) profiles high relative to isotropic halo-model expectations at fixed halo mass.[^sunayama-2020][^wu-2022]

In [DES Year 1](../entities/des-y1.md) cluster cosmology, this [Optical cluster selection bias](../concepts/optical-selection-bias.md) emerged as a central systematic after unblinding yielded an unexpectedly low $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$, in tension with [Planck Collaboration / CMB](../entities/planck.md) and DES Y1 $3\times2\mathrm{pt}$ constraints.[^abbott-2020] Mock-catalog analyses on [Buzzard mock galaxy catalogs](../entities/buzzard.md) and $N$-body simulations demonstrate that projection-induced boosts of $10\text{--}25\%$ in the stacked surface mass density $\Sigma(R)$ propagate through the non-local estimator $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$, generating a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at large scales ($r_p > 10\,\mathrm{pMpc}$) and biasing inferred weak-lensing cluster masses low by $\sim 20\text{--}30\%$ if unmodeled.[^abbott-2020][^wu-2022]

## Key Differences

Rather than comparing two independent observables, this relationship captures a directional systematic impact in which [Line-of-sight projection effects](../concepts/projection-effects.md) induce a scale-dependent multiplicative excess in [Weak-Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md):

- **Impact on $\Sigma(r_p)$ vs. $\Delta\Sigma(r_p)$:** In [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md), the selection bias in surface mass density $\Sigma(r_p)$ is $10\text{--}20\%$, peaking near $r_p \approx 1\,\mathrm{pMpc}$ and vanishing at large radii ($r_p \gtrsim 20\,\mathrm{pMpc}$).[^wu-2022] Because $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ integrates over all interior radii, the inner excess in $\Sigma(r_p)$ propagates outward to produce a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]
- **1-Halo vs. 2-Halo Scales:** In $N$-body mock catalogs using a cylindrical percolation finder ($d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$), stacked $\Delta\Sigma(R)$ agrees with statistically isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) predictions on small 1-halo scales ($R \lesssim 1\text{--}2\,h^{-1}\mathrm{Mpc}$) while exhibiting an anisotropic 2-halo boost of up to $\sim 1.2\times$ ($\approx 20\%$).[^sunayama-2020]
- **Cosmological Parameter Impact:** Unmodeled selection-induced boosts of $\approx 10\text{--}25\%$ in stacked $\bar{\Sigma}(R)$ over $R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$ lower derived weak-lensing cluster masses by $\sim 20\text{--}30\%$, contributing to the low $S_8 = 0.650 \pm 0.037$ observed in [DES Year 1](../entities/des-y1.md).[^abbott-2020]

## Evidence

- **DES Y1 Post-Unblinding Buzzard Diagnostics:** Following the unblinding of $6,464$ `redMaPPer` ($v6.4.17$) clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$) over $1,451\,\mathrm{deg}^2$, tests on [Buzzard mock galaxy catalogs](../entities/buzzard.md) revealed that `redMaPPer` selection boosts the stacked mass density profile $\bar{\Sigma}(R)$ by $\approx 10\text{--}25\%$, lowering inferred weak-lensing masses by $\sim 20\text{--}30\%$ and driving $2.4\sigma$ ($2.9\sigma$ in $S_8$) tension with DES Y1 $3\times2\mathrm{pt}$ and $4.0\sigma$ tension in $S_8$ with *Planck* 2018 CMB measurements.[^abbott-2020]
- **Anisotropic 2-Halo Boost in $N$-Body Mocks:** Comparing cylindrical `redMaPPer`-like clusters at $z \approx 0.25$ across $\lambda \in [20, 30), [30, 40), [40, 55), [55, 200)$ against isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) predictions evaluated with the exact underlying halo mass distribution $P(M)$ isolates an anisotropic 2-halo boost of up to $\sim 1.2\times$ ($\approx 20\%$) in $\Delta\Sigma(R)$ and $\sim 1.4\times$ ($\approx 40\%$) in projected cluster clustering $w_{\rm p}(R)$.[^sunayama-2020]
- **Heavily Projected Subsample Isolation:** Splitting observed clusters by true member fraction $f_{\rm true}$ shows that a minority subsample ($\sim 30\%$) of heavily projected clusters generates the entire large-scale boost in $\Delta\Sigma(R)$ and $w_{\rm p}(R)$.[^sunayama-2020]
- **Centering-Free Buzzard Measurement & Conditioning Tests:** Centering `redMaPPer` v6.4.22 on true halo centers in [Buzzard mock galaxy catalogs](../entities/buzzard.md) (removing [Cluster Miscentering](../concepts/miscentering.md)) and integrating dark matter particles within $\pm 100\,h^{-1}\mathrm{Mpc}$ cylinders yields a $10\text{--}20\%$ bias in $\Sigma(r_p)$ peaking at $r_p \approx 1\,\mathrm{pMpc}$ and a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$; conditioning simultaneously on halo mass $M_{\mathrm{vir}}$, concentration $c_{\mathrm{vir}}$, and triaxial orientation $\cos i$ leaves this bias virtually unchanged.[^wu-2022]

## Tradeoffs / Physical Mechanism

- **Correlated Richness–Lensing Residuals:** At fixed halo mass $M_{\mathrm{vir}}$, residuals of $\ln\lambda$ and $\ln\Sigma(r_p)$ are positively correlated, so selecting clusters by richness yields a stacked weak-lensing signal biased high relative to the underlying halo mass distribution; an analytical bivariate log-normal model parameterized by the residual correlation coefficient $r(r_p)$ and lensing scatter $\sigma_{\ln\Sigma|M}(r_p)$ reproduces the mock selection bias across scales and richness bins.[^wu-2022]
- **Correlated Line-of-Sight Structure vs. Halo Triaxiality:** The dominant physical driver of this positive covariance is correlated large-scale structure and spurious member galaxies located outside the halo virial radius within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the line of sight—consistent with preferential selection of clusters embedded in filaments aligned along the line of sight—whereas halo triaxiality and halo orientation play at most a secondary role.[^sunayama-2020][^wu-2022]
- **Non-Local Amplification in $\Delta\Sigma(r_p)$:** Because $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ depends on the cumulative mean surface density interior to $r_p$, even a localized projection boost in $\Sigma(r_p)$ near $r_p \approx 1\,\mathrm{pMpc}$ contaminates [Weak-Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) out to $r_p > 10\,\mathrm{pMpc}$ where $\Sigma(r_p)$ itself has converged to the unbiased mean.[^wu-2022]
- **Calibration Tradeoff for Cluster Cosmology:** Excluding or restricting radial scales ($R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$ in [DES Year 1](../entities/des-y1.md)) does not eliminate the bias without explicitly modeling projection-induced selection covariance in the [Mass-Richness Relation](../concepts/mass-richness-relation.md) and [Halo Model](../concepts/halo-model.md) lensing pipeline.[^abbott-2020][^wu-2022]

## Related

- [Line-of-sight projection effects](../concepts/projection-effects.md) — Source systematic caused by photometric redshift limits and correlated line-of-sight structure.[^sunayama-2020][^wu-2022]
- [Weak-Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Target stacked weak-lensing observable biased high by correlated line-of-sight projections.[^sunayama-2020][^wu-2022]
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Parent selection effect in richness-selected catalogs driven predominantly by projection effects.[^abbott-2020][^wu-2022]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ whose residuals at fixed mass correlate positively with $\Sigma(r_p)$.[^wu-2022]
- [Cluster Finder Percolation](../concepts/percolation.md) — Cylindrical percolation ($\pm 60\,h^{-1}\mathrm{Mpc}$) through which line-of-sight galaxies enter $\lambda$.[^sunayama-2020]
- [S_8 Tension](../concepts/s8-tension.md) — Cosmological tension exacerbated in [DES Year 1](../entities/des-y1.md) when projection-driven lensing selection bias lowered inferred cluster masses.[^abbott-2020]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder whose selection induces the observed $\bar{\Sigma}(R)$ and $\Delta\Sigma(r_p)$ boost.[^abbott-2020][^wu-2022]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Mock catalogs used to quantify the $\Sigma(r_p)$ and $\Delta\Sigma(r_p)$ selection bias for DES.[^abbott-2020][^wu-2022]

## Source History

- [wu-2022](../sources/wu-2022.md) — Established that correlated projection effects within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ (rather than halo triaxiality or concentration) drive the $10\text{--}20\%$ $\Sigma(r_p)$ boost and $20\text{--}60\%$ large-scale $\Delta\Sigma(r_p)$ bias, and formulated the bivariate log-normal residual correlation model.[^wu-2022]
- [sunayama-2020](../sources/sunayama-2020.md) — Discovered the anisotropic 2-halo boost ($\sim 1.2\times$ in $\Delta\Sigma$, $\sim 1.4\times$ in $w_{\rm p}$) relative to isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) predictions and traced it to a $\sim 30\%$ subsample of heavily projected clusters aligned with line-of-sight filaments.[^sunayama-2020]
- [abbott-2020](../sources/abbott-2020.md) — Uncovered a $\approx 10\text{--}25\%$ selection boost in $\bar{\Sigma}(R)$ in [Buzzard mock galaxy catalogs](../entities/buzzard.md) during post-unblinding diagnostics of [DES Year 1](../entities/des-y1.md) cluster cosmology, corresponding to $\sim 20\text{--}30\%$ lower derived weak-lensing masses.[^abbott-2020]

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
