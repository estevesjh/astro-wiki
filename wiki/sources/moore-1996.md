---
type: Source
title: "Galaxy harassment and the evolution of clusters of galaxies"
description: "High-resolution N-body/SPH simulations show that frequent high-speed close encounters ('galaxy harassment') transform bulgeless spiral galaxies in z ~ 0.4 clusters into dwarf ellipticals while producing tidal debris arcs and fueling subluminous quasar hosts."
tags: ["galaxy-evolution", "galaxy-clusters", "galaxy-harassment"]
aliases: ["1996Natur.379..613M", "astro-ph/9510034"]
bibcode: "1996Natur.379..613M"
arxiv: "astro-ph/9510034"
doi: "10.48550/arXiv.astro-ph/9510034"
year: 1996
first_author: "Moore, Ben"
journal: "Natur"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1996Natur.379..613M"
sources:
  - id: "raw"
    resource: "../../raw/1996Natur.379..613M"
    title: "Galaxy harassment and the evolution of clusters of galaxies"
    author: "human:moore"
    last_modified: "1996-01-01T00:00:00Z"
---

# Moore (1996): Galaxy harassment and the evolution of clusters of galaxies

## Summary
Observations with the [Hubble Space Telescope (HST)](../entities/hst.md) revealed that galaxy clusters at $z \sim 0.4$ (such as CL0939 and CL1447) contain a large population of disturbed, star-forming bulgeless spiral galaxies ("Sd"), whereas nearby clusters like Coma ($z = 0.023$) are dominated by elliptical (E), lenticular (S0), and dwarf elliptical (dE/dE-S0) galaxies.[^raw] Direct galaxy mergers are too rare in rich clusters due to high relative velocities, and ram-pressure stripping or global cluster tides operate efficiently only near the cluster center, leaving the ubiquity of disturbed spirals throughout intermediate-redshift clusters unexplained.[^raw]

Using high-resolution N-body and smoothed particle hydrodynamics (SPH) simulations of a model Sd spiral orbiting within a Coma-like cluster potential populated with bright galaxies drawn from a Schechter luminosity function, this paper introduces "galaxy harassment"—frequent, high-speed close encounters ($\lesssim 50\text{ kpc}$ at $\sim 1{,}500\text{ km s}^{-1}$) with bright ($\sim L_*$) cluster galaxies occurring roughly once per Gyr.[^raw] Over 3–5 Gyr, cumulative impulsive heating, angular momentum loss, and tidal stripping transform fragile bulgeless disk galaxies into prolate, rotationally supported dwarf ellipticals (dE/dSph) without requiring mergers, while driving gas to the inner few hundred parsecs to fuel subluminous quasar hosts and leaving behind giant tidal debris arcs in the intracluster medium.[^raw]

## Key Claims & Measurements
- Fainter than two magnitudes below $L_*$, 90% of galaxies in clusters at $z \sim 0.4$ are bulgeless Sd disk systems, whereas 90% of galaxies in nearby clusters are dwarf ellipticals (dE or dE/S0), reflecting dramatic morphological evolution over a look-back time of 4–5 Gyr.[^raw]
- Every cluster galaxy experiences a high-speed close encounter within $50\text{ kpc}$ with a bright ($\sim L_*$) galaxy roughly once per Gyr, with strong encounters occurring at relative velocities of $\sim 1{,}500\text{ km s}^{-1}$ and internal disk velocity impulses $\lesssim 50\text{ km s}^{-1}$; the perturber moves $\sim 100\text{ kpc}$ before the disk's tidal distortion becomes visible, explaining why disturbed HST spirals appear isolated.[^raw]
- The Coma-like cluster model has a total virialized mass of $7 \times 10^{14} h^{-1} M_\odot$ within a virial radius of $1.5 h^{-1}\text{ Mpc}$, a mass-to-light ratio of $250 h$, and 950 galaxies brighter than the Magellanic Clouds (31 brighter than $L_*$), with $\sim 15\%$ of the mass bound to galaxies at $300 h^{-1}\text{ kpc}$.[^raw]
- Over 5 Gyr in the cluster, bright galaxies retain more than half of the mass within their pericentric tidal radius (with a time-averaged 25% loss applied in the model), while harassed Sd galaxies lose $\sim 20\%$ of their stars to the [Intracluster Light](../concepts/intracluster-light.md) and 10% of their gas is tidally stripped.[^raw]
- The remaining 90% of the gas ($\gtrsim 10^8 M_\odot$) loses angular momentum to the perturbing galaxies, dark halo, and stellar bar and sinks to the inner few hundred parsecs (the $100\text{–}500\text{ pc}$ simulation resolution), providing sufficient fuel for quasars in subluminous ($0.5\text{–}1.5\text{ mag}$ fainter than $L_*$) cluster host galaxies.[^raw]
- After 3 Gyr of harassment, the model Sd galaxy (initially $10^{11} M_\odot$ within $20\text{ kpc}$ with dark matter:stars:gas ratio $20:5:1$, disk scale length $2.5\text{ kpc}$, scale height $200\text{ pc}$, circular velocity $\sim 160\text{ km s}^{-1}$ corresponding to $\sim L_*/5$, and similar runs at $\sim 110\text{ km s}^{-1}$) evolves into a prolate dE/dSph remnant supported equally by random motions and rotation, with photometric axes tilted relative to the initial disk plane.[^raw]

## Key Equations & Formalism
- Assigned mass of perturbing cluster galaxies as a function of pericentric radius and luminosity:
  $$M_{\rm gal} \sim 2.8 \times 10^{11} \left(\frac{r_{\rm peri}}{150\text{ kpc}}\right) \left(\frac{L}{L_*}\right)^{3/4} M_\odot$$
  where $r_{\rm peri}$ is the orbital pericentric distance and $L_*$ is the characteristic break in the Schechter galaxy luminosity function.[^raw]
- Resulting mass-to-light ratio of perturbing cluster galaxies:
  $$\frac{M}{L} = 44\, h^2 \left(\frac{r_{\rm peri}}{100\text{ kpc}}\right) \left(\frac{L}{L_*}\right)^{-1/4}$$
  where $h = H_0 / (100\text{ km s}^{-1}\text{ Mpc}^{-1})$, yielding modest dark matter halos compared to the $12 h M_\odot / L_\odot$ measured in the luminous parts of elliptical galaxies.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $h$ | Dimensionless Hubble constant | $H_0 / (100\text{ km s}^{-1}\text{ Mpc}^{-1})$ |
| $L_*$ | Characteristic break in the Schechter luminosity function | $L_\odot$ |
| $r_{\rm peri}$ | Orbital pericentric distance in the cluster | $\text{kpc}$ |
| $M/L$ | Galaxy mass-to-light ratio | $M_\odot / L_\odot$ |
| $Q$ | Toomre disk stability parameter | dimensionless ($Q = 1.5$ initially) |
| $m_b$ | Surface brightness in the $b$ band | $\text{mag arcsec}^{-2}$ |
| $v_{\rm c}$ | Disk circular velocity | $\text{km s}^{-1}$ |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — imaging of intermediate-redshift clusters (CL0939 at $z = 0.41$, CL1447) and low-redshift quasar host galaxies.[^raw]
- **Smoothed Particle Hydrodynamics (SPH) / N-body Cluster Simulation** (`entities/sph-nbody-cluster`, candidate) — $100\text{–}500\text{ pc}$ resolution simulations evolving gas, stars, and dark matter in a model Sd galaxy orbiting a fixed analytic Coma-like cluster potential plus 950 Schechter-sampled cluster galaxies.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — space telescope providing resolved morphologies of $z \sim 0.4$ cluster spirals and quasar hosts.[^raw]
- **Coma Cluster** (`entities/coma-cluster`, candidate) — nearby ($z = 0.023$) rich cluster used as the observational benchmark and mass model ($7 \times 10^{14} h^{-1} M_\odot$).[^raw]
- **CL0939** (`entities/cl0939`, candidate) — rich cluster at $z = 0.41$ imaged with HST showing disturbed and ring-like spiral galaxies.[^raw]
- **CL1447** (`entities/cl1447`, candidate) — Butcher-Oemler cluster imaged with HST showing a disturbed spiral galaxy.[^raw]
- **Virgo Cluster / NGC 4438** (`entities/virgo-cluster`, candidate) — nearby cluster containing the tidally disturbed spiral NGC 4438.[^raw]

## Concepts Covered
- **Galaxy Harassment** (`concepts/galaxy-harassment`, candidate) — primary physical mechanism proposed and simulated in this paper: cumulative high-speed close encounters driving morphological transformation, starbursts, tidal debris, and quasar fueling.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — rapid evolution of cluster galaxy populations from bulgeless Sd spirals at $z \sim 0.4$ to dE/S0 galaxies at $z \sim 0$.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — stellar tidal debris arcs and diffuse intracluster stars ($\sim 20\%$ of stars lost from model Sd galaxies over 5 Gyr).[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — contrasted with galaxy harassment as a mechanism that operates efficiently only near the cluster center.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — transformation of star-forming cluster spirals into quiescent dwarf ellipticals following gas inflow and stripping.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Schechter luminosity function used to populate cluster perturber galaxies and characterize the faint ($> 2\text{ mag}$ below $L_*$) dwarf population.[^raw]

## Limitations & Caveats
- The smooth background cluster mass is represented by a fixed analytic potential rather than a live cosmological N-body cluster halo.[^raw]
- The harassed model galaxies are placed on conservative orbits with apocenter-to-pericenter ratio $2:1$ ($600\text{ kpc}$ to $300\text{ kpc}$), whereas typical cluster galaxies in the model have apo/peri ratios $> 10:1$, which underestimates the strength of harassment.[^raw]
- Gas inflow into the nucleus is tracked only down to the $100\text{–}500\text{ pc}$ spatial resolution of the SPH simulation rather than resolving accretion onto a central supermassive black hole.[^raw]
- Evolution is chaotic because it is dominated by a few ($\lesssim 5$) strong encounters with galaxies brighter than $\sim L_*$, leading to wide scatter from negligible stripping to complete disruption.[^raw]

## Key Figures
- `article1a.jpg` — extracted figure file from the raw source directory (paper text describes Figure 1 comparing Coma at $z = 0.023$ with HST imaging of CL0939 at $z = 0.41$, Figure 2 showing the model Sd galaxy components and rotation curve, Figure 3 comparing simulated harassed morphologies at 0–3 Gyr with HST and Coma observations, and Figure 4 showing stellar tidal debris after 4 Gyr down to $m_b < 30\text{ mag arcsec}^{-2}$).[^raw]
- `article1b.jpg` — extracted figure file from the raw source directory.[^raw]

[^raw]: Moore, Ben (1996). "Galaxy harassment and the evolution of clusters of galaxies." 1996Natur.379..613M.
