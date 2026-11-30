---
type: Entity
title: "ASCA"
description: "Pre-Chandra and pre-XMM-Newton X-ray observatory providing 0.5–10 keV CCD spectroscopy, intracluster gas temperatures, entropy profiles, and wide-area hard X-ray AGN surveys."
tags: ["telescope", "x-ray-astronomy"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:24:48Z }
sources:
  - id: "aird-2010"
    resource: "../sources/aird-2010.md"
    title: "The evolution of the hard X-ray luminosity function of AGN"
    author: "human:aird-j"
    last_modified: 2010-01-01T00:00:00Z
  - id: "arnaud-2005"
    resource: "../sources/arnaud-2005.md"
    title: "The structural and scaling properties of nearby galaxy clusters.  II. The M-T relation"
    author: "human:arnaud-m"
    last_modified: 2005-01-01T00:00:00Z
  - id: "bildfell-2008"
    resource: "../sources/bildfell-2008.md"
    title: "Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters"
    author: "human:bildfell-chris"
    last_modified: 2008-01-01T00:00:00Z
  - id: "bonamente-2006"
    resource: "../sources/bonamente-2006.md"
    title: "Determination of the Cosmic Distance Scale from Sunyaev-Zel'dovich Effect and Chandra X-Ray Measurements of High-Redshift Galaxy Clusters"
    author: "human:bonamente-massimiliano"
    last_modified: 2006-01-01T00:00:00Z
  - id: "borgani-2001"
    resource: "../sources/borgani-2001.md"
    title: "Measuring $Ω_m$ with the ROSAT Deep Cluster Survey"
    author: "human:s-borgani"
    last_modified: 2001-01-01T00:00:00Z
  - id: "bryan-1998"
    resource: "../sources/bryan-1998.md"
    title: "Statistical Properties of X-Ray Clusters: Analytic and Numerical Comparisons"
    author: "human:bryan-greg-l"
    last_modified: 1998-01-01T00:00:00Z
  - id: "fabbiano-2006"
    resource: "../sources/fabbiano-2006.md"
    title: "Populations of X-Ray Sources in Galaxies"
    author: "human:fabbiano-g"
    last_modified: 2006-01-01T00:00:00Z
  - id: "mccarthy-2011"
    resource: "../sources/mccarthy-2011.md"
    title: "Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters"
    author: "human:mccarthy-i-g"
    last_modified: 2011-01-01T00:00:00Z
  - id: "nagai-2007"
    resource: "../sources/nagai-2007.md"
    title: "Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium"
    author: "human:nagai-daisuke"
    last_modified: 2007-01-01T00:00:00Z
  - id: "peterson-2001"
    resource: "../sources/peterson-2001.md"
    title: "X-ray imaging-spectroscopy of Abell 1835"
    author: "human:peterson-j-r"
    last_modified: 2001-01-01T00:00:00Z
  - id: "reiprich-2002"
    resource: "../sources/reiprich-2002.md"
    title: "The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters"
    author: "human:reiprich-thomas-h"
    last_modified: 2002-01-01T00:00:00Z
---

# ASCA

## Overview
ASCA is an X-ray satellite observatory that served as a primary source of $0.5\text{--}10\ \mathrm{keV}$ CCD spectroscopy prior to the [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md).[^fabbiano-2006] Across extragalactic and cluster studies, ASCA observations supplied foundational measurements of intracluster gas temperatures, metallicities, continuum spectra, and wide-area hard X-ray AGN samples.[^bryan-1998][^peterson-2001][^reiprich-2002][^aird-2010]

While ASCA could rarely resolve individual compact X-ray sources in galaxies outside the Local Group compared to later sub-arcsecond imaging from [Chandra X-ray Observatory](../entities/chandra.md), its CCD spectroscopic capabilities anchored early constraints on galaxy cluster scaling relations, cooling-flow spectra, and the bright end of the 2–10 keV AGN luminosity function.[^peterson-2001][^arnaud-2005][^fabbiano-2006][^aird-2010]

## Key Facts
- **Subtype:** telescope
- **Domain:** x-ray-astronomy[^fabbiano-2006]
- **Key Specifications:** $0.5\text{--}10\ \mathrm{keV}$ CCD X-ray spectroscopy[^fabbiano-2006]; used for cluster continuum constraints up to $\sim 8.5\ \mathrm{keV}$[^peterson-2001], cluster metallicity measurements ($Z/Z_\odot = 0.3$)[^bryan-1998], and the wide-area ALSS and AMSS hard X-ray AGN surveys with 97–98% spectroscopic completeness.[^aird-2010]

## Relevance
ASCA plays a recurring baseline role across cluster astrophysics and X-ray survey literature compiled in this wiki:
- **Cluster temperature and mass-scaling baselines:** ASCA provided published intracluster gas temperatures for $87\%$ of the 63-cluster flux-limited **HIFLUGCS** (`entities/hiflugcs`, candidate) sample derived from [RASS](../entities/rass.md),[^reiprich-2002] moderate-redshift cluster temperatures including MS1137 and MS1054,[^bryan-1998][^borgani-2001] and earlier $M$–$T$ normalizations that fell $\sim 40\%$ below adiabatic simulations before [XMM-Newton](../entities/xmm-newton.md) and [Chandra X-ray Observatory](../entities/chandra.md) refinements.[^arnaud-2005]
- **Archival cluster catalogs and thermodynamics:** The ASCA cluster catalog of Horner (2001) served as the parent selection catalog for the 50-cluster **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) spanning the full scatter in X-ray and [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) scaling relations.[^bildfell-2008] Together with [ROSAT](../entities/rosat.md), ASCA contributed to a 64-cluster archival entropy sample[^nagai-2007] and follow-up group entropy measurements,[^mccarthy-2011] as well as earlier $8.5\ \mathrm{keV}$ continuum and cooling-flow absorption modeling in Abell 1835.[^peterson-2001]
- **Hard X-ray AGN luminosity function:** Combining the wide-area ALSS and AMSS ASCA surveys with deep [Chandra X-ray Observatory](../entities/chandra.md) fields (**CDF-S** (`entities/cdf-s`, candidate), **CDF-N** (`entities/cdf-n`, candidate), and **AEGIS-X** (`entities/aegis-x`, candidate)) constrained the bright end of the 2–10 keV AGN X-ray luminosity function.[^aird-2010]
- **Pre-Chandra X-ray context:** Alongside the **Einstein Observatory** (`entities/einstein-observatory`, candidate), [ROSAT](../entities/rosat.md), and **BeppoSAX** (`entities/bepposax`, candidate), ASCA represents the pre-[Chandra X-ray Observatory](../entities/chandra.md)/[XMM-Newton](../entities/xmm-newton.md) X-ray benchmark for external-galaxy spectroscopy and cluster X-ray/SZE distance studies.[^bonamente-2006][^fabbiano-2006]

## Related
- [ROSAT](../entities/rosat.md) — Complementary earlier soft X-ray observatory combined with ASCA for cluster archival entropy samples and HIFLUGCS mass-function inputs[^reiprich-2002][^nagai-2007]
- [Chandra X-ray Observatory](../entities/chandra.md) — Successor sub-arcsecond X-ray observatory that resolved compact galaxy populations beyond ASCA and paired with ASCA surveys for the 2–10 keV AGN XLF[^fabbiano-2006][^aird-2010]
- [XMM-Newton](../entities/xmm-newton.md) — Successor high-throughput X-ray observatory refining ASCA cooling-flow and $M$–$T$ scaling results[^peterson-2001][^arnaud-2005]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — 63-cluster flux-limited sample relying on ASCA for $87\%$ of its cluster gas temperatures[^reiprich-2002]
- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — 50-cluster sample drawn from the ASCA catalog of Horner (2001)[^bildfell-2008]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Field utilizing ASCA cluster temperatures, metallicities, and catalogs for mass-function and scaling-relation studies[^bryan-1998][^borgani-2001][^reiprich-2002]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cluster abundance probe calibrated in HIFLUGCS using ASCA temperature measurements[^reiprich-2002]

## Source History
- [mccarthy-2011](../sources/mccarthy-2011.md) — Cited ASCA for follow-up galaxy group entropy measurements.
- [aird-2010](../sources/aird-2010.md) — Used ASCA ALSS and AMSS bright, wide-area hard X-ray surveys (97–98% spectroscopic completeness) to constrain the bright end of the 2–10 keV AGN X-ray luminosity function.
- [bildfell-2008](../sources/bildfell-2008.md) — Drew the 50-cluster CCCP sample from the ASCA catalog of Horner (2001).
- [nagai-2007](../sources/nagai-2007.md) — Used joint archival ROSAT and ASCA entropy measurements for 64 clusters in entropy scaling comparisons.
- [bonamente-2006](../sources/bonamente-2006.md) — Cited ASCA for prior X-ray spectroscopy in cluster SZE/X-ray distance comparisons.
- [fabbiano-2006](../sources/fabbiano-2006.md) — Reviewed ASCA as a pre-Chandra mission providing $0.5\text{--}10\ \mathrm{keV}$ CCD spectral constraints on galaxies.
- [arnaud-2005](../sources/arnaud-2005.md) — Referenced earlier ASCA $M$–$T$ normalizations falling $\sim 40\%$ below adiabatic simulations.
- [reiprich-2002](../sources/reiprich-2002.md) — Used published ASCA intracluster gas temperatures for $87\%$ of the 63-cluster HIFLUGCS sample.
- [borgani-2001](../sources/borgani-2001.md) — Cited ASCA temperature measurements for high-redshift clusters MS1137 and MS1054.
- [peterson-2001](../sources/peterson-2001.md) — Referenced ASCA constraints on the $8.5\ \mathrm{keV}$ continuum and earlier cooling-flow absorption models in Abell 1835.
- [bryan-1998](../sources/bryan-1998.md) — Referenced ASCA cluster metallicity ($Z/Z_\odot = 0.3$) and moderate-redshift temperature samples.

[^aird-2010]: The evolution of the hard X-ray luminosity function of AGN. human:aird-j. 2010.
[^arnaud-2005]: The structural and scaling properties of nearby galaxy clusters.  II. The M-T relation. human:arnaud-m. 2005.
[^bildfell-2008]: Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters. human:bildfell-chris. 2008.
[^bonamente-2006]: Determination of the Cosmic Distance Scale from Sunyaev-Zel'dovich Effect and Chandra X-Ray Measurements of High-Redshift Galaxy Clusters. human:bonamente-massimiliano. 2006.
[^borgani-2001]: Measuring $Ω_m$ with the ROSAT Deep Cluster Survey. human:s-borgani. 2001.
[^bryan-1998]: Statistical Properties of X-Ray Clusters: Analytic and Numerical Comparisons. human:bryan-greg-l. 1998.
[^fabbiano-2006]: Populations of X-Ray Sources in Galaxies. human:fabbiano-g. 2006.
[^mccarthy-2011]: Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters. human:mccarthy-i-g. 2011.
[^nagai-2007]: Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium. human:nagai-daisuke. 2007.
[^peterson-2001]: X-ray imaging-spectroscopy of Abell 1835. human:peterson-j-r. 2001.
[^reiprich-2002]: The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters. human:reiprich-thomas-h. 2002.
