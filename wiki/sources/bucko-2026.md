---
type: Source
title: "Baryonification IV: Constraining baryonic feedback with X-ray gas fractions"
description: "Develops a baryonification (BFC) modelling framework for stacked X-ray surface brightness and luminosity profiles of CHEX-MATE and eFEDS clusters to measure gas mass fractions and constrain baryonic feedback."
tags: ["cluster-cosmology", "baryonic-feedback", "xray-observations"]
aliases: ["2026arXiv260909144B", "2609.09144"]
bibcode: "2026arXiv260909144B"
arxiv: "2609.09144"
doi: "10.48550/arXiv.2609.09144"
year: 2026
first_author: "Bucko, Jozef"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260909144B"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv260909144B"
    title: "Baryonification IV: Constraining baryonic feedback with X-ray gas fractions"
    author: "human:bucko"
    last_modified: "2026-01-01T00:00:00Z"
---

# Bucko (2026): Baryonification IV: Constraining baryonic feedback with X-ray gas fractions

## Summary
This paper presents a baryonification (BFC) modelling framework to constrain baryonic feedback from stacked X-ray profiles of galaxy clusters and groups in the CHEX-MATE and eROSITA Final Equatorial-Depth Survey (eFEDS) samples.[^raw] The authors validate their forward-modelling pipeline against both datasets, measure gas mass fractions in 4 mass–redshift bins of CHEX-MATE and 8 bins of eFEDS, and fit low-redshift gas fraction measurements with a single BFC model to investigate the mass dependence of baryonic feedback and the resulting suppression of the matter power spectrum.[^raw]

A central focus of the methodology is controlling systematic uncertainties that limit gas fraction inferences, specifically total cluster mass bias and X-ray sample selection.[^raw] For the Sunyaev–Zeldovich (SZ)-selected CHEX-MATE clusters, the authors adopt a conservative flat prior on the SZ hydrostatic mass bias parameter $b_{\mathrm{SZ}}$ rather than an informative Gaussian prior, because $b_{\mathrm{SZ}}$ is strongly degenerate with the outer gas density slope parameter $\delta$ in the BFC profile.[^raw] For the X-ray-selected eFEDS sample, they construct a forward model using a Tinker halo mass function, weak-lensing mass scatter, and the eFEDS detection probability $P_{\mathrm{det}}(L_X, z, t_{\mathrm{exp}})$ to prune spurious high-weight detections and match the observed sample distribution.[^raw]

## Key Claims & Measurements
- **CHEX-MATE sample:** Comprises 116 Planck PSZ2 clusters ($S/N > 6.5$) spanning $z = [0.05\text{--}0.6]$ (median $z = 0.183$) and $M_{\mathrm{SZ}} = [1\text{--}13] \times 10^{14}\,M_\odot$ (median $M_{\mathrm{SZ}} = 7.23 \times 10^{14}\,M_\odot$), divided into 4 mass–redshift bins (sizes 14, 39, 32, and 31) with median $M_{\mathrm{SZ}} = 2.57, 4.34, 7.83, 8.36 \times 10^{14}\,M_\odot$ and median $z = 0.075, 0.147, 0.234, 0.430$.[^raw]
- **CHEX-MATE electron-density subsample:** Uses the 38-cluster subsample from Lyskova et al. (2023) with median $M_{\mathrm{SZ}} = 4.12 \times 10^{14}\,M_\odot$ and median $z = 0.110$ ($T = 4.04\,\mathrm{keV}$, $J = 4.14 \times 10^{-13}\,\mathrm{cm}^5\,\mathrm{s}^{-1}$) for model validation.[^raw]
- **SZ mass bias treatment:** External dynamical mass estimates give $b_{\mathrm{SZ}} = -0.38 \pm 0.04$, while weak-lensing masses for 41 CHEX-MATE clusters give $(1 + b_{\mathrm{SZ}}) = 0.83 \pm 0.09$ (fixed mass slope) or $0.72 \pm 0.11$ (no redshift evolution); the fiducial analysis adopts a flat conservative prior $b_{\mathrm{SZ}} \in [-0.5, -0.1]$.[^raw]
- **eFEDS sample & binning:** Starts from 542 X-ray-selected systems over $\sim 140\,\mathrm{deg}^2$ ($0 \lesssim z \lesssim 1.3$, soft-band $0.5\text{--}2.0\,\mathrm{keV}$ flux limit $\sim 10^{-14}\,\mathrm{erg}\,\mathrm{s}^{-1}\,\mathrm{cm}^{-2}$, 313 with HSC-SSP weak-lensing shear profiles), excludes $M_{\mathrm{WL}} < 2 \times 10^{13}\,M_\odot$ and $z > 0.8$, and removes weight outliers above the 95th percentile of the max-order-statistic distribution $w_{\mathrm{cut}}$, leaving 490 objects across 8 bins (5 bins at $z < 0.4$ with weighted-median $M_{500c}$ from $3.0$ to $27.7 \times 10^{13}\,M_\odot$, and 3 bins at $z > 0.4$ up to $z = 0.697$).[^raw]
- **Forward-model fidelity:** Across 100 mock eFEDS realisations ($\Omega_m = 0.30$, $\Omega_b = 0.049$, $h = 0.70$, $n_s = 0.96$, $\sigma_8 = 0.80$, $\sigma_M = 0.25$), 7 of 8 eFEDS bins match the observed median $(M_{500c}, z, L_X)$ with Hartlap-corrected $\chi^2(3)$ p-values $p_{\chi^2} \in [0.083, 0.533]$, while the sparse high-mass low-$z$ bin 5 yields $p_{\chi^2} = 0.003$.[^raw]
- **Isothermal vs. radial temperature approximation:** Replacing the radial ICM temperature profile $T(r)$ with a single cluster-averaged temperature $T_{\mathrm{avg}}$ produces negligible shifts in the marginalised BFC posterior contours for the 38-cluster CHEX-MATE subsample.[^raw]

## Key Equations & Formalism
- **SZ mass bias relation:**
  $$M_{500c} = \frac{M_{\mathrm{SZ}}}{1+b_{\mathrm{SZ}}}$$
  where $M_{500c}$ is the true cluster mass within $R_{500c}$, $M_{\mathrm{SZ}}$ is the Planck SZ mass proxy, and $b_{\mathrm{SZ}}$ is the SZ mass bias parameter.[^raw]
- **X-ray surface brightness (count rate) profile:**
  $$C_R(\hat{\boldsymbol{n}}) = \int \frac{\mathrm{d}\chi}{4\pi(1+z(\chi))^3}\, n_e(\chi\hat{\boldsymbol{n}})\, n_H(\chi\hat{\boldsymbol{n}})\, J(T, Z, z(\chi))$$
  where $\chi$ is comoving distance, $n_e$ and $n_H$ are physical electron and hydrogen number densities, and $J$ is the instrument-convolved X-ray cooling function.[^raw]
- **Instrument-convolved X-ray cooling function:**
  $$J(T, Z, z) \equiv \int \mathrm{d}E_o\, \phi(E_o) A(E_o) \Lambda_c((1 + z) E_o, T, Z) e^{-\sigma(E_o)N_{\mathrm{HI}}}$$
  with bandpass $\phi(E_o) \equiv \int_{\widetilde{E}_{o,\mathrm{min}}}^{\widetilde{E}_{o,\mathrm{max}}} \mathrm{d}\widetilde{E}_o\, \mathcal{M}(\widetilde{E}_o | E_o)$, where $A(E_o)$ is effective area, $\Lambda_c$ is the APEC cooling function, $\sigma(E_o)$ is the `phabs` photoabsorption cross-section, $N_{\mathrm{HI}}$ is the Galactic neutral hydrogen column density, and $\mathcal{M}(\widetilde{E}_o | E_o)$ is the energy redistribution matrix (integrated over $0.7\text{--}1.2\,\mathrm{keV}$ for CHEX-MATE).[^raw]
- **Hartlap-corrected Mahalanobis distance for forward-model fidelity:**
  $$d^2_b = (\bm{s}_{\mathrm{data}} - \bar{\bm{s}}_{\mathrm{sim}})^\top \bm{C}_{\mathrm{H}}^{-1} (\bm{s}_{\mathrm{data}} - \bar{\bm{s}}_{\mathrm{sim}}), \quad \bm{C}_{\mathrm{H}} = \frac{n_{\mathrm{sim}} - n_{\mathrm{summ}} - 2}{n_{\mathrm{sim}} - 1} \bm{C}_{\mathrm{sim}}$$
  where $\bm{s}_{\mathrm{data}}$ and $\bar{\bm{s}}_{\mathrm{sim}}$ are the observed and mock-mean summary vectors (median $M_{500c}, z, L_X$), $\bm{C}_{\mathrm{sim}}$ is the sample covariance over $n_{\mathrm{sim}} = 100$ mocks, and $n_{\mathrm{summ}} = 3$.[^raw]
- **Max-order-statistic distribution for eFEDS weight pruning:**
  $$p(w_{\mathrm{max}}) = N_{\mathrm{eFEDS}}\, F(w_{\mathrm{max}})^{N_{\mathrm{eFEDS}} - 1} f(w_{\mathrm{max}})$$
  where $w_i = 1 / P_{\mathrm{det}}(L_X^{(i)}, z^{(i)}, t_{\mathrm{exp}}^{(i)})$ is the inverse-probability selection weight, and $f$ and $F$ are the PDF and CDF of a smoothly broken power law fitted to $\log_{10}(w)$ in a $2\times$ full-sky mock.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500c}$ | Total cluster mass within $R_{500c}$ | $M_\odot$ |
| $M_{\mathrm{SZ}}$ | Planck MMF3 SZ mass proxy | $M_\odot$ |
| $b_{\mathrm{SZ}}$ | SZ hydrostatic mass bias parameter | dimensionless |
| $C_R$, $\mathrm{SB}$ | X-ray photon count rate / surface brightness | counts s$^{-1}$ arcmin$^{-2}$ (or sr$^{-1}$) |
| $n_e$, $n_H$ | Physical electron and hydrogen number densities | $\mathrm{cm}^{-3}$ |
| $J(T, Z, z)$ | Instrument-convolved X-ray cooling function | $\mathrm{cm}^5\,\mathrm{s}^{-1}$ |
| $\Lambda_c(E, T, Z)$ | Rest-frame X-ray plasma cooling function | $\mathrm{erg}\,\mathrm{cm}^3\,\mathrm{s}^{-1}$ |
| $T$, $Z$ | Intracluster medium temperature and metallicity | $\mathrm{keV}$, $Z_\odot$ ($Z = 0.30\,Z_\odot$ in eFEDS) |
| $N_{\mathrm{HI}}$ | Galactic neutral hydrogen column density | $\mathrm{cm}^{-2}$ |
| $\delta$, $\beta$ | BFC hot-gas profile outer and inner slope parameters | dimensionless |
| $P_{\mathrm{det}}$ | eFEDS cluster detection probability | dimensionless |
| $w_i$ | Inverse-probability selection weight ($1/P_{\mathrm{det}}$) | dimensionless |

## Data, Mocks & Tools Used
- **CHEX-MATE** (`entities/chex-mate`, candidate) — 116 Planck-selected clusters observed with [XMM-Newton](../entities/xmm-newton.md) providing background-subtracted surface brightness profiles in $0.7\text{--}1.2\,\mathrm{keV}$.[^raw]
- **eFEDS** (`entities/efeds`, candidate) — 490 (post-pruning) [eROSITA](../entities/erosita.md)-selected clusters over $\sim 140\,\mathrm{deg}^2$ with cumulative soft-band ($0.5\text{--}2.0\,\mathrm{keV}$) luminosity profiles and [HSC](../entities/hsc.md) weak-lensing mass calibration.[^raw]
- **Core Cosmology Library (`pyccl`)** (`entities/ccl`, candidate) — Used to sample the Tinker halo mass function when constructing the eFEDS selection forward model.[^raw]
- [XSPEC](../entities/xspec.md) — `phabs` model used to compute Galactic photoabsorption cross-sections $\sigma(E_o)$.[^raw]
- **PYATOMDB / APEC** (`entities/pyatomdb`, candidate) — Used to compute the X-ray plasma cooling function $\Lambda_c$.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory for CHEX-MATE surface brightness profiles.[^raw]
- [Planck](../entities/planck.md) — PSZ2 SZ cluster catalogue ($S/N > 6.5$) defining the CHEX-MATE sample.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray telescope behind the eFEDS performance-verification survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Optical imaging survey (HSC-SSP) providing weak-lensing shear mass calibration and optical confirmation for eFEDS.[^raw]
- **Legacy Survey** (`entities/legacy-survey`, candidate) — Optical imaging used alongside HSC-SSP for eFEDS cluster confirmation.[^raw]
- [Chandra](../entities/chandra.md) — Prior deep X-ray cluster observations referenced for thermodynamic profiles and Vikhlinin density parameterisation.[^raw]
- [BAHAMAS](../entities/bahamas.md), [FLAMINGO](../entities/flamingo.md), [OWLS / cosmo-OWLS](../entities/owls.md) — Hydrodynamical simulations calibrated on cluster gas fractions and used in baryonic feedback studies.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting library providing `phabs` absorption.[^raw]
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — Cosmological library (`pyccl`) for halo mass function sampling.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Constrained via cluster gas mass fractions and BFC modelling, and linked to matter power spectrum suppression.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Investigated via $b_{\mathrm{SZ}}$ in CHEX-MATE and its degeneracy with the BFC outer gas slope $\delta$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context for cluster mass calibration, X-ray/SZ selection, and large-scale structure constraints.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining SZ, X-ray, optical confirmation, and weak-lensing shear masses ($M_{\mathrm{WL}}\text{--}M_{500c}\text{--}z$).[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker mass function used in the eFEDS forward-model mocks.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md), [Projection Effects](../concepts/projection-effects.md), [Miscentering](../concepts/miscentering.md) — Discussed in comparison to X-ray Malmquist bias and SZ hot-merger selection.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Hartlap-corrected precision matrix used for forward-model Mahalanobis distance tests.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter inference for BFC profile parameters and mass bias priors.[^raw]

## Limitations & Caveats
- **Mass bias degeneracy:** Without an informative prior on $b_{\mathrm{SZ}}$, the SZ mass bias is strongly degenerate with the BFC outer gas density slope $\delta$ (and $\beta$), motivating a conservative flat prior $b_{\mathrm{SZ}} \in [-0.5, -0.1]$ in the main analysis.[^raw]
- **Low-mass and high-redshift exclusions in eFEDS:** Clusters with $M_{\mathrm{WL}} < 2 \times 10^{13}\,M_\odot$ (where $T \lesssim 1\,\mathrm{keV}$ poses observational and modelling challenges) and $z > 0.8$ are excluded.[^raw]
- **Model-dependent eFEDS profiles:** The eFEDS cumulative luminosity profiles are derived from parametric Vikhlinin density fits convolved with the eROSITA PSF and exposure map rather than direct non-parametric noisy observations.[^raw]
- **Gas fractions vs. full profile fitting:** Fitting gas fractions constrains total gas content at a given mass but does not uniquely constrain the radial gas redistribution inside the virial radius; direct fitting of the X-ray profiles is deferred to a follow-up paper.[^raw]
- **eFEDS bin 5 fidelity:** The sparse high-mass low-$z$ eFEDS bin 5 fails the forward-model fidelity test ($p_{\chi^2} = 0.003$), though it is unbiased and free of spurious selection-weight outliers.[^raw]

## Key Figures
- `M_z_comparison.pdf` — Mass and redshift distributions of individual clusters and bin medians for CHEX-MATE (left) and eFEDS (right).[^raw]
- `emissivity.pdf` — Observer-frame and instrument-convolved X-ray spectra (0.7–1.2 keV band) and instrument-convolved cooling function $J(T, Z, z)$ across metallicities and redshifts.[^raw]
- `T_prof_efeds.png` — Radial BFC temperature profiles compared to constant scaling-relation temperatures as sampled in eFEDS MCMC chains.[^raw]
- `bin7_Tprofile_contours.png` — Marginalised MCMC posteriors for the 38-cluster CHEX-MATE subsample comparing average temperature $T_{\mathrm{avg}}$ against full radial $T(r)$ modelling.[^raw]
- `bin7_bias_impact_conoturs_beta_model2_SBexp2_reduced_binning.png` — Impact of flat vs. Gaussian ($b_{\mathrm{SZ}} = -0.38 \pm 0.04$ and $-0.20 \pm 0.04$) mass-bias priors on BFC posteriors and the $b_{\mathrm{SZ}}\text{--}\delta$ degeneracy.[^raw]
- `efeds_fm_bin4.png` — Forward-model performance in eFEDS bin 4 comparing observed mass, redshift, and luminosity distributions to 100 mock realisations before and after KDE pruning.[^raw]
- `fgas_contours_individual.png` — Marginalised 68% and 95% credible contours of the four shared BFC parameters from low-$z$ CHEX-MATE and eFEDS gas fraction fits.[^raw]
- `M-Lx_scaling_relation.png`, `T_M500c.pdf`, `covariance.png`, `data_vectors_3x4_grid.pdf`, `emulator_pks_v2.pdf`, `fgas_measured.pdf`, `fgas_shape_degeneracy.pdf`, `lx_ne_profiles_combined.pdf` — Additional analysis figures extracted in the raw directory (scaling relations, data vectors, covariance, power-spectrum suppression emulator, measured gas fractions, and density/luminosity profiles).[^raw]

[^raw]: Bucko, Jozef (2026). "Baryonification IV: Constraining baryonic feedback with X-ray gas fractions." 2026arXiv260909144B.
