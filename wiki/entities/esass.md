---
type: Entity
title: "eSASS (eROSITA Science Analysis Software System)"
description: "The X-ray data reduction, processing, and source-detection software pipeline used by the German eROSITA consortium to produce eFEDS and eRASS1 galaxy cluster catalogs."
tags: ["code", "x-ray-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:31:32Z }
sources:
  - id: "chiu-2022"
    resource: "../sources/chiu-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey"
    author: "human:chiu-i-non"
    last_modified: 2022-01-01T00:00:00Z
  - id: "chiu-2023"
    resource: "../sources/chiu-2023.md"
    title: "Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey"
    author: "human:chiu-i-non"
    last_modified: 2023-01-01T00:00:00Z
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "giles-2026"
    resource: "../sources/giles-2026.md"
    title: "A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region"
    author: "human:giles-p-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "grandis-2024"
    resource: "../sources/grandis-2024.md"
    title: "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters"
    author: "human:grandis-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kluge-2024"
    resource: "../sources/kluge-2024.md"
    title: "The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere"
    author: "human:kluge-m"
    last_modified: 2024-01-01T00:00:00Z
---

# eSASS (eROSITA Science Analysis Software System)

## Overview
The eROSITA Science Analysis Software System (`eSASS`) is the X-ray data reduction, processing, and source-detection pipeline used by the German eROSITA consortium for **SRG/eROSITA** (`entities/erosita`, candidate) observations.[^chiu-2022][^chiu-2023][^grandis-2024][^giles-2026] Across eROSITA performance-verification and all-sky survey analyses, `eSASS` processes soft X-ray ($0.2\text{--}2.3\,\mathrm{keV}$) observations to detect point and extended sources and extract catalog observables such as detection likelihood ($\mathcal{L}_{\mathrm{det}}$ / $\mathtt{DET\_LIKE}$), extent likelihood ($\mathcal{L}_{\mathrm{ext}}$ / $\mathtt{EXT\_LIKE}$), source extent ($\mathrm{EXT}$), and X-ray count rate ($\eta$ or $CR$).[^chiu-2022][^chiu-2023][^grandis-2024][^kluge-2024]

In the **eROSITA Final Equatorial Depth Survey (eFEDS)** (`entities/efeds`, candidate), `eSASS` (`eSASSusers_201009`, `eSASS/NRTA`) produced the parent catalog of 542 X-ray cluster candidates over $\approx 140~\mathrm{deg}^2$.[^chiu-2022][^chiu-2023] In the first six-month All-Sky Survey (eRASS1) across the western Galactic hemisphere ($179.9442^\circ < l < 359.9442^\circ$), `eSASS` produced the cleaned extended-source candidate catalog (`SPLIT_CLEANED`, comprising 14,818 sources in the $13{,}116~\mathrm{deg}^2$ DESI Legacy Imaging Surveys overlap) that underpins eRASS1 optical identification, weak-lensing mass calibration, and cosmological abundance studies.[^kluge-2024][^ghirardini-2024][^grandis-2024]

## Key Facts
- **Subtype:** code
- **Domain:** X-ray data reduction, cluster detection, and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^chiu-2023][^ghirardini-2024]
- **Key Specifications:** Processes $0.2\text{--}2.3\,\mathrm{keV}$ eROSITA data (including `eSASSusers_201009` and `eSASS/NRTA` releases in eFEDS) to deliver X-ray count rates, source extent $\mathrm{EXT}$ (capped at $\mathrm{EXT}_{\mathrm{up}} = 60\ \mathrm{arcsec}$ in eFEDS and zeroed below point-source thresholds), detection likelihood ($\mathcal{L}_{\mathrm{det}} > 5$ in eFEDS; $\mathtt{DET\_LIKE} > 12$ in the DES Y3 eRASS1 sample), and extent likelihood ($\mathcal{L}_{\mathrm{ext}} > 6$ / $\mathtt{EXT\_LIKE} > 6$ for eFEDS and eRASS1 cosmology samples).[^chiu-2022][^chiu-2023][^ghirardini-2024][^grandis-2024]

## Relevance
`eSASS` defines the primary X-ray selection observables and catalogs for both eFEDS and eRASS1 galaxy cluster cosmology, making its source-detection thresholds and catalog systematics foundational to downstream optical confirmation, weak-lensing mass calibration, and **Halo Mass Function** (`concepts/halo-mass-function`, candidate) modeling.[^chiu-2023][^ghirardini-2024][^grandis-2024] Because raw `eSASS` extended-source catalogs contain point-source/AGN and false-detection contamination ($\approx 20\%$ in the 542 raw eFEDS candidates and $\sim 14\%$ in the primary 12,247 eRASS1 catalog before conservative cosmology cuts), `eSASS` outputs are paired with optical cluster finders—**Multi-Component Matched Filter (MCMF)** (`entities/mcmf`, candidate), **eROMaPPer** (`entities/erompper`, candidate), and the **redMaPPer cluster finder** (`entities/redmapper`, candidate)—and statistical mixture models in cosmological likelihoods.[^chiu-2023][^kluge-2024][^ghirardini-2024][^grandis-2024]

Methodological studies also highlight specific `eSASS` pipeline limitations that shape cluster selection modeling: in eFEDS, the $\mathrm{EXT}_{\mathrm{up}} = 60\ \mathrm{arcsec}$ cap and zeroing below point-source thresholds distort the scaling between $\mathcal{L}_{\mathrm{ext}}$ and $\mathcal{L}_{\mathrm{det}}$ and prevent their direct use as selection observables, while low-flux/low-$\mathcal{L}_{\mathrm{ext}}$ discrepancies with eFEDS simulations motivated empirical completeness modeling.[^chiu-2023] In eRASS1, cross-matching against **DES Year 3** (`entities/des-y3`, candidate) `redMaPPer` clusters in a $\sim 180~\mathrm{deg}^2$ high-exposure ($\approx 500~\mathrm{s}$) region shows that 7 of 12 optically rich ($\lambda_{\rm RM} > 50$) clusters absent from the `eSASS` extended-source catalog are instead detected in the eRASS1 point-source catalog within $30^{\prime\prime}$, illustrating the interplay between exposure depth and extended- versus point-source classification.[^giles-2026]

## Related
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray telescope and surveys whose $0.2\text{--}2.3\,\mathrm{keV}$ observations are reduced and cataloged by `eSASS`[^chiu-2022][^ghirardini-2024][^kluge-2024]
- **eROSITA Final Equatorial Depth Survey (eFEDS)** (`entities/efeds`, candidate) — $\approx 140~\mathrm{deg}^2$ performance-verification survey processed with `eSASS` (`eSASSusers_201009`, `eSASS/NRTA`)[^chiu-2022][^chiu-2023]
- **eROMaPPer** (`entities/erompper`, candidate) — Optical red-sequence cluster finder run on `eSASS` eRASS1 extended X-ray candidates for confirmation, richnesses, and photometric redshifts[^kluge-2024][^ghirardini-2024][^giles-2026]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — Optical cluster finder used both for eRASS1 optical confirmation in DES Y3 weak-lensing calibration and for census completeness tests against `eSASS` catalogs[^grandis-2024][^giles-2026]
- **Multi-Component Matched Filter (MCMF)** (`entities/mcmf`, candidate) — Optical confirmation algorithm applied to `eSASS` eFEDS candidates to suppress contamination from $\approx 20\%$ to $\approx 6\%$[^chiu-2023]
- **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) — Joint X-ray count-rate, optical confirmation, and weak-lensing calibration of `eSASS`-selected clusters (see also [Multiwavelength Calibration Calibrates eROSITA](../relationships/multiwavelength-calibration-calibrates-erosita.md))[^chiu-2022][^grandis-2024][^giles-2026]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Selection modeling contrasting X-ray detection thresholds ($\mathcal{L}_{\mathrm{det}}$, $\mathcal{L}_{\mathrm{ext}}$, $\mathrm{EXT}$) with optical richness cuts[^chiu-2023][^ghirardini-2024][^giles-2026]

## Source History
- [chiu-2022](../sources/chiu-2022.md) — Used `eSASS` (`eSASS/NRTA`) for $0.2\text{--}2.3~\mathrm{keV}$ cluster detection and count-rate observables in the 542-candidate eFEDS catalog calibrated with HSC S19A weak lensing.[^chiu-2022]
- [chiu-2023](../sources/chiu-2023.md) — Used `eSASS` (`eSASSusers_201009`) thresholds ($\mathcal{L}_{\mathrm{det}} > 5$, $\mathcal{L}_{\mathrm{ext}} > 6$, $\mathrm{EXT} > 0$) to define the 455-cluster eFEDS cosmology sample and documented the $\mathrm{EXT}_{\mathrm{up}} = 60\ \mathrm{arcsec}$ cap and low-$\mathcal{L}_{\mathrm{ext}}$ simulation discrepancies.[^chiu-2023]
- [kluge-2024](../sources/kluge-2024.md) — Used `eSASS` to produce the parent catalog of 14,818 cleaned extended X-ray sources (`SPLIT_CLEANED`) in the $13{,}116~\mathrm{deg}^2$ eRASS1–Legacy Surveys overlap for optical identification with `eROMaPPer`.[^kluge-2024]
- [ghirardini-2024](../sources/ghirardini-2024.md) — Used `eSASS` within the eRASS1 cosmology pipeline selecting 5,259 clusters at extent likelihood $> 6$ across $12{,}791~\mathrm{deg}^2$.[^ghirardini-2024]
- [grandis-2024](../sources/grandis-2024.md) — Used `eSASS` X-ray reduction and selection cuts ($\mathtt{EXT\_LIKE} > 6$, $\mathtt{DET\_LIKE} > 12$) for DES Y3 weak-lensing mass calibration of 2,201 eRASS1 clusters.[^grandis-2024]
- [giles-2026](../sources/giles-2026.md) — Used `eSASS`-processed eRASS1 extended and point-source catalogs to cross-match 57 high-richness DES Y3 `redMaPPer` clusters in a $\sim 180~\mathrm{deg}^2$ high-exposure region.[^giles-2026]

[^chiu-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey. Chiu, I.-Non. 2022.
[^chiu-2023]: Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey. Chiu, I.-Non. 2023.
[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. Ghirardini, V. 2024.
[^giles-2026]: A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region. Giles, P. A. 2026.
[^grandis-2024]: The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters. Grandis, S. 2024.
[^kluge-2024]: The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere. Kluge, M. 2024.
