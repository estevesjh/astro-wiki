---
type: Source
title: "Theoretical Models of the Halo Occupation Distribution: Separating Central and Satellite Galaxies"
description: "Decomposes the galaxy halo occupation distribution in SPH and semi-analytic models into central and satellite components, establishing a step-plus-power-law parameterization and a Gaussian-plus-Schechter conditional mass function."
tags: ["cosmology", "halo-occupation-distribution", "galaxy-formation"]
aliases: ["2005ApJ...633..791Z", "astro-ph/0408564"]
bibcode: "2005ApJ...633..791Z"
arxiv: "astro-ph/0408564"
doi: "10.48550/arXiv.astro-ph/0408564"
year: 2005
first_author: "Zheng, Zheng"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005ApJ...633..791Z"
sources:
  - id: "raw"
    resource: "../../raw/2005ApJ...633..791Z"
    title: "Theoretical Models of the Halo Occupation Distribution: Separating Central and Satellite Galaxies"
    author: "human:zheng"
    last_modified: "2005-01-01T00:00:00Z"
---

# Zheng (2005): Theoretical Models of the Halo Occupation Distribution: Separating Central and Satellite Galaxies

## Summary

Zheng et al. (2005) investigate the Halo Occupation Distribution (HOD) $P(N|M)$ by separating the contributions of central and satellite galaxies in a smoothed particle hydrodynamics (SPH) simulation and the GALFORM semi-analytic (SA) galaxy formation model.[^raw] Using the same $\Lambda$CDM cosmological model ($\Omega_m = 0.4$, $\Omega_\Lambda = 0.6$, $\Omega_b = 0.02 h^{-2}$, $h = 0.65$, $n = 0.95$, $\sigma_8 = 0.8$) and identical friends-of-friends dark matter halos, both theoretical approaches yield remarkably consistent HOD shapes when galaxy samples are matched by mean space density.[^raw]

In both models, the total mean occupation function $\langle N(M) \rangle$ for galaxies above a baryonic mass threshold decomposes into a smoothed step function for central galaxies and a power law for satellite galaxies.[^raw] Because a halo hosts either zero or one central galaxy (a Bernoulli distribution) while satellite counts follow a nearly Poisson distribution at fixed halo mass, the total $P(N|M)$ naturally transitions from sub-Poisson width at low halo masses to Poisson width at high masses.[^raw]

The authors also examine the dependence of the HOD on stellar population age and baryonic mass threshold, finding that central galaxy properties drive key features such as a local minimum in the occupation of young galaxies at $M \sim 10 M_{\rm min}$ and a nearly linear scaling between $M_{\rm min}$ and the satellite mass scale $M_1$.[^raw] Finally, they show via the SA model that the conditional galaxy baryonic mass function (CMF) and conditional luminosity function (CLF) at fixed halo mass are not well described by a single Schechter function, but instead require a high-mass Gaussian bump for central galaxies plus a truncated Schechter function for satellites.[^raw]

## Key Claims & Measurements

- **Fiducial cosmology and simulation setup:** The SPH simulation evolves $144^3$ gas and $144^3$ dark matter particles in a $50\,h^{-1}\,\mathrm{Mpc}$ box from $z = 49$ to $z = 0$ with comoving gravitational softening of $7\,h^{-1}\,\mathrm{kpc}$, assuming $\Omega_m = 0.4$, $\Omega_\Lambda = 0.6$, $\Omega_b = 0.02 h^{-2}$, $h = 0.65$, $n = 0.95$, and $\sigma_8 = 0.8$.[^raw]
- **Matched space-density thresholds:** The SPH baryonic mass resolution limit (64 SPH particles) is $5.42 \times 10^{10}\,M_\odot$, giving a galaxy space density $\bar{n}_g = 0.02\,h^3\,\mathrm{Mpc}^{-3}$ (roughly $M_r = -18.6$ or $0.18 L_*$); the same space density in the SA model corresponds to a baryonic mass threshold of $1.45 \times 10^{10}\,M_\odot$.[^raw]
- **Smooth central step:** Scatter in the central galaxy baryonic mass–halo mass relation smooths the central occupation function $\langle N_{\rm cen}(M) \rangle$, which rises from $0.1$ to $0.9$ over a factor of $\sim 2\text{--}3$ in halo mass.[^raw]
- **Satellite power law and Poisson statistics:** Satellite mean occupation follows $\langle N_{\rm sat}(M) \rangle \propto M^\alpha$ with $\alpha \approx 1$, and $P(N_{\rm sat}|\langle N_{\rm sat} \rangle)$ is close to a Poisson distribution across $\langle N_{\rm sat} \rangle = 0.5$ to $15$, with $\langle N(N-1) \rangle^{1/2}/\langle N \rangle \approx 1$ where $\langle N_{\rm sat} \rangle > 1$.[^raw]
- **Sub-Poisson total scatter:** Because $N_{\rm cen}(N_{\rm cen}-1) \equiv 0$, the total galaxy occupation width $\langle N(N-1) \rangle^{1/2}/\langle N \rangle$ is substantially below unity at low halo masses and approaches unity at high masses where satellites dominate.[^raw]
- **Linear $M_1$–$M_{\rm min}$ scaling:** Across baryonic mass thresholds, the halo mass $M_1$ hosting an average of one satellite scales nearly linearly with the minimum central halo mass $M_{\rm min}$, with $M_1 \approx 14 M_{\rm min}$ in the SPH simulation and $M_1 \approx 18 M_{\rm min}$ in the SA model.[^raw]
- **Young-galaxy occupation dip:** Dividing the $\bar{n}_g = 0.02\,h^3\,\mathrm{Mpc}^{-3}$ sample in half by stellar population age produces a local minimum in the mean occupation of young galaxies at $M \sim 10 M_{\rm min}$, where halos are too massive to host a young central galaxy yet not massive enough to host satellites.[^raw]
- **Non-Schechter CMF/CLF:** The conditional galaxy mass function at fixed halo mass exhibits a distinct high-mass Gaussian bump produced by central galaxies on top of a truncated Schechter function for satellites.[^raw]

## Key Equations & Formalism

- **Mean halo occupation function:**
  $$\langle N(M) \rangle \equiv \sum_{N=0}^{\infty} N P(N|M) = \langle N_{\rm cen}(M) \rangle + \langle N_{\rm sat}(M) \rangle$$
  where $P(N|M)$ is the probability that a halo of virial mass $M$ hosts $N$ galaxies of a given class, decomposed into central and satellite components.[^raw]
- **Parameterized central galaxy mean occupation:**
  $$\langle N_{\rm cen}(M) \rangle = \frac{1}{2}\left[1 + \mathrm{erf}\left(\frac{\log M - \log M_{\rm min}}{\sigma_{\log M}}\right)\right]$$
  where $\mathrm{erf}(x) = \frac{2}{\sqrt{\pi}} \int_0^x e^{-t^2}\,dt$, $M_{\rm min}$ is the characteristic minimum halo mass where $\langle N_{\rm cen} \rangle = 0.5$, and $\sigma_{\log M}$ is the transition width.[^raw]
- **Relationship between halo-mass transition width and baryonic-mass scatter:**
  $$\sigma_{\log M} = \frac{\sigma_{\log M_{\rm gal}}}{\mu}$$
  where $\sigma_{\log M_{\rm gal}}$ is the scatter in $\log M_{\rm gal}$ at fixed halo mass and $\langle M_{\rm gal} \rangle \propto M^\mu$ near $M_{\rm min}$.[^raw]
- **Simple three-parameter satellite power law:**
  $$\langle N_{\rm sat}(M) \rangle = \left(\frac{M}{M_1}\right)^\alpha$$
  where $M_1$ is the halo mass hosting on average one satellite galaxy and $\alpha \approx 1$ is the high-mass power-law slope.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Dark matter halo virial mass | $M_\odot$ or $h^{-1}\,M_\odot$ |
| $M_{\rm min}$ | Characteristic minimum halo mass for a central galaxy ($\langle N_{\rm cen} \rangle = 0.5$) | $M_\odot$ or $h^{-1}\,M_\odot$ |
| $M_1$ | Halo mass hosting an average of one satellite galaxy | $M_\odot$ or $h^{-1}\,M_\odot$ |
| $M_{\rm gal}$ | Galaxy baryonic mass | $M_\odot$ |
| $P(N\|M)$ | Probability that a halo of mass $M$ contains $N$ galaxies | dimensionless |
| $\langle N(M) \rangle$ | Total mean halo occupation number at halo mass $M$ | dimensionless |
| $\langle N_{\rm cen}(M) \rangle$ | Mean occupation number of central galaxies | dimensionless ($\in [0, 1]$) |
| $\langle N_{\rm sat}(M) \rangle$ | Mean occupation number of satellite galaxies | dimensionless |
| $\sigma_{\log M}$ | Logarithmic halo-mass transition width of $\langle N_{\rm cen}(M) \rangle$ | dex |
| $\sigma_{\log M_{\rm gal}}$ | Scatter in $\log M_{\rm gal}$ at fixed halo mass | dex |
| $\alpha$ | Power-law slope of the satellite mean occupation $\langle N_{\rm sat}(M) \rangle$ | dimensionless |
| $\bar{n}_g$ | Mean comoving space density of a galaxy sample | $h^3\,\mathrm{Mpc}^{-3}$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational galaxy clustering and luminosity function ($M_r$) benchmarks compared against theoretical HOD predictions.[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Observational clustering and conditional luminosity function comparisons for color/spectral-type splits.[^raw]
- **GALFORM** (`entities/galform`, candidate) — Monte Carlo merger-tree semi-analytic galaxy formation model run on the SPH halo population (10 realizations for the 70 most massive halos, 40 realizations per $\Delta\log M = 0.1$ bin for lower-mass halos).[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational survey used to compare luminosity- and color-dependent clustering and HOD parameterizations.[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Redshift survey referenced for early/late galaxy clustering and CLF cosmological constraints.[^raw]
- **GALFORM** (`entities/galform`, candidate) — Semi-analytic model used to compute galaxy HODs, CMFs, and CLFs across multiple halo realizations.[^raw]

## Concepts Covered

- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Central-satellite decomposition of $P(N|M)$, $\langle N_{\rm cen}(M) \rangle$, $\langle N_{\rm sat}(M) \rangle$, and 3- to 5-parameter HOD fits.[^raw]
- [Halo Model](../concepts/halo-model.md) — Framework linking $P(N|M)$ and intra-halo galaxy distributions to two-point correlation functions and higher-order clustering.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Highlighted as a mass-sensitive observable that, combined with HOD modeling, can tighten $\Omega_m$ and $\sigma_8$ constraints.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Conditional baryonic mass function (CMF) and conditional luminosity function (CLF) decomposed into central Gaussian and satellite Schechter components.[^raw]
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Age-split HODs showing central-age vs. halo-mass correlation and the $M \sim 10 M_{\rm min}$ dip in young galaxies.[^raw]

## Limitations & Caveats

- **Baryonic mass vs. luminosity selection:** Theoretical samples are defined by baryonic mass thresholds rather than observed optical luminosities; scatter in stellar mass-to-light ratios will broaden $\sigma_{\log M}$ for luminosity-selected samples.[^raw]
- **Age definition mismatch:** Stellar population age is defined as the median stellar lookback time in the SPH simulation versus the mass-weighted mean lookback time in the SA model, though only rank-order ages are used.[^raw]
- **Simulation volume and mass resolution:** The $50\,h^{-1}\,\mathrm{Mpc}$ SPH box limits statistics for rare massive halos and restricts the largest resolved SPH sample to $\bar{n}_g = 0.02\,h^3\,\mathrm{Mpc}^{-3}$ ($M_{\rm gal} \ge 5.42 \times 10^{10}\,M_\odot$).[^raw]
- **Assumed cosmology and spatial tracing:** The models adopt $\Omega_m = 0.4, \sigma_8 = 0.8$, and assume satellite galaxies trace the underlying dark matter distribution within halos, which requires direct empirical testing in groups and clusters.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Zheng, Zheng (2005). "Theoretical Models of the Halo Occupation Distribution: Separating Central and Satellite Galaxies." 2005ApJ...633..791Z.
