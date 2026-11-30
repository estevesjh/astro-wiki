---
type: Source
title: "Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data"
description: "Real-space cosmic shear two-point correlation function (xi_+, xi_-) analysis of the HSC SSP first-year shape catalog over 136.9 deg^2, yielding S_8 = 0.823^{+0.032}_{-0.028} in flat Lambda-CDM."
tags: ["weak-lensing", "cosmic-shear", "hsc-y1"]
aliases: ["2020PASJ...72...16H", "1906.06041"]
bibcode: "2020PASJ...72...16H"
arxiv: "1906.06041"
doi: "10.1093/pasj/psz138"
year: 2020
first_author: "Hamana, Takashi"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020PASJ...72...16H"
sources:
  - id: "raw"
    resource: "../../raw/2020PASJ...72...16H"
    title: "Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data"
    author: "human:hamana"
    last_modified: "2020-01-01T00:00:00Z"
---

# Hamana (2020): Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data

## Summary

This paper presents a blind cosmological analysis of real-space [Cosmic Shear](../concepts/cosmic-shear.md) two-point correlation functions (TPCFs, $\xi_\pm$) measured from the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Subaru Strategic Program first-year weak lensing shape catalog.[^raw] Covering $136.9\ \mathrm{deg}^2$ across six disjoint fields with $\sim 9.6$ million galaxies divided into four tomographic [Photometric Redshifts](../concepts/photometric-redshifts.md) bins ($0.3 < z < 1.5$, $\Delta z = 0.3$), the analysis achieves a total signal-to-noise ratio of $S/N = 18.7$ over $7' < \theta < 56'$ ($\xi_+$) and $28' < \theta < 178'$ ($\xi_-$), with no significant B-mode shear detected.[^raw]

Using a Bayesian likelihood analysis with a covariance matrix derived from $2268$ full-sky gravitational lensing ray-tracing mock realizations and marginalizing over [Intrinsic Alignments](../concepts/intrinsic-alignments.md), [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md), shear calibration, and photo-$z$ uncertainties, the authors constrain $S_8 \equiv \sigma_8\sqrt{\Omega_m/0.3} = 0.823_{-0.028}^{+0.032}$ and $\Omega_m = 0.332_{-0.096}^{+0.050}$ in a flat $\Lambda$CDM cosmology.[^raw] The real-space TPCFs probe lower multipoles ($\ell < 300$) than the companion HSC Y1 Fourier-space power spectrum analysis (`300 < \ell < 1900`), providing complementary cosmological information and an independent cross-check of systematics.[^raw]

## Key Claims & Measurements

- **Sample & Tomography:** The HSC Y1 shape catalog covers $136.9\ \mathrm{deg}^2$ ($12.1\ \mathrm{M}$ total galaxies; $i < 24.5$ AB mag; typical $i$-band seeing $0.58''$), from which $\sim 9.6\ \mathrm{M}$ galaxies in $0.3 < z < 1.5$ are split into four tomographic bins of width $\Delta z = 0.3$ containing $3.0\mathrm{M}$, $3.0\mathrm{M}$, $2.3\mathrm{M}$, and $1.3\mathrm{M}$ galaxies, with unweighted number densities of $6.1$, $6.1$, $4.6$, and $2.7\ \mathrm{arcmin}^{-2}$ (and a full-catalog effective number density of $16.5\ \mathrm{arcmin}^{-2}$).[^raw]
- **Detection & B-mode Null Test:** All ten auto- and cross-tomographic TPCF combinations are detected at a combined $S/N = 18.7$ (quoted as $19$ in the abstract) under a WMAP9 covariance over $7' < \theta < 56'$ for $\xi_+$ and $28' < \theta < 178'$ for $\xi_-$. The B-mode TPCF test yields $\chi^2 = 84.7$ for $N_d = 90$ degrees of freedom, consistent with zero B-modes.[^raw]
- **Fiducial $\Lambda$CDM Constraints:** For a flat $\Lambda$CDM model with fixed $\sum m_\nu = 0.06\ \mathrm{eV}$ (5 cosmological parameters + intrinsic alignments + 7 nuisance parameters), the best-fit yields $\chi^2 = 162.0$ for $167$ effective degrees of freedom, with marginalized 68% credible intervals $S_8 = 0.823_{-0.028}^{+0.032}$, $\Omega_m = 0.332_{-0.096}^{+0.050}$, and $\sigma_8 = 0.799_{-0.101}^{+0.112}$.[^raw]
- **$w$CDM Extension:** Allowing the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) $w$ to vary degrades the constraint to $S_8 = 0.816_{-0.053}^{+0.047}$, while HSC Y1 TPCFs alone do not place a useful constraint on $w$.[^raw]
- **Robustness to Systematics:** Varying astrophysical models ([Intrinsic Alignments](../concepts/intrinsic-alignments.md), [Baryonic Feedback](../concepts/baryonic-feedback.md)) and measurement systematics (PSF errors, shear calibration, stacked photo-$z$ $P(z)$, residual constant shear) shifts best-fit $S_8$ by at most $\sim 0.6\sigma$ of the statistical uncertainty.[^raw]
- **Comparison with Other Probes & HSC Fourier Analysis:** The $S_8$ constraint is consistent within $1\sigma$ with [Planck Collaboration / CMB](../entities/planck.md) and $\sim 1\sigma$ higher than [DES Year 1](../entities/des-y1.md), while sitting $\sim 2\sigma$ higher than KiDS+VIKING-450. Relative to the HSC Y1 Fourier-space power spectrum analysis ($300 < \ell < 1900$), the $\sim 1\sigma$ difference in $S_8$ corresponds to a $\sim 1.6\sigma$ statistical fluctuation in mocks, with mock cross-correlation coefficients $r(S_8) = 0.51$ and $r(\Omega_m) = 0.17$.[^raw]

## Key Equations & Formalism

- **Per-galaxy weak lensing shear estimator** (re-Gaussianization PSF correction with multiplicative and additive bias corrections):
  $$\hat{\gamma}_i = \frac{1}{1+\bar{m}} \left[ \frac{e_i}{2\mathcal{R}} - c_i \right]$$
  where $e_i$ is the two-component distortion, $c_i$ is the additive bias, $\bar{m}$ is the weighted-average multiplicative bias, and $\mathcal{R}$ is the shear responsivity.[^raw]
- **Weighted-average multiplicative bias and shear responsivity:**
  $$\bar{m} = \frac{\sum_i w_i m_i}{\sum_i w_i}, \qquad \mathcal{R} = 1 - \frac{\sum_i w_i e_{\rm rms}^2}{\sum_i w_i}$$
  where $w_i$ is the shape weight and $e_{\rm rms}$ is the intrinsic shape dispersion per component, summed over all galaxies in each tomographic bin.[^raw]
- **Stacked photometric redshift distribution** (used for systematic robustness tests against the fiducial COSMOS-reweighted $p^a(z)$):
  $$p^a(z) = \frac{\sum_j w_j P_j(z)}{\sum_j w_j}$$
  where $P_j(z)$ is the individual galaxy photo-$z$ PDF in tomographic bin $a$.[^raw]
- **Cosmic shear amplitude parameter:**
  $$S_8 \equiv \sigma_8 \sqrt{\frac{\Omega_m}{0.3}}$$
  parameterizing the degeneracy direction between $\sigma_8$ and $\Omega_m$ in cosmic shear measurements.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_\pm(\theta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $\theta$ | Angular separation between galaxy pairs | arcmin |
| $S_8$ | Lensing amplitude parameter, $\sigma_8 \sqrt{\Omega_m/0.3}$ | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $\hat{\gamma}_i$ | Weak lensing shear estimator for galaxy $i$ | dimensionless |
| $\bm{e}=(e_1, e_2)$ | Two-component galaxy shape distortion | dimensionless |
| $e_{\rm rms}$ | Intrinsic shape dispersion per component | dimensionless |
| $\mathcal{R}$ | Shear responsivity | dimensionless |
| $\bar{m}, c_i$ | Weighted-average multiplicative and additive shear biases | dimensionless |
| $w_i$ | Galaxy shape weight | dimensionless |
| $p^a(z)$ | True redshift distribution in tomographic bin $a$ | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses (fiducial $0.06$) | $\mathrm{eV}$ |

## Data, Mocks & Tools Used

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — First-year weak lensing shape catalog ($136.9\ \mathrm{deg}^2$, re-Gaussianization shapes) and star catalog for PSF residual tests.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Ground-based telescope hosting HSC for the SSP Wide survey.[^raw]
- [COSMOS](../entities/cosmos.md) — 30-band photo-$z$ catalog used to infer fiducial tomographic $p^a(z)$ via five-band photometric reweighting.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — External reference survey acknowledged for HSC data calibration/processing.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmology adopted for the 2268 full-sky ray-tracing mock realizations used to construct the covariance matrix.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute theoretical matter power spectra.[^raw]
- **Athena** (`entities/athena`, candidate) — Tree code used to measure two-point correlation functions.[^raw]
- [MultiNest](../entities/multinest.md) — Nested sampler used for Bayesian cosmological parameter inference.[^raw]
- [HEALPix](../entities/healpix.md) — Spherical pixelization software used with full-sky lensing simulations.[^raw]

## Entities Mentioned

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary survey providing the first-year shear and photo-$z$ catalogs.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Facility conducting the HSC SSP observations.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — Stage-III cosmic shear benchmark compared in the $\Omega_m$–$\sigma_8$ plane.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Stage-III cosmic shear survey (KiDS+VIKING-450) compared against HSC Y1 $S_8$.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference dataset compared for consistency in $S_8$ and $\Omega_m$.[^raw]
- [COSMOS](../entities/cosmos.md) — Reference 30-band photo-$z$ sample for $p^a(z)$ calibration.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Future shear calibration method noted for controlling redshift-dependent selection biases.[^raw]
- [CAMB](../entities/camb.md) — Theoretical power spectrum code.[^raw]
- [MultiNest](../entities/multinest.md) — Bayesian nested sampling code.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological observable measured via real-space TPCFs $\xi_\pm(\theta)$.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — Evaluation of HSC Y1 $S_8$ relative to Planck CMB, DES-Y1, and KiDS+VIKING-450.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic included in the fiducial likelihood model.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Tomographic binning (`Ephor AB`, `DEmP`, `FRANKEN-Z`) and COSMOS-reweighted $p^a(z)$ calibration.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Nonlinear matter power spectrum systematic tested for robustness.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF leakage and residual PSF model error parameterized with two nuisance parameters.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$CDM extension tested with cosmic shear TPCFs.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Complementary cosmological probe contextualized in the introduction.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Blind likelihood analysis marginalizing over cosmological and 7 systematic nuisance parameters.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Mock-based covariance estimation from 2268 full-sky ray-tracing realizations.[^raw]

## Limitations & Caveats

- **COSMOS 30-Band Photo-$z$ Outliers:** Reliance on COSMOS 30-band photo-$z$ reweighting for $p^a(z)$ may underestimate outlier uncertainties, as spectroscopic samples at HSC depth are unavailable; cross-correlation redshift calibration is deferred to future work.[^raw]
- **Limited $w$CDM Constraining Power:** HSC Y1 cosmic shear TPCFs alone cannot place a useful constraint on the dark energy equation of state $w$.[^raw]
- **Cosmology-Dependent Covariance:** The 2268-mock covariance matrix (and thus the reported $S/N = 18.7$) is evaluated at a fixed WMAP9 cosmology.[^raw]
- **Erratum Revision (arXiv v3):** Numerical software bugs discovered after initial PASJ publication were corrected and all affected computations were rerun with unchanged methodology in the v3 revision.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Hamana, Takashi (2020). "Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data." 2020PASJ...72...16H.
