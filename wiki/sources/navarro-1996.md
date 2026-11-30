---
type: Source
title: "The Structure of Cold Dark Matter Halos"
description: "High-resolution N-body resimulations of 19 standard CDM halos spanning four orders of magnitude in mass show that spherically averaged halo density profiles follow a universal two-parameter profile whose concentration correlates with mass via halo formation epoch."
tags: ["cosmology", "dark-matter-halos", "n-body-simulations"]
aliases: ["1996ApJ...462..563N", "astro-ph/9508025"]
bibcode: "1996ApJ...462..563N"
arxiv: "astro-ph/9508025"
doi: "10.1086/177173"
year: 1996
first_author: "Navarro, Julio F."
journal: "ApJ"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/1996ApJ...462..563N"
sources:
  - id: "raw"
    resource: "../../raw/1996ApJ...462..563N"
    title: "The Structure of Cold Dark Matter Halos"
    author: "human:navarro"
    last_modified: "1996-01-01T00:00:00Z"
---

# Navarro (1996): The Structure of Cold Dark Matter Halos

## Summary

Navarro, Frenk, and White (1996) investigate the internal structure of dark matter halos in a standard Cold Dark Matter (CDM; $\Omega = 1$, $H_0 = 50\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\sigma_8 = 0.63$) universe by selecting 19 halos from large cosmological $\mathrm{P}^3\mathrm{M}$ simulations and resimulating each individually at uniform high resolution.[^raw] Spanning four orders of magnitude in mass from dwarf-galaxy scales ($M_{200} \sim 3 \times 10^{11}\ M_\odot$) to rich galaxy clusters ($M_{200} \sim 3 \times 10^{15}\ M_\odot$), every halo is resolved over roughly two decades in radius between the gravitational softening length ($h_g = 0.01\,r_{200}$) and the virial radius $r_{200}$.[^raw]

Across the entire mass range, the spherically averaged density profiles are well fit by a simple "universal" profile (the NFW profile) that scales as $r^{-1}$ near the center, transitions through an approximately isothermal $r^{-2}$ regime around a scale radius $r_s$, and steepens to $r^{-3}$ near $r_{200}$.[^raw] The dimensionless characteristic overdensity $\delta_c$, or equivalently the concentration $c = r_{200}/r_s$, decreases systematically with increasing halo mass because less massive halos collapse earlier when the mean density of the Universe was higher, a trend well reproduced by the extended Press-Schechter formation-redshift formalism.[^raw]

Applying these halo models to galaxy disks via adiabatic contraction ($\Omega_b = 0.06$) shows that matching observed disk rotation curves requires the disk mass-to-light ratio to increase with luminosity as $(M/L)_{\mathrm{disk}} \propto L^{1/2}$ and implies that halo circular velocity $V_{200}$ varies only weakly with disk rotation speed $V_{\mathrm{opt}}$.[^raw] For galaxy clusters, the cuspy profiles simultaneously accommodate giant gravitational arcs and X-ray intracluster medium observations, while highlighting two tensions in standard CDM: simulated halos are too concentrated for dwarf irregular rotation curves, and predicted halo abundances exceed observed galaxy counts.[^raw]

## Key Claims & Measurements

- **Sample & mass range:** 19 resimulated standard CDM halos ($\Omega = 1$, $H_0 = 50\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\sigma_8 \equiv 1/b = 0.63$) span $\sim 3 \times 10^{11} < M_{200}/M_\odot < \sim 3 \times 10^{15}$, grouped into three circular velocity bins ($\sim 100\ \mathrm{km\,s^{-1}}$, $250\ \mathrm{km\,s^{-1}}$, and $> 450\ \mathrm{km\,s^{-1}}$), each resolved with $5,000\text{--}10,000$ particles inside $r_{200}$ and $h_g = 0.01\,r_{200}$.[^raw]
- **Numerical convergence:** Halo density and circular velocity profiles are insensitive to particle number, softening length (varied by a factor of 5 with $h_g > 2r_{200}/N_{200}$), and timestep count ($>10,000$ steps) at radii enclosing $\gtrsim 50$ particles ($10^{-2}\,r_{200} \lesssim r \le r_{200}$), provided the initial redshift $z_i$ keeps the median particle displacement $\lesssim$ the mean interparticle separation.[^raw]
- **Concentration-mass trend:** Halo concentration $c$ decreases weakly with increasing mass, changing by less than a factor of 4 across four orders of magnitude in mass, with the largest cluster halos ($M_{200}/M_\star \sim 100$, where $M_\star \simeq 3.3 \times 10^{13}\ M_\odot$ at $z=0$) having $c \approx 5$.[^raw]
- **Formation-epoch scaling:** The characteristic overdensity scales with the Lacey & Cole (1993) formation redshift $z_{\mathrm{form}}(M, f, z_0)$ as $\delta_c \propto (1 + z_{\mathrm{form}})^3$, with normalization $C(f) = 1.5 \times 10^4$, $5.4 \times 10^3$, and $2.0 \times 10^3$ for progenitor mass fractions $f = 0.5$, $0.1$, and $0.01$, respectively.[^raw]
- **Circular velocity peak:** The maximum circular velocity $V_{\max}$ exceeds $V_{200}$ by up to $40\%$, occurs at $r_{\max} \approx 2 r_s = 2 r_{200}/c$, and for a Milky Way-scale halo ($V_{\max} = 220\ \mathrm{km\,s^{-1}}$) lies at $r_{\max} \approx 50\ \mathrm{kpc}$, larger than the typical optical radius of spiral galaxies.[^raw]
- **Disk galaxy rotation curves:** Under adiabatic contraction ($\Omega_b = 0.06$), matching observed rotation curve amplitudes and slopes at $r_{\mathrm{opt}}$ requires $(M/L)_{\mathrm{disk}} \propto L^{1/2}$ (whereas a constant $(M/L)_{\mathrm{disk}} \approx 1.2$ yields flat curves at all $V_{\mathrm{opt}}$), and as $V_{\mathrm{opt}}$ increases from $200$ to $300\ \mathrm{km\,s^{-1}}$, $V_{200}$ increases only from $150$ to $170\ \mathrm{km\,s^{-1}}$.[^raw]

## Key Equations & Formalism

- **Universal NFW density profile:**
  $$\frac{\rho(r)}{\rho_{\mathrm{crit}}} = \frac{\delta_c}{(r/r_s)(1 + r/r_s)^2}$$
  where $\rho_{\mathrm{crit}} = 3H^2/(8\pi G)$ is the critical density, $r_s = r_{200}/c$ is the scale radius, $c$ is the concentration, and $\delta_c$ is the characteristic overdensity.[^raw]
- **Overdensity–concentration relation:**
  $$\delta_c = \frac{200}{3} \frac{c^3}{\ln(1+c) - c/(1+c)}$$
  enforcing that the mean enclosed density within $r_{200}$ equals $200\,\rho_{\mathrm{crit}}$.[^raw]
- **Circular velocity profile:**
  $$\left(\frac{V_c(r)}{V_{200}}\right)^2 = \frac{1}{x} \frac{\ln(1+cx) - cx/(1+cx)}{\ln(1+c) - c/(1+c)}$$
  where $x = r/r_{200}$ and $V_{200} = (GM_{200}/r_{200})^{1/2} \approx (1/2)(r_{200}/\mathrm{kpc})\ \mathrm{km\,s^{-1}}$.[^raw]
- **Formation-epoch scaling of $\delta_c$:**
  $$\delta_c(M, f, z_0) = C(f)\left(1 + z_{\mathrm{form}}(M, f, z_0)\right)^3$$
  where $z_{\mathrm{form}}(M, f, z_0)$ is defined by setting the Lacey & Cole (1993) progenitor probability $P(>fM, z \mid M, z_0) = 1/2$.[^raw]
- **Adiabatic contraction of the dark halo:**
  $$r\left[M_{\mathrm{disk}}(r) + M_{\mathrm{halo}}(r)\right] = r_i M_i(r_i)$$
  where $M_i(r_i)$ is the initial dark+baryonic mass within $r_i$, $M_{\mathrm{disk}}(r)$ is the final exponential disk mass within $r$, and $M_{\mathrm{halo}}(r) = (1 - \Omega_b) M_i(r_i)$ assuming no shell crossing.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{200}$ | Virial radius enclosing mean overdensity $200\,\rho_{\mathrm{crit}}$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ ($H_0 = 50\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $M_{200}$ | Halo mass enclosed within $r_{200}$ | $M_\odot$ |
| $V_{200}$ | Circular velocity at $r_{200}$, $(GM_{200}/r_{200})^{1/2}$ | $\mathrm{km\,s^{-1}}$ |
| $r_s$ | NFW scale radius, $r_{200}/c$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $c$ | Halo concentration parameter, $r_{200}/r_s$ | dimensionless |
| $\delta_c$ | Characteristic halo overdensity relative to $\rho_{\mathrm{crit}}$ | dimensionless |
| $\rho_{\mathrm{crit}}$ | Critical density of the Universe, $3H^2/(8\pi G)$ | $M_\odot\,\mathrm{Mpc^{-3}}$ |
| $V_c(r)$ | Circular velocity profile, $(GM(r)/r)^{1/2}$ | $\mathrm{km\,s^{-1}}$ |
| $V_{\max}$ | Peak circular velocity of the halo | $\mathrm{km\,s^{-1}}$ |
| $r_{\max}$ | Radius at which $V_c(r)$ attains $V_{\max}$ ($\approx 2r_s$) | $\mathrm{kpc}$ |
| $M_\star$ | Characteristic non-linear mass scale at $z=0$ ($\simeq 3.3 \times 10^{13}\ M_\odot$) | $M_\odot$ |
| $z_{\mathrm{form}}$ | Halo formation redshift for progenitor fraction $f$ | dimensionless |
| $h_g$ | Gravitational softening length ($0.01\,r_{200}$) | $\mathrm{kpc}$ |

## Data, Mocks & Tools Used

- **Cosmological P3M N-body Simulations** (`entities/p3m-simulations`, candidate) — two parent $\Omega = 1$ CDM simulations ($262,144$ particles in $360\ \mathrm{Mpc}$ and $30\ \mathrm{Mpc}$ boxes) run with the Efstathiou et al. (1985) $\mathrm{P}^3\mathrm{M}$ code to select the 19 halos.[^raw]
- **Navarro & White (1993) Binary-Tree N-body Code** (`entities/navarro-white-tree-code`, candidate) — second-order accurate nearest-neighbor binary-tree code with individual particle timesteps used to resimulate each halo at high resolution.[^raw]

## Entities Mentioned

- **COBE** (`entities/cobe`, candidate) — mentioned in context of microwave background temperature fluctuations placing standard CDM in disrepute, though CDM remains the prime example of hierarchical clustering.[^raw]
- **Cosmological P3M N-body Simulations** (`entities/p3m-simulations`, candidate) — parent cosmological simulations from which the 19 halos were excised.[^raw]
- **Navarro & White (1993) Binary-Tree N-body Code** (`entities/navarro-white-tree-code`, candidate) — N-body integrator used for the high-resolution zoom resimulations.[^raw]

## Concepts Covered

- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — introduces and fits the universal $\rho(r) \propto (r/r_s)^{-1}(1+r/r_s)^{-2}$ profile across four orders of magnitude in halo mass.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — uses the Lacey & Cole (1993) extended Press-Schechter formalism for $z_{\mathrm{form}}$ and notes that CDM overpredicts galaxy-scale halo abundance relative to observed galaxies.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — demonstrates that halo concentration and characteristic overdensity $\delta_c$ reflect the mass dependence of halo formation epoch $z_{\mathrm{form}}$.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — discusses giant gravitational arcs in galaxy clusters requiring small core radii, which cuspy NFW profiles naturally satisfy.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — notes that NFW cluster models are consistent with observed X-ray intracluster medium structure and explain disparate core-radius estimates from cooling-flow analyses.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — models adiabatic halo contraction due to disk assembly and suggests galaxy formation processes may alter the central core structure of dwarf irregular galaxies.[^raw]

## Limitations & Caveats

- All simulations assume the standard $\Omega = 1$ CDM cosmogony ($\sigma_8 = 0.63$, $H_0 = 50\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$), which was already disfavored by COBE CMB measurements, though the qualitative conclusions are expected to apply broadly to hierarchical clustering models.[^raw]
- The dark-matter-only N-body runs resolve halos reliably only outside the gravitational softening length ($r \ge 10^{-2}\,r_{200}$) and at radii enclosing $\gtrsim 50$ particles.[^raw]
- The disk-galaxy rotation curve model neglects any contribution from a galactic spheroid/bulge and assumes slow, shell-crossing-free adiabatic contraction with a fixed baryon fraction $\Omega_b = 0.06$.[^raw]
- Simulated CDM halos are too concentrated to match the halo parameters inferred from dwarf irregular galaxy rotation curves, and the predicted abundance of galaxy-mass halos exceeds the observed abundance of galaxies.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Navarro, Julio F. (1996). "The Structure of Cold Dark Matter Halos." 1996ApJ...462..563N.
