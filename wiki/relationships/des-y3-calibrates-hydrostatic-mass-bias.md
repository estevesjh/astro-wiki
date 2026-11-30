---
type: Relationship
title: "DES Y3 Weak Lensing Calibrates Hydrostatic Mass Bias"
description: "DES Y3 weak-lensing shear measurements directly calibrate the hydrostatic mass bias (1 - b) and absolute mass scale of X-ray-anchored Sunyaev-Zel'dovich and multiwavelength galaxy cluster samples."
tags: ["relationship", "calibrates"]
relation: "calibrates"
between: ["entities/des-y3", "concepts/hydrostatic-mass-bias"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "aymerich-2026"
    resource: "../sources/aymerich-2026.md"
    title: "Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations"
    author: "human:aymerich-g"
    last_modified: 2026-01-01T00:00:00Z
  - id: "bocquet-2025"
    resource: "../sources/bocquet-2025.md"
    title: "Multiprobe cosmology from the abundance of SPT clusters and DES galaxy clustering and weak lensing"
    author: "human:bocquet-s"
    last_modified: 2025-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "singh-2025"
    resource: "../sources/singh-2025.md"
    title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
    author: "human:singh-a"
    last_modified: 2025-01-01T00:00:00Z
---

# DES Y3 Weak Lensing Calibrates Hydrostatic Mass Bias

## Summary

Weak gravitational lensing measurements from [DES Year 3](../entities/des-y3.md) provide an empirical, hydrostatic-equilibrium-free anchor for the absolute mass scale of galaxy clusters, enabling direct calibration of the [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) $(1 - b)$ defined via $M_{\rm HSE} = (1-b) M_{\rm true}$.[^shin-2026] Across wide-area overlaps spanning $\sim 3,567\text{--}4,600~\mathrm{deg}^2$ with major [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) surveys, [DES Year 3](../entities/des-y3.md) tangential shear profiles and [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) measurements constrain $(1-b)$ simultaneously with [Cluster Cosmology](../concepts/cluster-cosmology.md) parameters or cluster observable-mass scaling relations.[^aymerich-2026][^shin-2026][^bocquet-2025][^singh-2025]

For X-ray-anchored SZ samples such as [Planck](../entities/planck.md) PSZ2 (with [Chandra](../entities/chandra.md) hydrostatic masses) and [ACT](../entities/act.md) DR5, [DES Year 3](../entities/des-y3.md) shear calibration yields constant-$(1-b)$ values in the $\sim 0.74\text{--}0.85$ range while revealing significant evidence for mass- or redshift-dependent evolution in the bias when those dependencies are freed.[^aymerich-2026][^shin-2026] Complementary [DES Year 3](../entities/des-y3.md) calibrations of [SPT-SZ](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) clusters demonstrate that cluster-by-cluster and rescaled self-similar weak-lensing profiles can calibrate SZ and optical scaling relations directly without relying on hydrostatic equilibrium assumptions.[^bocquet-2025][^singh-2025]

## Key Differences

Because this relationship is `calibrates`, the primary impact lies in how [DES Year 3](../entities/des-y3.md) weak-lensing modeling breaks the degeneracy between cluster mass normalization and cosmological growth parameters while exposing evolution in $(1-b)$:[^aymerich-2026][^shin-2026]

- **Constant vs. evolving $(1-b)$:** Fixing a constant hydrostatic mass bias gives $(1-b) = 0.844^{+0.055}_{-0.062}$ for [Planck](../entities/planck.md) PSZ2 + [Chandra](../entities/chandra.md) + [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) and $1 - b = 0.74^{+0.06}_{-0.05}$ for [ACT](../entities/act.md) DR5, whereas freeing mass or redshift evolution reveals an additional mass-evolution slope $\alpha = 0.272 \pm 0.094$ in PSZ2 and redshift evolution at $99.95\%$ significance in [ACT](../entities/act.md) DR5.[^aymerich-2026][^shin-2026]
- **Forward-modeling at the profile level vs. joint number-count fits:** [ACT](../entities/act.md) DR5 calibration forward-models individual cluster reduced tangential shear profiles from each cluster's redshift and $M_{\rm SZ}$ before stacking so the measured data vector remains independent of model parameters, whereas [Planck](../entities/planck.md) PSZ2 calibration fits cluster number counts and $(1-b)$ simultaneously with [DES Year 3](../entities/des-y3.md) shear profiles.[^aymerich-2026][^shin-2026]
- **Bypassing hydrostatic equilibrium entirely:** In [SPT-SZ](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) analyses, [DES Year 3](../entities/des-y3.md) weak lensing calibrates SZ and optical [Mass-Richness Relation](../concepts/mass-richness-relation.md) parameters directly via individual 1-halo lensing profiles or self-similar rescaled $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ profiles, avoiding hydrostatic mass assumptions altogether.[^bocquet-2025][^singh-2025]

## Evidence

- **[Planck](../entities/planck.md) PSZ2 + [Chandra](../entities/chandra.md) + [DES Year 3](../entities/des-y3.md) (439 clusters):** Simultaneously fitting PSZ2 number counts, [Chandra](../entities/chandra.md)-calibrated SZ hydrostatic masses, and [DES Year 3](../entities/des-y3.md) shear profiles (with [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md), visually identified brightest cluster galaxy centres, and [BPZ](../entities/bpz.md) photometric redshifts) yields $(1-b) = 0.844^{+0.055}_{-0.062}$ and $S_8 = 0.791^{+0.023}_{-0.021}$ ($\Omega_{\rm m} = 0.312^{+0.018}_{-0.024}$, $\sigma_8 = 0.777 \pm 0.024$).[^aymerich-2026]
- **Mass-evolving $(1-b)$ in [Planck](../entities/planck.md) PSZ2:** Allowing a mass-dependent hydrostatic bias yields $(1-b) = 0.850^{+0.055}_{-0.062}$ with a favoured mass-evolution slope $\alpha = 0.272 \pm 0.094$, shifting cosmology to $\Omega_{\rm m} = 0.353^{+0.025}_{-0.031}$, $\sigma_8 = 0.751 \pm 0.023$, and $S_8 = 0.814^{+0.019}_{-0.020}$.[^aymerich-2026]
- **[ACT](../entities/act.md) DR5 + [DES Year 3](../entities/des-y3.md) (443 clusters):** Across $\sim 4100\ \mathrm{deg}^2$ of shape footprint within the $\sim 4600\ \mathrm{deg}^2$ DES–[ACT](../entities/act.md) overlap (${\rm SNR}_{2.4} > 5.5$, $z \in [0.15, 0.70]$), [DES Year 3](../entities/des-y3.md) stacked reduced tangential shear in two redshift bins and two $\tilde{y}_0$ bins gives a constant bias $1 - b = 0.74^{+0.06}_{-0.05}$ relative to X-ray-anchored [ACT](../entities/act.md) DR5 $M_{\rm SZ}$ estimates.[^shin-2026]
- **Redshift evolution of $(1-b)$ in [ACT](../entities/act.md) DR5:** Fitting low-redshift ($z \in [0.15, 0.43]$) and high-redshift ($z \in [0.43, 0.70]$) subsamples separately gives $1 - b = 0.81^{+0.08}_{-0.06}$ and $1 - b = 0.58^{+0.06}_{-0.05}$, respectively, and freeing mass and redshift evolution establishes an increasing hydrostatic mass bias with redshift at $99.95\%$ significance.[^shin-2026]
- **Shared [DES Year 3](../entities/des-y3.md) calibration vs. [eROSITA](../entities/erosita.md) eRASS1 tension:** Although the [Planck](../entities/planck.md) PSZ2 analysis shows only a $1.6\sigma$ tension with [Planck](../entities/planck.md) CMB primary anisotropies, it exhibits a $2.9\sigma$ tension with [eROSITA](../entities/erosita.md) eRASS1 cluster cosmology despite using the same [DES Year 3](../entities/des-y3.md) weak-lensing mass calibration framework; a cluster-by-cluster mass comparison confirms that mass calibration differences do not cause this tension.[^aymerich-2026]
- **Hydrostatic-free SPT mass calibration with [DES Year 3](../entities/des-y3.md):** Combining 1,005 SPT clusters ($3,567~\mathrm{deg}^2$ overlap with DES) calibrated by 688 [DES Year 3](../entities/des-y3.md) ($z < 0.95$) and 39 [HST](../entities/hst.md) ($0.6 < z < 1.7$) weak-lensing profiles with DES $3\times 2\mathrm{pt}$ yields $\Omega_{\rm m} = 0.300 \pm 0.017$ (a $47\%$ tightening) and $\sigma_8 = 0.797 \pm 0.026$, while rescaled $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ calibration of 698 [SPT-SZ](../entities/spt-sz.md)/[SPTpol](../entities/sptpol.md) + [MCMF](../entities/mcmf.md) clusters ($0.25 < z < 0.94$, $<2\%$ contamination) matches cluster-by-cluster calibration without relying on the [Halo Mass Function](../concepts/halo-mass-function.md).[^bocquet-2025][^singh-2025]

## Tradeoffs / Physical Mechanism

- **Shear, [Photometric Redshifts](../concepts/photometric-redshifts.md), and source-bin selection:** Calibrating $(1-b)$ with [DES Year 3](../entities/des-y3.md) requires marginalizing over multiplicative shear bias from [metacalibration](../entities/metacalibration.md) and source redshift uncertainties (e.g., [BPZ](../entities/bpz.md) or recycled $3\times2\mathrm{pt}$ tomographic bins excluding the lowest two bins that overlap or lie in front of $z \ge 0.15$ clusters).[^aymerich-2026][^shin-2026][^bocquet-2025]
- **[Miscentering](../concepts/miscentering.md), boost factors, and [Baryonic Feedback](../concepts/baryonic-feedback.md):** Accurate recovery of $M_{\rm true}$ and $(1-b)$ from [DES Year 3](../entities/des-y3.md) profiles depends on calibrating cluster center offsets (tested across SZ peaks, automatic optical counterparts, and visual BCG centres against X-ray centres in PSZ2), boost-factor dilution, and inner-profile [Baryonic Feedback](../concepts/baryonic-feedback.md) via generalized [NFW Profile](../concepts/nfw-profile.md) prescriptions.[^aymerich-2026][^shin-2026]
- **Cross-probe systematic covariance vs. cosmological decoupling:** In joint multiprobe fits combining [DES Year 3](../entities/des-y3.md) cluster mass calibration with DES $3\times 2\mathrm{pt}$, cosmological cross-covariance between small-scale ($r < 3.2/(1+z)~h^{-1}\mathrm{Mpc}$) 1-halo cluster lensing and large-scale $3\times 2\mathrm{pt}$ is negligible, but shared [metacalibration](../entities/metacalibration.md) shear and [Photometric Redshifts](../concepts/photometric-redshifts.md) uncertainties must be propagated jointly (e.g., via `flowjax` normalizing-flow importance sampling).[^bocquet-2025]
- **Model-independence vs. profile rescaling:** Forward-modeling individual cluster shear profiles keeps the stacked data vector independent of cosmological parameters, whereas rescaling $\Delta\Sigma(R)$ by $R_\mathrm{200c}$ and $\rho_\mathrm{crit}(z)$ exploits approximate cluster self-similarity to calibrate observable-mass scaling relations using cluster mass posteriors $P(M_\mathrm{200c} \mid \hat\zeta, \hat\lambda, z)$ without assuming a [Halo Mass Function](../concepts/halo-mass-function.md).[^shin-2026][^singh-2025]

## Related

- [DES Year 3](../entities/des-y3.md) — weak-lensing shape catalog ($\sim 100$ million galaxies over $\sim 4,143\text{--}5,000~\mathrm{deg}^2$) providing the lensing mass scale.[^aymerich-2026][^shin-2026][^bocquet-2025][^singh-2025]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — mass calibration parameter $(1-b) = M_{\rm HSE}/M_{\rm true}$ calibrated by DES Y3 shear profiles.[^aymerich-2026][^shin-2026]
- [Weak Lensing DeltaSigma Calibrates Hydrostatic Mass Bias](../relationships/weak-lensing-deltasigma-calibrates-hydrostatic-mass-bias.md) — general observable-level mechanism relating stacked weak-lensing profiles to $(1-b)$.[^shin-2026][^singh-2025]
- [DES Y3 Calibrates eROSITA](../relationships/des-y3-calibrates-erosita.md) — parallel DES Y3 weak-lensing calibration of X-ray clusters showing a $2.9\sigma$ [S8 Tension](../concepts/s8-tension.md) discrepancy with PSZ2 despite the shared mass calibration framework.[^aymerich-2026]
- [DES Y3 Cross-Correlates ACT](../relationships/des-y3-cross-correlates-act.md) — $\sim 4,600~\mathrm{deg}^2$ sky overlap enabling ACT DR5 weak-lensing mass calibration.[^shin-2026]
- [Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md) — broader integration of SZ, X-ray, optical, and weak-lensing mass proxies for [Cluster Cosmology](../concepts/cluster-cosmology.md).[^aymerich-2026][^bocquet-2025][^singh-2025]

## Source History

- [aymerich-2026](../sources/aymerich-2026.md) — jointly calibrates $(1-b)$ and cosmology for 439 [Planck](../entities/planck.md) PSZ2 clusters using [Chandra](../entities/chandra.md) hydrostatic masses and [DES Year 3](../entities/des-y3.md) shear profiles, finding $(1-b) = 0.844^{+0.055}_{-0.062}$ (fixed) and $\alpha = 0.272 \pm 0.094$ (mass-evolving).[^aymerich-2026]
- [shin-2026](../sources/shin-2026.md) — calibrates 443 [ACT](../entities/act.md) DR5 SZ clusters with [DES Year 3](../entities/des-y3.md) shear profiles, finding $1-b = 0.74^{+0.06}_{-0.05}$ overall and redshift evolution at $99.95\%$ significance between $z \in [0.15, 0.43]$ and $z \in [0.43, 0.70]$.[^shin-2026]
- [bocquet-2025](../sources/bocquet-2025.md) — calibrates SPT cluster abundance with 688 [DES Year 3](../entities/des-y3.md) and 39 [HST](../entities/hst.md) weak-lensing clusters jointly with DES $3\times 2\mathrm{pt}$, propagating shared shear and photo-$z$ systematics via normalizing flows.[^bocquet-2025]
- [singh-2025](../sources/singh-2025.md) — calibrates $\lambda$–$M$–$z$ and $\zeta$–$M$–$z$ scaling relations for 698 [SPT-SZ](../entities/spt-sz.md)/[SPTpol](../entities/sptpol.md) + [MCMF](../entities/mcmf.md) clusters on [DES Year 3](../entities/des-y3.md) via self-similar rescaled $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ profiles.[^singh-2025]

[^aymerich-2026]: Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations. human:aymerich-g. 2026.
[^bocquet-2025]: Multiprobe cosmology from the abundance of SPT clusters and DES galaxy clustering and weak lensing. human:bocquet-s. 2025.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. human:shin-t. 2026.
[^singh-2025]: Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors. human:singh-a. 2025.
