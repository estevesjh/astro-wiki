---
type: Entity
title: "2dF Galaxy Redshift Survey"
description: "A wide-field multi-object spectroscopic galaxy redshift survey (2dFGRS) used for galaxy evolution, luminosity density, halo occupation, and BAO cosmological measurements."
tags: ["survey", "large-scale-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "berlind-2002"
    resource: "../sources/berlind-2002.md"
    title: "The Halo Occupation Distribution: Toward an Empirical Determination of the Relation between Galaxies and Mass"
    author: "human:berlind-andreas-a"
    last_modified: 2002-01-01T00:00:00Z
  - id: "blanton-2003"
    resource: "../sources/blanton-2003.md"
    title: "The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1"
    author: "human:blanton-michael-r"
    last_modified: 2003-01-01T00:00:00Z
  - id: "gill-2005"
    resource: "../sources/gill-2005.md"
    title: "The evolution of substructure - III. The outskirts of clusters"
    author: "human:gill-stuart-p-d"
    last_modified: 2005-01-01T00:00:00Z
  - id: "lewis-2002a"
    resource: "../sources/lewis-2002a.md"
    title: "The 2dF Galaxy Redshift Survey: the environmental dependence of galaxy star formation rates near clusters"
    author: "human:lewis-ian"
    last_modified: 2002-01-01T00:00:00Z
  - id: "mantz-2010a"
    resource: "../sources/mantz-2010a.md"
    title: "The observed growth of massive galaxy clusters - I. Statistical methods and cosmological constraints"
    author: "human:mantz-a"
    last_modified: 2010-01-01T00:00:00Z
---

# 2dF Galaxy Redshift Survey

## Overview
The **2dF Galaxy Redshift Survey** (2dFGRS) is a multi-object spectroscopic galaxy redshift survey used across studies of galaxy evolution, the galaxy luminosity function, large-scale structure clustering, and cosmological distance measurements[^lewis-2002a][^blanton-2003][^mantz-2010a]. In cluster environments, 2dFGRS spectroscopy enabled large statistical measurements of H$\alpha$ emission-line equivalent widths ($W_{\rm H\alpha}$) in the vicinity of galaxy clusters, demonstrating that environmental suppression of star formation operates well outside rich cluster cores into group-scale haloes[^lewis-2002a].

On larger cosmological scales, 2dFGRS provides optical luminosity density benchmarks for comparison with the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md)[^blanton-2003], serves as an observational target for empirical [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) and cluster-outskirt kinematic studies[^berlind-2002][^gill-2005], and contributes [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) constraints in joint cosmological analyses[^mantz-2010a].

## Key Facts
- **Subtype:** survey
- **Domain:** Extragalactic spectroscopy, galaxy evolution, and large-scale structure[^lewis-2002a][^blanton-2003][^mantz-2010a]
- **Key Specifications:** Multi-object spectroscopic survey whose spectra are not flux-calibrated, requiring H$\alpha$ equivalent widths to be normalized to a fiducial luminosity $L^\ast$ ($\mu^\ast$) for star formation rate analyses; restricting cluster-outskirt samples to $0.05 < z < 0.1$ and observations taken after August 1999 minimizes aperture bias, atmospheric dispersion compensator issues, and night-sky OH emission residuals[^lewis-2002a][^gill-2005].

## Relevance
Within the compiled literature in this wiki, 2dFGRS anchors key observational and methodological baselines across three areas:
- **Environmental galaxy quenching:** Analysis of 11,006 galaxies ($M_b < -19$, $0.05 < z < 0.1$) within $\sim 20\,\mathrm{Mpc}$ of 17 clusters showed that the normalized star formation rate $\mu^\ast$ converges to the global field distribution only beyond $\sim 3\,R_v$, with a density-dependent suppression persisting beyond $2\,R_v$ down to $\sim 1\,\mathrm{galaxy\,Mpc^{-2}}$ and independent of cluster velocity dispersion—pointing to hot-gas "halo stripping" in group-scale haloes ($M \gtrsim 10^{13}\,M_\odot$) rather than core-only mechanisms[^lewis-2002a].
- **Luminosity density and HOD/kinematic benchmarks:** 2dFGRS optical luminosity densities agree well with $z = 0.1$ [SDSS](../entities/sdss.md) measurements once luminosity evolution and bandpass/zeropoint conversions are applied[^blanton-2003], and 2dFGRS is identified alongside [SDSS](../entities/sdss.md) as a spectroscopic dataset suited for empirical [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) recovery[^berlind-2002] and stacked detection of low-velocity backsplash galaxies in cluster outskirts ($[R_{\rm vir}, 2.5 R_{\rm vir}]$)[^gill-2005].
- **BAO cosmological combinations:** Combined with [SDSS](../entities/sdss.md) BAO, X-ray cluster luminosity function (XLF) and gas mass fraction ($f_{\rm gas}$) data, [WMAP](../entities/wmap.md) 5-year CMB anisotropies, and Union Type Ia supernovae, 2dFGRS BAO measurements help yield flat $\Lambda$CDM constraints of $\Omega_{\rm m} = 0.257 \pm 0.015$ and $\sigma_8 = 0.80 \pm 0.02$ as well as precision constraints on evolving dark energy consistent with $w = -1$[^mantz-2010a].

## Related
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — compared with 2dFGRS for $z = 0.1$ optical luminosity densities, jointly used for [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) constraints, and paired as a target survey for empirical HOD inference[^blanton-2003][^mantz-2010a][^berlind-2002].
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — standard-ruler measurements from 2dFGRS and [SDSS](../entities/sdss.md) combined with cluster XLF, CMB, and supernova data[^mantz-2010a].
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — framework proposed for empirical calibration from galaxy redshift surveys including 2dFGRS and [SDSS](../entities/sdss.md)[^berlind-2002].
- **Environmental and Satellite Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — traced in 2dFGRS cluster environments out to $\sim 3\,R_v$ via H$\alpha$-derived star formation rates[^lewis-2002a].
- **Ram-Pressure Stripping** (`concepts/ram-pressure-stripping`, candidate) — ruled out by 2dFGRS data as the sole driver of the star formation–density relation because suppression extends beyond $2\,R_v$[^lewis-2002a].
- **Galaxy Stellar Mass and Luminosity Function** (`concepts/stellar-mass-function`, candidate) — 2dFGRS optical luminosity density estimates cross-checked against [SDSS](../entities/sdss.md) Petrosian and Sérsic measurements[^blanton-2003].

## Source History
- [mantz-2010a](../sources/mantz-2010a.md) — incorporates 2dFGRS and [SDSS](../entities/sdss.md) [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) into joint XLF, $f_{\rm gas}$, [WMAP](../entities/wmap.md)5, and SNIa cosmological constraints[^mantz-2010a].
- [gill-2005](../sources/gill-2005.md) — identifies 2dFGRS as a stacked multi-object spectroscopic survey capable of detecting the low line-of-sight velocity excess of backsplash galaxies in cluster outskirts[^gill-2005].
- [blanton-2003](../sources/blanton-2003.md) — compares $z = 0.1$ [SDSS](../entities/sdss.md) optical luminosity densities against 2dFGRS measurements after evolution and bandpass conversions[^blanton-2003].
- [berlind-2002](../sources/berlind-2002.md) — proposes empirically determining the [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) from galaxy redshift surveys such as 2dFGRS and [SDSS](../entities/sdss.md)[^berlind-2002].
- [lewis-2002a](../sources/lewis-2002a.md) — measures H$\alpha$-derived star formation rates for 11,006 2dFGRS galaxies near 17 clusters, establishing that star formation suppression extends beyond $2\,R_v$ to group-scale projected densities[^lewis-2002a].

[^berlind-2002]: The Halo Occupation Distribution: Toward an Empirical Determination of the Relation between Galaxies and Mass. human:berlind-andreas-a. 2002.
[^blanton-2003]: The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1. human:blanton-michael-r. 2003.
[^gill-2005]: The evolution of substructure - III. The outskirts of clusters. human:gill-stuart-p-d. 2005.
[^lewis-2002a]: The 2dF Galaxy Redshift Survey: the environmental dependence of galaxy star formation rates near clusters. human:lewis-ian. 2002.
[^mantz-2010a]: The observed growth of massive galaxy clusters - I. Statistical methods and cosmological constraints. human:mantz-a. 2010.
