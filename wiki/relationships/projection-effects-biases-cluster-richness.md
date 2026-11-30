---
type: Relationship
title: "Projection Effects Bias Optical Cluster Richness"
description: "Line-of-sight projection effects from correlated and uncorrelated structures inflate and skew optical richness estimates relative to intrinsic halo richness, biasing cluster mass calibration and cosmological constraints."
tags: ["cluster-cosmology", "projection-effects", "cluster-richness"]
relation: "biases"
between: ["concepts/projection-effects", "concepts/cluster-richness"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:57:50Z }
sources:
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

# Projection Effects Bias Optical Cluster Richness

## Summary

Optical galaxy cluster finders such as the [redMaPPer cluster finder](../entities/redmapper.md) identify clusters as overdensities of red-sequence galaxies in photometric surveys, where line-of-sight resolution is limited by photometric redshift uncertainties ($\Delta z \sim 0.02$).[^costanzi-2019][^sunayama-2020] Because of this finite redshift resolution, galaxies residing in foreground or background halos and unassociated large-scale structure along the line of sight are assigned non-zero membership probabilities and mistaken for true cluster members.[^costanzi-2019][^sunayama-2020] These [Line-of-sight projection effects](../concepts/projection-effects.md) perturb the observed [optical richness](../concepts/cluster-richness.md) $\lambda^{\rm ob}$ relative to the true intrinsic richness $\lambda^{\rm tr}$, introducing skewed, non-Gaussian scatter and a systematic bias into the [mass-richness relation](../concepts/mass-richness-relation.md).[^costanzi-2019][^costanzi-2021]

Unmodeled richness perturbations propagate directly into [cluster cosmology](../concepts/cluster-cosmology.md) and [weak-lensing mass calibration](../concepts/weak-lensing-deltasigma.md): selecting clusters above an observed $\lambda$ threshold preferentially picks up systems aligned with line-of-sight filaments or projected mass, shifting the inferred mass–richness normalization $A_\lambda$ and biasing $S_8$ if ignored.[^costanzi-2019][^costanzi-2021][^sunayama-2020][^wu-2022]

## Key Differences

Because this relationship captures a systematic bias rather than a direct comparison, the primary distinction is between modeling observed richness solely with symmetric background noise versus accounting for full line-of-sight projections:

- **Background-only scatter (`BKG` / log-normal scatter):** Assumes richness perturbations arise only from uncorrelated photometric/background noise ($\Delta^{\rm bkg}$) or symmetric log-normal scatter around the intrinsic richness, neglecting the skewed halo-projection tail and correlated large-scale structure.[^costanzi-2019][^costanzi-2021]
- **Full projection-effect modeling (`PRJ`):** Decomposes richness perturbations into uncorrelated background noise $\Delta^{\rm bkg}$ and a halo-projection term $\Delta^{\rm prj}$ via $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$, accounting for line-of-sight contamination, incompleteness, and correlated structure within cylindrical projection scales ($\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$).[^costanzi-2019][^costanzi-2021][^sunayama-2020][^wu-2022]

## Evidence

- **Probabilistic calibration in SDSS and DES:** By injecting synthetic clusters at $10{,}000$ random positions in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 mask and projecting halos in $N$-body light-cone simulations with a calibrated redshift kernel $w(\Delta z, z)$ and geometric overlap factor $f^A_{ij}$, Costanzi et al. (2019) quantify $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ and show that ignoring projection effects in the observable–mass relation biases $S_8 \equiv \sigma_8 (\Omega_{\rm m}/0.3)^{1/2}$ by $\Delta S_8 = 0.05$, exceeding twice the posterior uncertainty for a [DES Year 1](../entities/des-y1.md)-like cluster abundance analysis aiming for $\approx 5\%$ mass calibration accuracy.[^costanzi-2019]
- **Line-of-sight halo clustering variance:** On random mock catalogues, an analytic Poisson projection model reproduces the mean richness shift $\bar{\Delta}^{\rm prj}$ with only a slight positive bias, but underpredicts ${\rm Var}(\Delta^{\rm prj})$ by $\sim 10\% - 20\%$ because projected halos are clustered along the line of sight.[^costanzi-2019]
- **Multiwavelength test in DES Y1 + SPT-SZ:** Reanalyzing $\sim 6500$ [DES Year 1](../entities/des-y1.md) `redMaPPer` clusters ($\lambda > 20$, $0.2 < z < 0.65$) with mass-limited [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) follow-up data (`SPT-OMR`) and high-redshift SZ counts (`SPT-NC`), Costanzi et al. (2021) find that including the projection-effect kernel shifts the inferred optical mass–richness scale $A_\lambda$ systematically by $\approx 18\%$ ($\sim 15\text{--}20\%$).[^costanzi-2021]
- **Cosmological impact and model preference:** With `SPT-OMR` calibration in flat $\Lambda\mathrm{CDM}$, projection corrections shift $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`) and $0.79 \pm 0.03$ when combined with `SPT-NC`, resolving the DES20 [S8 tension](../concepts/s8-tension.md) ($S_8 = 0.65 \pm 0.04$) with [Planck Collaboration / CMB](../entities/planck.md) constraints, while the full joint dataset prefers the **PRJ** model over **BKG**.[^costanzi-2021]
- **Mock filament-alignment and boosted observables:** Using $N$-body mock red-sequence catalogues at $z \approx 0.25$ with a `redMaPPer`-like cylindrical [percolation](../concepts/percolation.md) finder ($d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$) compared against isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) predictions, Sunayama et al. (2020) show that a $\sim 30\%$ subsample of heavily projected clusters (identified by low true member fraction $f_{\rm true}$) drives large-scale 2-halo boosts of up to $\sim 1.2\times$ ($\approx 20\%$) in stacked lensing $\Delta\Sigma(R)$ and $\sim 1.4\times$ ($\approx 40\%$) in projected clustering $w_{\rm p}(R)$.[^sunayama-2020]
- **Correlated richness–lensing residuals in Buzzard:** Using `redMaPPer` v6.4.22 centered on true dark matter halo centres in [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md), Wu (2022) demonstrates that residuals of $\ln\lambda$ and $\ln\Sigma(r_p)$ at fixed halo mass $M_{\mathrm{vir}}$ are positively correlated due to spurious member galaxies and correlated structure within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the line of sight, producing a $10\text{--}20\%$ bias in $\Sigma(r_p)$ (peaking at $r_p \approx 1\,\mathrm{pMpc}$) and a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]

## Tradeoffs / Physical Mechanism

- **Finite photometric redshift resolution and cylindrical aperture:** Photometric red-sequence cluster finders integrate galaxy membership probabilities over line-of-sight distances spanning tens of megaparsecs ($\Delta z \sim 0.02$; cylindrical scales $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$), mixing true virialized cluster members with foreground and background galaxies.[^costanzi-2019][^sunayama-2020][^wu-2022]
- **Correlated large-scale structure vs. halo triaxiality:** Optical richness selection preferentially captures clusters embedded within cosmic filaments aligned along the line of sight, creating a positive correlation between richness residuals $\ln\lambda$ and projected surface mass density $\ln\Sigma(r_p)$ at fixed mass.[^sunayama-2020][^wu-2022] Conditioning simultaneously on halo mass, concentration $c_{\mathrm{vir}}$, and triaxial orientation $\cos i$ leaves the [optical selection bias](../concepts/optical-selection-bias.md) virtually intact, establishing line-of-sight projections outside the virial radius—rather than intrinsic halo triaxiality—as the primary physical driver.[^sunayama-2020][^wu-2022]
- **Percolation and blending coupling:** Because $1\%$ of `redMaPPer` detections with $\lambda \geq 20$ map to halos already assigned to a richer system (with $99\%$ mapping to unique halos), projection effects also interact with cluster finder percolation and blending.[^costanzi-2019]
- **Mitigation via multiwavelength anchors vs. forward modeling:** [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) using SZ-selected catalogs such as [SPT-SZ](../entities/spt-sz.md) is nearly mass-limited and largely immune to optical line-of-sight projections, providing an empirical check on $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$, whereas purely optical analyses must explicitly forward-model $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ and correlated richness–lensing selection biases.[^costanzi-2019][^costanzi-2021][^wu-2022]

## Related

- [Projection Effects](../concepts/projection-effects.md) — Source systematic arising from foreground/background and correlated line-of-sight structure.
- [Cluster Richness](../concepts/cluster-richness.md) — Target optical observable ($\lambda$) perturbed and biased by projected galaxies.
- [Projection Effects Bias Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) — Downstream selection bias in richness-selected cluster samples.
- [Projection Effects Bias Stacked Weak Lensing](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — Impact of richness projection scatter on stacked $\Delta\Sigma(R)$ profiles.
- [Miscentering Biases Optical Cluster Richness](../relationships/miscentering-biases-cluster-richness.md) — Complementary observational systematic affecting `redMaPPer` richness estimates.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relation $P(\lambda \mid M, z)$ whose normalization $A_\lambda$ and scatter are shifted by projection effects.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Selection bias driven primarily by correlated $\ln\lambda$–$\ln\Sigma$ residuals from projections.
- [redMaPPer cluster finder](../entities/redmapper.md) — Primary optical cluster finder in which these richness projection effects are characterized.

## Source History

- [costanzi-2019](../sources/costanzi-2019.md) — Developed the empirical random-point and $N$-body light-cone framework for $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ and quantified the $\Delta S_8 = 0.05$ bias from neglecting projection effects.
- [sunayama-2020](../sources/sunayama-2020.md) — Demonstrated using $N$-body mocks and **Dark Emulator** (`entities/dark-emulator`, candidate) that a $\sim 30\%$ heavily projected subsample aligned with line-of-sight filaments drives large-scale boosts in lensing and clustering.
- [costanzi-2021](../sources/costanzi-2021.md) — Validated the projection-effect model (`PRJ`) against `BKG` using DES Y1 cluster counts and SPT-SZ multiwavelength data, measuring an $\approx 18\%$ shift in $A_\lambda$ and resolving the DES Y1 $S_8$ tension.
- [wu-2022](../sources/wu-2022.md) — Established on [Buzzard mock galaxy catalogs](../entities/buzzard.md) that correlated projection effects within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$—rather than halo triaxiality or concentration—drive optical richness–lensing selection bias.

[^costanzi-2019]: "Modelling projection effects in optically selected cluster catalogues." Costanzi, M. et al. 2019 (2019MNRAS.482..490C).
[^costanzi-2021]: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data." Costanzi, M. et al. 2021 (2021PhRvD.103d3522C).
[^sunayama-2020]: "The impact of projection effects on cluster observables: stacked lensing and projected clustering." Sunayama, Tomomi et al. 2020 (2020MNRAS.496.4468S).
[^wu-2022]: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing." Wu, Hao-Yi. 2022 (2022MNRAS.515.4471W).
