---
type: Source
title: "Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning"
description: "Introduces a fast, cosmology-generalizable XGBoost decision-tree classifier using six phase-space variables at two snapshots to separate orbiting and infalling dark matter particles with 97% accuracy relative to full-trajectory tracking."
tags: ["halo-structure", "machine-learning", "simulations"]
aliases: ["2025ApJ...995..102V", "2506.09146"]
bibcode: "2025ApJ...995..102V"
arxiv: "2506.09146"
doi: "10.48550/arXiv.2506.09146"
year: 2025
first_author: "Vladimir, Ze'ev"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...995..102V"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...995..102V"
    title: "Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning"
    author: "human:vladimir"
    last_modified: "2025-01-01T00:00:00Z"
---

# Vladimir (2025): Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning

## Summary

Spherical overdensity (SO) halo definitions introduce artifacts such as backsplash subhalos, pseudo-evolution of halo radii and masses, and unphysical breaks in halo models of the large-scale matter distribution.[^raw] Defining a dark matter halo physically as the collection of particles orbiting within its potential well—separated from infalling particles by a first pericentric passage—avoids sharp radial boundaries, but full-trajectory algorithms such as SPARTA are computationally expensive and require densely stored simulation snapshots.[^raw]

Vladimir et al. (2025) train a supervised gradient-boosted decision tree classifier (**XGBoost**) on $1.82 \times 10^9$ particles within $4 R_{\rm 200m}$ of host halos in the *Erebos* $N$-body simulation suite (WMAP7 cosmology), using SPARTA trajectory-based labels (augmented by a $1.5\,V_{\rm 200m}$ pericenter velocity cap) as ground truth.[^raw] The classifier requires only six normalized phase-space inputs—radius, radial velocity, and tangential velocity ($r/R_{\rm 200m}$, $v_{\rm r}/V_{\rm 200m}$, $v_{\rm t}/V_{\rm 200m}$) at a present snapshot ($z = 0.031$) and a single past snapshot separated by $1.0$ dynamical time ($z = 0.567$).[^raw]

The model reproduces SPARTA classifications for $97\%$ of particles and recovers stacked orbiting and infalling density profiles to within $5\%$ out to $R_{\rm 200m}$ across halo masses.[^raw] Unlike single-snapshot kinetic-energy cuts, the two-epoch model generalizes without retraining to out-of-sample simulations with a *Planck*-like cosmology and captures the peak-height (accretion-rate) dependence of the orbiting profile outskirts.[^raw] The trained model and training code are publicly released as **ATHENA**.[^raw]

## Key Claims & Measurements

- **Overall classification accuracy:** The two-snapshot XGBoost classifier matches SPARTA's orbiting vs. infalling labels for $97\%$ of dark matter particles in the test set.[^raw]
- **Stacked density profile accuracy:** The model reproduces stacked orbiting density profiles across halo peak heights to within $5\%$ out to $R_{\rm 200m}$.[^raw]
- **Optimal snapshot separation:** Testing separations of $0.5$, $0.75$, $1$, and $2$ dynamical times ($t_{\rm dyn}$) shows best performance at $1.0\,t_{\rm dyn}$ ($z = 0.031$ and $z = 0.567$); using no past snapshot degrades performance, while multiple past snapshots provide negligible improvement.[^raw]
- **Model architecture & imbalance weighting:** The ensemble uses $100$ decision trees with a maximum depth (splits) of $4$, learning rate $0.3$, subsample rate $0.5$, binary logistic loss, and a scaled position weight of $1.90$ (the ratio of infalling to orbiting particles) to balance classes.[^raw]
- **Training sample & volume equalization:** Constructed from six WMAP7 *Erebos* $1024^3$-particle boxes (L0063 to L2000, $63\text{--}2000\text{ Mpc}$), restricted to host halos with $\ge 200$ particles within $4 R_{\rm 200m}$, subsampled so each box contributes roughly equally (avoiding the $\sim 11\times$ particle over-representation in L0063), with $75\%$ of halos ($1.82 \times 10^9$ particles) used for training.[^raw]
- **Orbiting particles outside $R_{\rm 200m}$:** In the illustrative Bolshoi L0063 halo slice, $18.5\%$ of SPARTA-classified orbiting particles lie outside $R_{\rm 200m}$.[^raw]
- **Feature importance:** Feature-importance analysis shows that particle radii at both snapshots are the most important inputs, followed by radial velocities.[^raw]
- **Cosmology generalization & comparison to kinetic-energy cuts:** The two-snapshot model generalizes from WMAP7 ($\Omega_{\rm m} = 0.27$, $\sigma_8 = 0.82$) to *Planck*-like simulations ($\Omega_{\rm m} = 0.32$, $\sigma_8 = 0.834$) without recalibration, whereas single-snapshot classifiers—including a single-snapshot ML model and the OASIS linear kinetic-energy cut (which sets all $R \ge 2 R_{\rm 200m}$ particles as infalling and scales linearly with $\Omega_{\rm m}$)—fail to generalize across cosmologies and miss the peak-height-dependent outer truncation of orbiting profiles.[^raw]

## Key Equations & Formalism

- **Circular velocity scale at $R_{\rm 200m}$** (used to normalize velocities and cap pericenter velocities at $1.5\,V_{\rm 200m}$):
  $$V_{\rm 200m} = \sqrt{\frac{G M_{\rm 200m}}{R_{\rm 200m}}}$$
  where $G$ is the gravitational constant and $M_{\rm 200m}$ is the halo mass enclosed within $R_{\rm 200m}$.[^raw]
- **SPARTA pericenter angular criterion** (enforced at the snapshot before or after radial velocity switches from negative to positive):
  $$\phi(t) = \hat{\mathbf{r}}(t) \cdot \hat{\mathbf{r}}(t_{\rm ini}) < 0.5$$
  where $\hat{\mathbf{r}}(t)$ is the unit position vector relative to the halo center at time $t$ and $t_{\rm ini}$ is the initial epoch.[^raw]
- **Physical particle velocity and radial/tangential decomposition:**
  $$\vec{v} = \vec{v}_{\rm ptl} - \vec{v}_{\rm halo} + \vec{v}_{\rm hub}, \qquad v_{\rm r} = \vec{v} \cdot \hat{r}, \qquad v_{\rm t} = \sqrt{v^2 - v_{\rm r}^2}$$
  where $\vec{v}_{\rm hub} = H(z)\times r$ is the Hubble flow velocity relative to the halo center.[^raw]
- **Halo dynamical time** (used to set the $1.0\,t_{\rm dyn}$ separation between the two input snapshots):
  $$t_{\rm dyn} = \frac{2 R_{\rm 200m}}{V_{\rm 200m}}$$
  where $R_{\rm 200m}$ and $V_{\rm 200m}$ are evaluated at the primary snapshot.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm 200m}$ | Spherical overdensity radius enclosing $200\times$ mean matter density | $\text{Mpc}$ (or $h^{-1}\text{Mpc}$); normalizing scale for $r$ |
| $M_{\rm 200m}$ | Halo mass enclosed within $R_{\rm 200m}$ | $M_\odot$ (or $h^{-1}M_\odot$) |
| $V_{\rm 200m}$ | Halo circular velocity at $R_{\rm 200m}$ ($\sqrt{G M_{\rm 200m}/R_{\rm 200m}}$) | $\text{km\,s}^{-1}$; normalizing scale for velocities |
| $r$ | Particle radial distance from host halo center | Normalized as $r/R_{\rm 200m}$ |
| $v_{\rm r}$ | Particle physical radial velocity relative to halo center | Normalized as $v_{\rm r}/V_{\rm 200m}$ |
| $v_{\rm t}$ | Particle physical tangential velocity ($\sqrt{v^2 - v_{\rm r}^2}$) | Normalized as $v_{\rm t}/V_{\rm 200m}$ |
| $\vec{v}_{\rm hub}$ | Hubble flow velocity ($H(z)\times r$) | $\text{km\,s}^{-1}$ |
| $t_{\rm dyn}$ | Halo dynamical time ($2 R_{\rm 200m} / V_{\rm 200m}$) | $\text{Gyr}$ (or $H_0^{-1}$); $1.0\,t_{\rm dyn}$ snapshot separation |
| $\phi(t)$ | Cosine of angular separation from initial position ($\hat{\mathbf{r}}(t)\cdot\hat{\mathbf{r}}(t_{\rm ini})$) | dimensionless; $< 0.5$ required for pericenter |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless ($0.27$ WMAP7; $0.32$ *Planck*) |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\text{Mpc}$ | dimensionless ($0.82$ WMAP7; $0.834$ *Planck*) |

## Data, Mocks & Tools Used

- **Erebos** (`entities/erebos`, candidate) — Suite of $1024^3$-particle $\Lambda$CDM $N$-body simulations used for training and testing (six WMAP7 boxes L0063–L2000 and three *Planck*-like boxes L0125, L0250, L0500).[^raw]
- [SPARTA](../entities/sparta.md) — Full-trajectory orbital tracking framework used to generate fiducial orbiting and infalling particle labels.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder used to identify halos in all *Erebos* snapshots.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Merger-tree code used to link halos across snapshots.[^raw]
- **XGBoost** (`entities/xgboost`, candidate) — Gradient-boosted decision tree library used to train the binary particle classifier.[^raw]
- **SHAP** (`entities/shap`, candidate) — Explainable AI library used to quantify input feature importance.[^raw]
- [Colossus](../entities/colossus.md) — Cosmology and halo toolkit used in the analysis.[^raw]
- **ATHENA** (`entities/athena`, candidate) — Publicly released codebase and trained XGBoost model from this work.[^raw]

## Entities Mentioned

- **Erebos** (`entities/erebos`, candidate) — Dark-matter-only $N$-body simulation suite.[^raw]
- [Bolshoi](../entities/bolshoi.md) — Reference WMAP7 cosmology simulation; L0063 halo slice shown in Figure 1.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 cosmological parameters used for the *Erebos* training boxes.[^raw]
- [Planck](../entities/planck.md) — *Planck*-like cosmological parameters used for out-of-sample cosmology validation.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Halo merger-tree builder.[^raw]
- [SPARTA](../entities/sparta.md) — Trajectory-based particle orbit and splashback analysis code.[^raw]
- **OASIS** (`entities/oasis`, candidate) — Kinetic-energy-cut orbiting/infalling classification code compared against the ML model.[^raw]
- **XGBoost** (`entities/xgboost`, candidate) — Supervised gradient-boosted decision tree framework.[^raw]
- **SHAP** (`entities/shap`, candidate) — Feature-attribution framework.[^raw]
- [Colossus](../entities/colossus.md) — Python cosmology package.[^raw]
- **ATHENA** (`entities/athena`, candidate) — Public repository releasing the trained model and dataset-creation scripts.[^raw]

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — Discussed as a physical halo boundary alternative to SO definitions that still imposes a hard boundary.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Noted as receiving contributions from backsplash subhalos outside SO radii.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Motivated as a key application of halo definitions, noting open questions on whether orbiting-only halos exhibit a more universal mass function.[^raw]
- [Halo Model](../concepts/halo-model.md) — Mentioned in the context of unphysical breaks caused by sharp SO boundaries.[^raw]

## Limitations & Caveats

- **SPARTA ground-truth ambiguities:** SPARTA labels are not strictly exact truth because rare ambiguities exist in maximum pericenter distance and some true fly-by particles can still be assigned a pericenter.[^raw]
- **Host halos and resolution cut:** Training and evaluation are restricted to host halos with $\ge 200$ particles within $4 R_{\rm 200m}$; subhalos are excluded because particle pericenters within subhalos cannot be consistently determined.[^raw]
- **Missing past-snapshot features:** Particles outside $4 R_{\rm 200m}$ at the past snapshot ($z = 0.567$), or belonging to halos that had not yet formed $1.0\,t_{\rm dyn}$ earlier, have missing past features; XGBoost generally classifies these as infalling.[^raw]
- **Redshift dependence and baryons:** The model is trained at $z \sim 0$ ($z = 0.031$ and $z = 0.567$) on dark-matter-only simulations; possible redshift dependence of the classifier and applications to hydrodynamical galaxy-formation simulations remain untested.[^raw]
- **Outlier phase-space regions:** Orbiting particles outside their high-concentration core (e.g., at large radii) and infalling particles with positive radial velocities beyond $0.5 R_{\rm 200m}$ (likely interacting with subhalos) have higher misclassification rates.[^raw]

## Key Figures

- `halo_slice.pdf` — Particle distribution of a randomly selected halo from Bolshoi L0063, separated into SPARTA orbiting and infalling components with $R_{\rm 200m}$ and $4 R_{\rm 200m}$ circles ($18.5\%$ of orbiting particles lie outside $R_{\rm 200m}$).[^raw]
- `cbol_ptl_distr.pdf` — Phase-space distributions of all, infalling, and orbiting particles and their ratio in the WMAP7 test dataset across current and past snapshot radii and velocities.[^raw]
- `cbol_scaled_miss_class.pdf` — Misclassification fraction across phase-space bins in the WMAP7 test dataset.[^raw]
- `cbol_dens_med_prfl_rat_nu.pdf` — Median orbiting and infalling density profiles binned by peak height in the WMAP7 test dataset, comparing the XGBoost model against SPARTA.[^raw]
- `forb_by_rad.pdf` — Fraction of orbiting particles as a function of radius comparing SPARTA, OASIS (`fast`), the radius-dependent optimized kinetic-energy cut (`optimized`), and the XGBoost model.[^raw]
- `comb_ke_fits_prfl_rat.pdf` — Median orbiting and infalling density profile ratios comparing the `fast` and `optimized` kinetic-energy cuts against SPARTA across peak-height bins.[^raw]
- `bin_fit_sparta_KE_dist_cut.pdf` — Kinetic-energy distribution vs. radius in isolated halos split by radial velocity sign and SPARTA label, overlaid with the `fast` and `optimized` cuts.[^raw]
- `comb_shap.pdf` — SHAP feature-importance plot for the XGBoost model (referenced in the truncated discussion section).[^raw]
- `cpla_dens_med_prfl_rat_nu.pdf` — Median orbiting and infalling density profiles in the *Planck*-cosmology test simulations (referenced in the truncated results section).[^raw]

[^raw]: Vladimir, Ze'ev (2025). "Distinguishing Orbiting and Infalling Dark Matter Particles with Machine Learning." 2025ApJ...995..102V.
