---
type: Source
title: "SimBIG: Field-level Simulation-based Inference of Large-scale Structure"
description: "First field-level simulation-based inference of cosmological parameters from galaxy clustering using 3D CNN compression and normalizing flows applied to BOSS CMASS-SGC."
tags: ["large-scale-structure", "simulation-based-inference", "galaxy-clustering"]
aliases: ["2023mla..confE..18L", "2310.15256"]
bibcode: "2023mla..confE..18L"
arxiv: "2310.15256"
doi: "10.48550/arXiv.2310.15256"
year: 2023
first_author: "Lemos, Pablo"
journal: "mla"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023mla..confE..18L"
sources:
  - id: "raw"
    resource: "../../raw/2023mla..confE..18L"
    title: "SimBIG: Field-level Simulation-based Inference of Large-scale Structure"
    author: "human:lemos"
    last_modified: "2023-01-01T00:00:00Z"
---

# Lemos (2023): SimBIG: Field-level Simulation-based Inference of Large-scale Structure

## Summary
Standard galaxy clustering analyses rely on low-order summary statistics such as the redshift-space power spectrum $P_\ell(k)$ modeled with perturbation theory (PT), restricting analyses to weakly non-linear scales and discarding non-Gaussian information while assuming Gaussian likelihoods.[^raw] To overcome these limitations, this work presents the first field-level simulation-based inference (SBI) of $\Lambda$CDM cosmological parameters from galaxy clustering using the **SimBIG** forward-modeling framework.[^raw]

The pipeline forward-models BOSS DR12 CMASS Southern Galactic Cap (SGC) galaxy catalogs from 2,518 QUIJOTE $N$-body simulations populated with an extended Halo Occupation Distribution (HOD) model and survey realism, meshing the 3D galaxy distribution into $64 \times 128 \times 128$ density fields down to $k_{\rm max} = 0.28\ h/{\rm Mpc}$.[^raw] A regularized 3D convolutional neural network (CNN) compresses the density field into cosmological parameter predictions, which are then fed into normalizing-flow neural posterior estimation validated via TARP expected coverage probability tests and three independent mock-challenge test suites ({\sc TEST0}, {\sc TEST1}, {\sc TEST2}).[^raw] Applied to 109,636 BOSS CMASS-SGC galaxies, the field-level analysis yields constraints consistent with $P_\ell$ analyses but substantially tighter on $\sigma_8$ and provides an independent clustering constraint on $H_0$.[^raw]

## Key Claims & Measurements
- **Observational sample:** Uses 109,636 Luminous Red Galaxies from BOSS DR12 CMASS SGC within ${\rm DEC > -6\ deg.}$, ${\rm -25 < RA < 28\ deg.}$, and $0.45 < z < 0.6$.[^raw]
- **Field discretization & scale cut:** Galaxies are assigned via cloud-in-cell to a $64 \times 128 \times 128$ voxel grid in a $[707, 1414, 1414]\ {\rm Mpc}/h$ box (data footprint $[577.3, 1414, 1224]\ {\rm Mpc}/h$, voxel size $\sim [11, 11, 11]\ {\rm Mpc}/h$), imposing an effective scale cut of $k < k_{\rm max} = 0.28\ h/{\rm Mpc}$.[^raw]
- **Training & validation dataset:** Constructed from 2,518 QUIJOTE $N$-body simulations ($1024^3$ cold dark matter particles in $1\,(h^{-1}{\rm Gpc})^3$) with 10 HOD realizations each, yielding 25,180 mock catalogs split into 20,000 training and 5,180 validation fields.[^raw]
- **Cosmological parameter constraints (Abstract):** Infers $\Omega_m = 0.267^{+0.033}_{-0.029}$, $\sigma_8 = 0.762^{+0.036}_{-0.035}$, and $H_0 = 64.5 \pm 3.8\ {\rm km/s/Mpc}$ from galaxy clustering alone (note that the Results section text quotes $H_0 = 63.1 \pm 4.1\ {\rm km/s/Mpc}$).[^raw]
- **Precision gains over $P_\ell$:** Constraints on $\Omega_m$ and $\sigma_8$ are $1.76\times$ and $1.92\times$ tighter than the {\sc SimBIG} $P_\ell(k_{\rm max} < 0.5\ h/{\rm Mpc})$ analysis; compared to standard PT-based $P_\ell(k_{\rm max} < 0.25\ h/{\rm Mpc})$, $\Omega_m$ is consistent and $\sigma_8$ is $2.65\times$ tighter.[^raw]
- **Robustness across forward models:** Passes TARP expected coverage calibration on the 5,180 held-out validation simulations and yields unbiased, consistent $(\mu - \theta^{\rm fid})/\sigma$ distributions across {\sc TEST0} (500 QUIJOTE+ROCKSTAR mocks), {\sc TEST1} (500 QUIJOTE+FoF mocks), and {\sc TEST2} (1,000 AbacusSummit+CompaSO mocks).[^raw]

## Key Equations & Formalism
- **Field-level CNN compression mapping:**
  $$x \in \mathbb{R}^{64 \times 128 \times 128} \longrightarrow \bm{\hat{\theta}} = \{\Omega_m, \Omega_b, h, n_s, \sigma_8\}$$
  where $x$ is the discretized 3D cloud-in-cell galaxy density field and $\bm{\hat{\theta}}$ is the compressed parameter vector trained under normalized MSE loss with dropout ($p = 0.15$ convolutional, $p = 0.4$ fully connected) and $\ell_2$ penalty ($\lambda = 0.0275$).[^raw]
- **TARP expected coverage probability (ECP) calibration criterion:**
  $${\rm ECP}(\hat{p}, \alpha) = 1 - \alpha \qquad \forall \alpha \in [0, 1]$$
  where $\hat{p}$ is the neural posterior estimate $q_\phi(\bm{\theta}\,|\,\bm{\hat{\theta}})$ and $1 - \alpha$ is the nominal confidence level; equality along the diagonal is a necessary and sufficient test for posterior optimality $p(\bm{\theta}\,|\,\bm{\hat{\theta}}) \equiv q_\phi(\bm{\theta}\,|\,\bm{\hat{\theta}})$.[^raw]
- **Mock-challenge likelihood consistency statistic:**
  $$\frac{\mu - \theta^{\rm fid}}{\sigma}$$
  where $\mu$ and $\sigma$ are the posterior mean and standard deviation for each $\Lambda$CDM parameter evaluated on fixed-cosmology test suites ({\sc TEST0}, {\sc TEST1}, {\sc TEST2}) with true parameter $\theta^{\rm fid}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_m$ | Matter density parameter | dimensionless |
| $\Omega_b$ | Baryon density parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\ {\rm km\,s^{-1}\,Mpc^{-1}})$ |
| $H_0$ | Hubble constant | ${\rm km\,s^{-1}\,Mpc^{-1}}$ |
| $n_s$ | Scalar spectral index | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations at $8\,h^{-1}{\rm Mpc}$ | dimensionless |
| $P_\ell(k)$ | Galaxy power spectrum multipoles | $(h^{-1}{\rm Mpc})^3$ |
| $k_{\rm max}$ | Maximum wavenumber scale cut | $h\,{\rm Mpc}^{-1}$ |
| $M_h$ | Dark matter halo mass | $h^{-1}M_\odot$ |
| $x$ | Discretized 3D galaxy density field | $\mathbb{R}^{64 \times 128 \times 128}$ |
| $\bm{\hat{\theta}}$ | CNN-compressed cosmological parameter estimate | dimensionless |
| $q_\phi(\bm{\theta}\,|\,\bm{\hat{\theta}})$ | Normalizing-flow neural posterior estimate | probability density |
| ${\rm ECP}(\hat{p}, \alpha)$ | Expected coverage probability at confidence $1-\alpha$ | dimensionless, $\in [0, 1]$ |

## Data, Mocks & Tools Used
- [BOSS](../entities/boss.md) — DR12 CMASS SGC observational sample (109,636 galaxies, $0.45 < z < 0.6$) with systematics weights.[^raw]
- [SDSS](../entities/sdss.md) — Parent spectroscopic survey hosting BOSS DR12.[^raw]
- **QUIJOTE** (`entities/quijote`, candidate) — 2,518 LHC $N$-body simulations ($1024^3$ particles, $1\,(h^{-1}{\rm Gpc})^3$) for training/validation, plus fiducial-cosmology boxes for {\sc TEST0} and {\sc TEST1}.[^raw]
- [AbacusSummit](../entities/abacussummit.md) — 25 base $N$-body simulations ($6912^3$ particles, $(2\,h^{-1}{\rm Gpc})^3$) subdivided into 1,000 catalogs for {\sc TEST2}.[^raw]
- **Gadget-III** (`entities/gadget-iii`, candidate) — TreePM $N$-body code used to evolve the QUIJOTE simulations.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Phase-space halo finder used for training/validation and {\sc TEST0}.[^raw]
- **CompaSO** (`entities/compaso`, candidate) — Halo finder used to construct {\sc TEST2} halo catalogs from AbacusSummit.[^raw]
- **SimBIG** (`entities/simbig`, candidate) — Forward-modeling and SBI pipeline for CMASS-like mock catalogs with survey geometry and fiber collisions.[^raw]
- **Optuna** (`entities/optuna`, candidate) — Hyperparameter optimization framework used across 60 trial CNN architectures.[^raw]
- **TARP** (`entities/tarp`, candidate) — Expected coverage probability diagnostic for validating posterior calibration.[^raw]

## Entities Mentioned
- [BOSS](../entities/boss.md) — Observational CMASS SGC target sample and prior $P_\ell$ benchmarks.
- [SDSS](../entities/sdss.md) — Parent survey of BOSS.
- [Planck](../entities/planck.md) — CMB priors encompassing the LHC range and low-$H_0$ comparison benchmark.
- [DESI](../entities/desi.md) — Upcoming spectroscopic survey motivated as a future target for field-level SBI.
- [Euclid](../entities/euclid.md) — Upcoming space mission motivated as a future target for field-level SBI.
- [Roman](../entities/roman.md) — Nancy Grace Roman Space Telescope motivated for future galaxy clustering SBI.
- **Subaru PFS** (`entities/subaru-pfs`, candidate) — Prime Focus Spectrograph motivated for future field-level SBI.
- [ROCKSTAR](../entities/rockstar.md) — Dark matter halo finder in the primary forward model.
- **QUIJOTE** (`entities/quijote`, candidate) — Primary $N$-body simulation suite.
- [AbacusSummit](../entities/abacussummit.md) — Independent $N$-body suite for {\sc TEST2} model-misspecification tests.
- **CompaSO** (`entities/compaso`, candidate) — Halo finder for AbacusSummit {\sc TEST2}.

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — Simulation-based inference (SBI) using normalizing flows and 3D CNN data compression.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Extended 9-parameter HOD model including assembly, concentration, and central/satellite velocity biases.
- [Assembly Bias](../concepts/assembly-bias.md) — Included in the {\sc SimBIG} HOD forward model and tested via ablation in {\sc TEST1}.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Non-linear and non-Gaussian galaxy clustering information in redshift space exploited beyond $P_\ell(k)$.

## Limitations & Caveats
- The QUIJOTE $1\,(h^{-1}{\rm Gpc})^3$ box volume restricts the observational analysis to a 109,636-galaxy CMASS SGC subsample rather than the full CMASS footprint.[^raw]
- Memory constraints and training-set overfitting limit the voxel resolution to $\sim 11\ {\rm Mpc}/h$ ($k_{\rm max} = 0.28\ h/{\rm Mpc}$), coarser than the $k_{\rm max} = 0.5\ h/{\rm Mpc}$ {\sc SimBIG} $P_\ell$ analysis.[^raw]
- Sampling 10 HOD realizations per $N$-body simulation introduces non-i.i.d. training examples, requiring heavy dropout, $\ell_2$ regularization, and weight marginalization to prevent overfitting.[^raw]
- Strong regularization needed for robustness against forward-model misspecification sacrifices potential constraining power.[^raw]
- High simulation cost precluded holding out an additional blind test suite beyond {\sc TEST0}, {\sc TEST1}, and {\sc TEST2}.[^raw]
- Although field-level SBI yields an independent $H_0$ measurement without external priors, its precision ($\pm 3.8$ to $\pm 4.1\ {\rm km/s/Mpc}$) is insufficient for strong standalone claims on the Hubble tension.[^raw]

## Key Figures
- `CCA_09.jpg` — Schematic of the {\sc SimBIG} forward-modeling, 3D CNN compression, and neural posterior estimation pipeline applied to BOSS CMASS-SGC.[^raw]
- `nde_accuracy_test.png` — TARP expected coverage probability (PP plot) showing calibrated posterior coverage across the 5,180 held-out validation simulations.[^raw]
- `cnn_posterior_inset.pdf` — Marginalized $\Lambda$CDM and $(\Omega_m, \sigma_8)$ posterior contours from CNN field-level inference compared against {\sc SimBIG} $P_\ell$ and standard PT-based $P_\ell$ analyses.[^raw]

[^raw]: Lemos, Pablo (2023). "SimBIG: Field-level Simulation-based Inference of Large-scale Structure." 2023mla..confE..18L.
