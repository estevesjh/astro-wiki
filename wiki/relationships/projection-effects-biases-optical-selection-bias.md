---
type: Relationship
title: "Projection Effects Bias Optical Cluster Selection"
description: "Line-of-sight projection effects from correlated large-scale structure and spurious member galaxies drive optical cluster selection bias in richness-selected catalogs and their stacked weak-lensing signals."
tags: ["cluster-cosmology", "projection-effects", "selection-bias", "weak-lensing"]
relation: "biases"
between: ["concepts/projection-effects", "concepts/optical-selection-bias"]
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
  - id: "costanzi-2021"
    resource: "../sources/costanzi-2021.md"
    title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
    author: "human:costanzi-m"
    last_modified: 2021-01-01T00:00:00Z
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

# Projection Effects Bias Optical Cluster Selection

## Summary

[Projection Effects](../concepts/projection-effects.md) arise because photometric red-sequence cluster finders such as the [redMaPPer cluster finder](../entities/redmapper.md) have finite line-of-sight resolution ($\Delta z \sim 0.02$), causing galaxies in foreground or background structures to be assigned non-zero membership probabilities and inflating observed [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ relative to a halo's true intrinsic richness.[^costanzi-2019][^sunayama-2020] Selecting clusters above a richness threshold ($\lambda \ge 20$) preferentially includes halos experiencing positive line-of-sight projections from correlated large-scale structure, inducing [Optical Selection Bias](../concepts/optical-selection-bias.md) in both the [Mass-Richness Relation](../concepts/mass-richness-relation.md) and [Stacked Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) mass calibration.[^abbott-2020][^sunayama-2020][^wu-2022]

In [DES Year 1](../entities/des-y1.md), unmodeled optical selection bias lowered derived weak-lensing masses and drove an anomalously low $S_8 = 0.650 \pm 0.037$, creating tension with external probes that was subsequently alleviated by calibrating richness–mass scaling against SZ-selected clusters and accounting for projection effects.[^abbott-2020][^costanzi-2021] Mock catalog analyses confirm that correlated line-of-sight projections within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$—rather than intrinsic halo triaxiality or concentration—are the primary physical driver of the weak-lensing selection bias.[^sunayama-2020][^wu-2022]

## Key Differences

Rather than altering the true 3D dark matter profile inside a cluster's virial radius, projection-driven selection couples the observed richness $\lambda$ to the projected matter density along the line of sight.[^sunayama-2020][^wu-2022] At fixed halo mass $M_{\mathrm{vir}}$, logarithmic richness residuals $\ln\lambda$ correlate positively with logarithmic surface mass density residuals $\ln\Sigma(r_p)$, boosting stacked $\Sigma(r_p)$ by $10\text{--}20\%$ around $r_p \approx 1\,\mathrm{pMpc}$ and propagating outward via $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ into a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at large scales ($r_p > 10\,\mathrm{pMpc}$).[^wu-2022] Unaccounted-for projection scatter and lensing selection bias shift both the inferred mass–richness normalization $A_\lambda$ and cosmological $S_8$ constraints in [Cluster Cosmology](../concepts/cluster-cosmology.md).[^costanzi-2019][^costanzi-2021]

## Evidence

- **DES Y1 Cluster Cosmology Tension:** The [DES Year 1](../entities/des-y1.md) analysis of $6,464$ `redMaPPer` ($v6.4.17$) clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$) and stacked weak lensing yielded $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$ ($4.0\sigma$ tension in $S_8$ with [Planck Collaboration / CMB](../entities/planck.md) 2018); post-unblinding tests on [Buzzard mock galaxy catalogs](../entities/buzzard.md) revealed a $\approx 10\text{--}25\%$ selection boost in $\bar{\Sigma}(R)$ that lowered derived weak-lensing masses by $\sim 20\text{--}30\%$.[^abbott-2020]
- **Richness–Projection Kernel & $S_8$ Bias:** Decomposing richness perturbations into uncorrelated background noise $\Delta^{\rm bkg}$ and halo projections $\Delta^{\rm prj}$ calibrated on [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 random-point injections and $N$-body light cones, Costanzi et al. (2019) showed that ignoring projection effects in $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ biases $S_8$ by $\Delta S_8 = 0.05$—more than twice the posterior uncertainty for a $\approx 5\%$ mass-calibration analysis.[^costanzi-2019]
- **Multiwavelength Resolution with SPT-SZ:** Reanalyzing DES Y1 `redMaPPer` counts ($\sim 6500$ clusters, $\lambda > 20$) using [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) follow-up data—whose thermal SZ selection is largely immune to line-of-sight optical projections—shifts the inferred mass–richness normalization $A_\lambda$ by $\approx 18\%$ ($\sim 15\text{--}20\%$) and raises $S_8$ from $0.68 \pm 0.04$ (background-only model `BKG`) to $0.76 \pm 0.04$ (`w_PRJ`, DES+SPT) and $0.79 \pm 0.03$ when combined with SPT-SZ number counts at $z > 0.65$, with the joint data preferring the projection model (`PRJ`) over `BKG`.[^costanzi-2021]
- **Anisotropic 2-Halo Boost in Mock Catalogs:** Applying a `redMaPPer`-like cylindrical [Percolation](../concepts/percolation.md) finder ($d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$) to $N$-body mocks at $z \approx 0.25$ and comparing against isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) [Halo Model](../concepts/halo-model.md) predictions revealed 2-halo boosts up to $\sim 1.2\times$ ($\approx 20\%$) in $\Delta\Sigma(R)$ and $\sim 1.4\times$ ($\approx 40\%$) in projected clustering $w_{\rm p}(R)$, driven entirely by a $\sim 30\%$ subsample of heavily projected clusters with low true member fractions $f_{\rm true}$.[^sunayama-2020]
- **Correlated $\ln\lambda\text{--}\ln\Sigma$ Residuals in Buzzard:** Centering `redMaPPer` v6.4.22 on true halo centers in [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md) to isolate selection from [Miscentering](../concepts/miscentering.md), Wu (2022) measured a $10\text{--}20\%$ bias in $\Sigma(r_p)$ peaking near $r_p \approx 1\,\mathrm{pMpc}$ (vanishing for $r_p \gtrsim 20\,\mathrm{pMpc}$) and a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$, accurately captured by a bivariate log-normal model with residual correlation $r(r_p)$ and scatter $\sigma_{\ln\Sigma|M}(r_p)$.[^wu-2022]

## Tradeoffs / Physical Mechanism

- **Line-of-Sight Structure vs. Halo Orientation:** Sunayama et al. (2020) attribute the large-scale lensing and clustering excess to an orientation selection bias favoring clusters embedded in cosmic filaments aligned along the line of sight, while noting that halo triaxiality and shapes play only a secondary role.[^sunayama-2020] Conditioning simultaneously on halo mass $M_{\mathrm{vir}}$, concentration $c_{\mathrm{vir}}$, and triaxial orientation $\cos i$ in Buzzard leaves the selection bias virtually intact, demonstrating that correlated large-scale structure and spurious member galaxies within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ outside the virial radius—rather than triaxial orientation bias—dominate the weak-lensing selection bias.[^wu-2022]
- **Radial Integration Amplification in $\Delta\Sigma$:** Because $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ integrates the surface mass density over all interior radii, even a localized projection boost in $\Sigma(r_p)$ near $r_p \approx 1\,\mathrm{pMpc}$ propagates outward to bias $\Delta\Sigma(r_p)$ by $20\text{--}60\%$ at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]
- **Clustering of Projected Halos:** Analytic Poisson models for uncorrelated projections reproduce the mean richness shift $\bar{\Delta}^{\rm prj}$ with only a slight positive bias, but underpredict ${\rm Var}(\Delta^{\rm prj})$ by $\sim 10\% - 20\%$ because projected halos are clustered along the line of sight, requiring $N$-body light-cone calibration or multiwavelength anchors.[^costanzi-2019][^costanzi-2021]

## Related

- [Projection Effects](../concepts/projection-effects.md) — Source systematic caused by finite photometric redshift resolution along the line of sight
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Resulting bias in richness-selected cluster mass profiles and weak-lensing observables
- [Stacked Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Primary mass-calibration observable amplified by interior projected mass
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relation $P(\lambda \mid M, z)$ whose inferred normalization shifts under projection modeling
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — SZ/X-ray mass calibration strategy insensitive to optical line-of-sight projections
- [S8 Tension](../concepts/s8-tension.md) — Discrepancy exhibited in DES Y1 cluster cosmology prior to accounting for optical selection bias

## Source History

- [costanzi-2019](../sources/costanzi-2019.md) — Formulated empirical + $N$-body projection kernel $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ and quantified $\Delta S_8 = 0.05$ bias when ignored
- [abbott-2020](../sources/abbott-2020.md) — Reported DES Y1 $S_8 = 0.650 \pm 0.037$ and identified $\approx 10\text{--}25\%$ $\bar{\Sigma}(R)$ selection boost in Buzzard post-unblinding
- [sunayama-2020](../sources/sunayama-2020.md) — Discovered large-scale $\sim 1.2\times$ $\Delta\Sigma$ and $\sim 1.4\times$ $w_{\rm p}$ boosts driven by $\sim 30\%$ heavily projected clusters
- [costanzi-2021](../sources/costanzi-2021.md) — Resolved DES Y1 $S_8$ tension using SPT-SZ calibration and showed $\approx 18\%$ shift in $A_\lambda$ from projection modeling
- [wu-2022](../sources/wu-2022.md) — Isolated correlated $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ line-of-sight projections as the dominant driver of $\Sigma$ and $\Delta\Sigma$ selection bias

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2019]: Modelling projection effects in optically selected cluster catalogues. Costanzi, M. 2019.
[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. 2021.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
