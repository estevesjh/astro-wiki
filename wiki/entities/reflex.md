---
type: Entity
title: "ROSAT-ESO Flux Limited X-ray (REFLEX) Survey"
description: "Statistically complete, X-ray flux-limited southern-sky catalogue of 447 galaxy clusters constructed from the ROSAT All-Sky Survey with ESO spectroscopic follow-up."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:46Z }
sources:
  - id: "bohringer-2000"
    resource: "../sources/bohringer-2000.md"
    title: "The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources"
    author: "human:bohringer-h"
    last_modified: 2000-01-01T00:00:00Z
  - id: "bohringer-2004"
    resource: "../sources/bohringer-2004.md"
    title: "The ROSAT-ESO Flux Limited X-ray (REFLEX) Galaxy cluster survey. V. The cluster catalogue"
    author: "human:bohringer-h"
    last_modified: 2004-01-01T00:00:00Z
  - id: "eckmiller-2011"
    resource: "../sources/eckmiller-2011.md"
    title: "Testing the Low-Mass End of X-Ray Scaling Relations with a Sample of Chandra Galaxy Groups"
    author: "human:h-j-eckmiller"
    last_modified: 2011-01-01T00:00:00Z
  - id: "koester-2007b"
    resource: "../sources/koester-2007b.md"
    title: "A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey"
    author: "human:koester-b-p"
    last_modified: 2007-01-01T00:00:00Z
  - id: "mantz-2010b"
    resource: "../sources/mantz-2010b.md"
    title: "The observed growth of massive galaxy clusters - II. X-ray scaling relations"
    author: "human:mantz-a"
    last_modified: 2010-01-01T00:00:00Z
  - id: "pratt-2009"
    resource: "../sources/pratt-2009.md"
    title: "Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS)"
    author: "human:pratt-g-w"
    last_modified: 2009-01-01T00:00:00Z
  - id: "sarkar-2025"
    resource: "../sources/sarkar-2025.md"
    title: "Constraints on Nonthermal Pressure at Galaxy Cluster Outskirts from a Joint SPT and XMM-Newton Analysis"
    author: "human:sarkar-arnab"
    last_modified: 2025-01-01T00:00:00Z
---

# ROSAT-ESO Flux Limited X-ray (REFLEX) Survey

## Overview
The ROSAT-ESO Flux Limited X-ray (REFLEX) survey is a statistically complete, X-ray flux-limited galaxy cluster catalogue in the southern celestial hemisphere constructed from the second processing of the [ROSAT](../entities/rosat.md) All-Sky Survey ([RASS](../entities/rass.md) II).[^bohringer-2004] Starting from 54,076 RASS II X-ray sources, cluster candidates were reanalyzed using **Growth Curve Analysis (GCA)** (`concepts/growth-curve-analysis`, candidate) to measure accurate extended-source fluxes, cross-correlated with galaxy density enhancements in the COSMOS optical database, and spectroscopically confirmed through an ESO key programme at La Silla.[^bohringer-2004]

The resulting catalogue comprises 447 galaxy clusters above a nominal flux limit of $3 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$ ($0.1\text{--}2.4\ \mathrm{keV}$) across $4.24\ \mathrm{sr}$ ($13\,924\ \mathrm{deg}^2$), achieving $>90\%$ completeness relative to the GCA flux-limited RASS sample.[^bohringer-2004] Alongside cluster parameters tabulated for both a fiducial $\Lambda$CDM cosmology ($H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$) and an Einstein–de Sitter comparison, REFLEX provides count-rate-to-flux conversion factors, $K$-correction tables, band-conversion factors, and a full three-dimensional survey selection function.[^bohringer-2004]

## Key Facts
- **Subtype:** survey[^bohringer-2004]
- **Domain:** cluster-cosmology[^bohringer-2004]
- **Sample Size & Flux Limit:** 447 galaxy clusters above $F_n \ge 3 \times 10^{-12}\ \mathrm{erg\,s^{-1}\,cm^{-2}}$ in the $0.1\text{--}2.4\ \mathrm{keV}$ band.[^bohringer-2004]
- **Sky Coverage:** $13\,924\ \mathrm{deg}^2$ ($4.24\ \mathrm{sr}$) in the southern sky ($\delta \le +2.5^\circ$, $|b_{II}| > 20^\circ$, excluding the Magellanic Clouds).[^bohringer-2004]
- **Completeness & Contamination:** Exceeds $90\%$ detection and identification completeness relative to the GCA flux-limited RASS sample, with a conservative upper limit of $9\%$ on clusters having dominant X-ray emission from AGN.[^bohringer-2004]
- **X-Ray Data Quality:** Median of $79$ detected source photons per cluster, yielding typical flux measurement accuracy of $10\text{--}20\%$.[^bohringer-2004]

## Relevance
At the time of publication, REFLEX was the largest statistically complete X-ray cluster sample for large-scale structure and cosmological studies, and it has served extensively as a parent catalogue and external benchmark across optical, X-ray, and Sunyaev-Zel'dovich (SZ) analyses.[^bohringer-2004][^bohringer-2000][^mantz-2010b] In the northern sky, comparing cluster number counts against REFLEX quantified the flux-dependent completeness of the **NORAS** (`entities/noras`, candidate) RASS I extended-source sample ($\sim 50\%$ at $F_x(0.1\text{--}2.4\ \mathrm{keV}) = 3 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$).[^bohringer-2000] Combined with **NORAS** (`entities/noras`, candidate), REFLEX was also used to validate the [SDSS](../entities/sdss.md) [maxBCG](../entities/maxbcg.md) optical cluster catalogue's completeness, purity, projection contamination, richness-mass scaling, and automated brightest cluster galaxy recovery ($\simeq 80\%$ in bright X-ray clusters).[^koester-2007b]

REFLEX has repeatedly anchored X-ray and multiwavelength scaling-relation and intracluster-medium studies. It supplied the 33-cluster parent sample for **REXCESS** (`entities/rexcess`, candidate) (31 local $z < 0.2$ clusters analyzed with [XMM-Newton](../entities/xmm-newton.md) to study bolometric luminosity scaling relations without morphological bias),[^pratt-2009] contributed (with BCS and Bright MACS) to the 238-cluster RASS cosmology and scaling-relation sample ($0 < z < 0.5$, $L_{0.1\text{--}2.4\ \mathrm{keV}} > 2.5 \times 10^{44}\,h_{70}^{-2}\,\mathrm{erg\,s^{-1}}$) with [Chandra](../entities/chandra.md) and [ROSAT](../entities/rosat.md) follow-up,[^mantz-2010b] and helped define a statistically complete 112-object parent sample of local galaxy groups ($z > 0.01$, $L_{\text{x}} < 2.55 \times 10^{43}\,h_{70}^{-2}\,\mathrm{erg\,s^{-1}}$) for [Chandra](../entities/chandra.md) low-mass scaling tests.[^eckmiller-2011] More recently, 8 massive REFLEX clusters ($0.164 \le z \le 0.346$, $T_X = 7.0\text{--}11.1\ \mathrm{keV}$) were analyzed jointly using [SPT-SZ](../entities/spt-sz.md), [Planck](../entities/planck.md), and [XMM-Newton](../entities/xmm-newton.md) observations to constrain hydrostatic masses ($M_{\rm HSE} = 0.75\text{--}1.68 \times 10^{15}\ M_\odot$ within $R_{500}$) and radial non-thermal pressure fractions out to $R_{200}$.[^sarkar-2025]

## Related
- [ROSAT](../entities/rosat.md) — space observatory whose all-sky survey provided the X-ray photon data for REFLEX.[^bohringer-2004]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — parent all-sky X-ray survey (specifically RASS II) from which REFLEX clusters were selected.[^bohringer-2004]
- **NORAS** (`entities/noras`, candidate) — northern-hemisphere RASS counterpart whose completeness was calibrated against REFLEX number counts and which was paired with REFLEX in optical and group cross-studies.[^bohringer-2000][^koester-2007b][^eckmiller-2011]
- **REXCESS** (`entities/rexcess`, candidate) — representative [XMM-Newton](../entities/xmm-newton.md) cluster structure subsample drawn directly from REFLEX.[^pratt-2009]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — bright X-ray cluster sample combined with REFLEX and **NORAS** (`entities/noras`, candidate) to select a complete local galaxy group parent sample.[^eckmiller-2011]
- [maxBCG](../entities/maxbcg.md) — [SDSS](../entities/sdss.md) optical cluster catalogue validated against combined **NORAS** (`entities/noras`, candidate) and REFLEX X-ray clusters.[^koester-2007b]
- [Chandra](../entities/chandra.md) — X-ray observatory providing pointed follow-up for REFLEX clusters and groups in scaling-relation and cosmology studies.[^mantz-2010b][^eckmiller-2011]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used to follow up REFLEX-selected clusters in **REXCESS** (`entities/rexcess`, candidate) and joint SZ+X-ray profile analyses.[^pratt-2009][^sarkar-2025]
- [SPT-SZ](../entities/spt-sz.md) and [Planck](../entities/planck.md) — millimeter/SZ experiments combined with [XMM-Newton](../entities/xmm-newton.md) to measure outskirts profiles and non-thermal pressure in 8 massive REFLEX clusters.[^sarkar-2025]
- **Growth Curve Analysis (GCA)** (`concepts/growth-curve-analysis`, candidate) — extended-source X-ray flux extraction method applied to RASS II sources to build REFLEX.[^bohringer-2004]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — primary scientific application of REFLEX's flux-limited cluster counts and 3D selection function.[^bohringer-2004][^mantz-2010b]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — ICM non-thermal pressure and hydrostatic mass calibration studied in massive REFLEX clusters.[^sarkar-2025]

## Source History
- [bohringer-2004](../sources/bohringer-2004.md) — published the 447-cluster REFLEX catalogue, completeness and AGN-contamination bounds, X-ray conversion tables, and three-dimensional selection function.[^bohringer-2004]
- [bohringer-2000](../sources/bohringer-2000.md) — used southern REFLEX number counts as the reference to estimate the completeness of the northern **NORAS** (`entities/noras`, candidate) RASS I extended-source sample.[^bohringer-2000]
- [koester-2007b](../sources/koester-2007b.md) — cross-matched the [SDSS](../entities/sdss.md) [maxBCG](../entities/maxbcg.md) catalogue against combined **NORAS** (`entities/noras`, candidate) and REFLEX clusters to assess purity, completeness, and BCG identification.[^koester-2007b]
- [pratt-2009](../sources/pratt-2009.md) — analyzed 31 local [XMM-Newton](../entities/xmm-newton.md) clusters from **REXCESS** (`entities/rexcess`, candidate), drawn from REFLEX, to measure bolometric X-ray luminosity scaling relations.[^pratt-2009]
- [mantz-2010b](../sources/mantz-2010b.md) — included REFLEX in a 238-cluster RASS flux-selected sample with [Chandra](../entities/chandra.md) and [ROSAT](../entities/rosat.md) follow-up to jointly constrain cosmology and X-ray scaling relations.[^mantz-2010b]
- [eckmiller-2011](../sources/eckmiller-2011.md) — combined REFLEX with **HIFLUGCS** (`entities/hiflugcs`, candidate) and **NORAS** (`entities/noras`, candidate) to build a complete 112-group parent sample for [Chandra](../entities/chandra.md) low-mass scaling tests.[^eckmiller-2011]
- [sarkar-2025](../sources/sarkar-2025.md) — performed a joint [SPT-SZ](../entities/spt-sz.md)+[Planck](../entities/planck.md) and [XMM-Newton](../entities/xmm-newton.md) thermodynamic and non-thermal pressure analysis of 8 massive REFLEX clusters out to $R_{200}$.[^sarkar-2025]

[^bohringer-2000]: The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources. human:bohringer-h. 2000.
[^bohringer-2004]: The ROSAT-ESO Flux Limited X-ray (REFLEX) Galaxy cluster survey. V. The cluster catalogue. human:bohringer-h. 2004.
[^eckmiller-2011]: Testing the Low-Mass End of X-Ray Scaling Relations with a Sample of Chandra Galaxy Groups. human:h-j-eckmiller. 2011.
[^koester-2007b]: A MaxBCG Catalog of 13,823 Galaxy Clusters from the Sloan Digital Sky Survey. human:koester-b-p. 2007.
[^mantz-2010b]: The observed growth of massive galaxy clusters - II. X-ray scaling relations. human:mantz-a. 2010.
[^pratt-2009]: Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS). human:pratt-g-w. 2009.
[^sarkar-2025]: Constraints on Nonthermal Pressure at Galaxy Cluster Outskirts from a Joint SPT and XMM-Newton Analysis. human:sarkar-arnab. 2025.
