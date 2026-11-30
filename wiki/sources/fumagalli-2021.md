---
type: Source
title: "Euclid : Effects of sample covariance on the number counts of galaxy clusters"
description: "Validates the Hu & Kravtsov (2003) analytical sample covariance model against 1000 PINOCCHIO Euclid-like light-cones and shows that a Gaussian likelihood with cosmology-dependent full covariance is required for unbiased cluster-count cosmological inference."
tags: ["cluster-cosmology", "covariance-estimation", "euclid"]
aliases: ["2021A&A...652A..21F", "2102.08914"]
bibcode: "2021A&A...652A..21F"
arxiv: "2102.08914"
doi: "10.48550/arXiv.2102.08914"
year: 2021
first_author: "Fumagalli, A."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...652A..21F"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...652A..21F"
    title: "Euclid : Effects of sample covariance on the number counts of galaxy clusters"
    author: "human:fumagalli"
    last_modified: "2021-01-01T00:00:00Z"
---

# Fumagalli (2021): Euclid : Effects of sample covariance on the number counts of galaxy clusters

## Summary
This paper quantifies the relative contributions of shot-noise and sample variance to the statistical error budget of galaxy cluster number counts for a photometric survey matching [Euclid](../entities/euclid.md) ($\sim 15\,000\ {\rm deg}^2$ up to $z = 2$, expected to yield $\sim 10^5$ clusters).[^raw] Using 1000 Euclid-like past-light cones generated with the Lagrangian Perturbation Theory (LPT) approximate code **PINOCCHIO** (`entities/pinocchio`, candidate), the authors validate the analytical covariance model of Hu & Kravtsov (2003) against numerical simulations.[^raw]

The authors then evaluate different binning schemes and likelihood formulations—including Poissonian, Gaussian with shot-noise only, and Gaussian with full sample covariance—for constraining $\Omega_{\rm m}$ and $\log_{10} A_{\rm s}$ (and thus $\sigma_8$).[^raw] They demonstrate that at Euclid-level statistics, sample variance dominates over shot-noise in the low-mass, low-redshift regime and cannot be neglected without underestimating parameter uncertainties.[^raw] Furthermore, they show that a Gaussian likelihood with a cosmology-dependent full covariance matrix (including cross-redshift anti-correlations) is required to obtain unbiased cosmological constraints without under- or over-estimating error bars.[^raw]

## Key Claims & Measurements
- **Analytical vs. simulated covariance:** The Hu & Kravtsov (2003) analytical covariance matrix reproduces the variance measured from 1000 PINOCCHIO Euclid-like light-cones within $10\%$, with the residual discrepancy primarily attributed to imperfect matching between the Tinker et al. (2010) halo bias and the simulations.[^raw]
- **Impact on Figure of Merit (FoM):** Using the analytical covariance matrix instead of the simulation covariance matrix changes the FoM in the $\Omega_{\rm m}$–$\sigma_8$ plane by less than $1\%$, confirming that the analytical model is sufficiently accurate for Euclid-like cluster counts.[^raw]
- **Optimal binning scheme:** A redshift bin width of $\Delta z = 0.1$ maximizes extracted cosmological information for both Poissonian and Gaussian likelihoods; mass binning has a weaker impact, with $N_M = 300$ adopted for the Poissonian likelihood and $N_M = 5$ for the Gaussian likelihood.[^raw]
- **Block-diagonal vs. full covariance:** Neglecting off-diagonal cross-redshift correlations ($C_{ij\alpha\alpha}$ only) changes the FoM by $\sim 25\%$ (about one-third of the total sample covariance effect), corresponding to a potential $\sim 10\%$ underestimate of parameter error bars, which approaches the Euclid Consortium's $<10\%$ approximation bias threshold.[^raw]
- **Cosmology dependence of covariance:** Evaluating the covariance at fixed fiducial cosmology yields posteriors nearly identical to the cosmology-dependent case, whereas fixing the covariance at wrong cosmologies shifted by $\sim 2\sigma$ from [Planck](../entities/planck.md) 2018 ($\Omega_{\rm m} = 0.295, \log_{10} A_{\rm s} = -8.685, \sigma_8 = 0.776$ and $\Omega_{\rm m} = 0.320, \log_{10} A_{\rm s} = -8.625, \sigma_8 = 0.884$) visibly tightens or widens the contours, under- or over-estimating parameter errors.[^raw]
- **Relevance across surveys:** Neglecting sample covariance underestimates parameter errors for Euclid and [eROSITA](../entities/erosita.md), whereas it remains negligible for current-generation surveys such as Planck and [SPT-SZ](../entities/spt-sz.md).[^raw]

## Key Equations & Formalism
- **Halo mass function** (comoving number density of halos per logarithmic mass interval):
  $$\frac{\mathrm{d} n(M,z)}{\mathrm{d} \ln M} = \frac{\bar{\rho}_{\rm m}}{M}\, \nu f(\nu)\, \frac{\mathrm{d} \ln \nu}{\mathrm{d} \ln M}$$
  where $\bar{\rho}_{\rm m}$ is the mean matter density, $\nu = \delta_{\rm c}/\sigma(R,z)$ is the peak height, and $\nu f(\nu)$ is the multiplicity function.[^raw]
- **Linear matter variance** smoothed on Lagrangian scale $R$ enclosing $M = \frac{4\pi}{3}\bar{\rho}_{\rm m} R^3$:
  $$\sigma^2(R,z) = \frac{1}{2 \pi^2} \int \mathrm{d} k \;k^2\, P(k,z)\, W^2_R(k)$$
  where $P(k,z)$ is the linear matter power spectrum and $W_R(k)$ is the filtering window function.[^raw]
- **Critical linear overdensity** for spherical collapse:
  $$\delta_{\rm c}(z) = \frac{3}{20} (12\pi)^{2/3} [1+0.012299 \log_{10} \Omega_{\rm m}(z)]$$
  capturing the weak cosmology and redshift dependence of the collapse threshold.[^raw]
- **Despali et al. (2016) multiplicity function** (adopted as reference mass function with $A = 0.3298$, $a = 0.7663$, $p = 0.2579$):
  $$\nu f(\nu) = 2 A\, \left ( 1 + \frac{1}{\nu'^p} \right )\, \left (\frac{\nu'}{2\pi} \right )^{1/2} {\rm e}^{-\nu'/2}$$
  where $\nu' = a\nu^2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Halo / cluster mass | $\mathrm{M_\odot}$ |
| $z$ | Redshift | dimensionless |
| $\mathrm{d}n(M,z)/\mathrm{d}\ln M$ | Halo mass function | $\mathrm{Mpc}^{-3}$ (comoving) |
| $\bar{\rho}_{\rm m}$ | Mean comoving matter density | $\mathrm{M_\odot\, Mpc^{-3}}$ |
| $\nu$ | Peak height ($\delta_{\rm c}/\sigma$) | dimensionless |
| $\delta_{\rm c}(z)$ | Critical linear overdensity for spherical collapse | dimensionless |
| $\sigma(R,z)$ | RMS linear density fluctuation on scale $R$ | dimensionless |
| $P(k,z)$ | Linear matter power spectrum | $\mathrm{Mpc}^3$ |
| $W_R(k)$ | Spatial filtering window function | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation on $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $\log_{10} A_{\rm s}$ | Log primordial scalar amplitude | dimensionless |
| $\Delta z$ | Redshift bin width | dimensionless |
| $N_M$ | Number of mass bins | dimensionless |
| $C_{ij\alpha\alpha}$ | Block-diagonal covariance matrix (same redshift bin) | counts$^2$ |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Target survey configuration ($\sim 15\,000\ {\rm deg}^2$, $z \le 2$, $\sim 10^5$ clusters) for forecasting cluster number count covariance.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — LPT-based approximate halo catalog generator used to produce 1000 Euclid-like past-light cones.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Primary photometric cluster survey modeled in this forecast.[^raw]
- [Planck](../entities/planck.md) — Reference cosmology (Planck 2018) and comparative survey in Appendix B.[^raw]
- [eROSITA](../entities/erosita.md) — Future X-ray survey shown to also require sample covariance in cluster counts.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Current SZ cluster survey (referred to as SPT) where sample covariance is subdominant.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — Approximate simulation code used for the 1000 mock light-cones.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_{\rm m}$ and $\sigma_8$ / $\log_{10} A_{\rm s}$ from cluster number counts.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Validation of the Hu & Kravtsov (2003) analytical sample covariance + shot-noise matrix and Figure of Merit comparisons.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical abundance model using the Despali et al. (2016) parametrization.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC likelihood comparison across Poissonian and Gaussian models with fixed vs. cosmology-dependent covariance.[^raw]

## Limitations & Caveats
- The analysis neglects observational systematics such as mass-observable scaling relation uncertainties, intrinsic scatter, redshift measurement errors, and selection function modeling, focusing strictly on statistical error modeling (shot-noise and sample variance).[^raw]
- The halo mass function is held fixed to Despali et al. (2016), assuming perfect calibration; departures from universality ($5$–$8\%$) and baryonic effects are not varied in the likelihood.[^raw]
- The likelihood comparison varies only two cosmological parameters ($\Omega_{\rm m}$ and $\log_{10} A_{\rm s}$), leaving other cosmological parameters fixed.[^raw]
- The Hu & Kravtsov (2003) analytical covariance deviates by up to $\sim 10\%$ from the PINOCCHIO simulation covariance, largely due to differences between the Tinker et al. (2010) halo bias and the simulations.[^raw]

## Key Figures
- `post_cosmo_new.png` — 68% and 95% confidence level contours comparing Gaussian likelihoods with cosmology-dependent covariance, fixed input-cosmology covariance, and two offset-cosmology covariances.[^raw]
- `fom_cosmo_new.png` — Figure of Merit comparison corresponding to the cosmology-dependent vs. fixed-cosmology covariance models in `post_cosmo_new.png`.[^raw]
- `cov_simth.png` — Comparison between simulation-measured and analytical covariance matrices.[^raw]
- `cov_sb_R200.png` — Sample variance and shot-noise covariance comparison.[^raw]
- `matrix_diag1.png` — Diagonal/block-diagonal structure of the covariance matrix.[^raw]
- `post_diag_new.png` — Posterior contours comparing full covariance vs. block-diagonal covariance.[^raw]
- `post_logl_new.png` — Posterior contours comparing Poissonian, Gaussian shot-noise, and Gaussian full-covariance likelihoods.[^raw]
- `fom_logl_new.png` — Figure of Merit comparison across likelihood models.[^raw]
- `fom_poiss_binning2.png` — Figure of Merit across mass/redshift binning schemes for the Poissonian likelihood.[^raw]
- `fom_gauss_binning2.png` — Figure of Merit across mass/redshift binning schemes for the Gaussian likelihood.[^raw]
- `post_eros_new.png` — Posterior comparison for an eROSITA-like survey.[^raw]
- `post_spt_planck_new.png` — Posterior comparison for SPT-like and Planck-like surveys.[^raw]
- `btinker.png` — Tinker et al. (2010) halo bias comparison.[^raw]
- `massfunction.png` — Halo mass function comparison.[^raw]
- `selections.png` — Survey selection functions.[^raw]

[^raw]: Fumagalli, A. (2021). "Euclid : Effects of sample covariance on the number counts of galaxy clusters." 2021A&A...652A..21F.
