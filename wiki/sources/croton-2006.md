---
type: Source
title: "The many lives of active galactic nuclei: cooling flows, black holes and the luminosities and colours of galaxies"
description: "Implements a semi-analytic galaxy and black hole formation model with 'radio mode' AGN feedback on the Millennium Run to simultaneously explain cooling-flow suppression, the bright-end galaxy luminosity function cut-off, and red, bulge-dominated massive galaxies."
tags: ["galaxy-evolution", "agn-feedback", "semi-analytic-modeling"]
aliases: ["2006MNRAS.365...11C", "astro-ph/0508046"]
bibcode: "2006MNRAS.365...11C"
arxiv: "astro-ph/0508046"
doi: "10.1111/j.1365-2966.2005.09675.x"
year: 2006
first_author: "Croton, Darren J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.365...11C"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.365...11C"
    title: "The many lives of active galactic nuclei: cooling flows, black holes and the luminosities and colours of galaxies"
    author: "human:croton"
    last_modified: "2006-01-01T00:00:00Z"
---

# Croton (2006): The many lives of active galactic nuclei: cooling flows, black holes and the luminosities and colours of galaxies

## Summary
This paper implements a semi-analytic model of galaxy and central supermassive black hole formation on the dark matter merging history trees of the Millennium Run, a $2160^3$-particle $\Lambda$CDM simulation in a $500\,h^{-1}\,{\rm Mpc}$ periodic box.[^raw] The model tracks all galaxies more massive than the Small Magellanic Cloud across a cosmological volume comparable to modern redshift surveys, building on earlier semi-analytic prescriptions for gas cooling, star formation, supernova feedback, galaxy mergers, and metal enrichment.[^raw]

To address the overprediction of bright galaxies and ongoing cooling flows in massive haloes, the authors supplement merger-driven black hole growth (`quasar mode`) and black hole mergers with a new `radio mode` feedback channel.[^raw] This mode operates when a supermassive black hole resides at the centre of a quasistatic X-ray emitting hot atmosphere in a galaxy group or cluster, injecting energy that suppresses gas condensation without requiring new star formation.[^raw]

With energetically and observationally plausible parameters, `radio mode` feedback simultaneously accounts for the low mass drop-out rates in cluster cooling flows, the exponential cut-off at the bright end of the galaxy luminosity function, and the observation that the most massive galaxies are red, bulge-dominated systems in clusters containing older stellar populations than lower-mass galaxies (`down-sizing`).[^raw]

## Key Claims & Measurements
- The Millennium Run evolves $2160^3 \simeq 1.0078 \times 10^{10}$ dark matter particles in a $500\,h^{-1}\,{\rm Mpc}$ box with particle mass $8.6 \times 10^8\,h^{-1}\,M_\odot$ and comoving Plummer-equivalent softening $5\,h^{-1}\,{\rm kpc}$, adopting $\Omega_{\rm m} = 0.25$, $\Omega_{\rm b} = 0.045$, $\Omega_\Lambda = 0.75$, $h = 0.73$, $n = 1$, and $\sigma_8 = 0.9$.[^raw]
- Particle data are stored across 64 snapshots (60 between $z = 20$ and $z = 0$ with $\sim 300\,{\rm Myr}$ temporal resolution at $z = 0$, plus $z = 30, 50, 80, 127$); at $z = 0$, the catalogue contains $17.7 \times 10^6$ FOF groups (down from $19.8 \times 10^6$ at $z = 1.4$) and $18.2 \times 10^6$ `SUBFIND` subhaloes, with ~800 million subhaloes across the full merger trees.[^raw]
- Gas infall transitions sharply from the `rapid cooling` mode to the `static halo` hot-atmosphere mode at a halo mass of $2$–$3 \times 10^{11}\,M_\odot$, shifting from higher to lower $V_{\rm vir}$ with time at roughly constant $M_{\rm vir}$.[^raw]
- Black hole mass growth is dominated by the merger-driven `quasar mode` between $z = 4$ and $z = 2$, whereas `radio mode` accretion grows in relative importance down to $z = 0$ and shuts off gas supply in cooling flows.[^raw]
- A physical Bondi-like hot-gas accretion model evaluated at the Bondi radius using the maximum cooling flow density reproduces the phenomenological `radio mode` galaxy population and $K$-band luminosity function for an energy generation efficiency parameter $\eta = 0.03$.[^raw]
- After exhausting cold gas, massive central galaxies continue to grow on the red sequence via `burstless` merging, gaining a factor of $2$–$3$ in mass without significant star formation and moving brightward nearly parallel to the colour-magnitude relation.[^raw]

## Key Equations & Formalism
- Output snapshot redshifts $z_n$ between $z = 20$ and $z = 0$:
  $$\log(1 + z_n) = n\,(n + 35)/4200$$
  providing locally logarithmic spacing in expansion factor that refines to $\sim 300\,{\rm Myr}$ at $z = 0$.[^raw]
- Spherical-overdensity virial mass, radius, and circular velocity (enclosed mean overdensity $200\rho_{\rm crit}$):
  $$M_{\rm vir} = \frac{100}{G}\,H^2(z)\,R_{\rm vir}^3 = \frac{V_{\rm vir}^3}{10\,G\,H(z)}$$
  where $H(z)$ is the Hubble parameter at redshift $z$.[^raw]
- Bondi-Hoyle accretion rate of hot gas onto a central black hole:
  $$\dot{m}_{\rm Bondi} = 2.5\pi G^2 \frac{m_{\rm BH}^2 \rho_0}{c_{\rm s}^3}$$
  where $m_{\rm BH}$ is the black hole mass, $\rho_0$ is the surrounding hot gas density, and $c_{\rm s} \approx V_{\rm vir}$ is the gas sound speed.[^raw]
- Maximum cooling-flow gas density at the Bondi radius ($r_{\rm Bondi} \equiv 2 G m_{\rm BH}/c_{\rm s}^2$) and resulting accretion rate:
  $$\rho_0 = \rho_g(r_{\rm Bondi}) = \frac{3\mu m_p}{8 G}\frac{kT}{\Lambda}\frac{V_{\rm vir}^3}{m_{\rm BH}}, \qquad \dot{m}_{\rm Bondi} \approx G \mu m_p \frac{kT}{\Lambda} m_{\rm BH}$$
  where $\mu m_p$ is the mean particle mass, $kT$ is the gas thermal energy, and $\Lambda(T, Z)$ is the cooling function.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless ($0.25$) |
| $\Omega_{\rm b}$ | Baryon density parameter | dimensionless ($0.045$) |
| $\Omega_\Lambda$ | Dark energy density parameter | dimensionless ($0.75$) |
| $h$ | Dimensionless Hubble constant ($H_0 = 100\,h\,{\rm km\,s^{-1}\,Mpc^{-1}}$) | dimensionless ($0.73$) |
| $\sigma_8$ | RMS linear mass fluctuation in $8\,h^{-1}\,{\rm Mpc}$ spheres at $z=0$ | dimensionless ($0.9$) |
| $M_{\rm vir}$ | Halo virial mass enclosing $200\rho_{\rm crit}$ | $M_\odot$ or $h^{-1}\,M_\odot$ |
| $R_{\rm vir}$ | Halo virial radius enclosing $200\rho_{\rm crit}$ | $h^{-1}\,{\rm kpc}$ or ${\rm Mpc}$ |
| $V_{\rm vir}$ | Halo virial circular velocity | ${\rm km\,s^{-1}}$ |
| $m_{\rm BH}$ | Central supermassive black hole mass | $M_\odot$ |
| $\dot{m}_{\rm Bondi}$ | Bondi-Hoyle hot-gas accretion rate onto black hole | $M_\odot\,{\rm yr^{-1}}$ |
| $r_{\rm Bondi}$ | Bondi radius ($2 G m_{\rm BH}/c_{\rm s}^2$) | ${\rm pc}$ or ${\rm kpc}$ |
| $c_{\rm s}$ | Sound speed of hot gas (approximated by $V_{\rm vir}$) | ${\rm km\,s^{-1}}$ |
| $\Lambda(T, Z)$ | Radiative cooling function of hot gas | ${\rm erg\,cm^3\,s^{-1}}$ |
| $\eta$ | Radio-mode energy generation efficiency parameter | dimensionless ($0.03$) |

## Data, Mocks & Tools Used
- [Millennium Run](../entities/millennium.md) — Dark-matter-only $N$-body simulation ($2160^3$ particles in $500\,h^{-1}\,{\rm Mpc}$) providing the halo and subhalo merger trees.[^raw]
- [GADGET-2](../entities/gadget-2.md) — Memory-optimised TreePM code used to run the Millennium Run simulation.[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo finder applied in post-processing to FOF groups to construct hierarchical merging trees.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Boltzmann code used to compute the linear $\Lambda$CDM power spectrum for the $z = 127$ initial conditions.[^raw]
- [2dFGRS](../entities/2df.md) — Observational benchmark for cosmological parameters and colour-dependent galaxy luminosity functions.[^raw]
- [WMAP](../entities/wmap.md) — First-year CMB constraints used in selecting the simulation's $\Lambda$CDM cosmological parameters.[^raw]

## Entities Mentioned
- [Millennium Run](../entities/millennium.md) — Primary $N$-body simulation and merger-tree backbone.[^raw]
- [GADGET-2](../entities/gadget-2.md) — $N$-body gravitational solver.[^raw]
- [SUBFIND](../entities/subfind.md) — Bound substructure identification algorithm.[^raw]
- [2dFGRS](../entities/2df.md) — Redshift survey used for cosmological priors and luminosity function comparisons.[^raw]
- [WMAP](../entities/wmap.md) — CMB experiment providing first-year cosmological parameter constraints.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Introduces `radio mode` AGN feedback in static hot haloes alongside supernova feedback.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Suppresses late-time cooling and star formation in massive central galaxies, producing red, old ellipticals.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Contrasts the broad dark halo mass distribution with the exponentially cut-off galaxy luminosity function.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Models field and colour-dependent galaxy luminosity functions and stellar mass relations.[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — Tracks massive central galaxies in groups and clusters growing via `burstless` red-sequence mergers.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Adopts the concordance $\Lambda$CDM cosmogony with $\Omega_\Lambda = 0.75$.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Cited as observational evidence establishing the $\Lambda$CDM structure-formation paradigm.[^raw]

## Limitations & Caveats
- Unresolved interstellar medium physics (star formation thresholds, supernova winds, and black hole feeding) are parameterized through semi-analytic subgrid recipes tuned to local galaxy observations.[^raw]
- Extracting substructures from FOF groups prior to unbinding the background halo neglects the gravitational binding contribution of embedded substructures, though this introduces only a very small bias because substructure mass is typically below $10\%$.[^raw]
- Discreteness noise affects the merger histories of low-mass haloes resolved with $\lesssim 100$ particles (hosting galaxies fainter than $\sim 0.1\,L_\star$).[^raw]
- Sequential tree-by-tree post-processing cannot capture long-range interactions between galaxies that end up in separate $z = 0$ FOF halos.[^raw]
- The physical Bondi accretion scaling requires $r_{\rm Bondi} < r_{\rm sonic}$ and approximates the hot-gas sound speed $c_{\rm s}$ by the halo virial velocity $V_{\rm vir}$.[^raw]
- Predicted colour-dependent luminosity functions show significant quantitative discrepancies relative to 2dFGRS early- and late-type luminosity functions despite qualitative agreement.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Croton, Darren J. (2006). "The many lives of active galactic nuclei: cooling flows, black holes and the luminosities and colours of galaxies." 2006MNRAS.365...11C.
