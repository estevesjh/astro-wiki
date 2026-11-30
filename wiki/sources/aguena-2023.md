---
type: Source
title: "Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing"
description: "Introduces a modular C++ CosmoSIS software package using CUBA multidimensional integration to forward-model galaxy cluster counts, average masses, and weak-lensing profiles, validated on DES Year 1 data."
tags: ["cluster-cosmology", "software", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2023arXiv230906593A", "2309.06593"]
bibcode: "2023arXiv230906593A"
arxiv: "2309.06593"
doi: "10.48550/arXiv.2309.06593"
year: 2023
first_author: "Aguena, M."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023arXiv230906593A"
sources:
  - id: "raw"
    resource: "../../raw/2023arXiv230906593A"
    title: "Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing"
    author: "human:aguena"
    last_modified: "2023-01-01T00:00:00Z"
---

# Aguena (2023): Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing

## Summary

Wide-field optical imaging surveys such as the [Dark Energy Survey (DES)](../entities/des.md) and the upcoming [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) require fast, accurate forward-modeling pipelines to infer cosmological parameters from galaxy cluster number counts and weak-lensing measurements.[^raw] Because Markov Chain Monte Carlo (MCMC) likelihood sampling evaluates theoretical predictions $\sim 10^6$ times over high-dimensional parameter spaces—incorporating the halo mass function, observable-mass scaling relations, redshift uncertainties, miscentering, and projection effects—numerical integration up to eight dimensions becomes a major computational bottleneck.[^raw]

To address this challenge, Aguena et al. (2023) develop a modular C++ software package integrated into the [CosmoSIS](../entities/cosmosis.md) framework that uses the **CUBA** (`entities/cuba`, candidate) multidimensional integration library.[^raw] Each physical component (such as the halo mass function or richness-mass relation) is implemented as a callable C++ class so alternative models can be swapped without modifying the integration infrastructure, and the package includes an automated testing and validation suite.[^raw]

The authors validate the package on mock observations (recovering all 12 input parameters within $1\sigma$) and perform an independent reanalysis of the [DES Year 1](../entities/des-y1.md) cluster abundance and weak-lensing mass data vector over 14 cosmological and richness-mass parameters.[^raw] Their C++ pipeline reproduces the fiducial Fortran-based [DES Year 1](../entities/des-y1.md) constraints on $\Omega_{\mathrm{m}}$ and $\sigma_8$ within $0.5\sigma$ while computing predictions for all 12 richness-redshift bins in less than $0.1\text{ s}$ per likelihood evaluation on a single laptop CPU core, and they demonstrate forward modeling of stacked weak-lensing excess surface mass density profiles $\Delta\Sigma(R)$.[^raw]

## Key Claims & Measurements

- **Mock parameter recovery:** On synthetic mock observations, the pipeline recovers all 12 input cosmological and richness-mass relation parameters within the $1\sigma$ level.[^raw]
- **DES Y1 reanalysis consistency:** Sampling 14 cosmological and richness-mass parameters on the [DES Year 1](../entities/des-y1.md) data vector (excluding projection effects in the richness-mass relation) yields $\Omega_{\mathrm{m}} = 0.210 \pm 0.046$ and $\sigma_8 = 0.813 \pm 0.057$ (noted as $S_8$ in the figure caption), consistent within $0.5\sigma$ of the fiducial [PolyChord](../entities/polychord.md) reanalysis ($\Omega_{\mathrm{m}} = 0.191 \pm 0.043$, $\sigma_8 = 0.834 \pm 0.059$); alternative prior choices reduce the difference to within $0.3\sigma$.[^raw]
- **Computational speed:** On a single 2 GHz Intel Core i5 processor (MacBook Pro), evaluating cluster counts and average masses across all 12 [DES Year 1](../entities/des-y1.md) richness-redshift bins takes $< 0.1\text{ s}$ per parameter set without projection effects and $\sim 1.9\text{ s}$ with the projection-effect model, faster than the [CAMB](../entities/camb.md) module in [CosmoSIS](../entities/cosmosis.md) ($\sim 4\text{ s}$).[^raw]
- **High-dimensional integration:** Forward modeling cluster counts and miscentered weak-lensing radial profiles requires numerical integrals of up to eight dimensions, handled via the **CUBA** (`entities/cuba`, candidate) library rather than 1D/2D Python or GSL routines.[^raw]

## Key Equations & Formalism

- **Cluster number counts and average mass in a richness-redshift bin:**
  $$\left<N(\lambda_{\mathrm{bin}}, z_{\mathrm{bin}})\right> = \int_{z_{\mathrm{bin}}} dz_{\mathrm{obs}} \int_{\lambda_{\mathrm{bin}}} d\lambda_{\mathrm{obs}} \int_0^\infty dM \int_0^\infty dz_{\mathrm{true}} \; P(z_{\mathrm{obs}} | z_{\mathrm{true}}, \lambda_{\mathrm{bin}}) P(\lambda_{\mathrm{obs}} | M, z_{\mathrm{true}}) \, n(M, z_{\mathrm{true}}) \, \Omega(z_{\mathrm{true}}) \frac{dV}{d\Omega\,dz_{\mathrm{true}}}(z_{\mathrm{true}})$$
  $$\left<M(\lambda_{\mathrm{bin}}, z_{\mathrm{bin}})\right> = \frac{\left<NM(\lambda_{\mathrm{bin}}, z_{\mathrm{bin}})\right>}{\left<N(\lambda_{\mathrm{bin}}, z_{\mathrm{bin}})\right>}$$
  where $n(M, z_{\mathrm{true}})$ is the halo mass function, $\Omega(z_{\mathrm{true}})$ is the survey solid angle, $dV/(d\Omega\,dz_{\mathrm{true}})$ is the cosmological volume element, $P(z_{\mathrm{obs}} | z_{\mathrm{true}}, \lambda_{\mathrm{bin}})$ models redshift uncertainty, and $P(\lambda_{\mathrm{obs}} | M, z_{\mathrm{true}})$ is the richness-mass relation.[^raw]
- **Miscentering offset distribution and richness coupling:**
  $$P(R_{\mathrm{mis}}) = f_{\mathrm{cen}}\,\delta(R_{\mathrm{mis}}) + (1 - f_{\mathrm{cen}})\,P_{\mathrm{mis}}(R_{\mathrm{mis}})$$
  $$P(\lambda_{\mathrm{obs}} | M, z_{\mathrm{true}}, R_{\mathrm{mis}}) = \int_0^\infty d\lambda_{\mathrm{cen}} \, P(\lambda_{\mathrm{obs}} | \lambda_{\mathrm{cen}}, R_{\mathrm{mis}}) P(\lambda_{\mathrm{cen}} | M, z_{\mathrm{true}})$$
  where $f_{\mathrm{cen}}$ is the fraction of well-centered clusters, $R_{\mathrm{mis}}$ is the centering offset, $P_{\mathrm{mis}}(R_{\mathrm{mis}})$ is the miscentered radial distribution, and $\lambda_{\mathrm{cen}}$ is the latent richness a cluster would have without miscentering.[^raw]
- **Miscentered projected surface mass density profile:**
  $$\left<\Sigma(r | \lambda_{\mathrm{bin}}, z_{\mathrm{bin}}, c)\right> = \frac{f_{\mathrm{cen}}}{\left<N(\lambda_{\mathrm{bin}}, z_{\mathrm{bin}})\right>} \left<N\Sigma_{\mathrm{cen}}(r, \lambda_{\mathrm{bin}}, z_{\mathrm{bin}}, c)\right> + \frac{1 - f_{\mathrm{cen}}}{\left<N(\lambda_{\mathrm{bin}}, z_{\mathrm{bin}})\right>} \left<N\Sigma_{\mathrm{mis}}(r, \lambda_{\mathrm{bin}}, z_{\mathrm{bin}}, c)\right>$$
  where $\left<N\Sigma_{\mathrm{mis}}\right>$ azimuthally averages $\Sigma_{\mathrm{cen}}(\sqrt{r^2 + R_{\mathrm{mis}}^2 - 2r R_{\mathrm{mis}}\cos\alpha} \,|\, M, z_{\mathrm{true}}, c)$ over $\alpha \in [0, 2\pi)$, $R_{\mathrm{mis}}$, and $\lambda_{\mathrm{cen}}$ (an 8-dimensional integral).[^raw]
- **Excess surface mass density:**
  $$\left<\Delta\Sigma(R | \lambda_{\mathrm{bin}}, z_{\mathrm{bin}}, c)\right> = \frac{2}{R^2} \int_0^R r \left<\Sigma(r | \lambda_{\mathrm{bin}}, z_{\mathrm{bin}}, c)\right> dr - \left<\Sigma(R | \lambda_{\mathrm{bin}}, z_{\mathrm{bin}}, c)\right>$$
  converting the binned projected surface mass density $\left<\Sigma\right>$ into the weak-lensing observable $\Delta\Sigma(R)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\mathrm{obs}}$ | Observed optical cluster richness | dimensionless |
| $\lambda_{\mathrm{cen}}$ | Latent cluster richness without miscentering | dimensionless |
| $M$ | Dark matter halo mass | $M_\odot$ or $h^{-1}M_\odot$ |
| $z_{\mathrm{obs}}, z_{\mathrm{true}}$ | Observed and true cluster redshift | dimensionless |
| $n(M, z_{\mathrm{true}})$ | Halo mass function | comoving $\mathrm{Mpc}^{-3} M^{-1}$ |
| $\Omega(z_{\mathrm{true}})$ | Survey solid angle area | $\mathrm{sr}$ |
| $c$ | Halo concentration parameter | dimensionless |
| $R_{\mathrm{mis}}$ | Cluster miscentering offset distance | projected radial units |
| $f_{\mathrm{cen}}$ | Fraction of well-centered clusters | dimensionless |
| $\Sigma_{\mathrm{cen}}, \Sigma_{\mathrm{mis}}$ | Centered and miscentered projected surface mass density | $M_\odot\,\mathrm{Mpc}^{-2}$ (comoving/physical) |
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $\gamma_t$ | Reduced tangential shear | dimensionless |
| $\Omega_{\mathrm{m}}, \sigma_8$ | Matter density parameter and linear matter fluctuation amplitude | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 1](../entities/des-y1.md) — Public cluster number counts and weak-lensing mass data vector (12 richness-redshift bins) used for independent cosmological validation.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Modular cosmological parameter estimation framework hosting the C++ cluster modules and MCMC samplers.[^raw]
- **CUBA** (`entities/cuba`, candidate) — Multidimensional numerical integration library used to evaluate up to 8-dimensional cluster count and lensing integrals.[^raw]
- [CAMB](../entities/camb.md) — Cosmological Boltzmann module called within [CosmoSIS](../entities/cosmosis.md) to compute the matter power spectrum for the halo mass function.[^raw]
- [PolyChord](../entities/polychord.md) — Nested sampler used in the fiducial [DES Year 1](../entities/des-y1.md) reanalysis comparison.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical survey motivating the cluster cosmology software infrastructure.
- [DES Year 1](../entities/des-y1.md) — Primary dataset used to benchmark and validate the pipeline's cosmological constraints and $\Delta\Sigma$ predictions.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Earlier optical survey using richness-selected cluster counts and average masses.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming survey expected to significantly tighten dark energy constraints from cluster cosmology.
- [CAMB](../entities/camb.md) — Matter power spectrum module benchmarked alongside the new cluster module.
- [CosmoSIS](../entities/cosmosis.md) — Host cosmological inference pipeline framework.
- **CUBA** (`entities/cuba`, candidate) — Multidimensional integration library.
- [PolyChord](../entities/polychord.md) — Sampler used in the reference DES Y1 comparison run.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Forward-modeling framework for cluster number counts, average masses, and weak-lensing profiles in Bayesian MCMC inference.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical mass proxy $\lambda$ used to bin and select clusters, including miscentering-induced richness shifts ($\lambda_{\mathrm{cen}} \to \lambda_{\mathrm{obs}}$).
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Probabilistic observable-mass relation $P(\lambda_{\mathrm{obs}} | M, z_{\mathrm{true}})$ marginalized over latent parameters.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical abundance $n(M, z_{\mathrm{true}})$ modeled following Tinker et al. (2008).
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Direct forward modeling of $\left<\Sigma(r)\right>$ and $\left<\Delta\Sigma(R)\right>$ bypassing intermediate mass estimates.
- [Miscentering](../concepts/miscentering.md) — Two-component centering offset distribution $P(R_{\mathrm{mis}})$ with centered fraction $f_{\mathrm{cen}}$ affecting both lensing profiles and richness.
- [Projection Effects](../concepts/projection-effects.md) — Correlated and uncorrelated structure along the line of sight, modeled via an extra latent richness layer (excluded in the primary DES Y1 comparison run, benchmarked at $\sim 1.9\text{ s}$).
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Noted as a required ingredient for full joint counts-and-shear cosmological inference in future work.

## Limitations & Caveats

- **No full counts-plus-shear MCMC fit yet:** While the pipeline computes $\Delta\Sigma(R)$ predictions from Equations (5)–(8), full cosmological parameter inference directly from cluster counts and radial weak-lensing shear profiles—including selection effects, simulation validation, and blinding—is deferred to a future study.[^raw]
- **Projection effects omitted in primary DES Y1 comparison:** The closest reproduction of the fiducial [DES Year 1](../entities/des-y1.md) analysis excludes the projection-effect model in the richness-mass relation.[^raw]
- **Parameter-dependent integration convergence:** Integration runtime varies across parameter space and can slow down when MCMC steps explore parameters far from the high-likelihood region.[^raw]
- **CPU-only implementation in this paper:** GPU acceleration for high-dimensional integration is noted as ongoing/future work.[^raw]

## Key Figures

- `y3pipeline_flowchart_sampling.pdf` — Flowchart of the CosmoSIS pipeline using Markov Chain Monte Carlo sampling to derive posterior cosmological constraints.[^raw]
- `desy1poly_cosmology_v2_smooth.png` — Posterior contours in the $\Omega_{\mathrm{m}}$–$\sigma_8$ plane comparing the PolyChord DES Y1 reanalysis against the C++ CosmoSIS pipeline.[^raw]
- `Figure_DESY1Comp.png` — Comparison figure for the DES Y1 validation analysis.[^raw]
- `fake_data_cosmo_smoothed.png` — Posterior constraints from the synthetic mock-data validation test.[^raw]
- `validation_screenshot_v2.png` — Software testing and validation output for the cluster cosmology package.[^raw]
- `y3pipeline_flowchart_cosmosis.pdf` — Structural flowchart of the CosmoSIS module layout.[^raw]

[^raw]: Aguena, M. (2023). "Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing." 2023arXiv230906593A.
