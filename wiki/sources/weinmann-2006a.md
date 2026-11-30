---
type: Source
title: "Properties of galaxy groups in the Sloan Digital Sky Survey - I. The dependence of colour, star formation and morphology on halo mass"
description: "Investigates how galaxy colour, specific star formation rate, and morphology depend on halo mass, luminosity, halo-centric radius, and central galaxy type using an SDSS DR2 halo-based group catalogue."
tags: ["galaxy-evolution", "galaxy-groups", "galaxy-quenching", "sdss"]
aliases: ["2006MNRAS.366....2W", "astro-ph/0509147"]
bibcode: "2006MNRAS.366....2W"
arxiv: "astro-ph/0509147"
doi: "10.48550/arXiv.astro-ph/0509147"
year: 2006
first_author: "Weinmann, Simone M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.366....2W"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.366....2W"
    title: "Properties of galaxy groups in the Sloan Digital Sky Survey - I. The dependence of colour, star formation and morphology on halo mass"
    author: "human:weinmann"
    last_modified: "2006-01-01T00:00:00Z"
---

# Weinmann (2006): Properties of galaxy groups in the Sloan Digital Sky Survey - I. The dependence of colour, star formation and morphology on halo mass

## Summary
Weinmann et al. (2006) construct a large galaxy group catalogue from the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 2 (NYU-VAGC) using a halo-based group finder to study how galaxy colour, specific star formation rate (SSFR), and concentration depend on dark matter halo mass, luminosity, and halo-centric radius.[^raw] Halo masses are estimated from total group luminosity rather than velocity dispersion, and single-member groups are retained to extend the dynamic range down to $M \gtrsim 3 \times 10^{11}\,h^{-1}\,M_\odot$.[^raw] Galaxies are classified into early types (`red` and `passive`), late types (`blue` and `active`), and intermediate types (`red` and `active`) using magnitude-dependent bimodality scales in $^{0.1}(g-r)$ colour and SSFR.[^raw]

The authors find that at fixed luminosity, the early-type (late-type) fraction increases (decreases) smoothly with halo mass across the entire range probed ($10^{12}\,h^{-1}\,M_\odot \leq M \leq 10^{15}\,h^{-1}\,M_\odot$) with no characteristic break or feature.[^raw] They argue that previous claims of a characteristic density threshold on group scales are artefacts of projected $n$th-nearest-neighbour estimators ($\Sigma_n$) transitioning between local intra-halo density ($R < R_{\rm vir}$) and global large-scale density ($R > R_{\rm vir}$).[^raw] At fixed halo mass, the luminosity dependence of type fractions is weak over $0.25 \lesssim L/L^* \lesssim 2.5$, indicating that halo mass is a more fundamental driver of galaxy type than luminosity.[^raw]

Finally, the paper reports two key structural results for satellite populations: (1) a self-similar radial gradient in type fractions across haloes of all masses down to $10^{12}\,h^{-1}\,M_\odot$ once central galaxies are excluded, and (2) `galactic conformity`, whereby satellite galaxies have a significantly higher early-type fraction in haloes with an early-type central galaxy than in haloes of the same mass with a late-type central galaxy.[^raw] Meanwhile, intermediate-type galaxies make up a constant $\sim 20$ percent of the population independent of luminosity, halo mass, halo-centric radius, or central/satellite status.[^raw]

## Key Claims & Measurements
- **Sample & group catalogue size:** From 184,425 SDSS DR2 Main Galaxy Sample galaxies ($r < 18$, $0.01 \leq z \leq 0.20$, redshift completeness $c > 0.7$, $\sim 1950\,{\rm deg}^2$), 179,197 ($\sim 97$ percent) are matched to stellar masses and SFRs; the final group catalogue contains $\sim 92,000$ galaxies in $\sim 53,000$ groups with halo masses $M \gtrsim 3 \times 10^{11}\,h^{-1}\,M_\odot$.[^raw]
- **Galaxy type classification:** Almost all galaxies are either `red` and `passive` (early types) or `blue` and `active` (late types); $\sim 20$ percent are `red` and `active` (intermediate types), and only $\sim 1$ percent are `blue` and `passive`.[^raw] The early- and late-type branches overlap near $^{0.1}(g-r) \sim 0.9$ and $\log({\rm SSFR}/{\rm yr}^{-1}) \sim -10.2$.[^raw]
- **Smooth halo mass dependence:** At fixed luminosity, the early-type fraction increases smoothly and the late-type fraction decreases smoothly over $10^{12}\,h^{-1}\,M_\odot \leq M \leq 10^{15}\,h^{-1}\,M_\odot$, with no break or feature at group scales.[^raw]
- **Weak luminosity dependence at fixed halo mass:** Over $0.25 \lesssim L/L^* \lesssim 2.5$, the luminosity dependence of galaxy type fractions at fixed halo mass is insignificant across all halo masses probed.[^raw]
- **Self-similar radial dependence:** Excluding central galaxies, the early-type (late-type) fraction decreases (increases) with increasing halo-centric radius in haloes of all masses down to $10^{12}\,h^{-1}\,M_\odot$, whereas earlier studies found no radial trend below $M \lesssim 10^{13.5}\,h^{-1}\,M_\odot$.[^raw]
- **Galactic conformity:** At fixed halo mass and for satellites of all luminosities, the early-type fraction of satellites is significantly higher in haloes hosting an early-type central galaxy than in haloes hosting a late-type central galaxy.[^raw]
- **Constant intermediate-type fraction:** Intermediate-type galaxies comprise $\sim 20$ percent of galaxies independent of luminosity, halo mass, halo-centric radius, and central versus satellite status.[^raw]
- **Invariance of median properties within types:** At fixed luminosity, the median physical properties of early, late, and intermediate types individually do not depend on halo mass; the halo-mass dependence of global median properties arises from changing type fractions.[^raw]

## Key Equations & Formalism
- **Specific star formation rate (SSFR):**
  $${\rm SSFR} = \frac{{\rm SFR}}{M_*}$$
  where ${\rm SFR}$ is the current star formation rate (in $M_\odot\,{\rm yr}^{-1}$) and $M_*$ is the dust-corrected stellar mass (in $M_\odot$).[^raw]
- **Cosmological Hubble parameter scaling:**
  $$h \equiv \frac{H_0}{100\,{\rm km\,s^{-1}\,Mpc^{-1}}}$$
  adopted within a flat $\Lambda$CDM cosmology with $\Omega_m = 0.3$ and $\Omega_\Lambda = 0.7$.[^raw]
- **Physical regime split by halo virial radius:**
  $$R < R_{\rm vir}, \quad R \simeq R_{\rm vir}, \quad R > R_{\rm vir}$$
  separating intra-halo processes, halo-mass-scale effects, and large-scale environment beyond one dynamical time.[^raw]
- *(Note: The explicit magnitude-dependent colour and SSFR bimodality cut equations are in the truncated middle sections of the source text; the two branches overlap at $^{0.1}(g-r) \sim 0.9$ and $\log({\rm SSFR}/{\rm yr}^{-1}) \sim -10.2$.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Dark matter halo mass | $h^{-1}\,M_\odot$ |
| $R_{\rm vir}$ | Halo virial radius | $h^{-1}\,{\rm Mpc}$ |
| $R$ | Halo-centric radius | $h^{-1}\,{\rm Mpc}$ or $R/R_{\rm vir}$ |
| $\Sigma_n$ | Projected galaxy number density to $n$th nearest neighbour | ${\rm Mpc}^{-2}$ (projected) |
| $\sigma$ | Group velocity dispersion | ${\rm km\,s^{-1}}$ |
| $L / L^*$ | Galaxy luminosity relative to characteristic luminosity | dimensionless |
| $^{0.1}M_r$ | Petrosian absolute $r$-band magnitude $k$-corrected to $z = 0.1$ | mag |
| $^{0.1}r$ | Extinction-corrected apparent $r$-band magnitude $k$-corrected to $z = 0.1$ | mag |
| $^{0.1}(g-r)$ | Optical colour $k$-corrected to $z = 0.1$ | mag |
| ${\rm SSFR}$ | Specific star formation rate (${\rm SFR}/M_*$) | ${\rm yr}^{-1}$ |
| $z$ | Spectroscopic redshift | dimensionless |
| $c$ | Spectroscopic redshift completeness | dimensionless |
| $h$ | Dimensionless Hubble constant, $H_0 / (100\,{\rm km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $\Omega_m, \Omega_\Lambda$ | Matter and dark energy density parameters | $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR2 Main Galaxy Sample ($0.01 \leq z \leq 0.20$, $r < 18$) via the [NYU-VAGC](../entities/nyu-vagc.md), matched to MPA-Garching stellar mass and SFR catalogues.[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Referenced for prior group-catalogue and luminosity-function comparisons.[^raw]
- Halo-based group finder of Yang et al. (2005a) — Applied to construct the SDSS DR2 group catalogue and tested with mock galaxy redshift surveys.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic dataset (DR2).
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Prior redshift survey used for literature comparison on halo-mass dependence.
- [New York University Value-Added Galaxy Catalogue (NYU-VAGC)](../entities/nyu-vagc.md) — Value-added SDSS DR2 catalogue providing $^{0.1}M_r$ and $^{0.1}r$ magnitudes.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Explores strangulation, ram-pressure stripping, and merger history as drivers of star-formation truncation across halo masses.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Decomposes environmental trends into halo-centric radius ($R < R_{\rm vir}$), halo mass ($R \simeq R_{\rm vir}$), and large-scale density ($R > R_{\rm vir}$).
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Evaluated and disfavoured as the dominant transformation channel because it predicts increasing late-type fraction with satellite luminosity at fixed halo mass.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Referenced to explain how environment-dependent halo mass distributions induce apparent large-scale environmental correlations.
- [Halo Model](../concepts/halo-model.md) — Supported by evidence that environmental dependence does not extend beyond the halo virial radius.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Discussed in relation to how early, late, and intermediate types populate haloes of different masses.
- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Introduced to describe the correlation between satellite galaxy types and central galaxy type at fixed halo mass.

## Limitations & Caveats
- **Fiber collisions:** SDSS spectroscopy suffers a 6 percent fiber-collision incompleteness correlated with local galaxy density, though the authors argue it is a random subset with respect to type fractions.[^raw]
- **SSFR uncertainties for red galaxies:** For galaxies redder than $^{0.1}(g-r) \simeq 0.7$, SFR estimates are uncertain by an order of magnitude due to degeneracies between age, metallicity, and dust, complicating the physical interpretation of intermediate-type (`red` and `active`) galaxies.[^raw]
- **Truncated source sections:** Detailed descriptions of the group-finder calibration, colour/SSFR cut equations, and mock tests reside in the truncated middle sections of the provided text.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Weinmann, Simone M. (2006). "Properties of galaxy groups in the Sloan Digital Sky Survey - I. The dependence of colour, star formation and morphology on halo mass." 2006MNRAS.366....2W.
