---
type: Source
title: "The effect of selection - a tale of cluster mass measurement bias induced by correlation and projection"
description: "Uses IllustrisTNG300-1 halos to demonstrate that selecting clusters by 2D projected subhalo counts induces weak-lensing-like mass measurement biases through line-of-sight projection correlations, which can be predicted via forward modeling."
tags: ["cluster-cosmology", "optical-selection-bias", "projection-effects"]
aliases: ["2022MNRAS.511L..30Z", "2201.02167"]
bibcode: "2022MNRAS.511L..30Z"
arxiv: "2201.02167"
doi: "10.48550/arXiv.2201.02167"
year: 2022
first_author: "Zhang, Yuanyuan"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.511L..30Z"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.511L..30Z"
    title: "The effect of selection - a tale of cluster mass measurement bias induced by correlation and projection"
    author: "human:zhang"
    last_modified: "2022-01-01T00:00:00Z"
---

# Zhang (2022): The effect of selection - a tale of cluster mass measurement bias induced by correlation and projection

## Summary

Cosmological analyses of optically selected galaxy clusters from the Dark Energy Survey revealed a previously unaccounted-for selection bias affecting weak-lensing mass estimates. In this letter, the author uses the IllustrisTNG 300-1 hydrodynamic simulation to isolate and demonstrate the physical origin of this selection effect by comparing weak-lensing-like projected halo mass measurements against 3D and 2D projected subhalo counts.[^raw]

By projecting dark matter, gas, and stellar particles along the line of sight over a $120\ \mathrm{cMpc}/h$ depth for 254 massive halos ($M_{\mathrm{200m}} > 10^{13.75}\ M_\odot/h$ at $z = 0.27$), the study fits 2D surface mass density profiles with an analytical 1-halo NFW plus 2-halo model. While 3D subhalo counts ($N_{\mathrm{3D}}$, $N_{\mathrm{r3D}}$) show no correlation with individual halo mass measurement deviations $\Delta = \log M_{\mathrm{fit}} - \log M_{\mathrm{true}}$, 2D projected subhalo counts ($N_{\mathrm{2D}}$, $N_{\mathrm{r2D}}$, and especially the iteratively defined aperture count $N_{\mathrm{iterR}}$) correlate strongly with $\Delta$: halos scattered to higher measured masses also exhibit higher projected subhalo counts.[^raw]

Selecting and stacking halos by these correlated 2D observables produces a collective mass measurement bias at the $\sim 10\%$ level at the high-mass end, whereas selection by 3D counts or true mass yields negligible bias. The author shows that a forward model incorporating the observable-mass-deviation correlation $P(N | M, \Delta)$, the intrinsic mass scatter $P(\Delta | M)$, and the halo mass function $P(M)$ accurately predicts the resulting mass bias, offering a path to mitigate selection effects either by jointly fitting correlation nuisance parameters or by developing selection observables less sensitive to line-of-sight projection.[^raw]

## Key Claims & Measurements

- **Sample and projection setup:** Analyzes 254 dark matter halos with $M_{\mathrm{200m}} > 10^{13.75}\ M_\odot/h$ from snapshot 79 ($z = 0.27$) of IllustrisTNG 300-1 (box size $205\ \mathrm{cMpc}/h$), excluding halos within $20\ \mathrm{cMpc}/h$ of box boundaries or the $Z$-axis midplane ($z = 102.50\ \mathrm{cMpc}/h$); similar effects are confirmed at $z = 0.42$ and $z = 0.58$.[^raw]
- **Radial range and baryonic/resolution sensitivity:** Density profiles are restricted to $0.2\text{--}2\ \mathrm{cMpc}/h$; the inner $200\ \mathrm{cKpc}/h$ is excluded because baryonic effects (TNG 300-1 vs. TNG-Dark-300-1) reach $\sim 10\%$ and resolution differences (vs. TNG 300-2 and TNG 300-3) reach $\sim 5\%$ within $100\ \mathrm{cKpc}/h$, while projection depths $> 100\ \mathrm{cMpc}/h$ agree within $\sim 10\%$ inside $2\ \mathrm{cMpc}/h$.[^raw]
- **Baseline mass recovery:** For halos whose MCMC fits converge, the analytical 1-halo + 2-halo projected surface density model recovers true halo masses with an average bias of $1.4\%$ (some halos below $10^{14}\ M_\odot/h$ fail to converge, yielding uncertainties exceeding $1.0\ \mathrm{dex}$).[^raw]
- **Zero correlation for 3D subhalo counts:** For subhalos with mass $> 5 \times 10^9\ M_\odot/h$, 3D aperture counts show no significant correlation with mass measurement deviation $\Delta$: $\alpha = 0.009 \pm 0.033$, $\beta = -0.003 \pm 0.006$ for $N_{\mathrm{3D}}$ ($1\ \mathrm{cMpc}/h$ radius), and $\alpha = 0.011 \pm 0.032$, $\beta = -0.002 \pm 0.006$ for $N_{\mathrm{r3D}}$ ($R_{\mathrm{200m}}$ radius).[^raw]
- **Significant correlation for 2D projected subhalo counts:** Projected counts exhibit strong positive correlation with $\Delta$: $\alpha = 0.259 \pm 0.031$, $\beta = 0.036 \pm 0.006$ for $N_{\mathrm{2D}}$ ($1\ \mathrm{cMpc}/h$); $\alpha = 0.268 \pm 0.031$, $\beta = 0.038 \pm 0.006$ for $N_{\mathrm{r2D}}$ ($R_{\mathrm{200m}}$); and the strongest correlation for the iterative aperture $N_{\mathrm{iterR}}$, with $\alpha = 0.414 \pm 0.053$, $\beta = 0.062 \pm 0.010$.[^raw]
- **Resulting mass measurement bias:** Stacking halos selected by $N_{\mathrm{2D}}$, $N_{\mathrm{r2D}}$, or $N_{\mathrm{iterR}}$ yields mass biases reaching $\sim 10\%$ at the high-mass end (matching DES Y1 findings), whereas selection by $N_{\mathrm{3D}}$, $N_{\mathrm{r3D}}$, or true $M_{\mathrm{200m}}$ shows negligible bias.[^raw]

## Key Equations & Formalism

- **Projected surface mass density model (1-halo + 2-halo):**
  $$\Sigma(r | M_{\mathrm{200m}}, c, z) = \max\left(\Sigma_{\mathrm{NFW}}(r | M_{\mathrm{200m}}, c),\, \Sigma_{\mathrm{2\text{-}halo}}(r | M_{\mathrm{200m}}, z)\right)$$
  $$\Sigma_{\mathrm{2\text{-}halo}}(r | M_{\mathrm{200m}}, z) = b(M_{\mathrm{200m}}, z)\, \Sigma_{\mathrm{nl}}(r | M_{\mathrm{200m}}, z), \qquad \Sigma_{\mathrm{nl}}(r | M_{\mathrm{200m}}, z) = \int_{-\infty}^{+\infty} \mathrm{d}\chi\, \rho_m\, \xi_{\mathrm{nl}}(\sqrt{r^2 + \chi^2})$$
  where $\Sigma_{\mathrm{NFW}}$ is the projected NFW profile, $b(M_{\mathrm{200m}}, z)$ is the halo bias, $\rho_m$ is the mean matter density, and $\xi_{\mathrm{nl}}$ is the 3D nonlinear matter correlation function.[^raw]

- **Subhalo count–mass–deviation relation:**
  $$\log N \sim \mathcal{N}\left(\mu(M_{\mathrm{true}}, M_{\mathrm{fit}}),\, \sigma^2(M_{\mathrm{true}}, M_{\mathrm{fit}})\right), \qquad \Delta = \log M_{\mathrm{fit}} - \log M_{\mathrm{true}}$$
  $$\mu(M_{\mathrm{true}}, M_{\mathrm{fit}}) = a (\log M_{\mathrm{true}} - 14.0) + b + (\alpha + \beta \Delta)\Delta, \qquad \sigma(M_{\mathrm{true}}, M_{\mathrm{fit}}) = \sigma_0 + q (\log M_{\mathrm{true}} - 15.5)$$
  where $a, b$ describe the mean log-linear scaling, $\alpha, \beta$ parameterize the first- and second-order dependence on mass measurement deviation $\Delta$, and $\sigma_0, q$ parameterize the mass-dependent Gaussian scatter.[^raw]

- **Iterative 2D aperture relation:**
  $$N_{\mathrm{iterR}} = 26.514 \times \left(\frac{R_{\mathrm{iter}}}{\mathrm{cMpc}/h}\right)^{2.414}$$
  which mimics observational richness-dependent aperture iteration using the mean $R_{\mathrm{200m}}$–$N_{\mathrm{r2D}}$ scaling.[^raw]

- **Forward-modeled mass measurement bias:**
  $$M_M(N) = \frac{1}{P(N)} \int_{-\infty}^{\infty} \mathrm{d}\Delta \int_{10^{13.75}}^{\infty} \mathrm{d}M\, (M\, 10^\Delta)\, P(N | M, \Delta)\, P(\Delta | M)\, P(M)$$
  $$M_T(N) = \frac{1}{P(N)} \int_{-\infty}^{\infty} \mathrm{d}\Delta \int_{10^{13.75}}^{\infty} \mathrm{d}M\, M\, P(N | M, \Delta)\, P(\Delta | M)\, P(M), \qquad \mathrm{Bias} = \log\frac{M_M(N)}{M_T(N)}$$
  where $M_M(N)$ is the average measured mass, $M_T(N)$ is the average true mass, $P(M)$ is the Tinker halo mass function, and $P(\Delta | M)$ is a Log-Normal distribution normalized such that $\int_{-\infty}^{\infty} \mathrm{d}\Delta\, 10^\Delta P(\Delta | M) = 1$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\mathrm{200m}}$ | True halo mass within spherical overdensity $200\rho_m$ | $M_\odot/h$ |
| $R_{\mathrm{200m}}$ | Halo radius enclosing $200\rho_m$ | $\mathrm{cMpc}/h$ (mean $0.87\ \mathrm{cMpc}/h$) |
| $M_{\mathrm{true}}, M_{\mathrm{fit}}$ | True halo mass and MCMC-fitted projected mass | $M_\odot/h$ |
| $\Delta$ | Logarithmic mass measurement deviation, $\log M_{\mathrm{fit}} - \log M_{\mathrm{true}}$ | $\mathrm{dex}$ |
| $\Sigma(r)$ | Projected mass surface density at projected radius $r$ | $M_\odot\, h / \mathrm{cMpc}^2$ |
| $c$ | NFW halo concentration parameter | dimensionless |
| $b(M_{\mathrm{200m}}, z)$ | Linear halo bias | dimensionless |
| $\xi_{\mathrm{nl}}$ | 3D nonlinear matter correlation function | dimensionless |
| $N_{\mathrm{3D}}, N_{\mathrm{2D}}$ | Massive subhalo counts ($> 5 \times 10^9\ M_\odot/h$) within $1\ \mathrm{cMpc}/h$ in 3D or 2D | count |
| $N_{\mathrm{r3D}}, N_{\mathrm{r2D}}$ | Massive subhalo counts within $R_{\mathrm{200m}}$ in 3D or 2D | count |
| $N_{\mathrm{iterR}}, R_{\mathrm{iter}}$ | Iteratively determined 2D subhalo count and corresponding aperture radius | count, $\mathrm{cMpc}/h$ |
| $\alpha, \beta$ | First- and second-order correlation coefficients between $\log N$ and $\Delta$ | dimensionless |
| $M_M(N), M_T(N)$ | Mean measured mass and mean true mass of halos selected by observable $N$ | $M_\odot/h$ |

## Data, Mocks & Tools Used

- [IllustrisTNG](../entities/illustristng.md) — Uses TNG 300-1 hydrodynamic simulation (snapshot 79 at $z = 0.27$, plus $z = 0.42$ and $z = 0.58$) for fiducial halo profiles and subhalo counts, and TNG-Dark-300-1, TNG 300-2, and TNG 300-3 for baryonic and resolution sensitivity tests.[^raw]
- [emcee](../entities/emcee.md) — MCMC sampler used both to fit individual/stacked projected halo density profiles for $(M_{\mathrm{200m}}, c)$ and to constrain the 6-parameter $P(N | M, \Delta)$ relation.[^raw]

## Entities Mentioned

- [IllustrisTNG](../entities/illustristng.md) — Primary hydrodynamic simulation suite (TNG 300-1, TNG-Dark-300-1, TNG 300-2, TNG 300-3).
- [Dark Energy Survey (DES)](../entities/des.md) — Motivating optical cluster cosmology survey where selection-induced weak-lensing mass bias was identified.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced optical wide-field cluster cosmology survey.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical survey requiring mitigation of cluster selection effects.
- [emcee](../entities/emcee.md) — Affine-invariant MCMC ensemble sampler used for mass and scaling-relation parameter inference.

## Concepts Covered

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Central focus: how selecting clusters on projected galaxy/subhalo counts biases stacked weak-lensing mass estimates.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection over $120\ \mathrm{cMpc}/h$ inducing correlation between richness-like counts and projected mass deviations.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing-like projected surface mass density $\Sigma(r)$ measurements and stacked mass recovery.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Parameterization of $P(N | M, \Delta)$ extending standard log-linear scaling with $\Delta$-dependent correlation terms.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker (2008) mass function used as $P(M)$ in the forward model of selection bias.
- [NFW Profile](../concepts/nfw-profile.md) — Projected NFW 1-halo term in the analytical mass-fitting model.
- [Halo Model](../concepts/halo-model.md) — Combined 1-halo NFW and 2-halo nonlinear matter correlation model for $\Sigma(r)$.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological implications of selection bias on cluster mass calibration and abundance modeling.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Assessed via TNG 300-1 vs. TNG-Dark-300-1 ($\sim 10\%$ difference inside $200\ \mathrm{cKpc}/h$).
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation with flat priors and $\chi^2$ likelihoods.

## Limitations & Caveats

- **Simplified cluster-galaxy proxy:** Cluster member galaxies are modeled directly as dark matter subhalos above $5 \times 10^9\ M_\odot/h$ rather than running a full red-sequence photometric cluster finder (e.g., redMaPPer) on synthetic galaxies.[^raw]
- **Idealized projection geometry:** Particles and subhalos are projected along a fixed simulation box axis ($Z$) over $120\ \mathrm{cMpc}/h$ (symmetrized by a factor of 2) rather than using full light-cone realizations or realistic weak-lensing shape noise and photometric redshift uncertainties.[^raw]
- **Lower-mass boundary and fit convergence:** The $M_{\mathrm{200m}} > 10^{13.75}\ M_\odot/h$ mass cut induces a negative bias turn-over at the low-mass end due to missing up-scattered halos, and a subset of halos below $10^{14}\ M_\odot/h$ in under-dense environments fail to converge in 2D MCMC fits (uncertainties $> 1.0\ \mathrm{dex}$).[^raw]
- **Single-halo stacked profile approximation:** Stacked mass recovery fits Equations (1) with a single mass and concentration to averaged profiles, an approximation noted as accurate only at the $\sim 5\%$ level.[^raw]

## Key Figures

- `Figure_1.png` — Projected mass surface density profiles $\Sigma(r)$ of the 254 TNG 300-1 halos color-coded by their weak-lensing-like mass measurement deviations, with mean and $1\sigma$ range.[^raw]
- `Figure_2.png` — Recovered MCMC halo masses vs. true $M_{\mathrm{200m}}$, highlighting unconverged low-mass fits ($> 1.0\ \mathrm{dex}$ error bars) and the $1.4\%$ average mass bias for converged halos.[^raw]
- `Figure_3_3D.png` — 3D subhalo counts $N_{\mathrm{3D}}$ vs. true halo mass color-coded by mass measurement deviation, showing no correlation between $N_{\mathrm{3D}}$ and $\Delta$.[^raw]
- `Figure_3_2D.png` — 2D projected subhalo counts $N_{\mathrm{2D}}$ vs. true halo mass color-coded by mass measurement deviation, showing positive correlation with $\Delta$ and residuals relative to the fitted model.[^raw]
- `Figure_4.png` — Measured and forward-modeled mass measurement bias $\log(M_M / M_T)$ as a function of mass for halos selected by $N_{\mathrm{2D}}$, $N_{\mathrm{r2D}}$, $N_{\mathrm{iterR}}$, $N_{\mathrm{3D}}$, $N_{\mathrm{r3D}}$, and $\log M_{\mathrm{200m}}$.[^raw]

[^raw]: Zhang, Yuanyuan (2022). "The effect of selection - a tale of cluster mass measurement bias induced by correlation and projection." 2022MNRAS.511L..30Z.
