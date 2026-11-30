---
type: Source
title: "The Halo Occupation Distribution: Toward an Empirical Determination of the Relation between Galaxies and Mass"
description: "Investigates how Halo Occupation Distribution (HOD) parameters shape diverse galaxy clustering statistics in an N-body simulation and outlines an empirical strategy to recover the HOD and test cosmology from redshift surveys."
tags: ["cosmology", "halo-occupation-distribution", "galaxy-clustering"]
aliases: ["2002ApJ...575..587B", "astro-ph/0109001"]
bibcode: "2002ApJ...575..587B"
arxiv: "astro-ph/0109001"
doi: "10.1086/341469"
year: 2002
first_author: "Berlind, Andreas A."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002ApJ...575..587B"
sources:
  - id: "raw"
    resource: "../../raw/2002ApJ...575..587B"
    title: "The Halo Occupation Distribution: Toward an Empirical Determination of the Relation between Galaxies and Mass"
    author: "human:berlind"
    last_modified: "2002-01-01T00:00:00Z"
---

# Berlind (2002): The Halo Occupation Distribution: Toward an Empirical Determination of the Relation between Galaxies and Mass

## Summary
Berlind & Weinberg (2002) formulate galaxy bias within the Halo Occupation Distribution (HOD) framework, which separates cosmological structure formation from galaxy formation physics at the level of virialized dark matter halos ($\rho/\bar{\rho} \sim 200$).[^raw] In this framework, the bias of a given galaxy population is fully specified by the conditional probability $P(N|M)$ that a halo of virial mass $M$ hosts $N$ galaxies, together with prescriptions for the spatial and velocity distributions of galaxies relative to dark matter within halos.[^raw]

By populating friends-of-friends (FoF) halos in the Virgo Consortium's flat $\Lambda$CDM GIF N-body simulation across a suite of power-law and broken power-law HOD models, the authors systematically test how different clustering statistics respond to HOD parameters.[^raw] They demonstrate that the two-point correlation function $\xi_g(r)$, galaxy-mass cross-correlation $\xi_{gm}(r)$, reduced bispectrum $Q(k)$, void probability function (VPF), pairwise velocity dispersion $\sigma_v^2(r)$, redshift-to-real-space power spectrum ratio, group multiplicity function $n_{\mathrm{grp}}(N)$, and richness–virial mass relation probe distinct, complementary regimes of $P(N|M)$ and intra-halo bias.[^raw]

Because different statistics break degeneracies among HOD features, the authors propose an empirical strategy to measure the HOD from galaxy redshift surveys (such as 2dF and SDSS) starting from a monotonic matching of the group multiplicity function to the halo mass function.[^raw] They further argue that cosmological parameters (e.g., $\Omega_m$ and the normalization and shape of the linear power spectrum $P_{\mathrm{lin}}(k)$) and HOD parameters have non-degenerate effects on the full suite of clustering statistics, allowing HOD analyses to simultaneously constrain galaxy formation and test the underlying cosmological model.[^raw]

## Key Claims & Measurements
- **Simulation and halo catalog baseline:** Halos are identified in the $\Lambda$CDM GIF simulation ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70~\mathrm{km~s^{-1}~Mpc^{-1}}$, $\Gamma = 0.21$, $\sigma_8 = 0.9$, $256^3$ particles of mass $1.4 \times 10^{10}~h^{-1}M_\odot$ in a $141.3~h^{-1}\mathrm{Mpc}$ box, force softening $\lesssim 30~h^{-1}\mathrm{kpc}$) using FoF linking length $0.2$ and a 10-particle minimum mass of $1.4 \times 10^{11}~h^{-1}M_\odot$.[^raw]
- **Fiducial galaxy number density:** Most HOD models are tuned to a space density of $n_g = 0.01~h^3\mathrm{Mpc}^{-3}$, corresponding to galaxies brighter than $L \gtrsim 0.5 L_*$.[^raw]
- **Power-law $\xi_g(r)$ as a non-trivial constraint:** Obtaining the observed power-law form of the galaxy correlation function $\xi_g(r)$ requires specific combinations of $\alpha$, $M_{\mathrm{min}}$, and $P(N|\langle N \rangle)$ to balance competing 1-halo and 2-halo effects, making the success of semi-analytic and hydrodynamic models non-trivial.[^raw]
- **Scale-dependent sensitivity of $\xi_g(r)$:** Large-scale $\xi_g(r)$ amplitude is governed by the relative galaxy occupation in high- vs. low-mass halos ($\alpha$ and to a lesser extent $M_{\mathrm{min}}$), while small-scale $\xi_g(r)$ probes halos of virial radius $R_{\mathrm{vir}} \sim r$ and is strongly sensitive to $\alpha$, $M_{\mathrm{min}}$, and $P(N|\langle N \rangle)$; intra-halo spatial concentration $\Delta\gamma$ has a modest effect confined to small scales.[^raw]
- **Complementary higher-order and cross-correlation probes:** The galaxy-mass cross-correlation $\xi_{gm}(r)$ behaves similarly to $\xi_g(r)$ but is independent of $P(N|\langle N \rangle)$ even on small scales, making galaxy-galaxy lensing a direct cosmological test; the reduced bispectrum $Q(k)$ weights high-mass halos more strongly and depends on the third moment of $P(N|\langle N \rangle)$.[^raw]
- **Low-mass and dynamical probes:** The void probability function (VPF) is most sensitive to the cutoff mass $M_{\mathrm{min}}$ where halos begin to host galaxies; the pairwise velocity dispersion $\sigma_v^2(r)$ and redshift-to-real-space power spectrum ratio $P^S(k)/P(k)$ are particularly sensitive to $\alpha$, intra-halo velocity bias $\alpha_v$, $\Omega_m$, and matter power spectrum amplitude.[^raw]
- **Group multiplicity and richness–mass:** Increases in $M_{\mathrm{min}}$ shift the group multiplicity function $n_{\mathrm{grp}}(N)$ horizontally toward larger $N$, whereas increases in $\alpha$ sharply alter its slope; while the richness–virial mass relation suffers selection/scatter biases when extracting $\langle N(M) \rangle$, the mean halo mass per multiplicity $M_{\mathrm{avg}}(N)$ can be recovered much more robustly (though still affected by velocity bias).[^raw]
- **Breaking cosmology–bias degeneracy:** Maintaining cluster normalization $\sigma_{8}\Omega_m^{0.5} \approx \mathrm{const}$ while varying $\Omega_m$ shifts the non-linear mass scale $M_*$, halo mass function shape $dn/dM$, and characteristic clustering scales by $(\Omega_{m,2}/\Omega_{m,1})^{1/3}$, effects that cannot be simultaneously masked across all clustering statistics by adjusting the HOD.[^raw]

## Key Equations & Formalism
- **Power-law mean halo occupation:**
  $$\langle N(M) \rangle = \begin{cases} 0 & \text{if } M < M_{\mathrm{min}} \\ (M/M_1)^\alpha & \text{otherwise} \end{cases}$$
  where $M_{\mathrm{min}}$ is the minimum halo mass threshold, $M_1$ is the mass of halos hosting one galaxy on average (set to match $n_g$), and $\alpha$ is the power-law slope.[^raw]
- **Broken power-law mean halo occupation:**
  $$\langle N(M) \rangle = \begin{cases} 0 & \text{if } M < M_{\mathrm{min}} \\ (M/M_1)^\alpha & \text{if } M_{\mathrm{min}} \le M \le M_{\mathrm{crit}} \\ (M/M_1')^\beta & \text{otherwise} \end{cases}$$
  where $\alpha$ and $\beta$ are the low- and high-mass slopes, $M_{\mathrm{crit}}$ is the break mass, and $M_1' = M_1^{(\alpha/\beta)} M_{\mathrm{crit}}^{(1 - \alpha/\beta)}$ enforces continuity.[^raw]
- **Intra-halo galaxy spatial concentration bias:**
  $$\frac{\rho_g(r)}{\rho_m(r)} = r^{\Delta\gamma}$$
  where $\rho_g(r)$ and $\rho_m(r)$ are the galaxy and dark matter density profiles within a halo and $\Delta\gamma$ imposes a difference in logarithmic slope by sampling particles with probability $P \propto r^{\Delta\gamma}$.[^raw]
- **Intra-halo galaxy velocity bias:**
  $$\mathbf{v}_g = \mathbf{v}_h + \alpha_v (\mathbf{v}_m - \mathbf{v}_h)$$
  where $\mathbf{v}_g$ is the assigned galaxy velocity, $\mathbf{v}_m$ is the dark matter particle velocity, $\mathbf{v}_h$ is the halo center-of-mass velocity, and $\alpha_v$ is the velocity bias factor ($\alpha_v = 1$ traces dark matter; $\alpha_v = 0$ sets all galaxies to $\mathbf{v}_h$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Dark matter halo virial mass ($\rho/\bar{\rho} \sim 200$) | $h^{-1}M_\odot$ |
| $N$ | Number of galaxies occupying a single halo | dimensionless |
| $P(N\|M)$ | Conditional probability that a halo of mass $M$ hosts $N$ galaxies | dimensionless |
| $\langle N(M) \rangle$ | Mean galaxy occupation of a halo of mass $M$ | dimensionless |
| $M_{\mathrm{min}}$ | Minimum halo mass required to host galaxies | $h^{-1}M_\odot$ |
| $M_1$ | Halo mass hosting one galaxy on average | $h^{-1}M_\odot$ |
| $M_{\mathrm{crit}}$ | Break halo mass in broken power-law $\langle N(M) \rangle$ | $h^{-1}M_\odot$ |
| $\alpha, \beta$ | Low-mass and high-mass power-law slopes of $\langle N(M) \rangle$ | dimensionless |
| $\Delta\gamma$ | Logarithmic slope difference between galaxy and dark matter halo profiles | dimensionless |
| $\alpha_v$ | Intra-halo velocity bias factor | dimensionless |
| $n_g$ | Mean galaxy space density ($0.01~h^3\mathrm{Mpc}^{-3}$ fiducial) | $h^3\mathrm{Mpc}^{-3}$ |
| $\xi_g(r), \xi_{gm}(r)$ | Galaxy auto-correlation and galaxy-mass cross-correlation functions | dimensionless |
| $\sigma_v^2(r)$ | Galaxy pairwise velocity dispersion | $\mathrm{km}^2\mathrm{s}^{-2}$ |
| $n_{\mathrm{grp}}(N)$ | Galaxy group multiplicity function | $h^3\mathrm{Mpc}^{-3}$ |

## Data, Mocks & Tools Used
- **Virgo Consortium GIF N-body simulations** (`entities/gif-simulations`, candidate) — High-resolution flat $\Lambda$CDM dark matter simulation ($256^3$ particles, $141.3~h^{-1}\mathrm{Mpc}$ box) populated with HOD prescriptions.[^raw]
- **Friends-of-Friends (FoF) halo finder** (`entities/fof`, candidate) — Used with linking length $0.2$ and $\ge 10$ particles to identify dark matter halos above $1.4 \times 10^{11}~h^{-1}M_\odot$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Target redshift survey for empirical HOD determination across galaxy types.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Target redshift survey (2dFGRS) for empirical HOD determination.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Next-generation redshift survey motivating empirical HOD measurements.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Redshift survey motivating empirical HOD measurements.[^raw]
- **Virgo Consortium GIF Simulations** (`entities/gif-simulations`, candidate) — N-body dark matter simulation used for all numerical HOD experiments.[^raw]

## Concepts Covered
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Formalized in terms of $P(N|M)$, spatial concentration $\Delta\gamma$, central galaxy placement, and velocity bias $\alpha_v$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Conceptual 1-halo and 2-halo framework used to interpret clustering statistics on small and large scales.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Underlying $dn/dM$ used in monotonic matching of group multiplicity and cosmological degeneracy tests.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Examined via the redshift-to-real-space power spectrum ratio $P^S(k)/P(k)$ and pairwise velocity dispersion $\sigma_v^2(r)$.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Discussed via galaxy-galaxy lensing sensitivity to the galaxy-mass cross-correlation $\xi_{gm}(r)$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Evaluated via the richness–virial mass relation and mean halo mass per multiplicity $M_{\mathrm{avg}}(N)$.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Implicitly assumed absent in the HOD formulation (halo occupation depends only on virial mass $M$, independent of large-scale environment).[^raw]

## Limitations & Caveats
- **Environment independence assumption:** The HOD formulation assumes that the galaxy content of a halo of virial mass $M$ is statistically independent of the halo's larger-scale environment.[^raw]
- **Mass-independent $P(N|\langle N \rangle)$ form:** While $P(N|\langle N \rangle)$ (Poisson, Average, or Negative Binomial) may physically vary with halo mass $M$, the models tested hold its functional form fixed across mass.[^raw]
- **Fixed cosmology in empirical recovery:** The proposed monotonic matching and refinement procedure assumes an *a priori* cosmological model, requiring multi-statistic checks to rule out wrong cosmologies.[^raw]
- **Simulation resolution floor:** Halos are only resolved down to $1.4 \times 10^{11}~h^{-1}M_\odot$ (10 particles) with force softening below $\sim 30~h^{-1}\mathrm{kpc}$.[^raw]

## Key Figures
- `f1.eps` — $P(N|M)$ scatter plots for Average (top) and Poisson (bottom) $P(N|\langle N \rangle)$ distributions with a power-law $\langle N(M) \rangle$ ($\alpha = 0.5$, $M_{\mathrm{min}} = 2.8 \times 10^{11}~h^{-1}M_\odot$).[^raw]
- `f2.eps`, `f3.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f13.eps`, `f14.eps`, `f15.eps`, `f16.eps`, `f17.eps`, `f18.eps`, `f19.eps`, `f20.eps`, `f21.eps` — Additional clustering, velocity, and multiplicity figures present in the raw corpus (captions fall in the truncated middle sections of the source text).[^raw]

[^raw]: Berlind, Andreas A. (2002). "The Halo Occupation Distribution: Toward an Empirical Determination of the Relation between Galaxies and Mass." 2002ApJ...575..587B.
