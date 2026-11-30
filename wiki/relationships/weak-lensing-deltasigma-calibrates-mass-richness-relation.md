---
type: Relationship
title: "Weak Lensing Calibrates the Mass-Richness Relation"
description: "Stacked weak gravitational lensing excess surface mass density profiles provide the absolute halo mass anchor for the optical cluster mass-richness scaling relation, though unmodeled optical selection and projection biases can distort inferred masses and cosmological constraints."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration"]
relation: "calibrates"
between: ["concepts/weak-lensing-deltasigma", "concepts/mass-richness-relation"]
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
  - id: "mcclintock-2019"
    resource: "../sources/mcclintock-2019.md"
    title: "Dark Energy Survey Year 1 results: weak lensing mass calibration of redMaPPer galaxy clusters"
    author: "human:mcclintock-t"
    last_modified: 2019-01-01T00:00:00Z
---

# Weak Lensing Calibrates the Mass-Richness Relation

## Summary

In optical [Cluster Cosmology](../concepts/cluster-cosmology.md), galaxy cluster abundances depend on both the underlying [Halo Mass Function](../concepts/halo-mass-function.md) and the scaling between halo mass and observable [Cluster Richness](../concepts/cluster-richness.md).[^abbott-2020] Stacked [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) measurements calibrate this [Mass-Richness Relation](../concepts/mass-richness-relation.md) by providing a direct, nearly model-independent gravitational probe of the mean cluster mass $M_{200\mathrm{m}}$ in bins of richness $\lambda$ and redshift $z$.[^mcclintock-2019]

In [DES Year 1](../entities/des-y1.md), stacked $\Delta\Sigma(R)$ profiles of [redMaPPer](../entities/redmapper.md) clusters achieved a $5.0\%$ total uncertainty on the mass-richness normalization and served as the mass anchor for the flagship cluster abundance analysis.[^mcclintock-2019][^abbott-2020] However, combining those weak-lensing-calibrated masses with cluster counts produced an unexpectedly low $S_8 = 0.650 \pm 0.037$, prompting post-unblinding and [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) studies that traced the discrepancy to unmodeled [Optical Selection Bias](../concepts/optical-selection-bias.md) and weak-lensing systematics at low richness.[^abbott-2020][^costanzi-2021]

## Key Differences

Rather than a comparison between two independent observables, this relationship describes a **calibration pipeline** in which stacked weak lensing supplies the absolute mass scale required to break the degeneracy between cosmological parameters ($\Omega_{\rm m}$, $\sigma_8$) and the mass-richness normalization in cluster count analyses.[^mcclintock-2019][^abbott-2020] When stacked $\Delta\Sigma(R)$ is replaced by a nearly mass-limited Sunyaev-Zel'dovich anchor from the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) alongside full [Projection Effects](../concepts/projection-effects.md) modeling, the inferred mass-richness scale shifts systematically and concordance in $S_8$ with external probes is restored.[^costanzi-2021]

## Evidence

- **DES Y1 stacked $\Delta\Sigma(R)$ mass calibration:** Using METACALIBRATION shear ($6.28\,\mathrm{arcmin}^{-2}$) across $\sim 1,500\,\mathrm{deg}^2$ and $> 6,500$ [redMaPPer](../entities/redmapper.md) clusters ($\lambda \ge 20$, $0.2 \le z \le 0.65$), [McClintock et al. (2019)](../sources/mcclintock-2019.md) fit $M_{200\mathrm{m}}(\lambda, z)$ at pivot $\lambda_0 = 40$, $z_0 = 0.35$ to obtain $M_0 = [3.081 \pm 0.075\,(\mathrm{stat}) \pm 0.133\,(\mathrm{sys})] \times 10^{14}\,\mathrm{M}_\odot$ ($2.4\%$ statistical, $4.3\%$ systematic, $5.0\%$ total precision), richness slope $F_\lambda = 1.356 \pm 0.051\,(\mathrm{stat}) \pm 0.008\,(\mathrm{sys})$, and redshift index $G_z = -0.30 \pm 0.30\,(\mathrm{stat}) \pm 0.06\,(\mathrm{sys})$.[^mcclintock-2019]
- **Precision gain over DES SV:** The DES Y1 $\Delta\Sigma$ calibration reduced total mass-normalization uncertainty from $11.2\%$ in DES Science Verification ($9.4\%$ statistical, $6.1\%$ systematic) to $5.0\%$.[^mcclintock-2019]
- **Joint cluster counts and weak-lensing cosmology:** Modeling 12 cluster counts $\mathbf{N}$ and 12 mean weak-lensing masses $\mathbf{M}_{\rm WL}$ ($6,464$ clusters over $1,451\,\mathrm{deg}^2$, $\sim 26$ million background galaxies over $R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$), [Abbott et al. (2020)](../sources/abbott-2020.md) constrained $\log M_1 = 12.37 \pm 0.11\,[h^{-1}M_\odot]$, slope $\alpha = 0.748 \pm 0.045$, redshift evolution $\epsilon = -0.07 \pm 0.28$, and intrinsic scatter $\sigma_{\rm intr} < 0.325$ (95% CL), alongside $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$ ($\chi^2 = 22.33$, $\nu_{\rm eff} = 18.65$, $\mathrm{PTE} = 0.25$).[^abbott-2020]
- **Optical selection bias in simulations:** Post-unblinding tests in [Buzzard](../entities/buzzard.md) mock catalogs demonstrated that `redMaPPer` selection boosts the stacked mass density profile $\bar{\Sigma}(R)$ by $\approx 10\text{--}25\%$, biasing weak-lensing-derived masses low by $\sim 20\text{--}30\%$.[^abbott-2020]
- **Independent SZ re-calibration:** Replacing DES Y1 stacked weak-lensing calibration with [SPT-SZ](../entities/spt-sz.md) follow-up data and a full projection-effect kernel (**PRJ**) shifts the optical mass-richness normalization $A_\lambda$ by $\approx 18\%$ ($\sim 15\text{--}20\%$) and raises $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`, DES+SPT) and $0.79 \pm 0.03$ when combined with SPT-SZ number counts, resolving the [S_8 Tension](../concepts/s8-tension.md) with [Planck](../entities/planck.md) ($4.0\sigma$ in $S_8$ in Abbott et al. 2020) and DES Y1 $3\times 2\mathrm{pt}$ ($2.4\sigma$).[^abbott-2020][^costanzi-2021]

## Tradeoffs / Physical Mechanism

- **Halo-model forward modeling:** Extracting mean cluster masses from stacked $\Delta\Sigma(R)$ requires a [Halo Model](../concepts/halo-model.md) combining a truncated NFW 1-halo profile, a linear-power-spectrum 2-halo term with Tinker et al. (2010) halo bias, and an X-ray-calibrated Gamma-distributed [Cluster Miscentering](../concepts/miscentering.md) kernel, together with corrections for shear calibration, source photometric redshifts, cluster member dilution (boost factors), halo triaxiality, and line-of-sight projections.[^mcclintock-2019]
- **Optical selection bias and projection contamination:** Because optical cluster finders assign richness along the line of sight, clusters selected at fixed $\lambda$ preferentially sit in aligned large-scale structure or prolate orientations, boosting $\bar{\Sigma}(R)$ in a way that standard isotropic lensing mass models underestimate—particularly at low richness—thereby depressing inferred weak-lensing masses and driving $S_8$ artificially low.[^abbott-2020][^costanzi-2021]
- **Comparison with multiwavelength anchors:** Thermal SZ selection in [SPT-SZ](../entities/spt-sz.md) is nearly mass-limited and largely immune to optical line-of-sight [Projection Effects](../concepts/projection-effects.md), providing an orthogonal check on weak-lensing mass-richness calibration and enabling direct discrimination between Gaussian background-only scatter (**BKG**) and projection-effect (**PRJ**) models.[^costanzi-2021]

## Related

- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — source observable stacked to infer cluster mass profiles
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — target scaling relation $P(\lambda \mid M, z)$ calibrated by $\Delta\Sigma$
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — selection-induced boost in $\bar{\Sigma}(R)$ that biases weak-lensing masses low by $\sim 20\text{--}30\%$
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight contamination shifting inferred mass-richness scale $A_\lambda$ by $\approx 18\%$
- [Cluster Miscentering](../concepts/miscentering.md) — radial offset kernel required in the $\Delta\Sigma(R)$ halo model
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — alternative SZ-based mass calibration via [SPT-SZ](../entities/spt-sz.md) that resolves the DES Y1 $S_8$ tension
- [S_8 Tension](../concepts/s8-tension.md) — discrepancy exposed when unmodeled weak-lensing selection bias lowered DES Y1 cluster $S_8$

## Source History

- [mcclintock-2019](../sources/mcclintock-2019.md) — Performed blind stacked $\Delta\Sigma(R)$ weak-lensing mass calibration of DES Y1 `redMaPPer` clusters to $5.0\%$ total normalization precision.
- [abbott-2020](../sources/abbott-2020.md) — Combined DES Y1 cluster counts with stacked weak-lensing mass estimates for cosmology, yielding $S_8 = 0.650 \pm 0.037$ and identifying a $10\text{--}25\%$ selection boost in $\bar{\Sigma}(R)$ in Buzzard mocks.
- [costanzi-2021](../sources/costanzi-2021.md) — Re-calibrated DES Y1 cluster abundances using SPT-SZ multiwavelength data and projection-effect modeling, confirming low-richness weak-lensing/optical-selection systematics as the driver of the DES Y1 tension.

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. 2021.
[^mcclintock-2019]: Dark Energy Survey Year 1 results: weak lensing mass calibration of redMaPPer galaxy clusters. McClintock, T. 2019.
