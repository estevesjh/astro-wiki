---
type: Relationship
title: "Cluster Miscentering Bias on Weak Lensing Profiles"
description: "Offsets between chosen cluster center proxies and true halo gravitational centers smooth and suppress inner stacked weak-lensing excess surface mass density profiles, biasing inferred cluster masses unless calibrated and modeled."
tags: ["cluster-cosmology", "weak-lensing", "miscentering"]
relation: "biases"
between: ["concepts/miscentering", "concepts/weak-lensing-deltasigma"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
sources:
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "george-2012"
    resource: "../sources/george-2012.md"
    title: "Galaxies in X-ray Groups. II. A Weak Lensing Study of Halo Centering"
    author: "human:matthew-r-george"
    last_modified: 2012-01-01T00:00:00Z
  - id: "hollowood-2019"
    resource: "../sources/hollowood-2019.md"
    title: "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline"
    author: "human:hollowood-devon-l"
    last_modified: 2019-01-01T00:00:00Z
  - id: "johnston-2007"
    resource: "../sources/johnston-2007.md"
    title: "Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation"
    author: "human:johnston-david-e"
    last_modified: 2007-01-01T00:00:00Z
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "skibba-2011"
    resource: "../sources/skibba-2011.md"
    title: "Are Brightest Halo Galaxies Central Galaxies?"
    author: "human:ramin-a-skibba"
    last_modified: 2011-01-01T00:00:00Z
  - id: "sommer-2024"
    resource: "../sources/sommer-2024.md"
    title: "Weak lensing mass bias and the alignment of center proxies"
    author: "human:martin-w-sommer"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zhang-2019"
    resource: "../sources/zhang-2019.md"
    title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
---

# Cluster Miscentering Bias on Weak Lensing Profiles

## Summary

[Cluster miscentering](../concepts/miscentering.md) directly biases [stacked weak-lensing excess surface mass density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) measurements because observational center proxies—such as brightest cluster galaxies (BCGs), optical cluster-finder central candidates, or intra-cluster medium (ICM) centroids—do not always coincide with the true minimum of the dark matter halo gravitational potential.[^george-2012][^zhang-2019][^sommer-2024] When a cluster catalog contains a non-negligible fraction of offset centers due to astrophysical mergers, recent star formation in the central galaxy, non-central brightest halo galaxies, masking, or line-of-sight interlopers, stacking tangential shear around those positions smooths the inferred inner matter density profile and suppresses $\Delta\Sigma(R)$ on small radial scales.[^skibba-2011][^zhang-2019][^kelly-2024]

Because [weak-lensing mass calibration](../concepts/weak-lensing-deltasigma.md) underpins the [mass–richness relation](../concepts/mass-richness-relation.md) and [cluster cosmology](../concepts/cluster-cosmology.md), failing to account for miscentering biases inferred halo masses low by $5$–$30\%$ depending on the choice of center proxy.[^johnston-2007][^george-2012][^zhang-2019] Conversely, calibrating miscentering offset distributions empirically with [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) X-ray peaks—or modeling them in cosmological simulations—allows forward models to recover unbiased masses, though ignoring directional alignment between ICM centers and the underlying dark matter field in disturbed systems can still introduce a $2$–$6\%$ over-estimation in weak-lensing masses.[^hollowood-2019][^kelly-2024][^sommer-2024][^cao-2025]

## Key Differences

- **Small-scale $\Delta\Sigma(R)$ suppression and mass underestimation:** Offsetting the stacking center from the halo potential minimum smears the central NFW cusp into an effective ring-like mass contribution, lowering the inner $\Delta\Sigma(R)$ amplitude and biasing uncalibrated weak-lensing halo mass estimates low by $5$–$30\%$.[^george-2012][^zhang-2019]
- **Optical galaxy proxies vs. extended centroids:** In [COSMOS](../entities/cosmos.md) X-ray groups, massive or bright galaxies near the X-ray centroid trace the halo center of mass to $\lesssim 75\,\mathrm{kpc}$ and produce stronger small-scale $\Delta\Sigma(R)$ peaks than extended optical or X-ray centroids, whose statistical positional uncertainties reach $\sim 50$–$150\,\mathrm{kpc}$.[^george-2012]
- **Isotropic miscentering priors vs. aligned ICM proxies:** Fitting centered versus azimuthally symmetric miscentered NFW models changes the normalization of the weak-lensing mass bias distribution rather than its shape, while randomized azimuthal miscentering offsets ignore physical alignment between ICM centers and dark matter substructure and over-estimate masses by $2$–$6\%$ relative to true simulated ICM centers.[^sommer-2024]
- **Coupled aperture bias on richness:** Beyond distorting $\Delta\Sigma(R)$, off-center placement shifts the optical richness aperture away from the true cluster core, underestimating [cluster richness](../concepts/cluster-richness.md) $\lambda$ and biasing richness-selected cluster abundance functions alongside mass calibration.[^zhang-2019][^hollowood-2019]

## Evidence

- **Forward-modeling miscentering in [SDSS](../entities/sdss.md) [maxBCG](../entities/maxbcg.md):** Analyzing stacked $\Delta\Sigma(R)$ profiles out to $R_{\max} = 30\,h^{-1}\,\mathrm{Mpc}$ across $\sim 130{,}000$ [SDSS](../entities/sdss.md) [maxBCG](../entities/maxbcg.md) clusters in 12 $N_{200}$ richness bins required explicitly modeling BCG miscentering alongside the central galaxy, NFW halo, non-linear shear, and 2-halo terms to calibrate mean virial mass $M_{200}$ to $\sim 13\%$ total precision over two orders of magnitude in mass.[^johnston-2007]
- **Breakdown of the Central Galaxy Paradigm:** In 7,234 [SDSS](../entities/sdss.md) DR4 galaxy groups ($M > 10^{12}\,h^{-1}\,M_\odot$), phase-space velocity ($\mathcal{R}$) and spatial ($\mathcal{S}$) offset statistics rule out strict central-galaxy centering ($\mathcal{H}_0$) and pure velocity bias ($\mathcal{H}_1$), showing that the brightest halo galaxy is a non-central satellite in a mass-dependent fraction $f_{\rm BNC}(M)$ rising from $\sim 0.25$ ($10^{12}\,h^{-1}\,M_\odot \leq M \lesssim 2 \times 10^{13}\,h^{-1}\,M_\odot$) to $\sim 0.4$ ($M \gtrsim 5 \times 10^{13}\,h^{-1}\,M_\odot$) and $43^{+2}_{-3}\%$ in the most massive clusters.[^skibba-2011]
- **Direct $\Delta\Sigma(R)$ proxy comparison in [COSMOS](../entities/cosmos.md):** Using [HST](../entities/hst.md) ACS weak-lensing shear around 129 X-ray selected groups ($0 < z < 1$, $10^{13}$–$10^{14}\,M_\odot$) from $20\,\mathrm{kpc}$ to $1\,\mathrm{Mpc}$, stacked $\Delta\Sigma(R)$ peaks most strongly around massive galaxies near the X-ray centroid (tracing the center of mass within $\lesssim 75\,\mathrm{kpc}$), whereas neglecting miscentering biases weak-lensing mass estimates low by $5$–$30\%$.[^george-2012]
- **[Chandra](../entities/chandra.md) calibration of [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md):** Applying the MATCha pipeline to 863 [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) v6.3.1 clusters ($\lambda > 20$) yielding 447 X-ray detections ($\mathrm{SNR} \ge 5.0$ within $500\,\mathrm{kpc}$) shows that $68.3 \pm 6.5\%$ of clusters at $0.1 < z < 0.35$ are well-centered relative to X-ray centers, with a broad tail of large offsets linked in part to chip-edge proximity and mispercolated halos.[^hollowood-2019]
- **[DES Y1](../entities/des-y1.md) and [SDSS](../entities/sdss.md) two-component offset calibration:** Across 211 high-SNR ($\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$) archival [Chandra](../entities/chandra.md) detections (144 in [SDSS](../entities/sdss.md) DR8 at $0.1 < z < 0.35$ and 67 in [DES Y1](../entities/des-y1.md) at $0.2 < z < 0.7$) validated with [XMM-Newton](../entities/xmm-newton.md), $\sim 75 \pm 8\%$ ($\rho \sim 0.70$) of [redMaPPer](../entities/redmapper.md) clusters are well-centered and the miscentered component follows a shape-2 Gamma distribution in $x = R_{\rm offset}/R_\lambda$ with characteristic scale $\tau \approx 0.18\,R_\lambda$; in 145 overlapping [DES Y1](../entities/des-y1.md)–[SDSS](../entities/sdss.md) clusters, $77\%$ agree within $0.05\,R_\lambda$ ($\sim 50\,\mathrm{kpc}$ at $\lambda = 20$) while $23\%$ extend out to $1\,R_\lambda$ (implying a miscentered fraction $\ge 0.115$ in at least one catalog).[^zhang-2019]
- **[DES Y3](../entities/des-y3.md) stability across richness and redshift:** Combining archival [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) ([XCS](../entities/xcs.md)) coverage for 676 [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters (239 clean high-SNR detections with $\mathrm{SNR} > 9$, including 82 at $\lambda < 40$) yields a Rayleigh-plus-Gamma centering fraction $f_{\mathrm{cen}} = 0.81 \pm 0.05$ ($f_{\mathrm{mis}} = 0.19 \pm 0.05$), showing no statistically significant variation between $20 < \lambda < 40$ and $\lambda > 40$ or between $0.2 < z < 0.4$ and $0.4 < z < 0.65$, and indicating that miscentering alone is unlikely to explain the [DES Y1](../entities/des-y1.md) low-richness cosmological tension.[^kelly-2024]
- **Directional alignment bias in [Magneticum](../entities/magneticum.md):** Across 825 projections of 275 massive halos at $z = 0.67$ (mean $M_{500} = 1.69 \times 10^{14}\,h^{-1}\,M_\odot$, median $M_{500} = 1.45 \times 10^{14}\,h^{-1}\,M_\odot$), fitting tangential reduced shear within $r_{\max} \le 2.2\,\mathrm{Mpc}$ (physical) shows that randomized miscentering offsets drawn from matching radial amplitudes over-estimate weak-lensing cluster masses by $2$–$6\%$ compared to actual simulated SZE and X-ray ICM centers.[^sommer-2024]
- **Simulation validation toward [DES Y6](../entities/des-y6.md):** In the [Cardinal](../entities/cardinal.md) lightcone simulation mimicking [DES Y6](../entities/des-y6.md) photometric noise and survey masks, [redMaPPer](../entities/redmapper.md) miscentering relative to true [Rockstar](../entities/rockstar.md) isolated virial halo centers ($M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}\,M_\odot$) is quantified alongside [projection effects](../concepts/projection-effects.md) and halo mass completeness.[^cao-2025]

## Tradeoffs / Physical Mechanism

- **Core excision ($r_{\min}$) vs. statistical precision:** Excising a sufficiently large inner core ($r_{\min}$) reduces sensitivity to small-scale miscentering suppression and diminishes deviations from log-normality in the weak-lensing mass bias distribution, at the cost of discarding high-signal inner shear measurements.[^george-2012][^sommer-2024]
- **Survey masking and multi-candidate ambiguity:** In [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md), $\sim 40\%$ of visually inspected miscentered clusters lack the true central galaxy in the member catalog altogether due to survey masks or nearby bright stars/objects, whereas in half of miscentered systems the true central appears among the other four central candidates identified by the cluster finder.[^kelly-2024]
- **Merger-driven alignment vs. azimuthally symmetric models:** Empirical miscentering distributions assume random azimuthal orientations around the gravitational potential minimum, but in merging or disturbed clusters the ICM offset correlates directionally with the projected dark matter geometry, breaking normal and log-normal mass-bias approximations across general radial fitting ranges.[^sommer-2024]
- **Percolation and projection interactions:** Cluster finder [percolation](../concepts/percolation.md) errors and line-of-sight [projection effects](../concepts/projection-effects.md) can shift both the selected central galaxy and the measured richness, coupling centering systematics with selection and membership modeling.[^hollowood-2019][^cao-2025]

## Related

- [Cluster Miscentering](../concepts/miscentering.md) — offset distribution $P(R_{\mathrm{mis}})$ and centered fraction $f_{\mathrm{cen}}$ causing the lensing bias
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — stacked shear observable smoothed and suppressed on small scales by center offsets
- [Chandra Calibrates Miscentering](../relationships/chandra-calibrates-miscentering.md) — archival X-ray peak calibration of optical miscentering priors
- [Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md) — coupled aperture underestimation of optical richness $\lambda$
- [Weak Lensing Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — downstream cosmological mass calibration affected by miscentering
- [Projection Effects Bias Weak Lensing Profiles](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — companion optical systematic affecting stacked $\Delta\Sigma(R)$
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo forward-modeling framework incorporating miscentered NFW profiles
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray and SZE follow-up used to anchor centering priors

## Source History

- [cao-2025](../sources/cao-2025.md) — quantifies [redMaPPer](../entities/redmapper.md) miscentering against [Rockstar](../entities/rockstar.md) halo centers in the [Cardinal](../entities/cardinal.md) [DES Y6](../entities/des-y6.md) mock catalog
- [kelly-2024](../sources/kelly-2024.md) — calibrates [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) miscentering ($f_{\mathrm{cen}} = 0.81 \pm 0.05$) with [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) and diagnoses masking failures
- [sommer-2024](../sources/sommer-2024.md) — demonstrates $2$–$6\%$ weak-lensing mass over-estimation from randomized miscentering vs. aligned ICM centers in [Magneticum](../entities/magneticum.md) and tests mass-bias non-log-normality
- [hollowood-2019](../sources/hollowood-2019.md) — measures $68.3 \pm 6.5\%$ centering in [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) via archival [Chandra](../entities/chandra.md) MATCha reductions and identifies chip-edge/percolation failure modes
- [zhang-2019](../sources/zhang-2019.md) — calibrates the two-component exponential-plus-Gamma offset model ($\sim 75 \pm 8\%$ well-centered, $\tau \approx 0.18\,R_\lambda$) for [DES Y1](../entities/des-y1.md) and [SDSS](../entities/sdss.md) weak-lensing mass calibration
- [george-2012](../sources/george-2012.md) — tests eight centering proxies on [HST](../entities/hst.md) weak lensing in [COSMOS](../entities/cosmos.md) groups, finding $5$–$30\%$ low mass bias when miscentering is ignored
- [skibba-2011](../sources/skibba-2011.md) — establishes that $25$–$43\%$ of brightest halo galaxies in [SDSS](../entities/sdss.md) DR4 groups are non-central satellites
- [johnston-2007](../sources/johnston-2007.md) — incorporates BCG miscentering into stacked $\Delta\Sigma(R)$ forward modeling of $\sim 130{,}000$ [SDSS](../entities/sdss.md) [maxBCG](../entities/maxbcg.md) clusters

[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Cao, Shulei. 2025.
[^george-2012]: Galaxies in X-ray Groups. II. A Weak Lensing Study of Halo Centering. Matthew R. George. 2012.
[^hollowood-2019]: Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline. Hollowood, Devon L. 2019.
[^johnston-2007]: Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation. Johnston, David E. 2007.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. Kelly, P. M. 2024.
[^skibba-2011]: Are Brightest Halo Galaxies Central Galaxies? Ramin A. Skibba. 2011.
[^sommer-2024]: Weak lensing mass bias and the alignment of center proxies. Martin W. Sommer. 2024.
[^zhang-2019]: Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues. Zhang, Y. 2019.
