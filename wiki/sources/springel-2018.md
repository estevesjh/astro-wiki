---
type: Source
title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
description: "Uses the IllustrisTNG cosmological hydrodynamical simulations (TNG300 and TNG100) to quantify non-linear matter and galaxy clustering, baryonic back-reaction on power spectra, galaxy/halo bias evolution, and scale-dependent bias impacts on baryon acoustic oscillations."
tags: ["cosmology", "hydrodynamical-simulations", "galaxy-clustering"]
aliases: ["2018MNRAS.475..676S", "1707.03397"]
bibcode: "2018MNRAS.475..676S"
arxiv: "1707.03397"
doi: "10.48550/arXiv.1707.03397"
year: 2018
first_author: "Springel, Volker"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.475..676S"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.475..676S"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel"
    last_modified: "2018-01-01T00:00:00Z"
---

# Springel (2018): First results from the IllustrisTNG simulations: matter and galaxy clustering

## Summary
This paper presents the first clustering results from the IllustrisTNG suite of cosmological magnetohydrodynamical simulations, focusing on the TNG300 ($L = 205\,h^{-1}\,\mathrm{Mpc}$) and TNG100 ($L = 75\,h^{-1}\,\mathrm{Mpc}$) volumes run with the moving-mesh code AREPO under a Planck cosmology ($\Omega_{\rm m} = 0.3089$, $\Omega_{\rm b} = 0.0486$, $\Omega_\Lambda = 0.6911$, $h = 0.6774$, $\sigma_8 = 0.8159$, $n_s = 0.9667$).[^raw] Compared to the original Illustris model, IllustrisTNG incorporates an updated kinetic AGN feedback model at low accretion rates, revised galactic winds, ideal magnetohydrodynamics, and a $20\times$ larger volume in TNG300 ($2\times 2500^3$ resolution elements at TNG300-1 resolution) alongside matched dark-matter-only runs and lower-resolution convergence series.[^raw]

The authors measure non-linear power spectra and two-point correlation functions across total matter, dark matter, gas, stars, supermassive black holes, haloes, and galaxies over a wide dynamic range of scales and redshifts.[^raw] They show that baryonic physics alters small-scale dark matter clustering and damps the total matter power spectrum up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$, while the stellar-mass two-point correlation function remains close to a power law and nearly invariant with redshift.[^raw] Simulated low-redshift galaxy clustering matches [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) measurements at $z \simeq 0.1$ across stellar mass and colour, enabling predictions for the stellar-mass and redshift dependence of clustering length, slope, and scale-dependent tracer bias out to baryon acoustic oscillation (BAO) scales.[^raw]

## Key Claims & Measurements
- **Simulation specifications:** TNG300-1 evolves $2500^3$ gas cells and $2500^3$ dark matter particles in a $205\,h^{-1}\,\mathrm{Mpc}$ ($302.6\,\mathrm{Mpc}$) periodic box with $m_{\rm b} = 7.44\times 10^6\,h^{-1}\,\mathrm{M}_\odot$, $m_{\rm dm} = 3.98\times 10^7\,h^{-1}\,\mathrm{M}_\odot$, and $\epsilon = 1.0\,h^{-1}\,\mathrm{kpc}$; TNG100-1 evolves $1820^3$ gas cells and $1820^3$ dark matter particles in a $75\,h^{-1}\,\mathrm{Mpc}$ ($110.7\,\mathrm{Mpc}$) box with $m_{\rm b} = 9.44\times 10^5\,h^{-1}\,\mathrm{M}_\odot$, $m_{\rm dm} = 5.06\times 10^6\,h^{-1}\,\mathrm{M}_\odot$, and $\epsilon = 0.5\,h^{-1}\,\mathrm{kpc}$.[^raw]
- **Baryonic impact on matter clustering:** Baryonic effects increase the clustering of dark matter on small scales and damp the total matter power spectrum on scales up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ by $20\%$.[^raw]
- **Stellar-mass correlation invariance:** The non-linear two-point correlation function of stellar mass is close to a power law over a wide range of scales and is approximately invariant in time from very high redshift to $z = 0$.[^raw]
- **Agreement with SDSS:** At $z \simeq 0.1$, the two-point correlation function of TNG galaxies agrees well with [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) both as a function of stellar mass and when split by galaxy colour, apart from a mild excess in red-galaxy clustering in the stellar mass range $10^9\text{--}10^{10}\,h^{-2}\,\mathrm{M}_\odot$.[^raw]
- **Clustering length and slope evolution:** The galaxy auto-correlation clustering length depends strongly on stellar mass and redshift, whereas its power-law slope $\gamma$ is nearly invariant with stellar mass, declining from $\gamma \sim 1.8$ at $z = 0$ to $\gamma \sim 1.6$ at $z \sim 1$ before steepening again at higher redshift.[^raw]
- **Scale-dependent bias fits:** Fitting a scale-dependent bias model $(b_0, \beta)$ at comoving number density $n = 0.003\,h^3\,\mathrm{Mpc}^{-3}$ yields $(b_0, \beta) = (0.96, -0.0271)$ for $M_{200}$-selected haloes, $(1.36, 0.0016)$ for $M_\star$-selected galaxies, and $(0.85, -0.0054)$ for SFR-selected galaxies at $z = 0$ (rising to $b_0 = 3.22$, $3.45$, and $3.38$ at $z = 3$); at $n = 0.03\,h^3\,\mathrm{Mpc}^{-3}$ and $z=0$, the fits give $(0.72, -0.0208)$, $(1.17, -0.0007)$, and $(0.82, -0.0149)$, respectively.[^raw]
- **BAO peak shifts and template recovery:** Scale-dependent bias extends into the BAO regime and causes apparent shifts of the acoustic peaks in $k$ of around $\sim 5\%$ (up to $6\%$); fitting a template $P_{\rm obs}(k) = (c_0 + c_1 k + c_2 k^2) P_{\rm lin}(k/\alpha)$ recovers the acoustic scale stretch factor to $\alpha - 1 = -0.215\%$ for haloes, $0.048\%$ for $M_\star$-selected galaxies, and $0.089\%$ for SFR-selected galaxies.[^raw]

## Key Equations & Formalism
- **Density contrast Fourier modes:**
  $$\delta_{\vec{k}} = \frac{1}{M} \sum_{i} m_i \exp(i\,\vec{k}\cdot\vec{x}_i)$$
  where $m_i$ and $\vec{x}_i$ are particle/cell masses and positions in a periodic box of size $L$, and $M = \sum_i m_i$ is the total mass.[^raw]
- **Power spectrum and dimensionless power spectrum:**
  $$\hat P(k) = \left< |\delta_{k}|^2\right>, \qquad \Delta^2(k) = \frac{4\pi k^3 P(k)}{(2\pi)^3} = \frac{{\rm d}\sigma^2}{{\rm d}\ln k}$$
  where $\hat P(k)$ is the mean power per mode averaged in spherical $k$-shells after CIC deconvolution, and $\Delta^2(k)$ is the variance per unit $\ln k$.[^raw]
- **Shot-noise power for variable-mass tracers:**
  $$P_{\rm shot} = \frac{L^3}{N_{\rm eff}}, \qquad N_{\rm eff} = \frac{M^2}{\left<m^2\right>}$$
  where $\left<m^2\right> = (\sum_i m_i^2)/N$ is the mean squared mass of the $N$ tracers.[^raw]
- **BAO scale-dependent bias template model:**
  $$P_{\rm obs}(k) = (c_0 + c_1 k + c_2 k^2) P_{\rm lin}(k/\alpha)$$
  where $c_0, c_1, c_2$ parameterize smooth scale-dependent bias against the linear power spectrum $P_{\rm lin}$, and $\alpha$ is the acoustic-scale stretch factor.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Periodic simulation box side length | $h^{-1}\,\mathrm{Mpc}$ or $\mathrm{Mpc}$ |
| $\delta_{\vec{k}}$ | Fourier mode of the density contrast field | dimensionless |
| $\hat P(k)$ | Measured matter or tracer power spectrum | $h^{-3}\,\mathrm{Mpc}^3$ |
| $\Delta^2(k)$ | Dimensionless power spectrum | dimensionless |
| $P_{\rm shot}$ | Variable-mass tracer shot-noise power | $h^{-3}\,\mathrm{Mpc}^3$ |
| $N_{\rm eff}$ | Effective number of tracers for shot noise | dimensionless |
| $m_{\rm b}$, $m_{\rm dm}$ | Baryonic and dark matter mass resolution | $h^{-1}\,\mathrm{M}_\odot$ |
| $\epsilon$ | Maximum physical gravitational softening length | $h^{-1}\,\mathrm{kpc}$ |
| $M_\star$ | Galaxy stellar mass | $h^{-2}\,\mathrm{M}_\odot$ |
| $M_{200}$ | Halo virial mass | $h^{-1}\,\mathrm{M}_\odot$ |
| $n$ | Comoving tracer space density | $h^3\,\mathrm{Mpc}^{-3}$ |
| $\gamma$ | Power-law slope of the galaxy two-point correlation function | dimensionless |
| $b_0$, $\beta$ | Scale-dependent bias model parameters | dimensionless |
| $\alpha$ | BAO acoustic-scale stretch factor | dimensionless |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — Primary cosmological magnetohydrodynamical simulation suite (TNG300-1/2/3, TNG100-1/2/3, and matched DM-only counterparts) analysed for matter, halo, and galaxy clustering.[^raw]
- **AREPO** (`entities/arepo`, candidate) — Moving-mesh hydrodynamics and TreePM gravity code used to run IllustrisTNG and compute CIC-assigned FFT power spectra.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Low-redshift ($z \simeq 0.1$) galaxy clustering observational benchmark as a function of stellar mass and colour.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the adopted cosmological parameters ($\Omega_{\rm m}$, $\Omega_{\rm b}$, $\Omega_\Lambda$, $h$, $\sigma_8$, $n_s$).[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Simulation suite analysed in this paper (TNG300, TNG100, and TNG50).
- **AREPO** (`entities/arepo`, candidate) — Moving-mesh hydrodynamical simulation code.
- [Illustris](../entities/illustris.md) — Predecessor hydrodynamical simulation suite.
- **EAGLE** (`entities/eagle`, candidate) — Comparison cosmological hydrodynamical simulation (including power spectrum ratio comparison).
- [Magneticum](../entities/magneticum.md) — Comparison cosmological hydrodynamical simulation project.
- **Horizon-AGN** (`entities/horizon-agn`, candidate) — Comparison cosmological hydrodynamical simulation.
- **MassiveBlack-II** (`entities/massiveblack-ii`, candidate) — Comparison cosmological hydrodynamical simulation.
- **Millennium** (`entities/millennium`, candidate) — Dark-matter-only reference simulation for mass-resolution comparison.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational galaxy clustering dataset at $z \simeq 0.1$.
- [Dark Energy Survey (DES)](../entities/des.md) — Forthcoming/current survey motivation for precision non-linear galaxy bias predictions.
- [Euclid](../entities/euclid.md) — Forthcoming galaxy redshift survey motivation.
- [DESI](../entities/desi.md) — Forthcoming galaxy redshift survey motivation.
- **eBOSS** (`entities/eboss`, candidate) — Galaxy redshift survey motivation.
- [Planck Collaboration / CMB](../entities/planck.md) — Cosmological parameter baseline.

## Concepts Covered
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Secondary environmental/formation-history dependence of clustering beyond halo mass, naturally captured in hydrodynamical simulations unlike standard HOD/SHAM models.
- **Galaxy Bias** (`concepts/galaxy-bias`, candidate) — Scale-, mass-, SFR-, and redshift-dependent relation between galaxy/halo clustering and the underlying matter field.
- **Baryonic Feedback Effects on Matter Power Spectrum** (`concepts/baryonic-effects-matter-power`, candidate) — Back-reaction of AGN feedback and galactic winds damping the total matter power spectrum up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ while boosting small-scale dark matter clustering.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Acoustic-scale distortions in Fourier-space tracer power spectra induced by scale-dependent bias and non-linear evolution.

## Limitations & Caveats
- The TNG300 box ($L = 205\,h^{-1}\,\mathrm{Mpc}$) is just large enough to span BAO scales, leaving too few large-scale modes to measure the weak BAO wiggles directly in the total matter power spectrum without cosmic variance; scale-dependent bias is instead measured by dividing out the specific matter-field realization.[^raw]
- The BAO template-fitting test uses a noise-free linear theory template without measurement errors, non-linear wiggle damping, mode-mode coupling, redshift-space distortions, or survey selection effects.[^raw]
- Scale-dependent bias predictions on intermediate and small scales may still depend on sub-grid galaxy formation and feedback parameterizations that require empirical calibration.[^raw]

## Key Figures
- `PStypes.pdf` — Power spectra decomposed by matter/particle type in IllustrisTNG.[^raw]
- `PSbaryonimpact.pdf` — Impact of baryonic physics on the total matter power spectrum relative to dark-matter-only runs.[^raw]
- `PSbaryonimpactDM.pdf` — Impact of baryonic physics on the dark matter component power spectrum.[^raw]
- `PSresolution.pdf` — Numerical resolution convergence of the power spectrum across TNG resolution levels.[^raw]
- `corr_length_vs_mass.pdf` — Galaxy correlation length as a function of stellar mass.[^raw]
- `corr_length_vs_redshift.pdf` — Redshift evolution of the galaxy clustering length.[^raw]
- `corr_slope_vs_redshift.pdf` — Redshift evolution of the galaxy two-point correlation power-law slope $\gamma$.[^raw]
- `halo_bias.pdf` — Large-scale linear bias of dark matter haloes.[^raw]
- `bias_mxxl_comparison.pdf` — Comparison of halo/galaxy bias against MXXL/dark-matter predictions.[^raw]
- `bias_spacendensity_halos.pdf` — Scale-dependent bias of mass-selected haloes at fixed comoving space density.[^raw]
- `bias_spacendensity_mstars.pdf` — Scale-dependent bias of stellar-mass-selected galaxies at fixed comoving space density.[^raw]
- `bias_spacendensity_sfr.pdf` — Scale-dependent bias of star-formation-rate-selected galaxies at fixed comoving space density.[^raw]
- `bias_spacendensity_ssfr.pdf` — Scale-dependent bias of specific-SFR-selected galaxies at fixed comoving space density.[^raw]
- `composite.pdf` — Composite visualization of matter/galaxy distribution in IllustrisTNG.[^raw]
- `legend.pdf` — Shared figure legend for clustering/bias panels.[^raw]

[^raw]: Springel, Volker (2018). "First results from the IllustrisTNG simulations: matter and galaxy clustering." 2018MNRAS.475..676S.
