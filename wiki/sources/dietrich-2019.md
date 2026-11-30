---
type: Source
title: "Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters"
description: "Weak gravitational lensing mass calibration of 32 SPT-SZ clusters using Magellan/Megacam and HST observations to constrain SZE, M_gas, and Y_X mass-observable scaling relations with 5.4%-5.6% systematic mass uncertainty."
tags: ["cluster-cosmology", "weak-lensing", "scaling-relations", "author-selection"]
author_selection: true
aliases: ["2019MNRAS.483.2871D", "1711.05344"]
bibcode: "2019MNRAS.483.2871D"
arxiv: "1711.05344"
doi: "10.1093/mnras/sty3088"
year: 2019
first_author: "Dietrich, J. P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.483.2871D"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.483.2871D"
    title: "Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters"
    author: "human:dietrich"
    last_modified: "2019-01-01T00:00:00Z"
---

# Dietrich (2019): Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters

## Summary

This paper presents a blind weak gravitational lensing mass calibration of 19 intermediate-redshift ($0.29 \leq z \leq 0.61$) galaxy clusters selected from the 2500 sq. deg. SPT-SZ survey and observed with Megacam at the 6.5-m Magellan Clay telescope, combined with existing *Hubble Space Telescope* (HST) weak lensing observations of 13 high-redshift ($0.576 \leq z \leq 1.132$) SPT-SZ clusters and *Chandra* X-ray data for 89 clusters.[^raw] The authors extend the SPT scaling-relation likelihood framework to incorporate weak lensing shear profiles directly, accounting for SZE selection and Eddington bias without relying on cluster number counts for self-calibration.[^raw]

To control weak lensing systematics, the analysis introduces a method for estimating the effective average redshift distribution of background galaxies and calibrates the bias of fitting Navarro-Frenk-White (NFW) profiles to reduced shear using $N$-body simulations.[^raw] The resulting constraints on the mass–SZE ($\zeta$–$M$), mass–$M_\mathrm{gas}$, and mass–$Y_\mathrm{X}$ scaling relations agree with previous external priors and X-ray studies, enabling future SPT-SZ cosmological analyses to replace external mass-calibration priors with an internal calibration derived on the same cluster sample.[^raw]

## Key Claims & Measurements

- **Cluster sample:** 19 SPT-SZ clusters at $0.29 \leq z \leq 0.61$ observed with Magellan/Megacam (5 from High et al. 2012 plus 14 newly observed in $g'$, $r'$, $i'$ for 1200 s, 1800 s, and 2400 s, median $r'$-band seeing $0\farcs79$), combined with 13 HST-observed SPT-SZ clusters at $0.576 \leq z \leq 1.132$ (32 lensing clusters total) and 89 clusters with *Chandra* X-ray data (13/13 HST and 10/19 Megacam clusters).[^raw]
- **Weighted mean Megacam cluster mass:** $M_{500} = (5.96 \pm 0.61) \times 10^{14}\,M_\odot$ for the stack of 19 Megacam clusters, consistent with the gravitational magnification estimate of $M_{500} = (5.37 \pm 1.56) \times 10^{14}\,M_\odot$ from Chiu et al. (2016b).[^raw]
- **Systematic and total mass uncertainty:** The weak lensing systematic error budget is limited to $5.6\%$ in cluster mass at 68% confidence in the abstract (reported as an upper limit of $5.4\%$ in the conclusion), dominated by NFW halo modelling uncertainties, while the total (statistical plus systematic) uncertainty on the mass scale is $\sigma_{M_{200}} = 8.9\%$.[^raw]
- **X-ray scaling relation normalisations:** At $Y_\mathrm{X} = 5 \times 10^{14}\,M_\odot\,\mathrm{keV}$, the recovered $M_{500}$ normalisation is $2.4\%$ higher than Vikhlinin et al. (2009b) and $6.3\%$ lower than de Haan et al. (2016); at $M_\mathrm{gas} = 6 \times 10^{13}\,M_\odot$, the recovered $M_{500}$ normalisation is $4.6\%$ higher than Vikhlinin et al. (2009b), all consistent within $1\sigma$.[^raw]
- **SZE scaling relation consistency:** The weak-lensing-calibrated mass–SZE normalisation agrees with the simulation-based external prior used in the SPT-SZ cosmology analysis of de Haan et al. (2016).[^raw]

## Key Equations & Formalism

- Azimuthally averaged tangential shear profile around the cluster centre:
  $$\gamma_\mathrm{t}(r) = \frac{\langle\Sigma(<r)\rangle - \Sigma(r)}{\Sigma_\mathrm{crit}}$$
  where $\langle\Sigma(<r)\rangle$ is the mean surface mass density inside radius $r$, $\Sigma(r)$ is the surface mass density at $r$, and $\Sigma_\mathrm{crit}$ is the critical surface mass density.[^raw]

- Critical surface mass density:
  $$\Sigma_\mathrm{crit} = \frac{c^2}{4\pi G}\frac{1}{\beta D_\mathrm{l}}$$
  where $\beta = D_\mathrm{ls}/D_\mathrm{s}$ is the lensing efficiency and $D_\mathrm{l}$, $D_\mathrm{s}$, $D_\mathrm{ls}$ are angular diameter distances to the lens, source, and between lens and source.[^raw]

- Reduced gravitational shear observable:
  $$g = \frac{\gamma}{1 - \kappa}$$
  where $\gamma$ is the gravitational shear and $\kappa = \Sigma / \Sigma_\mathrm{crit}$ is the dimensionless convergence.[^raw]

- Debiased SPT detection significance estimator:
  $$\hat{\zeta} = \frac{\sqrt{\xi^2 - 3}}{f_\mathrm{field}}$$
  where $\xi$ is the raw SPT detection signal-to-noise ratio and $f_\mathrm{field}$ corrects for varying depths across the 2500 sq. deg. SPT-SZ survey fields.[^raw]

- Derived $\zeta$–$M_\mathrm{gas}$ scaling relation (at fixed redshift):
  $$\frac{M_\mathrm{gas}}{5 \times 10^{14}\,M_\odot} = A_M \left(\frac{6}{7}\right)^{B_M} \left(\frac{\zeta}{A_\mathrm{SZ}}\right)^{B_M / B_\mathrm{SZ}}$$
  where $A_M$, $B_M$ and $A_\mathrm{SZ}$, $B_\mathrm{SZ}$ are the normalisation and slope parameters of the $M_\mathrm{gas}$–mass and $\zeta$–mass scaling relations, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\Delta$ | Spherical overdensity mass within $r_\Delta$ | $M_\odot$, $\Delta \rho_\mathrm{c}(z)$ |
| $M_{500}$ | Cluster mass within $r_{500}$ | $M_\odot$, $\Delta = 500$ |
| $\gamma_\mathrm{t}(r)$ | Azimuthally averaged tangential shear | dimensionless |
| $\Sigma(r)$ | Projected surface mass density | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $\Sigma_\mathrm{crit}$ | Critical surface mass density | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $\kappa$ | Convergence ($\Sigma / \Sigma_\mathrm{crit}$) | dimensionless |
| $g$ | Reduced shear ($\gamma / (1 - \kappa)$) | dimensionless |
| $\beta$ | Lensing efficiency ($D_\mathrm{ls} / D_\mathrm{s}$) | dimensionless |
| $\xi$ | SPT-SZ detection significance (SNR) | dimensionless |
| $\zeta$ | Debiased SPT SZE detection significance | dimensionless |
| $M_\mathrm{gas}$ | Cluster hot gas mass within $r_{500}$ | $M_\odot$ |
| $Y_\mathrm{X}$ | X-ray Compton-like proxy ($M_\mathrm{gas} T_\mathrm{X}$) | $M_\odot\,\mathrm{keV}$ |

## Data, Mocks & Tools Used

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 2500 sq. deg. SZE cluster catalog ($\xi > 5$, $z > 0.25$ cosmology subset).[^raw]
- **Megacam (Magellan Clay)** (`entities/megacam`, candidate) — $g'$, $r'$, $i'$ ground-based weak lensing imaging for 19 clusters at $0.29 \leq z \leq 0.61$.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based weak lensing data for 13 high-redshift ($0.576 \leq z \leq 1.132$) SPT-SZ clusters imported from Schrabback et al. (2018).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray $M_\mathrm{gas}$ and $Y_\mathrm{X}$ measurements for 89 SPT-SZ clusters.[^raw]
- [2MASS](../entities/2mass.md) — Cross-matched with stellar locus regression for optical photometric calibration.[^raw]
- **COSMOS30+UltraVISTA** (`entities/cosmos30-ultravista`, candidate) — Photo-$z$ catalogue used to estimate the background galaxy redshift distribution.[^raw]
- [Astropy](../entities/astropy.md) and **pyGTC** (`entities/pygtc`, candidate) — Python analysis and posterior contour plotting.[^raw]

## Entities Mentioned

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary cluster survey (2500 sq. deg., 95/150/220 GHz).
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-redshift weak lensing subsample (13 clusters).
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up for 89 clusters.
- [Dark Energy Survey (DES)](../entities/des.md) — Future wide-field weak lensing combination with SPT-SZ.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation imaging survey requiring stricter systematic control.
- [SPTpol](../entities/sptpol.md) — Expanded SZE cluster sample for future joint analyses.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Mass calibration of the cluster mass function to break geometric probe degeneracies.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint SZE, X-ray ($M_\mathrm{gas}$, $Y_\mathrm{X}$), and weak lensing mass calibration.
- [Mass-Observable / Richness-Mass Scaling Relation](../concepts/mass-richness-relation.md) — Calibration of $\zeta$–$M$, $M_\mathrm{gas}$–$M$, and $Y_\mathrm{X}$–$M$ normalisations while accounting for Eddington bias.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Tangential and reduced shear profile modelling around cluster centres.
- [Cluster Miscentering](../concepts/miscentering.md) — Contributes to the NFW mass-modelling systematic error budget.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight LSS scatter and exclusion of SPT-CL J0551-5709 from X-ray analysis due to foreground projection with Abell S0552.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used in the likelihood to model SZE selection and Eddington bias without number-count self-calibration.

## Limitations & Caveats

- **Statistical dominance:** With 32 weak-lensing clusters, the mass scale uncertainty ($\sigma_{M_{200}} = 8.9\%$) remains dominated by statistical errors rather than the $\sim 5.4\%\text{--}5.6\%$ systematic budget.[^raw]
- **Unconstrained slopes and evolution:** Avoiding number-count self-calibration prevents constraining scaling-relation slopes ($B_M$, $B_\mathrm{SZ}$) and redshift evolution from the current weak lensing sample alone, requiring informative priors from de Haan et al. (2016).[^raw]
- **NFW modelling systematics:** The systematic error budget is dominated by NFW profile fitting uncertainties, including $N$-body calibration uncertainty, the mass–concentration relation, and the cluster miscentering distribution.[^raw]
- **Projected cluster exclusion:** SPT-CL J0551-5709 is excluded from the *Chandra* X-ray analysis (though retained in weak lensing) because it is a line-of-sight projection with Abell S0552 at $z = 0.09$.[^raw]

## Key Figures

- `SPT-CLJ0234-5831_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0234-5831.[^raw]
- `SPT-CLJ0234-5831_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0234-5831.[^raw]
- `SPT-CLJ0240-5946_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0240-5946.[^raw]
- `SPT-CLJ0240-5946_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0240-5946.[^raw]
- `SPT-CLJ0254-5857_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0254-5857.[^raw]
- `SPT-CLJ0254-5857_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0254-5857.[^raw]
- `SPT-CLJ0307-6225_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0307-6225.[^raw]
- `SPT-CLJ0307-6225_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0307-6225.[^raw]
- `SPT-CLJ0317-5935_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0317-5935.[^raw]
- `SPT-CLJ0317-5935_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0317-5935.[^raw]
- `SPT-CLJ0346-5438_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0346-5439.[^raw]
- `SPT-CLJ0346-5439_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0346-5439.[^raw]
- `SPT-CLJ0348-4514_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0348-4515.[^raw]
- `SPT-CLJ0348-4515_nfw_fit.pdf` — Tangential/reduced shear profile and NFW fit for SPT-CL J0348-4515.[^raw]
- `SPT-CLJ0426-5455_kappa.pdf` — Weak lensing convergence ($\kappa$) map for SPT-CL J0426-5455.[^raw]

[^raw]: Dietrich, J. P. (2019). "Sunyaev-Zel'dovich effect and X-ray scaling relations from weak lensing mass calibration of 32 South Pole Telescope selected galaxy clusters." 2019MNRAS.483.2871D.
