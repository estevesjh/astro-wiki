---
type: Source
title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
description: "First direct observational constraint of the projection-induced anisotropic 2-halo clustering boost ($\alpha \approx 20\%$) in SDSS redMaPPer clusters using the line-of-sight integration depth dependence of cluster-galaxy cross-correlations."
tags: ["cluster-cosmology", "projection-effects", "optical-selection-bias", "author-selection"]
author_selection: true
aliases: ["Sunayama2022", "2023MNRAS.521.5064S", "2205.03233"]
bibcode: "2023MNRAS.521.5064S"
arxiv: "2205.03233"
doi: "10.1093/mnras/stad786"
year: 2023
first_author: "Sunayama, Tomomi"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.521.5064S"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.521.5064S"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama"
    last_modified: "2023-01-01T00:00:00Z"
---

# Sunayama (2023): Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters

## Summary

Optically selected galaxy clusters suffer from [Projection Effects](../concepts/projection-effects.md) when interloper galaxies along the line of sight (LOS) are misidentified as cluster members due to photometric redshift uncertainties.[^raw] Beyond altering the [Mass-Richness Relation](../concepts/mass-richness-relation.md), this preferential selection of filaments aligned along the LOS induces an anisotropic [Optical Selection Bias](../concepts/optical-selection-bias.md) that boosts large-scale clustering and weak-lensing amplitudes by $\sim 20\text{--}30\%$ relative to isotropic halos of the same mass.[^raw] Because stacked weak lensing alone cannot easily break the degeneracy between this 2-halo boost and the mean cluster mass or cosmological parameters ($S_8, \Omega_{\rm m}$), this paper introduces a cosmology-independent method to measure the boost directly from the ratio of projected cluster–galaxy cross-correlations $w_{p,\mathrm{cg}}(R, \pi_{\max})$ to galaxy auto-correlations $w_{p,\mathrm{gg}}(R, \pi_{\max})$ as a function of the LOS integration limit $\pi_{\max}$.[^raw]

The method models the anisotropic boost $\alpha_0(\pi_{\max}, d_{\rm proj})$ under two assumptions: it grows linearly with $\pi_{\max}$ as more aligned filamentary structure is enclosed, and it saturates at an asymptotic amplitude $\alpha$ once $\pi_{\max}$ exceeds the cluster finder's projection depth $d_{\rm proj}$.[^raw] Accounting for linear redshift-space distortions (RSD) at finite $\pi_{\max}$, the model is validated against mock cluster catalogs built from 19 $N$-body simulations ($1\,h^{-1}\mathrm{Gpc}$ boxes) populated with Halo Occupation Distribution (HOD) galaxies, recovering unbiased constraints on $\alpha$ that decrease with increasing richness $\lambda$.[^raw]

Applying this estimator to 8,648 spectroscopic [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters ($0.1 \le z \le 0.33$, $20 \le \lambda \le 200$) cross-correlated with BOSS DR12 LOWZ spectroscopic galaxies over $10\,h^{-1}\mathrm{Mpc} \le R \le 42\,h^{-1}\mathrm{Mpc}$, the analysis measures a boost of $\alpha \approx 20\%$ across richness bins, except for $30 \le \lambda \le 40$ where an unexpectedly large boost of $\alpha = 55 \pm 15\%$ is found.[^raw] This provides the first direct observational constraint on the projection-induced anisotropic boost independent of full cluster-cosmology fits.[^raw]

## Key Claims & Measurements

- **Mock Validation of Saturation & Unbiased $\alpha$:** In mock catalogs with $d_{\rm proj} = 30, 60,$ and $120\,h^{-1}\mathrm{Mpc}$, the clustering ratio $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$ grows with $\pi_{\max}$ and flattens once $\pi_{\max} > d_{\rm proj}$, and MCMC fits recover unbiased $\alpha$ values that decrease monotonically with richness $\lambda$.[^raw]
- **SDSS Fiducial Richness Bin ($20 \le \lambda \le 30$):** Using 8,648 spectroscopic [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters ($81.5\%$ of the photometric sample at $0.1 \le z \le 0.33$) and DR12 LOWZ galaxies across $\pi_{\max} = 30, 60, 90, 120, 150\,h^{-1}\mathrm{Mpc}$ ($10 \le R \le 42\,h^{-1}\mathrm{Mpc}$), the anisotropic boost is constrained to $\alpha = 18.4 \pm 8.6\%$.[^raw]
- **Projection Length Constraint:** The LOS projection depth in [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) ($20 \le \lambda \le 30$) is constrained to $d_{\rm proj} = 136\,h^{-1}\mathrm{Mpc}$ (with a lower $1\sigma$ uncertainty $\Delta d_{\rm proj} \approx 30\,h^{-1}\mathrm{Mpc}$ and posterior truncated at $150\,h^{-1}\mathrm{Mpc}$), yielding an overall constraint $d_{\rm proj} \ge 100\,h^{-1}\mathrm{Mpc}$.[^raw]
- **Richness Dependence in Data:** Unlike the monotonically decreasing trend in mocks, the observed boost remains roughly constant at $\alpha \sim 20\%$ across richness bins, except in the $30 \le \lambda \le 40$ bin where $\alpha = 55 \pm 15\%$.[^raw]
- **Scale-Dependence Anomaly in $30 \le \lambda \le 40$:** For $30 \le \lambda \le 40$, the measured $w_{p,\mathrm{cg}}(R)/w_{p,\mathrm{gg}}(R)$ increases with $R$ for $\pi_{\max} > 30\,h^{-1}\mathrm{Mpc}$, opposite to the RSD prediction, causing a poor model fit whose origin is left for future work.[^raw]

## Key Equations & Formalism

- **Projected Cluster–Galaxy Cross-Correlation:**
  $$w_{p,\mathrm{cg}}(R, \pi_{\max}) = 2 \int_{0}^{\pi_{\max}} \mathrm{d}r_\pi \, \xi_{\mathrm{cg}}(R, r_\pi)$$
  where $R$ is the projected separation, $r_\pi$ (denoted $\pi$) is the LOS separation, $\pi_{\max}$ is the maximum integration depth, and $\xi_{\mathrm{cg}}$ is measured via the Landy–Szalay estimator.[^raw]

- **Piecewise Anisotropic Boost Model:**
  $$\alpha_0(\pi_{\max}, d_{\rm proj}) = \begin{cases} \alpha \left(\dfrac{\pi_{\max}}{d_{\rm proj}}\right), & \pi_{\max} \le d_{\rm proj} \\ \alpha, & \pi_{\max} > d_{\rm proj} \end{cases}$$
  where $\alpha$ is the asymptotic anisotropic boost amplitude and $d_{\rm proj}$ is the cluster finder's LOS projection length.[^raw]

- **Redshift-Space Clustering Ratio:**
  $$\frac{w_{p,\mathrm{cg}}(R, \pi_{\max})}{w_{p,\mathrm{gg}}(R, \pi_{\max})} = \frac{b_c}{b_g} \left[ 1 + \alpha_0(\pi_{\max}, d_{\rm proj}) \right] \mathcal{R}_{\rm RSD}(R, \pi_{\max})$$
  where $b_c$ and $b_g$ are the linear cluster and galaxy biases, and $\mathcal{R}_{\rm RSD}(R, \pi_{\max})$ is the finite-$\pi_{\max}$ Kaiser RSD multipole correction ratio constructed from the $n = 0, 2, 4$ projected correlation multipoles $w_{p,n}(R, \pi_{\max})$ with $\beta_c = f/b_c$ and $\beta_g = f/b_g$.[^raw]

- **redMaPPer Membership Probability and Richness:**
  $$p_{\rm mem} = \frac{\lambda u(x|\lambda)}{\lambda u(x|\lambda) + b(x)}, \qquad \lambda = \sum_{R < R_c(\lambda)} p_{\rm free} p_{\rm mem}(x|\lambda)$$
  where $u(x|\lambda)$ is the truncated projected NFW profile within $R_c(\lambda) = R_0(\lambda/100.0)^\beta$ ($R_0 = 1.0\,h^{-1}\mathrm{Mpc}$, $\beta = 0.2$), $b(x)$ is the constant background contamination, and $p_{\rm free}$ tracks [Percolation](../concepts/percolation.md) across clusters within $|\pi| < d_{\rm proj}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\alpha$ | Asymptotic anisotropic clustering boost parameter | dimensionless (or $\%$) |
| $\alpha_0(\pi_{\max}, d_{\rm proj})$ | Integration-depth-dependent anisotropic boost | dimensionless |
| $d_{\rm proj}$ | Cluster finder line-of-sight projection depth | $h^{-1}\mathrm{Mpc}$ (comoving) |
| $\pi_{\max}$ | Maximum line-of-sight integration scale | $h^{-1}\mathrm{Mpc}$ (comoving) |
| $R$ | Projected transverse separation | $h^{-1}\mathrm{Mpc}$ (comoving) |
| $w_{p,\mathrm{cg}}(R, \pi_{\max})$ | Projected cluster–galaxy cross-correlation function | $h^{-1}\mathrm{Mpc}$ |
| $w_{p,\mathrm{gg}}(R, \pi_{\max})$ | Projected galaxy auto-correlation function | $h^{-1}\mathrm{Mpc}$ |
| $\lambda$ | Cluster optical richness | dimensionless |
| $R_c(\lambda)$ | Richness-dependent cluster aperture radius | $h^{-1}\mathrm{Mpc}$ |
| $b_c, b_g$ | Linear bias of clusters and spectroscopic galaxies | dimensionless |
| $\mathcal{R}_{\rm RSD}(R, \pi_{\max})$ | Finite-$\pi_{\max}$ Kaiser RSD correction ratio | dimensionless |
| $M_{\rm 200m}$ | Spherical halo mass within $200\bar{\rho}_{\rm m0}$ | $h^{-1}M_\odot$ |

## Data, Mocks & Tools Used

- [SDSS](../entities/sdss.md) — DR8 photometric catalog for [redMaPPer](../entities/redmapper.md) v5.10 clusters ($0.1 \le z \le 0.33$, $20 \le \lambda \le 200$, 8,648 clusters with $z_{\rm spec}$) and **BOSS DR12 LOWZ** (`entities/boss-lowz`, candidate) spectroscopic galaxies ($0.1 \le z \le 0.33$) for cross-correlation.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Suite of 19 $N$-body simulations ($2048^3$ particles, $1\,h^{-1}\mathrm{Gpc}$ boxes at $z = 0.251$) run with [Gadget2](../entities/gadget2.md) and [CAMB](../entities/camb.md) under a [Planck](../entities/planck.md) 2015 flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.3156$, $\sigma_8 = 0.831$, $h = 0.672$).[^raw]
- [Rockstar](../entities/rockstar.md) — 6D phase-space halo finder used to identify $M_{\rm 200m} \ge 10^{12}\,h^{-1}M_\odot$ halos for HOD galaxy mocks.[^raw]
- [redMaPPer](../entities/redmapper.md) — Used both for the observed SDSS DR8 v5.10 catalog and as a mock cluster finder with $d_{\rm proj} = 30, 60, 120\,h^{-1}\mathrm{Mpc}$.[^raw]

## Entities Mentioned

- [SDSS](../entities/sdss.md) — Primary observational dataset (DR8 clusters and DR12 LOWZ spectroscopic galaxies).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finding algorithm and SDSS DR8 v5.10 catalog.[^raw]
- [Planck](../entities/planck.md) — Source of the flat $\Lambda$CDM fiducial cosmology used in the $N$-body simulations.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used to compute the linear matter power spectrum for simulation initial conditions.[^raw]
- [DES](../entities/des.md), [Rubin / LSST](../entities/rubin-lsst.md) — Ongoing and future photometric surveys cited as motivating control of optical projection systematics.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Source of the 19 $N$-body simulation boxes and halo catalogs.[^raw]

## Concepts Covered

- [Projection Effects](../concepts/projection-effects.md) — Central systematic studied: LOS interlopers in optical cluster selection.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Anisotropic 2-halo clustering boost $\alpha$ arising from preferential selection of LOS-aligned filaments.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Richness $\lambda$ definition, binning ($20 \le \lambda \le 200$), and richness dependence of $\alpha$.[^raw]
- [Percolation](../concepts/percolation.md) — Iterative membership-probability ($p_{\rm free}$) updating in the mock redMaPPer finder.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Context for how projection alters richness at fixed halo mass and degenerates with 2-halo boost in lensing.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation and consistency comparison against forward-modeled cosmology fits.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Finite-$\pi_{\max}$ Kaiser multipole modeling ($\mathcal{R}_{\rm RSD}$) of $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Central/satellite prescription used to populate mock red-sequence and LOWZ galaxies.[^raw]

## Limitations & Caveats

- **Spectroscopic Cluster Subsample:** The observational measurement is restricted to [redMaPPer](../entities/redmapper.md) clusters with spectroscopic redshifts ($81.5\%$ of the photometric sample) because photometric redshift uncertainties dilute the $\pi_{\max}$ dependence of $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$.[^raw]
- **Unexplained $30 \le \lambda \le 40$ Anomaly:** In the $30 \le \lambda \le 40$ bin, the measured clustering ratio increases with $R$ at large $\pi_{\max}$, contradicting the RSD model and yielding an anomalously high $\alpha = 55 \pm 15\%$ with a poor fit.[^raw]
- **Scale-Dependence Discrepancy:** Mock ratios exhibit stronger large-scale suppression than predicted by linear RSD (possibly from unmodeled tidal-field correlations), whereas SDSS data show little or opposite scale dependence.[^raw]
- **Posterior Truncation on $d_{\rm proj}$:** Because $\pi_{\max}$ is evaluated up to $150\,h^{-1}\mathrm{Mpc}$, the $d_{\rm proj}$ posterior is truncated at the upper end ($150\,h^{-1}\mathrm{Mpc}$), and mock validation indicates the accuracy of $d_{\rm proj}$ recovery is limited.[^raw]
- **Mock Simplifications:** Mock central galaxies have zero off-centering and the finder models photo-$z$ uncertainty as a sharp top-hat cylinder $|\pi| < d_{\rm proj}$.[^raw]

## Key Figures

- `boost_dproj.pdf` / `boost_dproj.png` — Clustering ratio $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$ versus $\pi_{\max}$ in mocks for varying $d_{\rm proj}$, illustrating linear growth and saturation.[^raw]
- `pred_l20to30_dproj30.pdf`, `pred_l20to30_dproj60.pdf`, `pred_l20to30_dproj120.pdf` — Mock clustering ratios and model predictions for $20 \le \lambda \le 30$ across $d_{\rm proj} = 30, 60, 120\,h^{-1}\mathrm{Mpc}$.[^raw]
- `mcmc_post_s_l20to30_pca.pdf`, `mcmc_post_s_l30to40_pca.pdf` — Redshift-space mock MCMC posterior distributions for $\alpha$, $b_c$, $b_g$, and $d_{\rm proj}$ in $20 \le \lambda \le 30$ and $30 \le \lambda \le 40$.[^raw]
- `check_post_s_l20to30_pca.pdf`, `check_post_s_l30to40_pca.pdf` — Comparison of mock $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$ measurements against best-fit model curves for $\pi_{\max} = 30\text{--}150\,h^{-1}\mathrm{Mpc}$.[^raw]
- `alphas_post_s_pca.pdf` — Best-fit anisotropic boost $\alpha$ as a function of richness $\lambda$ in simulation mocks.[^raw]
- `mcmc_obs_l20to30_s_pca_hartlap.pdf`, `mcmc_obs_l30to40_s_pca_hartlap.pdf` — Observational MCMC posteriors (with Hartlap-corrected jackknife covariance) for SDSS DR8 [redMaPPer](../entities/redmapper.md) clusters in $20 \le \lambda \le 30$ and $30 \le \lambda \le 40$.[^raw]
- `check_obs_l20to30_pca_hartlap.pdf`, `check_obs_l30to40_pca_hartlap.pdf` — SDSS DR8 [redMaPPer](../entities/redmapper.md) $\times$ LOWZ clustering ratios compared to best-fit models for $20 \le \lambda \le 30$ and $30 \le \lambda \le 40$.[^raw]
- `alphas_obs_pca_hartlap.pdf` — Observed best-fit $\alpha$ as a function of richness $\lambda$ in SDSS, showing $\sim 20\%$ across bins except $55 \pm 15\%$ at $30 \le \lambda \le 40$.[^raw]

[^raw]: Sunayama, Tomomi (2023). "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters." 2023MNRAS.521.5064S.
