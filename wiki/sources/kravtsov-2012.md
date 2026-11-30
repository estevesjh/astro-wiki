---
type: Source
title: "Formation of Galaxy Clusters"
description: "Comprehensive review of galaxy cluster formation from hierarchical dark matter collapse to intracluster medium thermodynamics, scaling relations, and cosmological tests."
tags: ["cluster-cosmology", "intracluster-medium", "modified-gravity"]
aliases: ["2012ARA&A..50..353K", "1205.5556"]
bibcode: "2012ARA&A..50..353K"
arxiv: "1205.5556"
doi: "10.48550/arXiv.1205.5556"
year: 2012
first_author: "Kravtsov, Andrey V."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012ARA&A..50..353K"
sources:
  - id: "raw"
    resource: "../../raw/2012ARA&A..50..353K"
    title: "Formation of Galaxy Clusters"
    author: "human:kravtsov"
    last_modified: "2012-01-01T00:00:00Z"
---

# Kravtsov (2012): Formation of Galaxy Clusters

## Summary
This review synthesizes the theoretical and observational understanding of galaxy cluster formation within the $\Lambda$CDM hierarchical structure formation paradigm.[^raw] Clusters form from the collapse of the largest gravitationally bound overdensities in the initial density field, driven primarily by dissipationless dark matter (DM) and gravity, while their observable baryonic components—galaxies and the hot X-ray-emitting intracluster medium (ICM)—are shaped by adiabatic compression, accretion shocks, radiative cooling, star formation, and energetic feedback from supernovae and active galactic nuclei (AGN).[^raw]

The authors delineate regimes where theoretical predictions are highly accurate (such as DM halo structure, the halo mass function, and cluster clustering) from regimes where baryonic physics introduces significant uncertainty (such as cluster cores, total gas and stellar fractions, and non-thermal ICM processes).[^raw] Outside cluster cores, at intermediate radii $r_{2500} \lesssim r \lesssim r_{500}$, ICM thermodynamic profiles follow near-self-similar scaling with total mass for $k_B T \gtrsim 2\text{--}3\ \mathrm{keV}$, enabling low-scatter mass proxies for cosmology.[^raw] The review also outlines how cluster abundance and clustering constrain primordial non-Gaussianity ($f_{\rm NL}$) and deviations from General Relativity (GR) such as $f(R)$ and braneworld modified gravity models.[^raw]

## Key Claims & Measurements
- Early dynamical mass estimates of Coma and Virgo implied total gravitating masses exceeding stellar masses in cluster galaxies by factors of $\sim 200\text{--}400$, motivating the dark matter hypothesis, later confirmed by extended X-ray bremsstrahlung emission and the [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) ($\Delta T / T \sim 10^{-4}\text{--}10^{-5}$).[^raw]
- Within $R_{500}$, the hot ICM gas mass is on average roughly ten times the stellar mass in galaxies, with the stellar-to-gas mass ratio decreasing systematically from $M_{\ast,500}/M_{\rm g,500} \approx 0.2$ at group scales ($M_{500} \sim \mathrm{few} \times 10^{13}\ M_\odot$) to $\approx 0.05$ in massive clusters ($M_{500} \sim 10^{15}\ M_\odot$).[^raw]
- Heavy-element abundance in the ICM averages roughly one-third of the solar value (a fraction of one percent by mass) and decreases with radius.[^raw]
- Rescaled electron number densities $n_e E^{-2}(z)$ become independent of cluster temperature (matching self-similar expectations) at $r \sim R_{500}$, and at $r = R_{2500}$ for $k_B T \gtrsim 3\ \mathrm{keV}$, whereas inner cores ($0.15 R_{500}$) show strong departures and larger scatter driven by cooling and feedback.[^raw]
- In the intermediate radial range $r_{2500} \lesssim r \lesssim r_{500}$, radial profiles of gas density, temperature, and pressure scale nearly self-similarly for systems with $k_B T \gtrsim 2\text{--}3\ \mathrm{keV}$, providing robust mass proxies such as core-excised X-ray luminosity, temperature, gas mass, and $Y_{\rm X}$.[^raw]
- Future high-sensitivity X-ray cluster surveys combining number counts and cluster power spectra (with [Planck](../entities/planck.md) priors) are projected to constrain primordial non-Gaussianity to $\sigma_{f_{\rm NL}} \approx 5\text{--}10$.[^raw]
- A future X-ray sample of $\sim 2000$ massive clusters at $z < 2$ (100 clusters in each of 20 redshift bins) with well-calibrated masses can distinguish $\Lambda$CDM from a Dvali-Gabadadze-Porrati (DGP) braneworld modified-gravity model having the same expansion history.[^raw]

## Key Equations & Formalism
- Critical density of the Universe and overdensity radius $R_{500}$:
  $$\rho_{\rm c}(z) = \frac{3H(z)^2}{8\pi G}, \qquad \Delta_c = 500\,\rho_{\rm c}(z)$$
  where $H(z)$ is the Hubble function, $G$ is the gravitational constant, and $R_{500}$ is the radius enclosing a mean overdensity $\Delta_c = 500\rho_{\rm c}(z)$.[^raw]
- Integrated X-ray mass proxy $Y_{\rm X}$:
  $$Y_{\rm X} = M_{\rm g,500}\, T$$
  defined as the product of the hot gas mass within $R_{500}$ and the ICM temperature $T$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $H(z)$ | Hubble expansion function | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $\rho_{\rm c}(z)$ | Critical density of the Universe | $\mathrm{g\,cm^{-3}}$ or $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\Delta_c$ | Mean overdensity threshold relative to $\rho_{\rm c}(z)$ | dimensionless (e.g., 500) |
| $R_{500}, R_{2500}$ | Radius enclosing mean overdensity $500\rho_{\rm c}$ or $2500\rho_{\rm c}$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $M_{500}, M_{200}$ | Total mass enclosed within $R_{500}$ or $R_{200}$ | $M_\odot$ |
| $M_{\rm g,500}$ | Hot ICM gas mass within $R_{500}$ | $M_\odot$ |
| $M_{\ast,500}$ | Stellar mass in galaxies within $R_{500}$ | $M_\odot$ |
| $n_e$ | ICM electron number density | $\mathrm{cm^{-3}}$ |
| $T, k_B T$ | ICM temperature | $\mathrm{K}$ or $\mathrm{keV}$ |
| $Y_{\rm X}$ | Product of gas mass within $R_{500}$ and ICM temperature | $M_\odot\,\mathrm{keV}$ |
| $\nu$ | Peak height of initial density perturbation | dimensionless |
| $D(z), G(z)$ | Linear growth factor of density perturbations | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $f_{\rm NL}$ | Primordial non-Gaussianity parameter | dimensionless |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray imaging and spectroscopy of Abell 1689 and ICM electron density profiles.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray spectroscopy of cool cores, temperature profiles, and electron density profiles out to $R_{500}$.[^raw]
- [Hubble Space Telescope](../entities/hst.md) — Optical imaging of Abell 1689 and gravitational lensing arcs.[^raw]
- [South Pole Telescope](../entities/spt-sz.md) — SZ detection of SPT-CL J2106-5844 at $z = 1.133$ ($M_{200} \approx 1.3 \times 10^{15}\ M_\odot$).[^raw]
- [Magellan](../entities/magellan.md) and [Spitzer](../entities/spitzer.md) — Optical (LDSS3) and mid-infrared (IRAC) imaging of SPT-CL J2106-5844.[^raw]
- Cosmological hydrodynamical simulations (including radiative cooling, star formation, and supernova galactic winds) — compared against observed X-ray temperature profiles.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observations of cluster cores and $n_e$ profiles.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray temperature and density profile measurements.[^raw]
- [Hubble Space Telescope](../entities/hst.md) — Optical imaging and strong lensing arcs in Abell 1689.[^raw]
- [South Pole Telescope](../entities/spt-sz.md) — High-redshift SZ cluster discovery.[^raw]
- [Magellan](../entities/magellan.md) — Optical follow-up imaging.[^raw]
- [Spitzer](../entities/spitzer.md) — Mid-infrared follow-up imaging.[^raw]
- [Planck](../entities/planck.md) — CMB priors on Gaussian perturbations for $f_{\rm NL}$ forecasts.[^raw]
- [DES](../entities/des.md), [Pan-STARRS](../entities/pan-starrs.md), [Euclid](../entities/euclid.md), [eROSITA](../entities/erosita.md), and **Wide Field X-ray Telescope (WFXT)** (`entities/wfxt`, candidate) — Upcoming optical/near-IR and X-ray cluster surveys.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Using cluster abundance and clustering to constrain $\sigma_8$, dark energy, $f_{\rm NL}$, and gravity.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Universal dependence on peak height $\nu$ in $\Lambda$CDM and modified gravity.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Inverse Compton scattering of CMB photons off hot ICM electrons.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova and AGN heating regulating cooling flows and raising ICM entropy.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Massive central ellipticals with suppressed star formation.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Diffuse stellar component in and around cluster galaxies.[^raw]
- [Dark Energy](../concepts/dark-energy.md) and [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological constraints from cluster growth and geometry.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Cluster bias as a function of peak height $\nu$ and scale-dependent bias in $f(R)$ gravity and primordial non-Gaussianity.[^raw]

## Limitations & Caveats
- Theoretical predictions for cluster cores ($r \lesssim R_{2500}$), total gas and stellar fractions, and non-thermal ICM processes remain uncertain due to incomplete modeling of radiative cooling, star formation, and AGN/SN feedback.[^raw]
- Statistical power of future large cluster surveys will place stringent demands on controlling theoretical systematics in cluster mass–observable scaling relations and the halo mass function.[^raw]
- In modified gravity models (e.g., $f(R)$ and DGP), Birkhoff's theorem no longer holds, preventing a straightforward analytical extension of the standard spherical collapse model.[^raw]
- Stellar component evolution in clusters is noted by the authors as still a work in progress and only briefly covered in this review.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Kravtsov, Andrey V. (2012). "Formation of Galaxy Clusters." 2012ARA&A..50..353K.
