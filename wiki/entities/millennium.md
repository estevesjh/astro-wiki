---
type: Entity
title: "Millennium / Millennium-XXL Simulations"
description: "Family of cosmological N-body and hydrodynamical simulation suites—comprising the Millennium Run, Millennium-II, Millennium-XXL (MXXL), and MillenniumTNG—used extensively for semi-analytic galaxy formation, cluster mock catalogs, and large-scale structure modeling."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:11Z }
sources:
  - id: "angulo-2012"
    resource: "../sources/angulo-2012.md"
    title: "Scaling relations for galaxy clusters in the Millennium-XXL simulation"
    author: "human:angulo-r-e"
    last_modified: 2012-01-01T00:00:00Z
  - id: "baldry-2006"
    resource: "../sources/baldry-2006.md"
    title: "Galaxy bimodality versus stellar mass and environment"
    author: "human:baldry-i-k"
    last_modified: 2006-01-01T00:00:00Z
  - id: "bower-2006"
    resource: "../sources/bower-2006.md"
    title: "Breaking the hierarchy of galaxy formation"
    author: "human:bower-r-g"
    last_modified: 2006-01-01T00:00:00Z
  - id: "cohn-2007"
    resource: "../sources/cohn-2007.md"
    title: "Red Sequence Cluster Finding in the Millennium Simulation"
    author: "human:j-d-cohn"
    last_modified: 2007-01-01T00:00:00Z
  - id: "duffy-2008"
    resource: "../sources/duffy-2008.md"
    title: "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology"
    author: "human:duffy-alan-r"
    last_modified: 2008-01-01T00:00:00Z
  - id: "haines-2015"
    resource: "../sources/haines-2015.md"
    title: "LoCuSS: The Slow Quenching of Star Formation in Cluster Galaxies and the Need for Pre-processing"
    author: "human:haines-c-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "hernandez-aguayo-2023"
    resource: "../sources/hernandez-aguayo-2023.md"
    title: "The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics"
    author: "human:hernandez-aguayo-cesar"
    last_modified: 2023-01-01T00:00:00Z
  - id: "hirschmann-2014"
    resource: "../sources/hirschmann-2014.md"
    title: "The influence of the environmental history on quenching star formation in a Λ cold dark matter universe"
    author: "human:hirschmann-michaela"
    last_modified: 2014-01-01T00:00:00Z
  - id: "moster-2013"
    resource: "../sources/moster-2013.md"
    title: "Galactic star formation and accretion histories from matching galaxies to dark matter haloes"
    author: "human:moster-benjamin-p"
    last_modified: 2013-01-01T00:00:00Z
  - id: "sommer-2022"
    resource: "../sources/sommer-2022.md"
    title: "Weak lensing mass modeling bias and the impact of miscentring"
    author: "human:sommer-martin-w"
    last_modified: 2022-01-01T00:00:00Z
  - id: "weinmann-2006b"
    resource: "../sources/weinmann-2006b.md"
    title: "Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation"
    author: "human:weinmann-simone-m"
    last_modified: 2006-01-01T00:00:00Z
  - id: "wheeler-2014"
    resource: "../sources/wheeler-2014.md"
    title: "The surprising inefficiency of dwarf satellite quenching"
    author: "human:wheeler-coral"
    last_modified: 2014-01-01T00:00:00Z
  - id: "zhang-2016"
    resource: "../sources/zhang-2016.md"
    title: "Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2"
    author: "human:zhang-y"
    last_modified: 2016-01-01T00:00:00Z
---

# Millennium / Millennium-XXL Simulations

## Overview
The Millennium simulation family encompasses a lineage of large-volume cosmological simulations anchored by the original Millennium Simulation (also referred to as the Millennium Run), which evolves dark matter within $500\,h^{-1}\,\mathrm{Mpc}$ coeval boxes under a [WMAP](../entities/wmap.md) year 1 (WMAP1) $\Lambda\mathrm{CDM}$ cosmology ($\sigma_8 = 0.9$)[^cohn-2007][^duffy-2008][^weinmann-2006b]. Its dark matter halo merger trees serve as the backbone for semi-analytic galaxy formation models (SAMs) such as `GALFORM` (Bower et al. 2006), Croton et al. (2006), De Lucia & Blaizot (2007), and Guo et al. (2011), as well as abundance-matching studies paired with the higher-resolution Millennium-II simulation[^baldry-2006][^bower-2006][^hirschmann-2014][^moster-2013][^zhang-2016].

To extend these capabilities to full-sky cluster surveys and Stage-IV large-scale structure predictions, the family was expanded to the Millennium-XXL (MXXL) $N$-body simulation ($3\,h^{-1}\,\mathrm{Gpc}$ box)[^angulo-2012] and, more recently, the MillenniumTNG (MTNG) project, which pairs the hydrodynamical galaxy formation model of [IllustrisTNG](../entities/illustristng.md) with the $(500\,h^{-1}\,\mathrm{Mpc})^3$ volume of the original Millennium Simulation alongside large-volume massive-neutrino $N$-body runs[^hernandez-aguayo-2023].

## Key Facts
- **Subtype:** simulation
- **Domain:** cosmology, galaxy formation, and galaxy cluster astrophysics[^angulo-2012][^bower-2006][^hernandez-aguayo-2023]
- **Key Specifications:**
  - **Millennium Simulation (Millennium Run):** Coeval $500\,h^{-1}\,\mathrm{Mpc}$ $N$-body box[^cohn-2007] run in a WMAP1 cosmology ($\sigma_8 = 0.9$)[^duffy-2008]; rescaled in multi-epoch abundance matching studies to a WMAP7 $\Lambda\mathrm{CDM}$ cosmology ($\Omega_{\rm m} = 0.272$, $\Omega_{\Lambda} = 0.728$, $\Omega_{\rm b} = 0.046$, $h = 0.704$, $n = 0.967$, $\sigma_8 = 0.810$, with $\Omega_{\rm b} = 0.0455$ in the simulation rescaling)[^moster-2013].
  - **Millennium-II:** Higher-resolution companion $N$-body simulation used jointly with Millennium for multi-epoch abundance matching over $0 < z < 4.5$[^moster-2013] and for mock observations of dwarf satellite galaxies ($M_\star \simeq 10^{8.5-9.5}\,M_\odot$)[^wheeler-2014].
  - **Millennium-XXL (MXXL):** $6720^3 = 303{,}464{,}448{,}000$ dark matter particles in a $4.11\,\mathrm{Gpc}$ ($3\,h^{-1}\,\mathrm{Gpc}$) cubic box, providing a volume equivalent to the full sky up to $z = 0.72$ (or an octant up to $z = 1.4$) with particle mass $m_p = 8.456 \times 10^9\,M_\odot$ and force softening $\epsilon = 13.7\,\mathrm{kpc}$, resolving halos hosting galaxies down to $\sim 1.5 \times 10^{10}\,M_\odot$ and sampling massive clusters with $> 100{,}000$ particles[^angulo-2012] in a flat $\Lambda\mathrm{CDM}$ cosmology ($h = 0.73$, $\Omega_m = 0.25$, $\Omega_\Lambda = 0.75$)[^sommer-2022].
  - **MillenniumTNG (MTNG):** Flagship hydrodynamical run `MTNG740` evolves $2 \times 4320^3$ dark matter particles and gas cells in a $(500\,h^{-1}\,\mathrm{Mpc})^3 \simeq (740\,\mathrm{Mpc})^3$ volume ($14.5\times$ larger than TNG300, at mass resolution intermediate between TNG300/TNG300-2 and TNG100-2/TNG100-3), accompanied by a five-level fixed-and-paired DM-only series (`MTNG740-DM` through `MTNG740-DM-5`), $(125\,h^{-1}\,\mathrm{Mpc})^3$ (`MTNG185`) boxes, and massive-neutrino $N$-body runs culminating in `MTNG3000-DM-0.1ν` with $10240^3$ CDM particles and $2560^3$ neutrino particles in a $(3000\,\mathrm{Mpc})^3$ volume[^hernandez-aguayo-2023].

## Relevance
Across cluster cosmology and galaxy evolution studies, the Millennium simulation suite serves as a primary theoretical laboratory for building mock catalogs, testing cluster-finding systematics, and calibrating galaxy–halo connections:
- **Cluster Selection, Scaling Relations, and Weak-Lensing Mass Calibration:** Semi-analytic mock catalogs from Millennium revealed how red-sequence blending increases from $\sim 10\%$ at $z = 0.4$ to $22\%$ at $z = 1$ and produces a bimodal log-normal halo mass selection function[^cohn-2007]. MXXL sky maps demonstrated that correlated scatter among optical richness ($N_{\rm opt}$), X-ray luminosity ($L_{\rm X}$), Sunyaev-Zel'dovich flux ($Y_{\rm SZ}$), and weak-lensing mass ($M_{\rm lens}$) arises from shared sensitivities to cluster structure, orientation, environment, and line-of-sight [Projection Effects](../concepts/projection-effects.md), addressing apparent tensions between optically selected ([maxBCG](../entities/maxbcg.md)) and X-ray-selected ([MCXC](../entities/mcxc.md)) clusters[^angulo-2012]. MXXL halo cut-outs at $z = 0.25$ also underpin Bayesian models of weak-lensing mass bias and [Miscentering](../concepts/miscentering.md) for one-parameter **NFW Profile** (`concepts/nfw-profile`, candidate) fits[^sommer-2022].
- **Cosmological Parameter Sensitivity:** Comparisons against newer [WMAP](../entities/wmap.md) year 5 simulations show that the higher $\sigma_8 = 0.9$ normalization of WMAP1 used in the Millennium Simulation leads to earlier halo formation and higher $z=0$ halo concentrations than WMAP5 ($\sigma_8 = 0.796$)[^duffy-2008].
- **Galaxy Formation, Quenching, and Central Assembly:** Merger trees from Millennium and Millennium-II have been used to validate AGN feedback prescriptions (`GALFORM`) against the bright end of local luminosity functions and colour bimodality[^bower-2006], test central versus satellite **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) and environmental trends against [SDSS](../entities/sdss.md) group catalogs[^baldry-2006][^hirschmann-2014][^weinmann-2006b][^wheeler-2014], constrain satellite quenching timescales ($t_Q = 1.73 \pm 0.25\,\mathrm{Gyr}$) from cluster galaxy orbits[^haines-2015], model stellar-to-halo mass growth via multi-epoch abundance matching[^moster-2013], and quantify **Brightest Cluster Galaxies (BCGs)** (`concepts/brightest-cluster-galaxy`, candidate) mass growth relative to late-time **Intracluster Light (ICL)** (`concepts/intracluster-light`, candidate) stripping[^zhang-2016].
- **Stage-IV Large-Scale Structure:** MillenniumTNG bridges galaxy formation physics and cosmological volume to deliver sub-percent converged predictions for non-linear matter clustering and halo statistics for Stage-IV galaxy surveys[^hernandez-aguayo-2023].

## Related
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical galaxy formation model integrated with the Millennium volume in the MillenniumTNG project[^hernandez-aguayo-2023].
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational benchmark for Millennium-based SAMs and mock group/dwarf catalogs[^baldry-2006][^hirschmann-2014][^weinmann-2006b][^wheeler-2014].
- [Planck](../entities/planck.md) — Investigated optical–X-ray cluster scaling tensions modeled using MXXL mock sky maps[^angulo-2012].
- [maxBCG](../entities/maxbcg.md) and [MCXC](../entities/mcxc.md) — Optically and X-ray-selected cluster catalogs whose SZ/X-ray tension was modeled with MXXL mocks[^angulo-2012].
- [WMAP](../entities/wmap.md) — WMAP1 ($\sigma_8 = 0.9$) defines the original Millennium cosmology, whereas WMAP5 and WMAP7 provide lower-$\sigma_8$ benchmarks and rescalings[^duffy-2008][^moster-2013].
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Correlated scatter across richness, X-ray, SZ, and lensing observables studied in MXXL[^angulo-2012].
- [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Projection Effects](../concepts/projection-effects.md) — Modeled using Millennium red-sequence cluster mocks and MXXL multiwavelength mocks[^angulo-2012][^cohn-2007].
- [Miscentering](../concepts/miscentering.md) — Studied via SZE and X-ray offsets from most-bound particles in MXXL cluster cut-outs[^sommer-2022].
- **NFW Profile** (`concepts/nfw-profile`, candidate) — Weak-lensing mass modeling bias of one-parameter NFW fits calibrated on MXXL halos[^sommer-2022].
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) and **Galaxy Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) — Tested extensively via Millennium/Millennium-II SAMs and abundance matching[^baldry-2006][^bower-2006][^haines-2015][^hirschmann-2014][^moster-2013][^weinmann-2006b][^wheeler-2014].
- **Brightest Cluster Galaxies (BCGs)** (`concepts/brightest-cluster-galaxy`, candidate) and **Intracluster Light (ICL)** (`concepts/intracluster-light`, candidate) — Observed BCG growth compared against De Lucia & Blaizot (2007) Millennium SAM predictions[^zhang-2016].

## Source History
- [hernandez-aguayo-2023](../sources/hernandez-aguayo-2023.md) — Introduces the MillenniumTNG (MTNG) simulation suite (`MTNG740`, `MTNG185`, and `MTNG3000-DM-0.1ν`), combining [IllustrisTNG](../entities/illustristng.md) physics with the Millennium cosmological volume[^hernandez-aguayo-2023].
- [sommer-2022](../sources/sommer-2022.md) — Uses MXXL dark matter-only halo cut-outs at $z = 0.25$ to quantify weak-lensing mass modeling bias and miscentering effects[^sommer-2022].
- [zhang-2016](../sources/zhang-2016.md) — Compares X-ray-selected DES-XCS BCG stellar mass growth ($0 < z < 1.2$) against De Lucia & Blaizot (2007) SAM predictions built on the Millennium Simulation[^zhang-2016].
- [haines-2015](../sources/haines-2015.md) — Compares LoCuSS cluster galaxy spatial and kinematic distributions against orbits around the 75 most massive clusters in the Millennium Simulation[^haines-2015].
- [hirschmann-2014](../sources/hirschmann-2014.md) — Tests the Guo et al. (2011) SAM on Millennium merger trees against [SDSS](../entities/sdss.md) DR8 central and satellite quenched fractions[^hirschmann-2014].
- [wheeler-2014](../sources/wheeler-2014.md) — Constructs mock observations from Millennium-II to interpret dwarf satellite quenching in [SDSS](../entities/sdss.md) DR8[^wheeler-2014].
- [moster-2013](../sources/moster-2013.md) — Applies multi-epoch abundance matching simultaneously to Millennium and Millennium-II across $0 < z < 4.5$ after rescaling to WMAP7 cosmology[^moster-2013].
- [angulo-2012](../sources/angulo-2012.md) — Introduces the Millennium-XXL (MXXL) simulation and constructs multiwavelength cluster sky mocks to study correlated scatter and selection tensions[^angulo-2012].
- [duffy-2008](../sources/duffy-2008.md) — Compares WMAP5 halo concentration–mass relations against the higher-$\sigma_8$ WMAP1 Millennium Simulation[^duffy-2008].
- [cohn-2007](../sources/cohn-2007.md) — Evaluates red-sequence optical cluster-finder purity, completeness, blending, and mass selection in Millennium semi-analytic mocks[^cohn-2007].
- [baldry-2006](../sources/baldry-2006.md) — Compares the [SDSS](../entities/sdss.md) DR4 red-sequence fraction relation $f_r(\Sigma, \mathcal{M})$ against Croton et al. (2006) and Bower et al. (2006) Millennium SAMs[^baldry-2006].
- [bower-2006](../sources/bower-2006.md) — Implements the revised `GALFORM` SAM with self-regulating AGN feedback on Millennium merger trees[^bower-2006].
- [weinmann-2006b](../sources/weinmann-2006b.md) — Applies a halo-based group finder to a Millennium-based Croton et al. (2006) mock redshift survey to test central and satellite blue fractions against [SDSS](../entities/sdss.md) DR2[^weinmann-2006b].

[^angulo-2012]: Scaling relations for galaxy clusters in the Millennium-XXL simulation. human:angulo-r-e. 2012.
[^baldry-2006]: Galaxy bimodality versus stellar mass and environment. human:baldry-i-k. 2006.
[^bower-2006]: Breaking the hierarchy of galaxy formation. human:bower-r-g. 2006.
[^cohn-2007]: Red Sequence Cluster Finding in the Millennium Simulation. human:j-d-cohn. 2007.
[^duffy-2008]: Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology. human:duffy-alan-r. 2008.
[^haines-2015]: LoCuSS: The Slow Quenching of Star Formation in Cluster Galaxies and the Need for Pre-processing. human:haines-c-p. 2015.
[^hernandez-aguayo-2023]: The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics. human:hernandez-aguayo-cesar. 2023.
[^hirschmann-2014]: The influence of the environmental history on quenching star formation in a Λ cold dark matter universe. human:hirschmann-michaela. 2014.
[^moster-2013]: Galactic star formation and accretion histories from matching galaxies to dark matter haloes. human:moster-benjamin-p. 2013.
[^sommer-2022]: Weak lensing mass modeling bias and the impact of miscentring. human:sommer-martin-w. 2022.
[^weinmann-2006b]: Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation. human:weinmann-simone-m. 2006.
[^wheeler-2014]: The surprising inefficiency of dwarf satellite quenching. human:wheeler-coral. 2014.
[^zhang-2016]: Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2. human:zhang-y. 2016.
