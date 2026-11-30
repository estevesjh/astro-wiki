---
type: Source
title: "A Universal Density Profile from Hierarchical Clustering"
description: "Demonstrates via high-resolution N-body resimulations across eight cosmologies that equilibrium dark matter halos follow a universal two-parameter NFW density profile whose characteristic density reflects the cosmic density at halo assembly."
tags: ["cosmology", "nfw-profile", "n-body-simulations"]
aliases: ["1997ApJ...490..493N", "astro-ph/9611107"]
bibcode: "1997ApJ...490..493N"
arxiv: "astro-ph/9611107"
doi: "10.1086/304888"
year: 1997
first_author: "Navarro, Julio F."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/1997ApJ...490..493N"
sources:
  - id: "raw"
    resource: "../../raw/1997ApJ...490..493N"
    title: "A Universal Density Profile from Hierarchical Clustering"
    author: "human:navarro"
    last_modified: "1997-01-01T00:00:00Z"
---

# Navarro (1997): A Universal Density Profile from Hierarchical Clustering

## Summary
Navarro, Frenk, and White (1997) use a suite of high-resolution dissipationless $N$-body resimulations to test whether the spherically averaged equilibrium density profiles of dark matter halos depend on halo mass, initial power spectrum, or cosmological parameters ($\Omega_0$, $\Lambda$). Across eight cosmological models—including standard biased CDM, flat $\mathrm{CDM}\Lambda$, and scale-free power-law spectra ($P(k) \propto k^n$) in Einstein-de Sitter and open universes—all relaxed halos are well fit over roughly two decades in radius by the same two-parameter analytic form originally proposed for CDM clusters.[^raw]

In any given cosmology, the two profile parameters—halo mass $M_{200}$ and characteristic dimensionless density $\delta_c$ (equivalently concentration $c = r_{200}/r_s$)—are strongly correlated, with less massive halos exhibiting systematically higher concentrations and characteristic densities than more massive systems. This trend arises because lower-mass halos collapse at higher redshifts, when the mean density of the universe was higher. Defining a halo collapse redshift $z_{\mathrm{coll}}$ via the extended Press-Schechter formalism as the epoch when progenitors of mass $fM$ (with $f = 0.01$) first reach nonlinearity, the authors show that $\delta_c$ is proportional to the cosmic density at $z_{\mathrm{coll}}$ with a nearly universal proportionality constant across all tested cosmologies.[^raw]

## Key Claims & Measurements
- Spherically averaged equilibrium dark matter halo profiles across all tested masses ($0.01\text{--}100\,M_\star$ for CDM; $0.1\text{--}10\,M_\star$ for power-law spectra) and all eight cosmologies are well fit over roughly two decades in radius (from the gravitational softening $h_g = 0.01\,r_{200}$ to $r_{200}$) by the universal NFW profile, steepening smoothly from $r^{-1}$ near the center to $r^{-3}$ at $r \gg r_s$.[^raw]
- Resimulated halos contain $5,000\text{--}10,000$ particles within $r_{200}$ at $z=0$ and are analyzed between $z=0.05$ and $z=0$ at the snapshot closest to virial equilibrium (kinetic-to-potential energy ratio closest to $0.5$ within $r_{200}$).[^raw]
- For collapsed mass fraction $f = 0.01$, the characteristic density scales as $\delta_c(M, z_0) \sim 3 \times 10^3\,\Omega(z_0)\,[(1+z_{\mathrm{coll}})/(1+z_0)]^3$, with fitted normalization constants $C(f=0.01) = 3.41 \times 10^3$ (SCDM and $\mathrm{CDM}\Lambda$), $3.15 \times 10^3$ ($n=-1.5$), $2.50 \times 10^3$ ($n=-1.0$), $2.81 \times 10^3$ ($n=-0.5$), and $4.00 \times 10^3$ ($n=0.0$).[^raw]
- Circular velocity curves rise near the center, peak at $V_{\max}$ at radius $x_{\max} = r/r_{200} \sim 2/c$, and decline toward $r_{200}$; unlike the Hernquist (1990) profile (which asymptotes to $r^{-4}$ and underestimates $V_c$ near $r_{200}$, especially at low masses), the NFW profile matches $V_c(r)$ out to the virial radius.[^raw]
- Apparent dependences of profile slope on $n$ or $\Omega_0$ in earlier studies, as well as lower concentrations reported by Cole & Lacey (1996), are attributed to comparing halos of different characteristic densities, poorer numerical resolution, and including unrelaxed mergers; averaging unrelaxed halos can bias $c$ low by up to a factor of $\sim 3$ for $n=0, \Omega_0=0.1$ and $< 1.5$ for $n=-1, \Omega_0=1$.[^raw]

## Key Equations & Formalism
- **Universal (NFW) density profile** (eq. 1):
  $$\frac{\rho(r)}{\rho_{\mathrm{crit}}} = \frac{\delta_c}{(r/r_s)(1+r/r_s)^2}$$
  where $\rho_{\mathrm{crit}} = 3H^2 / (8\pi G)$ is the critical density, $r_s$ is the scale radius, and $\delta_c$ is the characteristic dimensionless density.[^raw]
- **Concentration–characteristic density relation** (eq. 2):
  $$\delta_c = \frac{200}{3} \frac{c^3}{\ln(1+c) - c/(1+c)}$$
  where $c = r_{200}/r_s$ is the halo concentration parameter and $r_{200}$ encloses a mean interior density of $200\,\rho_{\mathrm{crit}}$.[^raw]
- **Circular velocity profile** (eq. 3 / A4):
  $$\left(\frac{V_c(r)}{V_{200}}\right)^2 = \frac{1}{x}\frac{\ln(1+cx) - cx/(1+cx)}{\ln(1+c) - c/(1+c)}$$
  where $x = r/r_{200}$ and $V_{200} = (GM_{200}/r_{200})^{1/2}$ is the circular speed at the virial radius.[^raw]
- **Press-Schechter collapse redshift relation** (eq. A5):
  $$\frac{\delta_{\mathrm{crit}}(z_{\mathrm{coll}})}{\delta_{\mathrm{crit}}(z_0)} = 1 + \frac{0.477}{\delta_{\mathrm{crit}}(z_0)}\sqrt{2\bigl(\Delta_0^2(fM) - \Delta_0^2(M)\bigr)}$$
  where $\delta_{\mathrm{crit}}(z)$ is the spherical collapse overdensity threshold, $\Delta_0^2(M)$ is the linear variance at $z=0$ on mass scale $M$, and $f = 0.01$ is the recommended progenitor mass fraction.[^raw]
- **Characteristic density scaling with collapse redshift** (eq. A20):
  $$\delta_c(M, z_0) \sim 3 \times 10^3\,\Omega(z_0)\left(\frac{1+z_{\mathrm{coll}}}{1+z_0}\right)^3$$
  for $f = 0.01$, linking halo core density directly to the cosmic density at assembly.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho(r)$ | Spherically averaged halo mass density | $M_\odot\,\mathrm{kpc}^{-3}$ or $\rho_{\mathrm{crit}}$ |
| $\rho_{\mathrm{crit}}$ | Critical density for closure, $3H^2/(8\pi G)$ | mass / volume |
| $r_s$ | NFW scale radius | $h^{-1}\,\mathrm{kpc}$ or arbitrary |
| $\delta_c$ | Characteristic dimensionless density | dimensionless |
| $c$ | Halo concentration parameter, $r_{200}/r_s$ | dimensionless |
| $r_{200}$ | Virial radius enclosing mean density $200\,\rho_{\mathrm{crit}}$ | $h^{-1}\,\mathrm{kpc}$ |
| $M_{200}$ | Halo mass enclosed within $r_{200}$ | $h^{-1}\,M_\odot$ |
| $V_{200}$ | Circular velocity at $r_{200}$, $(GM_{200}/r_{200})^{1/2}$ | $\mathrm{km\,s}^{-1}$ |
| $x$ | Scaled radius, $r/r_{200}$ | dimensionless |
| $M_\star(z)$ | Nonlinear mass scale where $\Delta_0^2(M_\star) = \delta_{\mathrm{crit}}^2(z)$ | $h^{-1}\,M_\odot$ |
| $z_{\mathrm{coll}}$ | Halo collapse (assembly) redshift | dimensionless |
| $f$ | Progenitor mass fraction defining $z_{\mathrm{coll}}$ ($f=0.01$) | dimensionless |
| $\sigma_8$ | Linear rms mass fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $h_g$ | Gravitational spline softening length ($0.01\,r_{200}$) | $h^{-1}\,\mathrm{kpc}$ |

## Data, Mocks & Tools Used
- **Cosmological P$^3$M $N$-body simulations**: Parent periodic-box runs using the Efstathiou et al. (1985) P$^3$M code with $10^6$ particles on a $128^3$ mesh for power-law models ($n = 0, -0.5, -1, -1.5$), $64^3$ particles in $180$ and $15\,h^{-1}\,\mathrm{Mpc}$ boxes for SCDM ($\Omega_0=1, h=0.5, \sigma_8=0.63$), and $10^6$ particles in $140$ and $46.67\,h^{-1}\,\mathrm{Mpc}$ boxes for $\mathrm{CDM}\Lambda$ ($\Omega_0=0.25, \Lambda=0.75, h=0.75, \sigma_8=1.3$).[^raw]
- **Individual-halo tree-code resimulations**: High-resolution zoom-in resimulations in physical coordinates with individual particle timesteps (minimum $\sim 10^{-5} H_0^{-1}$) and $\sim 32^3$ high-resolution particles per halo, selected via a friends-of-friends (FoF) group finder with linking length $0.1$ times the mean interparticle separation.[^raw]

## Entities Mentioned
- No canonical survey, telescope, or simulation entities from the controlled vocabulary appear directly in this theoretical/numerical study; all simulations were custom P$^3$M and tree-code $N$-body runs.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Introduces and tests the universality of the two-parameter $\rho(r) \propto (r/r_s)^{-1}(1+r/r_s)^{-2}$ profile and its concentration–mass relation across eight cosmologies.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Uses the Press-Schechter formalism and nonlinear mass scale $M_\star(z)$ to define collapse redshifts and predict $\delta_c(M)$ analytically.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Discusses galaxy cluster halos as observational probes of universal halo structure and cosmological parameters.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Notes strong and weak gravitational lensing as direct observational tests of the predicted halo density profiles.[^raw]

## Limitations & Caveats
- The simulations are purely dissipationless (dark-matter-only) and exclude baryonic physics such as gas cooling, star formation, or feedback.[^raw]
- In the open $n=0, \Omega_0=0.1$ model, the linear initial-displacement criterion requires $z_{\mathrm{init}} > 700$ for $M \lesssim M_\star$, making the fixed physical softening $h_g$ a significant fraction of the initial box; results in that model are therefore restricted to $M \gtrsim M_\star$.[^raw]
- The universal fit and $c(M)$ relation apply to isolated halos near dynamical equilibrium; unrelaxed systems and ongoing mergers with double centers or substructure bias fitted concentrations low.[^raw]
- Numerical convergence is established over roughly two decades in radius from $h_g = 0.01\,r_{200}$ to $r_{200}$ for halos with $5,000\text{--}10,000$ particles within $r_{200}$; inner slopes below $0.01\,r_{200}$ are unresolved.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Navarro, Julio F. (1997). "A Universal Density Profile from Hierarchical Clustering." 1997ApJ...490..493N.
