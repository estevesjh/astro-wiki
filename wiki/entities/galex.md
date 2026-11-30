---
type: Entity
title: "GALEX"
description: "Ultraviolet space telescope providing NUV and FUV photometry used to trace unobscured star formation and UV-optical quenching timescales in field and cluster galaxies."
tags: ["telescope", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:28Z }
sources:
  - id: "haines-2015"
    resource: "../sources/haines-2015.md"
    title: "LoCuSS: The Slow Quenching of Star Formation in Cluster Galaxies and the Need for Pre-processing"
    author: "human:haines-c-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "jaffe-2015"
    resource: "../sources/jaffe-2015.md"
    title: "BUDHIES II: a phase-space view of H I gas stripping and star formation quenching in cluster galaxies"
    author: "human:jaffe-yara-l"
    last_modified: 2015-01-01T00:00:00Z
  - id: "schawinski-2014"
    resource: "../sources/schawinski-2014.md"
    title: "The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies"
    author: "human:schawinski-kevin"
    last_modified: 2014-01-01T00:00:00Z
---

# GALEX

## Overview
GALEX provides near-ultraviolet (NUV) and far-ultraviolet (FUV) photometry used across galaxy-evolution and cluster-infall studies to trace unobscured star formation and dust-corrected UV-optical colour evolution.[^haines-2015][^jaffe-2015][^schawinski-2014] Across the compiled literature, GALEX observations are combined with optical imaging and spectroscopy from [SDSS](../entities/sdss.md), mid-infrared imaging from [Spitzer](../entities/spitzer.md), radio HI measurements, and citizen-science morphologies to measure star-formation quenching timescales in both low-redshift field galaxies and intermediate-redshift galaxy clusters.[^haines-2015][^jaffe-2015][^schawinski-2014]

## Key Facts
- **Subtype:** telescope
- **Domain:** galaxy evolution, cluster galaxies, and star-formation quenching[^haines-2015][^jaffe-2015][^schawinski-2014]
- **Key Specifications:** Supplies NUV photometry in LoCuSS ($0.15 \le z \le 0.30$) and [SDSS](../entities/sdss.md)-matched low-redshift samples ($0.02 < z < 0.05$), as well as both NUV and FUV photometry for Abell 963 ($z = 0.2039$) in BUDHIES.[^haines-2015][^jaffe-2015][^schawinski-2014]

## Relevance
GALEX UV photometry is a key diagnostic for separating slow and rapid quenching pathways because UV-optical colours respond sensitively to recent star formation.[^jaffe-2015][^schawinski-2014] At $0.02 < z < 0.05$, dust-corrected GALEX UV-optical colours combined with [SDSS](../entities/sdss.md) DR7 and **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) morphologies act as stellar population clocks for $\frac{d}{dt}\,\mathrm{sSFR}$, revealing slow quenching ($\tau_{\mathrm{quench}} > 1~\mathrm{Gyr}$) in late-type disks and rapid quenching ($\tau_{\mathrm{quench}} < 250~\mathrm{Myr}$) in early-type galaxies.[^schawinski-2014] In clusters, combining GALEX NUV with [Spitzer](../entities/spitzer.md)/MIPS $24\,\mu\mathrm{m}$ imaging captures both unobscured and obscured star formation out to $2\text{--}3\,r_{200}$ in 30 LoCuSS clusters, establishing slow quenching ($t_Q = 1.73 \pm 0.25\,\mathrm{Gyr}$) and group pre-processing.[^haines-2015] Similarly, pairing GALEX $NUV-r$ colours with WSRT HI detections and optical $B-R$ colours in Abell 963 traces the several-hundred-Myr decay of star formation after first-infall HI stripping.[^jaffe-2015]

## Related
- [SDSS](../entities/sdss.md) — paired with GALEX UV photometry in low-redshift quenching and cluster phase-space analyses[^jaffe-2015][^schawinski-2014]
- [Spitzer](../entities/spitzer.md) — mid-infrared $24\,\mu\mathrm{m}$ complement to GALEX NUV for tracing obscured and unobscured cluster star formation[^haines-2015][^jaffe-2015]
- **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) — provides visual morphologies combined with GALEX and [SDSS](../entities/sdss.md) photometry to separate quenching pathways[^schawinski-2014]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — physical cessation of star formation calibrated via GALEX UV-optical colours and NUV star-formation tracers[^haines-2015][^jaffe-2015][^schawinski-2014]
- **Ram-Pressure Stripping** (`concepts/ram-pressure-stripping`, candidate) — HI removal mechanism whose post-stripping star-formation decay is tracked with GALEX $NUV-r$ colours[^jaffe-2015]

## Source History
- [haines-2015](../sources/haines-2015.md) — used GALEX NUV photometry with [Spitzer](../entities/spitzer.md) $24\,\mu\mathrm{m}$ and ACReS spectroscopy across 30 LoCuSS clusters ($0.15 \le z \le 0.30$) to constrain $t_Q = 1.73 \pm 0.25\,\mathrm{Gyr}$ and pre-processing[^haines-2015]
- [jaffe-2015](../sources/jaffe-2015.md) — combined GALEX NUV/FUV photometry ($NUV-r$ colours) with WSRT HI and optical/IR data in Abell 963 ($z = 0.2039$) to trace post-stripping star-formation decay[^jaffe-2015]
- [schawinski-2014](../sources/schawinski-2014.md) — combined GALEX UV photometry with [SDSS](../entities/sdss.md) DR7 and **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) morphologies at $0.02 < z < 0.05$ to distinguish slow late-type and rapid early-type quenching[^schawinski-2014]

[^haines-2015]: LoCuSS: The Slow Quenching of Star Formation in Cluster Galaxies and the Need for Pre-processing. human:haines-c-p. 2015.
[^jaffe-2015]: BUDHIES II: a phase-space view of H I gas stripping and star formation quenching in cluster galaxies. human:jaffe-yara-l. 2015.
[^schawinski-2014]: The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies. human:schawinski-kevin. 2014.
