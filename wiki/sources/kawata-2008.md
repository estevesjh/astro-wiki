---
type: Source
title: "Strangulation in Galaxy Groups"
description: "Cosmological chemodynamical simulation demonstrating that ram-pressure stripping of hot halo gas (strangulation) quenches star formation in disk galaxies even in low-mass galaxy groups."
tags: ["galaxy-evolution", "galaxy-groups", "strangulation"]
aliases: ["2008ApJ...672L.103K", "0707.3814"]
bibcode: "2008ApJ...672L.103K"
arxiv: "0707.3814"
doi: "10.1086/526544"
year: 2008
first_author: "Kawata, Daisuke"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008ApJ...672L.103K"
sources:
  - id: "raw"
    resource: "../../raw/2008ApJ...672L.103K"
    title: "Strangulation in Galaxy Groups"
    author: "human:kawata"
    last_modified: "2008-01-01T00:00:00Z"
---

# Kawata (2008): Strangulation in Galaxy Groups

## Summary

Kawata & Mulchaey (2008) use a self-consistent cosmological chemodynamical simulation from the Virtual Group Catalog (VGRC) project to investigate how a low-mass galaxy group environment suppresses star formation in an infalling disk galaxy.[^raw] The simulated group has a virial mass of $M_{\rm vir} = 8.1 \times 10^{12}\, M_\odot$ and an X-ray luminosity of $L_X = 8.76 \times 10^{40}\text{ erg s}^{-1}$ at $z = 0$, while the target disk galaxy has $M_{\rm vir} = 3.3 \times 10^{11}\, M_\odot$ and $V_{\rm rot} = 150\text{ km s}^{-1}$ at $z = 0.51$ prior to infall.[^raw]

Tracking the target galaxy on its first passage through the group (entering the virial radius at $z \approx 0.31$, reaching pericenter at $z \sim 0.2$, and exiting beyond the virial radius by $z = 0$), the authors show that ram pressure in this low-mass group is insufficient to strip the cold ($\log T < 4.3$) disk gas, even though a cold gas tail forms at $z = 0.26$.[^raw] However, ram pressure strips $\sim 90\%$ of the hot ($\log T > 4.3$) halo gas over $\sim 1\text{ Gyr}$, cutting off the cooling supply of new cold gas and causing star formation to cease by $z \sim 0.1$ once the existing cold gas is consumed.[^raw] Because the stellar disk remains intact after quenching, the resulting galaxy is morphologically similar to an S0 galaxy, providing a physical mechanism for star formation suppression and galactic conformity in poor groups.[^raw]

## Key Claims & Measurements

- **Simulated group properties at $z = 0$:** Virial mass $M_{\rm vir} = 8.1 \times 10^{12}\, M_\odot$, gas mass $M_{\rm gas,vir} = 6.7 \times 10^{11}\, M_\odot$, dark matter mass $M_{\rm DM,vir} = 6.9 \times 10^{12}\, M_\odot$, stellar mass $M_{\rm star,vir} = 5.6 \times 10^{11}\, M_\odot$, and X-ray luminosity $L_X = 8.76 \times 10^{40}\text{ erg s}^{-1}$ (extrapolated over $0.01\text{--}100\text{ keV}$ within $r_{500} = 244\text{ kpc}$).[^raw]
- **Target galaxy properties at $z = 0.51$:** Virial mass $M_{\rm vir} = 3.3 \times 10^{11}\, M_\odot$, gas mass $M_{\rm gas,vir} = 2.3 \times 10^{10}\, M_\odot$, dark matter mass $M_{\rm DM,vir} = 2.7 \times 10^{11}\, M_\odot$, stellar mass $M_{\rm star,vir} = 3.4 \times 10^{10}\, M_\odot$, and peak gas rotation velocity $V_{\rm rot} = 150\text{ km s}^{-1}$ near $r = 7\text{ kpc}$.[^raw]
- **Hot gas stripping vs. cold gas retention:** Virtually none of the cold gas ($\log T < 4.3$) within $30\text{ kpc}$ escapes the target galaxy, whereas $\sim 90\%$ of the hot gas ($\log T > 4.3$) is stripped starting around $z = 0.26$ over a timescale of $\sim 1\text{ Gyr}$.[^raw]
- **Quenching timeline:** The target galaxy enters the group virial radius around $z = 0.31$, experiences a brief enhancement of star formation near $z \sim 0.26$ (attributed to ram-pressure compression of cold gas), passes pericenter at $z \sim 0.2$, and ceases star formation completely by $z \sim 0.1$ ($\sim 1.7\text{ Gyr}$ after $z = 0.26$).[^raw]
- **Kelvin-Helmholtz instability (KHI) timescale:** At $z = 0.26$ and $r = 10\text{ kpc}$ (where $M_{\rm gas}(<r) = 1.6 \times 10^9\, M_\odot$, $\rho_{\rm IGM} = 2.84 \times 10^{-28}\text{ g cm}^{-3}$, and $v = 416\text{ km s}^{-1}$), the estimated KHI timescale is $\tau_{\rm KH} \sim 2.8\text{ Gyr}$, longer than the $\sim 1.7\text{ Gyr}$ strangulation timescale.[^raw]
- **Morphological outcome:** At $z = 0$, the target galaxy lies outside the group virial radius with zero star formation and an intact stellar disk, resembling an S0 galaxy.[^raw]

## Key Equations & Formalism

- **Ram pressure:**
  $$P_{\rm ram} = \rho_{\rm IGM} v^2$$
  where $\rho_{\rm IGM}$ is the volume-weighted mean hot intra-group medium (IGM) density (measured between $50$ and $100\text{ kpc}$ from the target galaxy) and $v$ is the relative speed of the galaxy with respect to the group.[^raw]
- **Gravitational restoring force per unit area:**
  $$F_{\rm rest} = \sigma_z \left| \frac{\partial \Phi_z}{\partial z} \right|$$
  where $\sigma_z$ is the surface gas density and $\partial \Phi_z / \partial z$ is the restoring gravitational acceleration along the $z$-axis (aligned with the relative velocity vector of the target galaxy), evaluated directly at each gas particle's position without assuming symmetry.[^raw]
- **Kelvin-Helmholtz instability stripping timescale:**
  $$\tau_{\rm KH} = \frac{M_{\rm gas}(<r)}{\pi r^2 \rho_{\rm IGM} v}$$
  where $M_{\rm gas}(<r)$ is the gas mass enclosed within radius $r$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm vir}$ | Virial mass of group or galaxy (Kitayama & Suto 1996 definition) | $M_\odot$ |
| $L_X$ | X-ray luminosity ($0.01\text{--}100\text{ keV}$) within $r_{500}$ | $\text{erg s}^{-1}$ |
| $r_{500}$ | Radius enclosing mean density $500 \rho_{\rm crit}$ at $z=0$ | $\text{kpc}$ |
| $V_{\rm rot}$ | Peak gas rotation velocity near $r = 7\text{ kpc}$ | $\text{km s}^{-1}$ |
| $T$ | Gas temperature; cold ($\log T < 4.3$) vs. hot ($\log T > 4.3$) | $\text{K}$ |
| $P_{\rm ram}$ | Ram pressure exerted by the intra-group medium | $\text{dyn cm}^{-2}$ |
| $\rho_{\rm IGM}$ | Volume-weighted mean hot gas density between $50$ and $100\text{ kpc}$ | $\text{g cm}^{-3}$ |
| $v$ | Relative speed of target galaxy with respect to the group | $\text{km s}^{-1}$ |
| $\sigma_z$ | Gas surface density along the direction of motion $z$ | $\text{g cm}^{-2}$ |
| $\partial \Phi_z / \partial z$ | Gravitational restoring acceleration along $z$ | $\text{cm s}^{-2}$ |
| $\tau_{\rm KH}$ | Kelvin-Helmholtz instability stripping timescale | $\text{Gyr}$ |

## Data, Mocks & Tools Used

- **GCD+** (`entities/gcd-plus`, candidate) — 3D tree $N$-body/SPH galactic chemodynamics code used to run the cosmological group simulation with self-gravity, radiative cooling, star formation, Type Ia/II SN feedback ($3 \times 10^{51}\text{ erg}$ per SN), and non-equilibrium H/He chemistry.[^raw]
- **Virtual Group Catalog (VGRC)** (`entities/vgrc`, candidate) — multi-resolution cosmological simulation campaign of $>30$ galaxy groups ($\Lambda$CDM with $\Omega_0 = 0.24$, $\Lambda_0 = 0.76$, $\Omega_b = 0.042$, $h = 0.73$, $\sigma_8 = 0.74$, $n_s = 0.95$; $1,234,583$ DM particles and $783,424$ gas particles; $m_{\rm gas} = 4.41 \times 10^6\, M_\odot$, $m_{\rm DM} = 2.08 \times 10^7\, M_\odot$).[^raw]
- **LINGER** (`entities/linger`, candidate) & **GRAFIC2** (`entities/grafic2`, candidate) — used to generate multi-resolution cosmological initial conditions starting at $z = 29.7$.[^raw]
- **RECFAST** (`entities/recfast`, candidate) — used to compute initial temperature and hydrogen/helium species fractions at $z = 29.7$.[^raw]

## Entities Mentioned

- [Wilkinson Microwave Anisotropy Probe (WMAP)](../entities/wmap.md) — source of the 3-year $\Lambda$CDM cosmological parameters adopted in the VGRC simulation.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — observations of NGC 2276 in the NGC 2300 group (Rasmussen et al. 2006) supporting hot-gas stripping without cold-gas removal.[^raw]
- **GCD+** (`entities/gcd-plus`, candidate) — primary simulation code.[^raw]
- **Virtual Group Catalog (VGRC)** (`entities/vgrc`, candidate) — simulation suite containing the studied group.[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of star formation in a group disk galaxy via cutoff of hot-gas cooling supply.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — shown to be too weak to strip cold disk gas in this $8.1 \times 10^{12}\, M_\odot$ group, but strong enough to remove $\sim 90\%$ of the hot halo gas.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — S0-like disk remnant produced after strangulation and potential link to galactic conformity in X-ray-bright groups with central ellipticals.[^raw]
- **Strangulation** (`concepts/strangulation`, candidate) — stripping of the hot/warm halo gas reservoir cutting off fresh cold-gas accretion.[^raw]
- **Kelvin-Helmholtz Instability** (`concepts/kelvin-helmholtz-instability`, candidate) — viscous/fluid instability stripping mechanism evaluated via $\tau_{\rm KH}$ and found subdominant to ram-pressure hot-gas stripping here.[^raw]

## Limitations & Caveats

- The study analyzes a single infalling disk galaxy in one relaxed, X-ray-bright group with a dominant central elliptical galaxy; statistical quantification across galaxy masses, orbits, and group dynamical states in the full VGRC is deferred to future work.[^raw]
- Standard SPH can underestimate fluid instabilities such as the Kelvin-Helmholtz instability (Agertz et al. 2007), so the simulation may underestimate total stripped gas mass, although the analytic estimate $\tau_{\rm KH} \sim 2.8\text{ Gyr}$ exceeds the $\sim 1.7\text{ Gyr}$ strangulation timescale.[^raw]
- Supernova feedback is the most uncertain ingredient in galaxy formation simulations; the VGRC adopts a relatively strong feedback model ($3 \times 10^{51}\text{ erg}$ per SN).[^raw]
- The $30\text{ kpc}$ aperture used to track bound vs. escaped gas and the $r = 10\text{ kpc}$ radius for $\tau_{\rm KH}$ are heuristic choices, and the restoring-force comparison at $z = 0.26$ is qualitative because ram pressure varies in space and time.[^raw]

## Key Figures

- `f1.eps` — Evolution of the group dark matter density (top) and face-on/edge-on rest-frame $R$-band stellar images with cold gas surface density contours and relative velocity arrows for the target galaxy from $z = 0.51$ to $z = 0$.[^raw]
- `f2.eps` — Redshift evolution of the target galaxy's galactocentric distance relative to the group virial radius, SFR and net baryon accretion/mass-loss rates within $30\text{ kpc}$, relative speed, and $\rho_{\rm IGM}$, hot gas, and cold gas densities.[^raw]
- `f3.eps` — Restoring force $\sigma_z |\partial \Phi_z / \partial z|$ versus 3D radius at $z = 0.26$ for cold and hot gas particles compared against the estimated ram pressure.[^raw]
- `f4.eps` — Evolution of the mass fractions (hot gas, cold gas, stars, escaped $>30\text{ kpc}$) originating from the hot (top) and cold (bottom) gas particles within $30\text{ kpc}$ at $z = 0.26$.[^raw]

[^raw]: Kawata, Daisuke (2008). "Strangulation in Galaxy Groups." 2008ApJ...672L.103K.
