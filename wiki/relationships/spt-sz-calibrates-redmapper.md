---
type: Relationship
title: "SPT-SZ Calibration of redMaPPer Selection and Richness"
description: "South Pole Telescope Sunyaev-Zel'dovich effect detections and maps provide a nearly mass-limited, projection-insensitive anchor that calibrates the redMaPPer richness-mass relation, centering distribution, projection contamination, and weak-lensing selection bias."
tags: ["cluster-cosmology", "multiwavelength-calibration", "mass-richness-relation", "optical-selection-bias"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
relation: "calibrates"
between: ["entities/spt-sz", "entities/redmapper"]
sources:
  - id: "costanzi-2021"
    resource: "../sources/costanzi-2021.md"
    title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
    author: "human:costanzi-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "grandis-2025"
    resource: "../sources/grandis-2025.md"
    title: "Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections"
    author: "human:grandis-s"
    last_modified: 2025-01-01T00:00:00Z
  - id: "saro-2015"
    resource: "../sources/saro-2015.md"
    title: "Constraints on the richness-mass relation and the optical-SZE positional offset distribution for SZE-selected clusters"
    author: "human:saro-a"
    last_modified: 2015-01-01T00:00:00Z
  - id: "saro-2017"
    resource: "../sources/saro-2017.md"
    title: "Optical-SZE scaling relations for DES optically selected clusters within the SPT-SZ Survey"
    author: "human:saro-a"
    last_modified: 2017-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
---

# SPT-SZ Calibration of redMaPPer Selection and Richness

## Summary

Cluster surveys selected via the thermal Sunyaev–Zel'dovich effect (SZE) in [SPT-SZ](../entities/spt-sz.md) (and later [SPTpol](../entities/sptpol.md)) trace hot intracluster gas and are nearly mass-limited and largely insensitive to line-of-sight [projection effects](../concepts/projection-effects.md), making them an effective external anchor for calibrating the optically selected [redMaPPer](../entities/redmapper.md) cluster catalog in the [Dark Energy Survey (DES)](../entities/des.md).[^costanzi-2021][^zhou-2024] Across DES Science Verification (DES-SVA1), [DES Year 1](../entities/des-y1.md), and [DES Year 3](../entities/des-y3.md), cross-matching and stacking with [SPT-SZ](../entities/spt-sz.md) has progressed from constraining the [mass-richness relation](../concepts/mass-richness-relation.md) and optical-SZE [miscentering](../concepts/miscentering.md) distribution on SZE-selected clusters[^saro-2015] to auditing low-[richness](../concepts/cluster-richness.md) SZE signal deficits,[^saro-2017] quantifying low-mass group contamination,[^grandis-2021a] calibrating cosmological abundances without low-richness [stacked weak lensing](../concepts/weak-lensing-deltasigma.md),[^costanzi-2021] and rejecting pure log-normal richness scatter models in favor of redshift-dependent projection models.[^grandis-2025]

In addition to calibrating the richness–mass scaling and [redMaPPer](../entities/redmapper.md) selection function, joint optical–SZE selection breaks degeneracies in [optical selection bias](../concepts/optical-selection-bias.md) affecting [weak-lensing mass calibration](../concepts/multiwavelength-calibration.md).[^zhou-2024] Because SZE significance ($\xi$ or $\zeta$) is uncorrelated with optical projection scatter, binning stacked lensing simultaneously in optical richness $\lambda$ and SZE significance $\xi$ isolates projection-induced lensing boosts and enables unbiased recovery of cluster mass profiles.[^zhou-2024]

## Key Differences

Rather than comparing two competing instruments, [SPT-SZ](../entities/spt-sz.md) calibrates [redMaPPer](../entities/redmapper.md) through three complementary mechanisms exploiting the physical independence of intracluster gas observables from projected red-sequence galaxies:[^costanzi-2021][^zhou-2024]

- **SZE-selected optical follow-up (mass and centering anchor):** Matching SZE-detected [SPT-SZ](../entities/spt-sz.md) clusters to [redMaPPer](../entities/redmapper.md) counterparts calibrates $P(\lambda \mid M, z)$ and the optical-SZE centering offset distribution using the SZE $\xi$–mass relation, avoiding optical selection biases in the primary sample.[^saro-2015][^costanzi-2021]
- **Optically selected SZE stacking and confirmation fractions (purity and scatter tests):** Measuring stacked SZE signals ($\zeta$, $Y_{\rm cyl}$) or SZE confirmation rates (with non-detections treated as upper limits) at the positions of [redMaPPer](../entities/redmapper.md) clusters down to $\lambda > 20$ exposes richness-dependent deficits caused by line-of-sight projections and low-mass group contamination.[^saro-2017][^grandis-2021a][^grandis-2025]
- **Joint $(\lambda, \xi)$ lensing binning (selection-bias calibration):** Because correlated scatter ($\rho > 0$) between $\ln\lambda$ and $\ln\Delta\Sigma$ inflates stacked lensing for richness-selected clusters ($b_{\rm sel} > 1$) while SZE selection is insensitive to optical projection scatter, joint binning in $\lambda$ and $\xi$ constrains $b_{\rm sel}$ empirically.[^zhou-2024]

## Evidence

- **DES-SVA1 richness–mass scaling and centering ($\xi > 4.5$):** Over $129.1\,\mathrm{deg}^2$ of DES-SVA1 $\times$ [SPT-SZ](../entities/spt-sz.md) overlap, 25 confirmed matches at $\xi > 4.5$ ($0.1 \lesssim z \lesssim 0.8$; 19 unmasked at $z > 0.25$) simultaneously constrain the mass slope, redshift evolution, and intrinsic scatter of $\lambda$ alongside the $\xi$–mass relation, while extending the threshold to $4 < \xi < 4.5$ adds 15 optically confirmed clusters ($\sim 40\%$ sample growth).[^saro-2015] The optical-SZE positional offset distribution is well described by a two-component Gaussian mixture whose dominant central component matches [redMaPPer](../entities/redmapper.md)'s predicted centering probability ($\langle P_{\mathrm{cen}} \rangle = 0.79$).[^saro-2015]
- **Low-richness SZE deficit in stacked SPT-SZ maps:** Stacking [SPT-SZ](../entities/spt-sz.md) 95 and 150 GHz maps on 719 DES-SVA1 [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.2 < z < 0.9$, $124.6\,\mathrm{deg}^2$) detects SZE signal down to $\lambda \sim 20$.[^saro-2017] At $\lambda > 80$, SPT-calibrated $\zeta$–$\lambda$ and $Y_{\rm cyl}$–$\lambda$ relations agree with the data ($1 - b = 0.96 \pm 0.08$, $1 - f = 0.91 \pm 0.16$ for SPT $Y_{\rm cyl}$–$\lambda$), whereas at $20 < \lambda < 80$ all tested relations show steeper slopes than predicted and an SZE deficit by a factor of $\sim 0.20\text{--}0.80$ ($2.3\text{--}10\sigma$).[^saro-2017]
- **Low-mass group contamination in DES Y1:** Cross-matching 1005 [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($\hat{\lambda} > 40$) against [MCMF](../entities/mcmf.md)-cleaned [SPT-SZ](../entities/spt-sz.md) detections ($\xi > 4$) over $1463\,\mathrm{deg}^2$ yields 207 confirmations within $1.0\,\mathrm{Mpc}$ and $|\Delta z|/\bar{z} < 0.05$.[^grandis-2021a] A hierarchical Bayesian population fit yields a nearly linear richness–mass slope ($B_\lambda \sim 1$) and intrinsic scatter $\sigma_\lambda = 0.22 \pm 0.06$, while revealing a confirmation deficit at low richness corresponding to $>12\%$ ($>22\%$) contamination at richness 40 (20) by galaxy-group halos ($\sim 3\text{--}5 \times 10^{13}\,M_\odot$).[^grandis-2021a]
- **Resolution of the DES Y1 $S_8$ tension:** Replacing stacked weak lensing with [SPT-SZ](../entities/spt-sz.md) multiwavelength follow-up mass calibration (`SPT-OMR`) for $\sim 6500$ [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.2 < z < 0.65$) shifts $S_8$ from the optical-lensing value ($0.65 \pm 0.04$) and background-only model (`wo_PRJ`, $0.68 \pm 0.04$) up to $0.76 \pm 0.04$ (`w_PRJ`) and $0.79 \pm 0.03$ when combined with SPT-SZ counts at $z > 0.65$ (`SPT-NC`), restoring concordance with [Planck](../entities/planck.md) and other low-redshift probes while shifting the richness–mass normalization $A_\lambda$ by $\approx 18\%$ ($\sim 15\text{--}20\%$).[^costanzi-2021]
- **Rejection of pure log-normal scatter in DES Y3:** Matching 13,354 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\hat{\lambda} > 20$, $0.25 < z < 0.85$) against [SPT-SZ](../entities/spt-sz.md) ($\xi > 4.5$), SPTpol-500d ($\xi > 4.25$), and SPTpol-ECS ($\xi > 5$) produces 418 confirmed SZE matches (378 of 11,687 in $0.25 < z < 0.65$) with negligible false-match contamination.[^grandis-2025] Bayesian model comparison decisively rejects pure log-normal richness–mass scatter ($\Delta\mathrm{AIC} \approx 85$, $\Delta\mathrm{DIC} \approx 78$), rules out significant unvirialized contamination at $\hat{\lambda} > 100$, and identifies redshift-dependent projection trends (stronger at low-$z$/high-$\hat{\lambda}$, weaker at high-$z$) beyond simulation predictions.[^grandis-2025]
- **Forecasted calibration of lensing selection bias:** Forward modeling on [Cardinal](../entities/cardinal.md) and [Dark Emulator](../entities/dark-emulator.md) shows that an overlapping $1300\,\mathrm{deg}^2$ ($0.2 < z < 0.65$) [DES](../entities/des.md) [redMaPPer](../entities/redmapper.md) $\times$ [SPT-SZ](../entities/spt-sz.md) sample can constrain the average optical weak-lensing selection bias to $5\%$ accuracy and recover unbiased $\Delta\Sigma(r_{\rm p})$ profiles.[^zhou-2024]

## Tradeoffs / Physical Mechanism

- **Projection scatter versus gas selection:** Line-of-sight [projection effects](../concepts/projection-effects.md) and halo triaxiality coherently boost both optical richness $\lambda$ and projected lensing $\Delta\Sigma$ at fixed halo mass, whereas [SPT-SZ](../entities/spt-sz.md) SZE significance depends on integrated thermal electron pressure along a narrower physical kernel and is nearly immune to optical line-of-sight projections.[^costanzi-2021][^zhou-2024] However, high-$\xi$, low-$\lambda$ systems ($\xi \ge 5$, $\lambda \in [20, 50)$) can exhibit inverted lensing selection bias ($b_{\rm sel} < 1$) because they preferentially occupy underdense sightlines.[^zhou-2024]
- **Threshold and contaminant limits:** Because [SPT-SZ](../entities/spt-sz.md) lacks the sensitivity to detect individual galaxy-group-scale halos ($\sim 3\text{--}5 \times 10^{13}\,M_\odot$) boosted into the $\lambda > 20\text{--}40$ [redMaPPer](../entities/redmapper.md) catalog, contamination at low richness must be inferred statistically from confirmation deficits or stacked SZE signals until deeper surveys such as [SPT-3G](../entities/spt-3g.md) and [SRG/eROSITA](../entities/erosita.md) directly probe the group regime.[^grandis-2021a]
- **Secondary observational systematics:** Interpreting low-richness SZE deficits in [SPT-SZ](../entities/spt-sz.md) stacks requires separating optical projection contamination from radio/point-source contamination in SZE maps, richness-dependent optical-SZE [miscentering](../concepts/miscentering.md), matched-filter angular scale ($\theta_{500}$) priors, and intrinsic scatter in the [mass-richness relation](../concepts/mass-richness-relation.md).[^saro-2017]
- **Survey depth and redshift evolution:** Adding deeper [SPTpol](../entities/sptpol.md) fields alongside [SPT-SZ](../entities/spt-sz.md) reveals that [redMaPPer](../entities/redmapper.md) projection strength varies with redshift in ways not fully captured by simulation priors, requiring joint fitting of projection parameters with [cluster cosmology](../concepts/cluster-cosmology.md) data.[^grandis-2025]

## Related

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE survey providing the mass-limited calibration anchor.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder whose richness–mass relation, selection function, and centering are calibrated.
- [Multiwavelength Calibration calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md) — Broader multiwavelength calibration context including X-ray and SZE probes.
- [DES Y1 vs SPT-SZ](../relationships/des-y1-vs-spt-sz.md) — Comparison of DES Y1 optical cluster and SPT-SZ samples.
- [Projection Effects biases Cluster Richness](../relationships/projection-effects-biases-cluster-richness.md) — Mechanism driving low-richness contamination and non-log-normal scatter.
- [Projection Effects biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) — Correlated scatter mechanism addressed by joint $(\lambda, \xi)$ binning.
- [Miscentering biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md) — Centering offsets probed by optical-SZE positional cross-matching.

## Source History

- [saro-2015](../sources/saro-2015.md) — First DES-SVA1 $\times$ SPT-SZ cross-match calibrating the $\lambda$–mass relation, centering offset mixture model, and low-$\xi$ ($4 < \xi < 4.5$) optical confirmations.
- [saro-2017](../sources/saro-2017.md) — Stacked SPT-SZ 95/150 GHz measurements on 719 DES-SVA1 `redMaPPer` clusters, uncovering the $20 < \lambda < 80$ SZE deficit.
- [costanzi-2021](../sources/costanzi-2021.md) — Replaced DES Y1 stacked lensing with SPT-SZ follow-up mass calibration (`SPT-OMR`) and `SPT-NC`, resolving the DES Y1 $S_8$ tension and demonstrating preference for projection modeling (`PRJ`).
- [grandis-2021a](../sources/grandis-2021a.md) — Cross-matched DES Y1 `redMaPPer` against MCMF-cleaned SPT-SZ to quantify $>12\%$ ($>22\%$) low-mass group contamination at $\hat{\lambda} = 40$ ($20$).
- [zhou-2024](../sources/zhou-2024.md) — Formulated joint $(\lambda, \xi)$ forward modeling and likelihood analysis forecasting $5\%$ constraints on optical weak-lensing selection bias.
- [grandis-2025](../sources/grandis-2025.md) — Cross-matched 13,354 DES Y3 `redMaPPer` clusters against SPT-SZ and SPTpol, decisively rejecting pure log-normal scatter and revealing redshift-dependent projection trends.

[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M. 2021.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. Grandis, S. 2021.
[^grandis-2025]: Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections. Grandis, S. 2025.
[^saro-2015]: Constraints on the richness-mass relation and the optical-SZE positional offset distribution for SZE-selected clusters. Saro, A. 2015.
[^saro-2017]: Optical-SZE scaling relations for DES optically selected clusters within the SPT-SZ Survey. Saro, A. 2017.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. Zhou, Conghao. 2024.
