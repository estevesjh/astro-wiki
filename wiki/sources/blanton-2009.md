---
type: Source
title: "Physical Properties and Environments of Nearby Galaxies"
description: "Review of the global photometric, spectroscopic, structural, and environmental properties of nearby Milky Way-mass galaxies using wide-field surveys and targeted observations."
tags: ["galaxy-evolution", "nearby-galaxies", "scaling-relations"]
aliases: ["2009ARA&A..47..159B", "0908.3017"]
bibcode: "2009ARA&A..47..159B"
arxiv: "0908.3017"
doi: "10.1146/annurev-astro-082708-101734"
year: 2009
first_author: "Blanton, Michael R."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ARA&A..47..159B"
sources:
  - id: "raw"
    resource: "../../raw/2009ARA&A..47..159B"
    title: "Physical Properties and Environments of Nearby Galaxies"
    author: "human:blanton"
    last_modified: "2009-01-01T00:00:00Z"
---

# Blanton (2009): Physical Properties and Environments of Nearby Galaxies

## Summary
This review synthesizes the global demographic, structural, spectroscopic, and environmental properties of nearby galaxies comparable in mass to the Milky Way, combining wide-field surveys such as [SDSS](../entities/sdss.md), [GALEX](../entities/galex.md), [2MASS](../entities/2mass.md), [2dFGRS](../entities/2df.md), **6dFGRS** (`entities/6dfgrs`, candidate), **HIPASS** (`entities/hipass`, candidate), and **ALFALFA** (`entities/alfalfa`, candidate) with targeted programs including **SAURON** (`entities/sauron`, candidate), [Spitzer](../entities/spitzer.md) SINGS, **THINGS** (`entities/things`, candidate), and [HST](../entities/hst.md) imaging.[^raw] Assuming a $\Lambda$CDM cosmology ($\Omega_m=0.3$, $\Omega_\Lambda=0.7$, $H_0=100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$) and AB magnitudes, the authors anchor their global census on 77,153 galaxies at $z<0.05$ from SDSS Data Release 6 (DR6).[^raw]

Across optical colors, $D_n(4000)$ spectral breaks, Sérsic concentrations, and luminosity and stellar mass functions, nearby galaxies divide into a star-forming blue sequence dominated by spiral galaxies and a predominantly passive red sequence containing a mixture of ellipticals, lenticulars (S0s), early-type spirals, and dust-reddened disks.[^raw] While large-scale environment strongly modulates the relative fraction of early- and late-type galaxies, it exerts only secondary effects on internal scaling relations such as the **Fundamental Plane** (`concepts/fundamental-plane`, candidate), the **Tully-Fisher Relation** (`concepts/tully-fisher-relation`, candidate), and the luminosity–Sérsic index relation—with central galaxies in groups and clusters and close pairs ($< 50\text{ kpc}$) representing key exceptions.[^raw]

## Key Claims & Measurements
- **SDSS DR6 local census:** The primary global analysis uses 77,153 galaxies at $z < 0.05$ from SDSS DR6 with 3~arcsec diameter fiber spectra.[^raw]
- **Red sequence morphological mix:** Among red-sequence galaxies without star-formation emission lines ($\Delta(g-r) \sim 0.03$, $M_r - 5\log_{10} h < -17$) cross-matched to [NED](../entities/ned.md) / **RC3** (`entities/rc3`, candidate), only $\sim 40\%$ are classified as ellipticals (Es) and $25\%$--$50\%$ are lenticulars (S0s, with a minimum near $M_r - 5\log_{10} h \sim -20$), while at $M_r - 5\log_{10} h \sim -20$ at least one-third of red-sequence galaxies are Sa or later.[^raw]
- **Physical sizes:** Luminous galaxies reach half-light radii $r_{50} > 10\,h^{-1}\text{ kpc}$, whereas low-luminosity galaxies typically have $r_{50} < 1\,h^{-1}\text{ kpc}$, with total optical extents typically $2\text{--}4 \times r_{50}$.[^raw]
- **Stellar mass IMF offset:** Color-based mass-to-light ratios using a "diet" Salpeter IMF yield stellar masses $\sim 0.05\text{ dex}$ higher than Kroupa or Chabrier IMFs.[^raw]
- **$D_n(4000)$ bimodality:** Star-forming galaxies exhibit $D_n(4000) \sim 1.1\text{--}1.4$ and passive galaxies exhibit $D_n(4000) \sim 1.8\text{--}2.1$, with a critical transition stellar mass of $1.5 \times 10^{10}\,h^{-2}\,\mathcal{M}_\odot$ separating the two populations.[^raw]
- **Gas-phase metallicity saturation:** For star-forming galaxies isolated via the BPT diagram, $12 + \log_{10}(\mathrm{O/H})$ increases with stellar mass and saturates around $9.2\text{ dex}$ ($\sim 0.5\text{ dex}$ above the revised solar oxygen abundance).[^raw]
- **Double-Schechter $r$-band luminosity function:** A single Schechter function is inadequate; a double-Schechter fit yields a faint-end power-law slope $\alpha_2$ between $-1.35$ and $-1.52$ depending on corrections for low surface brightness galaxies.[^raw]
- **Environmental offsets:** Galaxies in dense regions are at least $0.02\text{ dex}$ more metal-rich than field galaxies, and very close neighbors ($< 50\text{ kpc}$) substantially perturb each other, whereas global scaling relations vary only weakly with environment except for central galaxies in groups and clusters.[^raw]
- **Post-starburst (K+A / E+A) selection:** Post-starburst galaxies ceased star formation within the past $\sim 1\text{ Gyr}$; selecting them with [O~{\sc ii}]~$\lambda 3727$ alone can exclude half or more of the sample due to weak AGN, making H$\alpha$-based selection preferable.[^raw]

## Key Equations & Formalism
- **Sérsic surface brightness profile:**
  $$I(r) \propto \exp\left[-\left(\frac{r}{r_0}\right)^{1/n}\right]$$
  where $r_0$ is a scale radius related to the half-light radius $r_{50}$ and $n$ is the Sérsic concentration index ($n=0.5$ Gaussian, $n=1$ exponential, $n=4$ de Vaucouleurs), generalized to elliptical isophotes via axis ratio $b/a < 1$.[^raw]
- **Double-Schechter luminosity function:**
  $$\Phi(L) dL = \frac{dL}{L_\ast} \exp(-L/L_{\ast}) \left[ \phi_{\ast,1} \left( \frac{L}{L_{\ast}} \right)^{\alpha_1} + \phi_{\ast,2} \left( \frac{L}{L_{\ast}} \right)^{\alpha_2} \right]$$
  where $L_\ast$ is the characteristic cutoff luminosity, $\phi_{\ast,1}, \phi_{\ast,2}$ are normalizations, and $\alpha_1, \alpha_2$ are the power-law slopes capturing the steepening at the faint end.[^raw]
- **$1/V_{\mathrm{max}}$ number density estimator:**
  $$n_{\mathrm{bin}} = \sum_i \frac{1}{V_{\mathrm{max},i}}$$
  where $V_{\mathrm{max},i}$ is the maximum volume over which galaxy $i$ could be observed given flux limits and survey completeness weights.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_r$ | Optical $r$-band absolute magnitude | AB mag (with $H_0 = 100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$) |
| $g - r$ | Optical broad-band color | AB mag |
| $n$ | Sérsic profile concentration index | dimensionless |
| $r_{50}$ | Physical half-light (effective) radius in $r$-band | $h^{-1}\text{ kpc}$ |
| $r_0$ | Sérsic profile scale radius | length |
| $b/a$ | Isophotal axis ratio | dimensionless |
| $D_n(4000)$ | Narrow 4000-\AA\ spectral break index | dimensionless |
| $12+\log_{10}(\mathrm{O/H})$ | Gas-phase oxygen abundance | dex |
| $V_{\mathrm{max},i}$ | Maximum observable survey volume for galaxy $i$ | volume |
| $\Phi(L)$ | Galaxy luminosity function | number density per unit luminosity |
| $L_\ast$ | Characteristic Schechter cutoff luminosity | luminosity |
| $\alpha_1, \alpha_2$ | Double-Schechter faint-end power-law slopes | dimensionless |
| $A/K$ | A-star to old-galaxy spectral template ratio | dimensionless |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — DR6 low-redshift ($z < 0.05$) imaging and 3~arcsec fiber spectroscopy for 77,153 galaxies.[^raw]
- [GALEX](../entities/galex.md) — Release 3 (GR3) near-UV imaging matched to SDSS for UV luminosity functions and star-formation tracing.[^raw]
- [2MASS](../entities/2mass.md) — Near-infrared ($K$-band) imaging and 2MASS Redshift Survey comparison for stellar mass functions.[^raw]
- [2dFGRS](../entities/2df.md) and **6dFGRS** (`entities/6dfgrs`, candidate) — Wide-field optical redshift surveys mapping large-scale structure.[^raw]
- **HIPASS** (`entities/hipass`, candidate) and **ALFALFA** (`entities/alfalfa`, candidate) — 21-cm blind H~{\sc i} surveys for atomic gas mass functions.[^raw]
- **SAURON** (`entities/sauron`, candidate), [Spitzer](../entities/spitzer.md) (SINGS), **THINGS** (`entities/things`, candidate), and [HST](../entities/hst.md) — Targeted IFU, mid-infrared, H~{\sc i}, and high-resolution imaging programs.[^raw]
- [NED](../entities/ned.md) and **RC3** (`entities/rc3`, candidate) — Classical visual morphological classifications for red-sequence galaxies.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Primary optical imaging and spectroscopic survey ($z < 0.05$ DR6 sample).
- [GALEX](../entities/galex.md) — Ultraviolet wide-field survey (GR3).
- [2MASS](../entities/2mass.md) — Near-infrared all-sky survey and redshift survey.
- [2dFGRS](../entities/2df.md) — Wide-field optical galaxy redshift survey.
- [HST](../entities/hst.md) — High-resolution space-based optical imaging (e.g., post-starburst studies).
- [Spitzer](../entities/spitzer.md) — Infrared Nearby Galaxy Survey (SINGS).
- **HIPASS** (`entities/hipass`, candidate) — H~{\sc i} Parkes All Sky Survey.
- **ALFALFA** (`entities/alfalfa`, candidate) — Arecibo blind H~{\sc i} survey.
- **6dFGRS** (`entities/6dfgrs`, candidate) — Six-degree Field Galaxy Redshift Survey.
- **SAURON** (`entities/sauron`, candidate) — Integral-field spectroscopic survey of nearby early-type galaxies.
- **THINGS** (`entities/things`, candidate) — The H~{\sc i} Nearby Galaxy Survey.
- **RC3** (`entities/rc3`, candidate) — Third Reference Catalog of Bright Galaxies.
- [NED](../entities/ned.md) — NASA/IPAC Extragalactic Database.

## Concepts Covered
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Environmental dependence of early- vs. late-type galaxy fractions and secondary effects on scaling relations.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Double-Schechter stellar mass function split by galaxy color/concentration and IMF sensitivity.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Transition across the red/blue bimodality, $D_n(4000)$ separation, and post-starburst (K+A) pathways.
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Central cD galaxies in groups and clusters as exceptions to environmental invariance of scaling relations.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a candidate mechanism for low-luminosity K+A galaxies in dense intracluster media.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Comparison of the $\Lambda$CDM halo mass function with observed luminosity and mass functions via mass-dependent mass-to-light ratios.
- **Luminosity Function** (`concepts/luminosity-function`, candidate) — Optical $r$-band, near-UV, and H~{\sc i} luminosity/mass functions via $1/V_{\mathrm{max}}$.
- **Color-Magnitude Bimodality** (`concepts/color-magnitude-bimodality`, candidate) — Separation into red and blue sequences in $g-r$ and $D_n(4000)$.
- **Fundamental Plane** (`concepts/fundamental-plane`, candidate) — Dynamical scaling relation of early-type galaxies and its weak environmental dependence.
- **Tully-Fisher Relation** (`concepts/tully-fisher-relation`, candidate) — Dynamical scaling relation of disk galaxies and deviations at low masses.
- **Sérsic Profile** (`concepts/sersic-profile`, candidate) — Quantitative structural parameterization via $n$ and $r_{50}$.
- **Post-Starburst Galaxies** (`concepts/post-starburst-galaxies`, candidate) — K+A / E+A spectral selection using H$\alpha$ vs. [O~{\sc ii}] and $A/K$ template fitting.

## Limitations & Caveats
- Dwarf galaxies, central black holes, and active galactic nuclei (AGN) are largely omitted or deemphasized due to the review's focus on global properties of Milky Way-mass galaxies.[^raw]
- SDSS 3~arcsec fiber spectra sample only the central regions of nearby galaxies, introducing non-ignorable aperture effects.[^raw]
- Broad-band color-based stellar mass estimates break down for galaxies with strong recent starbursts or extreme dust attenuation and carry systematic uncertainty from the assumed stellar IMF.[^raw]
- Crude color and Sérsic-$n$ cuts misclassify many Sa and virtually all S0 galaxies as "early-type," while visual RC3 classifications likely overestimate E/S0 fractions on the red sequence because spirals are more frequently misclassified as E/S0s than vice versa.[^raw]
- Using [O~{\sc ii}]~$\lambda 3727$ alone to select post-starburst galaxies excludes half or more of the K+A population due to weak AGN emission.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Blanton, Michael R. (2009). "Physical Properties and Environments of Nearby Galaxies." 2009ARA&A..47..159B.
