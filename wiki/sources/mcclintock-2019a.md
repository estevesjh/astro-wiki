---
type: Source
title: "The Aemulus Project. II. Emulating the Halo Mass Function"
description: "Constructs and validates a Gaussian Process emulator for the spherical-overdensity halo mass function across flat wCDM cosmologies using the Aemulus N-body simulation suite."
tags: ["cluster-cosmology", "halo-mass-function", "emulator", "author-selection"]
author_selection: true
aliases: ["McClintock2019", "2019ApJ...872...53M", "1804.05866"]
bibcode: "2019ApJ...872...53M"
arxiv: "1804.05866"
doi: "10.48550/arXiv.1804.05866"
year: 2019
first_author: "McClintock, Thomas"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...872...53M"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...872...53M"
    title: "The Aemulus Project. II. Emulating the Halo Mass Function"
    author: "human:mcclintock"
    last_modified: "2019-01-01T00:00:00Z"
---

# McClintock (2019): The Aemulus Project. II. Emulating the Halo Mass Function

## Summary
This paper presents a Gaussian Process emulator for the [Halo Mass Function](../concepts/halo-mass-function.md) of dark matter halos defined by a spherical overdensity of $\Delta = 200$ times the mean background matter density ($M_{\rm 200b}$).[^raw] Rather than emulating the halo number density $n(M, z)$ directly, the authors fit a modified Tinker et al. (2008) halo multiplicity function $G(\sigma)$ whose parameters evolve linearly with scale factor $a$, and then interpolate those parameters across a 7-dimensional flat $w$CDM cosmological space ($\Omega_b h^2, \Omega_c h^2, w, n_s, H_0, N_{\text{eff}}, \sigma_8$).[^raw]

The emulator is trained on the **Aemulus** (`entities/aemulus`, candidate) suite of 40 $N$-body simulations ($L = 1050\,h^{-1}\mathrm{Mpc}$, $1400^3$ particles, effective volume $42\,(h^{-1}\mathrm{Gpc})^3$) spanning the $4\sigma$ parameter space allowed by [Planck](../entities/planck.md)/WMAP9 CMB, BOSS BAO, and Union 2.1 SNIa data.[^raw] Validation is performed against 35 independent test simulations (5 realizations of 7 cosmologies) as well as leave-one-out tests, achieving sub-percent accuracy in the power-law mass regime and demonstrating explicit non-universality of $G(\sigma)$ with respect to redshift, $\Omega_m$, and $\sigma_8$.[^raw]

To enable rigorous cosmological inference, the authors also calibrate an empirical residual uncertainty model $\sigma_{\rm model}(\nu, z)$ as a Gaussian random field correlated in peak height $\nu$ and redshift $z$.[^raw] They show that the resulting theoretical uncertainty is small enough to remain a negligible contributor (increasing the total error budget by less than 10% relative to mass calibration) for cluster abundance analyses through at least [DES](../entities/des.md) Year 5 and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) Year 1 out to $z = 1$.[^raw]

## Key Claims & Measurements
- **Training & Validation Suite:** Constructed from 40 training $N$-body simulations ($L = 1050\,h^{-1}\mathrm{Mpc}$, $1400^3$ particles, $M_{\rm part} = 3.513 \times 10^{10} (\Omega_m / 0.3)\,h^{-1}M_\odot$) and validated on 35 independent test simulations (5 realizations each for 7 cosmologies) across 10 snapshots from $z = 3$ to $z = 0$.[^raw]
- **Emulator Precision:** Achieves better than $1\%$ accuracy in the low-mass power-law regime across the redshifts considered in both leave-one-out and test-simulation comparisons; high-mass exponential-tail validation is limited by Poisson noise.[^raw]
- **Residual Model Validation:** Across 668 mass bins with more than 20 halos, only 6 bins exceed $3\sigma$ under the calibrated residual uncertainty model (with 4 of those occurring in a single cosmology).[^raw]
- **Mass Range Extrapolation:** Compares well against two higher-resolution $400\,h^{-1}\mathrm{Mpc}$ ($2048^3$ particles) simulations down to $\sim 10^{11}\,h^{-1}M_\odot$ at the $\sim 2\%$ level (conservatively quoted as $\approx 5\%$ precision), and is consistent with $3\,h^{-1}\mathrm{Gpc}$ ($2048^3$ particles) boxes for halos with $M \ge 3 \times 10^{14}\,h^{-1}M_\odot$ ($\ge 1000$ particles) up to $\sim 5 \times 10^{15}\,h^{-1}M_\odot$.[^raw]
- **Survey Requirements:** Demonstrates that emulator systematic uncertainty remains below the 10% error-budget threshold relative to weak-lensing mass calibration for [DES Year 1](../entities/des-y1.md), DES Year 5, and LSST Year 1 out to at least $z = 1$, whereas the $\approx 5\%$ ($z=0$) Tinker et al. (2008) model is insufficient beyond DES Y1.[^raw]
- **Non-Universality:** Confirms that the halo multiplicity function $G(\sigma)$ depends explicitly on $z$, $\Omega_m$, and $\sigma_8$ at fixed peak height $\nu$, violating universality.[^raw]

## Key Equations & Formalism
- **Halo Mass Function:**
  $$\frac{\mathrm{d}n}{\mathrm{d}M} = G(\sigma)\frac{\bar{\rho}_m}{M}\frac{\mathrm{d}\ln\sigma^{-1}}{\mathrm{d}M}$$
  where $\bar{\rho}_m$ is the mean comoving matter density and $\sigma(M, z)$ is the rms linear density variance on the Lagrangian halo scale $R = (3M / 4\pi\bar{\rho}_m)^{1/3}$.[^raw]
- **Halo Multiplicity Function & Normalization:**
  $$G(\sigma) = B\left[\left(\frac{\sigma}{e}\right)^{-d} + \sigma^{-f}\right]\exp\left(-g/\sigma^2\right), \quad B = 2\left[e^d g^{-d/2}\Gamma\left(\frac{d}{2}\right) + g^{-f/2}\Gamma\left(\frac{f}{2}\right)\right]^{-1}$$
  where $B$ is fixed by requiring $\int \mathrm{d}\ln\sigma^{-1}\,G(\sigma) = 1$, and $d, e, f, g$ govern the low-mass slope, amplitude, and exponential cutoff.[^raw]
- **Linear Scale-Factor Evolution of Fitting Parameters:**
  $$p(\Omega, a) = p_0(\Omega) + (a - 0.5)p_1(\Omega)$$
  with $d_0 = 2.4$ and $f_1 = 0.12$ fixed to break parameter degeneracies, while the remaining parameters are interpolated across cosmology via Gaussian Processes.[^raw]
- **Residual Uncertainty Covariance:**
  $$C(\nu_1, z_1, \nu_2, z_2) = e^{-\Delta\nu^2 - \Delta z^2}\,\sigma_{\rm model}(\nu_1, z_1)\,\sigma_{\rm model}(\nu_2, z_2)$$
  where $\Delta\nu = \nu_1 - \nu_2$ and $\Delta z = z_1 - z_2$, allowing MCMC marginalization over emulator systematics as a correlated Gaussian random field.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm 200b}$ | Spherical overdensity halo mass ($\Delta = 200$ times mean matter density) | $h^{-1}M_\odot$ |
| $\mathrm{d}n/\mathrm{d}M$ | Comoving halo number density per unit mass | $h^4\,\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $G(\sigma)$ | Halo multiplicity function | dimensionless |
| $\sigma(M, z)$ | RMS variance of the linear density field smoothed on scale $R$ | dimensionless |
| $\nu$ | Peak height, $\nu = \delta_c/\sigma$ with $\delta_c = 1.686$ | dimensionless |
| $P(k, z)$ | Linear matter power spectrum | $h^{-3}\,\mathrm{Mpc}^3$ |
| $\bar{\rho}_m$ | Mean comoving matter density | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $a$ | Cosmological scale factor, $a = (1+z)^{-1}$ | dimensionless |
| $d, e, f, g$ | Multiplicity function parameters evolving linearly in $a$ | dimensionless |
| $B$ | Normalization enforcing all dark matter resides in halos | dimensionless |
| $\sigma_{\rm model}(\nu, z)$ | Calibrated fractional modeling uncertainty of the emulator | dimensionless |
| $\chi_R$ | Standardized residual normalized by simulation and emulator errors | dimensionless |

## Data, Mocks & Tools Used
- **Aemulus Simulation Suite** (`entities/aemulus`, candidate) — 40 training + 35 test $N$-body boxes ($1050\,h^{-1}\mathrm{Mpc}$), plus $400\,h^{-1}\mathrm{Mpc}$ high-resolution and $3\,h^{-1}\mathrm{Gpc}$ large-volume check boxes.[^raw]
- [Rockstar](../entities/rockstar.md) — spherical overdensity ($M_{\rm 200b}$) halo finder applied across snapshots (retaining halos with $\ge 200$ particles).[^raw]
- [CAMB](../entities/camb.md) — used to specify initial conditions for the simulations.[^raw]
- [CLASS](../entities/class.md) — used to compute linear matter power spectra $P(k, z)$ for $\sigma(M, z)$ evaluation.[^raw]
- **GADGET** (`entities/gadget`, candidate) & **2LPT** (`entities/2lpt`, candidate) — $N$-body and initial-condition codes listed in software acknowledgments.[^raw]
- **george** (`entities/george`, candidate) & [emcee](../entities/emcee.md) — Gaussian Process and MCMC software packages used in the analysis.[^raw]

## Entities Mentioned
- **Aemulus Simulation Suite** (`entities/aemulus`, candidate) — primary simulation suite used to train and test the emulator.
- [Dark Energy Survey (DES)](../entities/des.md) — optical survey context; [DES Year 1](../entities/des-y1.md) mass calibration sets baseline accuracy requirements, with projections for DES Year 5.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — next-generation optical survey for which LSST Year 1 HMF accuracy requirements are evaluated.
- [Planck](../entities/planck.md) — CMB priors combined with WMAP9, BOSS BAO, and Union 2.1 SNIa to define the $w$CDM parameter space.
- [redMaPPer](../entities/redmapper.md) — optical cluster finder referenced via DES Y1 mass calibration.
- [Dark Energy Task Force (DETF)](../entities/detf.md) — referenced for cluster abundance as a dark energy probe.
- [CAMB](../entities/camb.md) — Boltzmann solver used for simulation initial conditions.
- [Rockstar](../entities/rockstar.md) — halo finder used to construct $M_{\rm 200b}$ catalogs.
- [CLASS](../entities/class.md) — Boltzmann solver used for linear $P(k, z)$ in the mass function fit.

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — core target quantity emulated across $w$CDM cosmologies and redshifts.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — motivating science application and survey accuracy-requirement framing.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — mass-observable calibration uncertainty sets the benchmark error budget for HMF systematics.
- **Gaussian Process Emulator** (`concepts/gaussian-process-emulator`, candidate) — statistical interpolation method over fitting-function parameters.
- **Spherical Overdensity** (`concepts/spherical-overdensity`, candidate) — $M_{\rm 200b}$ halo definition adopted throughout the paper.
- **HMF Non-Universality** (`concepts/hmf-non-universality`, candidate) — explicit dependence of $G(\sigma)$ on $z$, $\Omega_m$, and $\sigma_8$.

## Limitations & Caveats
- Calibrated strictly for spherical overdensity $M_{\rm 200b}$ halos identified with **Rockstar**; results cannot be trivially applied to friends-of-friends (FOF) halos or other mass definitions due to asymmetric scatter.[^raw]
- High-mass exponential-tail validation is limited by Poisson noise in halo counts, and the calibrated residual model $\sigma_{\rm model}(\nu, z)$ is only strictly valid within the training mass range.[^raw]
- Dark-matter-only $N$-body simulations neglect baryonic effects, which may also influence halo mass function universality.[^raw]
- Analytic transfer functions degraded emulator performance, requiring full Boltzmann-solver power spectra from **CLASS**.[^raw]
- Finite-particle resolution corrections from DeRose et al. (2017) are resolution-dependent and do not apply to the $3\,h^{-1}\mathrm{Gpc}$ boxes, requiring a $M \ge 3 \times 10^{14}\,h^{-1}M_\odot$ ($\ge 1000$ particles) cut for large-box comparisons.[^raw]

## Key Figures
- `testemu_acc.pdf` — Required HMF accuracy vs. redshift for DES Y1, DES Y5, and LSST Y1 compared to the emulator accuracy.[^raw]
- `contour_and_cosmos.pdf` — 1, 2, and $3\sigma$ CMB+BAO+SNIa likelihood contours in $(\sigma_8, \Omega_m)$ overlaid with the 40 training and 7 test cosmologies.[^raw]
- `multiplicity_figure.pdf` — Fractional variation of $G(\sigma)$ with $\Omega_m$, $z$, and $\sigma_8$ as a function of peak height $\nu$, demonstrating non-universality.[^raw]
- `other_sims_comparison.pdf` — Comparison of emulator predictions against $400\,h^{-1}\mathrm{Mpc}$ high-resolution boxes and $3\,h^{-1}\mathrm{Gpc}$ large-volume boxes.[^raw]
- `all_residuals.pdf` — Emulator residuals and the evaluated residual uncertainty model across redshifts.[^raw]
- `histfig.pdf` — Figure present in the raw directory (not included in the provided text excerpt).
- `testbox_final.pdf` — Figure present in the raw directory (not included in the provided text excerpt).
- `tinker_residuals.pdf` — Figure present in the raw directory (not included in the provided text excerpt).

[^raw]: McClintock, Thomas et al. (2019). "The Aemulus Project. II. Emulating the Halo Mass Function." 2019ApJ...872...53M.
