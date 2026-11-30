---
type: Relationship
title: "Multiwavelength Calibration of redMaPPer Clusters"
description: "Multiwavelength X-ray and Sunyaev-Zel'dovich observations calibrate redMaPPer cluster centering, richness scatter, projection-effect models, and mass-richness scaling independent of stacked optical weak lensing."
tags: ["cluster-cosmology", "multiwavelength-calibration", "miscentering"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:57:50Z }
relation: "calibrates"
between: ["concepts/multiwavelength-calibration", "entities/redmapper"]
sources:
  - id: "costanzi-2021"
    resource: "../sources/costanzi-2021.md"
    title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
    author: "human:costanzi-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zhang-2019"
    resource: "../sources/zhang-2019.md"
    title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
---

# Multiwavelength Calibration of redMaPPer Clusters

## Summary

Optical cluster catalogs constructed with [redMaPPer](../entities/redmapper.md) identify galaxy clusters from photometric galaxy overdensities and assign cluster centers to the most probable central galaxy based on luminosity, color, and local density, making both the assigned center and optical [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ susceptible to astrophysical mergers, recent star formation, survey masking, and line-of-sight [Projection Effects](../concepts/projection-effects.md).[^zhang-2019][^kelly-2024] [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) anchors [redMaPPer](../entities/redmapper.md) observables using physical tracers of the hot intracluster gas—X-ray emission from [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) and the thermal Sunyaev-Zel'dovich (SZ) effect from [SPT-SZ](../entities/spt-sz.md)—that are far less vulnerable to optical projection and central-galaxy misidentification.[^zhang-2019][^costanzi-2021][^kelly-2024]

Across [SDSS](../entities/sdss.md), [DES Y1](../entities/des-y1.md), and [DES Y3](../entities/des-y3.md), multiwavelength follow-up plays two complementary calibration roles: archival X-ray peaks establish empirical priors on the [Miscentering](../concepts/miscentering.md) offset distribution $P(R_{\mathrm{mis}})$, off-center richness underestimation, and intrinsic X-ray–richness scatter, while SZ-selected cluster follow-up anchors the [Mass-Richness Relation](../concepts/mass-richness-relation.md) independently of stacked optical [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) $\Delta\Sigma(R)$ and resolves the [DES Y1](../entities/des-y1.md) [$S_8$ Tension](../concepts/s8-tension.md).[^zhang-2019][^costanzi-2021][^kelly-2024]

## Key Differences

Rather than comparing competing methods, [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) impacts [redMaPPer](../entities/redmapper.md) through two distinct observational channels targeting different optical systematics:[^zhang-2019][^costanzi-2021][^kelly-2024]

- **X-ray centering and scatter calibration:** High-resolution X-ray imaging from [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) uses X-ray emission peaks as fiducial halo centers to measure the well-centered fraction $f_{\mathrm{cen}}$ (or $\rho$), the miscentered offset tail $P(R_{\mathrm{mis}})$, off-center richness bias, and the $T_{\mathrm{X}}$–$\lambda$ and $L_{\mathrm{X}}$–$\lambda$ scaling relations with their intrinsic scatter.[^zhang-2019][^kelly-2024]
- **SZ mass-scale and projection calibration:** Because thermal SZ selection in [SPT-SZ](../entities/spt-sz.md) is nearly mass-limited and largely immune to line-of-sight optical [Projection Effects](../concepts/projection-effects.md), cross-matching SZ-detected clusters with [redMaPPer](../entities/redmapper.md) provides an external mass anchor for the richness–mass relation and discriminates between Gaussian background-only (**BKG**) and full projection-effect (**PRJ**) scatter models.[^costanzi-2021]

## Evidence

- **DES Y1 and SDSS X-ray miscentering priors:** Using 211 high signal-to-noise ($\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$) archival [Chandra](../entities/chandra.md) detections (144 in [SDSS](../entities/sdss.md) DR8 over $0.1 < z < 0.35$ and 67 in [DES Y1](../entities/des-y1.md) over $0.2 < z < 0.7$), validated with [XMM-Newton](../entities/xmm-newton.md), Zhang et al. (2019) model the normalized offset $x = R_{\mathrm{offset}} / R_\lambda$ as a mixture of a peaked exponential core and a shape-2 Gamma tail, finding that $\sim 75 \pm 8\%$ of [redMaPPer](../entities/redmapper.md) clusters are well centered ($\rho \sim 0.70$) with miscentered scale $\tau \approx 0.18\,R_\lambda$.[^zhang-2019]
- **DES Y1 vs. SDSS centering cross-check:** Among 145 matched [redMaPPer](../entities/redmapper.md) clusters ($0.2 < z < 0.35$, $|\Delta z| < 0.05$, separation $< 1\,R_\lambda$) in the [DES Y1](../entities/des-y1.md) ($\lambda > 20$) and [SDSS](../entities/sdss.md) ($\lambda > 5$) overlap, $77\%$ have centers agreeing within $0.05\,R_\lambda$ ($\sim 50\,\mathrm{kpc}$ at $\lambda = 20$), while $23\%$ form an extended tail up to $1\,R_\lambda$, implying a miscentered fraction $\ge 0.115$ in at least one catalog.[^zhang-2019]
- **DES Y3 X-ray miscentering update:** Across 676 [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.2 < z < 0.65$) with archival [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) coverage—including 239 high-SNR detections ($\mathrm{SNR} > 9$ after flag cuts, 82 with $\lambda < 40$)—Kelly et al. (2024) fit a Rayleigh core plus Gamma tail and measure $f_{\mathrm{cen}} = 0.81 \pm 0.05$ ($f_{\mathrm{mis}} = 0.19 \pm 0.05$), with no statistically significant trend in richness ($20 < \lambda < 40$ vs. $\lambda > 40$) or redshift ($0.2 < z < 0.4$ vs. $0.4 < z < 0.65$).[^kelly-2024]
- **DES Y3 X-ray scaling and mass scatter:** From archival [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) follow-up of [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters, the intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter is $0.21 \pm 0.01$ ($0.22 \pm 0.01$ when $\lambda$ is evaluated at the X-ray peak), implying a low mass-given-richness scatter of $\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$.[^kelly-2024]
- **SPT-SZ multiwavelength mass calibration and projection test:** Reanalyzing $\sim 6500$ [DES Y1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.2 < z < 0.65$) with multiwavelength follow-up from the $2500\,\mathrm{deg}^2$ [SPT-SZ](../entities/spt-sz.md) survey shifts the inferred mass–richness scale $A_\lambda$ by $\approx 18\%$ ($\sim 15\text{--}20\%$) when modeling projection effects (**PRJ**) versus background-only noise (**BKG**).[^costanzi-2021]
- **Resolution of DES Y1 $S_8$ tension:** Calibrating [DES Y1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) abundances with [SPT-SZ](../entities/spt-sz.md) multiwavelength follow-up shifts flat-$\Lambda$CDM $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`) and $0.79 \pm 0.03$ when combined with high-redshift ($z > 0.65$) SPT-SZ number counts, resolving the tension between the stacked weak-lensing DES Y1 cluster value ($S_8 = 0.65 \pm 0.04$) and [Planck](../entities/planck.md) 2018 CMB constraints while favoring the **PRJ** model over **BKG**.[^costanzi-2021]

## Tradeoffs / Physical Mechanism

- **Off-center aperture bias vs. small-scale lensing:** Placing the [redMaPPer](../entities/redmapper.md) richness aperture on a misidentified satellite or foreground galaxy systematically underestimates $\lambda$ and smooths the inner halo profile, suppressing stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) $\Delta\Sigma(R)$ on small scales unless corrected with X-ray-calibrated miscentering priors.[^zhang-2019]
- **Origin of redMaPPer miscentering:** Visual inspection of miscentered [DES Y3](../entities/des-y3.md) clusters shows that $\sim 40\%$ lack the true central galaxy in the [redMaPPer](../entities/redmapper.md) member catalog—primarily because of survey masking or nearby bright objects—whereas in half of miscentered cases the true central appears among the other four central candidates identified by [redMaPPer](../entities/redmapper.md).[^kelly-2024]
- **Diagnosing low-richness optical systematics:** Because the [DES Y3](../entities/des-y3.md) miscentering fraction ($10\text{--}20\%$) is small and constant across richness, miscentering alone cannot explain the low-richness [DES Y1](../entities/des-y1.md) cluster cosmology tension; instead, [SPT-SZ](../entities/spt-sz.md) multiwavelength calibration points to unmodeled [Optical Selection Bias](../concepts/optical-selection-bias.md), [Projection Effects](../concepts/projection-effects.md), and weak-lensing systematics at low $\lambda$.[^costanzi-2021][^kelly-2024]
- **Selection trade-off in archival X-ray samples:** Archival [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) footprints cover only a subset of optical catalogs (676 of 21,092 [DES Y3](../entities/des-y3.md) clusters, with 243 high-SNR detections) and mix targeted and serendipitous observations that must be accounted for when inferring $T_{\mathrm{X}}$–$\lambda$ and $L_{\mathrm{X}}$–$\lambda$ scaling relations.[^kelly-2024]

## Related

- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — source concept combining SZ and X-ray probes to anchor cluster observables.[^costanzi-2021][^kelly-2024]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder calibrated by X-ray and SZ follow-up.[^zhang-2019][^costanzi-2021][^kelly-2024]
- [Chandra Calibrates Miscentering](../relationships/chandra-calibrates-miscentering.md) — X-ray centering offset calibration for [redMaPPer](../entities/redmapper.md) in [DES Y1](../entities/des-y1.md), [DES Y3](../entities/des-y3.md), and [SDSS](../entities/sdss.md).[^zhang-2019][^kelly-2024]
- [Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md) — aperture-offset suppression of $\lambda$ quantified against X-ray peaks.[^zhang-2019][^kelly-2024]
- [Multiwavelength Calibration of Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md) — cosmological impact of SZ mass calibration on [Cluster Cosmology](../concepts/cluster-cosmology.md).[^costanzi-2021]

## Source History

- [zhang-2019](../sources/zhang-2019.md) — established the fiducial [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) miscentering priors ($\sim 75 \pm 8\%$ well centered, $\tau \approx 0.18\,R_\lambda$) and off-center richness corrections for [DES Y1](../entities/des-y1.md) and [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md).[^zhang-2019]
- [costanzi-2021](../sources/costanzi-2021.md) — calibrated the [DES Y1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) [Mass-Richness Relation](../concepts/mass-richness-relation.md) with [SPT-SZ](../entities/spt-sz.md) multiwavelength follow-up, demonstrating the $\approx 18\%$ scale shift from projection modeling and resolving the [DES Y1](../entities/des-y1.md) [$S_8$ Tension](../concepts/s8-tension.md).[^costanzi-2021]
- [kelly-2024](../sources/kelly-2024.md) — extended archival [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) calibration to [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md), measuring $f_{\mathrm{cen}} = 0.81 \pm 0.05$, $T_{\mathrm{X}}$–$\lambda$ and $L_{\mathrm{X}}$–$\lambda$ scaling relations, and $\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$.[^kelly-2024]

[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. 2021.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. Kelly, P. M. 2024.
[^zhang-2019]: Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues. Zhang, Y. 2019.
