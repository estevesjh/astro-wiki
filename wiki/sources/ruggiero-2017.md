---
type: Source
title: "The fate of the gaseous discs of galaxies that fall into clusters"
description: "RAMSES AMR simulations of Milky Way-like galaxies falling radially into idealized 10^14 and 10^15 M_sun clusters show that cool-core clusters strip all gas in a single crossing while non-cool-core clusters truncate the gaseous disk and leave galaxies star-forming."
tags: ["galaxy-evolution", "ram-pressure-stripping", "hydrodynamic-simulations"]
aliases: ["2017MNRAS.468.4107R", "1703.08550"]
bibcode: "2017MNRAS.468.4107R"
arxiv: "1703.08550"
doi: "10.1093/mnras/stx744"
year: 2017
first_author: "Ruggiero, Rafael"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.468.4107R"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.468.4107R"
    title: "The fate of the gaseous discs of galaxies that fall into clusters"
    author: "human:ruggiero"
    last_modified: "2017-01-01T00:00:00Z"
---

# Ruggiero (2017): The fate of the gaseous discs of galaxies that fall into clusters

## Summary

This paper investigates how ram pressure stripping (RPS) transforms the gaseous disk and star formation rate (SFR) of a Milky Way-like disk galaxy during a single radial crossing of an idealized galaxy cluster.[^raw] Using the adaptive mesh refinement (AMR) hydrodynamics code **RAMSES** (`entities/ramses`, candidate), the author runs a grid of 36 simulations spanning two cluster masses ($10^{14}\,\mathrm{M}_\odot$ and $10^{15}\,\mathrm{M}_\odot$), two intracluster medium (ICM) density profiles (cool-core vs. non-cool-core), three entry speeds ($0.5\sigma$, $\sigma$, and $2\sigma$), and three disk inclination angles ($0^\circ$, $45^\circ$, and $90^\circ$).[^raw]

The simulations demonstrate a sharp dichotomy between cool-core and non-cool-core clusters: a galaxy reaching the central region of a cool-core cluster loses all of its gas in a single crossing regardless of entry speed, orientation, or cluster mass, whereas a galaxy crossing a cluster without a cool core never loses all of its gas in one passage and instead ends up with a truncated gaseous disk.[^raw] Prior to pericenter passage, ram-pressure compression always enhances the SFR by a factor of $1.5$ to $3$.[^raw] For galaxies that survive without complete stripping, the final gas mass and SFR scale inversely with cluster mass, leaving post-crossing SFRs roughly twice as high in $10^{14}\,\mathrm{M}_\odot$ clusters as in $10^{15}\,\mathrm{M}_\odot$ clusters.[^raw]

## Key Claims & Measurements

- **Complete stripping in cool-core clusters:** A Milky Way-like galaxy reaching the central region of a cool-core cluster ($\gamma = 1$ Dehnen ICM profile) loses all of its gas in a single radial crossing, independent of entry speed ($0.5\sigma, \sigma, 2\sigma$), disk orientation ($0^\circ, 45^\circ, 90^\circ$), and cluster mass ($10^{14}$ vs. $10^{15}\,\mathrm{M}_\odot$), because the central ICM density is 2–3 orders of magnitude higher than in non-cool-core clusters.[^raw]
- **Incomplete stripping in non-cool-core clusters:** A galaxy crossing a non-cool-core cluster ($\gamma = 0$ Dehnen ICM profile) once never loses all of its gas; instead, its gaseous disk is truncated (e.g., to $\sim 3\,\mathrm{kpc}$ at pericenter for a face-on infall at speed $\sigma$ into a $10^{14}\,\mathrm{M}_\odot$ cluster, compared to an analytic Gunn & Gott upper bound of $4.1\,\mathrm{kpc}$) and partially recovers in radius afterward due to gas backfall.[^raw]
- **Pre-pericenter SFR enhancement:** Before reaching the cluster center, ram-pressure compression of the gaseous disk increases the galaxy's SFR by a factor of $1.5$ to $3$ relative to its isolated initial value of $1.9\,\mathrm{M}_\odot\,\mathrm{yr}^{-1}$.[^raw]
- **Cluster mass scaling of surviving gas and SFR:** When a galaxy crosses a cluster without complete stripping, the remaining gas mass is on average $2\times$ smaller after crossing the $10^{15}\,\mathrm{M}_\odot$ cluster than the $10^{14}\,\mathrm{M}_\odot$ cluster, yielding final SFRs of $0.5\text{--}1\,\mathrm{M}_\odot\,\mathrm{yr}^{-1}$ in the $10^{15}\,\mathrm{M}_\odot$ cluster versus $1\text{--}2\,\mathrm{M}_\odot\,\mathrm{yr}^{-1}$ in the $10^{14}\,\mathrm{M}_\odot$ cluster.[^raw]
- **Crossing timescale and quenching:** Typical cluster crossing times are $1\text{--}2\,\mathrm{Gyr}$, after which galaxies in non-cool-core clusters remain star-forming, implying that backsplash galaxies should exhibit lower SFRs in cool-core clusters than in non-cool-core clusters.[^raw]
- **Numerical convergence:** Doubling the maximum AMR spatial resolution from $244\,\mathrm{pc}$ (16 levels) to $122\,\mathrm{pc}$ (17 levels) for the $10^{14}\,\mathrm{M}_\odot$ non-cool-core, face-on, $2\sigma$ run produces a final gas mass difference of only $10\%$ of the initial disk gas mass and a similar final SFR; a static-galaxy test at the cluster center yields a numerical-diffusion gas-loss rate of $0.04\,\mathrm{M}_\odot\,\mathrm{yr}^{-1}$ ($0.7\%$ over one crossing time).[^raw]

## Key Equations & Formalism

- **Schmidt star formation law** (applied above $\rho_0 = 0.1\,\mathrm{H\,cm^{-3}}$ with $\epsilon = 0.01$):
  $$\dot{\rho_\star} = \epsilon \frac{\rho_{\mathrm{gas}}}{t_\mathrm{ff}}$$
  where $\dot{\rho_\star}$ is the star formation rate density, $\rho_{\mathrm{gas}}$ is the gas density, $\epsilon$ is the star formation efficiency per free-fall time, and $t_\mathrm{ff}$ is the local free-fall time.[^raw]

- **Sub-grid ISM polytropic equation of state** (with $T_0 = 10^4\,\mathrm{K}$ and $\kappa = 2$):
  $$T = T_0 \left(\frac{\rho_\mathrm{gas}}{\rho_0}\right)^{\kappa-1}$$
  preventing artificial overcooling in star-forming AMR cells.[^raw]

- **Hernquist density profile** (used for galaxy and cluster dark matter halos and the stellar bulge):
  $$\rho(r) = \frac{M}{2\pi} \frac{a}{r} \frac{1}{(r+a)^3}$$
  where $M$ is the total component mass and $a$ is the scale radius matched to an NFW profile ($a = 47\,\mathrm{kpc}$ for the $10^{12}\,\mathrm{M}_\odot$ galaxy halo; $a = 1.5\,\mathrm{kpc}$ for the $10^{10}\,\mathrm{M}_\odot$ bulge).[^raw]

- **Dehnen ICM gas density profile** (with gas mass equal to $10\%$ of total cluster mass):
  $$\rho(r) = \frac{(3-\gamma)M}{4 \pi} \frac{a}{r^\gamma (r+a)^{4-\gamma}}$$
  where $\gamma = 1$ models a cuspy cool-core cluster and $\gamma = 0$ models a flat-core non-cool-core cluster.[^raw]

- **Gunn & Gott (1972) ram-pressure stripping criterion**:
  $$\rho_\mathrm{ICM} v^2 < 2 \pi G \,\Sigma_\mathrm{gas} \Sigma_\mathrm{stars}$$
  where $\rho_\mathrm{ICM}$ is the ICM density, $v$ is the galaxy's speed relative to the ICM, and $\Sigma_\mathrm{gas}$, $\Sigma_\mathrm{stars}$ are the projected surface densities of gas and stars.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Halo mass within $R_{200}$ | $\mathrm{M}_\odot$ |
| $R_{200}$ | Cluster virial-like radius ($200\rho_{\mathrm{crit}}$) | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $\sigma$ | Cluster dark-matter velocity dispersion within $R_{200}$ | $\mathrm{km\,s^{-1}}$ |
| $\gamma$ | Inner slope of the Dehnen ICM density profile | dimensionless ($\gamma=1$ cool-core, $\gamma=0$ non-cool-core) |
| $a$ | Scale radius of Hernquist / Dehnen profiles | $\mathrm{kpc}$ |
| $R_d, z_0$ | Radial and vertical scale lengths of exponential disk | $\mathrm{kpc}$ ($R_d = 3.5\,\mathrm{kpc}$) |
| $\dot{\rho_\star}$ | Volumetric star formation rate density | $\mathrm{M}_\odot\,\mathrm{yr}^{-1}\,\mathrm{kpc}^{-3}$ |
| $\epsilon$ | Star formation efficiency per free-fall time | dimensionless ($0.01$) |
| $\rho_0$ | Star formation gas density threshold | $0.1\,\mathrm{H\,cm^{-3}}$ |
| $t_\mathrm{ff}$ | Local gravitational free-fall time | $\mathrm{Myr}$ or $\mathrm{yr}$ |
| $\eta$ | Mass fraction of newly formed stars exploding as SNe II | dimensionless ($0.10$) |
| $\rho_\mathrm{ICM}$ | Intracluster medium gas mass density | $\mathrm{M}_\odot\,\mathrm{kpc}^{-3}$ or $\mathrm{g\,cm^{-3}}$ |
| $\Sigma_\mathrm{gas}, \Sigma_\mathrm{stars}$ | Projected disk gas and stellar surface mass densities | $\mathrm{M}_\odot\,\mathrm{kpc}^{-2}$ |

## Data, Mocks & Tools Used

- **RAMSES** (`entities/ramses`, candidate) — AMR hydrodynamics code (second-order Godunov scheme with HLLC Riemann solver) modified with an external cluster dark-matter potential and a central cooling switch ($t_{\mathrm{cool},1} < t < t_{\mathrm{cool},2}$).[^raw]
- **galstep** (`entities/galstep`, candidate) & **clustep** (`entities/clustep`, candidate) — Initial-condition generators for the isolated Milky Way-like galaxy and idealized hydrostatic clusters.[^raw]
- [GADGET-2](../entities/gadget-2.md) — Binary initial-condition format produced by `galstep` and `clustep` and read into RAMSES via the DICE patch.[^raw]
- [Planck](../entities/planck.md) — 2015 cosmological parameters used to define $R_{200}$ at the present epoch.[^raw]
- **yt** (`entities/yt`, candidate) — Python package used for simulation analysis and visualization.[^raw]

## Entities Mentioned

- **RAMSES** (`entities/ramses`, candidate) — Primary AMR simulation code.[^raw]
- [GADGET-2](../entities/gadget-2.md) — Initial condition format and velocity-assignment reference.[^raw]
- [Planck](../entities/planck.md) — Cosmological parameter baseline (Planck 2015).[^raw]
- [HST](../entities/hst.md) — Cited for observations of jellyfish galaxies in merging clusters.[^raw]
- **galstep** (`entities/galstep`, candidate) — Galaxy initial-condition generator.[^raw]
- **clustep** (`entities/clustep`, candidate) — Cluster initial-condition generator.[^raw]
- **yt** (`entities/yt`, candidate) — Analysis and plotting library.[^raw]

## Concepts Covered

- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Core physical mechanism driving gas loss, disk truncation, and SFR enhancement during cluster infall.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Dependence of star formation cessation timescales on cool-core vs. non-cool-core ICM structure.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Context for gas stripping and transformation of infalling spiral galaxies into early-type/S0 galaxies.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Reference dark matter halo profile used to calibrate Hernquist scale radii via the Dutton & Macciò concentration–mass relation.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Thermal Type II supernova feedback ($\eta = 0.10$) included alongside radiative cooling and star formation.[^raw]

## Limitations & Caveats

- **Purely radial orbits:** All 36 simulations use zero-impact-parameter radial infall, whereas real cluster galaxies have non-zero impact parameters that avoid the central density peak of cool-core clusters.[^raw]
- **Idealized static ICM and external DM potential:** Clusters are modeled in hydrostatic equilibrium with a static ICM and a fixed external dark-matter potential, neglecting ICM substructure, turbulence, bulk motions, and cluster-galaxy tidal interactions.[^raw]
- **No galactic gaseous halo:** The infalling galaxy omits a hot circumgalactic halo under the assumption that it is stripped within $\sim 100\,\mathrm{Myr}$ without affecting disk star formation.[^raw]
- **Constant metallicity and cooling switch:** Radiative cooling assumes a uniform $1\,Z_\odot$ metallicity and disables cooling in the cluster core outside $t_{\mathrm{cool},1} < t < t_{\mathrm{cool},2}$ to prevent an artificial cooling flow.[^raw]
- **Unmodeled magnetic fields and viscosity:** Although cited as affecting tail morphology in the literature, magnetic fields and ICM viscosity are not included in these simulations.[^raw]

## Key Figures

- `convergence.eps` — Numerical convergence test comparing the standard ($244\,\mathrm{pc}$) and high-resolution ($122\,\mathrm{pc}$) runs for the face-on, $2\sigma$ infall into the $10^{14}\,\mathrm{M}_\odot$ non-cool-core cluster, showing a $10\%$ final gas-mass difference and similar final SFR.[^raw]
- `panels.eps` — Gas projection snapshots at $0\%, 25\%, 50\%, 75\%$, and $100\%$ of the crossing time for $10^{14}\,\mathrm{M}_\odot$ clusters at entry speed $\sigma$ across edge-on, $45^\circ$, and face-on orientations, contrasting complete stripping in cool-core clusters with disk truncation in non-cool-core clusters.[^raw]
- `gas.eps`, `gasmass.eps`, `sfr.eps`, `stars.eps` — Additional figure files present in the raw paper directory (captions not included in the provided text excerpt).[^raw]

[^raw]: Ruggiero, Rafael (2017). "The fate of the gaseous discs of galaxies that fall into clusters." 2017MNRAS.468.4107R.
