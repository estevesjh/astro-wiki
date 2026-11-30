---
type: Relationship
title: "Multiwavelength Calibration of Cluster Cosmology"
description: "Jointly combining Sunyaev-Zel'dovich, X-ray, optical, and weak-lensing observables breaks mass-calibration degeneracies and isolates optical selection and miscentering systematics in cluster cosmology."
tags: ["cluster-cosmology", "multiwavelength-calibration", "mass-calibration"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
relation: "calibrates"
between: ["concepts/multiwavelength-calibration", "concepts/cluster-cosmology"]
sources:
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
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
---

# Multiwavelength Calibration of Cluster Cosmology

## Summary

[Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) provides the empirical mass anchor and systematic cross-checks required to turn galaxy cluster number counts into unbiased [Cluster Cosmology](../concepts/cluster-cosmology.md) constraints.[^bocquet-2019][^costanzi-2021][^ghirardini-2024] Across Sunyaev-Zel'dovich (SZ), X-ray, and optical surveys, combining an intracluster medium (ICM) observable or optical [Cluster Richness](../concepts/cluster-richness.md) with targeted or survey-wide weak gravitational lensing (WL) and X-ray follow-up constrains the normalization, mass slope, redshift evolution, and correlated intrinsic scatter of observable–mass scaling relations simultaneously with cosmological parameters.[^bocquet-2019][^costanzi-2021][^ghirardini-2024]

When applied to optically selected samples such as [DES Y1](../entities/des-y1.md) and [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters, SZ and X-ray cross-calibration also tests whether low-richness cosmological discrepancies—such as the low $S_8$ inferred from DES Y1 stacked WL—originate from [Optical Selection Bias](../concepts/optical-selection-bias.md), [Projection Effects](../concepts/projection-effects.md), or [Miscentering](../concepts/miscentering.md).[^costanzi-2021][^kelly-2024] In ICM-selected samples from [SPT-SZ](../entities/spt-sz.md) and [SRG/eROSITA](../entities/erosita.md), optical confirmation supplies photometric redshifts and purity filtering while overlapping wide-field WL surveys calibrate total cluster masses $M_{500}$ to achieve cosmological precision competitive with [Planck](../entities/planck.md) CMB measurements.[^bocquet-2019][^ghirardini-2024]

## Key Differences

Multiwavelength calibration operates through complementary observable pairings rather than a single universal pipeline, using ICM mass proxies, WL shear profiles, and optical confirmation to mitigate each probe's dominant systematics.[^bocquet-2019][^costanzi-2021][^ghirardini-2024][^kelly-2024] In SZ and X-ray abundance experiments, optical catalogs provide cluster confirmation and redshifts while targeted or wide-field WL anchors the absolute mass scale under wide priors on scaling-relation parameters.[^bocquet-2019][^ghirardini-2024] Conversely, in optical abundance analyses, SZ follow-up and archival X-ray observations supply nearly mass-limited, projection-insensitive anchors that calibrate the [Mass-Richness Relation](../concepts/mass-richness-relation.md) and empirically measure the cluster miscentering distribution $P(R_{\mathrm{mis}})$.[^costanzi-2021][^kelly-2024]

## Evidence

- **Direct WL + X-ray calibration of SPT-SZ:** In the $2500~\mathrm{deg}^2$ [SPT-SZ](../entities/spt-sz.md) sample (365 $\xi > 5$ candidates, 343 optically confirmed over $0.25 < z < 1.75$), incorporating direct WL data for 32 clusters (19 from Magellan/Megacam at $0.28 < z < 0.63$ and 13 from the [Hubble Space Telescope](../entities/hst.md) at $0.58 < z < 1.13$) alongside [Chandra X-ray Observatory](../entities/chandra.md) $Y_\mathrm{X}$ and $M_\mathrm{gas}$ measurements for 89 clusters yields flat $\nu\Lambda$CDM constraints of $\Omega_\mathrm{m} = 0.276 \pm 0.047$, $\sigma_8 = 0.781 \pm 0.037$, and $\sigma_8(\Omega_\mathrm{m}/0.3)^{0.2} = 0.766 \pm 0.025$ from cluster data alone, with WL systematic mass uncertainties of $5.6\%$ (Megacam) and $9.2\text{--}9.4\%$ (HST).[^bocquet-2019]
- **Resolving the DES Y1 [S8 Tension](../concepts/s8-tension.md) with SPT-SZ follow-up:** Replacing stacked WL in [DES Y1](../entities/des-y1.md) ($\sim 6500$ [redMaPPer](../entities/redmapper.md) clusters with $\lambda > 20$, $0.2 < z < 0.65$) with [SPT-SZ](../entities/spt-sz.md) multiwavelength follow-up (`SPT-OMR`) and modeling line-of-sight projection shifts $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) to $0.76 \pm 0.04$ (`w_PRJ`, DES+SPT) and $0.79 \pm 0.03$ when combined with high-redshift SPT-SZ number counts (`SPT-NC` at $z > 0.65$), resolving the discrepancy with [abbott-2020](../sources/abbott-2020.md) ($S_8 = 0.65 \pm 0.04$).[^costanzi-2021]
- **Projection-driven shift in optical mass scale:** Modeling the full projection-effect kernel (`PRJ`) rather than Gaussian background-only noise (`BKG`) in the joint DES Y1 + SPT-SZ analysis shifts the inferred optical mass–richness normalization $A_\lambda$ systematically by $\approx 18\%$ ($\sim 15\text{--}20\%$) and is preferred by the combined DES+SPT dataset.[^costanzi-2021]
- **eRASS1 X-ray counts + optical confirmation + multi-survey WL:** Combining 5,259 [SRG/eROSITA](../entities/erosita.md) eRASS1 clusters ($\approx 94\%$ purity over $12,791~\mathrm{deg}^2$, $0.1 < z_\lambda < 0.8$, optically confirmed with **eROMaPPer** (`entities/erompper`, candidate) on DESI Legacy Survey DR10-South) with WL mass calibration for 2,588 clusters across $4,968~\mathrm{deg}^2$ overlapping [DES Y3](../entities/des-y3.md), **KiDS** (`entities/kids`, candidate), and [HSC Y3](../entities/hsc-y3.md) yields flat $\Lambda$CDM constraints of $\Omega_{\mathrm{m}} = 0.29^{+0.01}_{-0.02}$, $\sigma_8 = 0.88 \pm 0.02$, and $S_8 = 0.86 \pm 0.01$, consistent with [Planck](../entities/planck.md) and tightening $\sum m_\nu < 0.43~\mathrm{eV}$ (95% C.L., eRASS1 alone) to $< 0.11~\mathrm{eV}$ when combined with Planck CMB chains.[^ghirardini-2024]
- **Archival X-ray calibration of DES Y3 miscentering and scatter:** Cross-matching the [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) catalog (21,092 clusters, $\lambda > 20$, $0.2 < z < 0.65$) with archival [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) observations (676 clusters with coverage, 239 high-SNR detections with $\mathrm{SNR} > 9$) establishes a centered fraction $f_{\mathrm{cen}} = 0.81 \pm 0.05$ ($f_{\mathrm{mis}} = 0.19 \pm 0.05$) independent of richness and redshift, and an intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter of $0.21 \pm 0.01$ implying $\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$.[^kelly-2024]

## Tradeoffs / Physical Mechanism

- **Mass-proxy immunity to projection vs. survey depth:** Thermal SZ and X-ray observables trace the hot ICM and are far less susceptible to line-of-sight [Projection Effects](../concepts/projection-effects.md) than optical richness, enabling an independent mass anchor when cross-matched against optical catalogs.[^costanzi-2021] However, ICM surveys require optical confirmation (via [redMaPPer](../entities/redmapper.md) or **eROMaPPer** (`entities/erompper`, candidate)) to remove residual contamination ($\sim 6\%$ in eRASS1) and obtain redshifts, and rely on WL data to anchor absolute halo masses without informative scaling priors.[^bocquet-2019][^ghirardini-2024]
- **Correlated scatter and selection modeling:** Simultaneous Bayesian fits must model correlated lognormal intrinsic scatter across SZ, X-ray, and WL observables, forward-model selection thresholds (such as extent likelihood in X-ray or $\xi > 5$ in SZ), and incorporate simulation-calibrated priors for halo triaxiality, baryonic feedback, [Miscentering](../concepts/miscentering.md), and correlated large-scale structure.[^bocquet-2019][^ghirardini-2024]
- **Isolating optical systematics:** Archival X-ray offsets show that $10\text{--}20\%$ of [redMaPPer](../entities/redmapper.md) clusters are miscentered—often because masking or nearby bright objects remove the true central from the member catalog ($\sim 40\%$ of miscentered systems)—and that miscentering does not vary strongly with richness, demonstrating that miscentering alone cannot explain the low-richness DES Y1 [S8 Tension](../concepts/s8-tension.md) and pointing instead to [Optical Selection Bias](../concepts/optical-selection-bias.md) and projection effects in stacked [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) measurements.[^costanzi-2021][^kelly-2024]

## Related

- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — source concept representing joint optical, SZ, X-ray, and weak-lensing calibration
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — target concept whose parameter inference depends on unbiased cluster mass calibration
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — primary scaling relation anchored via multiwavelength follow-up
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — low-richness systematic isolated by SZ cross-calibration
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight richness scatter calibrated using SPT-SZ follow-up
- [Miscentering](../concepts/miscentering.md) — optical center offset distribution calibrated against Chandra and XMM-Newton X-ray peaks
- [S8 Tension](../concepts/s8-tension.md) — cosmological discrepancy between DES Y1 optical clusters and CMB probes resolved by multiwavelength calibration
- [SPT-SZ](../entities/spt-sz.md) — SZ cluster survey anchoring both direct WL cosmology and DES Y1 richness calibration
- [SRG/eROSITA](../entities/erosita.md) — all-sky X-ray survey calibrated by DES Y3, KiDS, and HSC Y3 weak lensing

## Source History

- [bocquet-2019](../sources/bocquet-2019.md) — performed the first direct Magellan/HST weak-lensing and Chandra X-ray mass calibration of SPT-SZ cluster cosmology with non-informative scaling-relation priors.[^bocquet-2019]
- [costanzi-2021](../sources/costanzi-2021.md) — used SPT-SZ multiwavelength follow-up and number counts to calibrate DES Y1 redMaPPer abundances, resolving the DES Y1 cluster $S_8$ tension and demonstrating sensitivity to projection-effect modeling.[^costanzi-2021]
- [ghirardini-2024](../sources/ghirardini-2024.md) — calibrated 5,259 eRASS1 X-ray clusters optically confirmed with eROMaPPer using overlapping DES Y3, KiDS, and HSC Y3 weak lensing to obtain Planck-competitive $\Lambda$CDM and neutrino mass constraints.[^ghirardini-2024]
- [kelly-2024](../sources/kelly-2024.md) — calibrated DES Y3 redMaPPer miscentering and $T_{\mathrm{X}}$–$\lambda$ / $L_{\mathrm{X}}$–$\lambda$ scaling relations using archival Chandra and XMM-Newton observations.[^kelly-2024]

[^bocquet-2019]: Cluster Cosmology Constraints from the 2500 deg<SUP>2</SUP> SPT-SZ Survey: Inclusion of Weak Gravitational Lensing Data from Magellan and the Hubble Space Telescope. Bocquet, S.. 2019.
[^costanzi-2021]: Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data. Costanzi, M.. 2021.
[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. Ghirardini, V.. 2024.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. Kelly, P. M.. 2024.
