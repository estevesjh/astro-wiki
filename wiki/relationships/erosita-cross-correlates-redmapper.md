---
type: Relationship
title: "eROSITA X-Ray Catalogs Cross-Correlated with redMaPPer"
description: "Cross-correlating SRG/eROSITA X-ray cluster catalogs with optically selected redMaPPer samples connects intracluster medium observables to optical richness, enabling completeness censuses, X-ray observatory cross-calibration, and tests of optical substructure against X-ray morphology and scaling-relation scatter."
tags: ["relationship", "cross-correlates"]
relation: "cross-correlates"
between: ["entities/erosita", "entities/redmapper"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:26Z }
sources:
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
  - id: "tuomainen-2026"
    resource: "../sources/tuomainen-2026.md"
    title: "Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations"
    author: "human:tuomainen-r"
    last_modified: 2026-01-01T00:00:00Z
---

# eROSITA X-Ray Catalogs Cross-Correlated with redMaPPer

## Summary

Cross-correlating X-ray galaxy cluster catalogs from [SRG/eROSITA (eRASS1)](../entities/erosita.md) with optically selected cluster catalogs built by [redMaPPer](../entities/redmapper.md) links X-ray intracluster medium (ICM) detections, luminosities, temperatures, and morphological diagnostics to optical richness ($\lambda$) and probabilistic galaxy memberships across wide-field imaging surveys.[^giles-2026][^pilling-2026][^tuomainen-2026] In [DES Year 3](../entities/des-y3.md), matching high-richness redMaPPer clusters against eRASS1 provides an X-ray census of optical detections in deep-exposure regions and supplies a joint cluster sample for cross-calibrating [eROSITA](../entities/erosita.md) against [XMM-Newton](../entities/xmm-newton.md).[^giles-2026][^pilling-2026] Across the wider **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate), cross-matching redMaPPer clusters with eRASS1 connects optically identified member-galaxy substructure to X-ray morphological disturbance and scatter in the $L_X$–$\lambda$ [Mass-Richness Relation](../concepts/mass-richness-relation.md).[^tuomainen-2026]

## Key Differences

Rather than a direct method-to-method comparison, the cross-correlation between [eROSITA](../entities/erosita.md) and [redMaPPer](../entities/redmapper.md) operates across three complementary multiwavelength regimes:

- **High-exposure X-ray census of optical clusters:** Matching volume-limited [DES Year 3](../entities/des-y3.md) redMaPPer clusters ($\lambda_{\rm RM} > 50$, $0.2 < z < 0.65$) against the eRASS1 extended-source catalog ($0.2\text{--}2.3~\mathrm{keV}$) tests how completely X-ray catalogs recover massive optical clusters and uses forced photometry plus external X-ray/SZ observations to characterize unmatched systems.[^giles-2026]
- **Optical selection for X-ray observatory cross-calibration:** Drawing a common cluster sample from the DES Y3 redMaPPer catalog enables unified spectral, luminosity, and hydrostatic profile extraction across [eROSITA](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md) using **XGA** (`entities/xga`, candidate) and **DAXA** (`entities/daxa`, candidate).[^pilling-2026]
- **Substructure-morphology and scaling-relation coupling:** Cross-matching **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate) redMaPPer clusters ($z < 1$) with the eRASS1 cluster and morphological catalogs connects 2D projected optical substructure identified by **HDBSCAN** (`entities/hdbscan`, candidate) to eRASS1 X-ray morphology and redshift-dependent scatter in $L_X$–$\lambda$.[^tuomainen-2026]

## Evidence

- **DES Y3 $\times$ eRASS1 high-exposure census:** Within a $\sim 180~\mathrm{deg}^2$ high-exposure eRASS1 region ($60^{\circ} < \mathrm{R.A.} < 90^{\circ}$, $-58^{\circ} < \mathrm{Dec} < -48^{\circ}$), cross-matching 57 high-richness ($\lambda_{\rm RM} > 50$, $0.2 < z < 0.65$) [DES Year 3](../entities/des-y3.md) redMaPPer (v6.4.22+2) clusters yields 45 catalogued eRASS1 X-ray matches and 12 unmatched systems.[^giles-2026] Follow-up of the 12 unmatched systems with eRASS1 forced photometry, visual inspection of $2 \times 2~\mathrm{Mpc}$ optical and X-ray cutouts in **OCTAVIUS** (`entities/octavius`, candidate), and external [XMM-Newton](../entities/xmm-newton.md) (confirming virialised gas in clusters such as RMID 2096), [SPT-SZ](../entities/spt-sz.md), and [ACT](../entities/act.md) data characterizes the unmatched population.[^giles-2026]
- **eROSITA–XMM-Newton cross-calibration sample:** Using 114 [DES Year 3](../entities/des-y3.md) redMaPPer clusters drawn from the 21,092-cluster volume-limited catalog (from [DECam](../entities/decam.md) observations), [eROSITA](../entities/erosita.md) all-sky survey data across the western galactic hemisphere ($20,626.5\ \mathrm{deg}^2$) and CAL-PV pointed data (A3158, obsID 700177) are cross-calibrated against [XMM-Newton](../entities/xmm-newton.md) / [XMM Cluster Survey (XCS)](../entities/xcs.md) observations for X-ray temperatures, luminosities, and optical–X-ray scaling relations.[^pilling-2026]
- **DESI Legacy Surveys redMaPPer $\times$ eRASS1 substructure correlation:** Starting from 4,029,875 **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate) redMaPPer clusters at $z < 1$ (reduced by 13% after quality cuts $S < 1.3$ and $f < 0.2$) and cross-matching against the 12,247-cluster eRASS1 catalog and its morphological parameter catalog shows that optical substructure detected via two-step **HDBSCAN** (`entities/hdbscan`, candidate) on member positions correlates with eRASS1 X-ray morphological disturbance and redshift-dependent scatter in the $L_X$–$\lambda$ scaling relation fitted with **linmix** (`entities/linmix`, candidate).[^tuomainen-2026]

## Tradeoffs / Physical Mechanism

- **Optical confirmation vs. independent optical selection:** While the eRASS1 extended-source catalog of 12,247 clusters relies on **eROMaPPer** (`entities/erompper`, candidate) applied to Legacy Survey DR9-North and DR10 for optical confirmation and redshifts, cross-correlating eRASS1 with independent [DES Year 3](../entities/des-y3.md) redMaPPer catalogs tests cluster recovery across different optical depths and selection footprints ($\approx 4,200~\mathrm{deg}^2$ parent DES overlap).[^giles-2026]
- **Optical substructure and ICM disturbance:** Probabilistic galaxy memberships from [redMaPPer](../entities/redmapper.md) allow density-based clustering algorithms such as **HDBSCAN** (`entities/hdbscan`, candidate) (validated on **Uchuu simulations** (`entities/uchuu`, candidate) containing 210 clusters and 2,524 dark matter halos) to separate host clusters from projected or merging substructures, revealing a physical link between dynamical state in the galaxy distribution, X-ray morphology in eRASS1, and scatter in the $L_X$–$\lambda$ relation.[^tuomainen-2026]
- **Survey-mode vs. pointed X-ray systematics:** Joint optical selection with [redMaPPer](../entities/redmapper.md) provides a shared cluster sample across [eROSITA](../entities/erosita.md) and deeper pointed [XMM-Newton](../entities/xmm-newton.md) observations, enabling uniform [eSASS](../entities/esass.md) and **XMM-Newton SAS** (`entities/xmm-sas`, candidate) v22.1.0 processing via **XGA** (`entities/xga`, candidate) and validation against the flux-limited **eeHIFLUGCS** (`entities/eehiflugcs`, candidate) [MCXC](../entities/mcxc.md) reference sample.[^pilling-2026]

## Related

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray all-sky survey providing extended-source cluster catalogs, luminosities, temperatures, and morphological parameters.[^giles-2026][^pilling-2026][^tuomainen-2026]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder supplying richness-selected catalogs and probabilistic galaxy memberships for X-ray matching.[^giles-2026][^pilling-2026][^tuomainen-2026]
- [DES Year 3](../entities/des-y3.md) — Parent optical survey for the high-exposure eRASS1 census and the 114-cluster X-ray cross-calibration sample.[^giles-2026][^pilling-2026]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray observatory used both to confirm unmatched DES Y3 redMaPPer systems and to cross-calibrate eROSITA temperatures and luminosities.[^giles-2026][^pilling-2026]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint optical and X-ray/SZ framework anchoring cluster richness and X-ray observables.[^giles-2026][^pilling-2026]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Optical–X-ray scaling relations ($L_X$–$\lambda$ and temperature–richness) calibrated and tested for substructure-driven scatter.[^pilling-2026][^tuomainen-2026]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness estimator ($\lambda$) linking redMaPPer detections to eROSITA X-ray selection and scaling scatter.[^giles-2026][^tuomainen-2026]

## Source History

- [giles-2026](../sources/giles-2026.md) — Cross-matched 57 high-richness ($\lambda_{\rm RM} > 50$, $0.2 < z < 0.65$) DES Y3 redMaPPer clusters with eRASS1 in a $\sim 180~\mathrm{deg}^2$ high-exposure region, finding 45 catalogued matches and 12 unmatched systems analysed with forced photometry and external XMM-Newton/SPT-SZ/ACT data.[^giles-2026]
- [pilling-2026](../sources/pilling-2026.md) — Cross-calibrated eROSITA and XMM-Newton X-ray temperatures, luminosities, and optical–X-ray scaling relations using 114 DES Y3 redMaPPer clusters and unified XGA/DAXA processing.[^pilling-2026]
- [tuomainen-2026](../sources/tuomainen-2026.md) — Cross-matched DESI Legacy Imaging Surveys redMaPPer clusters with eRASS1 to link HDBSCAN-detected optical substructure to X-ray morphological disturbance and redshift-dependent $L_X$–$\lambda$ scaling scatter.[^tuomainen-2026]

[^giles-2026]: A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region. human:giles-p-a. 2026.
[^pilling-2026]: The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters. human:pilling-j-e. 2026.
[^tuomainen-2026]: Substructure in redMaPPer clusters and its impact on X-ray morphology and scaling relations. human:tuomainen-r. 2026.
