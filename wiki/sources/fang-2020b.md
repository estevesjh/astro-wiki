---
type: Source
title: "2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing"
description: "Introduces the 2D-FFTLog algorithm and CosmoCov code for fast, numerically stable computation of bin-averaged Gaussian and non-Gaussian real-space covariance matrices via double Bessel transforms."
tags: ["cosmology", "covariance-estimation", "weak-lensing"]
aliases: ["2020MNRAS.497.2699F", "2004.04833"]
bibcode: "2020MNRAS.497.2699F"
arxiv: "2004.04833"
doi: "10.48550/arXiv.2004.04833"
year: 2020
first_author: "Fang, Xiao"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.497.2699F"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.497.2699F"
    title: "2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing"
    author: "human:fang"
    last_modified: "2020-01-01T00:00:00Z"
---

# Fang (2020): 2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing

## Summary

Analytic computation of real-space covariance matrices for two-point correlation functions in large-scale structure surveys requires transforming Fourier-space covariances via integrals containing products of two spherical Bessel or Bessel functions ("double Bessel integrals"). Traditional direct quadrature integration of these rapidly oscillatory integrals is computationally expensive—scaling as $\mathcal{O}(N_r^2 N_k^2)$ for non-Gaussian covariances—and prone to numerical instability, particularly at large angular separations and low shape noise. This paper introduces a 2D-FFTLog algorithm that decomposes the smooth Fourier-space covariance integrand into a 2D series of power laws in $\log k_1$-$\log k_2$ space, enabling analytical integration of each term without invoking Gauss hypergeometric functions and reducing the computational complexity to $\mathcal{O}(N^2\log N)$.[^raw]

The algorithm uniformly handles both non-Gaussian and Gaussian covariances (the latter via a diagonal Kronecker-delta discretization that admits an $\mathcal{O}(N\log N)$ circulant-matrix optimization), and extends naturally to real-space angular bin-averaging. Alongside the method, the authors publicly release the `2D-FFTLog` Python/C code and an updated version of the real-space 3$\times$2pt covariance code `CosmoCov` (integrated into `CosmoLike`).[^raw]

The authors validate flat-sky 2D-FFTLog 3$\times$2pt covariances (galaxy clustering, galaxy-galaxy lensing, and cosmic shear) against direct quadrature and exact curved-sky covariances for [DES Year 3](../entities/des-y3.md)-like and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) Year 1-like surveys. Both $\Delta\chi^2$ tests and simulated MCMC likelihood analyses show that the flat-sky 2D-FFTLog covariances are numerically stable, orders of magnitude faster than curved-sky calculations, and introduce negligible bias in inferred cosmological parameters $(\Omega_{\rm m}, \sigma_8, n_{\rm s})$ up to 900 arcmin separation.[^raw]

## Key Claims & Measurements

- **Algorithmic complexity and runtime:** 2D-FFTLog evaluates an $N\times N$ real-space covariance matrix in $\mathcal{O}(N^2\log N)$ operations (versus $\mathcal{O}(N_k^2 N_r^2)$ for non-Gaussian quadrature), computing a $20\times 20$ bin-averaged covariance block with $N=10^3$ (plus zero-padding) in $\sim 1\ {\rm s}$ on a single CPU, compared to $0.5\text{--}1\ {\rm hour}$ for the exact curved-sky covariance.[^raw]
- **$\Delta\chi^2$ shift for [DES Year 3](../entities/des-y3.md) ($5000\ {\rm deg}^2$, $\sigma_e = 0.279$):** Assuming the curved-sky covariance is exact, using the flat-sky 2D-FFTLog covariance yields $E[\Delta\chi^2/N_D] = 0.00074 \pm 0.00041$ without scale cuts ($N_D = 900$) and $0.00160 \pm 0.00075$ with scale cuts ($N_D = 447$), outperforming direct quadrature ($0.00174 \pm 0.00058$ without scale cuts; $0.00313 \pm 0.00101$ with scale cuts).[^raw]
- **$\Delta\chi^2$ shift for LSST Year 1 ([Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), $12300\ {\rm deg}^2$, $\sigma_e = 0.26$):** Flat-sky 2D-FFTLog yields $E[\Delta\chi^2/N_D] = 0.00159 \pm 0.00154$ without scale cuts ($N_D = 1560$) and $0.00359 \pm 0.00208$ with scale cuts ($N_D = 1059$), whereas the direct quadrature covariance in their implementation was not invertible for LSST Y1.[^raw]
- **Cosmological parameter recovery:** Simulated 3$\times$2pt likelihood analyses sampling 30 parameters for DES Y3 and 32 parameters for LSST Y1 recover fiducial $(\Omega_{\rm m}=0.3, \sigma_8=0.82355, n_{\rm s}=0.97)$ with nearly identical 1$\sigma$ and 2$\sigma$ contours between flat-sky 2D-FFTLog and curved-sky covariances up to $900\ {\rm arcmin}$ separation.[^raw]
- **Bias parameter stability:** Setting the power-law bias parameters to $\nu_1 = \nu_2 = 1.01$ (within $-L_{1,2} < \nu_{1,2} < 2$, avoiding integer Gamma-function singularities) with a 1D window filter $W_m W_n$ suppresses edge ringing without requiring Gauss hypergeometric functions.[^raw]

## Key Equations & Formalism

- **Non-Gaussian and Gaussian double Bessel covariance integrals:**
  $$C(r_1,r_2) = \int_0^\infty \frac{dk_1}{k_1}\int_0^\infty \frac{dk_2}{k_2} f(k_1,k_2) j_{L_1}(k_1 r_1)j_{L_2}(k_2 r_2)~,$$
  $$C_{\rm G}(r_1,r_2) = \int_0^\infty \frac{dk}{k} f(k) j_{L_1}(k r_1)j_{L_2}(kr_2)~,$$
  where $f(k_1,k_2)$ and $f(k)$ are smooth Fourier-space covariance integrands and $j_{L_i}$ are spherical Bessel functions of order $L_i$ (or Bessel functions $J_n(z)=\sqrt{2z/\pi}j_{n-1/2}(z)$ in the flat-sky projected limit).[^raw]

- **2D-FFTLog power-law decomposition and inverse FFT evaluation:**
  $$C(r_p,r_q) = \frac{\pi}{16 r_p^{\nu_1}r_q^{\nu_2}}\,{\rm IFFT2}\!\left[c_{mn}^* (k_0 r_0)^{{\rm i}(\eta_m+\eta_n)} g_{L_1}(\nu_1 - {\rm i}\eta_m) g_{L_2}(\nu_2 - {\rm i}\eta_n)\right]~,$$
  where $c_{mn} = W_m W_n \tilde{c}_{mn}$ are the window-filtered 2D DFT coefficients of $f(k_p,k_q)/(k_p^{\nu_1}k_q^{\nu_2})$, $\eta_m = 2\pi m/(N\Delta_{\ln k})$, and $\Delta_{\ln r} = \Delta_{\ln k}$.[^raw]

- **Analytic Bessel power-law transform kernel:**
  $$g_L(z) = 2^z \frac{\Gamma\left(\frac{L+z}{2}\right)}{\Gamma\left(\frac{3+L-z}{2}\right)}~, \qquad -L < \Re(z) < 2~,$$
  which replaces Gauss hypergeometric functions required in 1D-FFTLog approaches.[^raw]

- **Covariance mismatch $\chi^2$ shift per degree of freedom:**
  $$E[\Delta\chi^2/N_D] = {\rm tr}(\mathbf{C}_1^{-1}\mathbf{C}_0)/N_D - 1~,$$
  quantifying the impact of replacing the true curved-sky covariance $\mathbf{C}_0$ with an approximate flat-sky covariance $\mathbf{C}_1$ for a data vector of dimension $N_D$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $C(r_1,r_2)$ | Real-space non-Gaussian covariance matrix element | Observable-dependent |
| $C_{\rm G}(r_1,r_2)$ | Real-space Gaussian covariance matrix element | Observable-dependent |
| $f(k_1,k_2), f(k)$ | Smooth Fourier-space covariance integrand | Observable-dependent |
| $j_L(kr)$ | Spherical Bessel function of order $L$ | Dimensionless |
| $\nu_1, \nu_2$ | Real-part power-law bias parameters ($-L_{1,2} < \nu_{1,2} < 2$) | Dimensionless; $\nu_1=\nu_2=1.01$ |
| $\tilde{c}_{mn}, c_{mn}$ | Unfiltered and window-filtered 2D DFT coefficients | Dimensionless |
| $\eta_m$ | Logarithmic Fourier frequency $2\pi m/(N\Delta_{\ln k})$ | Dimensionless |
| $N, N_k, N_r$ | Grid sizes for FFTLog, $k$-quadrature, and $r$-bins | Integer |
| $N_D$ | Dimension of the 3$\times$2pt data vector (d.o.f.) | Integer |
| $\Omega_{\rm survey}$ | Survey footprint area | ${\rm deg}^2$ |
| $\sigma_e$ | Intrinsic galaxy shape noise per ellipticity component | Dimensionless |
| $\Delta\chi^2$ | Shift in $\chi^2$ from using approximate covariance $\mathbf{C}_1$ | Dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Survey configuration ($5000\ {\rm deg}^2$, $\sigma_e = 0.279$, 5 lens/source bins) used for validation and simulated 3$\times$2pt likelihood analysis.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — LSST Year 1 survey configuration ($12300\ {\rm deg}^2$, $\sigma_e = 0.26$) used to test flat-sky 2D-FFTLog accuracy at next-generation precision.[^raw]
- [emcee](../entities/emcee.md) — Affine-invariant MCMC sampler used to run the 30-parameter (DES Y3) and 32-parameter (LSST Y1) simulated likelihood analyses.[^raw]
- **2D-FFTLog** (`entities/2d-fftlog`, candidate) — Public Python and C implementation of the 2D-FFTLog algorithm released with this paper.[^raw]
- **CosmoCov** (`entities/cosmocov`, candidate) — Real-space 3$\times$2pt covariance code (built on [CosmoLike](../entities/cosmolike.md)) released with flat-sky and curved-sky support.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing photometric weak lensing and clustering survey.[^raw]
- [DES Year 3](../entities/des-y3.md) — Validation benchmark for flat-sky 2D-FFTLog vs. quadrature and curved-sky covariances.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — LSST Year 1 validation benchmark for 3$\times$2pt covariance accuracy.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Cited as an ongoing real-space weak lensing survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Cited as an ongoing real-space weak lensing survey.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Upcoming space survey noted as a target application.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space survey cited in the introduction.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Spectroscopic survey (eBOSS) cited in the introduction.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Spectroscopic survey cited in the introduction.[^raw]
- [emcee](../entities/emcee.md) — MCMC sampler used in the simulated likelihood validation.[^raw]

## Concepts Covered

- [Covariance Estimation](../concepts/covariance-estimation.md) — Core topic: fast analytic Fourier-to-real-space covariance transforms and bin-averaging via 2D-FFTLog.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Real-space $\xi_{+/-}$ two-point correlation functions included in the 3$\times$2pt covariance validation.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modeled via $(a_{\rm IA}, \eta)$ nuisance parameters in the simulated 3$\times$2pt likelihood analyses.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Lens and source photo-$z$ shift nuisance parameters ($\Delta_{z,\rm lens}^i, \Delta_{z,\rm source}^i$) included in the parameter inference.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Fixed to $w_0=-1, w_a=0$ in the $\Lambda$CDM validation analyses, with future surveys motivated by dark energy constraints.[^raw]

## Limitations & Caveats

- The double Bessel integral formulation applies only to two-point correlators that are functions of scalar separation $r$ (or angular separation $\theta$); it does not directly apply to full anisotropic 3D correlation functions $\xi(r,\mu)$ except through their multipole expansions.[^raw]
- The Gaussian covariance optimization relies on discretizing the Dirac delta $\delta_D(k_1-k_2)$ into a Kronecker delta $\delta_{pq}/\Delta_{\ln k}$, requiring sufficiently fine $\Delta_{\ln k}$ sampling.[^raw]
- Integer values of the bias parameters $\nu_1, \nu_2$ must be avoided to prevent hitting singularities of the Gamma function in $g_L(z)$.[^raw]
- The $\Delta\chi^2$ validation evaluates shifts due to covariance differences on noiseless fiducial model vectors; the authors note that $\Delta\chi^2$ shifts when fitting noisy data vectors can be larger and should be checked case by case.[^raw]
- Flat-sky 2D-FFTLog accuracy was verified up to $900\ {\rm arcmin}$ angular separation for DES Y3 and LSST Y1 3$\times$2pt analyses; wider-angle or Stage-IV regimes may still require curved-sky checks.[^raw]

## Key Figures

- `desy3_contour_nolim_w_3x2_datavnolim_covs.pdf` — 1$\sigma$ and 2$\sigma$ posterior contours in $(\Omega_{\rm m}, \sigma_8, n_{\rm s})$ for a simulated DES Y3-like 3$\times$2pt analysis comparing flat-sky 2D-FFTLog, flat-sky quadrature, and curved-sky covariances.[^raw]
- `lssty1_contour_nolim_w_3x2_datavnolim_covs.pdf` — 1$\sigma$ and 2$\sigma$ posterior contours in $(\Omega_{\rm m}, \sigma_8, n_{\rm s})$ for a simulated LSST Y1-like 3$\times$2pt analysis comparing flat-sky 2D-FFTLog and curved-sky covariances.[^raw]
- `DESY3_FFT_vs_BF_prec_mat.pdf` — Figure in raw directory (caption not included in excerpt).[^raw]
- `SNR_eigens_desy3.pdf` — Figure in raw directory (caption not included in excerpt).[^raw]
- `SNR_sv_lssty1.pdf` — Figure in raw directory (caption not included in excerpt).[^raw]

[^raw]: Fang, Xiao (2020). "2D-FFTLog: efficient computation of real-space covariance matrices for galaxy clustering and weak lensing." 2020MNRAS.497.2699F.
