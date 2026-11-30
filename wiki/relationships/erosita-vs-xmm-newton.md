---
type: Relationship
title: "eROSITA vs. XMM-Newton Cluster X-Ray Calibration"
description: "Comparison and cross-calibration of SRG/eROSITA and XMM-Newton X-ray cluster observables, selection regimes, and optical-to-X-ray scaling relations."
tags: ["relationship", "compares"]
relation: "compares"
between: ["entities/erosita", "entities/xmm-newton"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "giles-2022"
    resource: "../sources/giles-2022.md"
    title: "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations"
    author: "human:giles-p-a"
    last_modified: 2022-01-01T00:00:00Z
  - id: "giles-2026"
    resource: "../sources/giles-2026.md"
    title: "A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region"
    author: "human:giles-p-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "pilling-2026"
    resource: "../sources/pilling-2026.md"
    title: "The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters"
    author: "human:pilling-j-e"
    last_modified: 2026-01-01T00:00:00Z
  - id: "ramos-ceja-2026"
    resource: "../sources/ramos-ceja-2026.md"
    title: "The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere"
    author: "human:ramos-ceja-m-e"
    last_modified: 2026-01-01T00:00:00Z
---

# eROSITA vs. XMM-Newton Cluster X-Ray Calibration

## Summary

[SRG/eROSITA (eRASS1)](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md) play complementary roles in X-ray galaxy cluster cosmology and [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md): eRASS1 delivers uniform, all-sky survey coverage with a well-characterized selection function across thousands of groups and clusters, whereas [XMM-Newton](../entities/xmm-newton.md) provides deeper archival and pointed exposures used for high-precision temperatures, lower-scatter mass proxies, and follow-up confirmation of optically selected systems.[^pilling-2026][^ramos-ceja-2026][^giles-2026][^giles-2022] Cross-calibrating both observatories with a unified **XGA** (`entities/xga`, candidate) analysis pipeline on 114 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters reveals that [XMM-Newton](../entities/xmm-newton.md) measures systematically higher global temperatures and luminosities than [SRG/eROSITA (eRASS1)](../entities/erosita.md), creating a richness-dependent normalization offset in $T_{\rm X}$–$\lambda_{\rm RM}$ while leaving $L_{\rm X, soft}$–$\lambda_{\rm RM}$ nearly unchanged.[^pilling-2026]

## Key Differences

| Property | [SRG/eROSITA (eRASS1)](../entities/erosita.md) | [XMM-Newton](../entities/xmm-newton.md) |
|---|---|---|
| **Survey Mode & Footprint** | Uniform all-sky scanning survey ($12{,}247$ primary eRASS1 systems in the western Galactic hemisphere; $\approx 4{,}200~\mathrm{deg}^2$ overlap with [DES](../entities/des.md))[^ramos-ceja-2026][^giles-2026] | Heterogeneous archival footprint of pointed and serendipitous observations (e.g., [XMM Cluster Survey (XCS)](../entities/xcs.md) covering $1{,}189$ clean [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters)[^giles-2022] |
| **Typical Exposure & Depth** | Shallow all-sky survey exposures ($\sim 190~\mathrm{s}$ mean over the [DES](../entities/des.md) overlap; $\approx 500~\mathrm{s}$ in a $\sim 180~\mathrm{deg}^2$ high-exposure region), with deep ($\sim 80{,}000~\mathrm{s}$) pointed CAL-PV calibration fields[^giles-2026][^pilling-2026] | Deep archival exposures capable of detecting virialised gas in eRASS1 unmatched high-richness optical clusters and measuring $L_X$ and $T_X$ across hundreds of systems[^giles-2026][^giles-2022] |
| **Global $T_{\rm X}$ & $L_{\rm X}$ Calibration** | Baseline survey-mode $T_{\rm X}$, $L_{\rm X, soft}$, and $L_{\rm X, bol}$ across 114 shared `DES-XCS-eRO` clusters[^pilling-2026] | Systematically higher by $28 \pm 7\%$ in $T_{\rm X}$, $19 \pm 6\%$ in $L_{\rm X, soft}$, and $34 \pm 7\%$ in $L_{\rm X, bol}$ (fixed-slope power-law fit)[^pilling-2026] |
| **Optical–X-Ray Scaling Relations** | Consistent $L_{\rm X, soft}$–$\lambda_{\rm RM}$ relation; lower $T_{\rm X}$–$\lambda_{\rm RM}$ normalization (largest difference at high $\lambda_{\rm RM}$) with slopes consistent within $1\sigma$[^pilling-2026] | Higher $T_{\rm X}$–$\lambda_{\rm RM}$ normalization; $T_X$–$\lambda_{\rm RM}$ exhibits roughly one-third the scatter of $L_X$–$\lambda_{\rm RM}$[^pilling-2026][^giles-2022] |
| **Dominant Selection Systematics** | Flux-sensitivity misses at higher $z$ / lower $\lambda_{\rm RM}$ and point-source coincidence near clusters; modeled via digital-twin sky-dependent selection functions[^giles-2026][^ramos-ceja-2026] | Incompleteness and selection bias between deliberately targeted and serendipitous observations in $L_X$–$T_X$ and $L_X$–$\lambda_{\rm RM}$ (persisting after core exclusion)[^giles-2022] |

## Evidence

- **Unified `DES-XCS-eRO` cross-calibration (`N = 114`):** Extending **XGA** (`entities/xga`, candidate) with **DAXA** (`entities/daxa`, candidate) and [eSASS](../entities/esass.md) to process both observatories identically on 114 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters in [XCS](../entities/xcs.md) and **eRASS1** (`entities/erass1`, candidate) yields [XMM-Newton](../entities/xmm-newton.md) global temperatures $28 \pm 7\%$ higher on average, soft-band luminosities $19 \pm 6\%$ higher, and bolometric luminosities $34 \pm 7\%$ higher (fixed-slope power-law fits) than [SRG/eROSITA (eRASS1)](../entities/erosita.md).[^pilling-2026]
- **Pointed profile agreement vs. survey-mode global offsets:** On a deep ($\sim 80{,}000~\mathrm{s}$) pointed CAL-PV observation of A3158 ($z = 0.059$, observation ID 700177), the **XGA** (`entities/xga`, candidate) [eROSITA](../entities/erosita.md) pipeline recovers radial temperature, gas density, and hydrostatic mass profiles consistent with [XMM-Newton](../entities/xmm-newton.md), and is further validated against **eeHIFLUGCS** (`entities/eehiflugcs`, candidate) ($119$ clusters with core-excluded $T_{\rm X}^{\rm CE}$).[^pilling-2026]
- **Impact on richness scaling relations:** Across the `DES-XCS-eRO` sample, the $L_{\rm X, soft}$–$\lambda_{\rm RM}$ relation shows minimal difference between [SRG/eROSITA (eRASS1)](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md), whereas $T_{\rm X}$–$\lambda_{\rm RM}$ exhibits a clear normalization offset—most pronounced at high richness—while maintaining slopes consistent within $1\sigma$.[^pilling-2026]
- **Complementarity on eRASS1 non-detections:** In a $\sim 180~\mathrm{deg}^2$ high-exposure eRASS1 region ($\mathrm{Exp}_{eRASS} \approx 500~\mathrm{s}$) containing 57 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda_{\rm RM} > 50$, $0.2 < z < 0.65$), 45 match extended eRASS1 clusters and 12 are unmatched; external [XMM-Newton](../entities/xmm-newton.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md), and SPT observations confirm virialised gas in 5 of the 12 unmatched clusters, supporting forced-photometry results that the unmatched systems simply lie below eRASS1 extended-source flux sensitivity.[^giles-2026]
- **Population-scale eRASS1 vs. archival XMM-Newton studies:** eRASS1 enables scaling-relation constraints across $3{,}061$ high-purity ($\sim 98\%$) groups and clusters ($0.05 < z < 1.07$, including $219$ groups with $M_{500} < 10^{14}~M_{\odot}$) using **MBProj2D** (`entities/mbproj2d`, candidate) and a weak-lensing-calibrated [Halo Mass Function](../concepts/halo-mass-function.md), favoring strong or stronger AGN feedback in the [FLAMINGO simulations](../entities/flamingo.md) at $kT > 3~\mathrm{keV}$.[^ramos-ceja-2026] Meanwhile, archival [XMM-Newton](../entities/xmm-newton.md) follow-up of [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters in [XCS](../entities/xcs.md) delivers 456 $L_X$ and 381 $T_X$ measurements (plus 599 $L_X$ upper limits), establishing that $T_X$–$\lambda_{\rm RM}$ scatter is roughly one-third that of $L_X$–$\lambda_{\rm RM}$ and testing spatial isotropy in $L_X$–$T_X$ within a single-telescope sample.[^giles-2022]

## Tradeoffs / Physical Mechanism

- **Calibration transfer across surveys:** Because [XMM-Newton](../entities/xmm-newton.md) yields systematically higher global $T_{\rm X}$ and $L_{\rm X}$ than [SRG/eROSITA (eRASS1)](../entities/erosita.md), scaling relations and hydrostatic mass calibrations cannot be transferred directly between observatories without an empirical cross-calibration, particularly for temperature-based mass proxies at high optical richness.[^pilling-2026]
- **Uniform selection vs. pointed bias and depth:** [SRG/eROSITA (eRASS1)](../entities/erosita.md) minimizes targeted-observation bias by providing continuous all-sky coverage modeled with digital-twin selection functions, yet shallow survey exposures miss higher-redshift, lower-richness clusters and can be affected by nearby point sources (7 of 12 unmatched clusters in the high-exposure DES region coincide within $30^{\prime\prime}$ with eRASS1 point sources).[^ramos-ceja-2026][^giles-2026] Conversely, archival [XMM-Newton](../entities/xmm-newton.md) data recover lower-scatter $T_{\rm X}$ measurements and deeper confirmation of virialised gas, but mixing deliberately targeted and serendipitous [XMM-Newton](../entities/xmm-newton.md) pointings introduces significant selection biases in $L_X$–$T_X$ and $L_X$–$\lambda_{\rm RM}$ that persist even after core exclusion.[^giles-2022][^giles-2026]

## Related

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — All-sky X-ray survey observatory compared in this relationship.
- [XMM-Newton](../entities/xmm-newton.md) — Deep pointed and archival X-ray observatory compared in this relationship.
- [DES Year 3](../entities/des-y3.md) — Optical survey providing the shared `DES-XCS-eRO` [redMaPPer](../entities/redmapper.md) cross-calibration sample.
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — Archival [XMM-Newton](../entities/xmm-newton.md) survey pipeline used for both SDSS DR8 and DES Y3 cluster analyses.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint optical and X-ray/SZ calibration framework relying on cross-calibrated $L_{\rm X}$ and $T_{\rm X}$ proxies.
- [DES Year 3 Calibrates eROSITA](../relationships/des-y3-calibrates-erosita.md) — Optical richness and completeness characterization of eRASS1 in the DES footprint.
- [Multiwavelength Calibration Calibrates eROSITA](../relationships/multiwavelength-calibration-calibrates-erosita.md) — Weak-lensing and multi-probe calibration of eROSITA cluster observables.

## Source History

- [pilling-2026](../sources/pilling-2026.md) — Performed the direct **XGA** (`entities/xga`, candidate) cross-calibration of [eROSITA](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md) on 114 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters and the pointed CAL-PV A3158 validation, quantifying global $T_{\rm X}$, $L_{\rm X, soft}$, $L_{\rm X, bol}$, and $T_{\rm X}$–$\lambda_{\rm RM}$ offsets.
- [giles-2026](../sources/giles-2026.md) — Censused 57 $\lambda_{\rm RM} > 50$ [DES Year 3](../entities/des-y3.md) clusters in a high-exposure eRASS1 field and used external [XMM-Newton](../entities/xmm-newton.md) (plus ACT/SPT) data to confirm virialised gas in eRASS1-unmatched clusters.
- [ramos-ceja-2026](../sources/ramos-ceja-2026.md) — Derived population-level eRASS1 X-ray scaling relations ($L_{\mathrm{X}}$–$T$, $L_{\mathrm{X}}$–$M_{\mathrm{gas}}$, $L_{\mathrm{X}}$–$Y_{\mathrm{X}}$, $M_{\mathrm{gas}}$–$T$) across $3{,}061$ groups and clusters with sky-dependent digital-twin selection modeling.
- [giles-2022](../sources/giles-2022.md) — Characterized $L_X$ and $T_X$ scatter, targeted-versus-serendipitous selection biases, and single-telescope sky isotropy in [XMM-Newton](../entities/xmm-newton.md) [XCS](../entities/xcs.md) follow-up of [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters.

[^giles-2022]: The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations. human:giles-p-a. 2022.
[^giles-2026]: A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region. human:giles-p-a. 2026.
[^pilling-2026]: The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters. human:pilling-j-e. 2026.
[^ramos-ceja-2026]: The SRG/eROSITA all-sky survey: X-ray scaling relations of galaxy groups and clusters in the western Galactic hemisphere. human:ramos-ceja-m-e. 2026.
