---
type: Source
title: "The mass function of dark matter haloes"
description: "Combines Virgo Consortium N-body simulations across four CDM cosmologies to establish a universal dark matter halo mass function accurate to better than 20% over four orders of magnitude in mass."
tags: ["cosmology", "halo-mass-function", "n-body-simulations"]
aliases: ["2001MNRAS.321..372J", "astro-ph/0005260"]
bibcode: "2001MNRAS.321..372J"
arxiv: "astro-ph/0005260"
doi: "10.1046/j.1365-8711.2001.04029.x"
year: 2001
first_author: "Jenkins, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001MNRAS.321..372J"
sources:
  - id: "raw"
    resource: "../../raw/2001MNRAS.321..372J"
    title: "The mass function of dark matter haloes"
    author: "human:jenkins"
    last_modified: "2001-01-01T00:00:00Z"
---

# Jenkins (2001): The mass function of dark matter haloes

## Summary

Jenkins et al. (2001) combine a suite of N-body simulations carried out by the Virgo Consortium—including two $10^9$-particle "Hubble Volume" simulations of $\tau$CDM and $\Lambda$CDM cosmologies—with additional SCDM and OCDM runs to measure the abundance of dark matter halos over more than four orders of magnitude in mass ($\sim 3 \times 10^{11}$ to $\sim 5 \times 10^{15}\,h^{-1}M_\odot$ at $z=0$).[^raw] By overlapping simulations whose box volumes span more than four orders of magnitude and whose mass resolutions span more than two orders of magnitude, the authors quantify systematic and numerical uncertainties across both friends-of-friends (FOF) and spherical overdensity (SO) halo finders.[^raw]

They demonstrate that when halos are defined using a fixed FOF linking length ($b = 0.2$) independent of cosmological density $\Omega$, the differential mass function expressed in the $f$–$\ln\sigma^{-1}$ plane is nearly universal—independent of redshift, power spectrum shape, $\Omega_0$, and $\Lambda_0$—over $-1.2 \le \ln\sigma^{-1} \le 1.05$.[^raw] They provide a simple four-parameter fitting formula accurate to better than $20\%$ across this entire range, confirming that standard Press–Schechter theory overpredicts $M_*$ halos and underpredicts massive clusters while showing close agreement with the ellipsoidal-collapse-motivated Sheth–Tormen form.[^raw]

## Key Claims & Measurements

- **Mass and redshift coverage:** The combined simulation suite probes halo masses from $\sim 3 \times 10^{11}$ to $\sim 5 \times 10^{15}\,h^{-1}M_\odot$ at $z=0$ (and $\sim 10^{11}$ to $10^{16}\,h^{-1}M_\odot$ in standard cosmologies), covering $-1.2 \le \ln\sigma^{-1} \le 1.05$, $0.3 \le \Omega \le 1.0$, and effective spectral indices $-2.3 \lesssim n_{\rm eff} \lesssim -0.7$ out to $z \sim 5$.[^raw]
- **Systematic uncertainty by halo finder:** Systematic discrepancies across overlapping simulations are below $\sim 10\%$ for FOF halos (requiring $\ge 20$ particles per halo) and up to $\sim 30\%$ for SO halos (requiring $\ge 100$ particles per halo due to resolution effects on inner halo structure).[^raw]
- **Universal FOF(0.2) fitting formula accuracy:** Using a constant linking length $b = 0.2$ independent of $\Omega$, the universal fit $f(M) = 0.315\,\exp[-|\ln\sigma^{-1}+0.61|^{3.8}]$ matches all simulation outputs to better than $20\%$ fractional accuracy across $-1.2 \le \ln\sigma^{-1} \le 1$.[^raw] Open models with $\Omega = 0.3$ lie slightly high relative to the fit by $\sim 10\%$.[^raw]
- **Comparison to Sheth–Tormen:** A free three-parameter fit of the Sheth–Tormen functional form without enforcing the unit-mass normalization constraint yields $A = 0.353$, $p = 0.175$, and $a = 0.73$ (placing $0.84$ of the total mass in halos).[^raw]
- **Choice of overdensity definition:** Defining halo linking length or overdensity via the spherical collapse model ($\mathrm{FOF}(0.164)$ or $\mathrm{SO}(324)$ for $\Lambda$CDM at $z=0$) introduces a weak systematic redshift trend in low-density cosmologies, whereas fixing $b = 0.2$ removes most of this trend and places $\Lambda$CDM and OCDM on the same universal locus.[^raw]

## Key Equations & Formalism

- **Universal halo mass function fitting formula:**
  $$f(M) = 0.315\,\exp\left[-\left|\ln\sigma^{-1} + 0.61\right|^{3.8}\right]$$
  valid over $-1.2 \le \ln\sigma^{-1} \le 1.05$ for $\mathrm{FOF}(0.2)$ halos, where $\sigma^2(M,z)$ is the linear density variance smoothed with a spherical top-hat filter enclosing mass $M$ in the mean.[^raw]
- **Bond & Efstathiou (1984) transfer function** (used for initial conditions of $\tau$CDM, SCDM, OCDM, and $\Lambda$CDM-gif):
  $$T(k) = \frac{1}{\left[1 + \left(aq + (bq)^{3/2} + (cq)^2\right)^{\nu}\right]^{1/\nu}}$$
  where $q = k/\Gamma$, $a = 6.4\,h^{-1}{\rm Mpc}$, $b = 3\,h^{-1}{\rm Mpc}$, $c = 1.7\,h^{-1}{\rm Mpc}$, and $\nu = 1.13$.[^raw]
- **Poisson RMS uncertainty in Gaussian-smoothed mass functions:**
  $$\frac{\delta F_{\rm RMS}}{F} \simeq 1.88 \left(V_{\rm sim}\frac{{\rm d}n}{{\rm d}\log_{10}M}\right)^{-1/2}\exp\left(-\frac{\alpha^2}{79}\right)$$
  where $F \equiv {\rm d}n/{\rm d}M \propto M^{-\alpha}$ is smoothed with a Gaussian kernel of RMS width $0.08$ in $\log_{10}(M)$ (which amplifies $F$ by $\approx \exp(\alpha^2/59)$), and $V_{\rm sim}$ is the simulation volume.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Halo mass | $h^{-1}M_\odot$ |
| $n(M)$ | Cumulative comoving number density of halos with mass $< M$ | $h^3\,{\rm Mpc}^{-3}$ |
| $F$ | Differential mass function ${\rm d}n/{\rm d}M$ | $h^4\,{\rm Mpc}^{-3}\,M_\odot^{-1}$ |
| $\sigma(M, z)$ | RMS linear density fluctuation in a spherical top-hat enclosing mass $M$ | dimensionless |
| $f(M)$ | Universal multiplicity function in $\ln\sigma^{-1}$ | dimensionless |
| $b$ | Friends-of-friends linking length in units of mean interparticle spacing $n^{-1/3}$ | dimensionless |
| $\kappa$ | Spherical overdensity mean interior overdensity threshold | dimensionless |
| $\Omega_0$ | Present-day matter density parameter | dimensionless |
| $\Lambda_0$ | Present-day cosmological constant density parameter | dimensionless |
| $\Gamma$ | CDM power spectrum shape parameter | dimensionless |
| $\sigma_8$ | RMS linear density fluctuation in $8\,h^{-1}{\rm Mpc}$ spheres at $z=0$ | dimensionless |
| $n_{\rm eff}$ | Effective power spectrum slope evaluated at $\sigma = 0.5$ | dimensionless |
| $T(k)$ | Linear matter transfer function | dimensionless |

## Data, Mocks & Tools Used

- **Virgo Consortium N-body Simulations** (`entities/virgo-consortium`, candidate) — Suite of $\tau$CDM, $\Lambda$CDM, SCDM, and OCDM simulations (`-gif`, `-int`, `-virgo`, `-512`, and $10^9$-particle Hubble Volume `-hub` runs) used to measure halo mass functions.[^raw]
- **Hubble Volume Simulations** (`entities/hubble-volume`, candidate) — $10^9$-particle N-body runs in $8\,h^{-3}{\rm Gpc}^3$ ($\tau$CDM) and $27\,h^{-3}{\rm Gpc}^3$ ($\Lambda$CDM) boxes probing massive clusters ($>10^{15}\,h^{-1}M_\odot$) with small Poisson errors.[^raw]
- **CMBFAST** (`entities/cmbfast`, candidate) — Boltzmann code used to compute the linear transfer function for the $\Lambda$CDM-hub and $\Lambda$CDM-512 simulations assuming $h=0.7$ and $\Omega_{\rm baryon}h^2 = 0.0196$.[^raw]
- **Friends-of-Friends (FOF) & Spherical Overdensity (SO) halo finders** (`entities/fof-halo-finder`, candidate) — Group-finding algorithms used to identify dark matter halos at linking lengths $b=0.2, 0.164$ and overdensities $\kappa=180, 324$.[^raw]

## Entities Mentioned

- **Virgo Consortium** (`entities/virgo-consortium`, candidate) — Collaboration that produced the primary $\tau$CDM, $\Lambda$CDM, SCDM, and OCDM N-body simulations analyzed.[^raw]
- **Hubble Volume Simulations** (`entities/hubble-volume`, candidate) — Flagship $10^9$-particle cosmological simulations anchoring the high-mass cluster tail.[^raw]
- **CMBFAST** (`entities/cmbfast`, candidate) — Code used to generate transfer functions for the $\Lambda$CDM-512 and $\Lambda$CDM-hub runs.[^raw]

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Core subject: empirical calibration and universal fitting formula for ${\rm d}n/{\rm d}\ln M$ across CDM cosmologies.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating application: using massive cluster abundances and evolution to constrain $\sigma_8$ and $\Omega_0$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Theoretical context via Press–Schechter and Sheth–Tormen excursion-set / ellipsoidal collapse predictions.[^raw]

## Limitations & Caveats

- **Low-mass tail:** The analysis does not test analytic predictions for the very low-mass tail ($\ln\sigma^{-1} < -1.2$), leaving open whether all mass resides in halos or a truly diffuse component exists.[^raw]
- **Particle-number resolution:** SO halo abundances are systematically suppressed near the lower mass limit in coarse-resolution simulations, requiring $\sim 100$ particles per halo compared to $\sim 20$ for FOF.[^raw]
- **High-mass sensitivity:** The spread between simulation curves increases at large $\ln\sigma^{-1}$ because the steepness of the exponential tail makes abundance measurements sensitive to small systematic shifts in cluster mass.[^raw]
- **Algorithmic ambiguity:** Halo boundaries depend on the group-finder definition (FOF bridging of adjacent halos vs. SO centering and spherical symmetry assumptions) and differ from observational cluster definitions.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Jenkins, A. (2001). "The mass function of dark matter haloes." 2001MNRAS.321..372J.
