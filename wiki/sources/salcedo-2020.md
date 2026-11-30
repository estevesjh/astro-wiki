---
type: Source
title: "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations"
description: "Forecasts showing that combining stacked cluster weak lensing with projected cluster-galaxy cross-correlations and galaxy auto-correlations breaks the sigma_8–scatter degeneracy to achieve percent-level sigma_8 constraints."
tags: ["cluster-cosmology", "weak-lensing", "galaxy-clustering", "author-selection"]
author_selection: true
aliases: ["2020MNRAS.491.3061S", "1906.06499"]
bibcode: "2020MNRAS.491.3061S"
arxiv: "1906.06499"
doi: "10.48550/arXiv.1906.06499"
year: 2020
first_author: "Salcedo, Andrés N."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.491.3061S"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.491.3061S"
    title: "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations"
    author: "human:salcedo"
    last_modified: "2020-01-01T00:00:00Z"
---

# Salcedo (2020): Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations

## Summary

Salcedo et al. (2020) investigate the cosmological constraining power of combining stacked cluster weak lensing profiles $\Delta\Sigma(r_p)$ with the projected cluster-galaxy cross-correlation function $w_{p,cg}(r_p)$ and the galaxy auto-correlation function $w_{p,gg}(r_p)$ across $r_p = 0.3 - 30.0\;h^{-1}\,\mathrm{Mpc}$.[^raw] In cluster weak lensing analyses of threshold-selected samples, the dominant astrophysical nuisance parameter is the rms log-normal scatter between true halo mass and the cluster observable, $\sigma_{\ln M_c}$, which is strongly degenerate with $\sigma_8$.[^raw] The authors show that $w_{p,cg}$ and $w_{p,gg}$ jointly constrain $\sigma_{\ln M_c}$ and the galaxy halo occupation distribution (HOD), breaking this degeneracy and enabling $\Delta\Sigma$ to tightly constrain $\sigma_8$ without relying on cluster number counts $n_c$.[^raw]

To model all three observables down to sub-$\mathrm{Mpc}$ non-linear scales, the authors use a five-cosmology grid of $L = 1100.0\;h^{-1}\,\mathrm{Mpc}$, $1440^3$-particle N-body simulations from the `Abacus` suite centered on a Planck-like $\Lambda$CDM cosmology, plus 20 fiducial realizations for HOD derivatives and covariance estimation.[^raw] Dark matter halos are identified with `ROCKSTAR` using strict $M_{200b}$ spherical overdensity masses and populated with galaxies using a 5-parameter HOD extended with a satellite radial-profile deviation parameter $\Delta\gamma$ and an environmental assembly-bias parameter $Q_{\mathrm{env}}$.[^raw] Using Fisher matrix forecasts modeled on a DES-like cluster and lensing survey paired with a BOSS CMASS-like galaxy sample, they demonstrate percent-level $\sigma_8$ constraints and comparable constraining power from small-scale ($r_p < 3.0\;h^{-1}\,\mathrm{Mpc}$) and large-scale ($r_p > 3.0\;h^{-1}\,\mathrm{Mpc}$) $\Delta\Sigma$ regimes.[^raw]

## Key Claims & Measurements

- **Fiducial 3-observable forecast:** Combining $\Delta\Sigma(r_p)$, $w_{p,cg}(r_p)$, and $w_{p,gg}(r_p)$ over $r_p = 0.3 - 30.0\;h^{-1}\,\mathrm{Mpc}$ for $z = 0.35 - 0.55$ clusters above $M_c \approx 2 \times 10^{14}\;h^{-1}\,M_\odot$ (with $\sigma_{\ln M_c} = 0.4$ and $\Omega_m$ fixed) yields a $1.4\%$ ($0.0139$) constraint on $\sigma_8$ and a $12.5\%$ ($0.1245$) constraint on $\sigma_{\ln M_c}$ after marginalizing over all HOD parameters.[^raw]
- **Free $\Omega_m$ degeneracy direction:** When $\Omega_m$ is left free (with $\Omega_m h^2$ fixed), the best-constrained parameter combination is approximately $\sigma_8 \Omega_m^{0.1}$.[^raw]
- **Single- and two-observable ablations:** Omitting $\Delta\Sigma$ degrades the $\sigma_8$ constraint from $1.4\%$ to $6.8\%$ while leaving $\sigma_{\ln M_c}$ almost unchanged; omitting $w_{p,cg}$ and $w_{p,gg}$ degrades $\sigma_8$ to $8.3\%$ due to the $\sigma_8 - \sigma_{\ln M_c}$ degeneracy.[^raw]
- **Scale-split consistency:** Using all scales of $w_{p,cg}$ and $w_{p,gg}$ with only small-scale $\Delta\Sigma$ ($0.3 - 3.0\;h^{-1}\,\mathrm{Mpc}$) yields $1.4\%$ on $\sigma_8$, while using only large-scale $\Delta\Sigma$ ($3.0 - 30.0\;h^{-1}\,\mathrm{Mpc}$) yields $1.8\%$; restricting all three observables to large scales yields $3.7\%$.[^raw]
- **Mass-to-number-ratio analog:** Restricting both $\Delta\Sigma$ and $w_{p,cg}$ to small scales ($0.3 - 3.0\;h^{-1}\,\mathrm{Mpc}$) alongside all scales of $w_{p,gg}$ yields a $1.5\%$ constraint on $\sigma_8$.[^raw]
- **Lower mass threshold and two-bin combination:** Lowering the threshold to $M_c = 1.0 \times 10^{14}\;h^{-1}\,M_\odot$ improves $\sigma_8$ to $0.95\%$ ($0.0095$) at $z \in [0.35, 0.55]$, $1.55\%$ ($0.0155$) at $z \in [0.15, 0.30]$, and $0.81\%$ ($0.0081$) when combining both redshift bins; raising $M_c$ to $4.0 \times 10^{14}\;h^{-1}\,M_\odot$ gives $1.92\%$ ($0.0192$) combined.[^raw]
- **Insensitivity to cluster space density:** Adding a $20\%$ uncertainty on the cluster mean space density $n_c$ only degrades the fiducial $\sigma_8$ constraint from $1.4\%$ to $1.47\%$.[^raw]

## Key Equations & Formalism

- **Mean central and satellite halo occupation:**
  $$\left\langle N_{\mathrm{cen}}(M) \right\rangle = \frac{1}{2} \left[ 1 + \mathrm{erf}\left( \frac{\log M - \log M_{\mathrm{min}}}{\sigma_{\log M}} \right) \right], \qquad \left\langle N_{\mathrm{sat}}(M) \right\rangle = \left\langle N_{\mathrm{cen}}(M) \right\rangle \left( \frac{M - M_0}{M_1} \right)^{\alpha}$$
  where $M_{\mathrm{min}}$ is the mass at $\langle N_{\mathrm{cen}} \rangle = 0.5$, $\sigma_{\log M}$ sets the central cutoff width, $M_1$ and $M_0$ are the satellite normalization and cutoff scales, and $\alpha$ is the satellite power-law slope (with $\log = \log_{10}$).[^raw]

- **Generalized satellite radial profile:**
  $$\rho_{\mathrm{gal}}(r) = \rho_m(r \mid c_{\mathrm{vir}}) \, r^{\Delta\gamma}$$
  where $\rho_m(r \mid c_{\mathrm{vir}})$ is the NFW matter profile parameterized by halo concentration $c_{\mathrm{vir}} = r_h / r_s$ and $\Delta\gamma$ allows the satellite galaxy profile to deviate from the dark matter distribution.[^raw]

- **Galaxy number density constraint:**
  $$n_{\mathrm{gal}} = \int dM_h \, \frac{dn_h}{dM_h} \left[ \left\langle N_{\mathrm{cen}}(M_h) \right\rangle + \left\langle N_{\mathrm{sat}}(M_h) \right\rangle \right]$$
  which replaces $M_{\mathrm{min}}$ with the directly observable galaxy number density $n_{\mathrm{gal}}$ when combined with the ratios $M_1/M_{\mathrm{min}}$ and $M_0/M_1$.[^raw]

- **Assembly bias inequalities:**
  $$\xi_h(r \mid M) \neq \xi_h(r \mid M, S_h), \qquad \left\langle N_{\mathrm{gal}}(M) \right\rangle \neq \left\langle N_{\mathrm{gal}}(M, S_h) \right\rangle$$
  expressing halo assembly bias and galaxy assembly bias with respect to a secondary halo property $S_h$, parameterized in the HOD via the environmental parameter $Q_{\mathrm{env}}$ evaluated in $8\;h^{-1}\,\mathrm{Mpc}$ top-hat spheres.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(r_p)$ | Stacked cluster excess surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $w_{p,cg}(r_p)$ | Projected cluster-galaxy cross-correlation function | $h^{-1}\,\mathrm{Mpc}$ |
| $w_{p,gg}(r_p)$ | Projected galaxy auto-correlation function | $h^{-1}\,\mathrm{Mpc}$ |
| $r_p$ | Projected transverse separation | $h^{-1}\,\mathrm{Mpc}$ |
| $\sigma_{\ln M_c}$ | RMS log-normal scatter between true mass and cluster observable | dimensionless |
| $M_c$ | Cluster observable mass threshold | $h^{-1}\,M_\odot$ |
| $n_c$ | Mean cluster space density above threshold | $h^3\,\mathrm{Mpc}^{-3}$ |
| $n_{\mathrm{gal}}$ | Mean galaxy space density | $h^3\,\mathrm{Mpc}^{-3}$ |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\;h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\sigma_{\log M}$ | Width of central galaxy HOD cutoff ($\log_{10}$) | dimensionless |
| $\alpha$ | Power-law slope of satellite galaxy occupation | dimensionless |
| $Q_{\mathrm{env}}$ | Environmental galaxy assembly bias parameter | dimensionless |
| $\Delta\gamma$ | Satellite radial profile deviation from NFW | dimensionless |

## Data, Mocks & Tools Used

- **Abacus / AbacusCosmos** (`entities/abacus`, candidate) — N-body simulation suite ($L = 1100.0\;h^{-1}\,\mathrm{Mpc}$, $1440^3$ particles, 5-cosmology grid plus 20 fiducial realizations) used to compute observables, cosmological/HOD derivatives, and covariances.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Halo finder (v0.99.9-RC3+) used for halo centers, paired with strict spherical overdensity $M_{200b}$ masses.[^raw]
- [CAMB](../entities/camb.md) — Used to compute the $z = 0$ linear matter power spectrum scaled back to $z = 49$ for `Abacus` initial conditions.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Motivates the fiducial cluster and weak lensing survey specifications ($z = 0.35 - 0.55$, $M_c \approx 2 \times 10^{14}\;h^{-1}\,M_\odot$).[^raw]
- **BOSS CMASS** (`entities/boss-cmass`, candidate) — Motivates the fiducial galaxy HOD parameters ($M_i < -21.6$) and clustering covariance.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Primary survey target for the fiducial cluster weak lensing and clustering forecasts.
- [Planck Collaboration / CMB](../entities/planck.md) — Provides the fiducial flat $\Lambda$CDM cosmological parameters ($\Omega_m = 0.314$, $\sigma_8 = 0.83$).
- [CAMB](../entities/camb.md) — Boltzmann solver used for initial power spectra.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep imaging survey suited for this three-observable method.
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey noted as a source of X-ray selected clusters for optical lensing and cross-correlation follow-up.
- [Subaru Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Deep imaging survey noted for weak lensing and photometric galaxy clustering.
- [Euclid](../entities/euclid.md) — Future space-based imaging survey noted for applicability.
- [WFIRST (Roman)](../entities/wfirst.md) — Future space-based imaging survey noted for applicability.
- **Abacus / AbacusCosmos** (`entities/abacus`, candidate) — N-body simulation code and suite.
- [ROCKSTAR](../entities/rockstar.md) — Halo finder used on simulation snapshots.
- **BOSS CMASS** (`entities/boss-cmass`, candidate) — Spectroscopic galaxy survey motivating the fiducial HOD and galaxy sample.

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Central focus via threshold-selected cluster weak lensing and clustering.
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Primary lensing observable $\Delta\Sigma(r_p)$ across $0.3 - 30.0\;h^{-1}\,\mathrm{Mpc}$.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Modeled via log-normal scatter $\sigma_{\ln M_c}$ at the selection threshold $M_c$.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Example cluster observable $\lambda$ defining the thresholded cluster sample.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Underlies the $n_{\mathrm{gal}}$ integral and small-scale cluster abundance sensitivity.
- [Halo assembly bias](../concepts/assembly-bias.md) — Modeled as galaxy assembly bias via the environmental HOD parameter $Q_{\mathrm{env}}$.
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Discussed as a potential systematic affecting richness, $\Delta\Sigma$, and $w_{p,cg}$ simultaneously.
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Noted as mitigated by fitting full $\Delta\Sigma(r_p)$ profiles rather than a single enclosed mass.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — 7-parameter framework ($n_{\mathrm{gal}}, \sigma_{\log M}, \alpha, M_1/M_{\mathrm{min}}, M_0/M_1, Q_{\mathrm{env}}, \Delta\gamma$) used to forward-model $w_{p,cg}$ and $w_{p,gg}$.

## Limitations & Caveats

- **Idealized survey and systematic modeling:** The Fisher forecasts do not explicitly include observational systematics such as baryonic/AGN feedback on small-scale profiles, shear calibration bias, photometric redshift errors, or cluster miscentering.[^raw]
- **Projection and orientation anisotropies:** Richness-boosting from triaxial halo orientation along the line of sight or projection blending could bias $\Delta\Sigma$ and $w_{p,cg}$ together; while combining them may partially cancel this bias, testing on realistic mock cluster catalogs is left for future work.[^raw]
- **Fixed $\Omega_m$ in baseline forecasts:** Most tabulated constraints fix $\Omega_m$ (with $\Omega_m h^2$ fixed in the simulation grid), whereas freeing $\Omega_m$ shifts the constraint to the $\sigma_8 \Omega_m^{0.1}$ degeneracy direction.[^raw]
- **Concentration-mass resolution limit:** Because `Abacus` halos with fewer than $\sim 1000$ particles lack converged internal concentrations, halo concentrations $c_{\mathrm{vir}}$ are assigned from analytic fits (Correa et al. 2015) rescaled from $M_{200c}$ to $M_{200b}$, with $\Delta\gamma$ absorbing profile uncertainties.[^raw]

## Key Figures

- `combined_forecasts.pdf` — Forecast constraints on $\ln \sigma_8$ as a function of mass threshold $M_c$ for $z = 0.15 - 0.35$, $z = 0.35 - 0.55$, and their combination.[^raw]
- `n_c_deriv_fig.pdf` — Numerical and smoothed derivatives of $w_{p,cg}(r_p)$ and $\Delta\Sigma(r_p)$ with respect to $\sigma_8$, $\sigma_{\ln M_c}$, and mean cluster space density $n_c$.[^raw]
- `fiducial_fig.pdf` — Main fiducial forecast figure summarizing constraints from combinations of $\Delta\Sigma$, $w_{p,cg}$, and $w_{p,gg}$.[^raw]
- `alt_delsig_diag_comparison.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `alt_diag_comparison.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `corr_figure_analytic_vs_numerical.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `cross_corr_fig.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `derivatives.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `fig3.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `galaxy_variations.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `scatter_bias_alt.pdf` — Additional figure in the raw LaTeX source.[^raw]
- `siglnMc_prior_fig_v2.pdf` — Additional figure in the raw LaTeX source.[^raw]

[^raw]: Salcedo, Andrés N. (2020). "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations." 2020MNRAS.491.3061S.
