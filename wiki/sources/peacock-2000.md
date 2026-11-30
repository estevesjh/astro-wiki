---
type: Source
title: "Halo occupation numbers and galaxy bias"
description: "Formulates a heuristic halo-model prescription for non-local galaxy bias using empirically constrained halo occupation numbers and central-plus-satellite galaxy placement within dark-matter haloes."
tags: ["cosmology", "halo-model", "galaxy-bias"]
aliases: ["2000MNRAS.318.1144P", "astro-ph/0005010"]
bibcode: "2000MNRAS.318.1144P"
arxiv: "astro-ph/0005010"
doi: "10.1046/j.1365-8711.2000.03779.x"
year: 2000
first_author: "Peacock, J. A."
journal: "MNRAS"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000MNRAS.318.1144P"
sources:
  - id: "raw"
    resource: "../../raw/2000MNRAS.318.1144P"
    title: "Halo occupation numbers and galaxy bias"
    author: "human:peacock"
    last_modified: "2000-01-01T00:00:00Z"
---

# Peacock (2000): Halo occupation numbers and galaxy bias

## Summary

Peacock & Smith (2000) develop a heuristic halo-based model for non-local galaxy bias by separating the nonlinear clustering of dark matter from the occupation and spatial distribution of galaxies within virialized haloes.[^raw] First, they show that the nonlinear dark-matter power spectrum in CDM cosmologies is reproduced accurately across scales by combining the shot-noise power of randomly placed haloes—weighted by the Sheth & Tormen (1999) mass function and convolved with Moore et al. (1999) density profiles—with the linear power spectrum to account for large-scale halo correlations.[^raw]

To connect dark-matter haloes to galaxies, the model specifies two ingredients: (i) the halo occupation number $N(M)$ above a given luminosity threshold, and (ii) the placement of galaxies within each halo, assuming one central galaxy at the halo centre and any remaining galaxies as satellites tracing the halo mass.[^raw] Rather than leaving $N(M)$ as a free function, the authors constrain it empirically from the All Galaxy Systems (AGS) luminosity function and the observed group richness distribution in the CfA and ESO Slice Project redshift surveys.[^raw] Applying this prescription to cluster-normalized CDM models, they find that a flat $\Lambda\mathrm{CDM}$ cosmology ($\Omega_m = 0.3$) matches observed galaxy correlations and yields a lower galaxy pairwise velocity dispersion than the dark matter, whereas a cluster-normalized $\Omega_m = 1$ ($\tau\mathrm{CDM}$) model overpredicts small-scale clustering due to smaller halo core radii.[^raw]

## Key Claims & Measurements

- **Nonlinear mass power spectrum from independent haloes:** Combining the power spectrum of randomly placed haloes with the linear power spectrum ($\Delta_{\mathrm{tot}}^2 = \Delta_{\mathrm{random\,haloes}}^2 + \Delta_{\mathrm{linear}}^2$) reproduces the nonlinear CDM power spectrum on all scales; random-halo power alone only falls below the exact nonlinear result for $k \lesssim 1\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- **Origin of nonlinear power-spectrum features:** The steep rise in $\Delta^2(k)$ between $k \simeq 0.5\,h\,\mathrm{Mpc}^{-1}$ and $k \simeq 5\,h\,\mathrm{Mpc}^{-1}$ reflects the virial-radius cutoff of haloes dominating the correlation signal, while the small-scale flattening reflects central halo density profiles rising as $\rho \propto r^{-1.5}$.[^raw]
- **Cosmological models tested:** The paper compares cluster-normalized $\Lambda\mathrm{CDM}$ ($\Omega_m = 0.3$, $\Omega_v = 0.7$, $\Gamma = 0.21$, $\sigma_8 = 0.9$) and $\tau\mathrm{CDM}$ ($\Omega_m = 1$, $\Omega_v = 0$, $\Gamma = 0.21$, $\sigma_8 = 0.51$), using the cluster-abundance normalization $\sigma_8 = [0.5\text{--}0.6]\,\Omega^{-0.56}$.[^raw]
- **Empirical AGS luminosity function:** The blue-light All Galaxy Systems luminosity function from the CfA survey (Moore, Frenk & White 1993) has parameters $\phi^* = 0.00126\,h^3\,\mathrm{Mpc}^{-3}$, $\beta = 1.34$, $\gamma = 2.89$, and characteristic magnitude $M^* = -21.42 + 5\log_{10} h$.[^raw]
- **Declining galaxy-formation efficiency in groups/clusters:** Matching the integrated AGS luminosity density $\Phi(>L)$ to the halo mass function $n(>M)$ yields a nonlinear $L(M)$ relation with a notably flat slope over $M = 10^{13}$ to $10^{14}\,h^{-1}\,M_\odot$, especially in $\Lambda\mathrm{CDM}$.[^raw]
- **Group richness distribution and isolated galaxy fraction:** In volume-limited subsamples of the CfA ($M_B < -19.4$, $h=1$) and ESO Slice Project ($M_B < -18.5$, $h=1$) group catalogues, group number density scales as $\rho(N) \propto N^{-2.7}$ for $N \ge 3$, and extrapolating to $N = 2$ implies that a fraction $\simeq 0.5$ of all galaxies are isolated ($N = 1$).[^raw]
- **Single-galaxy halo mass range:** Matching $\rho(\ge N)$ to $n(\ge M)$ at a limit $M_B = -19$ in $\Lambda\mathrm{CDM}$ assigns $N = 1$ to haloes in the mass range $10^{11.8} < M < 10^{12.6}\,h^{-1}\,M_\odot$.[^raw]
- **Power-law galaxy correlations and cosmology dependence:** Placing one galaxy at the halo centre and remaining galaxies as satellites tracing halo mass keeps small-scale galaxy correlations close to the observed single power law ($\xi \propto r^{-1.8}$ over $1000 \gtrsim \xi \gtrsim 1$) in $\Lambda\mathrm{CDM}$, whereas cluster-normalized $\tau\mathrm{CDM}$ produces excessive small-scale clustering because haloes of a given mass have smaller core radii at high $\Omega$.[^raw]
- **Lower galaxy pairwise velocity dispersion:** In $\Lambda\mathrm{CDM}$, the strong variation of galaxy-formation efficiency with halo mass causes the pairwise velocity dispersion of galaxies to be lower than that of the dark matter, yielding a realistic Mach number for the peculiar velocity field.[^raw]

## Key Equations & Formalism

- **M99 halo density profile** (for $r < r_v$, where $y \equiv r / r_c$):
  $$\frac{\rho}{\rho_b} = \frac{\Delta_c}{y^{3/2}(1 + y^{3/2})}$$
  where $\rho_b$ is the background density, $r_c$ is the core radius, $\Delta_c$ is the characteristic density contrast, and the virial radius $r_v$ encloses a mean density of $200\rho_b$.[^raw]
- **Nonlinear power spectrum of randomly placed haloes**:
  $$\Delta^2(k) = 4\pi \left(\frac{k}{2\pi}\right)^3 \frac{\int M^2 |W_k(M)|^2 n(M)\,dM}{\left[\int M n(M)\,dM\right]^2}$$
  where $\Delta^2(k) \equiv \mathrm{d}\sigma^2/\mathrm{d}\ln k$ is the dimensionless power spectrum, $n(M)\,dM$ is the halo mass function, and $W_k(M)$ is the normalized Fourier transform of the halo density profile.[^raw]
- **Total dark-matter power spectrum** (1-halo plus linear 2-halo approximation):
  $$\Delta_{\mathrm{tot}}^2 = \Delta_{\mathrm{random\,haloes}}^2 + \Delta_{\mathrm{linear}}^2$$
  adding the linear power spectrum to account for large-scale spatial correlations in halo positions.[^raw]
- **Linear halo bias and censoring boost**:
  $$b = 1 + \frac{\nu^2 - 1}{\nu\sigma} = 1 + \frac{\nu^2 - 1}{\delta_c}, \qquad \xi \rightarrow \frac{\xi}{\left[F(>\nu_{\min})\right]^2}$$
  where $\nu = \delta_c/\sigma$ and $F(>\nu_{\min})$ is the mass fraction in haloes above the censoring threshold.[^raw]
- **All Galaxy Systems (AGS) luminosity function** (Moore, Frenk & White 1993):
  $$d\phi = \phi^* \left[(L/L^*)^\beta + (L/L^*)^\gamma\right]^{-1} \frac{dL}{L^*}$$
  with $\phi^* = 0.00126\,h^3\,\mathrm{Mpc}^{-3}$, $\beta = 1.34$, $\gamma = 2.89$, and $M^* = -21.42 + 5\log_{10} h$ in blue light.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta^2(k)$ | Dimensionless matter power spectrum, $\mathrm{d}\sigma^2/\mathrm{d}\ln k$ | dimensionless |
| $\xi(r)$ | Two-point spatial correlation function | dimensionless |
| $W_k(M)$ | Normalized Fourier transform of the halo density profile | dimensionless |
| $n(M)$ | Halo mass function (number density per unit mass) | $h^4\,\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $r_v$ | Halo virial radius enclosing mean density $200\rho_b$ | $h^{-1}\,\mathrm{Mpc}$ |
| $r_c$ | Halo core radius in the M99 density profile | $h^{-1}\,\mathrm{Mpc}$ |
| $\Delta_c$ | Characteristic halo density contrast | dimensionless |
| $\rho_b$ | Mean cosmological background mass density | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\sigma_8$ | RMS linear fractional mass fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $b(M)$ | Linear halo bias parameter | dimensionless |
| $\nu$ | Peak-height parameter, $\delta_c / \sigma$ | dimensionless |
| $N(M)$ | Halo occupation number (galaxies above luminosity limit per halo) | dimensionless |
| $L_{\mathrm{eff}}$ | Effective stellar luminosity per galaxy above $L_{\min}$ | $L_\odot$ |
| $\rho(N)$ | Space density of galaxy groups containing $N$ members | $h^3\,\mathrm{Mpc}^{-3}$ |

## Data, Mocks & Tools Used

- **CfA Redshift Survey** (`entities/cfa`, candidate) — Friends-of-friends group catalogue ($B < 15.5$, $8{,}000 < V < 11{,}000\,\mathrm{km\,s^{-1}}$, $M_B < -19.4$) and All Galaxy Systems (AGS) luminosity function used to constrain $L(M)$ and group richnesses $\rho(N)$.[^raw]
- **ESO Slice Project** (`entities/eso-slice-project`, candidate) — Deeper group catalogue ($B_J < 19.4$, $20{,}000 < V < 40{,}000\,\mathrm{km\,s^{-1}}$, $M_B < -18.5$) used to measure $\rho(N) \propto N^{-2.7}$ and the isolated-galaxy fraction.[^raw]
- **APM Survey** (`entities/apm`, candidate) — Observed galaxy power spectrum plotted for reference against $\Lambda\mathrm{CDM}$ and $\tau\mathrm{CDM}$ predictions.[^raw]
- Analytical halo-model calculations using the Sheth & Tormen (1999) mass function, Moore et al. (1999) halo density profiles, and the Peacock & Dodds (1996) nonlinear power spectrum approximation (compared against Jenkins et al. 1998 $N$-body results).[^raw]

## Entities Mentioned

- **CfA Redshift Survey** (`entities/cfa`, candidate) — Source of the AGS group luminosity function and bright group richness distribution.[^raw]
- **ESO Slice Project** (`entities/eso-slice-project`, candidate) — Deeper redshift survey providing group richness counts down to $M_B < -18.5$.[^raw]
- **APM Survey** (`entities/apm`, candidate) — Reference galaxy power spectrum and $B_J$ magnitude system.[^raw]
- **Abell Cluster Catalog** (`entities/abell`, candidate) — Rich cluster systems at the bright end of the AGS luminosity function.[^raw]

## Concepts Covered

- [Halo Model](../concepts/halo-model.md) — Models nonlinear dark-matter and galaxy clustering from virialized halo density profiles (1-halo term) plus linear large-scale correlations (2-halo term).[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Introduces halo occupation numbers $N(M)$ with central-plus-satellite placement constrained empirically by group luminosity and richness data.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Uses the Sheth & Tormen (1999) mass function to weight halo power contributions and abundance-match group luminosities and richnesses.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Compared against the steeper Moore et al. (1999) $\rho \propto r^{-1.5}$ inner profile, yielding very similar two-point mass power spectra.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Formulates non-local, scale-dependent galaxy bias driven by halo censoring, varying occupation efficiency, and central/satellite placement.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Uses Schechter galaxy luminosity functions and the AGS group luminosity function to relate total halo light to $N(M)$.[^raw]

## Limitations & Caveats

- **Smooth-halo approximation:** Haloes are treated as smooth, spherical objects without internal subhalo substructure; while adequate for two-point statistics, smooth haloes fail to reproduce higher-order correlations seen in $N$-body simulations.[^raw]
- **Monotonic $N(M)$ without scatter:** Mapping group richness $N$ to halo mass $M$ via abundance matching assumes $N(M)$ is a deterministic, monotonic function of mass, ignoring intrinsic scatter and the stochasticity of the conditional luminosity function $\phi(L \mid L_G)$ at low $N$.[^raw]
- **Linear-plus-random-halo 2-halo term:** Large-scale halo clustering is approximated simply by adding $\Delta_{\mathrm{linear}}^2$ rather than integrating the full mass-weighted halo bias $b(M)$ over the halo-halo correlation term.[^raw]
- **Empirical rather than ab initio $N(M)$:** The declining galaxy-formation efficiency around $M = 10^{13}\text{--}10^{14}\,h^{-1}\,M_\odot$ is inferred empirically from group data rather than derived from baryonic physics.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Peacock, J. A. (2000). "Halo occupation numbers and galaxy bias." 2000MNRAS.318.1144P.
