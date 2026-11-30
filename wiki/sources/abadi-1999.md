---
type: Source
title: "Ram pressure stripping of spiral galaxies in clusters"
description: "3D TREE-SPH/N-body simulations show that ram-pressure stripping truncates spiral gas disks on ~10^7 yr timescales in rich cluster cores as predicted by Gunn & Gott (1972) plus bulge restoring forces, but cannot alone explain the Butcher-Oemler effect."
tags: ["galaxy-evolution", "ram-pressure-stripping", "cluster-galaxies"]
aliases: ["1999MNRAS.308..947A", "astro-ph/9903436"]
bibcode: "1999MNRAS.308..947A"
arxiv: "astro-ph/9903436"
doi: "10.48550/arXiv.astro-ph/9903436"
year: 1999
first_author: "Abadi, Mario G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/1999MNRAS.308..947A"
sources:
  - id: "raw"
    resource: "../../raw/1999MNRAS.308..947A"
    title: "Ram pressure stripping of spiral galaxies in clusters"
    author: "human:abadi"
    last_modified: "1999-01-01T00:00:00Z"
---

# Abadi (1999): Ram pressure stripping of spiral galaxies in clusters

## Summary
This paper investigates the effectiveness of ram-pressure stripping in removing cold diffuse gas from spiral galaxies orbiting through galaxy clusters using 3-dimensional SPH/N-body simulations.[^raw] The authors construct an equilibrium Milky Way-like Sb spiral galaxy model comprising a stellar disk, gaseous disk, spherical bulge, and truncated dark matter halo, and compare analytic Gunn & Gott (1972) stripping-radius predictions against hydrodynamical simulations of passages through an intracluster medium (ICM) wind.[^raw]

The simulations test face-on, edge-on, and $45^\circ$-inclined passages across ICM densities characteristic of Virgo ($\rho_{\rm icm} = 0.1\rho_C$) and Coma ($\rho_{\rm icm} = \rho_C$) cores at velocities $v = 1000\text{--}3000\ {\rm km\ s^{-1}}$.[^raw] While the analytic Gunn & Gott criterion—augmented by the vertical restoring potential of the bulge at small radii—accurately predicts the stripped disk radius $R_{\rm stp}$, gas is never completely removed from the central disk, and stripping is substantially weaker in poorer clusters or inclined orbits.[^raw] Consequently, ram-pressure stripping alone cannot account for the rapid and widespread truncation of star formation or the transformation of Sab spirals into S0 galaxies required by the Butcher-Oemler effect.[^raw]

## Key Claims & Measurements
- A Milky Way-like spiral galaxy ($v_{\rm max} = 220\ {\rm km\ s^{-1}}$, central B-band surface brightness $\sim 21\ {\rm mag\ arcsec^{-2}}$ for $M/L_B = 2$) passing face-on through a Coma-like cluster core ($\rho_{\rm icm} = \rho_C \equiv 5.64 \times 10^{-27} h_{50}^{1/3}\ {\rm g\ cm^{-3}}$ at $v = 3000\ {\rm km\ s^{-1}}$) has its gaseous disk truncated to $\sim 4\ {\rm kpc}$ ($\sim 1.5$ disk scale lengths) and loses $\sim 80\%$ of its diffuse gas mass.[^raw]
- Gas stripping occurs rapidly on a timescale of $\sim 10^7\ {\rm yr}$ (a fraction of a cluster crossing time), with disk radius and retained gas mass converging by $\sim 5 \times 10^7\ {\rm yr}$.[^raw]
- The galactic bulge (30% of the disk mass in the model) dominates the vertical restoring gravitational force within the central $2\ {\rm kpc}$, while the stellar disk dominates at intermediate radii and the dark matter halo dominates beyond $\sim 20\ {\rm kpc}$ (being negligible within $10\ {\rm kpc}$).[^raw]
- Analytic solutions yield $R_{\rm stp} \approx 3\ {\rm kpc}$ for Coma-like core conditions and $R_{\rm stp} \approx 10\ {\rm kpc}$ for Virgo-like conditions ($\rho_{\rm icm} = 0.1\rho_C$, $v = 1000\ {\rm km\ s^{-1}}$), in reasonable agreement with HI-to-optical radius ratios $R_{\rm stp}/R_o$ observed for Virgo spirals by Cayatte et al. (1994).[^raw]
- Galaxies moving edge-on through the ICM lose $\sim 50\%$ less gas than in a face-on encounter, with $45^\circ$ inclinations yielding intermediate mass loss.[^raw]
- Using the Schmidt star-formation law, even the most extreme Coma-core stripping reduces the global star-formation rate by only a factor of $\sim 2$, whereas stripping beyond 3 disk scale lengths in lower-density environments reduces the star-formation rate by only $10\%$.[^raw]

## Key Equations & Formalism
- **Bulge, halo, and disk density profiles** of the equilibrium spiral galaxy model:
  $$\rho_b(r) = \frac{M_b}{2 \pi r_b^2} \frac{1}{r (1 + r/r_b)^3}, \qquad \rho_h(r) = \frac{M_h}{2 \pi^{3/2}} \frac{\alpha}{r_t r_h^2} \frac{\exp(-r^2/r_t^2)}{1 + r^2/r_h^2}$$
  $$\rho_d(R,z) = \frac{M_d}{4 \pi R_d^2 z_d} \exp(-R/R_d) \operatorname{sech}^2(z/z_d)$$
  where $r_b$ is the bulge scale length, $r_h$ and $r_t$ are the halo core and truncation radii, $\alpha = 1 / \{1 - \pi^{1/2} q \exp(q^2)[1 - \operatorname{erf}(q)]\}$ with $q = r_h/r_t$, and $R_d, z_d$ are the disk radial scale length and vertical thickness ($d \in \{s, g\}$ for stars and gas).[^raw]
- **Vertical restoring acceleration** for an infinitely thin exponential disk (Binney & Tremaine 1987):
  $$\frac{\partial \phi_d}{\partial z}(R, z) = G M_d \int_0^\infty \frac{J_0(k R) \exp(-k|z|)}{[1 + (k R_d)^2]^{3/2}} k\, dk$$
  where $J_0$ is the zeroth-order Bessel function of the first kind.[^raw]
- **Gunn & Gott (1972) ram-pressure stripping condition**, evaluated at $z = 0$ where the restoring force is maximum:
  $$\frac{\partial \phi}{\partial z}(R, z)\, \sigma_g(R) = \rho_{\rm icm} v^2$$
  where $\phi = \phi_b + \phi_h + \phi_s + \phi_g$ is the total gravitational potential, $\sigma_g(R) = \frac{M_g}{2\pi R_d^2} \exp(-R/R_d)$ is the gas surface density, $\rho_{\rm icm}$ is the ICM gas density, and $v$ is the galaxy velocity relative to the ICM.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm stp}, R_{\rm str}$ | Stripping radius of the gaseous disk | ${\rm kpc}$ |
| $R_d, z_d$ | Disk radial scale length and vertical thickness | ${\rm kpc}$ ($R_d = 3.5$, $z_d = 0.35$) |
| $R_o$ | Optical radius of the stellar disk | ${\rm kpc}$ ($R_o = 24$ for $R_d = 3.5\ {\rm kpc}$) |
| $r_b$ | Spherical bulge scale length | ${\rm kpc}$ ($r_b = 0.5$) |
| $r_h, r_t$ | Dark matter halo core and truncation radii | ${\rm kpc}$ ($r_h = 3.5$, $r_t = 24.5$) |
| $M_b, M_h, M_s, M_g$ | Total mass of bulge, halo, stellar disk, and gas disk | $10^{10} M_\odot$ |
| $\phi$ | Total gravitational potential of the galaxy | ${\rm km^2\ s^{-2}}$ |
| $\sigma_g(R)$ | Gaseous disk surface mass density | $M_\odot\ {\rm kpc^{-2}}$ |
| $\rho_{\rm icm}$ | Intracluster medium gas mass density | ${\rm g\ cm^{-3}}$ (or $\rho_C$ units) |
| $\rho_C$ | Central ICM density of the Coma cluster | $5.64 \times 10^{-27} h_{50}^{1/3}\ {\rm g\ cm^{-3}}$ |
| $v$ | Galaxy velocity relative to the ICM | ${\rm km\ s^{-1}}$ |
| $T$ | Temperature of the ICM gas | ${\rm keV}$ ($T = 8\ {\rm keV}$) |
| $\epsilon$ | Gravitational softening length | ${\rm kpc}$ |
| $H_0$ | Hubble constant | $50\ {\rm km\ s^{-1}\ Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- **TREE-SPH** (`entities/tree-sph`, candidate) — 3D smoothed particle hydrodynamics / N-body code (Navarro & White 1993) modified with periodic axial ($z$) and reflecting radial boundaries in a $R_{\rm cyl} = 30\ {\rm kpc} \times z_{\rm cyl} = 10\ {\rm kpc}$ cylinder ($N_{\rm ICM} = 16000$) or $60 \times 60 \times 10\ {\rm kpc}$ box ($N_{\rm ICM} = 20000$) to simulate ICM wind passages (Runs A–I).[^raw]
- **Hernquist (1993) Galaxy Model** (`entities/hernquist-galaxy-model`, candidate) — Equilibrium multi-component Milky Way-like N-body/SPH initial conditions (42,500 total particles including ICM).[^raw]
- **Virgo Cluster HI Observations (Cayatte et al. 1994)** (`entities/virgo-hi-cayatte1994`, candidate) — Isophotal HI and optical diameters of 17 bright Virgo spirals (specifically 3 ram-pressure-stripped galaxies in subsample III) used to test analytic $R_{\rm stp}/R_o$ predictions.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Cited for morphological comparisons of distant and nearby cluster galaxies (Dressler et al. 1997; Couch et al. 1998).[^raw]
- **TREE-SPH** (`entities/tree-sph`, candidate) — Hydrodynamical simulation code used for all 3D ram-pressure stripping runs.[^raw]

## Concepts Covered
- [Ram-pressure stripping](../concepts/ram-pressure-stripping.md) — Core physical mechanism modeled analytically (Gunn & Gott 1972) and numerically in 3D TREE-SPH across ICM densities, velocities, and orbital inclinations.[^raw]
- [Environmental and satellite galaxy quenching](../concepts/galaxy-quenching.md) — Evaluated via star-formation rate reduction under the Schmidt law; concludes ram-pressure stripping alone cannot produce rapid, cluster-wide quenching.[^raw]
- [Galaxy morphology-density relation](../concepts/morphology-density-relation.md) — Discussed in the context of transforming spiral galaxies into S0s in dense cluster cores.[^raw]
- **Butcher-Oemler Effect** (`concepts/butcher-oemler-effect`, candidate) — Central motivating observational phenomenon (higher blue/star-forming galaxy fractions in distant clusters); paper concludes ram-pressure alone cannot explain it.[^raw]
- **Galaxy Harassment** (`concepts/galaxy-harassment`, candidate) — Contrasted with ram-pressure stripping as an alternative mechanism for inducing starbursts, thickening disks, and transforming Sc–Sd galaxies.[^raw]

## Limitations & Caveats
- The simulations model only an isolated passage through the uniform cluster core rather than a full cosmological infall trajectory, because resolving ICM–disk interactions without artificial bullet-like shot noise across a full cluster would require $N \sim 10^{7\text{--}8}$ SPH particles.[^raw]
- Dense molecular clouds, which can equal the atomic HI gas mass in local Sa–Sc galaxies, are omitted and are too small and dense to be removed by ram pressure.[^raw]
- Star formation, cooling-induced starbursts (e.g., from leading-edge compression in edge-on passages), and tidal galaxy harassment are not included in the simulations.[^raw]
- Unlike the 2D Eulerian simulations of Balsara et al. (1994), these SPH simulations do not resolve cooling gas accretion from the downstream wake due to limited resolution in low-density regions.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Abadi, Mario G. (1999). "Ram pressure stripping of spiral galaxies in clusters." 1999MNRAS.308..947A.
