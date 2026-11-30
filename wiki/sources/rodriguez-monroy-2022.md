---
type: Source
title: "Dark Energy Survey Year 3 results: galaxy clustering and systematics treatment for lens galaxy samples"
description: "Presents the DES Year 3 angular galaxy clustering measurements for the MagLim and redMaGiC lens samples over 4143 deg^2, along with the iterative and machine-learning systematics decontamination pipeline and validation."
tags: ["large-scale-structure", "galaxy-clustering", "observational-systematics"]
aliases: ["2022MNRAS.511.2665R", "2105.13540"]
bibcode: "2022MNRAS.511.2665R"
arxiv: "2105.13540"
doi: "10.48550/arXiv.2105.13540"
year: 2022
first_author: "Rodríguez-Monroy, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.511.2665R"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.511.2665R"
    title: "Dark Energy Survey Year 3 results: galaxy clustering and systematics treatment for lens galaxy samples"
    author: "human:rodriguez-monroy"
    last_modified: "2022-01-01T00:00:00Z"
---

# Rodríguez-Monroy (2022): Dark Energy Survey Year 3 results: galaxy clustering and systematics treatment for lens galaxy samples

## Summary
This paper presents the angular two-point galaxy clustering measurements $w(\theta)$ for the two Dark Energy Survey Year 3 ([DES Year 3](../entities/des-y3.md)) lens galaxy samples used in the 3$\times$2pt and 2$\times$2pt cosmological analyses: the magnitude-limited `MagLim` sample (over 10 million galaxies in six tomographic bins spanning $z \in [0.20, 1.05]$) and the luminous red galaxy [redMaGiC](../entities/redmagic.md) sample (2.5 million galaxies in five tomographic bins spanning $z \in [0.15, 0.90]$).[^raw] Both samples are analysed blindly over a common footprint of $4143\ \deg^2$ (defined on a `HEALPix` $N_{\rm side}=4096$ mask) and achieve a clustering signal-to-noise ratio of $\mathrm{S/N} \sim 63$.[^raw]

To remove artificial clustering induced by spatially varying observing conditions and astrophysical foregrounds, the authors construct survey property (SP) maps and compare multiple decontamination methods: an updated Iterative Systematics Decontamination (`ISD`) method, Elastic Net (`ENet`) linear regression, and a nonlinear neural network (`NN`) framework.[^raw] Validated on log-normal mocks, the fiducial decontamination induces biases no larger than $0.5\sigma$ in the $(\Omega_m, b)$ plane, whereas leaving imaging systematics uncorrected would bias $\Omega_m$ by up to $\sim 7\sigma$ and galaxy bias $b$ by more than $4\sigma$.[^raw] Post-unblinding tests—including PCA-based decontamination (`ISD-PC<50`), `ENet-STD107`, neural-network weights, and cross-correlations with [Balrog](../entities/balrog.md)—confirm that known SP templates do not explain an anomalously high clustering amplitude observed in [redMaGiC](../entities/redmagic.md) relative to galaxy-galaxy lensing, whereas `MagLim` exhibits no such internal inconsistency.[^raw]

## Key Claims & Measurements
- **Sample sizes and redshift coverage:** `MagLim` contains $10,716,450$ galaxies across six [DNF](../entities/dnf.md) photometric redshift bins ($[0.20, 0.40, 0.55, 0.70, 0.85, 0.95, 1.05]$, selected with $17.5 < i < 4 z_{\rm phot} + 18$), while [redMaGiC](../entities/redmagic.md) contains $2,594,036$ galaxies across five bins ($[0.15, 0.35, 0.50, 0.65, 0.80, 0.90]$; $L_{\min} > 0.5 L_*$ for the first three bins and $L_{\min} > 1.0 L_*$ for the last two).[^raw]
- **Footprint and signal-to-noise:** After masking $659.68\ \deg^2$ of foregrounds and bad regions from the $4946\ \deg^2$ Gold footprint and enforcing `fracdet > 0.8` and $i$-band depth $\ge 22.2$, the final common area is $4143\ \deg^2$, yielding $w(\theta)$ with $\mathrm{S/N} \sim 63$ for both samples.[^raw]
- **Scale cuts:** Small angular scales corresponding to $8\ \mathrm{Mpc}/h$ are excluded per redshift bin, ranging from $\theta > 33.88'$ to $\theta > 12.06'$ for `MagLim` and from $\theta > 39.23'$ to $\theta > 12.40'$ for [redMaGiC](../entities/redmagic.md).[^raw]
- **Impact of uncorrected systematics:** Failing to remove artificial clustering from survey property variations induces biases up to $\sim 7\sigma$ in $\Omega_m$ and more than $4\sigma$ in linear galaxy bias $b$.[^raw]
- **Mock validation of fiducial decontamination:** On log-normal mocks, the fiducial decontamination procedure induces parameter biases $\le 0.5\sigma$ in the $(\Omega_m, b)$ plane.[^raw]
- **Fiducial PCA-based weighting and error budget:** Because `ISD-PC107` overcorrects contaminated mocks, the fiducial analysis adopts `ISD-PC<50` (the 50 highest-S/N principal components of the 107 STD maps) and adds systematic covariance terms for the difference between `ISD-PC<50` and `ENet-PC<50` plus undercorrection relative to `ENet-STD107`.[^raw]
- **Robustness of `redMaGiC` clustering amplitude:** Expanding from 34 to 107 STD maps, switching to `ISD-PC107` / `ENet-STD107` (which reduces $w(\theta)$ in the first [redMaGiC](../entities/redmagic.md) bin by $\sim 1\sigma$), applying nonlinear `NN` weights, aggressive/leverage masking, and cross-correlating with [Balrog](../entities/balrog.md) all show no evidence of residual SP-template contamination that could explain the [redMaGiC](../entities/redmagic.md) clustering vs. galaxy-galaxy lensing inconsistency.[^raw]

## Key Equations & Formalism
- **Observed projected galaxy density contrast** in tomographic bin $i$ at sky position $\hat{\mathbf{n}}$:
  $$\delta_{g,\mathrm{obs}}^{i}(\hat{\mathbf{n}}) = \int d\chi\, W^i_{\delta}(\chi)\,\delta_{g}^{(\mathrm{3D})}(\hat{\mathbf{n}}\chi, \chi) + \delta_{g,\mathrm{RSD}}^{i}(\hat{\mathbf{n}}) + \delta_{g,\mu}^{i}(\hat{\mathbf{n}})$$
  where $\chi$ is comoving distance, $W^i_\delta = n_g^i(z)\,dz/d\chi$ is the normalized radial selection function, $\delta_g^{(\mathrm{3D})} = b^i \delta_m$ under linear galaxy bias, and $\delta_{g,\mathrm{RSD}}^i$ and $\delta_{g,\mu}^i$ are linear [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) and magnification contributions.[^raw]
- **Exact non-Limber density-density angular power spectrum** (using the FFTLog-based algorithm of Fang et al. 2020):
  $$C_{\delta_{g,\mathrm{D}}\delta_{g,\mathrm{D}}}^{ij}(\ell) = \frac{2}{\pi} \int d\chi_1\, W^i_{\delta}(\chi_1) \int d\chi_2\, W^j_{\delta}(\chi_2) \int \frac{dk}{k}\, k^3 P_{gg}(k,\chi_1,\chi_2) j_\ell(k\chi_1) j_\ell(k\chi_2)$$
  where $P_{gg}(k,z_1,z_2)$ is the 3D galaxy power spectrum and $j_\ell$ are spherical Bessel functions.[^raw]
- **Angular two-point correlation function** from the observed angular power spectrum:
  $$w^i(\theta) = \sum_\ell \frac{2\ell+1}{4\pi} P_\ell(\cos\theta)\, C^{ii}_{\delta_{g,\mathrm{obs}}\delta_{g,\mathrm{obs}}}(\ell)$$
  where $P_\ell$ are Legendre polynomials.[^raw]
- **Photometric redshift nuisance parametrization** for bin $i$:
  $$n^i_g(z) \rightarrow n^i_g(z - \Delta z^i), \qquad n^i_g(z) \rightarrow n^i_g\left(\sigma_z^i[z - \langle z \rangle] + \langle z \rangle\right)$$
  where $\Delta z^i$ is an additive redshift shift and $\sigma_z^i$ is a stretch parameter around the mean redshift $\langle z \rangle$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $w^i(\theta)$ | Angular two-point galaxy correlation function in tomographic bin $i$ | dimensionless |
| $\theta$ | Angular separation on the sky | arcmin |
| $\delta_{g,\mathrm{obs}}^i(\hat{\mathbf{n}})$ | Observed projected galaxy density contrast in bin $i$ | dimensionless |
| $W_\delta^i(\chi)$ | Normalized radial selection kernel $n_g^i(z)\,dz/d\chi$ | $\mathrm{Mpc}^{-1}\,h$ |
| $\chi$ | Comoving radial distance | $\mathrm{Mpc}/h$ |
| $b^i$ | Constant linear galaxy bias in tomographic bin $i$ | dimensionless |
| $C^{ij}_{\delta_{g,\mathrm{D}}\delta_{g,\mathrm{D}}}(\ell)$ | Angular clustering power spectrum between bins $i$ and $j$ | dimensionless |
| $P_{gg}(k, \chi_1, \chi_2)$ | Three-dimensional galaxy power spectrum | $(\mathrm{Mpc}/h)^3$ |
| $\Delta z^i$ | Additive photometric redshift bias shift in bin $i$ | dimensionless |
| $\sigma_z^i$ | Photometric redshift distribution stretch parameter in bin $i$ | dimensionless |
| $N_g$ | Number of galaxies in a tomographic bin | count |
| $\langle n_g \rangle$ | Mean angular galaxy number density | $\mathrm{arcmin}^{-2}$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3 (DES Y3)](../entities/des-y3.md) — Y3 Gold imaging catalog ($4946\ \deg^2$ total, $4143\ \deg^2$ analysed) collected with [DECam](../entities/decam.md).[^raw]
- [DNF](../entities/dnf.md) — Directional Neighbourhood Fitting photometric redshift estimator (80 nearest neighbors) used for the `MagLim` sample.[^raw]
- [redMaGiC](../entities/redmagic.md) — Luminous red galaxy selection algorithm and photometric redshift catalog used as the second lens sample.[^raw]
- [Balrog](../entities/balrog.md) — Synthetic source injection catalog cross-correlated with `MagLim` and [redMaGiC](../entities/redmagic.md) to test for residual imaging systematics.[^raw]
- [CosmoSIS](../entities/cosmosis.md) and [CAMB](../entities/camb.md) — Parameter inference framework and linear Boltzmann solver (paired with `Halofit`) used to compute theoretical correlation functions and cosmological constraints.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary photometric survey providing Y3 Gold data.[^raw]
- [DES Year 3 (DES Y3)](../entities/des-y3.md) — Data release and 3$\times$2pt analysis context.[^raw]
- [DES Year 1 (DES Y1)](../entities/des-y1.md) — Baseline analysis whose systematics decontamination methodology is extended here.[^raw]
- [DES Year 6 (DES Y6)](../entities/des-y6.md) — Future survey phase motivating multi-regression and wider Balrog integration.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Imaging camera on the Blanco 4m telescope at CTIO.[^raw]
- [redMaGiC](../entities/redmagic.md) — LRG lens galaxy sample and selection algorithm.[^raw]
- [DNF](../entities/dnf.md) — Photometric redshift algorithm for `MagLim`.[^raw]
- [Balrog](../entities/balrog.md) — Synthetic galaxy injection suite for systematics cross-checks.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation pipeline.[^raw]
- [CAMB](../entities/camb.md) — Linear matter power spectrum solver.[^raw]
- [Gaia](../entities/gaia.md) — Gaia EDR3 star map used as a cross-check for stellar contamination.[^raw]
- [Planck](../entities/planck.md) — Planck 2013 thermal dust map used as a cross-check against SFD98 extinction.[^raw]
- [SDSS](../entities/sdss.md), [BOSS / eBOSS](../entities/boss.md), [2MASS](../entities/2mass.md), [DESI](../entities/desi.md), [KiDS](../entities/kids.md), and [HSC-SSP](../entities/hsc.md) — Referenced for survey context and historical imaging-systematics mitigation techniques.[^raw]

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Tomographic binning via [DNF](../entities/dnf.md) and [redMaGiC](../entities/redmagic.md), parameterized with shift ($\Delta z^i$) and stretch ($\sigma_z^i$) nuisance parameters.[^raw]
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — Included in the theoretical modeling of $\delta_{g,\mathrm{obs}}^i$ and non-Limber angular power spectra.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Survey property maps (FWHM, airmass, sky brightness, sky variance, exposure time) used to model and remove observational selection bias.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Systematic covariance contributions added to account for residual differences between `ISD-PC<50`, `ENet-PC<50`, and `ENet-STD107`.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Cosmological parameter constraints in the $(\Omega_m, b)$ plane using [CosmoSIS](../entities/cosmosis.md).[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Combined with galaxy clustering and galaxy-galaxy lensing in the companion DES Y3 3$\times$2pt analysis.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Companion DES Y3 BAO sample undergoes an analogous spatial systematics treatment.[^raw]

## Limitations & Caveats
- **Unexplained `redMaGiC` internal inconsistency:** Post-unblinding tests show an anomalously high [redMaGiC](../entities/redmagic.md) clustering amplitude relative to galaxy-galaxy lensing that cannot be attributed to any known linear or nonlinear combination of the 107 SP templates.[^raw]
- **Overcorrection vs. undercorrection tradeoff in PCA:** Using all 107 principal components (`ISD-PC107`) induces significant overcorrection on contaminated mocks, requiring a cutoff at the 50 highest-S/N PCs (`ISD-PC<50`) and additional systematic covariance terms.[^raw]
- **Linearity assumptions in template regression:** While cross-checked with a neural network (`NN`), the fiducial `ISD` and `ENet` pipelines assume linear contamination models in the survey property templates.[^raw]
- **Masking and scale cuts:** Small scales below $8\ \mathrm{Mpc}/h$ are excluded due to nonlinear galaxy bias modeling limits, and $659.68\ \deg^2$ of the footprint is masked for foregrounds, bad regions, and shallow depth ($i < 22.2$).[^raw]

## Key Figures
- `1d_enet_contaminated_mocks_test1_maglim_3_pca0.png` — 1D contamination test on `MagLim` bin 3 mocks for `ENet` against PCA component 0.[^raw]
- `1d_enet_contaminated_mocks_test1_maglim_3_skybriter.png` — 1D contamination test on `MagLim` bin 3 mocks for `ENet` against sky brightness.[^raw]
- `1d_pca8_maglim_bin0_single_plot_pca.png` — 1D galaxy density trend with PCA component 8 for `MagLim` bin 0.[^raw]
- `ACF_methods_comparison_redmagic_zbin0_binslop01_nside4096_and_3x2pt_theory_and_cs_gt.png` — Comparison of angular correlation function decontamination methods for `redMaGiC` bin 0 against 3$\times$2pt theory.[^raw]
- `ACF_pc_cuts_comparison_redmagic_zbin0.png` — Comparison of `w(theta)` in `redMaGiC` bin 0 across different PCA mode cutoffs.[^raw]
- `balrog_cross_maglim_jack_whtVFinal6.png` — Cross-correlation of `MagLim` with `Balrog` before and after SP-map weighting.[^raw]
- `balrog_cross_redmagic_jack_whtVFinal6.png` — Cross-correlation of `redMaGiC` with `Balrog` before and after SP-map weighting.[^raw]
- `clustering_maglim_data_b3.pdf` — Measured `MagLim` angular clustering correlation functions on DES Y3 data.[^raw]
- `clustering_maglim_mocks_b1_400.pdf` — `MagLim` angular clustering validation on 400 log-normal mocks.[^raw]
- `clustering_redmagic_data_b4.pdf` — Measured `redMaGiC` angular clustering correlation functions on DES Y3 data.[^raw]
- `clustering_redmagic_mocks_b1_400.pdf` — `redMaGiC` angular clustering validation on 400 log-normal mocks.[^raw]
- `comparison_wtheta_test4_zbin0_threshold2_nmocks400_cosmolike_isd_pc107_pcl50_redmagic_400.png` — Comparison of `ISD-PC107` and `ISD-PC<50` on 400 `redMaGiC` mocks showing overcorrection mitigation.[^raw]
- `crosscorrelation_kappa_weights_redmagic.png` — Cross-correlation between convergence $\kappa$ and `redMaGiC` systematic weights.[^raw]
- `deltawtheta_allbins_fid_pca_50-enet_pca_50-comparefid_pca_504096_broadbandfit_p3_m3_5param_term1term3.png` — Residual $\Delta w(\theta)$ comparison between `ISD-PC<50` and `ENet-PC<50` across all bins.[^raw]
- `deltawtheta_allbins_fid_pca_50-enet_pca_50-comparefid_pca_50maglim_4096_nodiffterm.png` — Residual $\Delta w(\theta)$ comparison between `ISD-PC<50` and `ENet-PC<50` for `MagLim` across all bins.[^raw]

[^raw]: Rodríguez-Monroy, M. (2022). "Dark Energy Survey Year 3 results: galaxy clustering and systematics treatment for lens galaxy samples." 2022MNRAS.511.2665R.
