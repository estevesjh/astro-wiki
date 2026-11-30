---
type: Relationship
title: "Optical Selection Bias in the Mass-Richness Relation"
description: "Optical cluster selection bias correlates richness residuals with projected surface mass density along the line of sight, inflating stacked weak-lensing signals and biasing the inferred halo mass–richness scaling relation."
tags: ["cluster-cosmology", "selection-bias", "weak-lensing", "projection-effects"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:57:50Z }
relation: "biases"
between: ["concepts/optical-selection-bias", "concepts/mass-richness-relation"]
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
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
---

# Optical Selection Bias in the Mass-Richness Relation

## Summary

In optical [Cluster Cosmology](../concepts/cluster-cosmology.md), cosmological inference relies on calibrating the halo [Mass-Richness Relation](../concepts/mass-richness-relation.md) $P(\lambda \mid M, z)$—often via stacked weak gravitational lensing profiles of richness-selected cluster samples.[^wu-2022] [Optical Selection Bias](../concepts/optical-selection-bias.md) arises when selection on observed [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ preferentially picks haloes whose [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) $\Delta\Sigma(R)$ and surface mass density $\Sigma(R)$ are boosted relative to the true underlying halo mass distribution.[^abbott-2020][^wu-2022] When unmodeled, this boost distorts both the richness scatter kernel and the weak-lensing mass calibration, shifting the inferred normalization of the mass–richness scaling relation and driving spurious cosmological parameter tensions.[^abbott-2020][^costanzi-2021]

Simulations and multiwavelength cross-calibrations establish that this bias is predominantly driven by [Projection Effects](../concepts/projection-effects.md) from correlated large-scale structure along the line of sight rather than intrinsic halo properties such as triaxiality or concentration.[^wu-2022][^euclid-2026] In [DES Y1](../entities/des-y1.md), unmodeled optical selection bias lowered derived weak-lensing masses by $\sim 20\text{--}30\%$ and contributed to a low $S_8 = 0.650 \pm 0.037$, whereas replacing optical lensing calibration with SZ mass anchors and explicit projection-effect modeling shifted the mass–richness normalization $A_\lambda$ by $\approx 18\%$ and restored concordance with external probes.[^abbott-2020][^costanzi-2021] Forward-modeling frameworks such as **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) for **Euclid** (`entities/euclid`, candidate) calibrate this selection bias directly at the particle level alongside [Miscentering](../concepts/miscentering.md) and baryonic feedback.[^euclid-2026]

## Key Differences

Rather than treating $P(\lambda \mid M, z)$ and the stacked weak-lensing signal as independent observables conditioned only on halo mass, accounting for optical selection bias alters how richness-selected mass calibration is interpreted and modeled:[^costanzi-2021][^wu-2022]

- **Unbiased vs. richness-selected lensing profiles:** Richness selection introduces a positive covariance between $\ln\lambda$ and $\ln\Sigma(r_p)$ at fixed $M_{\mathrm{vir}}$, boosting $\Sigma(r_p)$ by $10\text{--}20\%$ around $r_p \approx 1\,\mathrm{pMpc}$ and amplifying $\Delta\Sigma(r_p)$ by $20\text{--}60\%$ at $r_p > 10\,\mathrm{pMpc}$ relative to a mass-selected sample.[^wu-2022]
- **Unmodeled vs. projection-corrected $P(\lambda \mid M, z)$:** Neglecting line-of-sight projection contamination (as in a Gaussian background-only scatter model) underestimates weak-lensing-calibrated cluster masses in low-richness bins and biases the mass–richness normalization $A_\lambda$ by $\approx 18\%$ ($\sim 15\text{--}20\%$), whereas modeling the full projection-effect kernel (**PRJ**) accounts for contamination and incompleteness.[^abbott-2020][^costanzi-2021]
- **Optical-only vs. multiwavelength mass anchors:** Whereas optical weak-lensing calibration of low-richness [redMaPPer](../entities/redmapper.md) clusters is susceptible to correlated line-of-sight structure, thermal Sunyaev-Zel'dovich selection in [SPT-SZ](../entities/spt-sz.md) is nearly mass-limited and largely immune to optical projection effects, providing an independent check on $P(\lambda \mid M, z)$.[^costanzi-2021]

## Evidence

- **DES Y1 mass–richness tension and Buzzard boost:** In [DES Y1](../entities/des-y1.md), jointly modeling $6,464$ [redMaPPer](../entities/redmapper.md) ($v6.4.17$) clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$) over $1,451\,\mathrm{deg}^2$ with stacked weak lensing ($R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$) yielded richness–mass parameters $\log M_1 = 12.37 \pm 0.11\,[h^{-1}M_\odot]$, $\alpha = 0.748 \pm 0.045$, $\epsilon = -0.07 \pm 0.28$, and $\sigma_{\rm intr} < 0.325$ (95% CL), alongside $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and $S_8 = 0.650 \pm 0.037$ ($4.0\sigma$ in $S_8$ and $6.7\sigma$ in $\sigma_8\text{--}\Omega_{\rm m}$ from [Planck](../entities/planck.md) 2018, and $2.4\sigma$ from DES Y1 $3\times2\mathrm{pt}$).[^abbott-2020] Post-unblinding tests on [Buzzard](../entities/buzzard.md) simulations revealed that `redMaPPer` selection boosts the stacked surface mass density $\bar{\Sigma}(R)$ by $\approx 10\text{--}25\%$, lowering inferred weak-lensing masses by $\sim 20\text{--}30\%$.[^abbott-2020]
- **SPT-SZ multiwavelength recalibration:** Reanalyzing the DES Y1 cluster counts ($\sim 6500$ clusters, $\lambda > 20$, $0.2 < z < 0.65$) with [SPT-SZ](../entities/spt-sz.md) follow-up (`SPT-OMR`) instead of stacked weak lensing shows that incorporating the projection-effect scatter model (**PRJ**) shifts the inferred mass–richness normalization $A_\lambda$ systematically by $\approx 18\%$ ($\sim 15\text{--}20\%$).[^costanzi-2021] With projection effects modeled, $S_8$ increases from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`, DES+SPT) and $0.79 \pm 0.03$ when adding high-$z$ SPT-SZ number counts ($z > 0.65$), while the combined dataset prefers **PRJ** over a Gaussian background-only (**BKG**) scatter model.[^costanzi-2021]
- **Mock calibration on Buzzard (DES Y1 and DES Y3):** Centering `redMaPPer` ($v6.4.22$) on true halo centers in [Buzzard](../entities/buzzard.md) for [DES Y1](../entities/des-y1.md) and [DES Y3](../entities/des-y3.md) isolates selection bias from miscentering and shows a $10\text{--}20\%$ boost in $\Sigma(r_p)$ peaking near $r_p \approx 1\,\mathrm{pMpc}$ and vanishing by $r_p \gtrsim 20\,\mathrm{pMpc}$.[^wu-2022] Because $\Delta\Sigma(r_p) = \bar{\Sigma}(< r_p) - \Sigma(r_p)$ integrates interior surface densities, this inner boost propagates into a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]
- **Euclid forward-modeling across redshift:** Using **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) on the **PICCOLO** (`entities/piccolo`, candidate) $N$-body suite with a **Flagship2** (`entities/flagship2`, candidate) HOD and neural-network emulation of **RICH-CL** (`entities/rich-cl`, candidate), correlated large-scale structure enhances the stacked surface-density profile near the 1-halo to 2-halo transition ($R \simeq 1\,h^{-1}\,\mathrm{Mpc}$) by $20\text{--}40\%$, remaining at a few percent for $z \lesssim 0.7$ and growing substantially at $z \gtrsim 0.7$.[^euclid-2026]

## Tradeoffs / Physical Mechanism

At fixed dark matter halo mass $M_{\mathrm{vir}}$, the residuals of logarithmic richness $\ln\lambda$ and logarithmic projected surface mass density $\ln\Sigma(r_p)$ are positively correlated.[^wu-2022] An analytical bivariate log-normal model parameterized by the residual correlation coefficient $r(r_p)$ and lensing scatter $\sigma_{\ln\Sigma|M}(r_p)$ reproduces the full mock selection bias across radial scales and richness bins.[^wu-2022] Physically, this correlation is driven predominantly by correlated large-scale structure and spurious member galaxies located within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the line of sight—outside the halo virial radius—which simultaneously inflate $\lambda$ and the projected lensing signal.[^wu-2022][^euclid-2026] Conditioning simultaneously on halo mass, concentration $c_{\mathrm{vir}}$, and triaxial orientation $\cos i$ leaves the selection bias virtually unchanged, ruling out halo orientation bias as the primary cause.[^wu-2022]

In practical mass-calibration pipelines, optical selection bias also couples with other radial systematics: [Miscentering](../concepts/miscentering.md) suppresses the inner lensing profile ($r \lesssim 0.1\text{--}0.5\,h^{-1}\,\mathrm{Mpc}$) and interacts non-trivially with baryonic feedback to shape the total radial selection bias, though pure baryonic effects calibrated against [Magneticum](../entities/magneticum.md) remain sub-dominant ($\sim 2\%$) beyond $r \gtrsim 0.3\,h^{-1}\,\mathrm{Mpc}$ and match hydrodynamical references within $2\%$ over $r \in [0.1, 5]\,h^{-1}\,\mathrm{Mpc}$.[^euclid-2026] Mitigating this bias in $P(\lambda \mid M, z)$ calibration requires either forward-modeling the correlated richness–lensing selection in simulations, restricting stacked lensing fits to less-biased radial regimes while modeling the projection kernel, or anchoring low-richness optical catalogs with [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) from SZ or X-ray observables.[^abbott-2020][^costanzi-2021][^wu-2022][^euclid-2026]

## Related

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — source systematic boosting stacked lensing profiles of richness-selected clusters
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — target scaling relation $P(\lambda \mid M, z)$ whose normalization and scatter are skewed when selection bias is unmodeled
- [Projection Effects](../concepts/projection-effects.md) — dominant physical driver of correlated richness and lensing residuals within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — stacked lensing observable $\Delta\Sigma(r_p)$ carrying the $20\text{--}60\%$ large-scale amplification
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — independent SZ mass anchoring that isolates low-richness optical lensing systematics
- [S8 Tension](../concepts/s8-tension.md) — cosmological tension in DES Y1 clusters driven in part by unmodeled selection bias
- [Weak Lensing DeltaSigma Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — baseline lensing calibration pathway disrupted by optical selection bias
- [Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) — upstream link explaining the line-of-sight origin of the selection boost
- [Optical Selection Bias Validates on Buzzard](../relationships/optical-selection-bias-validates-on-buzzard.md) — simulation characterization of the `redMaPPer` selection boost

## Source History

- [abbott-2020](../sources/abbott-2020.md) — uncovered a $20\text{--}30\%$ weak-lensing mass bias and $10\text{--}25\%$ $\bar{\Sigma}(R)$ boost in Buzzard following the low-$S_8$ DES Y1 cluster unblinding.
- [costanzi-2021](../sources/costanzi-2021.md) — demonstrated via DES Y1 + SPT-SZ calibration that modeling projection effects shifts the mass–richness scale $A_\lambda$ by $\approx 18\%$ and resolves the DES Y1 $S_8$ tension.
- [wu-2022](../sources/wu-2022.md) — formulated the bivariate log-normal model of $\ln\lambda\text{--}\ln\Sigma$ residual correlation and traced selection bias to correlated structure within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$.
- [euclid-2026](../sources/euclid-2026.md) — built `CosmoPostProcess` to forward-model redshift-dependent projection selection bias ($20\text{--}40\%$ near $R \simeq 1\,h^{-1}\,\mathrm{Mpc}$) jointly with miscentering and baryonic physics for Euclid.

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. 2021.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
