---
type: Source
title: "Clusters have edges: the projected phase-space structure of SDSS redMaPPer clusters"
description: "Identifies a sharp edge radius at R_t ≈ 2.2 R_λ in the projected phase-space distribution of SDSS redMaPPer clusters, separating orbiting and infalling galaxy populations."
tags: ["cluster-cosmology", "splashback-radius", "phase-space"]
aliases: ["2020MNRAS.499.1291T", "2003.11555"]
bibcode: "2020MNRAS.499.1291T"
arxiv: "2003.11555"
doi: "10.48550/arXiv.2003.11555"
year: 2020
first_author: "Tomooka, Paxton"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.499.1291T"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.499.1291T"
    title: "Clusters have edges: the projected phase-space structure of SDSS redMaPPer clusters"
    author: "human:tomooka"
    last_modified: "2020-01-01T00:00:00Z"
---

# Tomooka (2020): Clusters have edges: the projected phase-space structure of SDSS redMaPPer clusters

## Summary
This paper investigates the projected phase-space structure of galaxies in the vicinity of [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) galaxy clusters by stacking line-of-sight velocity histograms in narrow radial bins out to $5 R_\lambda$.[^raw] Modeling the velocity distribution first as a two-component mixture—galaxies dynamically associated with the cluster and random line-of-sight projections—reveals a sharp transition ("knee") at a characteristic radius $R_t \approx 2.2 R_\lambda$ in both the dynamically associated galaxy fraction $f_{\rm da}(R)$ and the velocity dispersion $\sigma_{\rm da}(R)$, beyond which $\sigma_{\rm da}$ remains approximately constant.[^raw]

To explain this feature physically, the authors introduce a three-population model splitting the dynamically associated galaxies into an orbiting halo component (whose velocity dispersion decreases with radius and vanishes for $R \geq R_t$) and an infalling component (with radius-independent velocity dispersion), alongside the unassociated line-of-sight background.[^raw] In this picture, $R_t$ represents a true physical cluster edge beyond which no orbiting galaxies exist, providing a dynamical counterpart to the [Splashback Radius](../concepts/splashback-radius.md) that is explored further in simulations in a companion paper (Aung et al. 2020).[^raw]

## Key Claims & Measurements
- **Sample construction:** Cross-matching the [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) v5.10 catalog ($\lambda \geq 20$, $\sim 27\text{k}$ clusters) with SDSS DR14 spectroscopy ($\sim 2.6\text{M}$ galaxies over $\approx 10{,}000\ \deg^2$) yields $\sim 17\text{k}$ clusters with spectroscopic central galaxies (discarding $0.03\%$ with $|\Delta z| \geq 0.03$ within a $2\text{ arcsec}$ aperture).[^raw]
- **Volume-limited cluster sample:** Restricting to $z \in [0.1, 0.3]$ leaves $5{,}015$ clusters, yielding $\sim 87\text{k}$ central–satellite pairs within $R \in [0.05\ h^{-1}\text{Mpc}, 5 R_\lambda]$ after applying the velocity cut $|v| \leq (3000\ \text{km/s})(\lambda/20)^{0.45}$ and discarding $2.2\%$ of pairs with DR14 redshift error $> 10^{-4}$.[^raw]
- **Pivot values:** The central–satellite pair sample has median redshift $z_{\rm p} = 0.172$ and median richness $\lambda_{\rm p} = 32.192$.[^raw]
- **Edge radius detection:** Both the dynamically associated fraction $f_{\rm da}$ and velocity dispersion $\sigma_{\rm da}$ exhibit a sharp transition at the edge radius $R_t / R_\lambda \approx 2.2$, with $\sigma_{\rm da}$ becoming approximately constant for $R > R_t$.[^raw]
- **Three-population decomposition:** The velocity distribution is modeled across all radial bins ($R/R_\lambda \in (0.0, 0.2], \dots, (4.8, 5.0]$) as orbiting galaxies (present only at $R \leq R_t$), infalling galaxies, and uncorrelated line-of-sight projections, with clusters self-similar in $R/R_t$.[^raw]
- **Line-of-sight richness scaling:** The line-of-sight component exhibits a richness scaling of $\alpha_{\rm los} \approx 0.5$ at high statistical significance, potentially reflecting photometric selection effects.[^raw]
- **Richness-bin consistency:** Repeating the fits in four richness bins ($\lambda \in [20, 30), [30, 50), [50, 80), [80, 120)$) with shape and scaling parameters fixed shows reasonable agreement with the global fit, with a hint of a steeper $R_t$–$\lambda$ slope at low richness.[^raw]
- **Assumed cosmology:** All cosmology-dependent quantities use a flat $\Lambda$CDM model with $\Omega_{\rm m} = 0.3$ and $H_0 = 100h\ \text{km/s/Mpc}$.[^raw]

## Key Equations & Formalism
- **redMaPPer cluster radius:**
  $$R_\lambda = (1\ h^{-1}\text{Mpc}) \left( \frac{\lambda}{100} \right)^{0.2}$$
  where $\lambda$ is the optical cluster richness.[^raw]

- **Relative line-of-sight velocity:**
  $$v = c \frac{z_{\rm sat} - z_{\rm cen}}{1 + z_{\rm cen}}$$
  where $z_{\rm sat}$ and $z_{\rm cen}$ are the spectroscopic redshifts of the satellite and central galaxy, respectively.[^raw]

- **Three-population per-pair likelihood:**
  $$\mathcal{L}_i = f_{\rm da} \left[ f_{\rm orb} G(v_i \mid \sigma_{\rm orb}) + (1 - f_{\rm orb}) G(v_i \mid \sigma_{\rm inf}) \right] + (1 - f_{\rm da}) G(v_i \mid \sigma_{\rm los})$$
  where $f_{\rm da}(R)$ is the dynamically associated fraction, $f_{\rm orb}(R)$ is the fraction of dynamically associated galaxies that are orbiting (with $f_{\rm orb}(R) = 0$ for $R \geq R_t$), and $G(v_i \mid \sigma)$ is a zero-mean Gaussian truncated and renormalized at the velocity cut.[^raw]

- **Richness and redshift scaling of velocity dispersions:**
  $$\sigma_{\rm comp}(\lambda, z_{\rm cen}) = \sigma_{p,\rm comp} \left( \frac{1 + z_{\rm cen}}{1 + z_{\rm p}} \right)^{\beta_{\rm comp}} \left( \frac{\lambda}{\lambda_{\rm p}} \right)^{\alpha_{\rm comp}}$$
  applied to $\text{comp} \in \{\text{orb}, \text{inf}, \text{los}\}$ (and analogously for $\sigma_{\rm da}$ in the two-population model), where only $\sigma_{\rm orb}$ also varies with radius.[^raw]

- **Combined dynamically associated velocity dispersion:**
  $$\sigma_{\rm da}^2 = f_{\rm orb} \sigma_{\rm orb}^2 + (1 - f_{\rm orb}) \sigma_{\rm inf}^2$$
  relating the effective dynamically associated dispersion to the orbiting and infalling components.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $R_\lambda$ | redMaPPer cluster radius | $h^{-1}\ \text{Mpc}$ |
| $R_t$ | Cluster edge radius where orbiting galaxies vanish | $h^{-1}\ \text{Mpc}$ or $R_\lambda$ |
| $v$ | Line-of-sight velocity relative to the central galaxy | $\text{km/s}$ |
| $z_{\rm cen}, z_{\rm sat}$ | Spectroscopic redshifts of central and satellite galaxies | dimensionless |
| $z_{\rm p}, \lambda_{\rm p}$ | Pivot redshift ($0.172$) and pivot richness ($32.192$) | dimensionless |
| $f_{\rm da}(R)$ | Fraction of galaxies dynamically associated with the cluster | dimensionless |
| $f_{\rm orb}(R)$ | Fraction of dynamically associated galaxies in the orbiting component | dimensionless |
| $\sigma_{\rm da}$ | Velocity dispersion of dynamically associated galaxies | $\text{km/s}$ |
| $\sigma_{\rm orb}$ | Velocity dispersion of orbiting cluster galaxies | $\text{km/s}$ |
| $\sigma_{\rm inf}$ | Velocity dispersion of infalling galaxies | $\text{km/s}$ |
| $\sigma_{\rm los}$ | Velocity dispersion of unassociated line-of-sight projections | $\text{km/s}$ |
| $\alpha, \beta$ | Richness and $(1+z)$ power-law scaling exponents of $\sigma$ | dimensionless |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — SDSS DR14 spectroscopic galaxy catalog ($\sim 2.6\text{M}$ galaxies) for central and satellite redshifts, and SDSS DR8 imaging underlying the cluster catalog.[^raw]
- [redMaPPer](../entities/redmapper.md) — SDSS DR8 v5.10 cluster catalog ($\lambda \geq 20$, $z \in [0.1, 0.3]$).[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Source of DR14 spectroscopic redshifts and DR8 cluster imaging.
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder providing the cluster catalog and $R_\lambda$ definition.

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary compared to the dynamical edge radius $R_t$.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used for sample selection, $R_\lambda$ scaling, and velocity dispersion scaling.
- [Projection Effects](../concepts/projection-effects.md) — Uncorrelated line-of-sight galaxy contamination modeled via $\sigma_{\rm los}$ and noted as a systematic for splashback measurements.
- [Miscentering](../concepts/miscentering.md) — Noted as an observational systematic whose impact on $R_t$ requires future study.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Cited as a potential driver of $\alpha_{\rm los} \approx 0.5$ and low-richness trends.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Richness as a cluster mass proxy and potential mass calibration via $\sigma_{\rm orb}$.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for halo boundary definitions and distance-ladder measurements using $\theta_{\rm edge} = R_t / D_A$.

## Limitations & Caveats
- **Photometric depth:** SDSS imaging depth restricts the volume-limited redMaPPer sample to $z \in [0.1, 0.3]$ and $\lambda \geq 20$.[^raw]
- **Blindness to mean infall velocity:** The stacked line-of-sight velocity analysis cannot directly measure the radial infall velocity profile $\langle v_r \mid R \rangle$.[^raw]
- **Unmodeled observational systematics:** Effects of cluster [Miscentering](../concepts/miscentering.md) and [Projection Effects](../concepts/projection-effects.md) on the recovered edge radius $R_t$ are not quantified and are left to future work.[^raw]
- **Richness-binning noise:** Splitting the sample into four richness bins increases noise substantially, requiring radial profile shapes, scaling exponents ($\alpha, \beta$), dispersion ratios, and the radial slope parameter $k$ to be held fixed at global best-fit values.[^raw]
- **Line-of-sight scaling interpretation:** The detected richness dependence $\alpha_{\rm los} \approx 0.5$ of the line-of-sight component lacks a clear physical interpretation beyond possible photometric selection effects.[^raw]

## Key Figures
- `two_population_histograms.png` — Rescaled line-of-sight velocity histograms in three radial bins decomposed into dynamically associated galaxies and random line-of-sight projections.[^raw]
- `fbound_x.png` — Radial profile of the dynamically associated fraction $f_{\rm da}(R/R_\lambda)$ showing the knee at $R_t / R_\lambda \approx 2.2$ and the 68% posterior band from the three-population model.[^raw]
- `sigmap_x.png` — Radial profile of the dynamically associated velocity dispersion $\sigma_{\rm da}(R/R_\lambda)$ flattening to a constant beyond $R_t / R_\lambda \approx 2.2$.[^raw]
- `vir_by_richness.png` — Orbiting velocity dispersion $\sigma_{\rm orb}$ evaluated across four richness bins compared against the global fit 68% confidence region.[^raw]
- `rt_by_richness.png` — Edge radius $R_t$ evaluated across four richness bins compared against the global fit 68% confidence region.[^raw]
- Additional figures extracted in the raw directory: `final_histograms.png`, `fractions_rrt.png`, `sigmas_rrt.png`, `alpha_corner.png`, `amplitude_corner.png`, `fraction_corner.png`.[^raw]

[^raw]: Tomooka, Paxton (2020). "Clusters have edges: the projected phase-space structure of SDSS redMaPPer clusters." 2020MNRAS.499.1291T.
