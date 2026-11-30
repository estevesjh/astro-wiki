---
type: Source
title: "The Large-scale Bias of Dark Matter Halos: Numerical Calibration and Model Tests"
description: "Calibrates a universal, $\\Delta$-adaptable fitting function for the large-scale bias of spherical-overdensity dark matter halos across six decades in mass and tests the peak-background split."
tags: ["cosmology", "halo-bias", "n-body-simulations"]
aliases: ["2010ApJ...724..878T", "1001.3162"]
bibcode: "2010ApJ...724..878T"
arxiv: "1001.3162"
doi: "10.1088/0004-637X/724/2/878"
year: 2010
first_author: "Tinker, Jeremy L."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010ApJ...724..878T"
sources:
  - id: "raw"
    resource: "../../raw/2010ApJ...724..878T"
    title: "The Large-scale Bias of Dark Matter Halos: Numerical Calibration and Model Tests"
    author: "human:tinker"
    last_modified: "2010-01-01T00:00:00Z"
---

# Tinker (2010): The Large-scale Bias of Dark Matter Halos: Numerical Calibration and Model Tests

## Summary

Tinker et al. (2010) measure the large-scale clustering of dark matter halos across a suite of 15 collisionless cosmological N-body simulations of the flat $\Lambda$CDM cosmology, spanning nearly six decades in halo mass from $M \sim 10^{10}\,h^{-1}M_\odot$ to massive galaxy clusters.[^raw] Halos are identified using the spherical overdensity (SO) algorithm with a range of interior overdensities $\Delta$ relative to the mean matter density, and the authors calibrate a flexible fitting function for the large-scale bias $b(\nu)$ that is adaptable to any value of $\Delta$ within their calibrated range.[^raw] By coupling this bias relation to the normalized SO halo mass functions of Tinker et al. (2008), the integrated bias of all dark matter is normalized to unity.[^raw]

The authors demonstrate that the bias of massive, rare halos ($\nu \gtrsim 2$) at $\Delta = 200$ is systematically higher than predicted by the ellipsoidal collapse model of Sheth, Mo, & Tormen (2001), approaching the spherical collapse prediction for the rarest peaks, while friends-of-friends halos with linking length $l = 0.2$ exhibit $\sim 10\%$ lower bias than $\Delta = 200$ SO halos.[^raw] In contrast to the SO halo mass function, which evolves by up to $\sim 50\%$ from $z = 0$ to $z = 2.5$, the universal bias function $b(\nu)$ shows little to no redshift evolution ($\lesssim 5\%$).[^raw] Finally, testing the peak-background split against their numerical mass and bias functions reveals that the analytic model captures the qualitative $\Delta$-dependence but leaves $\sim 20\%$ residuals at both low and high masses.[^raw]

## Key Claims & Measurements

- **Simulation-to-simulation scatter:** The calibrated SO large-scale bias fitting function exhibits a $\sim 6\%$ scatter across the 15-simulation suite.[^raw]
- **Impact on Dark Energy Figure-of-Merit:** Combined with the $5\%$ uncertainty in the Tinker et al. (2008) halo mass function, the $\sim 6\%$ scatter in halo bias reduces the Dark Energy Task Force (DETF) Figure-of-Merit for cluster abundance surveys by $25\text{--}50\%$, depending on survey specifications.[^raw]
- **SO vs. FOF(0.2) bias offset:** Halo bias measured for friends-of-friends halos with linking length $l = 0.2$ is systematically lower than for canonical $\Delta = 200$ SO halos by $\sim 10\%$, and at $\nu = 3$ the FOF(0.2) results agree with Sheth, Mo, & Tormen (2001) and Pillepich et al. (2008).[^raw]
- **Negligible redshift evolution:** Within the statistical precision of the simulation set over $0 \le z \le 2.5$, any redshift evolution of $b(\nu)$ at fixed peak height is constrained to $\lesssim 5\%$, contrasting with the $\sim 50\%$ evolution of the SO mass function over the same baseline.[^raw]
- **Peak-background split residuals:** Applying the first-order peak-background split to the Tinker et al. (2008) mass function reproduces the numerical bias to $\lesssim 20\%$ and tracks the relative shift with $\Delta$, but leaves $\sim 20\%$ residuals at both low and high $\nu$ for $\Delta = 200$ and diverges asymptotically at high peaks ($b \sim \nu^2$ analytically vs. $b \sim \nu^{2.4}$ in the numerical fit).[^raw]
- **SO halo mass overlap:** Allowing SO spheres to overlap as long as centers lie outside $R_\Delta$ results in $\sim 0.7\%$ of total halo mass being double-counted across multiple halos.[^raw]

## Key Equations & Formalism

- **Large-scale halo bias from the power spectrum:**
  $$b^2(k) = \frac{P_h(k)}{P_{\rm lin}}$$
  where $P_h(k)$ is the shot-noise-subtracted, aliasing-deconvolved halo power spectrum and $P_{\rm lin}$ is the linear dark matter power spectrum; $b^2$ is averaged over the 10 largest wavelength modes (5 largest for $L_{\rm box} < 200\,h^{-1}\mathrm{Mpc}$), and cross-checked with the halo-mass cross-power spectrum $b_{hm} = P_{hm}/P_{\rm lin}$.[^raw]

- **Linear matter variance and peak height:**
  $$\sigma^2(R) = \frac{1}{2\pi^2}\int P(k,z)\hat{W}^2(k,R)k^2\,dk$$
  where $P(k,z)$ is the linear power spectrum at redshift $z$, $\hat{W}(k,R)$ is the Fourier transform of the spherical top-hat window at Lagrangian radius $R = (3M / 4\pi \bar{\rho}_m)^{1/3}$, and peak height is $\nu = \delta_c / \sigma(M)$ with $\delta_c = 1.686$.[^raw]

- **Calibrated $\Delta$-adaptable halo bias fitting function:**
  $$b(\nu) = 1 - A\frac{\nu^{a}}{\nu^{a} + \delta_c^{a}} + B\nu^{b} + C\nu^{c}$$
  where $(A, a, B, b, C, c)$ are $\Delta$-dependent parameters calibrated such that $b \to 1$ as $\sigma \to 0$ (for $a > 0$) and the mean bias of all dark matter is normalized to unity when coupled with the Tinker et al. (2008) mass function.[^raw]

- **Spherical collapse peak-background split bias:**
  $$b(\nu) = 1 + \frac{\nu^2 - 1}{\delta_c}$$
  which overpredicts simulation bias for $1 \lesssim \nu \lesssim 3$ and slightly underpredicts it at the lowest masses.[^raw]

- **First-order Eulerian peak-background split bias from the T08 mass function:**
  $$b(\nu) \approx 1 + \frac{\gamma \nu^{2} - (1 + 2\eta)}{\delta_c} + \frac{2\phi/\delta_c}{1 + (\beta \nu)^{2\phi}}$$
  where $\gamma$, $\eta$, $\phi$, and $\beta$ are the Tinker et al. (2008) mass function parameters.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta$ | Halo spherical overdensity threshold relative to mean matter density | dimensionless |
| $M_\Delta$ | Spherical overdensity halo mass within radius $R_\Delta$ | $h^{-1}M_\odot$ |
| $R_\Delta$ | Halo spherical overdensity radius | $h^{-1}\mathrm{Mpc}$ |
| $\bar{\rho}_m(z)$ | Mean matter density of the universe at redshift $z$ | $h^2 M_\odot\,\mathrm{Mpc}^{-3}$ |
| $b(\nu)$ | Large-scale linear halo bias | dimensionless |
| $b_{hm}$ | Halo-mass cross-power bias ($P_{hm}/P_{\rm lin}$) | dimensionless |
| $P_h(k)$ | Shot-noise-subtracted halo power spectrum | $h^{-3}\mathrm{Mpc}^3$ |
| $P_{\rm lin}$ | Linear dark matter power spectrum | $h^{-3}\mathrm{Mpc}^3$ |
| $\nu$ | Peak height in the linear density field ($\delta_c / \sigma(M)$) | dimensionless |
| $\delta_c$ | Linear critical overdensity for spherical collapse ($\delta_c = 1.686$) | dimensionless |
| $\sigma(M)$ | Linear rms matter variance smoothed on Lagrangian mass scale $M$ | dimensionless |
| $l$ | Friends-of-friends (FOF) linking length parameter | dimensionless |

## Data, Mocks & Tools Used

- **Collisionless $\Lambda$CDM N-body suite (15 simulations):** `H768`, `H384`, `H271`, `H192`, `H96`, `L1280` (49 independent realizations with 2LPT initial conditions), `L500`, `L250`, `L120`, `L80`, `L1000W`, `H384W`, `H384Omega_m`, `L120W`, and `L80W`, spanning box sizes $80\text{--}1280\,h^{-1}\mathrm{Mpc}$ and particle masses $6.86 \times 10^{7}\text{--}5.99 \times 10^{11}\,h^{-1}M_\odot$ over $0 \le z \le 2.5$.[^raw]
- [GADGET2](../entities/gadget2.md) — Used to run the `L1280` and `L500` simulations with spline softening.[^raw]
- [ART (Adaptive Refinement Tree)](../entities/art.md) — Used to run the `L250`, `L120`, `L80`, `L1000W`, `L120W`, and `L80W` simulations.[^raw]
- **HOT (Hashed Oct-Tree)** (`entities/hot`, candidate) — Used to run the `H768`, `H384`, `H271`, `H192`, `H96`, `H384W`, and `H384Omega_m` simulations with Plummer softening.[^raw]

## Entities Mentioned

- [GADGET2](../entities/gadget2.md) — TreePM N-body simulation code used for `L1280` and `L500`.[^raw]
- [ART (Adaptive Refinement Tree)](../entities/art.md) — Adaptive mesh refinement N-body code used for six simulations in the suite.[^raw]
- **HOT (Hashed Oct-Tree)** (`entities/hot`, candidate) — Tree N-body code used for seven simulations in the suite.[^raw]
- [WMAP](../entities/wmap.md) — CMB anisotropy measurements motivating the WMAP1 and WMAP3 $\Lambda$CDM parameter sets used in the simulation suite.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Dark Energy Figure-of-Merit metric used to quantify the cosmological impact of the $6\%$ bias scatter.[^raw]

## Concepts Covered

- **Halo Bias** (`concepts/halo-bias`, candidate) — Primary subject: numerical calibration of large-scale SO halo bias $b(\nu)$ and comparison with FOF(0.2) and analytic models.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Coupled to the bias function via the unity dark matter normalization constraint and used as input for the peak-background split test.[^raw]
- **Peak-Background Split** (`concepts/peak-background-split`, candidate) — Tested at first order against the numerical SO bias and mass functions across $\Delta$.[^raw]
- **Spherical Overdensity** (`concepts/spherical-overdensity`, candidate) — Halo identification algorithm defining $M_\Delta$ within spheres of mean interior density $\Delta \bar{\rho}_m(z)$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Relies on the unity normalization of halo bias so that all dark matter is unbiased against itself.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cluster self-calibration and abundance constraints depend on the calibrated mass and bias functions and their uncertainties.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Highlighted as a key open test for whether halo bias universality holds under time-varying dark energy.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Discussed indirectly via environmental truncation of low-mass halo growth near massive objects and concentration-dependent FOF/SO mass ratios.[^raw]

## Limitations & Caveats

- **Constant dark energy assumption:** Both Tinker et al. (2008) and this study focus exclusively on flat $\Lambda$CDM cosmologies with constant vacuum energy density; universality of $b(\nu)$ under evolving dark energy equations of state remains untested.[^raw]
- **Resolution and box-size cuts:** Halos are restricted to $\ge 400$ particles, force resolution caps the maximum reliable overdensity $\Delta_{\rm max}$ (e.g., `L1280` is used only at $\Delta = 200$), and $z = 2.5$ outputs of `L120` and `L120W` are excluded because their power spectra do not converge to an asymptotic large-scale value.[^raw]
- **Peak-background split simplifications:** The first-order Taylor expansion assumes $\delta_1 = \delta_c = 1.686$ (ignoring environmental effects on low-mass halo collapse) and equates the Lagrangian smoothing mass scale with the final collapsed halo mass.[^raw]
- **FOF vs. SO discrepancy:** FOF(0.2) and $\Delta = 200$ SO halo catalogs do not yield identical bias at fixed $\nu$ due to bridging of distinct halos and concentration-dependent FOF-to-SO mass ratios.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Tinker, Jeremy L. (2010). "The Large-scale Bias of Dark Matter Halos: Numerical Calibration and Model Tests." 2010ApJ...724..878T.
