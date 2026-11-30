---
type: Source
title: "Morphological Transformation from Galaxy Harassment"
description: "N-body and TREESPH simulations demonstrating that high-speed galaxy encounters and cluster tides transform late-type spiral galaxies into prolate, velocity-anisotropy-supported spheroidals over 3–5 Gyr."
tags: ["galaxy-evolution", "galaxy-harassment", "cluster-galaxies"]
aliases: ["1998ApJ...495..139M", "astro-ph/9701211"]
bibcode: "1998ApJ...495..139M"
arxiv: "astro-ph/9701211"
doi: "10.1086/305264"
year: 1998
first_author: "Moore, Ben"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1998ApJ...495..139M"
sources:
  - id: "raw"
    resource: "../../raw/1998ApJ...495..139M"
    title: "Morphological Transformation from Galaxy Harassment"
    author: "human:moore"
    last_modified: "1998-01-01T00:00:00Z"
---

# Moore (1998): Morphological Transformation from Galaxy Harassment

## Summary
Observations of galaxy clusters at $z \sim 0.4$ show a large population of distorted, star-forming blue spiral galaxies—accounting for 90% of galaxies fainter than $L_*/5$—whereas 90% of faint galaxies in nearby clusters such as Virgo and Coma are low-surface-brightness spheroidals ($M_B \gtrsim -17$).[^raw] To explain both the Butcher–Oemler effect and this morphological transition, the authors simulate the evolution of high-resolution late-type disk galaxies orbiting within a rich, Coma-like cluster using purely gravitational N-body and gas-dynamical TREESPH simulations.[^raw]

In the simulations, frequent high-speed encounters with brighter cluster galaxies combined with the global cluster tidal field—termed galaxy harassment—drive impulsive gravitational shocks throughout the cluster.[^raw] Early encounters excite bar-like instabilities and multiple starburst episodes over 1–2 Gyr intervals, after which the disks are heated into prolate spheroidal remnants over 3–5 Gyr.[^raw] While dark matter on eccentric orbits is preferentially stripped, leaving the remnants baryon-dominated at all radii, roughly 50% of the stars also escape into the intracluster medium via tidal streams.[^raw]

The resulting remnants match the photometric, kinematic, and structural properties of cluster spheroidals, including mass-to-light ratios of 3–8, intermediate-age stellar populations from repeated bursts, and flattening driven primarily by velocity anisotropy rather than rotation.[^raw]

## Key Claims & Measurements
- **Distant vs. local faint cluster populations:** At $z \sim 0.4$, 90% of cluster galaxies fainter than $L_*/5$ are bulgeless Sd disk systems, whereas 90% of faint galaxies in nearby clusters (Virgo, Coma) are spheroidals ($M_B \gtrsim -17$).[^raw]
- **Coma-like cluster model:** Modeled with 1D velocity dispersion $\sigma_c = 1,000\,\mathrm{km\,s^{-1}}$, virial radius $1.5\,\mathrm{Mpc}$, virial mass $7 \times 10^{14}\,M_\odot$, $M/L = 250$, and total luminosity $2.8 \times 10^{12}\,L_\odot$ (assuming $H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ with $h = 1$ and $\Omega = 1$).[^raw]
- **Cluster galaxy population:** Drawing from a Schechter luminosity function ($\alpha = -1.25$, $M_* = -19.7$) down to $2.8 \times 10^8\,L_\odot$ yields 950 galaxies brighter than the Magellanic Clouds and 31 brighter than $L_*$, representing $\sim 20\%$ of the cluster density at $450\,\mathrm{kpc}$.[^raw]
- **Simulation suite:** 15 models were evolved for 3–5 Gyr: models 1–10 with $v_{\rm circ} = 160\,\mathrm{km\,s^{-1}}$ ($\sim L_*/5$, disk scalelength $2.5\,\mathrm{kpc}$, scaleheight $200\,\mathrm{pc}$) and models 11–15 with $v_{\rm circ} = 110\,\mathrm{km\,s^{-1}}$ ($\sim L_*/20$, half the disk mass, scalelength $2\,\mathrm{kpc}$, $\sim 20\%$ lower surface density), all initialized with Toomre $Q = 1.5$.[^raw]
- **Timescale vs. relaxation:** Because a small spiral's binding energy is $\lesssim 10^{-2}$ of its orbital energy and $\lesssim 10^{-3}$ of an $L_*$ galaxy's orbital energy, internal heating via harassment operates far faster than the cluster two-body relaxation time ($\sim 100$ cluster lifetimes).[^raw]
- **Remnant properties and stellar mass loss:** Harassed remnants become baryon-dominated at all radii, exhibit prolate shapes ($c/a \sim b/a$ at $2r_e$) flattened by velocity anisotropy, have mass-to-light ratios of 3–8, and lose roughly 50% of their stars to intracluster tidal streams.[^raw]

## Key Equations & Formalism
- **Perturber galaxy mass scaling** (from an isothermal Faber–Jackson model tidally limited at pericenter $r_{\rm peri}$):
  $$M = 2.8 \times 10^{11} \left(\frac{r_{\rm peri}}{150\,\mathrm{kpc}}\right) \left(\frac{L}{L_*}\right)^{3/4} M_\odot$$
  where $r_{\rm peri}$ is the pericentric distance in the cluster and $L_*$ is the characteristic Schechter luminosity.[^raw]
- **Perturber mass-to-light ratio:**
  $$\frac{M}{L} = 26\,h^2 \left(\frac{r_{\rm peri}}{150\,\mathrm{kpc}}\right) \left(\frac{L}{L_*}\right)^{-1/4}$$
  where $h = H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$, yielding modest dark halos compared to $12\,h\,M_\odot/L_\odot$ for luminous elliptical cores.[^raw]
- **Model galaxy halo mass and core radius scaling:**
  $$M_{\rm tot} \sim 10^{11} \left(\frac{v_{\rm circ}}{160\,\mathrm{km\,s^{-1}}}\right)^3 M_\odot, \qquad r_{\rm core} = \left(\frac{v_{\rm circ}}{160\,\mathrm{km\,s^{-1}}}\right)^2 \mathrm{kpc}$$
  with initial dark-matter-to-stars-to-gas mass ratios of $11:4:1$ at $4$ disk scalelengths ($10\,\mathrm{kpc}$) and $20:5:1$ at $8$ disk scalelengths ($20\,\mathrm{kpc}$) in the $L_*/5$ models.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\sigma_c$ | 1D cluster velocity dispersion | $\mathrm{km\,s^{-1}}$ ($\sigma_c = 1000\,\mathrm{km\,s^{-1}}$) |
| $v_{\rm circ}$ | Model galaxy circular velocity | $\mathrm{km\,s^{-1}}$ ($160$ or $110\,\mathrm{km\,s^{-1}}$) |
| $r_{\rm peri}$ | Orbital pericentric radius in the cluster | $\mathrm{kpc}$ |
| $M_*$ | Characteristic Schechter absolute magnitude | $\mathrm{mag}$ ($M_* = -19.7$) |
| $L_*$ | Characteristic Schechter galaxy luminosity | $L_\odot$ |
| $Q$ | Toomre disk stability parameter | dimensionless ($Q = 1.5$) |
| $r_t$ | Final dark-matter tidal radius of remnant | $\mathrm{kpc}$ |
| $r_e$ | Projected effective (half-light) radius | $\mathrm{kpc}$ |
| $M_{*,f}/M_{*,i}$ | Fraction of initial stars remaining bound | dimensionless |
| $M_{T,f}/M_{*,f}$ | Total-to-stellar mass ratio within $r_e$ | dimensionless |
| $\sigma_x, \sigma_y, \sigma_z$ | Components of the stellar velocity ellipsoid | $\mathrm{km\,s^{-1}}$ |
| $b/a, c/a$ | Intermediate-to-long and short-to-long axis ratios at $2r_e$ | dimensionless |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — high-redshift ($z \sim 0.3$–$0.4$) cluster galaxy morphology observations motivating the initial disk models and comparison to disturbed spirals.[^raw]
- **TREESPH** (`entities/treesph`, candidate) — smoothed particle hydrodynamics and tree N-body code used to simulate the 15 harassed disk models with and without gas.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — imaging of distorted blue spiral galaxies in $z \sim 0.3$–$0.4$ clusters.[^raw]
- **TREESPH** (`entities/treesph`, candidate) — N-body + SPH simulation code.[^raw]
- **Coma Cluster** (`entities/coma-cluster`, candidate) — template for the rich cluster potential ($\sigma_c = 1,000\,\mathrm{km\,s^{-1}}$) and local spheroidal comparison.[^raw]
- **Virgo Cluster** (`entities/virgo-cluster`, candidate) — local cluster benchmark where 90% of faint galaxies are spheroidals.[^raw]

## Concepts Covered
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — environmental transformation of faint cluster spirals into spheroidals since $z \sim 0.4$.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — origin of diffuse cluster light from $\sim 50\%$ of harassed disk stars escaping in tidal streams.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — contrasted with galaxy harassment as insufficient to reshape stellar disks or operate throughout the cluster.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — starburst-driven gas exhaustion and cessation of star formation following harassment.[^raw]
- **Galaxy Harassment** (`concepts/galaxy-harassment`, candidate) — cumulative impulsive heating from high-speed galaxy-galaxy encounters plus global cluster tides.[^raw]
- **Butcher-Oemler Effect** (`concepts/butcher-oemler-effect`, candidate) — excess blue star-forming spirals in $z \sim 0.4$ clusters explained as the transient phase of harassment.[^raw]

## Limitations & Caveats
- The SPH runs include shock heating and primordial-abundance radiative cooling but omit explicit star formation prescriptions, while gas-free runs model the opposite extreme of instantaneous star formation upon the first disturbance; gas-rich runs were also halted when central gas densities forced prohibitively small timesteps.[^raw]
- Perturbing galaxies are modeled as softened isothermal spheres with a uniform 25% mass reduction to approximate tidal stripping over a Hubble time, which underestimates the central concentration of giant ellipticals and softens any interpenetrating encounters.[^raw]
- Simulated orbits are fixed at a mean radius of $450\,\mathrm{kpc}$ with an apocenter-to-pericenter ratio of $2$ ($600:300\,\mathrm{kpc}$), which is more circular than the cluster mean of $\sim 6:1$ and thus conservatively underestimates harassment efficiency.[^raw]
- The cluster background potential is a fixed analytic potential rather than a live N-body cluster.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Moore, Ben (1998). "Morphological Transformation from Galaxy Harassment." 1998ApJ...495..139M.
