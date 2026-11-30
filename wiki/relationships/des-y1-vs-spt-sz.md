---
type: Relationship
title: "DES Y1 Optical vs. SPT-SZ Cluster Cosmology"
description: "Compares optical redMaPPer cluster cosmology in DES Y1 with Sunyaev-Zel'dovich cluster cosmology in SPT-SZ, and shows how SPT-SZ multiwavelength mass calibration resolves the DES Y1 S_8 tension."
tags: ["cluster-cosmology", "multiwavelength-calibration", "s8-tension"]
relation: "compares"
between: ["entities/des-y1", "entities/spt-sz"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:57:50Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "bocquet-2019"
    resource: "../sources/bocquet-2019.md"
    title: "Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope"
    author: "human:bocquet-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "costanzi-2021"
    resource: "../sources/costanzi-2021.md"
    title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
    author: "human:costanzi-m"
    last_modified: 2021-01-01T00:00:00Z
---

# DES Y1 Optical vs. SPT-SZ Cluster Cosmology

## Summary

[DES Year 1](../entities/des-y1.md) and [SPT-SZ](../entities/spt-sz.md) represent complementary optical and thermal Sunyaev-Zel'dovich (SZ) approaches to [Cluster Cosmology](../concepts/cluster-cosmology.md), differing in cluster selection, redshift reach, sample size, and weak-lensing mass calibration strategy.[^abbott-2020][^bocquet-2019] While [DES Year 1](../entities/des-y1.md) selects $6,464$ lower-mass, lower-redshift clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$) using [redMaPPer](../entities/redmapper.md) over $1,451\,\mathrm{deg}^2$ and calibrates them via stacked weak lensing, [SPT-SZ](../entities/spt-sz.md) selects $365$ high-significance ($\xi > 5$, $343$ optically confirmed) SZ candidates over $2,500\,\mathrm{deg}^2$ spanning $0.25 < z < 1.75$ and anchors their masses with targeted weak lensing and X-ray follow-up.[^abbott-2020][^bocquet-2019]

In standalone analyses, [DES Year 1](../entities/des-y1.md) yielded an anomalously low $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$, standing in $4.0\sigma$ tension in $S_8$ ($> 5\sigma$ in the joint analysis summary) with [Planck](../entities/planck.md) 2018 CMB measurements and $2.4\sigma$ tension with DES Y1 cosmic shear / $3\times2\mathrm{pt}$, whereas [SPT-SZ](../entities/spt-sz.md) obtained $\Omega_{\rm m} = 0.276 \pm 0.047$ and $\sigma_8 = 0.781 \pm 0.037$ in flat $\nu\Lambda\mathrm{CDM}$.[^abbott-2020][^bocquet-2019][^costanzi-2021] Because thermal SZ selection is nearly mass-limited and largely immune to line-of-sight optical [Projection Effects](../concepts/projection-effects.md), using [SPT-SZ](../entities/spt-sz.md) multiwavelength follow-up data to calibrate the [DES Year 1](../entities/des-y1.md) [Mass-Richness Relation](../concepts/mass-richness-relation.md) resolves the [S8 Tension](../concepts/s8-tension.md), shifting $S_8$ up to $0.76 \pm 0.04$ (`w_PRJ`, DES+SPT) and $0.79 \pm 0.03$ when combined with SPT-SZ abundance priors.[^costanzi-2021]

## Key Differences

| Property | [DES Year 1](../entities/des-y1.md) (`abbott-2020`) | [SPT-SZ](../entities/spt-sz.md) (`bocquet-2019`) | Joint DES Y1 + SPT-SZ (`costanzi-2021`) |
|---|---|---|---|
| **Selection observable** | Optical [Cluster Richness](../concepts/cluster-richness.md) $\lambda \ge 20$ via [redMaPPer](../entities/redmapper.md) ($v6.4.17$)[^abbott-2020] | Thermal SZ detection significance $\xi > 5$[^bocquet-2019] | Optical DES Y1 counts (`DES-NC`, $\lambda > 20$) + high-$z$ SPT-SZ counts (`SPT-NC`, $z > 0.65$)[^costanzi-2021] |
| **Footprint** | $1,451\,\mathrm{deg}^2$ unmasked area[^abbott-2020] | $2,500\,\mathrm{deg}^2$ survey[^bocquet-2019] | $1,451\,\mathrm{deg}^2$ DES Y1 + $2,500\,\mathrm{deg}^2$ SPT-SZ[^abbott-2020][^costanzi-2021] |
| **Sample size & redshift** | $6,464$ clusters over $z_\lambda \in [0.20, 0.65]$[^abbott-2020] | $365$ candidates ($343$ optically confirmed) over $0.25 < z < 1.75$[^bocquet-2019] | $\sim 6,500$ DES Y1 clusters ($0.2 < z < 0.65$) + SPT-SZ follow-up (`SPT-OMR`) + `SPT-NC` ($z > 0.65$)[^costanzi-2021] |
| **Mass calibration** | Stacked weak lensing from $\sim 26\times 10^6$ galaxies over $R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$[^abbott-2020] | Targeted weak lensing of $32$ clusters ($19$ **Magellan/Megacam** (`entities/magellan-megacam`, candidate), $13$ [Hubble Space Telescope (HST)](../entities/hst.md)) + $89$ [Chandra X-ray Observatory](../entities/chandra.md) ($Y_{\rm X}, M_{\rm gas}$)[^bocquet-2019] | [SPT-SZ](../entities/spt-sz.md) multiwavelength follow-up (`SPT-OMR`) cross-matched to DES Y1 `redMaPPer`[^costanzi-2021] |
| **Key systematic sensitivity** | [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Projection Effects](../concepts/projection-effects.md) at low $\lambda$ ($\sim 10\text{--}25\%$ boost in $\bar{\Sigma}(R)$, lowering WL masses by $\sim 20\text{--}30\%$)[^abbott-2020] | Weak-lensing mass systematics of $5.6\%$ (**Magellan/Megacam** (`entities/magellan-megacam`, candidate)) and $9.2\text{--}9.4\%$ ([HST](../entities/hst.md)) from triaxiality, [Miscentering](../concepts/miscentering.md), and LSS[^bocquet-2019] | Richness scatter modeling: Gaussian background (`BKG`/`wo_PRJ`) vs. full projection-effect kernel (`PRJ`/`w_PRJ`)[^costanzi-2021] |
| **Fiducial flat $\Lambda\mathrm{CDM}$ / $\nu\Lambda\mathrm{CDM}$ constraints** | $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$, $\sigma_8 = 0.85^{+0.04}_{-0.06}$, $S_8 = 0.650 \pm 0.037$[^abbott-2020] | $\Omega_{\rm m} = 0.276 \pm 0.047$, $\sigma_8 = 0.781 \pm 0.037$, $\sigma_8(\Omega_{\rm m}/0.3)^{0.2} = 0.766 \pm 0.025$[^bocquet-2019] | $S_8 = 0.68 \pm 0.04$ (`wo_PRJ`) $\rightarrow$ $0.76 \pm 0.04$ (`w_PRJ`) $\rightarrow$ $0.79 \pm 0.03$ (with SPT-SZ abundance priors)[^costanzi-2021] |

## Evidence

- **DES Y1 optical cluster abundance + stacked weak lensing:** Modeling $6,464$ [redMaPPer](../entities/redmapper.md) clusters in 12 count bins and 12 mean weak-lensing mass bins yields an acceptable internal fit ($\chi^2 = 22.33$ for $\nu_{\rm eff} = 18.65$, $\mathrm{PTE} = 0.25$), yet produces $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$, in $2.4\sigma$ ($2.9\sigma$ in $S_8$) tension with DES Y1 $3\times2\mathrm{pt}$ and $4.0\sigma$ tension in $S_8$ ($6.7\sigma$ in $\sigma_8\text{--}\Omega_{\rm m}$) with [Planck](../entities/planck.md) 2018.[^abbott-2020]
- **Simulation evidence of optical selection bias:** Post-unblinding tests in [Buzzard](../entities/buzzard.md) simulations showed that [redMaPPer](../entities/redmapper.md) selection induces a $\approx 10\text{--}25\%$ boost in the stacked surface mass density profile $\bar{\Sigma}(R)$, biasing inferred stacked weak-lensing masses low by $\sim 20\text{--}30\%$.[^abbott-2020]
- **SPT-SZ multiwavelength mass calibration:** Using wide, non-informative priors on SZ and X-ray scaling relations calibrated by $32$ targeted weak-lensing clusters ($19$ at $0.28 < z < 0.63$ from **Magellan/Megacam** (`entities/magellan-megacam`, candidate) and $13$ at $0.58 < z < 1.13$ from [HST](../entities/hst.md)) plus $89$ [Chandra](../entities/chandra.md) X-ray clusters, [SPT-SZ](../entities/spt-sz.md) alone obtains $\Omega_{\rm m} = 0.276 \pm 0.047$ and $\sigma_8 = 0.781 \pm 0.037$ in flat $\nu\Lambda\mathrm{CDM}$, and $w = -1.55 \pm 0.41$ in flat $\nu w\mathrm{CDM}$.[^bocquet-2019]
- **Joint DES Y1 + SPT-SZ reanalysis:** Replacing DES Y1 stacked weak-lensing masses with [SPT-SZ](../entities/spt-sz.md) multiwavelength calibration (`SPT-OMR`) and modeling [Projection Effects](../concepts/projection-effects.md) (`w_PRJ`) shifts the optical mass–richness normalization $A_\lambda$ systematically by $\approx 18\%$ ($\sim 15\text{--}20\%$) and raises $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`), restoring agreement with [Planck](../entities/planck.md) and low-redshift probes.[^costanzi-2021]
- **Combined optical + SZ catalog consistency:** Adding high-redshift [SPT-SZ](../entities/spt-sz.md) number counts (`SPT-NC`, $z > 0.65$) to `DES-NC` + `SPT-OMR` tightens constraints on $\sigma_8$ and $\Omega_{\rm m}$, yields $S_8 = 0.79 \pm 0.03$, and reveals an empirical preference for the `PRJ` richness-scatter model over the Gaussian background-only `BKG` model.[^costanzi-2021]

## Tradeoffs / Physical Mechanism

- **Sample size vs. mass-selection purity:** [DES Year 1](../entities/des-y1.md) probes much lower masses and achieves nearly twenty times the cluster count ($6,464$ vs. $343$ confirmed) of [SPT-SZ](../entities/spt-sz.md) over a smaller footprint ($1,451$ vs. $2,500\,\mathrm{deg}^2$), providing high statistical power at $z \in [0.20, 0.65]$ at the cost of strong sensitivity to optical [Projection Effects](../concepts/projection-effects.md) and [Optical Selection Bias](../concepts/optical-selection-bias.md) in low-richness systems ($\lambda \ge 20$).[^abbott-2020][^bocquet-2019][^costanzi-2021]
- **Line-of-sight projection immunity and redshift reach:** [SPT-SZ](../entities/spt-sz.md) selection via the thermal SZ effect ($\xi > 5$) is nearly mass-limited out to $z = 1.75$ and largely immune to uncorrelated and correlated optical line-of-sight contamination, making it an effective [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) anchor when cross-matched against optical catalogs.[^bocquet-2019][^costanzi-2021]
- **Weak-lensing systematics regimes:** Stacked weak lensing of optically selected clusters in [DES Year 1](../entities/des-y1.md) suffers from selection-induced boosts in the lensing profile and richness-scatter projection tails, whereas targeted weak lensing of massive SZ-selected [SPT-SZ](../entities/spt-sz.md) clusters achieves $5.6\%$ (**Magellan/Megacam** (`entities/magellan-megacam`, candidate)) and $9.2\text{--}9.4\%$ ([HST](../entities/hst.md)) systematic mass uncertainties after accounting for triaxiality, [Miscentering](../concepts/miscentering.md), and large-scale structure.[^abbott-2020][^bocquet-2019][^costanzi-2021]

## Related

- [DES Year 1](../entities/des-y1.md) — Optical cluster survey providing the $6,464$-cluster `redMaPPer` catalog and stacked weak-lensing mass calibration.[^abbott-2020]
- [SPT-SZ](../entities/spt-sz.md) — $2,500\,\mathrm{deg}^2$ SZ cluster survey providing high-$z$ cluster counts and multiwavelength mass calibration.[^bocquet-2019][^costanzi-2021]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint optical + SZ/X-ray calibration strategy used to anchor DES Y1 richnesses with SPT-SZ.[^costanzi-2021]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Selection-induced boost in $\bar{\Sigma}(R)$ identified as a primary driver of the low DES Y1 $S_8$.[^abbott-2020]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight richness contamination whose modeling (`PRJ`) shifts $A_\lambda$ by $\approx 18\%$ and resolves the DES Y1 vs. Planck discrepancy.[^costanzi-2021]
- [DES Y1 Tensions with Planck](../relationships/des-y1-tensions-with-planck.md) — Companion relationship detailing the standalone DES Y1 optical cluster vs. CMB $S_8$ tension.[^abbott-2020][^costanzi-2021]
- [Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md) — General role of multiwavelength mass anchors in cluster cosmology.[^bocquet-2019][^costanzi-2021]

## Source History

- [abbott-2020](../sources/abbott-2020.md) — Reported the DES Y1 `redMaPPer` cluster abundance + stacked weak-lensing cosmology ($S_8 = 0.650 \pm 0.037$) and identified a $10\text{--}25\%$ optical selection boost in Buzzard simulations.[^abbott-2020]
- [bocquet-2019](../sources/bocquet-2019.md) — Delivered the $2,500\,\mathrm{deg}^2$ SPT-SZ cluster cosmology analysis with direct Magellan/Megacam, HST weak-lensing, and Chandra X-ray mass calibration ($\Omega_{\rm m} = 0.276 \pm 0.047$, $\sigma_8 = 0.781 \pm 0.037$).[^bocquet-2019]
- [costanzi-2021](../sources/costanzi-2021.md) — Combined DES Y1 `redMaPPer` cluster abundances with SPT-SZ multiwavelength follow-up and high-$z$ SPT-SZ counts, showing that projection modeling (`PRJ`) and SPT mass calibration restore $S_8$ concordance ($0.76 \pm 0.04$ to $0.79 \pm 0.03$).[^costanzi-2021]

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. et al. 2020.
[^bocquet-2019]: Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope. Bocquet, S. et al. 2019.
[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. et al. 2021.
