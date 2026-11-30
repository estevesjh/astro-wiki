---
type: Source
title: "Dark Quest. I. Fast and Accurate Emulation of Halo Clustering Statistics and Its Application to Galaxy Clustering"
description: "Presents the Dark Quest $N$-body simulation suite across 101 flat $w$CDM cosmologies and introduces Dark Emulator, a PCA- and Gaussian Process-based emulator for halo mass functions and halo clustering statistics."
tags: ["cosmology", "simulations", "halo-model"]
aliases: ["2019ApJ...884...29N", "1811.09504"]
bibcode: "2019ApJ...884...29N"
arxiv: "1811.09504"
doi: "10.3847/1538-4357/ab3719"
year: 2019
first_author: "Nishimichi, Takahiro"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:08Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...884...29N"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...884...29N"
    title: "Dark Quest. I. Fast and Accurate Emulation of Halo Clustering Statistics and Its Application to Galaxy Clustering"
    author: "human:nishimichi"
    last_modified: "2019-01-01T00:00:00Z"
---

# Nishimichi (2019): Dark Quest. I. Fast and Accurate Emulation of Halo Clustering Statistics and Its Application to Galaxy Clustering

## Summary
Nishimichi et al. (2019) introduce the **Dark Quest** suite of $N$-body simulations and the [Dark Emulator](../entities/dark-emulator.md) software package to provide fast, accurate predictions of dark matter halo statistical quantities across flat $w$CDM cosmologies.[^raw] The simulation suite comprises $2048^3$-particle $N$-body runs in $1$ or $2\,\mathrm{Gpc}/h$ comoving boxes covering $101$ flat $w$CDM cosmological models ($100$ models around a fiducial $\Lambda$CDM cosmology) sampled with a maximin-distance Sliced Latin Hypercube Design, with halo catalogs extracted at $21$ redshifts in $z = [0, 1.48]$ down to $M_{200} \gtrsim 10^{12}\,h^{-1}M_\odot$.[^raw]

Rather than emulating galaxy observables directly for a fixed galaxy-halo model, [Dark Emulator](../entities/dark-emulator.md) emulates fundamental halo quantities—the [Halo Mass Function](../concepts/halo-mass-function.md), halo-matter cross-correlation function, halo auto-correlation function, and matter/halo propagators—using Principal Component Analysis (PCA) for dimensionality reduction and Gaussian Process Regression (GPR).[^raw] These halo modules can then be combined analytically at the equation level with an empirical [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) prescription and radial satellite profiles via FFTLog transforms to compute galaxy-galaxy weak lensing ($\Delta\Sigma_\mathrm{g}$) and projected galaxy clustering ($w_\mathrm{gg}$) in a few CPU seconds.[^raw]

## Key Claims & Measurements
- **Simulation suite:** $2048^3$ particles in $1$ or $2\,\mathrm{Gpc}/h$ comoving boxes across $101$ flat $w$CDM models (100 sampled via Sliced Latin Hypercube Design around a fiducial $\Lambda$CDM model), with $21$ output redshifts over $z = [0, 1.48]$ and spherical overdensity halos ($M_{200} \gtrsim 10^{12}\,h^{-1}M_\odot$).[^raw]
- **Halo mass function accuracy:** Achieves $1\text{--}2\%$ rms error across $20$ independent validation cosmologies, except at the high-mass end ($M \gtrsim 10^{14}\,h^{-1}M_\odot$) where Poisson noise is significant in both training and validation sets.[^raw]
- **Halo-matter cross-correlation accuracy:** For halos with number density $10^{-4}\,(h^{-1}\mathrm{Mpc})^{-3}$ resembling host halos of [SDSS](../entities/sdss.md) CMASS/LRG galaxies at $z \sim 0.5$, $\xi_{\rm hm}$ is predicted to better than $2\%$ ($\sim 2\%$ rms error) over comoving separations $0.1\,h^{-1}\mathrm{Mpc} < x < 30\,h^{-1}\mathrm{Mpc}$.[^raw]
- **Halo auto-correlation accuracy:** For the same CMASS-like halo sample, $\xi_{\rm hh}$ is predicted to better than $4\%$ ($\sim 3\text{--}4\%$ rms error), degrading at $x \lesssim 1\,h^{-1}\mathrm{Mpc}$ due to the halo exclusion effect.[^raw]
- **Worst-case validation bound:** Across all tested halo masses and separations in the $20$ validation models, the largest discrepancy between emulator predictions and simulations does not exceed $5\%$.[^raw]
- **Computational speed:** Evaluates halo statistics in $\sim 100\,\mathrm{ms}$ and HOD-integrated galaxy clustering/lensing observables in a few CPU seconds on a standard laptop computer.[^raw]
- **Large-scale cross-correlation coefficient:** The halo-matter and HOD galaxy-matter cross-correlation coefficient $r_{\rm gm}(x)$ remains close to unity on large scales.[^raw]

## Key Equations & Formalism
- **Galaxy-galaxy weak lensing excess surface mass density:**
  $$\Delta\Sigma_\mathrm{g}(R) = \bar{\Sigma}_\mathrm{g}(<R) - \Sigma_\mathrm{g}(R)$$
  where $\Sigma_\mathrm{g}(R) = \bar{\rho}_{\mathrm{m0}} \int_{-\infty}^\infty \xi_\mathrm{gm}\!\left(\sqrt{R^2+\pi^2}\right)\,\mathrm{d}\pi$ is the comoving surface mass density, $\bar{\Sigma}_\mathrm{g}(<R) = \frac{2}{R^2}\int_0^R \Sigma_\mathrm{g}(y)\,y\,\mathrm{d}y$ is its aperture mean, $R$ and $\pi$ are transverse and line-of-sight comoving separations, and $\bar{\rho}_{\mathrm{m0}}$ is the present-day mean matter density.[^raw]
- **Projected galaxy auto-correlation function:**
  $$w_\mathrm{gg}(R) = 2\int_0^{\pi_\mathrm{max}} \xi_\mathrm{gg}\!\left(\sqrt{R^2+\pi^2}\right)\,\mathrm{d}\pi$$
  where $\xi_\mathrm{gg}$ is the three-dimensional galaxy auto-correlation function integrated over $[-\pi_\mathrm{max}, \pi_\mathrm{max}]$.[^raw]
- **Galaxy-matter cross-correlation coefficient:**
  $$r_{\rm gm}(x) \equiv \frac{\xi_{\rm gm}(x)}{\sqrt{\xi_{\rm gg}(x)\,\xi_{\rm mm}(x)}}$$
  which quantifies departures from deterministic linear bias ($r_{\rm gm} = 1$).[^raw]
- **Primary emulated halo statistics:**
  $$\frac{\mathrm{d}n}{\mathrm{d}M}(M, z, \boldsymbol{p})\,\mathrm{d}M, \qquad \xi_{\rm hm}(x; M, z, \boldsymbol{p}), \qquad \xi_{\rm hh}(x; M_1, M_2, z, \boldsymbol{p})$$
  representing the comoving halo mass function, halo-matter cross-correlation, and halo-halo auto-correlation as functions of halo mass(es), redshift $z$, comoving separation $x$, and cosmological parameters $\boldsymbol{p}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Spherical overdensity halo mass ($200\,\bar{\rho}_{\mathrm{m0}}$) | $h^{-1}M_\odot$ |
| $\mathrm{d}n/\mathrm{d}M$ | Comoving halo mass function | $(h^{-1}\mathrm{Mpc})^{-3}\,(h^{-1}M_\odot)^{-1}$ |
| $\xi_{\rm hm}(x; M, z)$ | 3D halo-matter cross-correlation function | dimensionless |
| $\xi_{\rm hh}(x; M_1, M_2, z)$ | 3D halo-halo auto-correlation function | dimensionless |
| $\xi_{\rm mm}(x)$ | 3D matter auto-correlation function | dimensionless |
| $\xi_{\rm gm}(x), \xi_{\rm gg}(x)$ | 3D galaxy-matter and galaxy-galaxy correlation functions | dimensionless |
| $r_{\rm gm}(x)$ | Galaxy-matter cross-correlation coefficient | dimensionless |
| $\Delta\Sigma_\mathrm{g}(R)$ | Excess surface mass density profile around galaxies | comoving surface mass density |
| $w_\mathrm{gg}(R)$ | Projected galaxy auto-correlation function | $h^{-1}\mathrm{Mpc}$ |
| $R, \pi$ | Transverse and line-of-sight comoving separations | $h^{-1}\mathrm{Mpc}$ |
| $\bar{\rho}_{\mathrm{m0}}$ | Present-day mean matter density | comoving mass density |
| $\boldsymbol{p}$ | Six-dimensional $w$CDM cosmological parameter vector | model-dependent |

## Data, Mocks & Tools Used
- [Dark Emulator](../entities/dark-emulator.md) — Developed and validated in this work to emulate halo mass functions, $\xi_{\rm hm}$, $\xi_{\rm hh}$, propagators, and derived galaxy clustering observables using PCA, GPR, and FFTLog.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — CMASS-like galaxy sample at $z \sim 0.5$ (characteristic halo number density $10^{-4}\,(h^{-1}\mathrm{Mpc})^{-3}$) used as the primary benchmark for emulator validation.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Target wide-area imaging survey for joint galaxy-galaxy lensing and clustering applications.[^raw]

## Entities Mentioned
- [Dark Emulator](../entities/dark-emulator.md) — Primary software product introduced in this paper.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic galaxy survey providing the CMASS benchmark regime.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Wide-field imaging survey motivated for joint-probe cosmology.
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing wide-area imaging survey.
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Ongoing wide-area imaging survey.
- [Subaru](../entities/subaru.md) — Observatory hosting HSC and the Prime Focus Spectrograph (PFS).
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Spectroscopic survey for large-scale structure.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-area imaging survey.
- [Euclid Mission](../entities/euclid.md) — Future space-based cosmological survey.
- [WFIRST](../entities/wfirst.md) — Future space-based cosmological survey.
- [Planck Collaboration](../entities/planck.md) — CMB experiment defining the reference parameter region.

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Emulated to $1\text{--}2\%$ accuracy across $w$CDM models.
- [Halo Model](../concepts/halo-model.md) — Simulation-calibrated halo framework combining emulated halo statistics with analytical galaxy-halo prescriptions.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Analytical prescription combined at the equation level with emulator outputs to predict galaxy clustering and lensing.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Predicted via $\Delta\Sigma_\mathrm{g}(R)$ from emulated $\xi_{\rm hm}$ and HOD modeling.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Large-scale BAO damping modeled via emulated matter and halo propagators.
- [Splashback Radius](../concepts/splashback-radius.md) — Halo boundary feature studied across cosmologies using emulated halo density profiles.
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Discussed as an unmodeled secondary dependence beyond halo mass.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Noted as a future application of the Dark Quest halo catalogs.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Noted for future incorporation of residual RSD effects.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Noted as an unmodeled small-scale effect to be added to mass profiles in future work.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Explored across the six-parameter flat $w$CDM cosmological space.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Target MCMC parameter inference application enabled by fast emulator evaluation.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Diagonal, cosmology-independent sample variance approximation used in emulator construction.

## Limitations & Caveats
- **Precision for Stage-IV surveys:** The current accuracy does not yet meet requirements for future surveys such as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid Mission](../entities/euclid.md), and [WFIRST](../entities/wfirst.md) without additional simulation volume and reduced statistical noise.[^raw]
- **Mass resolution floor:** Supports halos with $M_{200} \gtrsim 10^{12}\,h^{-1}M_\odot$, limiting direct application to less massive host halos such as those of emission line galaxies.[^raw]
- **Statistical and GPR approximations:** Assumes diagonal, cosmology-independent sample variance errors, models PCA coefficients independently via GPR without cross-correlations, and assumes a stationary metric in cosmological parameter space.[^raw]
- **Functional form and BAO shift:** Assumes specific functional forms for the halo mass function and propagator, and accounts for BAO damping while neglecting nonlinear BAO peak shifts.[^raw]
- **Unmodeled physical effects:** Does not include [Halo Assembly Bias](../concepts/assembly-bias.md), [Baryonic Feedback](../concepts/baryonic-feedback.md) on halo mass profiles, or residual [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) in the current version.[^raw]

## Key Figures
- `DE_architecture.pdf` — Schematic architecture of [Dark Emulator](../entities/dark-emulator.md) modules and workflow.[^raw]
- `HMF_zin.pdf` — Halo mass function redshift dependence in the emulator.[^raw]
- `MF_correction.pdf` — Halo mass function correction behavior across models.[^raw]
- `MF_nocorrection.pdf` — Uncorrected halo mass function comparison.[^raw]
- `auto_dep.pdf` — Dependence of the halo auto-correlation function on model parameters.[^raw]
- `auto_halodef_1E-3.pdf` — Halo auto-correlation comparison for halo number density $10^{-3}\,(h^{-1}\mathrm{Mpc})^{-3}$.[^raw]
- `auto_validation_new_dens21_snap10.pdf` — Validation of the halo auto-correlation function against test simulations.[^raw]
- `auto_zin.pdf` — Redshift dependence of the halo auto-correlation function.[^raw]
- `bias_ndens.pdf` — Halo bias as a function of halo number density.[^raw]
- `BAO_scaledependent_rev.pdf` — Scale-dependent clustering behavior around the BAO scale.[^raw]
- `BAO_xihh_1E-3.pdf` — Halo auto-correlation on BAO scales for number density $10^{-3}\,(h^{-1}\mathrm{Mpc})^{-3}$.[^raw]
- `BAO_xihh_1E-5.pdf` — Halo auto-correlation on BAO scales for number density $10^{-5}\,(h^{-1}\mathrm{Mpc})^{-3}$.[^raw]
- `BAO_xihm_1E-3.pdf` — Halo-matter cross-correlation on BAO scales for number density $10^{-3}\,(h^{-1}\mathrm{Mpc})^{-3}$.[^raw]
- `BAO_xihm_1E-5.pdf` — Halo-matter cross-correlation on BAO scales for number density $10^{-5}\,(h^{-1}\mathrm{Mpc})^{-3}$.[^raw]
- `BAO_ximm.pdf` — Matter auto-correlation function on BAO scales.[^raw]

[^raw]: Nishimichi, Takahiro (2019). "Dark Quest. I. Fast and Accurate Emulation of Halo Clustering Statistics and Its Application to Galaxy Clustering." 2019ApJ...884...29N.
