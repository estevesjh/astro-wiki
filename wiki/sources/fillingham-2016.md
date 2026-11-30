---
type: Source
title: "Under pressure: quenching star formation in low-mass satellite galaxies via stripping"
description: "Analytic calculations using observed HI profiles of 66 field dwarfs show that ram-pressure and turbulent viscous stripping reproduce the ~10^8-10^9 M_sun satellite quenching transition, but require a clumpy host CGM (or feedback) to quench ~90% of low-mass Local Group satellites."
tags: ["galaxy-evolution", "galaxy-quenching", "ram-pressure-stripping"]
aliases: ["2016MNRAS.463.1916F", "1606.07810"]
bibcode: "2016MNRAS.463.1916F"
arxiv: "1606.07810"
doi: "10.1093/mnras/stw2131"
year: 2016
first_author: "Fillingham, Sean P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.463.1916F"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.463.1916F"
    title: "Under pressure: quenching star formation in low-mass satellite galaxies via stripping"
    author: "human:fillingham"
    last_modified: "2016-01-01T00:00:00Z"
---

# Fillingham (2016): Under pressure: quenching star formation in low-mass satellite galaxies via stripping

## Summary
This paper investigates whether ram-pressure stripping and turbulent viscous stripping can explain the sharp increase in environmental quenching efficiency observed for low-mass satellite galaxies ($M_* \lesssim 10^8\,M_\odot$) in Milky Way-like host halos.[^raw] Whereas intermediate- and high-mass satellites ($M_* \gtrsim 10^8\,M_\odot$) in [SDSS](../entities/sdss.md) quench slowly over $\sim 3\text{--}7\,\mathrm{Gyr}$ via starvation, low-mass satellites in the Local Group quench within $\sim 1\text{--}2\,\mathrm{Gyr}$ of infall, pointing to a transition from a slow starvation mode to a rapid stripping mode.[^raw]

To test this scenario, the authors apply analytic models of instantaneous ram-pressure stripping and continuous Kelvin-Helmholtz turbulent viscous stripping to observed $\mathrm{H\,\textsc{i}}$ surface density profiles (scaled by $1.36$ for helium) for $66$ nearby star-forming field dwarf galaxies from **THINGS** (`entities/things`, candidate), **Little THINGS** (`entities/little-things`, candidate), and **SHIELD** (`entities/shield`, candidate), spanning $M_* \sim 10^6\text{--}10^{11}\,M_\odot$.[^raw] Host environment parameters are anchored to Local Group circumgalactic medium (CGM) observations ($n_{\rm halo} = 10^{-3.5}\,\mathrm{cm^{-3}}$) and subhalo kinematics from the $48$-halo **ELVIS** (`entities/elvis`, candidate) simulation suite ($V_{\rm sat} = 300\,\mathrm{km\,s^{-1}}$).[^raw]

Across a broad range of host properties, stripping becomes increasingly effective at $M_* \lesssim 10^{8\text{--}9}\,M_\odot$, reproducing the observed critical mass scale $M_{\rm crit}$.[^raw] However, a smooth host CGM at the fiducial density strips only $\lesssim 40\text{--}60\%$ of the cold gas reservoir on average and quenches $\sim 60\%$ of low-mass infalling satellites, falling short of Local Group observations.[^raw] Incorporating a clumpy host CGM with local overdensities of $\sim 2\text{--}20\times$ the mean ($n_{\rm halo} \sim 10^{-3.25}\text{--}10^{-2.5}\,\mathrm{cm^{-3}}$)—potentially aided by cored satellite dark matter profiles and stellar feedback—increases the quenched fraction to $\sim 90\%$ and matches the observed $\mathrm{H\,\textsc{i}}$ limits of Local Group dwarf spheroidals.[^raw]

## Key Claims & Measurements
- **Transition mass scale:** Ram-pressure and turbulent viscous stripping become increasingly effective below $M_* \lesssim 10^{8\text{--}9}\,M_\odot$, reproducing the critical satellite stellar mass scale ($M_{\rm crit} \sim 10^8\,M_\odot$) where quenching timescales drop from $\sim 3\text{--}7\,\mathrm{Gyr}$ to $\sim 1\text{--}2\,\mathrm{Gyr}$; the authors predict that $M_{\rm crit}$ increases with host halo mass.[^raw]
- **ELVIS subhalo velocities:** In the **ELVIS** (`entities/elvis`, candidate) suite ($48$ Milky Way-like halos; $M_{\rm halo} = 10^{9.7}\text{--}10^{11.2}\,M_\odot$ subhalos corresponding to $M_* = 10^6\text{--}10^9\,M_\odot$), mean subhalo velocities relative to the host are $183\,\mathrm{km\,s^{-1}}$ at $R_{\rm vir}$, $237\,\mathrm{km\,s^{-1}}$ at $0.5\,R_{\rm vir}$, and $318\,\mathrm{km\,s^{-1}}$ at $R_{\rm peri}$, motivating a fiducial $V_{\rm sat} = 300\,\mathrm{km\,s^{-1}}$.[^raw]
- **Smooth CGM insufficiency:** For a smooth host halo with $n_{\rm halo} = 10^{-3.5}\,\mathrm{cm^{-3}}$ ($\mu = 1$) and $V_{\rm sat} = 300\,\mathrm{km\,s^{-1}}$, infalling satellites lose only $\lesssim 40\text{--}60\%$ of their cold gas reservoir on average, quenching $\sim 60\%$ of low-mass satellites—insufficient to match Local Group dwarf spheroidals.[^raw]
- **Clumpy CGM requirement:** A clumpy host CGM with $n_{\rm halo} \sim 10^{-3.25}\text{--}10^{-2.5}\,\mathrm{cm^{-3}}$ ($\sim 2\text{--}20\times$ the fiducial mean density) quenches $\sim 90\%$ of low-mass infalling satellites and reproduces Local Group dwarf spheroidal gas-fraction limits; the most gas-rich/concentrated systems require $10\text{--}20\times$ the fiducial density ($n_{\rm halo} = 10^{-2.5}\text{--}10^{-2.2}\,\mathrm{cm^{-3}}$).[^raw]
- **Dark matter profile sensitivity:** Adopting less-concentrated (cored) dark matter halo profiles for low-mass dwarfs increases stripped gas fractions by $\gtrsim 10\%$ relative to the fiducial mass model.[^raw]
- **Required CGM radial extent:** Because $\sim 25\%$ of ELVIS subhalos accreted at $0.15 < z_{\rm infall} < 3$ have first pericenter at $0.5 < R/R_{\rm vir} < 1$, quenching all low-mass satellites within $\sim 2\,\mathrm{Gyr}$ requires a relatively cored CGM extending to $\sim 0.5\,R_{\rm vir}$ ($\sim 150\,\mathrm{kpc}$) at $n_{\rm halo} \gtrsim 10^{-3.5}\,\mathrm{cm^{-3}}$.[^raw]

## Key Equations & Formalism
- **Ram-pressure stripping condition:**
  $$P_{\rm ram} \sim \rho_{\rm halo} V_{\rm sat}^{2} > \Sigma_{\rm gas}(r) \frac{G \, M(r)}{r^2} \sim P_{\rm restore}$$
  where $\rho_{\rm halo} = \mu n_{\rm halo} m_{\rm H\,\textsc{i}}$ (with $\mu = 1$) is the host CGM mass density, $V_{\rm sat}$ is the satellite velocity relative to the host gas, $\Sigma_{\rm gas}(r)$ is the cold gas surface density, and $M(r)$ is the total satellite mass interior to radius $r$. Stripping occurs beyond the innermost radius $R_{\rm strip}$ where this inequality holds.[^raw]
- **Turbulent viscous (Kelvin-Helmholtz) instability criterion:**
  $$\rho_{\rm halo} V_{\rm sat}^{2} > \frac{G \, M_{0} \, \bar{\rho}_{\rm gas}}{2 \pi \, R_{\rm ISM}}$$
  derived from $k > g (\rho_{\rm gas}^2 - \rho_{\rm halo}^2) / (\rho_{\rm gas} \rho_{\rm halo} V_{\rm sat}^2)$ assuming dominant wavelength $k = 2\pi / R_{\rm ISM}$ and $\rho_{\rm halo} \ll \rho_{\rm gas}$, where $R_{\rm ISM}$ is the cold gas radius, $\bar{\rho}_{\rm gas}$ is the mean ISM density inside $R_{\rm ISM}$, and $M_0$ is the total restoring mass inside $R_{\rm ISM}$.[^raw]
- **Turbulent viscous mass-loss rate:**
  $$\dot{M} \approx 20 \, \left(\frac{R_{\rm ISM}}{20 \, {\rm kpc}}\right)^{2} \left(\frac{n_{\rm halo}}{10^{-3} \, {\rm cm}^{-3}}\right) \left(\frac{V_{\rm sat}}{1000 \, {\rm km} \, {\rm s}^{-1}}\right) \frac{M_\odot}{{\rm yr}}$$
  adopted from Roediger & Hensler (2005) to compute continuous ISM mass removal when the Kelvin-Helmholtz instability criterion is satisfied.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Satellite galaxy stellar mass | $M_\odot$ |
| $M_{\rm halo}$ | Dark matter halo mass | $M_\odot$ |
| $P_{\rm ram}$ | Ram pressure exerted by host CGM | $\rho_{\rm halo} V_{\rm sat}^2$ |
| $P_{\rm restore}$ | Satellite gravitational restoring pressure | $\Sigma_{\rm gas}(r) G M(r) / r^2$ |
| $\rho_{\rm halo}$ | Host CGM mass density | $\mu n_{\rm halo} m_{\rm H\,\textsc{i}}$, $\mu = 1$ |
| $n_{\rm halo}$ | Host CGM number density | $\mathrm{cm^{-3}}$ (fiducial $10^{-3.5}$) |
| $V_{\rm sat}$ | Satellite velocity relative to host halo gas | $\mathrm{km\,s^{-1}}$ (fiducial $300$) |
| $\Sigma_{\rm gas}(r)$ | Cold gas surface density profile | $\mathrm{H\,\textsc{i}}$ scaled by $1.36$ for He |
| $M(r)$ | Total satellite mass interior to radius $r$ | $M_\odot$ |
| $R_{\rm strip}$ | Innermost radius where $P_{\rm ram} > P_{\rm restore}$ | $\mathrm{kpc}$ |
| $R_{\rm ISM}$ | Outer radius of the satellite cold ISM | $\mathrm{kpc}$ |
| $\bar{\rho}_{\rm gas}$ | Average ISM density inside $R_{\rm ISM}$ | mass per unit volume |
| $\dot{M}$ | Turbulent viscous gas mass-loss rate | $M_\odot\,\mathrm{yr^{-1}}$ |
| $M_{\rm crit}$ | Critical stellar mass transitioning from starvation to stripping | $M_\odot$ ($\sim 10^8$) |

## Data, Mocks & Tools Used
- **THINGS** (`entities/things`, candidate) — $\mathrm{H\,\textsc{i}}$ surface density profiles and **Spitzer** (`entities/spitzer.md`) $3.6\,\mu\mathrm{m}$ stellar masses for nearby field galaxies.[^raw]
- **Little THINGS** (`entities/little-things`, candidate) — $\mathrm{H\,\textsc{i}}$ surface density profiles and $V$-band-derived stellar masses for nearby dwarf galaxies.[^raw]
- **SHIELD** (`entities/shield`, candidate) — $\mathrm{H\,\textsc{i}}$ surface density profiles for $12$ low-mass field dwarfs, cross-checked against [HST](../entities/hst.md) multi-band photometry ($0.37\,\mathrm{dex}$ typical stellar-mass offset).[^raw]
- **ELVIS** (`entities/elvis`, candidate) — $48$ high-resolution dissipationless simulations of Milky Way-like halos ($24$ isolated, $12$ Local Group pairs; particle mass $1.9 \times 10^5\,M_\odot$, $\epsilon = 141\,\mathrm{pc}$) used to sample subhalo infall, $0.5\,R_{\rm vir}$, and pericentric velocities.[^raw]
- [Astropy](../entities/astropy.md) — Core Python astronomy package used for data analysis alongside NumPy, SciPy, iPython, and matplotlib.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of intermediate/high-mass satellite quenching timescale constraints ($\sim 3\text{--}7\,\mathrm{Gyr}$).
- [Spitzer](../entities/spitzer.md) — $3.6\,\mu\mathrm{m}$ imaging used for THINGS stellar mass estimates.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Multi-band photometry benchmark for SHIELD stellar masses.
- **ELVIS** (`entities/elvis`, candidate) — Local Group $N$-body simulation suite providing subhalo orbital velocities and pericenter distributions.
- **THINGS** (`entities/things`, candidate) — Nearby galaxy $\mathrm{H\,\textsc{i}}$ survey.
- **Little THINGS** (`entities/little-things`, candidate) — Dwarf galaxy $\mathrm{H\,\textsc{i}}$ survey.
- **SHIELD** (`entities/shield`, candidate) — Survey of $\mathrm{H\,\textsc{i}}$ in Extremely Low-mass Dwarfs.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of star formation in satellites, transitioning from starvation ($M_* \gtrsim 10^8\,M_\odot$) to stripping ($M_* \lesssim 10^8\,M_\odot$).
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Removal of cold ISM when host CGM ram pressure $\rho_{\rm halo} V_{\rm sat}^2$ exceeds gravitational restoring pressure.
- **Turbulent Viscous Stripping** (`concepts/turbulent-viscous-stripping`, candidate) — Continuous ISM removal driven by Kelvin-Helmholtz instabilities at the ISM–CGM interface.
- **Circumgalactic Medium** (`concepts/circumgalactic-medium`, candidate) — Multi-phase host halo gas whose density ($n_{\rm halo}$), clumpiness, and radial extent ($\sim 0.5\,R_{\rm vir}$) govern stripping efficiency.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova and radiation-pressure feedback (including ram-pressure-triggered starbursts) that can puff up satellite gas and lower restoring pressure.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Contrast between morphological evolution in massive clusters/groups versus minimal structural change in Milky Way-mass satellites.

## Limitations & Caveats
- The analytic framework assumes spherical satellite mass profiles and a spatially uniform, non-radial host CGM density without modeling a radial CGM profile explicitly.[^raw]
- Field dwarf $\mathrm{H\,\textsc{i}}$ profiles at $z \sim 0$ are used as proxies for satellites accreted at $z \sim 0.5\text{--}1$.[^raw]
- Fiducial satellite dark matter profiles may overestimate central concentration; cored dark matter halos increase stripped fractions by $\gtrsim 10\%$.[^raw]
- Baryonic feedback from ram-pressure-induced star formation bursts and pre-infall dwarf–dwarf tidal interactions are not included in the analytic stripping calculation and require high-resolution hydrodynamic simulations to quantify.[^raw]
- Stellar masses for Little THINGS and SHIELD assume $M/L_V = 1$, which differs from [HST](../entities/hst.md) SED-fit masses by a typical $0.37\,\mathrm{dex}$ offset, though the authors note stellar-mass uncertainties have little impact on the results.[^raw]

## Key Figures
- `f1.png` — Distribution of subhalo velocities relative to their parent halo in the ELVIS suite at infall ($R_{\rm vir}$), $0.5\,R_{\rm vir}$, and pericenter, motivating $V_{\rm sat} = 300\,\mathrm{km\,s^{-1}}$.[^raw]
- `f2.png` — Observed $\mathrm{H\,\textsc{i}}$ surface density profiles for the $66$ nearby field galaxies from THINGS, Little THINGS, and SHIELD, color-coded by stellar mass.[^raw]
- `f3.pdf` — Present in the raw directory (figure caption not included in the provided text excerpt).
- `f4.pdf` — Present in the raw directory (figure caption not included in the provided text excerpt).
- `f5.pdf` — Present in the raw directory (figure caption not included in the provided text excerpt).
- `f6.pdf` — Present in the raw directory (figure caption not included in the provided text excerpt).
- `f7.pdf` — Present in the raw directory (figure caption not included in the provided text excerpt).
- `f8.pdf` — Satellite quenching timescale versus satellite stellar mass across host halo mass bins ($10^{12\text{--}15}\,M_\odot$), illustrating the transition from starvation to stripping below $M_{\rm crit} \sim 10^8\,M_\odot$.[^raw]

[^raw]: Fillingham, Sean P. (2016). "Under pressure: quenching star formation in low-mass satellite galaxies via stripping." 2016MNRAS.463.1916F.
