---
type: Source
title: "Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition"
description: "Validates the photometric redshift P(z) decomposition method for estimating cluster member contamination (boost factors) in DES Y1 redMaPPer weak lensing mass calibration, achieving ~2% global systematic uncertainty."
tags: ["weak-lensing", "cluster-cosmology", "boost-factor", "author-selection"]
author_selection: true
aliases: ["2019MNRAS.489.2511V", "1812.05116"]
bibcode: "2019MNRAS.489.2511V"
arxiv: "1812.05116"
doi: "10.1093/mnras/stz2185"
year: 2019
first_author: "Varga, T. N."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.489.2511V"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.489.2511V"
    title: "Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition"
    author: "human:varga"
    last_modified: "2019-01-01T00:00:00Z"
---

# Varga (2019): Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition

## Summary
Weak lensing mass calibration of galaxy clusters requires accurate background source galaxy catalogs, yet photometric redshift uncertainties cause cluster member galaxies and galaxies in correlated structures to leak into the source sample, diluting the measured excess surface mass density $\Delta\Sigma(R)$[^raw]. This study validates the $P(z)$ decomposition method—originally proposed by Gruen et al. (2014) and Melchior et al. (2017)—for estimating the radial cluster member contamination fraction $f_\mathrm{cl}(R)$ and the corresponding boost factor $\mathcal{B} = (1 - f_\mathrm{cl})^{-1}$ in the Dark Energy Survey Year 1 (DES Y1) redMaPPer cluster weak lensing analysis[^raw].

The method models the lensing-weighted average photometric redshift distribution $P(z\,|\,R)$ of source galaxies at projected radius $R$ as a two-component mixture: a Gaussian cluster member component $P_\mathrm{memb}(z)$ scaled by $f_\mathrm{cl}(R)$, and a field background component $P_\mathrm{field}(z)$ scaled by $1 - f_\mathrm{cl}(R)$[^raw]. Using a DES-like mock survey simulation (Buzzard) and DES Y1 observational data across $z \in [0.2, 0.65)$, the authors benchmark the Gaussian ansatz, background $P(z)$ sensitivity, and analytic Navarro–Frenk–White (NFW) boost profile modeling, finding that $P(z)$ decomposition recovers the true simulation contamination without requiring broad, statistically costly source-galaxy cuts[^raw].

## Key Claims & Measurements
- **Global systematic uncertainty:** Under optimal circumstances, the $P(z)$ decomposition method provides boost factor estimates with approximately $2$ percent relative global systematic uncertainty, composed of $<1$ percent from mock observation benchmarks, $<1$ percent from the choice of background $P(z)$ component, and $<1$ percent from global agreement between numerical boost factor estimates and the analytic NFW model[^raw].
- **Mock validation:** Full-scale DES-like mock survey tests show excellent agreement between the estimated $f_\mathrm{cl}(R)$ and the true number profile of contaminating cluster members extracted from simulation truth catalogs[^raw].
- **Gaussian ansatz validity:** Modeling $P_\mathrm{memb}(z)$ as a Gaussian recovers the approximate redshift mean and width of the contaminating peak without appreciably biasing the inferred contamination fraction $f_\mathrm{cl}$[^raw].
- **Background sensitivity:** Testing an alternative iterative background $P(z)$ component on DES Y1 data yields boost factors in excellent agreement with the fiducial field background[^raw].
- **Comparison with angular cross-correlation:** Transverse correlation-based boost estimates are found to be globally biased low relative to $P(z)$ decomposition, likely due to the radial selection function of weak lensing sources in the cluster vicinity, which does not strongly affect $P(z)$ decomposition[^raw].
- **Contamination radial scale:** The best-fit NFW scale radius of the contamination profile is typically at least twice as large as the underlying dark matter halo NFW scale radius, consistent with cluster galaxies having approximately half the concentration of the dark matter halo[^raw].
- **Fiducial cosmologies:** DES Y1 data analysis assumes a flat $\Lambda$CDM cosmology with $\Omega_\mathrm{m} = 0.3$ and $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ (physical coordinates), while the DES-like mock simulation assumes flat $\Lambda$CDM with $\Omega_\mathrm{m} = 0.286$, $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, $\Omega_\mathrm{b} = 0.047$, $n_s = 0.96$, and $\sigma_8 = 0.82$[^raw].

## Key Equations & Formalism
- **Stacked Excess Surface Mass Density Estimator:**
  $$\widetilde{\Delta\Sigma} = \frac{\sum_{i}^\mathrm{src} \sum_{j}^\mathrm{lens} w_{i,j}\, e^\mathrm{T}_{i,j} / \langle \Sigma_\mathrm{crit}^{-1} \rangle_{i,j}}{\sum_{i}^\mathrm{src} \sum_{j}^\mathrm{lens} w_{i,j}}, \qquad w_{i,j} = \frac{\langle \Sigma_\mathrm{crit}^{-1} \rangle_{i,j}^2}{\sigma_{e,i}^2}$$
  where $e^\mathrm{T}_{i,j}$ is the tangential ellipticity of source $i$ relative to lens $j$, $\sigma_{e,i}^2$ is the shape variance, and $\langle \Sigma_\mathrm{crit}^{-1} \rangle_{i,j}$ is the $P_i(z_\mathrm{src})$-weighted effective inverse critical surface mass density[^raw].
- **Effective Contamination Rate & Boost Correction:**
  $$f_\mathrm{cl} = \frac{\sum_{j, i \in \mathrm{cl}} w_{i,j}}{\sum_{j,i} w_{i,j}}, \qquad \widetilde{\Delta\Sigma}_\mathrm{corr}(R) = \frac{\widetilde{\Delta\Sigma}(R)}{1 - f_\mathrm{cl}(R)} \equiv \mathcal{B}(R)\,\widetilde{\Delta\Sigma}(R)$$
  where $\mathcal{B} \equiv (1 - f_\mathrm{cl})^{-1}$ is the boost factor correcting for zero-lensing-signal cluster members[^raw].
- **Weighted Source Redshift Distribution:**
  $$P(z\,|\,R) = \frac{\sum_{i,j} w_{i,j}\, P_i(z, R)}{\sum_{i,j} w_{i,j}}$$
  giving the lens-weighted average source $P(z)$ in projected radial bin $R$[^raw].
- **$P(z)$ Two-Component Decomposition:**
  $$P(z\,|\,R) = f_\mathrm{cl}(R) \cdot P_\mathrm{memb}(z) + \left(1 - f_\mathrm{cl}(R)\right) \cdot P_\mathrm{bg}(z)$$
  where $P_\mathrm{memb}(z)$ is modeled as a Gaussian with free mean and width, and $P_\mathrm{bg}(z)$ is approximated by the weighted survey field distribution $P_\mathrm{field}(z)$[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_\mathrm{cl}(R)$ | Effective cluster member contamination fraction | dimensionless |
| $\mathcal{B}(R)$ | Boost factor $(1 - f_\mathrm{cl}(R))^{-1}$ | dimensionless |
| $\Delta\Sigma(R)$ | Excess surface mass density | $\mathrm{M_\odot\ pc^{-2}}$ (physical) |
| $\widetilde{\Delta\Sigma}$ | Stacked weak lensing $\Delta\Sigma$ estimator | $\mathrm{M_\odot\ pc^{-2}}$ (physical) |
| $\Sigma_\mathrm{crit}$ | Critical surface mass density | $\mathrm{M_\odot\ pc^{-2}}$ (physical) |
| $\langle \Sigma_\mathrm{crit}^{-1} \rangle_{i,j}$ | Effective inverse critical surface density for pair $i,j$ | $\mathrm{pc^2\ M_\odot^{-1}}$ |
| $P(z\,|\,R)$ | Lens-weighted average source photo-$z$ p.d.f. at radius $R$ | $\mathrm{dimensionless}$ (per unit $z$) |
| $P_\mathrm{memb}(z)$ | Gaussian photo-$z$ model for contaminating cluster members | $\mathrm{dimensionless}$ (per unit $z$) |
| $P_\mathrm{field}(z)$ | Weighted survey field line-of-sight $P(z)$ | $\mathrm{dimensionless}$ (per unit $z$) |
| $w_{i,j}$ | Lensing inverse-variance weight $\langle \Sigma_\mathrm{crit}^{-1} \rangle_{i,j}^2 / \sigma_{e,i}^2$ | $\mathrm{pc^4\ M_\odot^{-2}}$ |
| $R$ | Projected physical separation from cluster center | $\mathrm{Mpc}$ (physical) |
| $\lambda$ | redMaPPer optical richness | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — Observational weak lensing source catalog and redMaPPer cluster sample across $z \in [0.2, 0.65)$[^raw].
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster catalog defining lens centers, redshifts, and richness bins (e.g., $\lambda \in [30, 45)$)[^raw].
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Simulated DES-like sky survey used for truth-level validation of $f_\mathrm{cl}(R)$ and the Gaussian $P_\mathrm{memb}(z)$ ansatz[^raw].

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical survey providing the Science Verification and Y1 cluster lensing datasets[^raw].
- [DES Year 1](../entities/des-y1.md) — Primary observational dataset for cluster mass calibration and boost factor validation[^raw].
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder used to construct the DES Y1 cluster sample[^raw].
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Mock galaxy simulation used for DES-like validation tests[^raw].
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster survey whose weak lensing mass calibration (Stern et al. 2018) also employed $P(z)$ decomposition[^raw].
- [Hyper Suprime-Cam (HSC) Survey](../entities/hsc.md) — Cited for contrasting color-color and $P(z)$-cut member exclusion strategies[^raw].

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Primary cluster weak lensing observable ($\Delta\Sigma$) diluted by cluster member contamination[^raw].
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological inference from cluster counts requiring percent-level mass-observable calibration[^raw].
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mass–observable relation (MOR) calibrated via boost-corrected weak lensing[^raw].
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to bin the DES Y1 redMaPPer cluster sample[^raw].
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary studies (Chang et al. 2017) that utilized $P(z)$ decomposition boost factors[^raw].
- [Projection Effects](../concepts/projection-effects.md) — Correlated large-scale structure along the cluster line-of-sight contributing to contamination that cannot be separated by photo-$z$ alone[^raw].

## Limitations & Caveats
- **Correlated LSS degeneracy:** Contamination from galaxies in correlated structures around clusters cannot be disentangled from bound cluster members using photometric redshifts alone, so both are absorbed into $f_\mathrm{cl}(R)$[^raw].
- **Analytic NFW model simplicity:** While an NFW profile sufficiently describes the boost factor radial dependence for DES Y1 precision, more complex analytic models may be required for future, higher-precision surveys[^raw].
- **Survey and photo-$z$ dependence:** The achievable accuracy and precision of $P(z)$ decomposition depend on the survey depth, filter set, photo-$z$ algorithm performance, and source galaxy selection function[^raw].
- **Magnification:** Because $\Delta\Sigma$ relates to shear $\gamma$ whereas galaxy shapes measure reduced shear $g = \gamma / (1 - \kappa)$, magnification effects must still be accounted for when modeling the corrected lensing signal[^raw].

## Key Figures
- `y1_data_boost_example_v2.pdf` — $P(z)$ decomposition across three radial ranges for DES Y1 clusters ($\lambda \in [30, 45)$, $z \in [0.2, 0.35)$) and the resulting $f_\mathrm{cl}(R)$ profile with $1\sigma$ uncertainty[^raw].
- `correlation_boost_profiles_v3.png` — Comparison of $P(z)$ decomposition boost profiles against transverse cross-correlation estimates and the background-sensitivity test across richness and redshift bins[^raw].
- `boost_parameters_means.png` — Best-fit mean redshifts of the Gaussian $P_\mathrm{memb}(z)$ component in DES Y1 data across $z \in [0.2, 0.35)$, $[0.35, 0.5)$, and $[0.5, 0.65)$[^raw].
- `boost_parameters_sigmas.png` — Best-fit standard deviations of the Gaussian $P_\mathrm{memb}(z)$ component in DES Y1 data across the three cluster redshift bins[^raw].
- `buzzard_boost_profiles_v6.pdf` — Boost factor profiles evaluated in the Buzzard DES-like mock simulation[^raw].
- `true_boost_example_v6.png` — Example comparison against truth-level contamination in the mock simulation[^raw].
- `pz_gaussianity_v7.png` — Validation of the Gaussian $P_\mathrm{memb}(z)$ ansatz in the mock analysis[^raw].
- `Buzzard_redfraction.png` — Red galaxy fraction in the Buzzard mock analysis[^raw].
- `desy1_boost_profiles_v4.png` — Fiducial DES Y1 boost factor profiles across richness and redshift bins[^raw].

[^raw]: Varga, T. N. (2019). "Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition." 2019MNRAS.489.2511V.
