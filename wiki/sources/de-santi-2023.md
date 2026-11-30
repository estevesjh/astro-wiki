---
type: Source
title: "Robust Field-level Likelihood-free Inference with Galaxies"
description: "Graph neural networks trained on 3D galaxy positions and radial velocities from CAMELS hydrodynamic simulations infer Omega_m with ~12% precision robustly across five simulation suites and 28-parameter variations."
tags: ["cosmology", "likelihood-free-inference", "graph-neural-networks"]
aliases: ["2023ApJ...952...69D", "2302.14101"]
bibcode: "2023ApJ...952...69D"
arxiv: "2302.14101"
doi: "10.48550/arXiv.2302.14101"
year: 2023
first_author: "de Santi, Natalí S. M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023ApJ...952...69D"
sources:
  - id: "raw"
    resource: "../../raw/2023ApJ...952...69D"
    title: "Robust Field-level Likelihood-free Inference with Galaxies"
    author: "human:de-santi"
    last_modified: "2023-01-01T00:00:00Z"
---

# de Santi (2023): Robust Field-level Likelihood-free Inference with Galaxies

## Summary

This paper trains graph neural networks (GNNs) to perform field-level likelihood-free inference of cosmological parameters directly from $z=0$ galaxy catalogs of the **CAMELS** (`entities/camels`, candidate) hydrodynamic simulations.[^raw] The GNN models are constructed to be rotational, translational, and permutation invariant without imposing any cut on physical scale, taking only 3D galaxy positions and radial (1D) velocities of $\sim 1,000$ galaxies within $(25~h^{-1}{\rm Mpc})^3$ volumes.[^raw] Using this phase-space information alone, the models infer the matter density parameter $\Omega_{\rm m}$ with approximately $12\%$ precision.[^raw]

To evaluate robustness against baryonic physics, numerics, and subhalo/galaxy identification, the authors test models across thousands of hydrodynamic simulations spanning five distinct codes and subgrid models—**Astrid** (`entities/astrid`, candidate), [SIMBA](../entities/simba.md), [IllustrisTNG](../entities/illustristng.md), [Magneticum](../entities/magneticum.md), and **SWIFT-EAGLE** (`entities/swift-eagle`, candidate)—as well as 1,024 Sobol-sequence (SB) simulations varying 5 cosmological and 23 astrophysical parameters.[^raw] Models trained on **Astrid** (`entities/astrid`, candidate) extrapolate robustly across all five suites and the 28-parameter SB set, whereas models trained on [SIMBA](../entities/simba.md) and [IllustrisTNG](../entities/illustristng.md) fail to generalize to [Magneticum](../entities/magneticum.md) due to its much higher galaxy number density.[^raw] The authors conclude that combining galaxy positions and velocities allows the network to learn an underlying physical relation independent of galaxy formation details on scales larger than $\sim 10~h^{-1}{\rm kpc}$, while inferring $\sigma_8$ remains unsuccessful on these small volumes.[^raw]

## Key Claims & Measurements

- **Precision on $\Omega_{\rm m}$:** Using only 3D positions and radial velocities of $\sim 1,000$ galaxies in $(25~h^{-1}{\rm Mpc})^3$ boxes, the GNN infers $\Omega_{\rm m}$ with $\approx 12\%$ precision.[^raw]
- **Cross-simulation robustness:** The **Astrid** (`entities/astrid`, candidate)-trained model generalizes across five hydrodynamic codes and subgrid models (**Astrid** (`entities/astrid`, candidate), [SIMBA](../entities/simba.md), [IllustrisTNG](../entities/illustristng.md), [Magneticum](../entities/magneticum.md), and **SWIFT-EAGLE** (`entities/swift-eagle`, candidate)) and across 1,024 SB simulations varying 5 cosmological and 23 astrophysical parameters.[^raw]
- **Graph connectivity scale:** Hyperparameter optimization across all CAMELS sets yields a linking radius of $r_{\rm link} \approx 1.25~h^{-1}{\rm Mpc}$, producing $\sim 10,000$ edges per catalog ($\sim 10$ connections per galaxy).[^raw]
- **Physical regime of learned relation:** Combining galaxy positions and velocities enables inference on scales larger than $\sim 10~h^{-1}{\rm kpc}$ without relying on galaxy-formation-dependent properties.[^raw]
- **Failure of SIMBA- and IllustrisTNG-trained models to generalize:** Models trained on [SIMBA](../entities/simba.md) and [IllustrisTNG](../entities/illustristng.md) perform well on their own test sets ($RMSE = [0.030, 0.031]$, $R^2 = [0.911, 0.928]$, $PCC = [0.960, 0.968]$, $b = [0.0041, 0.0062]$, $\epsilon = [7.9, 9.7]\%$, $\chi^2 = [1.422, 1.811]$), but degrade across other suites ($RMSE \in [0.018, 0.190]$, $R^2 \in [-2.922, 0.885]$, $PCC \in [0.252, 0.963]$, $b \in [0.0059, 0.1384]$, $\epsilon \in [4.6, 46.1]\%$, $\chi^2 \in [0.424, 681.821]$), performing worst on [Magneticum](../entities/magneticum.md) (mean 3,655 galaxies per catalog vs. 1,114 in **Astrid** (`entities/astrid`, candidate), 1,093 in [SIMBA](../entities/simba.md), and 737 in [IllustrisTNG](../entities/illustristng.md)).[^raw]
- **Failure to infer $\sigma_8$:** Attempts to infer $\sigma_8$ on **Astrid** (`entities/astrid`, candidate) using $z$-velocities plus stellar mass or host halo mass yield $RMSE > 0.1$, negative $R^2 \in [-3.4, -1.1]$, $PCC \in [0.49, 0.56]$, and $\chi^2 > 5.5$ (for halo mass).[^raw]
- **Super-sample covariance and periodic boundary conditions (PBC):** Testing the PBC-trained **Astrid** (`entities/astrid`, candidate) model without PBC on 50 random $(25~h^{-1}{\rm Mpc})^3$ sub-volumes of **IllustrisTNG300** (`entities/illustristng300`, candidate) introduces a positive bias $b = 0.0432$.[^raw] Retraining **Astrid** (`entities/astrid`, candidate) without PBC and testing on 100 **IllustrisTNG300** (`entities/illustristng300`, candidate) sub-volumes gives $RMSE = 0.089$, $b = -0.0073$, $\epsilon = 24.8\%$, and $\chi^2 = 34$, which improves to $RMSE = 0.059$, $b = -0.0118$, $\epsilon = 16.6\%$, and $\chi^2 = 4.0$ after removing 35 outliers with $\chi^2 > 14.0$.[^raw]

## Key Equations & Formalism

*(Note: The detailed GNN message-passing and loss-function equations from the methodology section are not present in the provided text excerpt; below are the formal definitions and parameter relations explicitly stated in the excerpt.)*

- **Latin Hypercube (LH) parameter domain** for cosmology and feedback variations:
  $$\Omega_{\rm m} \in [0.1, 0.5], \quad \sigma_8 \in [0.6, 1.0], \quad A_{\rm SN1}, A_{\rm AGN1} \in [0.25, 4.0], \quad A_{\rm SN2}, A_{\rm AGN2} \in [0.5, 2.0]$$
  where $A_{\rm SN1}, A_{\rm SN2}$ and $A_{\rm AGN1}, A_{\rm AGN2}$ parameterize supernova and AGN feedback efficiencies, respectively.[^raw]
- **Graph linking scale** across all CAMELS suites from hyperparameter optimization:
  $$r_{\rm link} \approx 1.25~h^{-1}{\rm Mpc}$$
  connecting galaxies within $r_{\rm link}$ into graphs with $\sim 10,000$ edges per catalog ($\sim 10$ connections per galaxy).[^raw]
- **Periodic box mean overdensity** constraint in the $(25~h^{-1}{\rm Mpc})^3$ CAMELS volumes (contrasted with sub-volumes of **IllustrisTNG300** (`entities/illustristng300`, candidate)):
  $$\langle \rho / \bar{\rho} \rangle = 1$$
  where $\rho$ is the local matter density and $\bar{\rho}$ is the cosmic mean density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless; fiducial $0.3$ |
| $\Omega_{\rm b}$ | Baryon density parameter | dimensionless; fiducial $0.049$ |
| $\sigma_8$ | Amplitude of matter fluctuations at $8~h^{-1}{\rm Mpc}$ | dimensionless; fiducial $0.8$ |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\text{ km s}^{-1}\text{ Mpc}^{-1})$; fiducial $0.6711$ |
| $n_s$ | Scalar spectral index | dimensionless; fiducial $0.9624$ |
| $A_{\rm SN1}, A_{\rm SN2}$ | Supernova feedback efficiency parameters | dimensionless (suite-specific meaning) |
| $A_{\rm AGN1}, A_{\rm AGN2}$ | AGN feedback efficiency parameters | dimensionless (suite-specific meaning) |
| $r_{\rm link}$ | Graph edge linking radius | $h^{-1}{\rm Mpc}$; $\approx 1.25~h^{-1}{\rm Mpc}$ |
| $\langle \rho / \bar{\rho} \rangle$ | Mean matter overdensity in box | dimensionless; $1$ in periodic boxes |
| $RMSE$ | Root mean square error of inference | dimensionless (units of $\Omega_{\rm m}$ or $\sigma_8$) |
| $R^2$ | Coefficient of determination | dimensionless |
| $PCC$ | Pearson correlation coefficient | dimensionless |
| $b$ | Inference bias | dimensionless |
| $\epsilon$ | Relative precision / fractional error | percent ($\%$) |

## Data, Mocks & Tools Used

- **CAMELS** (`entities/camels`, candidate) — Suite of $(25~h^{-1}{\rm Mpc})^3$ hydrodynamic simulations ($256^3$ DM particles and $256^3$ fluid elements from $z=127$ to $z=0$) used for training, validation, and testing.[^raw]
- **Astrid** (`entities/astrid`, candidate) — 1,000 LH + 27 CV catalogs (mean 1,114 galaxies/catalog; MP-Gadget) used to train, validate, and test the primary robust GNN model.[^raw]
- [SIMBA](../entities/simba.md) — 1,000 LH + 27 CV catalogs (mean 1,093 galaxies/catalog; Gizmo) used for training, validation, and cross-suite testing.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — 1,000 LH + 27 CV + 1,024 SB catalogs (mean 737 galaxies/catalog; Arepo) used for training, validation, and 28-parameter extrapolation testing.[^raw]
- **IllustrisTNG300** (`entities/illustristng300`, candidate) — 1 LH simulation ($205~h^{-1}{\rm Mpc}$ box, mean 799 galaxies/sub-volume) used to test super-sample covariance effects across 50 and 100 random $(25~h^{-1}{\rm Mpc})^3$ sub-volumes.[^raw]
- [Magneticum](../entities/magneticum.md) — 50 LH + 27 CV catalogs (mean 3,655 galaxies/catalog; P-Gadget3 SPH) used as an unseen test suite.[^raw]
- **SWIFT-EAGLE** (`entities/swift-eagle`, candidate) — 64 LH catalogs (mean 1,255 galaxies/catalog; Swift) used as an unseen test suite.[^raw]
- **Optuna** (`entities/optuna`, candidate) — Hyperparameter optimization framework used to tune the GNN architectures.[^raw]

## Entities Mentioned

- **CAMELS** (`entities/camels`, candidate) — Cosmology and Astrophysics with MachinE Learning Simulations project providing all training and test catalogs.[^raw]
- **Astrid** (`entities/astrid`, candidate) — Hydrodynamic simulation suite producing the most robust training set.[^raw]
- [SIMBA](../entities/simba.md) — Hydrodynamic simulation suite used for training and cross-testing.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamic simulation suite (LH, CV, and SB28 sets).[^raw]
- **IllustrisTNG300** (`entities/illustristng300`, candidate) — Large-volume ($205~h^{-1}{\rm Mpc}$) simulation used for super-sample covariance tests.[^raw]
- [Magneticum](../entities/magneticum.md) — SPH hydrodynamic simulation suite with high galaxy number density.[^raw]
- **SWIFT-EAGLE** (`entities/swift-eagle`, candidate) — Hydrodynamic simulation suite run with Swift.[^raw]
- [DESI](../entities/desi.md) — Mentioned as an ongoing/upcoming spectroscopic galaxy survey motivating field-level inference.[^raw]
- [Euclid](../entities/euclid.md) — Mentioned among upcoming cosmological surveys.[^raw]
- [Roman](../entities/roman.md) — Mentioned among upcoming cosmological surveys.[^raw]
- [JWST](../entities/jwst.md) — Mentioned among upcoming cosmological surveys.[^raw]
- [Planck](../entities/planck.md) — Referenced for CMB constraints on the standard cosmological model.[^raw]

## Concepts Covered

- **Likelihood-Free Inference** (`concepts/likelihood-free-inference`, candidate) — Direct field-level parameter inference from galaxy catalogs without summary statistics or explicit likelihoods.[^raw]
- **Graph Neural Networks** (`concepts/graph-neural-networks`, candidate) — Symmetry-preserving (rotational, translational, permutation invariant) neural architectures operating on galaxy point clouds without scale cuts.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Variations in supernova ($A_{\rm SN1}, A_{\rm SN2}$) and AGN ($A_{\rm AGN1}, A_{\rm AGN2}$) feedback across five subgrid prescriptions.[^raw]
- **Super-Sample Covariance** (`concepts/super-sample-covariance`, candidate) — Effect of large-scale density modes outside $(25~h^{-1}{\rm Mpc})^3$ sub-volumes tested via **IllustrisTNG300** (`entities/illustristng300`, candidate).[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Contrasted with likelihood-free inference in traditional summary-statistic analyses.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Noted as an expensive requirement in traditional summary-statistic cosmological analyses.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Related to dark matter halo properties and structure formation across $\sigma_8$ tests.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Related to the use of galaxy radial (line-of-sight) velocities alongside 3D positions.[^raw]

## Limitations & Caveats

- **Idealized simulation inputs:** All galaxy positions and velocities are taken directly from $z=0$ simulations without observational systematics such as peculiar-velocity measurement errors.[^raw]
- **Inability to constrain $\sigma_8$:** None of the tested GNNs robustly infer $\sigma_8$ from $z=0$ galaxy catalogs in $(25~h^{-1}{\rm Mpc})^3$ volumes ($RMSE > 0.1$, $R^2 < 0$).[^raw]
- **Sensitivity to galaxy number density:** Models trained on [SIMBA](../entities/simba.md) and [IllustrisTNG](../entities/illustristng.md) fail on [Magneticum](../entities/magneticum.md) because they were not exposed to catalogs with $\sim 3,655$ galaxies during training.[^raw]
- **Boundary conditions and super-sample covariance:** Turning off periodic boundary conditions and introducing super-sample modes in **IllustrisTNG300** (`entities/illustristng300`, candidate) sub-volumes increases the outlier fraction ($35/100$ sub-volumes with $\chi^2 > 14.0$) and degrades precision ($\epsilon = 24.8\%$ before outlier removal).[^raw]

## Key Figures

- `IllustrisTNG_CV.png` — Likelihood-free inference of $\Omega_{\rm m}$ (truth minus inference) for an [IllustrisTNG](../entities/illustristng.md)-trained model tested on LH sets of **Astrid** (`entities/astrid`, candidate), [SIMBA](../entities/simba.md), [IllustrisTNG](../entities/illustristng.md), SB28, and [Magneticum](../entities/magneticum.md).[^raw]
- `Astrid_on_Astrid-trial28-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 28) tested on **Astrid** (`entities/astrid`, candidate).[^raw]
- `Astrid_on_IllustrisTNG-trial28-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 28) tested on [IllustrisTNG](../entities/illustristng.md).[^raw]
- `Astrid_on_Magneticum-trial28-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 28) tested on [Magneticum](../entities/magneticum.md).[^raw]
- `Astrid_on_SB28-trial28-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 28) tested on the 28-parameter SB set.[^raw]
- `Astrid_on_SIMBA-trial28-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 28) tested on [SIMBA](../entities/simba.md).[^raw]
- `DS-Astrid_on_Astrid-trial37-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37) tested on **Astrid** (`entities/astrid`, candidate).[^raw]
- `DS-Astrid_on_IllustrisTNG-trial37-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37) tested on [IllustrisTNG](../entities/illustristng.md).[^raw]
- `DS-Astrid_on_Magneticum-trial37-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37) tested on [Magneticum](../entities/magneticum.md).[^raw]
- `DS-Astrid_on_SB28-trial37-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37) tested on the 28-parameter SB set.[^raw]
- `DS-Astrid_on_SIMBA-trial37-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37) tested on [SIMBA](../entities/simba.md).[^raw]
- `DS-trial37-CV_preds-Astrid.png` — $\Omega_{\rm m}$ inference predictions on CV sets for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37).[^raw]
- `DS-trial37-SWIFT_preds-Astrid.png` — $\Omega_{\rm m}$ inference predictions on **SWIFT-EAGLE** (`entities/swift-eagle`, candidate) for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 37).[^raw]
- `OP-Astrid_on_Astrid-trial77-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 77) tested on **Astrid** (`entities/astrid`, candidate).[^raw]
- `OP-Astrid_on_IllustrisTNG-trial77-fiducial_linearXlinear-par0.png` — $\Omega_{\rm m}$ inference results for an **Astrid** (`entities/astrid`, candidate)-trained model (trial 77) tested on [IllustrisTNG](../entities/illustristng.md).[^raw]

[^raw]: de Santi, Natalí S. M. (2023). "Robust Field-level Likelihood-free Inference with Galaxies." 2023ApJ...952...69D.
