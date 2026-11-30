---
type: Source
title: "Cross-calibration of cluster mass observables"
description: "Develops a Fisher matrix formalism for joint dark energy and mass-observable constraints by exploiting the covariance of overlapping optical and SZ cluster surveys."
tags: ["cluster-cosmology", "multiwavelength-calibration", "fisher-forecast"]
aliases: ["2009PhRvD..79f3009C", "0812.0583"]
bibcode: "2009PhRvD..79f3009C"
arxiv: "0812.0583"
doi: "10.1103/PhysRevD.79.063009"
year: 2009
first_author: "Cunha, Carlos"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009PhRvD..79f3009C"
sources:
  - id: "raw"
    resource: "../../raw/2009PhRvD..79f3009C"
    title: "Cross-calibration of cluster mass observables"
    author: "human:cunha"
    last_modified: "2009-01-01T00:00:00Z"
---

# Cunha (2009): Cross-calibration of cluster mass observables

## Summary
This paper develops a Fisher matrix formalism to forecast joint constraints on dark energy parameters ($\Omega_{\rm DE}$, $w$) and cluster mass-observable nuisance parameters by combining cluster number counts and clustering sample variance from multiple cluster-finding techniques over the same sky footprint.[^raw] Unlike earlier cross-calibration studies that treated surveys as independent and summed their Fisher matrices, this work explicitly models the joint bivariate lognormal scatter and shared sample covariance of overlapping surveys.[^raw]

Applying the formalism to a 4000 sq. degree overlap between a DES-like optical survey and an SPT-like Sunyaev-Zel'dovich (SZ) survey under WMAP1 ($\sigma_8 = 0.91$) and WMAP3 ($\sigma_8 = 0.76$) fiducial cosmologies, the author shows that full cross-calibration improves constraints on $\Omega_{\rm DE}$ and $w$ by a factor of $\sim 2$ compared to adding independent self-calibrated Fisher matrices.[^raw] Moreover, the method constrains the correlation coefficient $\rho$ between mass-observables directly from the data without requiring external priors, and reduces sensitivity to survey mass thresholds and maximum redshift.[^raw]

## Key Claims & Measurements
- **Dark energy constraint improvement:** Full cross-calibration of overlapping optical (DES-like) and SZ (SPT-like) cluster surveys over $4000\ {\rm deg}^2$ yields $\sim 2$ times smaller uncertainties on $\Omega_{\rm DE}$ and $w$ than simply summing the Fisher matrices of the individually self-calibrated surveys.[^raw]
- **Self-constraint on observable correlation $\rho$:** In the full cross-calibration, dark energy constraints are largely insensitive to whether the correlation coefficient $\rho$ between observables is fixed or marginalized over, because clusters detected by only one survey help break the degeneracy between $\rho$ and mass-observable bias.[^raw]
- **Partial vs. full cross-calibration:** When restricting the analysis to clusters detected by both methods (partial cross-calibration), constraints on $\Omega_{\rm DE}$, $w$, and especially the optical mass bias $\ln M_{\rm bias, opt}$ depend much more strongly on $\rho$ and its uncertainty $\sigma(\rho)$.[^raw]
- **Sensitivity to nuisance priors on $\Omega_{\rm DE}$:** Constraints on $\Omega_{\rm DE}$ are most sensitive to mass-bias priors; a prior of $(0.1)^2$ on $\ln M_{\rm bias, opt}$ improves $\sigma(\Omega_{\rm DE})$ by a factor of $\sim 3$, while $(0.1)^2$ priors on all nuisance parameters yield roughly an order-of-magnitude improvement.[^raw]
- **Sensitivity to nuisance priors on $w$:** Constraints on $w$ are relatively insensitive to optical mass-bias priors (at most $12\%$ improvement) and to constant scatter terms, but depend most on redshift-dependent scatter parameters; a $(0.1)^2$ prior on $\sigma_{\rm opt}^2(M, z)$ and $\sigma_{\rm SZ}^2(z)$ improves $\sigma(w)$ by a factor of $\sim 1.3$, and $(0.01)^2$ priors on all nuisance parameters yield $\sigma(w) = 0.022$.[^raw]
- **Robustness to survey cuts:** Full cross-calibration constraints are significantly less sensitive to variations in the mass threshold $M_{\rm th}$ and maximum redshift $z_{\rm max}$ than single-observable self-calibration.[^raw]

## Key Equations & Formalism
- **Bivariate mass-observable distribution:** For two observables $M_{{\rm obs}, a}$ and $M_{{\rm obs}, b}$ given true halo mass $M$, the joint probability is modeled as a bivariate Gaussian in log-mass space:
  $$p(M_{{\rm obs}, 1}, M_{{\rm obs}, 2} \mid M) = \frac{1}{2\pi \det({\bf C})^{1/2}} \exp\left[-\frac{{\bf x}^{\rm T} {\bf C}^{-1} {\bf x}}{2}\right]$$
  where ${\bf x} = (x_a, x_b)$ with $x_o = \ln M_{{\rm obs}, o} - \ln M - \ln M_{{\rm bias}, o}$, and ${\bf C}$ is the $2 \times 2$ covariance matrix with variances $\sigma_a^2$, $\sigma_b^2$ and correlation coefficient $\rho \in [-1, 1]$.[^raw]
- **Cross-calibrated mean number density:** The comoving number density of clusters in observable bins $[M_{a,\alpha}, M_{a,\alpha+1}]$ and $[M_{b,\beta}, M_{b,\beta+1}]$ is:
  $$\bar n_{\alpha, \beta}(z) = \frac{\sqrt{\pi}}{8} \int \frac{dM}{M} \frac{d\bar n}{d\ln M} \int_{M_{a,\alpha}}^{M_{a,\alpha+1}} \frac{dM_a}{M_a} e^{-x_a^2} \left[{\rm erfc}\left(\frac{\rho x_a - x_b(M_{b,\beta})}{\sqrt{1-\rho^2}}\right) - {\rm erfc}\left(\frac{\rho x_a - x_b(M_{b,\beta+1})}{\sqrt{1-\rho^2}}\right)\right]$$
  where $d\bar n / d\ln M$ is the [Halo Mass Function](../concepts/halo-mass-function.md) of Jenkins et al. (2001).[^raw]
- **Cluster counts sample covariance:** Including photometric redshift window functions $W_i({\bf k})$ and linear halo bias $b_{\alpha, i}$, the sample covariance between bins $(\alpha, i)$ and $(\beta, j)$ is:
  $$S^{\alpha\beta}_{ij} = b_{\alpha, i} \bar m_{\alpha, i} b_{\beta, j} \bar m_{\beta, j} \int \frac{d^3 k}{(2\pi)^3} W_i^*({\bf k}) W_j({\bf k}) \sqrt{P_i(k) P_j(k)}$$
  where $\bar m_{\alpha, i}$ is the mean count in photo-$z$ bin $i$ and $P_i(k)$ is the linear matter power spectrum at the bin centroid.[^raw]
- **Fisher information matrix:** Combining mean counts $\bar{\bf m}$ and total covariance ${\bf C} = {\bf S} + {\rm diag}(\bar{\bf m})$ (sample variance plus Poisson noise):
  $$F_{\alpha\beta} = \bar{\bf m}^t_{,\alpha} {\bf C}^{-1} \bar{\bf m}_{,\beta} + \frac{1}{2} {\rm Tr}\left[{\bf C}^{-1} {\bf S}_{,\alpha} {\bf C}^{-1} {\bf S}_{,\beta}\right]$$
  where commas denote derivatives with respect to cosmological and nuisance parameters.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | True halo mass | $h^{-1}\,M_\odot$ |
| $M_{\rm obs}$ | Cluster mass-observable proxy | $h^{-1}\,M_\odot$ |
| $M_{\rm bias}$ | Multiplicative bias in the mass-observable relation | dimensionless |
| $\sigma_{\ln M}$ | Lognormal scatter in $\ln M_{\rm obs}$ at fixed $M$ | dimensionless |
| $\rho$ | Correlation coefficient between two mass-observables | dimensionless, $\rho \in [-1, 1]$ |
| $d\bar n / d\ln M$ | Differential comoving halo mass function | $h^3\,{\rm Mpc}^{-3}$ |
| $\bar m_{\alpha, i}$ | Mean cluster counts in observable bin $\alpha$ and photo-$z$ bin $i$ | dimensionless |
| $b_{\alpha, i}(z)$ | Average linear cluster bias in bin $(\alpha, i)$ | dimensionless |
| $S^{\alpha\beta}_{ij}$ | Sample covariance of cluster counts between bins | dimensionless |
| $z_{\rm phot}$ | Photometric cluster redshift | dimensionless |
| $\sigma_z^0$ | Fiducial photometric redshift scatter ($\sigma_z^0 = 0.02$) | dimensionless |
| $\Omega_{\rm DE}, w$ | Dark energy density parameter and equation of state | dimensionless |

## Data, Mocks & Tools Used
- [CMBfast](../entities/cmbfast.md) — Version 4.5.1 used to compute linear matter transfer functions for WMAP1 and WMAP3 cosmologies.[^raw]
- [DES](../entities/des.md) — Modeled as a $4000\ {\rm deg}^2$ optical cluster survey with fiducial photo-$z$ scatter $\sigma_z^0 = 0.02$.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Modeled as an overlapping $4000\ {\rm deg}^2$ Sunyaev-Zel'dovich cluster survey.[^raw]
- [WMAP](../entities/wmap.md) — First-year (WMAP1, $\sigma_8 = 0.91$) and third-year (WMAP3, $\sigma_8 = 0.76$) parameter sets used as fiducial cosmologies with $1\%$ priors on non-dark-energy parameters.[^raw]

## Entities Mentioned
- [DES](../entities/des.md) — Optical cluster survey benchmark and source of fiducial photo-$z$ scatter ($\sigma_z^0 = 0.02$).[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a planned large optical cluster survey.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Sunyaev-Zel'dovich cluster survey benchmark.[^raw]
- [ACT](../entities/act.md) — Cited as a planned SZ cluster survey.[^raw]
- [eROSITA](../entities/erosita.md) — Cited as a planned X-ray cluster survey.[^raw]
- [WMAP](../entities/wmap.md) — Source of fiducial cosmological parameter sets (WMAP1 and WMAP3).[^raw]
- [CMBfast](../entities/cmbfast.md) — Boltzmann code (v4.5.1) used for transfer functions.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint constraints on $\Omega_{\rm DE}$ and $w$ from cluster number counts and clustering sample variance.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Exploiting overlapping optical and SZ surveys on the same sky patch to cross-calibrate mass-observable relations.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Jenkins et al. (2001) fitting function used to predict cluster abundances.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Parametrized as a bivariate lognormal distribution $p(M_{\rm obs, 1}, M_{\rm obs, 2} \mid M)$ with bias, scatter, and correlation $\rho$.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fisher matrix formalism combining Poisson noise and counts-in-cells clustering sample variance.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Gaussian photo-$z$ error model $p(z_{\rm phot} \mid z)$ distorting the comoving volume element and radial window function.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Forecasted constraints on $\Omega_{\rm DE}$ and [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) ($w$).[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Discussed as a caveat via concentration-dependent halo selection and [Assembly Bias](../concepts/assembly-bias.md) (Wu et al. 2008).[^raw]

## Limitations & Caveats
- **Perfect selection assumption:** The survey selection function $\phi({\bf M}_{\rm obs}, z_{\rm phot})$ is approximated as unity above the mass threshold, ignoring selection biases such as concentration-dependent selection coupled with halo assembly bias.[^raw]
- **Independent photo-$z$ and mass errors:** Redshift uncertainties are assumed independent of mass-observable errors ($p({\bf M}_{\rm obs}, z_{\rm phot} \mid M, z) = p({\bf M}_{\rm obs} \mid M) p(z_{\rm phot} \mid z)$), which breaks down for optical clusters where richness and photo-$z$ estimates are coupled.[^raw]
- **Truncated sample covariance:** Sample covariance $S_{ij}^{\alpha\beta}$ is computed only for adjacent redshift bins ($|i - j| \le 1$) and excludes angular sample covariance across sub-patches.[^raw]
- **Parametrization sensitivity:** Forecasted constraints depend on the assumed polynomial/lognormal parametrization of mass-observable bias and scatter, which requires validation against hydrodynamical and $N$-body simulations.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Cunha, Carlos (2009). "Cross-calibration of cluster mass observables." 2009PhRvD..79f3009C.
