---
type: Source
title: "Gas Stripping in Simulated Galaxies with a Multiphase Interstellar Medium"
description: "High-resolution 3D adaptive mesh refinement simulations with radiative cooling showing how a clumpy, multiphase ISM alters ram pressure stripping timescales, disk morphology, and dense cloud survival."
tags: ["galaxy-evolution", "ram-pressure-stripping", "multiphase-ism"]
aliases: ["2009ApJ...694..789T", "0901.2115"]
bibcode: "2009ApJ...694..789T"
arxiv: "0901.2115"
doi: "10.1088/0004-637X/694/2/789"
year: 2009
first_author: "Tonnesen, Stephanie"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...694..789T"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...694..789T"
    title: "Gas Stripping in Simulated Galaxies with a Multiphase Interstellar Medium"
    author: "human:tonnesen"
    last_modified: "2009-01-01T00:00:00Z"
---

# Tonnesen (2009): Gas Stripping in Simulated Galaxies with a Multiphase Interstellar Medium

## Summary

This paper investigates how a clumpy, multiphase interstellar medium (ISM) affects face-on ram pressure stripping in spiral galaxies moving through an intracluster medium (ICM). Using three-dimensional adaptive mesh refinement (AMR) hydrodynamical simulations with the **Enzo** code at 40 pc peak resolution and radiative cooling down to $8{,}000\text{ K}$ (using the Sarazin & White 1987 cooling curve), the authors self-consistently form dense clouds spanning six orders of magnitude in gas density within a massive spiral galaxy ($v_{\rm rot} = 200\text{ km s}^{-1}$) embedded in a static stellar and dark matter potential. They compare nine primary runs across three ram pressure strengths ($P_{\rm ram} = 6.4 \times 10^{-12}$, $1 \times 10^{-12}$, and $6.4 \times 10^{-13}\text{ dynes cm}^{-2}$) with radiative cooling on (`RC`), radiative cooling off (`NC`), and static no-wind controls (`RCNW`).[^raw]

While the total amount of gas mass lost is similar with and without radiative cooling, the stripping physics and resulting disk morphology differ substantially. In the multiphase runs, the ICM wind punches holes through low-density regions at all radii, stripping diffuse gas rapidly and truncating the disk to a significantly smaller radius than in non-cooling runs. Dense clouds that survive the initial wind onslaught lose angular momentum via interaction with the non-rotating ICM and drift inward toward the galactic center, where they are shielded from further stripping and continuous Kelvin-Helmholtz mass loss effectively ceases.[^raw]

The authors also find that ram pressure strength regulates the dense gas budget in opposite ways depending on regime: strong ram pressure removes diffuse gas even from the inner disk, reducing the fuel available to form high-density clouds, whereas weak ram pressure strips less diffuse gas and compresses the remaining ISM into more high-density gas. Resolution and cooling-floor tests (80 pc, 20 pc, and a $300\text{ K}$ floor) demonstrate that cloud formation and fragmentation are sensitive to both spatial resolution and the minimum cooling temperature when small-scale feedback, magnetic fields, and cosmic rays are omitted.[^raw]

## Key Claims & Measurements

- **Simulation box and resolution:** The simulation volume is $311\text{ kpc}$ on a side with a coarsest grid of $2.5\text{ kpc}$, 6 AMR refinement levels reaching $40\text{ pc}$ in radiative cooling runs (5 levels in non-cooling runs), and baryon-mass refinement triggered at an overdensity of $51.2$.[^raw]
- **Galaxy mass model:** The modeled spiral galaxy has a flat rotation curve of $200\text{ km s}^{-1}$, a Plummer-Kuzmin stellar disk of $M_* = 1 \times 10^{11}\ M_\odot$ ($a_* = 4\text{ kpc}$, $b_* = 0.25\text{ kpc}$), a Hernquist stellar bulge of $M_{\rm bulge} = 1 \times 10^{10}\ M_\odot$ ($r_{\rm bulge} = 0.4\text{ kpc}$), a Burkert dark matter halo ($r_{\rm DM} = 23\text{ kpc}$, $\rho_{\rm DM} = 3.8 \times 10^{-25}\text{ g cm}^{-3}$), and an initial gas disk mass of $M_{\rm gas} = 1 \times 10^{10}\ M_\odot$.[^raw]
- **ICM wind regimes:** Three face-on ram pressure cases are simulated: high (`PH`: $P_{\rm ram} = 6.4 \times 10^{-12}\text{ dynes cm}^{-2}$, $\rho_{\rm ICM} = 3.20 \times 10^{-28}\text{ g cm}^{-3}$, $T_{\rm ICM} = 4.01 \times 10^7\text{ K}$, $v_{\rm ICM} = 1413.5\text{ km s}^{-1}$), medium (`PM`: $P_{\rm ram} = 1 \times 10^{-12}\text{ dynes cm}^{-2}$, $\rho_{\rm ICM} = 9.15 \times 10^{-29}\text{ g cm}^{-3}$, $T_{\rm ICM} = 2.52 \times 10^7\text{ K}$, $v_{\rm ICM} = 1045.4\text{ km s}^{-1}$), and low (`PL`: $P_{\rm ram} = 6.4 \times 10^{-13}\text{ dynes cm}^{-2}$, $\rho_{\rm ICM} = 5.18 \times 10^{-29}\text{ g cm}^{-3}$, $T_{\rm ICM} = 2.19 \times 10^7\text{ K}$, $v_{\rm ICM} = 1111.7\text{ km s}^{-1}$).[^raw]
- **Comparable total mass loss, faster stripping, smaller radius:** Total gas mass loss is similar between `RC` and `NC` runs, but `RC` disks are stripped over a shorter timescale and truncated to a significantly smaller radius (even after accounting for angular momentum loss to the ICM), because ICM gas streams through holes in the multiphase disk while surviving dense clouds lose angular momentum and settle inward.[^raw]
- **Cessation of continuous stripping in multiphase disks:** Gas loss in `RC` runs stalls after the initial stripping phase, whereas `NC` runs continue losing gas throughout the simulation via Kelvin-Helmholtz stripping acting on the coherent disk.[^raw]
- **Opposing high-density gas trends with ram pressure:** Strong ram pressure reduces gas mass at all densities (including the highest densities) by stripping low-density gas from the inner disk, while weaker ram pressure compresses disk gas and produces more high-density gas.[^raw]
- **Resolution dependence (80 pc vs. 40 pc vs. 20 pc):** At $80\text{ pc}$, dense molecular-density clouds and low-density holes fail to form, slowing initial stripping and allowing continuous stripping to persist. At $20\text{ pc}$ after $160\text{ Myr}$, maximum surface density more than doubles relative to $40\text{ pc}$, over $25\%$ of total gas exceeds $\rho = 10^{-20}\text{ g cm}^{-3}$ (growing at $40\ M_\odot\text{ yr}^{-1}$), and $5 \times 10^8\ M_\odot$ reaches $\rho > 10^{-19}\text{ g cm}^{-3}$ ($n > 10^5\text{ cm}^{-3}$).[^raw]
- **Cooling floor dependence ($8{,}000\text{ K}$ vs. $300\text{ K}$):** Lowering the cooling floor to $300\text{ K}$ in the high ram pressure run (`PHRCW` comparison) increases disk fragmentation, slows initial stripping, eliminates gas fallback, and results in greater total gas loss via prolonged ablation of dense clouds at larger radii.[^raw]

## Key Equations & Formalism

- **Softened exponential gas disk density profile:**
  $$\rho(R,z) = \frac{M_{\rm gas}} {2\pi a^2_{\rm gas}b_{\rm gas}}0.5^2 {\rm sech} \left( \frac{R}{a_{\rm gas}}\right) {\rm sech} \left( \frac{|z|}{b_{\rm gas}}\right)$$
  where $M_{\rm gas}$ is the total gas disk mass, $a_{\rm gas}$ is the radial scale length ($7\text{ kpc}$ for `RC`, $6.5\text{ kpc}$ for `NC`), and $b_{\rm gas} = 0.4\text{ kpc}$ is the vertical scale height; for $20\text{ kpc} < R \leq 26(21)\text{ kpc}$, the profile is smoothly truncated by multiplying by $0.5\left(1 + \cos(\pi (R - 20\text{ kpc})/26(21)\text{ kpc})\right)$.[^raw]

- **Gunn & Gott (1972) ram pressure stripping criterion:**
  $$\rho v^2 = 2 \pi G \Sigma_{\rm star} \Sigma_{\rm gas}$$
  defining the analytic stripping radius where the ICM ram pressure ($\rho v^2$) balances the galaxy's gravitational restoring force per unit area from the stellar and gas surface densities ($\Sigma_{\rm star}$, $\Sigma_{\rm gas}$).[^raw]

- **Continuous Kelvin-Helmholtz stripping mass-loss rate (Nulsen 1982; Roediger & Brüggen 2007):**
  $$\dot{M}_{\rm KH} = 0.5\pi R^2 \rho_{\rm ICM}v_{\rm gal}$$
  where $R$ is the instantaneous gas disk radius, $\rho_{\rm ICM}$ is the ICM mass density, and $v_{\rm gal}$ is the galaxy's velocity relative to the ICM.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Stellar disk mass | $1 \times 10^{11}\ M_\odot$ |
| $a_*$ | Stellar disk radial scale length | $4\text{ kpc}$ |
| $b_*$ | Stellar disk vertical scale height | $0.25\text{ kpc}$ |
| $M_{\rm bulge}$ | Stellar bulge mass | $1 \times 10^{10}\ M_\odot$ |
| $r_{\rm bulge}$ | Stellar bulge scale radius | $0.4\text{ kpc}$ |
| $r_{\rm DM}$ | Burkert dark matter halo scale radius | $23\text{ kpc}$ |
| $\rho_{\rm DM}$ | Dark matter halo central density | $3.8 \times 10^{-25}\text{ g cm}^{-3}$ |
| $M_{\rm gas}$ | Initial gas disk mass | $1 \times 10^{10}\ M_\odot$ |
| $a_{\rm gas}$ | Gas disk radial scale length | $7\text{ kpc}$ (RC) / $6.5\text{ kpc}$ (NC) |
| $b_{\rm gas}$ | Gas disk vertical scale height | $0.4\text{ kpc}$ |
| $P_{\rm ram}$ | ICM ram pressure ($\rho v_{\rm ICM}^2$) | $\text{dynes cm}^{-2}$ |
| $\rho_{\rm ICM}$ | ICM mass density | $\text{g cm}^{-3}$ |
| $v_{\rm ICM}$ | ICM wind velocity | $\text{km s}^{-1}$ |
| $\dot{M}_{\rm KH}$ | Kelvin-Helmholtz continuous mass-loss rate | $M_\odot\text{ yr}^{-1}$ |

## Data, Mocks & Tools Used

- **Enzo** (`entities/enzo`, candidate) — Three-dimensional adaptive mesh refinement (AMR) hydrodynamics code used to simulate the gas disk with self-gravity and radiative cooling inside a static stellar and dark matter potential.[^raw]

## Entities Mentioned

- **Enzo** (`entities/enzo`, candidate) — AMR hydrodynamics simulation code used for all nine primary runs plus resolution and cooling-floor comparison tests.[^raw]

## Concepts Covered

- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Primary physical mechanism investigated via face-on ICM wind simulations across three ram pressure strengths and multiphase/single-phase ISM setups.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Observational motivation linking cluster environments and ram pressure gas removal to the transformation of spirals into S0/early-type galaxies.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental gas removal and compression-driven star formation pathways in cluster galaxies.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Omitted small-scale physics (supernova feedback, star formation) noted as a key limitation regulating cloud collapse and density.[^raw]

## Limitations & Caveats

- **Omitted ISM physics:** The simulations do not include star formation, supernova feedback, magnetic fields, or cosmic rays, all of which would inject energy or effective pressure into the ISM and hinder unphysical runaway collapse at high resolution.[^raw]
- **Resolution dependence with cooling:** While non-cooling runs are insensitive to resolution, radiative cooling runs depend strongly on cell size; at $20\text{ pc}$ resolution, cloud radii track the minimum cell size and gas collapses to unphysically high densities without feedback, whereas at $80\text{ pc}$ dense clouds fail to form.[^raw]
- **Cooling floor sensitivity:** Adopting a $300\text{ K}$ cooling floor instead of $8{,}000\text{ K}$ increases disk fragmentation, reduces Jeans-length resolution, and alters both the stripping timescale and total gas mass lost.[^raw]
- **Idealized geometry and potential:** All wind runs use a strictly face-on constant ICM inflow (chosen to maximize the visibility of disk density fluctuations) and a fixed analytic stellar and dark matter potential rather than live particles.[^raw]

## Key Figures

- `f1.eps` — ICM density versus galaxy-ICM relative velocity comparing cluster galaxies from Tonnesen, Bryan & van Gorkom (2007), the three simulation mean values, and Roediger & Brüggen (2006), with lines of constant ram pressure ($10^{-11}$, $10^{-12}$, and $10^{-13}\text{ dynes cm}^{-2}$).[^raw]
- `f2.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3a.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3b.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3c.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3d.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3e.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3f.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3g.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f3h.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f4a.eps` — Raw figure from the paper (caption not included in the provided text excerpt).[^raw]
- `f10.eps` — Gas mass at different densities within the galaxy cylinder for the strong ICM wind case at high ($40\text{ pc}$) and low ($80\text{ pc}$) resolution.[^raw]
- `f11.eps` — Comparison of gas stripping evolution between `PHRCW` ($8{,}000\text{ K}$ floor) and the $300\text{ K}$ cooling-floor run (wind hits at $190\text{ Myr}$).[^raw]
- `f12a.eps` — Tilted view of the high ram pressure case with radiative cooling to $8{,}000\text{ K}$, $150\text{ Myr}$ after the wind hits the galaxy.[^raw]
- `f12b.eps` — Tilted view of the high ram pressure case with radiative cooling to $300\text{ K}$, $150\text{ Myr}$ after the wind hits the galaxy, showing more surviving high-density clouds in the disk outskirts.[^raw]

[^raw]: Tonnesen, Stephanie (2009). "Gas Stripping in Simulated Galaxies with a Multiphase Interstellar Medium." 2009ApJ...694..789T.
