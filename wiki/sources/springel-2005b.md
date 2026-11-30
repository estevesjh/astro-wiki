---
type: Source
title: "Simulations of the formation, evolution and clustering of galaxies and quasars"
description: "Presents the Millennium Simulation of 10^10 dark matter particles coupled with semi-analytic galaxy and black hole formation models to trace early quasars, halo abundances, galaxy clustering, and baryon acoustic oscillations."
tags: ["cosmology", "n-body-simulations", "galaxy-formation"]
aliases: ["2005Natur.435..629S", "astro-ph/0504097"]
bibcode: "2005Natur.435..629S"
arxiv: "astro-ph/0504097"
doi: "10.48550/arXiv.astro-ph/0504097"
year: 2005
first_author: "Springel, Volker"
journal: "Natur"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005Natur.435..629S"
sources:
  - id: "raw"
    resource: "../../raw/2005Natur.435..629S"
    title: "Simulations of the formation, evolution and clustering of galaxies and quasars"
    author: "human:springel"
    last_modified: "2005-01-01T00:00:00Z"
---

# Springel (2005): Simulations of the formation, evolution and clustering of galaxies and quasars

## Summary

The Virgo Consortium carried out the Millennium Simulation, a $\Lambda$CDM $N$-body simulation following $N = 2160^3 \simeq 1.0078 \times 10^{10}$ dark matter particles from $z = 127$ to $z = 0$ in a periodic cubic box of side length $500\,h^{-1}{\rm Mpc}$ using a customized version of the TreePM code `GADGET2`.[^raw] By storing 64 full particle snapshots (totaling nearly 20 TB) and building finely resolved hierarchical merger trees containing roughly 800 million subhalo nodes, the framework enables post-hoc semi-analytic modeling of gas cooling, star formation, chemical enrichment, and supermassive black hole growth and feedback (including a novel low-redshift "radio mode" in groups and clusters) across volumes comparable to modern galaxy surveys.[^raw]

Using this combined $N$-body and semi-analytic framework, the authors measure the halo mass function to high precision, trace the progenitors and $z=0$ descendants of the first $z \sim 6$ quasars, and test the clustering of galaxies as a function of luminosity, colour, and redshift.[^raw] They demonstrate that the most massive high-redshift galaxies can host $10^8$–$10^9\,{\rm M}_\odot$ black holes early enough to power $z \sim 6$ quasars and evolve into central cD galaxies of present-day rich clusters, while also showing that baryon acoustic oscillations (BAO) survive nonlinear evolution in both the dark matter and galaxy power spectra from $z = 3$ down to $z = 0$.[^raw]

## Key Claims & Measurements

- **Simulation parameters & scale:** Follows $N = 2160^3 \simeq 1.0078 \times 10^{10}$ particles of mass $8.6 \times 10^8\,h^{-1}{\rm M}_\odot$ in a $500\,h^{-1}{\rm Mpc}$ periodic box with a Plummer-equivalent comoving softening of $5\,h^{-1}{\rm kpc}$ (3D dynamic range of $10^5$), using $\Omega_{\rm m} = 0.25$, $\Omega_{\rm b} = 0.045$, $\Omega_\Lambda = 0.75$, $h = 0.73$, $n = 1$, and $\sigma_8 = 0.9$.[^raw]
- **Computational cost:** Ran on 512 processors of an IBM p690 using almost 1 TB of distributed memory, requiring $\sim 350\,000$ CPU hours (28 wall-clock days) at $\sim 0.2$ TFlops ($\sim 5 \times 10^{17}$ floating point operations) and producing $\sim 2 \times 10^6$ model galaxies at $z = 0$.[^raw]
- **Halo mass function:** At $z = 0$, identifies $\sim 18$ million friends-of-friends halos ($\ge 20$ particles, linking length $0.2$), containing $49.6\%$ of all particles (up from $6.42 \times 10^{-4}$ at $z = 10.07$); for $z \le 12$ and $M \ge 1.7 \times 10^{10}\,h^{-1}{\rm M}_\odot$, the measured mass function closely matches the Jenkins et al. (2001) fitting formula, whereas Press–Schechter underpredicts the high-mass end by up to an order of magnitude.[^raw]
- **First quasars & cluster descendants:** At $z = 6.2$, the 8 largest galaxies by halo mass are identical to the 8 largest by stellar mass; the most massive stellar-mass candidate has $M_\star = 6.8 \times 10^{10}\,h^{-1}{\rm M}_\odot$, $M_{\rm vir} = 3.9 \times 10^{12}\,h^{-1}{\rm M}_\odot$, and ${\rm SFR} = 235\,{\rm M}_\odot\,{\rm yr}^{-1}$, ending up at $z = 0$ at the center of the ninth most massive cluster ($M = 1.46 \times 10^{15}\,h^{-1}{\rm M}_\odot$) and tracing back to a $1.8 \times 10^{10}\,h^{-1}{\rm M}_\odot$ halo at $z = 16.7$.[^raw]
- **Most massive quasar host halo at $z = 6.2$:** Has $M_{\rm vir} = 4.85 \times 10^{12}\,h^{-1}{\rm M}_\odot$, $M_\star = 4.7 \times 10^{10}\,h^{-1}{\rm M}_\odot$, and ${\rm SFR} = 218\,{\rm M}_\odot\,{\rm yr}^{-1}$, evolving into the central galaxy of the second most massive cluster at $z = 0$ ($M = 3.39 \times 10^{15}\,h^{-1}{\rm M}_\odot$).[^raw]
- **Black hole masses:** Early massive galaxies in the model host central black holes of $10^8$–$10^9\,{\rm M}_\odot$, exceeding the local $\sim 1/1000$ bulge-mass scaling and requiring radiative accretion efficiencies somewhat above $\sim 0.1\,c^2$.[^raw]
- **Galaxy 2-point correlation function:** For $M_K < -23$ at $z = 0$, the galaxy autocorrelation closely follows a power-law for $r \le 20\,h^{-1}{\rm Mpc}$ in agreement with 2dFGRS, even though the dark matter correlation function deviates strongly from a power-law; luminosity dependence matches observations, while colour-split clustering reproduces the steeper slope for red galaxies with a larger amplitude offset than observed.[^raw]
- **Baryon acoustic oscillations & bias:** Acoustic peaks at $k \sim 0.07$ and $k \sim 0.13\,h\,{\rm Mpc}^{-1}$ survive in distorted form in both the dark matter and galaxy power spectra from $z = 3.06$ to $z = 0$, with linear galaxy bias $b = 2.7$ at $z = 3.06$ ($M_\star > 5.83 \times 10^9\,h^{-1}{\rm M}_\odot$, space density $8 \times 10^{-3}\,h^3\,{\rm Mpc}^{-3}$), $b = 1.15$ at $z = 0.98$ ($M_B < -19$), and antibias $b = 0.92$ at $z = 0$ ($M_B < -17$).[^raw]

## Key Equations & Formalism

- **Critical density for closure:**
  $$\rho_{\rm crit} = \frac{3 H_0^2}{8\pi G}$$
  where $H_0$ is the present-day Hubble constant and $G$ is the gravitational constant; cosmological density parameters $\Omega_{\rm m}$, $\Omega_{\rm b}$, and $\Omega_\Lambda$ are expressed in units of $\rho_{\rm crit}$.[^raw]

- **Hubble constant parametrization:**
  $$H_0 = 100\,h\,{\rm km\,s^{-1}\,Mpc^{-1}}$$
  where $h = 0.73$ in the Millennium Simulation cosmology.[^raw]

- **Total matter density parameter:**
  $$\Omega_{\rm m} = \Omega_{\rm dm} + \Omega_{\rm b}$$
  summing the cold dark matter density $\Omega_{\rm dm}$ and baryon density $\Omega_{\rm b} = 0.045$ to $\Omega_{\rm m} = 0.25$.[^raw]

- **Halo multiplicity function:**
  $$\frac{M^2}{\rho}\frac{{\rm d}n(M,z)}{{\rm d}M}$$
  where $n(M,z)$ is the comoving number density of halos less massive than $M$ and $\rho$ is the mean density of the Universe.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N$ | Total number of dark matter particles ($2160^3$) | dimensionless |
| $z$ | Cosmological redshift ($1+z$ is inverse expansion factor) | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 / 100\,{\rm km\,s^{-1}\,Mpc^{-1}}$) | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter ($\Omega_{\rm dm} + \Omega_{\rm b}$) | dimensionless ($\rho_{\rm crit}$ units) |
| $\Omega_{\rm b}$ | Baryon density parameter at $z=0$ | dimensionless ($\rho_{\rm crit}$ units) |
| $\Omega_\Lambda$ | Dark energy density parameter at $z=0$ | dimensionless ($\rho_{\rm crit}$ units) |
| $\sigma_8$ | RMS linear mass fluctuation in spheres of radius $8\,h^{-1}{\rm Mpc}$ at $z=0$ | dimensionless |
| $n$ | Primordial scalar spectral index | dimensionless |
| $M$ | Halo mass | $h^{-1}\,{\rm M}_\odot$ |
| $n(M,z)$ | Comoving number density of halos less massive than $M$ | $h^3\,{\rm Mpc}^{-3}$ |
| $M_\star$ | Galaxy stellar mass | $h^{-1}\,{\rm M}_\odot$ |
| $b$ | Large-scale linear galaxy bias relative to dark matter | dimensionless |
| $k$ | Comoving wavenumber | $h\,{\rm Mpc}^{-1}$ |

## Data, Mocks & Tools Used

- [Millennium Simulation](../entities/millennium.md) — Core $2160^3$-particle $\Lambda$CDM $N$-body simulation and semi-analytic galaxy catalog generated in this work.[^raw]
- [GADGET2](../entities/gadget2.md) — Custom TreePM gravitational $N$-body code used to evolve the simulation.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Boltzmann code used to compute the input $\Lambda$CDM linear matter power spectrum for the initial conditions.[^raw]
- [2dFGRS](../entities/2df.md) — Spectroscopic galaxy survey used for cosmological parameter consistency and $z = 0$ clustering comparisons.[^raw]
- [SDSS](../entities/sdss.md) — Galaxy survey referenced for low-redshift clustering comparisons and high-redshift quasar space densities.[^raw]
- [WMAP](../entities/wmap.md) — First-year CMB observations used with 2dFGRS to motivate the adopted cosmological parameters.[^raw]

## Entities Mentioned

- [Millennium Simulation](../entities/millennium.md) — Primary simulation presented in the paper.[^raw]
- **Virgo Consortium** (`entities/virgo-consortium`, candidate) — Collaboration that carried out the Millennium Simulation.[^raw]
- [GADGET2](../entities/gadget2.md) — $N$-body simulation code.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Linear Boltzmann solver for initial conditions.[^raw]
- [2dFGRS](../entities/2df.md) — Low-redshift spectroscopic galaxy survey.[^raw]
- [SDSS](../entities/sdss.md) — Imaging and spectroscopic survey.[^raw]
- [WMAP](../entities/wmap.md) — CMB satellite mission.[^raw]
- [HST](../entities/hst.md) — Space telescope referenced for high-redshift galaxy campaigns.[^raw]
- [APM](../entities/apm.md) — Galaxy survey referenced for $z = 0$ clustering comparisons.[^raw]

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Measured across $z \le 12$ and $M \ge 1.7 \times 10^{10}\,h^{-1}{\rm M}_\odot$ and compared against Jenkins et al. (2001) and Press–Schechter.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Acoustic peaks at $k \sim 0.07$ and $0.13\,h\,{\rm Mpc}^{-1}$ tracked in dark matter and galaxy power spectra from $z = 3.06$ to $z = 0$.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Scale- and redshift-dependent galaxy bias ($b = 2.7$ at $z = 3.06$, $b = 1.15$ at $z = 0.98$, $b = 0.92$ at $z = 0$) and luminosity/colour dependence of clustering.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova and AGN feedback (including the new low-redshift "radio mode" in cluster cooling flows) implemented in the semi-analytic model.[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — Present-day descendants of $z \sim 6$ quasar hosts at the centers of rich clusters, regulated by radio-mode AGN feedback.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmological constant $\Lambda$ background and future BAO constraints on dark energy.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Target parameter for next-generation galaxy BAO surveys.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Rich cluster abundances and mass calibration context.[^raw]

## Limitations & Caveats

- The simulation is collisionless dark-matter-only; baryonic physics (gas cooling, star formation, metal enrichment, AGN growth, and feedback) are modeled post-hoc via phenomenological semi-analytic differential equations tuned to low-redshift galaxy observations.[^raw]
- The semi-analytic model produces a stronger clustering amplitude difference between red and blue galaxies at $z = 0$ than observed in 2dFGRS.[^raw]
- High-redshift quasar luminosities in the model require central black holes of $10^8$–$10^9\,{\rm M}_\odot$ (above the local black hole–bulge mass relation) and radiative accretion efficiencies somewhat higher than $\sim 0.1\,c^2$.[^raw]
- Evaluating whether future surveys can measure BAO with the precision needed to constrain the dark energy equation of state requires survey-specific mock catalogs incorporating observational selection criteria and systematics.[^raw]

## Key Figures

- `fig1.eps` — Zoom sequence of the projected dark matter density field in a $15\,h^{-1}{\rm Mpc}$ slab, zooming by factors of four onto a rich galaxy cluster halo and its orbiting substructures.[^raw]
- `fig2.eps` — Differential halo multiplicity function $M^2\rho^{-1}\,{\rm d}n/{\rm d}M$ across redshifts compared to Jenkins et al. (2001) and Press–Schechter predictions.[^raw]
- `fig3a.eps` — Projected dark matter distribution in a $10\,h^{-1}{\rm Mpc}$ cube around a first quasar candidate at $z = 6.2$.[^raw]
- `fig3b.eps` — Semi-analytic galaxies overlaid on dark matter density around the first quasar candidate at $z = 6.2$, sized by stellar mass and coloured by rest-frame $B - V$.[^raw]
- `fig3c.eps` — Projected dark matter distribution in a $10\,h^{-1}{\rm Mpc}$ cube around the $z = 0$ cluster descendant of the first quasar candidate.[^raw]
- `fig3d.eps` — Semi-analytic galaxies overlaid on dark matter density in the $z = 0$ cluster descendant, showing red galaxies that fell into the cluster.[^raw]
- `fig4.eps` — Galaxy 2-point correlation function at $z = 0$ for $M_K < -23$ compared to 2dFGRS data and the non-power-law dark matter correlation function.[^raw]
- `fig5.eps` — Galaxy 2-point correlation function at $z = 0$ split by $b_J$-band luminosity (left) and colour (right) compared to 2dFGRS observations.[^raw]
- `fig6.eps` — Dark matter and galaxy power spectra divided by a linear CDM-only power spectrum at $z = 3.06$, $z = 0.98$, and $z = 0$, highlighting the surviving baryon acoustic oscillations.[^raw]
- `si_fig1.eps` — Supplementary Information figure (caption not included in extracted text).[^raw]
- `si_fig2a.eps` — Supplementary Information figure (caption not included in extracted text).[^raw]
- `si_fig2b.eps` — Supplementary Information figure (caption not included in extracted text).[^raw]
- `si_fig3.eps` — Supplementary Information figure (caption not included in extracted text).[^raw]
- `si_fig4.eps` — Supplementary Information figure (caption not included in extracted text).[^raw]
- `si_fig5.eps` — Supplementary Information figure (caption not included in extracted text).[^raw]

[^raw]: Springel, Volker (2005). "Simulations of the formation, evolution and clustering of galaxies and quasars." 2005Natur.435..629S.
