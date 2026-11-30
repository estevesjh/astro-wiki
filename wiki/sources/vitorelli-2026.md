---
type: Source
title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
description: "Tests a joint per-cluster weak-lensing profile fit of mass-richness and mass-concentration scaling relations (including magnitude gap) against forward-modelled and two-step stacked analyses on mocks and DES Y3 WaZP data."
tags: ["cluster-lensing", "scaling-relations", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2026arXiv261026492V", "2610.26492"]
bibcode: "2026arXiv261026492V"
arxiv: "2610.26492"
doi: ""
year: 2026
first_author: "Vitorelli, André Z."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:25:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv261026492V"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv261026492V"
    title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
    author: "human:vitorelli"
    last_modified: "2026-01-01T00:00:00Z"
---

# Vitorelli (2026): Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test

## Summary

This work develops a Bayesian joint-fitting framework that models the individual weak-lensing excess surface mass density profile $\Delta\Sigma(R)$ of every galaxy cluster simultaneously, tying each halo's mass $M_{200}$ and concentration $c_{200}$ to its own richness $\lambda$, redshift $z$, and magnitude gap $\Delta m$ rather than averaging background galaxies in stacked bins.[^raw] The halo model combines a Navarro-Frenk-White (NFW) one-halo profile, a linear-bias two-halo term using the Tinker et al. (2010) bias and a CAMB linear power spectrum, and an ensemble miscentering model parameterized by a miscentered fraction $f_{\rm mis}$ and a Rayleigh offset scale $\sigma_{\rm off}$.[^raw]

The authors validate the joint fit on simulated mock populations with triaxial halos and miscentering at both DES Y3-like and LSST-like source densities, comparing it directly against a forward-modelled stacked analysis (sharing the same model and priors) and a standard two-step stacked analysis.[^raw] They then apply both the joint and forward-modelled stacked methods to public DES Y6 WaZP clusters combined with DES Y3 METACALIBRATION weak-lensing shears, testing whether the magnitude gap couples to halo concentration and/or mass at fixed richness.[^raw]

## Key Claims & Measurements

- **Simulation precision comparison:** On mock populations with triaxial halos and miscentering, all three methods recover the injected magnitude-gap concentration coupling $\gamma_{\rm cm}$, with the joint fit scattering $1.2$--$1.3\times$ less than the forward-modelled stack in $\gamma_{\rm cm}$ ($1.1$--$1.5\times$ less on other scaling-relation slopes) and $2\times$ (DES-like) to $6.5\times$ (LSST-like) less than the two-step analysis.[^raw]
- **Two-step stacking biases:** The standard two-step stacked analysis scatters $1.5$--$5.3\times$ more than the joint fit on non-gap slopes and exhibits $3$--$6\sigma$ biases in several mass-concentration and mass-richness parameters (all except $c_0$).[^raw]
- **LSST-like density gain:** Increasing source density from DES-like to LSST-like improves precision by $5$--$6\times$ for both the joint and forward-modelled stacked fits.[^raw]
- **WaZP + DES Y3 magnitude-gap coupling ($\gamma_{\rm cm}$):** Once mass at fixed richness is allowed to depend on the magnitude gap ($\delta_{M\lambda}$), the joint and forward-modelled fits yield $\gamma_{\rm cm} = 0.007^{+0.032}_{-0.033}~\mathrm{mag}^{-1}$ (consistent with zero) and $\gamma_{\rm cm} = 0.065 \pm 0.033~\mathrm{mag}^{-1}$ ($2\sigma$ from zero), respectively, so neither constitutes a detection.[^raw]
- **Magnitude-gap dependence of mass at fixed richness ($\delta_{M\lambda}$):** Both fits prefer a positive coupling of mass at fixed richness with magnitude gap, $\delta_{M\lambda} = 0.035^{+0.016}_{-0.012}~\mathrm{dex\,mag}^{-1}$ (joint) and $0.043 \pm 0.020~\mathrm{dex\,mag}^{-1}$ (forward-modelled), removing most of the apparent concentration-gap coupling seen when $\delta_{M\lambda}$ is fixed to zero.[^raw]
- **WaZP mass-concentration slope ($\alpha_{\rm cm}$):** Both fits find $\alpha_{\rm cm}$ consistent with zero—$\alpha_{\rm cm} = 0.033^{+0.052}_{-0.091}$ (joint) and $0.036 \pm 0.090$ (forward-modelled)—consistent with the flat/upturn regime of the Diemer & Joyce (2019) relation over the sample's mass range.[^raw]
- **WaZP mass-richness relation:** The joint fit measures $\alpha_{M\lambda} = 1.042^{+0.029}_{-0.045}$ and $\beta_{M\lambda} = -2.05^{+0.18}_{-0.15}$, while the forward-modelled stack measures $\alpha_{M\lambda} = 0.918 \pm 0.048$ and $\beta_{M\lambda} = -1.73 \pm 0.25$ (uncorrected for richness scatter or selection).[^raw]
- **Real-data inner-bin covariance & miscentering:** In DES Y3 data, bootstrap variances exceed the simple shape-noise analytic covariance by $1.8\times$ at $0.25~\mathrm{Mpc}$ and $1.3\times$ at $0.44~\mathrm{Mpc}$ (converging beyond $0.7~\mathrm{Mpc}$).[^raw] Unlike the stacked fit (where freeing $f_{\rm mis}$ per gap tercile inflates $\gamma_{\rm cm}$ uncertainty to $\pm 0.09$), the joint fit retains its constraint ($\gamma_{\rm cm} = 0.059^{+0.051}_{-0.036}$) and finds no tercile preference in $f_{\rm mis}$.[^raw]

## Key Equations & Formalism

- **NFW Halo Density Profile** (with $M_{200} \equiv M_{200\rm m}$ defined relative to mean matter density $\bar{\rho}_m(z)$ and $c_{200} = r_{200}/r_s$):
  $$\rho(r) = \frac{\rho_0}{(r/r_s)\left(1+r/r_s\right)^2}$$
  where $\rho_0$ is the characteristic density and $r_s$ is the scale radius.[^raw]
- **Projected Two-Halo Term**:
  $$\Sigma_{2h}(R) = B(z,M)\,\Sigma_l(R), \qquad B(z,M) := b(z,M)\,\Omega_{\rm m}\,\sigma_8^2\,D(z)^2$$
  where $b(z,M)$ is the Tinker et al. (2010) linear halo bias, $D(z)$ is the growth function, and $\Sigma_l(R)$ is the projected linear matter correlation function at physical radius $R$.[^raw]
- **Rayleigh Miscentering Offset Distribution**:
  $$P\left(r_{\mathrm{off}}\right) = \frac{r_{\mathrm{off}}}{\sigma_{\mathrm{off}}^2} \exp\left [-\frac{1}{2}\left(\frac{r_{\mathrm{off}}}{\sigma_{\mathrm{off}}} \right)^2 \right]$$
  where $r_{\rm off}$ is the physical projected offset between the BCG and true potential centre and $\sigma_{\rm off}$ is the Rayleigh scale parameter.[^raw]
- **Weak-Lensing Tangential Shear & Critical Surface Density**:
  $$\gamma_t = \frac{\Delta \Sigma}{\Sigma_{\rm crit}}, \qquad \Sigma_{\rm crit} = \frac{c^2}{4\pi G} \frac{D_S}{D_L D_{LS}}$$
  where $D_S$, $D_L$, and $D_{LS}$ are the angular diameter distances to the source, to the lens, and between lens and source.[^raw]
- **Mass-Richness Scaling Relation** (around pivots $\lambda_{\rm piv}=40$ and $z_{\rm piv}=0.35$):
  $$\log_{10} M_{200}(\lambda,z) = \log_{10} M_0 + \alpha_{M\lambda}\log_{10}(\lambda/\lambda_{\rm piv}) + \beta_{M\lambda}\log_{10}\bigl((1+z)/(1+z_{\rm piv})\bigr)$$
  where $M_0$ is the pivot mass normalisation and $\alpha_{M\lambda}, \beta_{M\lambda}$ are the richness and redshift slopes.[^raw]
- **Mass-Concentration Scaling Relation**:
  $$\log_{10} c (M,z) = \log_{10} c_{0} + \alpha_{\rm cm}\log_{10}\!\left(\frac{M}{M_{\rm piv}}\right) + \beta_{\rm cm}\log_{10}\!\left(\frac{1+z}{1+z_{\rm piv}}\right)$$
  where $c_0$ is the pivot concentration and $\alpha_{\rm cm}, \beta_{\rm cm}$ are the mass and redshift slopes (extended linearly in magnitude gap via $\gamma_{\rm cm}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Excess surface mass density $\bar{\Sigma}_{r<R} - \Sigma(R)$ | $M_\odot\,\mathrm{Mpc}^{-2}$ (physical) |
| $M_{200}$ | Halo mass enclosing $200\bar{\rho}_m(z)$ ($M_{200\rm m}$) | $M_\odot$ (without $h$) |
| $c_{200}$ | Halo concentration $r_{200}/r_s$ | dimensionless |
| $\lambda$ | Cluster optical richness | dimensionless ($\lambda_{\rm piv}=40$) |
| $\Delta m$ | Magnitude gap between BCG and brightest inner satellite | mag |
| $\alpha_{M\lambda}, \beta_{M\lambda}$ | Richness and redshift slopes of mass-richness relation | dimensionless ($z_{\rm piv}=0.35$) |
| $\delta_{M\lambda}$ | Magnitude-gap slope of mass at fixed richness | $\mathrm{dex\,mag}^{-1}$ |
| $\alpha_{\rm cm}, \beta_{\rm cm}$ | Mass and redshift slopes of mass-concentration relation | dimensionless |
| $\gamma_{\rm cm}$ | Magnitude-gap coupling slope in concentration | $\mathrm{mag}^{-1}$ |
| $f_{\rm mis}$ | Ensemble fraction of miscentered clusters | dimensionless |
| $\sigma_{\rm off}$ | Scale radius of Rayleigh miscentering offset distribution | Mpc (physical) |
| $\Sigma_{\rm crit}$ | Critical surface mass density for lensing | $M_\odot\,\mathrm{Mpc}^{-2}$ |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Public METACALIBRATION weak-lensing shape catalogue used for the real-data test.[^raw]
- [WaZP Cluster Catalogue](../entities/wazp.md) — Public DES Y6 WaZP optical cluster catalogue used with DES Y3 shears.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target LSST-like source density scenario in the mock validation suite.[^raw]
- [CAMB](../entities/camb.md) — Computes the linear matter power spectrum for the two-halo correlation function $\xi^L_n(r)$.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Planck 2018 flat $\Lambda$CDM cosmology ($h=0.6766$, $\Omega_{\rm m}=0.310$, $\sigma_8=0.802$) adopted throughout.[^raw]
- **xlensing** (`entities/xlensing`, candidate) — Public lensing measurement and modelling package (`github.com/andrevitorelli/xlensing`).[^raw]
- **destacking** (`entities/destacking`, candidate) — Joint and forward-modelled stacked fitting code (`github.com/andrevitorelli/destacking`).[^raw]
- [Astropy](../entities/astropy.md) — Cosmology implementation used for distance and density calculations.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Survey providing the DES Y3 shape catalogue and DES Y6 WaZP cluster sample.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the METACALIBRATION shear catalogue and mock density benchmark.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation survey motivating the LSST-like high-density mock tests.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced via earlier magnitude-gap / assembly-bias studies on SDSS groups.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Referenced for DES miscentering priors (Zhang et al. 2019) and planned future comparison with WaZP.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the baseline cosmological parameters.[^raw]
- [CAMB](../entities/camb.md) — Linear power spectrum generator for the two-halo term.[^raw]

## Concepts Covered

- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Primary weak-lensing observable, modelled per cluster rather than stacked.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Power-law $M_{200}(\lambda, z)$ relation calibrated jointly with concentration, and extended with $\delta_{M\lambda}$.[^raw]
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Modelled with an ensemble miscentered fraction $f_{\rm mis}$ and a Rayleigh offset distribution in physical Mpc.[^raw]
- [1-halo + 2-halo + halo-matter correlation model](../concepts/halo-model.md) — Sum of a 1-halo NFW profile and a linear-bias Tinker et al. (2010) 2-halo term.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Cluster richness $\lambda$ (specifically WaZP richness in the real-data test) used as the primary mass proxy.[^raw]
- [Halo assembly bias](../concepts/assembly-bias.md) — Motivating physical hypothesis for testing magnitude-gap couplings at fixed richness and mass.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Referenced in the cosmological motivation and halo bias formulation.[^raw]
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Noted as an unmodelled systematic in the simulations and weak-lensing scatter.[^raw]
- [Optical cluster selection bias (b_sel / DeltaSigma boost)](../concepts/optical-selection-bias.md) — Discussed as an unmodelled richness-selection and orientation effect in the current analysis.[^raw]
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Broader scientific motivation for unbiased mass-observable calibration.[^raw]

## Limitations & Caveats

- **No intrinsic scatter or selection modelling:** Neither the joint nor stacked model includes intrinsic scatter in the mass-richness relation or richness-based selection corrections, so WaZP mass-richness parameters are not corrected for scatter or selection.[^raw]
- **Idealized mock populations:** Simulations omit realistic cluster-finder selection, orientation bias, substructure, and line-of-sight projections of unrelated structures; redshifts are drawn uniformly rather than from comoving volume and halo abundance, and fits use noiseless richness.[^raw]
- **Neglected measurement uncertainties:** Source and cluster redshifts and magnitude gaps are treated without measurement uncertainties.[^raw]
- **Reduced-shear approximation:** The model fits $\gamma_t = \Delta\Sigma/\Sigma_{\rm crit}$ rather than reduced shear $g_t = \gamma_t/(1-\kappa)$, which slightly shifts $c_0$ ($6.9 \to 6.6$ stacked) and $\alpha_{\rm cm}$ ($0.03 \to 0.00$ joint) while changing $\gamma_{\rm cm}$ by $\le 0.003$.[^raw]
- **Shape-noise-only covariances and count-based boosts:** Per-cluster covariances include only shape noise (missing inner-bin excess variance seen in real DES Y3 data), boost factors rely on source counts rather than $P(z)$, and $92\%$ of real clusters share part of their $5.3~\mathrm{Mpc}$ aperture with another cluster without modelling inter-cluster covariance.[^raw]
- **Redshift split tension:** The DES Y3 WaZP $\gamma_{\rm cm}$ coupling differs by $2.0\sigma$ between $0.1 < z < 0.3$ ($0.112^{+0.039}_{-0.037}$) and $0.3 < z < 0.5$ ($0.004 \pm 0.037$), suggesting an unmodelled redshift-dependent systematic or population shift.[^raw]

## Key Figures

- `joint_fit_posterior.pdf` — Posterior distributions from the joint per-cluster weak-lensing fit.[^raw]
- `gamma_scan_des_lsst.pdf` — Comparison of $\gamma_{\rm cm}$ recovery across DES-like and LSST-like mock simulations.[^raw]
- `gamma_delta_mr_posteriors.pdf` — Joint and stacked posteriors in the $(\gamma_{\rm cm}, \delta_{M\lambda})$ plane on DES Y3 WaZP data.[^raw]
- `diemer19_alpha_cm_prediction.pdf` — Predicted mass-concentration slope $\alpha_{\rm cm}$ from the Diemer & Joyce (2019) relation over the sample mass range.[^raw]
- `diemer_gamma_comparison.pdf` — Comparison of $\gamma_{\rm cm}$ constraints using power-law vs. Diemer & Joyce (2019) baseline concentration models.[^raw]
- `miscentering_sim.pdf` — Miscentering model behaviour and parameter recovery in simulations.[^raw]
- `boost_factors_f1.2_3way.pdf` — Three-way comparison of boost factor estimates.[^raw]
- `boost_factors_fits_grid.pdf` — Grid of boost factor fits across cluster bins.[^raw]
- `boost_vs_dm.pdf` — Test of boost factor dependence on magnitude gap $\Delta m$.[^raw]
- `paired_covariance_test.pdf` — Paired test comparing per-cluster analytic and bootstrap covariances.[^raw]
- `bin_centre_vs_average.pdf` — Comparison of radial bin centres versus weighted-average radii.[^raw]
- `bin_occupancy.pdf` — Radial bin occupancy across cluster-source pairs.[^raw]
- `example_pop_sim.pdf` — Example simulated cluster population properties.[^raw]
- `nz_sim_vs_real_combined.pdf` — Comparison of simulated and real-data redshift distributions.[^raw]
- `map_vs_median.pdf` — Comparison of maximum a posteriori (MAP) and marginal median parameter summaries.[^raw]

[^raw]: Vitorelli, André Z. (2026). "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test." 2026arXiv261026492V.
