---
type: Source
title: "Analytic model for galaxy and dark matter clustering"
description: "Formulates the modern halo model for the nonlinear dark matter power spectrum, galaxy clustering, and galaxy-matter cross-correlation using Press-Schechter/Sheth-Tormen halos, NFW-like profiles, and halo occupation moments."
tags: ["cosmology", "halo-model", "large-scale-structure"]
aliases: ["2000MNRAS.318..203S", "astro-ph/0001493"]
bibcode: "2000MNRAS.318..203S"
arxiv: "astro-ph/0001493"
doi: "10.48550/arXiv.astro-ph/0001493"
year: 2000
first_author: "Seljak, Uroš"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000MNRAS.318..203S"
sources:
  - id: "raw"
    resource: "../../raw/2000MNRAS.318..203S"
    title: "Analytic model for galaxy and dark matter clustering"
    author: "human:seljak"
    last_modified: "2000-01-01T00:00:00Z"
---

# Seljak (2000): Analytic model for galaxy and dark matter clustering

## Summary
Seljak (2000) develops an analytic halo model to compute the nonlinear power spectra of dark matter, galaxies, and their cross-correlation by partitioning all matter into virialized halos described by a mass function, halo bias, and mass-dependent density profiles.[^raw] The total power spectrum is decomposed into a two-halo (halo-halo) correlation term dominating on large scales and a one-halo (Poisson) intra-halo term dominating on small scales, reproducing N-body nonlinear dark matter power spectra when halo concentration decreases with increasing halo mass.[^raw]

Extending the formalism to galaxies via the mean number $\langle N\rangle(M)$, the pair-weighted number $\langle N(N-1)\rangle^{1/2}(M)$, and a central galaxy in most halos, the model explains why the galaxy correlation function is a power law over several decades in scale while dark matter clustering in CDM is not.[^raw] It further demonstrates that galaxy bias is generically scale-dependent and nonmonotonic, that red/elliptical galaxies can exhibit scale-dependent bias even on large scales, and that galaxy-dark matter cross-correlations (such as galaxy-galaxy lensing) reflect a mass-function-weighted convolution of group and cluster halos on scales $\gtrsim 100\,h^{-1}\mathrm{kpc}$ rather than an isolated $L_*$ galaxy halo profile.[^raw]

## Key Claims & Measurements
- In a flat $\Lambda$CDM cosmology ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $\sigma_8 = 0.9$), the halo model matches the Peacock & Dodds (1997) nonlinear dark matter power spectrum for both $\alpha = -1.5$ with $c(M) = 6(M/M_*)^{-0.15}$ ($\delta_{\rm vir} = 200$) and $\alpha = -1$ with $c(M) = 10(M/M_*)^{-0.2}$ ($\delta_{\rm vir} = 340$) using the Sheth & Tormen (1999) mass function ($a = 0.707$, $p = 0.3$).[^raw]
- Adopting a shallower concentration-mass slope $\beta > -0.13$ with $\alpha = -1$ underpredicts the nonlinear power spectrum at $k > 10\,h\mathrm{Mpc}^{-1}$; subhalos contribute $<10\%$ of total halo mass and have a mass function an order of magnitude below isolated halos, so they cannot resolve this deficit.[^raw]
- Different halo mass intervals dominate the one-halo dark matter Poisson term $P^P_{\rm dm}(k)$ at different scales: $M > 10^{14}\,h^{-1}M_\odot$ for $k < 1\,h\mathrm{Mpc}^{-1}$, $10^{13} < M < 10^{14}\,h^{-1}M_\odot$ around $k \sim 10\,h\mathrm{Mpc}^{-1}$, and $10^{12} < M < 10^{13}\,h^{-1}M_\odot$ around $k \sim 100\,h\mathrm{Mpc}^{-1}$.[^raw]
- When the galaxy number per halo grows slower than halo mass $M$, $\langle N\rangle > \langle N(N-1)\rangle^{1/2}$, and halos host a central galaxy, the model produces a power-law galaxy correlation function with slope $\sim 1.8$, a delayed onset of nonlinearity relative to dark matter, and a bias that initially dips below unity before rising.[^raw]
- For red or elliptical galaxies preferentially occupying massive halos (where galaxy number grows faster than $M$), galaxy bias increases with $k$ above the power-spectrum turnover ($k \sim 0.01\,h\mathrm{Mpc}^{-1}$) and the Poisson term can remain non-negligible even on very large scales.[^raw]
- Despite scale-dependent bias, the galaxy-dark matter cross-correlation coefficient stays close to $r(k) \approx 1$ down to $\sim 1\,\mathrm{Mpc}$ scales when $\langle N\rangle \approx \langle N(N-1)\rangle^{1/2}$, extending the validity of $r=1$ dark matter reconstruction beyond the constant-bias regime.[^raw]
- On scales $k < 20\,h\mathrm{Mpc}^{-1}$ ($\gtrsim 100\,h^{-1}\mathrm{kpc}$ in real space), galaxy-dark matter cross-correlations are dominated by group- and cluster-sized halos rather than a typical galaxy halo, whereas at $k > 20\,h\mathrm{Mpc}^{-1}$ they probe $10^{12} < M < 10^{13}\,h^{-1}M_\odot$ halos.[^raw]

## Key Equations & Formalism
- Generalized halo density profile:
  $$\rho(r) = \frac{\rho_s}{(r/r_s)^{-\alpha}(1+r/r_s)^{3+\alpha}}$$
  where $\rho_s$ is the characteristic density, $r_s = r_v / c$ is the scale radius, $c = c_0 (M/M_*)^\beta$ is the concentration parameter, and $\alpha$ is the inner slope ($\alpha = -1$ for NFW, $\alpha = -1.5$ for Moore et al.).[^raw]
- Halo mass function and peak height:
  $$\frac{dn}{dM} dM = \frac{\bar{\rho}}{M} f(\nu) d\nu, \qquad \nu = \left[\frac{\delta_c(z)}{\sigma(M)}\right]^2$$
  where $\bar{\rho}$ is the mean matter density, $\delta_c(z)$ is the spherical collapse threshold, $\sigma(M)$ is the linear rms fluctuation in spheres of mass $M$, and $f(\nu)$ satisfies $\int f(\nu)d\nu = 1$.[^raw]
- Sheth & Tormen halo bias:
  $$b(\nu) = 1 + \frac{\nu - 1}{\delta_c} + \frac{2p}{\delta_c(1 + \nu'^p)}$$
  where $\nu' = a\nu$ with $a = 0.707$ and $p = 0.3$, constrained by $\int f(\nu) b(\nu) d\nu = 1$ on large scales.[^raw]
- Halo-halo (two-halo) and Poisson (one-halo) dark matter power spectra:
  $$P^{hh}_{\rm dm}(k) = P_{\rm lin}(k)\left[\int f(\nu)d\nu \, b(\nu) y[k, M(\nu)]\right]^2, \qquad P^P_{\rm dm}(k) = \frac{1}{(2\pi)^3}\int f(\nu)d\nu \, \frac{M(\nu)}{\bar{\rho}} |y[k, M(\nu)]|^2$$
  where $P_{\rm lin}(k)$ is the linear matter power spectrum and $y(k, M) = \tilde{\rho}(k, M)/M$ is the normalized Fourier transform of the halo density profile ($y(0,M)=1$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Halo virial mass within $r_v$ | $h^{-1}M_\odot$ |
| $r_v$ | Halo virial radius enclosing mean density $\delta_{\rm vir}\bar{\rho}$ | $h^{-1}\mathrm{Mpc}$ |
| $r_s$ | Halo profile scale radius | $h^{-1}\mathrm{Mpc}$ |
| $c$ | Halo concentration parameter ($r_v / r_s$) | dimensionless |
| $\alpha$ | Inner slope of the halo density profile | dimensionless |
| $\nu$ | Peak height $[\delta_c(z)/\sigma(M)]^2$ | dimensionless |
| $M_*$ | Nonlinear mass scale defined by $\nu = 1$ | $h^{-1}M_\odot$ |
| $b(\nu)$ | Linear halo bias as a function of peak height | dimensionless |
| $y(k, M)$ | Normalized Fourier transform of the halo density profile $\tilde{\rho}(k, M)/M$ | dimensionless |
| $P^{hh}_{\rm dm}(k)$ | Two-halo (halo-halo) dark matter power spectrum | $h^{-3}\mathrm{Mpc}^3$ |
| $P^P_{\rm dm}(k)$ | One-halo (Poisson) dark matter power spectrum | $h^{-3}\mathrm{Mpc}^3$ |
| $\langle N\rangle, \langle N(N-1)\rangle^{1/2}$ | Mean and pair-weighted number of galaxies per halo of mass $M$ | dimensionless |
| $r(k)$ | Scale-dependent galaxy-dark matter cross-correlation coefficient | dimensionless |

## Data, Mocks & Tools Used
- GIF N-body and semi-analytic galaxy formation simulations (provided by G. Kauffmann and S. White) used to calibrate and compare $\langle N\rangle(M)$ and galaxy-dark matter cross-correlations.[^raw]
- Peacock & Dodds (1997) nonlinear power spectrum fitting formula used as the N-body benchmark for $\Lambda$CDM dark matter clustering.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [2dF Galaxy Redshift Survey](../entities/2df.md) — cited as upcoming wide-field surveys capable of measuring $\langle N\rangle$ and $\langle N(N-1)\rangle^{1/2}$ in clusters to constrain scale-dependent bias and $r(k)$.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — prospective survey for measuring cluster galaxy occupation moments.
- [2dF Galaxy Redshift Survey](../entities/2df.md) — prospective survey for measuring cluster galaxy occupation moments.

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — core analytic decomposition of dark matter, galaxy, and cross-power spectra into 1-halo (Poisson) and 2-halo (halo-halo) terms.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Press-Schechter and Sheth-Tormen mass functions parameterized by peak height $\nu$.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — mean galaxy number $\langle N\rangle(M)$, pair-weighted moment $\langle N(N-1)\rangle^{1/2}(M)$, and central galaxy occupation.
- [NFW Profile](../concepts/nfw-profile.md) — universal $\alpha = -1$ (and generalized $\alpha = -1.5$) halo density profile and its Fourier transform $y(k, M)$.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — galaxy-galaxy lensing as an observational probe of the galaxy-dark matter cross-correlation.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — noted as a potential non-gravitational mechanism modifying small-scale dark matter clustering.

## Limitations & Caveats
- All halos are assumed to be spherically averaged with profiles depending solely on halo mass $M$, neglecting halo triaxiality and scatter in concentration or profile shape.[^raw]
- The two-halo term assumes linear halo biasing without halo exclusion or nonlinear halo-halo clustering corrections.[^raw]
- Subhalos inside host halos are not explicitly modeled in the isolated-halo mass function (justified because they contribute $<10\%$ of halo mass).[^raw]
- Semi-analytic predictions for $\langle N\rangle(M)$ below $M \sim 10^{13}\,h^{-1}M_\odot$ are highly uncertain, making small-scale ($k > 20\,h\mathrm{Mpc}^{-1}$) galaxy-matter cross-correlation interpretations sensitive to the assumed low-mass occupation and magnitude cutoff.[^raw]
- The shape of the nonlinear dark matter power spectrum alone cannot break the degeneracy between inner profile slope ($\alpha = -1$ vs. $\alpha = -1.5$) and the steepness of the concentration-mass relation $c(M)$.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Seljak, Uroš (2000). "Analytic model for galaxy and dark matter clustering." 2000MNRAS.318..203S.
