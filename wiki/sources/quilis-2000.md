---
type: Source
title: "Gone with the Wind: The Origin of S0 Galaxies in Clusters"
description: "Presents the first 3D high-resolution hydrodynamical simulations of ram-pressure and turbulent/viscous stripping of spiral galaxies in clusters, showing complete diffuse HI removal within 100 Myr to form S0 galaxies."
tags: ["galaxy-evolution", "ram-pressure-stripping", "hydrodynamics"]
aliases: ["2000Sci...288.1617Q", "astro-ph/0006031"]
bibcode: "2000Sci...288.1617Q"
arxiv: "astro-ph/0006031"
doi: "10.48550/arXiv.astro-ph/0006031"
year: 2000
first_author: "Quilis, Vicent"
journal: "Sci"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000Sci...288.1617Q"
sources:
  - id: "raw"
    resource: "../../raw/2000Sci...288.1617Q"
    title: "Gone with the Wind: The Origin of S0 Galaxies in Clusters"
    author: "human:quilis"
    last_modified: "2000-01-01T00:00:00Z"
---

# Quilis (2000): Gone with the Wind: The Origin of S0 Galaxies in Clusters

## Summary
Observations of distant galaxy clusters show an abundance of spiral galaxies and a scarcity of lenticular (S0) galaxies compared to local clusters, indicating an environmentally driven transformation from spirals to S0s over the past 5 billion years.[^raw] While tidal interactions and galaxy harassment can thicken stellar disks and suppress spiral structure, they do not abruptly halt star formation as required by the old stellar populations and strong Hydrogen absorption lines seen in cluster S0 spectra.[^raw]

To test whether hydrodynamical interactions with the hot ionized intra-cluster medium (ICM) can fully quench infalling spirals, this paper presents the first three-dimensional, high-resolution shock-capturing (HRSC) Eulerian hydrodynamical simulations coupled to an N-body Particle-Mesh solver for stars and dark matter.[^raw] Unlike earlier 2D or smoothed particle hydrodynamics (SPH) simulations that modeled smooth gas disks and omitted viscosity and turbulence, these 3D simulations resolve down to $\sim 100\text{ pc}$ and incorporate realistic inhomogeneous interstellar medium (ISM) structure—including central HI-deficient regions and kpc-scale bubbles/holes modeled after Andromeda.[^raw]

The simulations demonstrate that ram-pressure stripping rapidly removes the outer HI disk on a $\sim 20\text{ Myr}$ timescale, while turbulent and viscous stripping ablates the remaining gas through ISM holes and prevents stripped material from falling back onto the galaxy center.[^raw] For realistic inhomogeneous disks moving through a Coma-like cluster core, 100% of the diffuse HI is removed within $100\text{ Myr}$ (even at $20^\circ$ inclination), breaking the molecular cloud replenishment cycle and naturally explaining the rapid truncation of star formation, HI morphologies of cluster galaxies, and the origin of cluster S0 galaxies when combined with tidal disk thickening.[^raw]

## Key Claims & Measurements
- Observational context: the ratio of luminous ellipticals to S0 galaxies increases by a factor of $5$ between $z = 0.5$ and the present day, accompanied by a corresponding decline in luminous late-type spirals.[^raw]
- Previous smooth-disk ram-pressure estimates stripped the gas disk down to $\sim 5\text{ kpc}$, leaving $50\%$ of the original HI confined to the disk; in contrast, the 3D inhomogeneous-ISM simulations remove $100\%$ of the diffuse HI within $100\text{ Myr}$ (with $97\%$ of the gas disk within $R = 25\text{ kpc}$ and $2\text{ kpc}$ thickness removed by $130\text{ Myr}$ in the fiducial 10-hole run).[^raw]
- Ram-pressure stripping alone removes the outer disk gas in $20\text{ Myr}$, whereas turbulent and viscous stripping operates over the crossing time to deplete the central disk.[^raw]
- Smooth-disk simulations without holes at high ICM density ($\rho_{\rm Coma} = 2.6 \times 10^3\,h_{50}^{1/2}\text{ atoms m}^{-3}$) and velocity ($2000\text{ km s}^{-1}$) retain a small $3\text{ kpc}$ HI disk after $100\text{ Myr}$, while low-density, low-velocity smooth runs ($0.1\rho_{\rm Coma}$, $1000\text{ km s}^{-1}$) fail to remove the bulk of the gas.[^raw]
- Galaxies inclined $20^\circ$ to their direction of motion suffer as much stripping as face-on encounters; only strictly edge-on orientations experience weak stripping.[^raw]
- Based on cluster orbital distributions (pericenters $< 500\text{ kpc}$, average apocenter:pericenter $\approx 6:1$, orbital timescale $\sim 10^8\text{ yr}$), more than $90\%$ of galaxies in a rich virialized cluster can be completely stripped of their diffuse HI.[^raw]
- A curved bow shock ahead of the galaxy heats the ICM from $10^8\text{ K}$ to $5 \times 10^8\text{ K}$, while a secondary shock driven into the ISM raises the internal pressure by over two orders of magnitude (and heats ISM gas to $\sim 10^6\text{ K}$ prior to rapid cooling), potentially triggering a brief starburst before molecular clouds disrupt on timescales $< \text{a few} \times 10^7\text{ yr}$ ($\sim 10^7\text{ yr}$).[^raw]

## Key Equations & Formalism
- Stellar bulge density profile (Hernquist 1993 equilibrium model):
  $$\rho_b(r) = \frac{M_b}{2\pi r_b^2} \frac{1}{r\left(1 + \frac{r}{r_b}\right)^3}$$
  where $r_b = 0.5\text{ kpc}$ and $M_b = 1.7 \times 10^{10}\,M_\odot$.[^raw]
- Dark matter halo density profile:
  $$\rho_h(r) = \frac{M_h}{2\pi^{3/2}} \frac{\alpha}{r_t r_h^2} \frac{\exp(-r^2/r_t^2)}{1 + r^2/r_h^2}$$
  where $\alpha = 1 / [1 - \pi^{1/2} q e^{q^2}(1 - \mathrm{erf}(q))]$, $q = r_h/r_t$, $r_h = 3.5\text{ kpc}$, $r_t = 24.5\text{ kpc}$, and $M_h = 26.5 \times 10^{10}\,M_\odot$.[^raw]
- Stellar disk and gaseous disk vertical-exponential density profiles:
  $$\rho_s(R,z) = \frac{M_s}{4\pi R_s^2 z_s} \exp(-R/R_s)\,\mathrm{sech}^2(z/z_s), \qquad \rho_g(R,z) = \frac{M_g}{4\pi R_g^2 z_g} \exp(-R/R_g)\,\mathrm{sech}^2(z/z_g)$$
  where $R_s = R_g = 3.5\text{ kpc}$, $z_s = z_g = 0.35\text{ kpc}$, $M_s = 5.6 \times 10^{10}\,M_\odot$, and $M_g = 1.4 \times 10^{10}\,M_\odot$ (yielding total truncated component masses of $5 \times 10^{10}\,M_\odot$ for the stellar disk, $1.7 \times 10^{10}\,M_\odot$ for the bulge, and $5 \times 10^9\,M_\odot$ for the gas disk).[^raw]
- Ram-pressure scaling and gas overdensity:
  $$P_{\rm ram} \propto \rho_{\rm ICM} v_{\rm gal}^2, \qquad \delta = \frac{\rho}{\rho_{\rm ICM}}$$
  where $\rho_{\rm ICM}$ is the ambient intra-cluster medium density and $v_{\rm gal}$ is the galaxy's orbital velocity through the ICM.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho_{\rm ICM}$ | Intra-cluster medium gas density | $\text{atoms m}^{-3}$ ($h_{50}^{1/2}$ scaling) |
| $\rho_{\rm Coma}$ | Fiducial Coma cluster core ICM density ($2.6 \times 10^3$) | $h_{50}^{1/2}\text{ atoms m}^{-3}$ |
| $v_{\rm gal}$ | Galaxy velocity relative to the ICM | $\text{km s}^{-1}$ |
| $T_{\rm ICM}$ | Initial uniform ICM temperature ($10^8$) | $\text{K}$ |
| $T_{\rm ISM}$ | Diffuse ISM temperature floor ($10^4$) | $\text{K}$ |
| $T_{\rm MC}$ | Dense molecular cloud temperature ($\sim 10^2$) | $\text{K}$ |
| $\gamma$ | Ideal-gas adiabatic index ($5/3$) | dimensionless |
| $\delta$ | Gas density contrast ($\rho / \rho_{\rm ICM}$) | dimensionless |
| $M_b, r_b$ | Stellar bulge mass and scale radius | $M_\odot$, $\text{kpc}$ |
| $M_h, r_h, r_t$ | Dark matter halo mass, core radius, and truncation radius | $M_\odot$, $\text{kpc}$ |
| $M_s, R_s, z_s$ | Stellar disk mass, radial scale length, and vertical scale height | $M_\odot$, $\text{kpc}$ |
| $M_g, R_g, z_g$ | Gaseous disk mass, radial scale length, and vertical scale height | $M_\odot$, $\text{kpc}$ |

## Data, Mocks & Tools Used
- **3D Eulerian HRSC + N-body PM Code** (`entities/hrsc-pm-code`, candidate) — Parallel fixed-grid high-resolution shock-capturing hydrodynamic solver ($256^3$ standard and $512^3$ high-resolution cells in a $64\text{ kpc}$ box, $\sim 100\text{--}200\text{ pc}$ resolution) coupled to a Particle-Mesh gravity solver ($10^5$ DM particles, $1.4 \times 10^5$ star particles) via 3D FFT Poisson solver.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-resolution imaging of distant clusters demonstrating the morphological evolution from spiral-rich high-$z$ clusters to S0-rich local clusters.[^raw]
- **Virgo Consortium** (`entities/virgo-consortium`, candidate) & **UK Computational Cosmology Consortium** (`entities/uk-ccc`, candidate) — Computing resources used to execute the parallel numerical simulations.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Distant cluster morphological observations ($z \sim 0.5$ vs. $z = 0$).
- **Virgo Consortium** (`entities/virgo-consortium`, candidate) — Computational consortium supporting the simulations.

## Concepts Covered
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Primary mechanism modeled in 3D alongside turbulent and viscous stripping to remove diffuse HI from cluster spirals.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Environmental transformation of spiral galaxies into cluster S0 galaxies over the past 5 Gyr.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Abrupt truncation of star formation via HI removal and cessation of molecular cloud formation.

## Limitations & Caveats
- Dense molecular clouds (several parsecs in size, $10^3\times$ denser than HI) fall below the $\sim 100\text{ pc}$ maximum grid resolution and are not explicitly modeled; their survival and $< 1\%$ cell covering factor mean they do not shield the HI, and their post-stripping disruption is inferred from external lifetime estimates ($\sim 10^7\text{ yr}$).[^raw]
- Radiative cooling is neglected in the hydrodynamical equations because the dynamical stripping timescale is short and shock-heated ISM gas at $T_{\rm ISM} \sim 10^6\text{ K}$ is assumed to re-radiate shock energy immediately.[^raw]
- The simulation models an isolated equilibrium galaxy exposed to a uniform, constant-density ICM wind rather than a full cosmological cluster potential with time-varying ram pressure along an eccentric orbit.[^raw]
- Strictly edge-on infall remains weakly stripped if maintained across multiple orbits, though such orbital alignment is argued to be rare.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Quilis, Vicent (2000). "Gone with the Wind: The Origin of S0 Galaxies in Clusters." 2000Sci...288.1617Q.
