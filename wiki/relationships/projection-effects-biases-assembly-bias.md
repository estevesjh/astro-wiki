---
type: Relationship
title: "Projection Effects Mimicking Cluster Assembly Bias"
description: "Line-of-sight projection effects contaminate projected cluster concentration estimators and bias apparent halo assembly bias signals high relative to intrinsic 3D LambdaCDM expectations, while also coupling to orientation and selection effects in multiwavelength cluster samples."
tags: ["cluster-cosmology", "projection-effects", "assembly-bias"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
relation: "biases"
between: ["concepts/projection-effects", "concepts/assembly-bias"]
sources:
  - id: "busch-2017"
    resource: "../sources/busch-2017.md"
    title: "Assembly bias and splashback in galaxy clusters"
    author: "human:busch-philipp"
    last_modified: 2017-01-01T00:00:00Z
  - id: "miyatake-2016"
    resource: "../sources/miyatake-2016.md"
    title: "Evidence of Halo Assembly Bias in Massive Clusters"
    author: "human:miyatake-hironao"
    last_modified: 2016-01-01T00:00:00Z
  - id: "more-2016"
    resource: "../sources/more-2016.md"
    title: "Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters"
    author: "human:more-surhud"
    last_modified: 2016-01-01T00:00:00Z
  - id: "srinivasan-2026"
    resource: "../sources/srinivasan-2026.md"
    title: "Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters"
    author: "human:srinivasan-radhakrishnan"
    last_modified: 2026-01-01T00:00:00Z
  - id: "zu-2017"
    resource: "../sources/zu-2017.md"
    title: "On the level of cluster assembly bias in SDSS"
    author: "human:zu-ying"
    last_modified: 2017-01-01T00:00:00Z
---

# Projection Effects Mimicking Cluster Assembly Bias

## Summary

[Line-of-Sight Projection Effects](../concepts/projection-effects.md) strongly bias observational measurements of [Halo Assembly Bias](../concepts/assembly-bias.md) when optically selected galaxy clusters are split by projected member-galaxy concentration indicators such as the average member separation $\langle R_{\rm mem} \rangle$ (or $c_{\rm gal}$).[^busch-2017][^zu-2017] Early [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) studies splitting $8,648$ clusters at fixed [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ and redshift $z_\lambda$ reported large-scale linear bias ratios of $\sim 1.4\text{--}1.64$ between low- and high-concentration subsamples of matched weak-lensing mass ($M_{200m} \simeq 1.9 \times 10^{14}~h^{-1}M_\odot$), alongside shifted [Splashback Radius](../concepts/splashback-radius.md) locations.[^miyatake-2016][^more-2016][^zu-2017]

Subsequent mock and observational re-analyses established that much of this excess 2-halo clustering difference is an observational artifact driven by foreground and background structures projected along the line of sight.[^busch-2017][^zu-2017] Unassociated galaxies at large projected radii receive low membership probabilities $p_m$ under global background models, inflating $\langle R_{\rm mem} \rangle$ preferentially in crowded large-scale environments and mimicking a strong assembly-bias signal ($\sim 1.5$) even when intrinsic 3D halo assembly bias is modest ($\sim 1.10\text{--}1.24$).[^busch-2017][^zu-2017] Conversely, in SZ-selected clusters from SPT and [ACT](../entities/act.md) matched to [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md), using Brightest Cluster Galaxy (BCG) ellipticity to probe line-of-sight halo orientation reveals both a $\sim 10\%$ orientation-driven richness boost and a genuine 2-halo assembly-bias difference tied to central concentration and SZ selection.[^srinivasan-2026]

## Key Differences

Rather than isolating purely internal halo formation history, projected concentration splits confound three distinct effects: intrinsic 3D [Halo Assembly Bias](../concepts/assembly-bias.md), aperture/background contamination from correlated and uncorrelated [Line-of-Sight Projection Effects](../concepts/projection-effects.md), and triaxial halo orientation along the line of sight.[^busch-2017][^srinivasan-2026][^zu-2017] Because projected foreground and background groups reside in overdense filaments and superclusters, assigning low-$p_m$ projected members at outer cluster radii simultaneously increases $\langle R_{\rm mem} \rangle$ and selects clusters with higher large-scale clustering bias.[^busch-2017][^zu-2017] When those low-$p_m$ contaminants are removed or when the projection depth $\Delta z_m$ is shrunk in simulations, the anomalous 2-halo bias excess collapses toward $\Lambda$CDM predictions.[^busch-2017][^zu-2017] At the same time, tests using BCG ellipticity as an orientation proxy show that projection/orientation effects and intrinsic [Halo Assembly Bias](../concepts/assembly-bias.md) can also coexist with opposite signs in multiwavelength samples.[^srinivasan-2026]

## Evidence

- **Initial SDSS weak-lensing and clustering detections:** Splitting $8,648$ [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) v5.10 clusters ($20 < \lambda < 100$, $0.1 \le z_\lambda \le 0.33$) at the median $\langle R_{\rm mem} \rangle$ into $4,235$ large-$\langle R_{\rm mem} \rangle$ and $4,413$ small-$\langle R_{\rm mem} \rangle$ systems yielded consistent [Halo Model](../concepts/halo-model.md) weak-lensing masses of $M_{200m} = 1.88^{+0.16}_{-0.18} \times 10^{14}~h^{-1}M_\odot$ and $1.87^{+0.12}_{-0.14} \times 10^{14}~h^{-1}M_\odot$, respectively, but 2-halo linear biases of $b = 3.67^{+0.40}_{-0.37}$ versus $b = 2.17 \pm 0.31$.[^miyatake-2016]
- **Apparent tension with $\Lambda$CDM mass-only and 3D expectations:** The resulting [Weak Lensing ΔΣ](../concepts/weak-lensing-deltasigma.md) bias ratio $b^{{\rm large-}\langle R_{\rm mem} \rangle}/b^{{\rm small-}\langle R_{\rm mem} \rangle} = 1.64^{+0.31}_{-0.26}$ ($2.5\sigma$ from unity) and galaxy cross-correlation bias ratio $1.48 \pm 0.07$ yielded $4.7\sigma$ joint evidence against mass-only bias (and $6.6\sigma$ in cluster–photometric galaxy cross-correlations), exceeding the Tinker et al. (2010) mass-bias bound ($\le 1.13$ at 95% C.L.) and the MultiDark Planck II / BigMDPL 3D concentration assembly-bias maximum ($\simeq 1.24 \pm 0.02$).[^miyatake-2016][^more-2016][^zu-2017]
- **Anomalous splashback radius shift:** Splitting the same SDSS cluster sample by $c_{\rm gal}$ produced a smaller [Splashback Radius](../concepts/splashback-radius.md) for high-$c_{\rm gal}$ clusters ($R_{\rm sp}^{\rm 2d} = 0.778_{-0.014}^{+0.015}\,h^{-1}\text{Mpc}$, $R_{\rm sp}^{\rm 3d} = 0.971_{-0.021}^{+0.025}\,h^{-1}\text{Mpc}$) than for low-$c_{\rm gal}$ clusters ($R_{\rm sp}^{\rm 2d} = 1.153_{-0.021}^{+0.029}\,h^{-1}\text{Mpc}$, $R_{\rm sp}^{\rm 3d} = 1.378_{-0.026}^{+0.026}\,h^{-1}\text{Mpc}$), with smaller radii and stronger bias splitting than MultiDark Planck II $N$-body expectations.[^more-2016]
- **Millennium Simulation projection test:** Applying a redMaPPer-like finder to orthogonal sky projections of the $z = 0.24$ **Millennium Simulation** (`entities/millennium-simulation`, candidate) with maximal depth offsets $\Delta z_m = 60, 120, 250\,h^{-1}\,\mathrm{Mpc}$ produced $18.8\%$, $21.8\%$, and $26.7\%$ member-sharing overlap between projected clusters (averaging $\sim 14$ shared members out of $37\text{--}46$).[^busch-2017] The `CS250` ($\Delta z_m = 250\,h^{-1}\,\mathrm{Mpc}$) catalog reproduced the 2D bias ratio $b_{\rm lo}/b_{\rm hi} \sim 1.5$ over $5\,h^{-1}\,\mathrm{Mpc} < R < 30\,h^{-1}\,\mathrm{Mpc}$, whereas the true 3D assembly bias was only $b \sim 1.15$ and the apparent splashback features near the cluster limiting radius $R_c$ were imprinted by the cluster-identification radius and $c_{\rm gal}$ split.[^busch-2017]
- **Suppression via projection-robust membership cuts:** Introducing the estimator $R_{\mathrm{mem}}^{\mathrm{Zu}}$ with a strict membership probability threshold $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$ removes low-$p_m$ projected interlopers while keeping $>6$ candidate members for $>98\%$ of $z \sim 0.30$ clusters (with a $p_m$-weighted member fraction of $\sim 0.55$).[^zu-2017] In BigMDPL mocks ($\lambda \in [32, 34]$), restricting to the corresponding $0.65 R_\lambda$ aperture reduces the Spearman correlation $\rho_{cc}$ with 3D halo concentration $c$ from $-0.48$ to $-0.31$ and lowers the expected $\Lambda$CDM bias ratio by $>60\%$ from $1.24 \pm 0.02$ to $1.10 \pm 0.02$, bringing SDSS weak-lensing and mark-correlation measurements into agreement with $\Lambda$CDM.[^zu-2017]
- **SZ + DES Y3 orientation vs. assembly bias separation:** Comparing the roundest 25% and most elliptical 25% BCGs in SPT and [ACT](../entities/act.md) SZ-selected clusters matched to [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) ($0.15 \le z \le 0.7$) at fixed $M_{500}$ and $z$ detects a $\sim 10\%$ richness boost ($\lambda_{\rm round} / \lambda_{\rm ellip} \approx 1.10 \pm 0.03$, $p = 0.0005\text{--}0.0006$, $>3\sigma$) consistent with LOS halo orientation.[^srinivasan-2026] However, 1-halo $\Delta\Sigma$ and $\Sigma_g$ profiles ($R < 6\,h^{-1}\,\mathrm{Mpc}$) are nearly identical while elliptical-BCG clusters show a significant 2-halo excess ($R > 6\,h^{-1}\,\mathrm{Mpc}$), and round-BCG clusters exhibit $\sim 30\%$ higher projected galaxy concentrations and lower blue galaxy fractions ($f_{\rm blue}$), indicating genuine [Halo Assembly Bias](../concepts/assembly-bias.md) linked to earlier halo formation and SZ detectability.[^srinivasan-2026]

## Tradeoffs / Physical Mechanism

- **Global background estimation vs. local environment:** Because [redMaPPer](../entities/redmapper.md) calibrates its background galaxy density globally across the survey footprint, clusters situated along locally overdense lines of sight accrue unassociated foreground and background galaxies with low membership probabilities ($p_m$) at large projected radii.[^zu-2017] Weighting all members down to low $p_m$ inflates $\langle R_{\rm mem} \rangle$ precisely for clusters embedded in dense large-scale structures, coupling [Line-of-Sight Projection Effects](../concepts/projection-effects.md) directly to 2-halo clustering amplitude.[^busch-2017][^zu-2017]
- **Aperture shrinkage vs. concentration sensitivity:** Raising the membership threshold to $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$ successfully rejects projected interlopers and eliminates the spurious bias excess, at the cost of shrinking the effective measurement aperture to $\sim 0.65 R_\lambda$ and diluting the correlation with intrinsic 3D halo concentration $c$ (from $\rho_{cc} = -0.48$ to $-0.31$).[^zu-2017]
- **Cluster-definition radius imprinting on splashback:** Splitting projected clusters by $c_{\rm gal}$ within a richness-dependent aperture $R_c$ redistributes galaxy profiles near $R_c$, creating artificial slope-minimum shifts that mimic concentration-dependent variations in the physical [Splashback Radius](../concepts/splashback-radius.md).[^busch-2017]
- **Degeneracy between LOS orientation and assembly history:** Even when selection avoids optical richness via the SZ effect, observable morphological proxies like BCG ellipticity mix geometric LOS projection—which boosts $\lambda$ by $\sim 10\%$—with intrinsic halo age and central concentration, which boost SZ detectability and lower 2-halo bias.[^srinivasan-2026]

## Related

- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — Foreground and background structure along the line of sight that contaminates optical cluster membership and boosts apparent clustering.
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Dependence of large-scale halo clustering bias on secondary properties such as concentration or formation time at fixed halo mass.
- [Projection Effects Biases Cluster Richness](../relationships/projection-effects-biases-cluster-richness.md) — Related bias on optical richness $\lambda$ from line-of-sight interlopers and triaxial orientation.
- [Projection Effects Biases Weak Lensing ΔΣ](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — How projected and aligned structures perturb stacked weak-lensing profiles.
- [Splashback Radius Cross-Correlates Assembly Bias](../relationships/splashback-radius-cross-correlates-assembly-bias.md) — Connection between splashback measurements, $c_{\rm gal}$ splits, and assembly bias.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder whose global background model and finite redshift-space depth $\Delta z_m$ drive the $\langle R_{\rm mem} \rangle$ projection sensitivity.

## Source History

- [miyatake-2016](../sources/miyatake-2016.md) — Reported the first $4.7\sigma$ detection of cluster assembly bias in SDSS DR8 redMaPPer clusters split by $\langle R_{\rm mem} \rangle$ ($b_{\rm large}/b_{\rm small} = 1.64^{+0.31}_{-0.26}$).
- [more-2016](../sources/more-2016.md) — Extended the SDSS DR8 $\langle R_{\rm mem} \rangle$ ($c_{\rm gal}$) split to splashback measurements and reported a $6.6\sigma$ assembly-bias detection stronger than MultiDark Planck II expectations.
- [busch-2017](../sources/busch-2017.md) — Demonstrated in Millennium Simulation projections that line-of-sight group overlaps reproduce the $b_{\rm lo}/b_{\rm hi} \sim 1.5$ 2D signal and splashback shifts while intrinsic 3D assembly bias is only $b \sim 1.15$.
- [zu-2017](../sources/zu-2017.md) — Identified low-$p_m$ background contamination in redMaPPer as the source of the SDSS excess and showed that a $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$ cut restores agreement with $\Lambda$CDM.
- [srinivasan-2026](../sources/srinivasan-2026.md) — Measured a $\sim 10\%$ richness orientation boost alongside 2-halo assembly bias in SPT/ACT SZ clusters matched to DES Y3 redMaPPer using BCG ellipticity.

[^busch-2017]: Assembly bias and splashback in galaxy clusters. Busch, Philipp. 2017.
[^miyatake-2016]: Evidence of Halo Assembly Bias in Massive Clusters. Miyatake, Hironao. 2016.
[^more-2016]: Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters. More, Surhud. 2016.
[^srinivasan-2026]: Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters. Srinivasan, Radhakrishnan. 2026.
[^zu-2017]: On the level of cluster assembly bias in SDSS. Zu, Ying. 2017.
