---
type: Relationship
title: "DES Y1 Cluster Abundance Tension with Planck"
description: "DES Y1 redMaPPer cluster abundances calibrated with stacked weak lensing yield a low S_8 in >=4 sigma tension with Planck 2018 CMB measurements, a discrepancy resolved when recalibrating the richness-mass relation with SPT-SZ multiwavelength data and projection-effect modeling."
tags: ["cluster-cosmology", "s8-tension"]
relation: "tensions-with"
between: ["entities/des-y1", "entities/planck"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "costanzi-2021"
    resource: "../sources/costanzi-2021.md"
    title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
    author: "human:costanzi-m"
    last_modified: 2021-01-01T00:00:00Z
---

# DES Y1 Cluster Abundance Tension with Planck

## Summary

The flagship [DES Year 1](../entities/des-y1.md) galaxy cluster abundance and stacked weak-lensing analysis produced an unexpectedly low matter density ($\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$) and structure-growth parameter ($S_8 = 0.650 \pm 0.037$) under flat $\Lambda\mathrm{CDM} + \sum m_\nu$, placing it in severe tension with [Planck](../entities/planck.md) 2018 CMB measurements ($4.0\sigma$ in $S_8$ and $6.7\sigma$ in the $\sigma_8\text{--}\Omega_{\rm m}$ plane, summarized as $>5\sigma$ in subsequent reanalysis).[^abbott-2020][^costanzi-2021] Although the fiducial [DES Year 1](../entities/des-y1.md) model achieved an acceptable internal goodness of fit ($\chi^2 = 22.33$ for $\nu_{\rm eff} = 18.65$, $\mathrm{PTE} = 0.25$), post-unblinding tests indicated that [optical selection bias](../concepts/optical-selection-bias.md) in [redMaPPer](../entities/redmapper.md) low-richness clusters biases stacked weak-lensing mass estimates low.[^abbott-2020][^costanzi-2021]

Replacing stacked weak-lensing mass calibration with [multiwavelength calibration](../concepts/multiwavelength-calibration.md) from [SPT-SZ](../entities/spt-sz.md) follow-up data and incorporating a full [projection-effects](../concepts/projection-effects.md) model restores cosmological concordance between [DES Year 1](../entities/des-y1.md) cluster counts and [Planck](../entities/planck.md), shifting $S_8$ up to $0.76 \pm 0.04$ (and $0.79 \pm 0.03$ when combined with high-redshift SPT-SZ number counts).[^costanzi-2021] This demonstrates that the apparent [DES Year 1](../entities/des-y1.md)–[Planck](../entities/planck.md) [S8 tension](../concepts/s8-tension.md) in the optical cluster channel was driven by unmodeled optical selection and weak-lensing systematics at low richness rather than new physics.[^abbott-2020][^costanzi-2021]

## Key Differences

The discrepancy stems from how the [mass-richness relation](../concepts/mass-richness-relation.md) is anchored and how [redMaPPer](../entities/redmapper.md) selection and [projection effects](../concepts/projection-effects.md) are modeled when translating cluster number counts into cosmological constraints:[^abbott-2020][^costanzi-2021]

- **Stacked weak-lensing calibration vs. Planck:** Jointly modeling 12 [DES Year 1](../entities/des-y1.md) cluster counts and 12 mean stacked weak-lensing masses yields low $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$, creating a $4.0\sigma$ tension in $S_8$ and $6.7\sigma$ tension in $\sigma_8\text{--}\Omega_{\rm m}$ with [Planck](../entities/planck.md) 2018 (alongside a $2.4\sigma$ tension with DES Y1 $3\times2\mathrm{pt}$, $2.9\sigma$ in $S_8$).[^abbott-2020]
- **SZ multiwavelength calibration vs. Planck:** Calibrating the same [DES Year 1](../entities/des-y1.md) cluster abundances with [SPT-SZ](../entities/spt-sz.md) follow-up (`SPT-OMR`) instead of stacked weak lensing shifts $S_8$ from $0.68 \pm 0.04$ without projection modeling (`wo_PRJ`) up to $0.76 \pm 0.04$ with projection modeling (`w_PRJ`), and to $0.79 \pm 0.03$ when adding $z > 0.65$ SPT-SZ number counts (`SPT-NC`), restoring agreement with [Planck](../entities/planck.md) under both $\Lambda\mathrm{CDM} + \sum m_\nu$ and $w\mathrm{CDM} + \sum m_\nu$.[^costanzi-2021]

## Evidence

- **DES Y1 fiducial cluster + weak-lensing dataset and constraints:** Across $1,451\,\mathrm{deg}^2$, $6,464$ [redMaPPer](../entities/redmapper.md) ($v6.4.17$) clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$; $3,428$ in $[0.20, 0.35)$, $2,437$ in $[0.35, 0.50)$, and $599$ in $[0.50, 0.65]$) calibrated with $\sim 26$ million background galaxies over $R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$ yield $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$, $\sigma_8 = 0.85^{+0.04}_{-0.06}$, $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.650 \pm 0.037$, $\ln(10^{10} A_s) = 4.21 \pm 0.51$, and $h = 0.744 \pm 0.075$.[^abbott-2020]
- **Significance of tension with Planck 2018:** The fiducial [DES Year 1](../entities/des-y1.md) cluster posterior disagrees with [Planck](../entities/planck.md) 2018 CMB measurements at $4.0\sigma$ in $S_8$ and $6.7\sigma$ in the $\sigma_8\text{--}\Omega_{\rm m}$ plane (referred to as $> 5\sigma$ tension with [Planck](../entities/planck.md) 2018 in the subsequent multiwavelength reanalysis).[^abbott-2020][^costanzi-2021]
- **Simulation evidence for weak-lensing selection boost:** Post-unblinding tests in [Buzzard](../entities/buzzard.md) mock catalogs show that [redMaPPer](../entities/redmapper.md) optical selection induces an $\approx 10\text{--}25\%$ boost in the stacked surface mass density profile $\bar{\Sigma}(R)$, biasing derived weak-lensing cluster masses low by $\sim 20\text{--}30\%$.[^abbott-2020]
- **Independent SZ mass calibration and projection kernel:** Cross-matching [DES Year 1](../entities/des-y1.md) clusters with the $2500\,\mathrm{deg}^2$ [SPT-SZ](../entities/spt-sz.md) survey (`SPT-OMR`) shifts the inferred optical [mass-richness relation](../concepts/mass-richness-relation.md) normalization $A_\lambda$ systematically by $\approx 18\%$ ($\sim 15\text{--}20\%$) when including the projection-effect kernel (`PRJ`), and the full `DES-NC` + `SPT-OMR` + `SPT-NC` dataset prefers `PRJ` over a Gaussian background-only scatter model (`BKG`).[^costanzi-2021]

## Tradeoffs / Physical Mechanism

- **Optical selection bias in stacked weak lensing:** Optically selecting clusters by [cluster richness](../concepts/cluster-richness.md) $\lambda$ preferentially picks halos aligned with line-of-sight structures or triaxial orientations, boosting the stacked [weak-lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) profile $\bar{\Sigma}(R)$ by $\approx 10\text{--}25\%$ in [Buzzard](../entities/buzzard.md) simulations and depressing inferred weak-lensing masses by $\sim 20\text{--}30\%$, which pushes $\Omega_{\rm m}$ and $S_8$ artificially low relative to [Planck](../entities/planck.md).[^abbott-2020]
- **Projection-effect contamination at low richness:** Unmodeled line-of-sight [projection effects](../concepts/projection-effects.md) and incompleteness distort the observed richness scatter at $\lambda \ge 20$; accounting for them via the `PRJ` model shifts the mass–richness normalization $A_\lambda$ by $\approx 18\%$ and raises $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`).[^costanzi-2021]
- **SZ vs. optical selection tradeoffs:** Thermal Sunyaev-Zel'dovich selection in [SPT-SZ](../entities/spt-sz.md) is nearly mass-limited and largely immune to optical line-of-sight projections, making `SPT-OMR` an independent mass anchor that isolates low-richness optical weak-lensing systematics as the driver of the [DES Year 1](../entities/des-y1.md)–[Planck](../entities/planck.md) discrepancy.[^costanzi-2021]

## Related

- [DES Year 1](../entities/des-y1.md) — optical cluster abundance and weak-lensing dataset exhibiting low $S_8$ and $\Omega_{\rm m}$[^abbott-2020]
- [Planck](../entities/planck.md) — 2018 CMB benchmark in $4.0\sigma$ ($S_8$) / $6.7\sigma$ ($\sigma_8\text{--}\Omega_{\rm m}$) tension with fiducial DES Y1 cluster cosmology[^abbott-2020]
- [SPT-SZ](../entities/spt-sz.md) — SZ survey providing the `SPT-OMR` multiwavelength mass anchor and `SPT-NC` counts that resolve the tension[^costanzi-2021]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder whose selection induces the $\bar{\Sigma}(R)$ boost in low-richness clusters[^abbott-2020]
- [Buzzard](../entities/buzzard.md) — mock catalog suite used post-unblinding to diagnose the $\approx 10\text{--}25\%$ selection boost in $\bar{\Sigma}(R)$[^abbott-2020]
- [S8 Tension](../concepts/s8-tension.md) — broader cosmological discrepancy exemplified and diagnosed in this cluster-vs.-CMB comparison[^abbott-2020][^costanzi-2021]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — primary systematic identified as biasing DES Y1 weak-lensing masses low by $\sim 20\text{--}30\%$[^abbott-2020]
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight contamination and incompleteness modeled by `PRJ` to restore concordance with Planck[^costanzi-2021]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint optical + SZ mass-calibration strategy used to resolve the tension[^costanzi-2021]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — scaling relation whose normalization $A_\lambda$ shifts by $\approx 18\%$ under projection modeling[^costanzi-2021]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological inference framework combining cluster counts and mass calibration[^abbott-2020][^costanzi-2021]

## Source History

- [abbott-2020](../sources/abbott-2020.md) — reported the fiducial DES Y1 cluster + weak-lensing constraints ($S_8 = 0.650 \pm 0.037$, $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$), quantified the $4.0\sigma$ ($S_8$) and $6.7\sigma$ ($\sigma_8\text{--}\Omega_{\rm m}$) tension with Planck 2018, and identified a $\approx 10\text{--}25\%$ selection boost in $\bar{\Sigma}(R)$ in Buzzard simulations.[^abbott-2020]
- [costanzi-2021](../sources/costanzi-2021.md) — reanalyzed DES Y1 cluster counts with SPT-SZ multiwavelength follow-up (`SPT-OMR`) and projection-effect modeling (`PRJ`), shifting $A_\lambda$ by $\approx 18\%$ and raising $S_8$ to $0.76 \pm 0.04$ ($0.79 \pm 0.03$ with `SPT-NC`) to restore concordance with Planck.[^costanzi-2021]

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. 2021.
