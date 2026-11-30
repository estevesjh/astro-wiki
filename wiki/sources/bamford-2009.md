---
type: Source
title: "Galaxy Zoo: the dependence of morphology and colour on environment*"
description: "Uses over 100,000 visually classified galaxies from Galaxy Zoo in SDSS DR6 to decouple the environmental and stellar-mass dependences of galaxy morphology and colour."
tags: ["galaxy-evolution", "morphology-density-relation", "galaxy-quenching"]
aliases: ["2009MNRAS.393.1324B", "0805.2612"]
bibcode: "2009MNRAS.393.1324B"
arxiv: "0805.2612"
doi: "10.48550/arXiv.0805.2612"
year: 2009
first_author: "Bamford, Steven P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009MNRAS.393.1324B"
sources:
  - id: "raw"
    resource: "../../raw/2009MNRAS.393.1324B"
    title: "Galaxy Zoo: the dependence of morphology and colour on environment*"
    author: "human:bamford"
    last_modified: "2009-01-01T00:00:00Z"
---

# Bamford (2009): Galaxy Zoo: the dependence of morphology and colour on environment*

## Summary
This paper investigates the relationships between galaxy visual morphology, optical colour, local environment, and stellar mass using over $10^5$ visually classified galaxies from the **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) project based on [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 6 (DR6).[^raw] To enable unbiased statistical comparisons across redshift, the authors first identify and correct for a luminosity-, size-, and redshift-dependent classification bias in the visual morphological likelihoods.[^raw] They construct a volume-limited sample spanning $0.03 < z < 0.085$ ($125{,}923$ objects) alongside mass-limited subsamples from a broader magnitude-limited sample ($192{,}960$ objects), quantifying environment via both local galaxy density and distance to the nearest galaxy group.[^raw]

The central finding is that galaxy colour and morphology exhibit distinctly different dependences on environment once stellar mass is controlled for.[^raw] While both colour and morphology depend strongly on stellar mass, at fixed stellar mass, colour remains highly sensitive to environment whereas morphology shows much weaker environmental trends.[^raw] Only a small fraction of either the morphology--density or colour--density relation is attributable to variations in the stellar mass function with environment.[^raw] High-stellar-mass galaxies are predominantly red regardless of morphology or environment, whereas low-stellar-mass galaxies transition from mostly blue in low-density environments to mostly red in high-density environments irrespective of morphology.[^raw]

Consequently, the colour--density relation is primarily driven by environmental variations in colour at fixed morphology—most notably a substantial population of red spiral galaxies whose prevalence peaks at intermediate local densities and within a few virial radii of galaxy groups, alongside blue early-type galaxies in low-density regions.[^raw] These red spirals largely possess genuine spiral structure and represent an additional population to S0 galaxies.[^raw] Because colour transforms much more readily than visual morphology in dense environments—particularly for low-mass galaxies—the environmental quenching of star formation must operate on significantly shorter timescales than morphological transformation from spiral to early-type, pointing toward gas-removal mechanisms such as starvation or ram-pressure stripping rather than violent major mergers.[^raw]

## Key Claims & Measurements
- The **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) dataset provides visual morphological classifications for nearly one million spectroscopic target galaxies in [SDSS](../entities/sdss.md) DR6, more than an order of magnitude larger than previous visually classified catalogues.[^raw]
- The `full sample` of [SDSS](../entities/sdss.md) DR6 Main Galaxy Sample objects ($r_{\rm Petro} < 17.77\ \mathrm{mag}$, spectroscopic $z > 0.01$) contains $565{,}798$ galaxies, with spectroscopic completeness in rich clusters estimated at $\sim 65\%$ due to $55\ \mathrm{arcsec}$ fibre collisions.[^raw]
- The `magnitude-limited sample` ($0.03 < z < 0.085$) contains $192{,}960$ galaxies, and the volume-limited `luminosity-limited sample` ($M_r < -20.17\ \mathrm{mag}$, $R_{50} > 1.6\ \mathrm{kpc}$, $\mu_{50} < -13.93\ \mathrm{mag\,kpc^{-2}}$) contains $125{,}923$ galaxies.[^raw]
- Stellar masses derived from $r_{\rm Petro}$ and $(u-r)_{\rm model}$ display a $0.13\ \mathrm{dex}$ scatter around the spectrally determined masses on which they are calibrated.[^raw]
- At fixed stellar mass, colour depends strongly on environment while visual morphology displays much weaker environmental trends; only a small part of either relation is explained by environmental variations in the stellar mass function.[^raw]
- Galaxy properties in groups show little dependence on total group mass (measured via velocity dispersion or integrated light) for group masses $\ga 10^{13}\ \mathcal{M}_{\odot}$.[^raw]
- The prevalence of red spirals peaks at intermediate local densities and within a few times the virial radius of galaxy groups, declining in group cores primarily because the overall spiral fraction drops sharply at the highest densities.[^raw]
- The environmental transformation from blue to red occurs on significantly shorter timescales than morphological transformation from spiral to early-type, ruling out disk-destroying major mergers as the primary driver of the colour--density relation.[^raw]

## Key Equations & Formalism
- **Volume-limited (`luminosity-limited`) sample selection criteria** (at $0.03 < z < 0.085$):
  $$M_r < -20.17\ \mathrm{mag}, \qquad R_{50} > 1.6\ \mathrm{kpc}, \qquad \mu_{50} < -13.93\ \mathrm{mag\,kpc^{-2}}$$
  derived from the [SDSS](../entities/sdss.md) Main Galaxy Sample apparent limits ($r_{\rm Petro} < 17.77\ \mathrm{mag}$, $R_{50} \ga 1\ \mathrm{arcsec}$, $\mu_{50} \la 23.0\ \mathrm{mag\,arcsec^{-2}}$) at $z < 0.085$, where $M_r$ is the $r$-band absolute magnitude, $R_{50}$ is the Petrosian half-light radius, and $\mu_{50}$ is the absolute surface brightness within $R_{50}$.[^raw]
- **Adopted background FLRW cosmology**:
  $$\Omega_m = 0.3, \qquad \Omega_\Lambda = 0.7, \qquad H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$$
  used throughout to compute physical sizes, absolute magnitudes, and volume limits.[^raw]
- *(Note: Explicit equations for the morphological classification bias correction and stellar-mass calibration from $r_{\rm Petro}$ and $(u-r)_{\rm model}$ are referenced in the text but lie in sections omitted from the provided excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic redshift | dimensionless |
| $r_{\rm Petro}$ | SDSS $r$-band Petrosian apparent magnitude | AB mag |
| $(u-r)_{\rm model}$ | SDSS $u-r$ model colour | AB mag |
| $M_r$ | $r$-band absolute magnitude ($k$-corrected) | AB mag |
| $R_{50}$ | Radius containing $50\%$ of the $r$-band Petrosian flux | arcsec or kpc |
| $\mu_{50}$ | Average $r$-band surface brightness within $R_{50}$ | $\mathrm{mag\,arcsec^{-2}}$ or $\mathrm{mag\,kpc^{-2}}$ |
| $V_{\rm max}$ | Maximum volume over which a galaxy is observable | $\mathrm{Mpc^3}$ |
| $\mathcal{M}_{\odot}$ | Solar mass (used for group mass threshold $\ga 10^{13}\ \mathcal{M}_{\odot}$) | $M_\odot$ |
| $\Omega_m$ | Present-day matter density parameter ($0.3$) | dimensionless |
| $\Omega_\Lambda$ | Present-day dark energy density parameter ($0.7$) | dimensionless |
| $H_0$ | Hubble constant ($70$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR6 Main Galaxy Sample photometry (Ubercal, AB system) and spectroscopic redshifts providing the parent galaxy sample.[^raw]
- **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) — citizen-science visual morphological classifications for SDSS DR6 spectroscopic targets.[^raw]
- [`kcorrect` v4\_1\_4](../entities/kcorrect.md) — used to compute $k$-corrected absolute magnitudes.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary imaging and spectroscopic survey (DR6 Main Galaxy Sample).
- **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) — source of visual morphological classifications.
- [Hubble Space Telescope (HST)](../entities/hst.md) — cited for intermediate-redshift ($z \sim 0.5$--$1$) morphology--environment studies.
- **MOSES** (`entities/moses`, candidate) — prior visual inspection project of nearly $50{,}000$ SDSS ellipticals.
- **CfA Redshift Survey** (`entities/cfa-redshift-survey`, candidate) — cited in context of earlier group-environment morphology studies.

## Concepts Covered
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — quantified across local density, groupocentric distance, and fixed stellar mass using de-biased visual morphologies.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — environmental cessation of star formation inferred from colour fractions at fixed morphology and stellar mass.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — tested as a potential driver of environmental trends; shown to account for only a small fraction of the morphology--density and colour--density relations.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — discussed as a candidate mechanism for removing halo or disk gas in dense environments.
- [Halo Model](../concepts/halo-model.md) — discussed in relation to central versus satellite galaxy star-formation quenching and colour conformity.
- **Starvation** (`concepts/starvation`, candidate) — highlighted as the most likely culprit for quenching star formation on shorter timescales than morphological transformation.
- **Colour-Density Relation** (`concepts/colour-density-relation`, candidate) — shown to be stronger than the morphology--density relation and driven primarily by colour variations at fixed morphology (red spirals and blue early-types).

## Limitations & Caveats
- Spectroscopic completeness in rich clusters is reduced to $\sim 65\%$ by the $55\ \mathrm{arcsec}$ [SDSS](../entities/sdss.md) fibre-collision limit, though fibre assignment is random with respect to galaxy properties and thus does not bias type fractions.[^raw]
- Visual morphological classifications suffer from a luminosity-, size-, and redshift-dependent bias that must be statistically corrected before analysing population fractions.[^raw]
- Stellar masses are estimated from a single colour $(u-r)_{\rm model}$ and $r_{\rm Petro}$, introducing a $0.13\ \mathrm{dex}$ scatter relative to spectrally derived stellar masses.[^raw]
- Morphology is divided into broad spiral versus early-type classes; finer environmental trends within the spiral sequence (Sa, Sb, Sc) are not resolved in this binary split.[^raw]
- The analysis does not separate central and satellite galaxies within dark matter haloes.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Bamford, Steven P. (2009). "Galaxy Zoo: the dependence of morphology and colour on environment*." 2009MNRAS.393.1324B.
