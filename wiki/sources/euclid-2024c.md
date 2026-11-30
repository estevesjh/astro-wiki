---
type: Source
title: "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies"
description: "Calibration of a semi-analytical halo linear bias model based on peak-background split and fixed-and-paired N-body simulations for Euclid galaxy cluster counts and clustering in Λ(ν)CDM cosmologies."
tags: ["cluster-cosmology", "halo-bias", "n-body-simulations", "author-selection"]
author_selection: true
aliases: ["2024A&A...691A..62E", "2409.01877"]
bibcode: "2024A&A...691A..62E"
arxiv: "2409.01877"
doi: "10.1051/0004-6361/202451230"
year: 2024
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...691A..62E"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...691A..62E"
    title: "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies"
    author: "human:euclid"
    last_modified: "2024-01-01T00:00:00Z"
---

# Euclid Collaboration (2024): Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies

## Summary
This paper presents a calibrated semi-analytical model for the halo linear bias (HB) designed for the joint cosmological analysis of galaxy cluster number counts and cluster clustering in the Euclid survey.[^raw] Starting from the peak-background split (PBS) prescription built upon the Euclid halo mass function (HMF) calibration, the authors introduce a parametric correction calibrated against a homogeneous suite of $N$-body simulations spanning both $\Lambda$CDM cosmologies and $\Lambda(\nu)$CDM cosmologies with varying neutrino mass sums.[^raw]

The simulations employ fixed and paired initial conditions to suppress cosmic variance, and the HB is measured from the ratio of the halo-matter cross-power spectrum.[^raw] Measurement covariances are modeled using 200 mock catalogs of the Euclid cluster survey generated with the Lagrangian Perturbation Theory (LPT) code PINOCCHIO, incorporating both a shot-noise contribution and a variance-suppression term from the fixed initial conditions.[^raw]

The resulting HB model incorporates dependencies on $\Omega_{\rm m}(z)$, the local slope of the matter power spectrum, and the clustering amplitude $S_8$, achieving sub-2% accuracy across mass, redshift, and cosmological regimes—including massive neutrino cosmologies that were not used in the calibration fit.[^raw] A joint forecast combining cluster number counts, weak lensing masses, and cluster clustering shows that using older HB calibrations (such as Tinker et al. 2010) can introduce significant systematic shifts in cosmological constraints beyond the $0.25\,\sigma$ threshold.[^raw]

## Key Claims & Measurements
- **Calibration accuracy across cosmologies:** The calibrated HB model reproduces simulation measurements to better than $2\%$ across different halo mass and redshift regimes on the reference $C0$ simulations as well as the extreme low- and high-$S_8$ simulations ($C9$ and $C10$), except in unrealistic regimes dominated by sample variance.[^raw]
- **Massive neutrino generalization:** Without recalibrating on massive neutrino runs, the model accurately predicts the HB in $\Lambda(\nu)$CDM cosmologies when neutrinos are treated via the cold dark matter plus baryon matter power spectrum prescription.[^raw]
- **Mock covariance sample:** Bias measurement covariances are modeled using $200$ mock catalogs of the Euclid cluster survey generated with the LPT-based PINOCCHIO code.[^raw]
- **Fixed-and-paired variance & correlation:** Analysis of the halo-matter power spectrum $P_{\rm hm}(k)$ across paired simulations shows significant variance suppression and no significant correlation between paired runs.[^raw]
- **Halo finder robustness:** Comparing Rockstar and SUBFIND halo catalogs shows that while PBS generally underestimates simulation bias at higher redshifts, the impact of the halo finder choice on PBS performance is almost negligible, with the calibrated model inheriting halo-finder dependence only through the HMF.[^raw]
- **Impact on cluster counts covariance:** Relative to Tinker et al. (2010), changing the HB calibration has minimal impact on number counts covariance at low redshift but produces differences of up to $20\%$ at higher redshifts, though shot noise mitigates this effect.[^raw]
- **Cosmological bias in joint clustering + counts:** In a joint analysis of cluster number counts, cluster clustering, and weak lensing masses (with a $1\%$ weak lensing mass error and $68\%$ and $95\%$ confidence contours), differences in the high-redshift two-point correlation function from HB calibration can bias cosmological constraints beyond the $0.25\,\sigma$ systematic threshold.[^raw]

## Key Equations & Formalism
_Note: The explicit numbered equations from the body of the paper (referred to as `Eq.~\eqref{eq:cross_var_2}` and `Eq.~\eqref{eq:biasmodel}` in the conclusions) appear in the truncated middle sections of the provided text and are therefore not reproduced verbatim here._[^raw]

- **Bias measurement covariance parameterization:** The covariance of the HB measurements from $P_{\rm hm}(k)$ in fixed-and-paired simulations is parameterized in `Eq.~\eqref{eq:cross_var_2}` with two parameters: $\alpha$, controlling the shot-noise contribution, and $\beta$, controlling variance suppression due to fixed initial conditions.[^raw]
- **Semi-analytical HB correction (`Eq.~\eqref{eq:biasmodel}`):** Extends the PBS prediction derived from the Euclid HMF using a parametric correction that depends on the background matter density evolution $\Omega_{\rm m}(z)$, the local slope of the matter power spectrum, and the clustering amplitude $S_8$ (with background cosmological evolution playing a larger role in PBS performance than peak height $\nu$ alone).[^raw]
- **Massive neutrino treatment:** In $\Lambda(\nu)$CDM cosmologies, the HB is measured with respect to the matter power spectrum of cold dark matter and baryons only, following the prescription used for the Euclid HMF.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_{\rm hm}(k)$ | Halo-matter cross-power spectrum | $(h^{-1}\,\mathrm{Mpc})^3$ (comoving) |
| $\nu$ | Peak height parameter | dimensionless |
| $\Omega_{\rm m}(z)$ | Matter density parameter as a function of redshift | dimensionless |
| $S_8$ | Matter clustering amplitude parameter | dimensionless |
| $\alpha$ | Shot-noise contribution parameter in the bias measurement covariance | dimensionless |
| $\beta$ | Variance-suppression parameter from fixed initial conditions | dimensionless |
| $\sigma$ | Cosmological parameter uncertainty / confidence threshold | dimensionless |
| $\Lambda(\nu)\mathrm{CDM}$ | Standard cosmological model with cosmological constant, cold dark matter, and massive neutrinos | — |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Target galaxy cluster survey for which the HB model, mock covariances, and cosmological forecasts are built.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — Approximate LPT-based code used to generate 200 mock catalogs of the Euclid cluster survey for covariance modeling.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder used for halo catalog construction and cross-checked against SUBFIND and Comparat et al. (2017).[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo/halo finder compared against Rockstar to test halo-finder sensitivity of the PBS prescription.[^raw]
- [MONOFONIC](../entities/monofonic.md) — Initial-conditions generator acknowledged for supporting the simulation setup.[^raw]
- **PyMC** (`entities/pymc`, candidate) — Probabilistic programming framework acknowledged for Bayesian inference / parameter calibration.[^raw]
- **CCToolkit** (`entities/cctoolkit`, candidate) — Public Python repository implementing the calibrated HB model alongside the Euclid HMF and baryonic feedback mass models.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Survey mission motivating the cluster counts and clustering calibration.[^raw]
- **PINOCCHIO** (`entities/pinocchio`, candidate) — LPT mock catalog generator.[^raw]
- [Rockstar](../entities/rockstar.md) — Halo finder.[^raw]
- [SUBFIND](../entities/subfind.md) — Halo finder.[^raw]
- [MONOFONIC](../entities/monofonic.md) — Initial conditions code.[^raw]
- **PyMC** (`entities/pymc`, candidate) — Bayesian inference library.[^raw]
- **CCToolkit** (`entities/cctoolkit`, candidate) — Software package hosting the calibrated model.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint cosmological inference from galaxy cluster number counts, cluster clustering, and weak lensing mass calibration.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Base Euclid HMF calibration from which the PBS linear bias prediction and halo-finder dependence are derived.[^raw]
- [Halo Model](../concepts/halo-model.md) — Large-scale halo clustering and halo-matter cross-spectrum framework.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — Role of the clustering amplitude $S_8$ in governing PBS performance and cosmological posteriors.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Highlighted in conclusions as a key observational challenge for connecting simulation halos to survey clusters.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Highlighted in conclusions as a key observational systematic for future cluster cosmology work.[^raw]
- **Halo Linear Bias** (`concepts/halo-linear-bias`, candidate) — Primary physical quantity calibrated across $\Lambda$CDM and $\Lambda(\nu)$CDM cosmologies.[^raw]
- **Peak-Background Split** (`concepts/peak-background-split`, candidate) — Analytical baseline formalism extended by the paper's parametric cosmological correction.[^raw]

## Limitations & Caveats
- The model calibration did not include massive neutrino simulations directly, relying instead on the cold dark matter plus baryon matter power spectrum prescription to generalize to $\Lambda(\nu)$CDM.[^raw]
- Deviations exceeding the $2\%$ accuracy target can occur in unrealistic mass/redshift regimes heavily affected by sample variance.[^raw]
- The calibration applies to dark-matter halos in $N$-body simulations within $\Lambda(\nu)$CDM; extending precision beyond $\Lambda(\nu)$CDM and quantifying observational mapping systematics (projection effects and the mass-observable relation) remain open challenges for future work.[^raw]

## Key Figures
- `fixed_paired_chain.png` — Constraints on the parameters ($\alpha$ and $\beta$) describing the variance in the halo-matter power spectrum $P_{\rm hm}(k)$ for fixed-and-paired simulations.[^raw]
- `fixed_paired_corr.pdf` — Measurement of the correlation of $P_{\rm hm}(k)$ between paired simulations, showing no significant correlation.[^raw]
- `fixed_paired_var.pdf` — Variance characterization of $P_{\rm hm}(k)$ in fixed-and-paired simulations.[^raw]
- `pbs_hf.pdf` — Comparison of the PBS prescription performance for Rockstar versus SUBFIND halo finders across redshift.[^raw]
- `modeling.pdf` — Cosmological dependence of PBS performance motivating the refined parametric correction.[^raw]
- `cal.png` — Best-fit calibration of the semi-analytical HB model parameters.[^raw]
- `bias-C0-2.pdf` — Prediction performance of the calibrated HB model on the reference $C0$ simulations.[^raw]
- `bias-C9-C10-2.pdf` — Prediction performance of the calibrated HB model on the extreme low- and high-$S_8$ simulations ($C9$ and $C10$).[^raw]
- `bias-C0-nus-2.pdf` — Prediction performance of the calibrated HB model in $\Lambda(\nu)$CDM cosmologies with massive neutrinos.[^raw]
- `comp.pdf` — Comparison of the calibrated HB model against literature models (Cole & Kaiser 1989, Sheth & Tormen 1999, Tinker et al. 2010, Comparat et al. 2017).[^raw]
- `cosmo_covdiff.png` — Comparison of cluster number counts (left) and cluster clustering (center and right, low and high redshift blocks) covariance matrices between Tinker et al. (2010) and this work's calibrated bias.[^raw]
- `cosmo_NC_M_CL_1percent.png` — Parameter posteriors at $68\%$ and $95\%$ confidence levels from number counts, weak lensing masses ($1\%$ mass error), and cluster clustering comparing this work's HB (cyan) against Tinker et al. (2010) (orange).[^raw]

[^raw]: Euclid Collaboration (2024). "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies." 2024A&A...691A..62E.
