---
type: Source
title: "A Multiwavelength Technique for Estimating Galaxy Cluster Mass Accretion Rates"
description: "Introduces a CNN and normalizing-flow machine learning model that estimates galaxy cluster mass accretion rates and their uncertainties directly from mock X-ray and thermal Sunyaev-Zeldovich observations."
tags: ["cluster-cosmology", "mass-accretion-rate", "machine-learning"]
aliases: ["2025ApJ...985..212S", "2412.05370"]
bibcode: "2025ApJ...985..212S"
arxiv: "2412.05370"
doi: "10.48550/arXiv.2412.05370"
year: 2025
first_author: "Soltis, John"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...985..212S"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...985..212S"
    title: "A Multiwavelength Technique for Estimating Galaxy Cluster Mass Accretion Rates"
    author: "human:soltis"
    last_modified: "2025-01-01T00:00:00Z"
---

# Soltis (2025): A Multiwavelength Technique for Estimating Galaxy Cluster Mass Accretion Rates

## Summary
Soltis et al. (2025) present a multiwavelength machine learning (ML) method to estimate the mass accretion rate (MAR) of galaxy clusters directly from X-ray and thermal Sunyaev-Zeldovich (tSZ) observations.[^raw] Because the intracluster medium (ICM) is collisional and visibly perturbed by recent accretion, X-ray surface brightness and tSZ Compton-$y$ maps encode the dynamical state of a cluster.[^raw] Constraining MARs observationally is motivated by their correlation with X-ray and SZ mass-estimation biases, cluster core structure, and the cosmological sensitivity of the global MAR distribution.[^raw]

The authors train a hybrid architecture—a convolutional neural network (CNN) embedding network paired with a Sequential Neural Posterior Estimation (SNPE-C) normalizing flow—on idealized mock observations of 4117 clusters ($M_{200c} \geq 10^{14}\,M_{\odot}$ at $z=0$) from the [MillenniumTNG](../entities/millenniumtng.md) (MTNG) hydrodynamic cosmological simulation.[^raw] Mock 100 ks *Chandra*-like X-ray images in three energy bands (soft, medium, hard) are generated with `pyXSIM` and `SOXS`, paired with projected tSZ Compton-$y$ maps, all compressed to $32 \times 32$ pixels over a $39'$ ($\sim 1.2\ \mathrm{Mpc}$ at $z=0.05$) field of view.[^raw]

The combined X-ray and tSZ model constrains 68% of cluster MARs to within 33% of the true value without significant bias, representing a $\sim 58\%$ reduction in scatter (nearly a factor of two improvement) over existing mass-based fitting-function constraints.[^raw] Image decomposition tests separating radially symmetric profiles from asymmetric residuals show that both radial structure and morphological asymmetries—as well as their joint correlation—are essential to the model's accuracy.[^raw]

## Key Claims & Measurements
- **MAR constraint accuracy:** The combined X-ray + tSZ normalizing-flow CNN constrains 68% of cluster MARs in the MTNG dataset to within 33% of the true value without significant bias, achieving a $\sim 58\%$ reduction in scatter relative to existing mass-based estimates.[^raw]
- **Training sample size:** The dataset comprises 4117 galaxy clusters from [MillenniumTNG](../entities/millenniumtng.md) with $M_{200c} \geq 10^{14}\,M_{\odot}$ at $z = 0$, projected along the $x$-, $y$-, and $z$-axes at an assumed observer redshift of $z = 0.05$.[^raw]
- **Cross-line-of-sight decomposition test:** Combining radially symmetric and asymmetric image components from different lines of sight of the same cluster yields 50%, 68%, and 95% median percent error bounds of 22%, 34%, and 94%, nearly identical to unmodified mock observations.[^raw]
- **Necessity of asymmetry and joint structure:** Supplying only radially symmetric profiles causes the model to systematically underestimate MAR, while mixing symmetric and asymmetric components from different clusters in the same mass bin ($\Delta \log M_{200m} = 0.25$) and MAR bin ($\Delta \Gamma = 1$) degrades correlation, demonstrating that information in the union of both components drives performance.[^raw]

## Key Equations & Formalism
- **Mass Accretion Rate (MAR):** Defined following Diemer (2020) over one dynamical (crossing) time at $R_{200m}$:
  $$\Gamma_{\mathrm{dyn}} = \frac{\Delta \log M_{200m}}{\Delta \log a}$$
  where $M_{200m}$ is the spherical overdensity mass enclosed within $200\times$ the mean matter density and $a$ is the cosmological scale factor.[^raw]
- **Thermal Sunyaev-Zeldovich Compton-$y$ parameter:** Line-of-sight integral of electron pressure in the ICM:
  $$y_{\mathrm{tSZ}} = \int \frac{k_B T}{m_e c^2} \sigma_T n_e \, d\ell$$
  where $T$ is the gas temperature, $n_e$ is the electron number density, $\sigma_T$ is the Thomson cross section, $m_e c^2$ is the electron rest-mass energy, and $\ell$ is the line-of-sight path length.[^raw]
- **Image normalization:** Applied to each $32 \times 32$ pixel mock image $X$ prior to CNN input:
  $$\tilde{X} = \tanh\left(\log_{10}\left(X/\bar{X} + 1\right)\right)$$
  where $\bar{X}$ is the mean pixel value for that observation mode across the dataset, mapping pixel values into $[0, 1)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Gamma_{\mathrm{dyn}}$ | Dynamical mass accretion rate | $\Delta \log M_{200m} / \Delta \log a$, dimensionless |
| $M_{200m}$ | Halo mass within $200\rho_m$ | $M_{\odot}$ |
| $M_{200c}$ | Halo mass within $200\rho_c$ | $M_{\odot}$ |
| $R_{200m}$ | Halo radius enclosing $200\rho_m$ | $\mathrm{Mpc}$ |
| $a$ | Cosmological scale factor | dimensionless |
| $y_{\mathrm{tSZ}}$ | Thermal SZ Compton-$y$ parameter | dimensionless |
| $n_e$ | ICM electron number density | $\mathrm{cm}^{-3}$ |
| $T$ | ICM gas temperature | $\mathrm{K}$ |
| $N_H$ | Foreground Galactic hydrogen column density | $1.8 \times 10^{20}\ \mathrm{cm}^{-2}$ (modeled with `wabs`) |
| $X, \bar{X}, \tilde{X}$ | Raw, dataset-mean, and normalized $32\times 32$ images | counts or Compton-$y$; $\tilde{X} \in [0, 1)$ |
| $n_{\mathrm{obs}}$ | Number of input observation bands/modes | integer ($1$ to $4$) |
| $\Gamma_{\mathrm{est}}, \Gamma_{\mathrm{sym}}, \Gamma_{\mathrm{asym}}$ | Estimated, symmetric-component, and asymmetric-component MAR | dimensionless |

## Data, Mocks & Tools Used
- [MillenniumTNG](../entities/millenniumtng.md) — Source of 4117 simulated galaxy clusters ($M_{200c} \geq 10^{14}\,M_{\odot}$ at $z=0$) used to generate mock X-ray and tSZ images.[^raw]
- **pyXSIM** (`entities/pyxsim`, candidate) — Generates X-ray photon samples from 3D MTNG gas density, temperature, and metallicity using an APEC emission model ($T > 3 \times 10^5\ \mathrm{K}$, $\rho_g < 5 \times 10^{-25}\ \mathrm{g\,cm^{-3}}$, non-star-forming) and `wabs` Galactic absorption.[^raw]
- **SOXS** (`entities/soxs`, candidate) — Simulates 100 ks [Chandra](../entities/chandra.md) Cycle 22 X-ray observations ($0.5''$ pixels, *Chandra*-like PSF, no background) split into soft ($0.5\text{--}1.2\ \mathrm{keV}$), medium ($1.2\text{--}2.0\ \mathrm{keV}$), and hard ($2.0\text{--}7.0\ \mathrm{keV}$) bands.[^raw]
- **HydroTools** (`entities/hydrotools`, candidate) — Computes $\Gamma_{\mathrm{dyn}}$ along the most massive progenitor history of each halo tracked by [Subfind-HBT](../entities/subfind.md).[^raw]
- **PyTorch** (`entities/pytorch`, candidate) — Implements the 4-layer CNN + 4-layer dense embedding network compressing $n_{\mathrm{obs}} \times 32 \times 32$ images into a single scalar latent variable.[^raw]
- **SBI** (`entities/sbi`, candidate) — Implements and trains the SNPE-C normalizing flow for posterior density estimation of MAR.[^raw]

## Entities Mentioned
- [MillenniumTNG](../entities/millenniumtng.md) — Primary hydrodynamic cosmological simulation providing the 4117 cluster sample.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Galaxy formation model incorporated into MillenniumTNG.[^raw]
- [Millennium](../entities/millennium.md) — Dark-matter-only simulation framework combined with IllustrisTNG physics in MTNG.[^raw]
- [Planck](../entities/planck.md) — Source of the $\Lambda$CDM cosmological parameters adopted by MTNG.[^raw]
- [Chandra](../entities/chandra.md) — Reference X-ray observatory (Cycle 22 response and PSF) emulated by `SOXS`.[^raw]
- [Subfind-HBT](../entities/subfind.md) — Halo finder used to track cluster merger trees in MTNG.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey cited for cluster abundance cosmology and X-ray cluster samples.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — SZ survey cited for cluster catalogs and abundance constraints.[^raw]
- **Line Emission Mapper (LEM)** (`entities/lem`, candidate) — Future X-ray mission noted as a target for more realistic mock observations.[^raw]
- [Athena](../entities/athena.md) — Future X-ray observatory noted for next-generation applications.[^raw]

## Concepts Covered
- **Mass Accretion Rate (MAR)** (`concepts/mass-accretion-rate`, candidate) — Core target quantity $\Gamma_{\mathrm{dyn}} = \Delta \log M_{200m} / \Delta \log a$ estimated by the model.[^raw]
- [Thermal Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Idealized Compton-$y$ maps used alongside X-ray bands to probe ICM pressure and dynamics.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating context: MAR-induced mass biases affect cluster abundance cosmology, and the MAR distribution itself is cosmologically sensitive.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — X-ray and SZ mass estimation bias correlates with MAR and dynamical disturbance.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary closely correlated with $\Gamma_{\mathrm{dyn}}$.[^raw]
- **Normalizing Flows** (`concepts/normalizing-flows`, candidate) — SNPE-C invertible density estimator providing per-cluster MAR posterior uncertainties.[^raw]
- **Convolutional Neural Networks (CNN)** (`concepts/convolutional-neural-networks`, candidate) — Embedding network extracting morphological and radial features from $32\times 32$ multiwavelength images.[^raw]
- **Cluster Dynamical State** (`concepts/cluster-dynamical-state`, candidate) — Physical disturbance of the ICM driven by mass accretion history.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint use of X-ray photon counts and tSZ Compton-$y$ maps to tighten MAR constraints.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Astrophysical assumption (e.g., AGN feedback) fixed to the MTNG subgrid model.[^raw]

## Limitations & Caveats
- **Single simulation and fixed astrophysics/cosmology:** The model is trained solely on MTNG, using one set of cosmological parameters and one subgrid astrophysics/AGN feedback model; applying it to real data requires training across varied astrophysical and cosmological assumptions.[^raw]
- **Single epoch and fixed distance:** All simulated clusters are drawn at $z = 0$ and placed at a fixed observer redshift of $z = 0.05$, omitting redshift evolution in structure formation and line-of-sight foreground/background clusters and filaments.[^raw]
- **Idealized mock observations:** X-ray mocks exclude instrumental and astrophysical backgrounds, while tSZ Compton-$y$ maps include neither instrument response nor noise/foregrounds, and all images are downsampled to $32 \times 32$ pixels.[^raw]
- **Proof-of-concept architecture:** The authors note that the goal is demonstrating feasibility rather than delivering a production model ready for real survey data, and that hyperparameter optimization was not exhaustively pursued.[^raw]

## Key Figures
- `MAR_and_Mass_Dists.png` — Histograms of cluster mass ($M_{200m}$) and MAR ($\Gamma$) in the MTNG sample, showing the non-uniform distributions motivating $z$-score normalization.[^raw]
- `Image_Bands_091624_12177.png` — Representative $32 \times 32$ normalized mock observation of a typical cluster ($M_{200m} = 2.76 \times 10^{14}\,M_{\odot}$, $\Gamma = 1.79$) across soft, medium, and hard X-ray bands, tSZ Compton-$y$, and band subtractions.[^raw]
- `model_diagram_2.png` — Architecture schematic showing the 4-layer CNN + dense embedding network compressing $k$ observation bands into a single latent variable fed into the normalizing flow.[^raw]
- `Diemer_2020_vs_M200m_091424.png` — Comparison of the Diemer (2020) mass-based MAR fitting relation against $M_{200m}$ for the cluster sample.[^raw]
- `Model_Compare_NF_CNN_SPM_MW_all_folds_32x32_Prediction_vs_Mass_and_MAR_SIMPLIFIED_091624.png` — Predicted vs. true MAR and mass comparison across model variants and folds.[^raw]
- `Prediction_Percent_Error_Hists_NF_CNN_SPM_MW_All_Masses_tanh_rotations_all_folds_091624.png` — Histograms of prediction percent errors across all folds and cluster masses for the normalizing-flow CNN.[^raw]
- `uncertainty_measurement_MW_Xray_tSZ_model_091624.png` — Evaluation of the posterior uncertainty estimates produced by the multiwavelength X-ray + tSZ normalizing-flow model.[^raw]
- `image_decomp_example_plots_high_mar_tSZ.png` — Example decomposition of a high-MAR tSZ image into radially symmetric and asymmetric residual components.[^raw]
- `Symmetric+Asymmetric_Correlations_Mock_Xray_tSZ_fov_39.png` — 2D histograms of estimated vs. true MAR for unmodified images, cross-LOS component swaps, symmetric-only inputs, and cross-cluster ("Frankenstein") component combinations.[^raw]

[^raw]: Soltis, John (2025). "A Multiwavelength Technique for Estimating Galaxy Cluster Mass Accretion Rates." 2025ApJ...985..212S.
