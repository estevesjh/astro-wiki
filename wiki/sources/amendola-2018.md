---
type: Source
title: "Cosmology and fundamental physics with the Euclid satellite"
description: "Comprehensive review by the Euclid Theory Working Group outlining Euclid's mission capabilities and theoretical frameworks for testing dark energy, modified gravity, dark matter, initial conditions, cosmological assumptions, and statistical methodology."
tags: ["cosmology", "dark-energy", "modified-gravity", "dark-matter", "author-selection"]
author_selection: true
aliases: ["2018LRR....21....2A", "1606.00180"]
bibcode: "2018LRR....21....2A"
arxiv: "1606.00180"
doi: "10.1007/s41114-017-0010-3"
year: 2018
first_author: "Amendola, Luca"
journal: "LRR"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018LRR....21....2A"
sources:
  - id: "raw"
    resource: "../../raw/2018LRR....21....2A"
    title: "Cosmology and fundamental physics with the Euclid satellite"
    author: "human:amendola"
    last_modified: "2018-01-01T00:00:00Z"
---

# Amendola (2018): Cosmology and fundamental physics with the Euclid satellite

## Summary
This Living Reviews in Relativity article, prepared by the Euclid Theory Working Group (updated in 2016 from the 2012 version, with forecasts unchanged from 2012), provides a comprehensive roadmap for testing cosmology and fundamental physics with the European Space Agency's **Euclid** mission.[^raw] Euclid is a medium-class mission selected within the Cosmic Vision 2015–2025 program to investigate the physical origin of cosmic acceleration by measuring galaxy shapes and redshifts, as well as galaxy cluster distributions, across a large fraction of the sky.[^raw]

The review is organized around five broad theoretical and methodological pillars: (1) dark energy and modified gravity (from $\Lambda$CDM and quintessence to extra-dimensional and higher-order gravity models), (2) dark matter (including massive neutrinos, warm dark matter, and ultra-light scalar fields), (3) initial conditions (scale invariance, isocurvature modes, and primordial non-Gaussianity), (4) fundamental cosmological assumptions (the Copernican Principle, distance-duality relation, and large-scale homogeneity and isotropy), and (5) statistical forecasting, survey optimization, and model selection techniques.[^raw]

## Key Claims & Measurements
- **Mission architecture and launch:** Euclid carries a $1.2\,\mathrm{m}$ telescope with three visible and near-infrared imaging and spectroscopic instruments, planned for launch in 2020 on a Soyuz ST-2.1B rocket to the L2 Lagrange point for a six-year mission.[^raw]
- **Survey footprint and sample size:** The mission is designed to cover at least $15\,000\,\mathrm{deg}^2$ of sky, imaging $1\times 10^9$ galaxies and measuring nearly $10^8$ galaxy redshifts.[^raw]
- **Redshift reach of primary probes:** Euclid will reconstruct galaxy clustering out to $z = 2$ and weak gravitational lensing distortions out to $z = 3$, complemented by CMB–LSS cross-correlations, galaxy cluster abundance, strong lensing, and Type Ia supernovae.[^raw]
- **Dark energy baseline:** As of 2016, observational data remain consistent with a cosmological constant $\Lambda$ with fractional energy density $\Omega_\Lambda \approx 0.7$, though its smallness and coincidence with the present matter density motivate testing dynamical dark energy and modified gravity alternatives.[^raw]
- **Statistical methodology:** Beyond Fisher-matrix Figures of Merit (FoM), the review advocates Bayesian expected utility, decisiveness $\mathcal{D}$, expected strength of evidence $\mathcal{E}$, principal component analysis (PCA) of $w(z)$, Bayesian model averaging, and *internal robustness* tests for dataset contamination (e.g., core-collapse supernovae in SNIa catalogs).[^raw]

## Key Equations & Formalism
- **Piecewise dark energy equation of state (PCA binning):**
  $$w(z) = \sum_{i = 1}^N w_i b_i(z)$$
  where $b_i(z)$ are top-hat basis functions equal to $1$ inside the $i$-th redshift bin and $0$ elsewhere, and $w_i$ is the equation-of-state value in bin $i$.[^raw]
- **Fisher-matrix diagonalization into principal components:**
  $$F = W^T \Lambda W, \qquad w(z) = \sum_{i = 1}^N \alpha_i e_i(z)$$
  where $F$ is the Fisher matrix for $w_i$, $\Lambda$ is the diagonal matrix of eigenvalues $\lambda_i$ (setting uncorrelated mode variances $\sigma^2(\alpha_i) = 1/\lambda_i$), and the rows of $W$ are the principal component eigenvectors $e_i(z)$.[^raw]
- **Modified gravity perturbation parameterization:**
  $$\mu = \frac{Q}{\eta}$$
  where $Q(a,k)$ parameterizes the mass screening effect and $\eta(a,k)$ parameterizes the effective anisotropic stress.[^raw]
- **Conformal Hubble parameter and e-fold time:**
  $$\mathcal{H} = aH, \qquad N = \ln a$$
  where $a$ is the scale factor and $H$ is the Hubble parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $w$ | Dark energy equation of state | dimensionless |
| $\Omega_m$ | Fractional matter density | dimensionless |
| $H(z)$ | Hubble parameter | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $h$ | Dimensionless Hubble constant | $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ |
| $D_A(z)$ | Angular diameter distance | $\mathrm{Mpc}$ |
| $D_L(z)$ | Luminosity distance | $\mathrm{Mpc}$ |
| $P(k)$ | Matter power spectrum | $(\mathrm{Mpc}/h)^3$ |
| $C_\ell$ | Multipole power spectrum | dimensionless |
| $\kappa$ | Weak lensing convergence | dimensionless |
| $\gamma$ | Weak lensing shear (or growth index) | dimensionless |
| $f_g$ | Linear growth rate | dimensionless |
| $f_{\mathrm{sky}}$ | Observed fraction of the sky | dimensionless |
| $F_{\alpha\beta}$ | Fisher information matrix | parameter-dependent |
| $\eta(a,k)$ | Effective anisotropic stress parameterization | dimensionless |
| $Q(a,k)$ | Mass screening parameter | dimensionless |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Primary space mission under study ($15\,000\,\mathrm{deg}^2$ imaging and spectroscopic survey).[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code for computing CMB and matter power spectra.[^raw]
- [CLASS](../entities/class.md) — Cosmic Linear Anisotropy Solving System Boltzmann solver.[^raw]
- **PKDGRAV** (`entities/pkdgrav`, candidate) — Parallel K-D tree N-body gravity simulation code.[^raw]
- [MultiNest](../entities/multinest.md) — Nested sampling algorithm for Bayesian evidence computation and model selection.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Ground-based wide-field imaging survey context.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic and imaging survey context (including [BOSS](../entities/boss.md)).[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Complementary wide-field optical survey.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey telescope mentioned among complementary probes.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory mentioned in the context of cluster/X-ray observations.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Standard dark energy Figure of Merit benchmark.[^raw]
- [WMAP](../entities/wmap.md) — CMB mission referenced in cosmological context.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Galaxy cluster abundance and properties as complementary Euclid probes.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Mass function (MF) formalism for structure abundance.[^raw]
- [Halo model](../concepts/halo-model.md) — Nonlinear structure formation and NFW profile modeling.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Primary science driver, including $\Lambda$, quintessence, coupled dark energy, and $w(z)$ reconstruction.[^raw]
- **Modified Gravity** (`concepts/modified-gravity`, candidate) — $f(R)$, DGP, Horndeski/Galileon, TeVeS, and parameterized $(Q, \eta, \mu)$ frameworks.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Linear growth rate $f_g$ and $\beta(z)$ probes from spectroscopic clustering.[^raw]

## Limitations & Caveats
- **Forecast vintage:** As noted in the 2016 disclaimer, quantitative forecasts in the updated version were not refreshed relative to the 2012 edition.[^raw]
- **Nonlinear regime modeling:** Extracting full cosmological information from clustering and weak lensing on small scales requires accurate high-resolution numerical simulations.[^raw]
- **Statistical & systematic challenges:** Fisher-matrix approximations can fail for multi-modal or weakly constrained likelihoods (volume and sampling effects), Bayesian model selection depends on priors and nonlinear reparametrizations, and dataset contamination (e.g., core-collapse supernovae in SNIa samples) can bias best-fit parameters.[^raw]

## Key Figures
- `Dk_converted_LCDMs.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `FoM_ClPk.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `LnB30_col.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `MF_Sub.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `Ngpk.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `Omm_vs_kappa_A0_SNBAOforec.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `POmm_constrs_strongandweak_A23_SNBAOforec.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `P_k-UDM.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_EuclidContours.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_WL-g0-S0.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_g-3bins.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_gam0_w0__bsqrt_marg_over_etaw1.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_gam0_w0__bsqrt_marg_over_gam1w1.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_gam0gam1_bsqrt_3mod_all.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]
- `RB_gam_w__bsqrt_dgp_fr_green_okfix.pdf` — Extracted figure in raw directory (caption located in truncated body sections).[^raw]

[^raw]: Amendola, Luca (2018). "Cosmology and fundamental physics with the Euclid satellite." 2018LRR....21....2A.
