---
type: Source
title: "Effects of completeness and purity on cluster dark energy constraints"
description: "Fisher-matrix forecast quantifying how cluster finder completeness, purity, and observable-mass self-calibration affect dark energy constraints in DES-like and future surveys."
tags: ["cluster-cosmology", "selection-function", "dark-energy"]
aliases: ["2018PhRvD..98l3529A", "1611.05468"]
bibcode: "2018PhRvD..98l3529A"
arxiv: "1611.05468"
doi: "10.1103/PhysRevD.98.123529"
year: 2018
first_author: "Aguena, Michel"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:15:02Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PhRvD..98l3529A"
sources:
  - id: "raw"
    resource: "../../raw/2018PhRvD..98l3529A"
    title: "Effects of completeness and purity on cluster dark energy constraints"
    author: "human:aguena"
    last_modified: "2018-01-01T00:00:00Z"
---

# Aguena (2018): Effects of completeness and purity on cluster dark energy constraints

## Summary

This paper investigates how imperfect cluster selection—quantified by sample completeness $c(M, z)$ and purity $p(M_{\rm obs}, z_{\rm phot})$—impacts cosmological constraints on dark energy parameters $(\Omega_{\rm DE}, w)$ derived from galaxy cluster abundance and clustering.[^raw] Using a Fisher matrix formalism and a fiducial survey modeled on the [Dark Energy Survey (DES)](../entities/des.md) ($5000\text{ deg}^2$, $z_{\max} \sim 1.0$, observed-mass threshold $M_{\rm th} \sim 10^{13.8}\,M_{\odot}/h$), the authors decouple the intrinsic observable-mass relation $P(M_{\rm obs}|M)$ from completeness and purity, combining them into an effective selection function $f(M_{\rm obs}, z | M) = P(M_{\rm obs}|M)\,c(M, z)/p(M_{\rm obs}, z)$.[^raw]

Two limiting parametrizations of the selection function are explored, in which completeness and purity both reach $50\%$ at $M \sim 10^{13.5}\,M_{\odot}/h$ while the ratio $c/p$ approaches either zero (case 1) or infinity (case 2) as $M \to 0$.[^raw] The authors show that self-calibration of selection and observable-mass nuisance parameters is feasible in current and upcoming surveys, and that once observable-mass parameters are already free, allowing completeness and purity parameters to vary freely causes only modest additional degradation in $(\Omega_{\rm DE}, w)$ constraints.[^raw] However, future surveys with larger sky areas and higher redshift reach ($z_{\max} > 1.2$) experience stronger relative degradations when selection parameters are unknown, making simulation-based and multiwavelength calibrations increasingly important.[^raw]

## Key Claims & Measurements

- **Fiducial survey setup:** Modeled after [DES](../entities/des.md) with survey area $\Delta\Omega = 5000\text{ deg}^2$, maximum redshift $z_{\max} \sim 1.0$, and threshold observed mass $M_{\rm th} \sim 10^{13.8}\,M_{\odot}/h$, where completeness and purity are $\sim 60\%$–$80\%$ (falling to $50\%$ around $M \sim 10^{13.5}\,M_{\odot}/h$).[^raw]
- **Minimum mass threshold to ignore selection:** Neglecting completeness and purity induces a bias on dark energy parameters that becomes comparable to the statistical uncertainties at an observed-mass threshold of $M_{\rm th} \sim 10^{14.2}\,M_{\odot}/h$.[^raw]
- **Case (1) baseline vs. free completeness/purity:** With fixed observable-mass and selection parameters, baseline constraints are $\sigma(\Omega_{\rm DE}, w) = (0.006, 0.033)$; freeing only completeness and purity parameters degrades these to $(0.009, 0.042)$.[^raw]
- **Case (1) self-calibration with free observable-mass parameters:** When observable-mass parameters vary freely with fixed completeness and purity, constraints are $\sigma(\Omega_{\rm DE}, w) = (0.009, 0.044)$, degrading only slightly to $(0.010, 0.046)$ when completeness and purity parameters also vary freely.[^raw]
- **Impact of external priors:** Stringent joint priors on all nuisance parameters (observable-mass and completeness/purity) are required to significantly improve over self-calibrated constraints, restoring case (1) constraints to $\sigma(\Omega_{\rm DE}, w) = (0.006, 0.041)$.[^raw]
- **Survey area scaling:** Because the Fisher matrix scales linearly with total area (using $10\text{ deg}^2$ cells for sample covariance), doubling the area to $10{,}000\text{ deg}^2$ ($1/4$ sky) improves constraints on both $\Omega_{\rm DE}$ and $w$ by $\sim 29\%$, half-sky coverage improves them by $\sim 50\%$, and full-sky coverage ($40{,}000\text{ deg}^2$) improves them by $\sim 65\%$.[^raw]
- **Maximum redshift dependence:** The relative degradation $\mathcal{D}_{\theta_{\rm DE}}$ from unknown completeness and purity decreases as $z_{\max}$ increases up to $z_{\max} \sim 1.0$–$1.2$, then rises again at higher redshifts (especially for $w$ in case 1), even though absolute dark energy constraints continue to tighten up to $z_{\max} = 2.0$ (with most gains already achieved by $z_{\max} = 1.5$).[^raw]
- **Halo mass function sensitivity:** Replacing the Tinker et al. (2008) mass function (precise at the $5\%$ level for $\Delta = 200$ relative to background matter density) with the Jenkins (2001) fitting formula changes number counts by up to $20\%$, cosmological constraints by $\le 30\%$, and nuisance parameter constraints by $\le 80\%$, while leaving the relative degradation behavior and bias conclusions unchanged.[^raw]

## Key Equations & Formalism

- **Completeness and purity:** Defined from matching $N_{\rm mat}$ cluster-halo pairs among $N_{\rm h}$ true halos and $N_{\rm c}$ detected clusters:
  $$c(M, z) = \frac{N_{\rm mat}(M, z)}{N_{\rm h}(M, z)}, \qquad p(M_{\rm obs}, z_{\rm phot}) = \frac{N_{\rm mat}(M_{\rm obs}, z_{\rm phot})}{N_{\rm c}(M_{\rm obs}, z_{\rm phot})}$$
  where $M$ is true halo mass, $M_{\rm obs}$ is the observed mass inferred from the cluster observable $\mathcal{O}$, and $z_{\rm phot}$ is the cluster photometric redshift.[^raw]

- **Theoretical halo mass function:**
  $$\frac{d\bar{n}(z, M)}{d\ln M} = \frac{\bar{\rho}_m}{M} \frac{d\ln \sigma^{-1}}{d\ln M} f(\sigma)$$
  where $\bar{\rho}_m$ is the present background matter density, $\sigma^2(M, z)$ is the variance of the linear density field enclosing mass $M$, and $f(\sigma)$ follows the Tinker et al. (2008) fit at $\Delta = 200$.[^raw]

- **Effective selection and observed mass function:**
  $$\frac{d\bar{n}_{\rm obs}}{d\ln M} = \frac{d\bar{n}(z, M)}{d\ln M} P(M_{\rm obs}|M) \frac{c(M, z)}{p(M_{\rm obs}, z_{\rm phot})}, \qquad f(M_{\rm obs}, z | M) = P(M_{\rm obs}|M) \frac{c(M, z)}{p(M_{\rm obs}, z)}$$
  where $P(M_{\rm obs}|M)$ is the observable-mass distribution (assumed log-normal in mass) and $P(z_{\rm phot}|z)$ is taken as a Dirac delta function in the fiducial analysis.[^raw]

- **Cluster number counts in observed-mass and redshift bins:**
  $$\bar{m}_{\alpha, i} = \int_{z_{{\rm phot}, i}}^{z_{{\rm phot}, i+1}} dz_{\rm phot} \int_0^\infty dz\, P(z_{\rm phot}|z) \frac{r^2(z)}{H^2(z)} \bar{n}_\alpha(z)$$
  where $r(z)$ is the comoving angular diameter distance in flat cosmology, $H(z)$ is the Hubble parameter, and $\bar{n}_\alpha(z) = \int_{M_{{\rm obs},\alpha}}^{M_{{\rm obs},\alpha+1}} d\ln M_{\rm obs} \int_0^\infty d\ln M\, (d\bar{n}_{\rm obs}/d\ln M)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | True dark matter halo mass | $M_{\odot}/h$ (overdensity $\Delta = 200$ wrt $\bar{\rho}_m$) |
| $M_{\rm obs}$ | Observed cluster mass inferred from observable $\mathcal{O}$ | $M_{\odot}/h$ |
| $M_{\rm th}$ | Observed-mass threshold of the cluster sample | $M_{\odot}/h$ |
| $c(M, z)$ | Cluster sample completeness | dimensionless |
| $p(M_{\rm obs}, z_{\rm phot})$ | Cluster sample purity | dimensionless |
| $f(M_{\rm obs}, z \| M)$ | Effective cluster selection function | dimensionless |
| $P(M_{\rm obs} \| M)$ | Intrinsic observable-mass probability distribution | log-normal in $M$ |
| $z_{\rm phot}$ | Cluster photometric redshift | dimensionless |
| $z_{\max}$ | Maximum survey redshift | dimensionless |
| $\Delta\Omega$ | Survey angular area | $\text{deg}^2$ |
| $\Omega_{\rm DE}, w$ | Dark energy density parameter and constant equation of state | dimensionless |
| $\mathcal{D}_{\theta_{\rm DE}}$ | Percent degradation on dark energy parameter constraints | percent |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — Provided the fiducial survey specifications ($\Delta\Omega = 5000\text{ deg}^2$, $z_{\max} \sim 1.0$) and Science Verification context ($z_{\max} \sim 0.7$).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced as a benchmark optical survey where red-sequence cluster finders have been applied up to $z_{\max} \sim 0.7$.[^raw]
- [redMaPPer](../entities/redmapper.md) — Discussed as a red-sequence optical cluster finder applied to SDSS and DES Science Verification data.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced for overlapping SZ cluster detections with DES to calibrate observable-mass scaling relations.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Fiducial survey design and overlap with SZ/X-ray/lensing calibrations.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical cluster survey benchmark.
- [redMaPPer](../entities/redmapper.md) — Red-sequence-based optical cluster finder.
- [MaxBCG](../entities/maxbcg.md) — Red-sequence-based optical cluster finder.
- [WAZP](../entities/wazp.md) — Spatial-overdensity-based optical cluster finder.
- **FoF** (`entities/fof`, candidate) — Friends-of-Friends cluster finder.
- **VT** (`entities/vt`, candidate) — Voronoi Tessellation spatial-overdensity cluster finder.
- **C4** (`entities/c4`, candidate) — Color-space/spatial-overdensity cluster finder.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter SZ survey overlapping DES for external mass-observable calibration.
- [Millennium](../entities/millennium.md) — N-body simulation referenced for dark matter halo characterization.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining cosmology from cluster abundance and clustering with self-calibrated nuisance parameters.
- [Dark Energy](../concepts/dark-energy.md) and [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Forecasts on $\Omega_{\rm DE}$ and constant $w$.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Completeness, purity, and effective selection function $f(M_{\rm obs}, z | M)$ modeling.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Observable-mass relation $P(M_{\rm obs}|M)$ and intrinsic scatter vs. matching-induced scatter.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness as a cluster mass proxy.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) vs. Jenkins (2001) prescriptions and their impact on forecasts.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Photo-z errors as drivers of projection, over-merging, and fragmentation.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection effects propagating into completeness, purity, and non-log-Gaussian effective selection.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fisher matrix forecasts including sample covariance in $10\text{ deg}^2$ cells.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — External calibration via SZ, X-ray, and weak-lensing cross-matches.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Hydrostatic equilibrium assumption when deriving masses from X-ray/SZ scaling relations.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Semi-analytical HOD models for building realistic mock galaxy catalogs.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Baryonic effects on the halo mass function and halo bias in gas-dynamics simulations.

## Limitations & Caveats

- **Neglected explicit photo-z scatter:** Cluster photometric redshift errors are assumed to be encapsulated within the completeness and purity functions, setting $P(z_{\rm phot}|z)$ to a Dirac delta function rather than modeling photo-z degeneracies explicitly.[^raw]
- **Decoupled selection and observable-mass parametrizations:** Completeness and purity are parametrized independently of $P(M_{\rm obs}|M)$, even though catastrophic scatter and halo-cluster matching choices couple them in real catalogs.[^raw]
- **Parametric extrapolation at low mass and high redshift:** The assumed functional forms for $c(M, z)$ and $p(M_{\rm obs}, z_{\rm phot})$ may not hold below $c/p < 50\%$ or at high redshifts ($z > 1$), where more flexible parametrizations could further degrade or bias dark energy constraints.[^raw]
- **Stringency of external priors:** Sub-percent external priors on selection and observable-mass nuisance parameters are required to substantially outperform pure self-calibration, which is unlikely to be achieved directly in practice (though looser priors remain valuable as consistency checks).[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Aguena, Michel (2018). "Effects of completeness and purity on cluster dark energy constraints." 2018PhRvD..98l3529A.
