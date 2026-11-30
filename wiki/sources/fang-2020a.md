---
type: Source
title: "Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing"
description: "An efficient FFTLog-based method for non-Limber angular power spectra that separates linear and nonlinear power spectrum contributions to avoid double-Bessel integrals and generalizes FFTLog to Bessel function derivatives."
tags: ["cosmology", "weak-lensing", "galaxy-clustering", "fftlog"]
aliases: ["2020JCAP...05..010F", "1911.11947"]
bibcode: "2020JCAP...05..010F"
arxiv: "1911.11947"
doi: "10.1088/1475-7516/2020/05/010"
year: 2020
first_author: "Fang, Xiao"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020JCAP...05..010F"
sources:
  - id: "raw"
    resource: "../../raw/2020JCAP...05..010F"
    title: "Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing"
    author: "human:fang"
    last_modified: "2020-01-01T00:00:00Z"
---

# Fang (2020): Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing

## Summary

Photometric galaxy surveys such as DES and LSST rely on angular two-point statistics ($3\times 2$pt) whose exact modeling requires evaluating oscillatory double spherical Bessel integrals. While the Limber approximation simplifies these integrals by replacing spherical Bessel functions with Dirac delta functions, it breaks down for narrow tomographic redshift bins, cross-correlations between separated bins, and wide-angle ($\ell \sim 1$) modes. Brute-force quadrature evaluation of double-Bessel integrals is too slow and numerically unstable for Markov Chain Monte Carlo (MCMC) likelihood analyses.[^raw]

This paper introduces a fast, accurate non-Limber algorithm that splits the matter power spectrum into its linear part $P_{\rm lin}(k, z_1, z_2)$ and nonlinear correction $(P_\delta - P_{\rm lin})(k, z_1, z_2)$. Because the linear power spectrum factorizes into $P_{\rm lin}(k, 0) G(z_1) G(z_2)$, the double-Bessel integral reduces to a product of two 1D Hankel transforms evaluated via FFTLog ($\mathcal{O}(N \log N)$) followed by a single quadrature over $k$, while the nonlinear correction—significant only on small scales—is safely evaluated under the Limber approximation. The authors also generalize FFTLog to handle integrals containing first, second, and $n$-th derivatives of spherical Bessel functions, enabling efficient inclusion of redshift-space distortions (RSD) and Doppler effects.[^raw]

Applying the method to simulated LSST Y1 and DES Y6 $2\times 2$pt and $3\times 2$pt likelihood analyses, the authors show that the Limber approximation biases the spectral index $n_{\rm s}$ in $2\times 2$pt fits and shifts $\Omega_{\rm m}$ and $\sigma_8$ by $\sim 1\sigma$ when cosmic shear is included ($3\times 2$pt) or when an informative Planck prior on $n_{\rm s}$ is imposed. They further show that using non-Limber modeling for galaxy clustering while retaining the Limber approximation for galaxy-galaxy lensing (GGL) recovers the input cosmology accurately while saving substantial computation time. Both Python and C implementations (`FFTLog-and-Beyond`) are publicly released and integrated into `CosmoLike`.[^raw]

## Key Claims & Measurements

- **Accuracy of linear/nonlinear split:** Across the 5 LSST Y1 lens tomographic bins for $\ell \le 50$, the upper bound $\epsilon_\ell = |C_\ell^{\rm DD}/C_\ell^{\rm scaled} - 1|$ on the error from applying the Limber approximation to the nonlinear term $(P_\delta - P_{\rm lin})$ is below $\sim 0.35\%$, whereas the full Limber approximation on $C_\ell^{\rm DD}$ incurs a $\sim 1\%$ error up to $\ell = 50$.[^raw]
- **Scale of nonlinear validity:** The fractional difference between $P_\delta$ and $P_{\rm lin}$ is well within $1\%$ for $k < 0.01\,h/\text{Mpc}$ and within $\sim 5\%$ for $k < 0.2\,h/\text{Mpc}$, satisfying the Limber criterion $k_{\rm cr} \gg 1/\Delta\chi$ (e.g., $k_{\rm cr} \gg 1.5 \times 10^{-3}\,\text{Mpc}^{-1}$ for a bin at $\bar{\chi} = 2000\,\text{Mpc}$ with $\Delta z = 0.2$, $\Delta\chi \sim 660\,\text{Mpc}$).[^raw]
- **Agreement with brute-force integration:** For the LSST Y1 GGL angular power spectra $C_\ell^{\rm ge}$ up to $\ell = 90$, fractional differences `(BF/FFT - 1)` between the generalized FFTLog method and brute-force quadrature are mostly within $1\%$, with larger relative deviations occurring near zero-crossings.[^raw]
- **Bias in $3\times 2$pt cosmology:** Modeling $2\times 2$pt correlations with the Limber approximation in LSST Y1 ($\Omega_{\rm survey} = 12300\,\text{deg}^2$, $\sigma_e = 0.26$) and DES Y6 ($\Omega_{\rm survey} = 5000\,\text{deg}^2$, $\sigma_e = 0.279$) induces significant bias in $n_{\rm s}$, and shifts $\Omega_{\rm m}$ and $\sigma_8$ by $\sim 1\sigma$ in joint $3\times 2$pt analyses.[^raw]
- **Impact of Planck $n_{\rm s}$ prior:** Fitting a simulated non-Limber LSST Y1 $2\times 2$pt data vector with a Limber model under a $1\times$Planck 2018 Gaussian prior on $n_{\rm s}$ ($\sigma = 0.0038$ around $n_{\rm s} = 0.97$) worsens the data-vector goodness of fit ($\chi^2$ rises from $76.0$ to $88.6$), reduces the cosmological parameter-space distance $d_{\bm{p}}^2$ in $(\Omega_{\rm m}, \sigma_8, n_{\rm s}, \Omega_b, h_0)$ from $31.8$ to $15.9$, and produces a significant 1D bias in $\Omega_{\rm m}$.[^raw]
- **Clustering-only non-Limber sufficiency:** Replacing non-Limber GGL with Limber GGL while keeping non-Limber galaxy clustering recovers the fiducial cosmology in $2\times 2$pt analyses for LSST Y1 and DES Y6.[^raw]

## Key Equations & Formalism

- **General non-Limber angular power spectrum:**
  $$C_\ell^{ab}=\frac{2}{\pi}\int_0^\infty\frac{dk}{k}k^3P_\Phi(k)\Delta_\ell^a(k,z_1) \Delta_\ell^b(k,z_2)$$
  where $P_\Phi(k)$ is the primordial curvature perturbation power spectrum and $\Delta_\ell^a, \Delta_\ell^b$ are the tracer transfer functions containing spherical Bessel functions or their derivatives.[^raw]

- **Linear/nonlinear split for galaxy density auto-correlation ($C_\ell^{\rm DD}$):**
  $$C_\ell^{\rm DD} = \frac{2}{2\ell+1}\int_0^\infty dk\,[\tilde{\Delta}^{\rm D}(\chi_\ell)]^2 [P_\delta(k,z(\chi_\ell))-P_{\rm lin}(k,z(\chi_\ell))] + \frac{2}{\pi}\int_0^\infty\frac{dk}{k}k^3 P_{\rm lin}(k,0)\left[\int\frac{d\chi_1}{\chi_1}\chi_1 \tilde{\Delta}^{\rm D}(\chi_1)G(z(\chi_1))j_\ell(k\chi_1)\right]\left[\int\frac{d\chi_2}{\chi_2}\chi_2 \tilde{\Delta}^{\rm D}(\chi_2)G(z(\chi_2))j_\ell(k\chi_2)\right]$$
  where $\tilde{\Delta}^{\rm D}(\chi) = \frac{1}{c} n_z(z(\chi)) b(z(\chi)) H(z(\chi))$, $\chi_\ell = (\ell+1/2)/k$, and $G(z)$ is the linear growth factor.[^raw]

- **Galaxy number density transfer function components:**
  $$\Delta_\ell^{\rm D} = \int dz\,n_z(z)b(z)T_\delta(k,z) j_\ell(k\chi(z))~, \quad \Delta_\ell^{\rm RSD}(k) = \int dz \frac{(1+z)n_z(z)}{H(z)}T_\theta(k,z)j_\ell''(k\chi(z))~, \quad \Delta_\ell^{\rm M}(k) = -\ell(\ell+1)\int\frac{dz}{cH(z)}W^{\rm M}(z)T_{\phi+\psi}(k,z)j_\ell(k\chi(z))$$
  representing galaxy density, linear redshift-space distortions, and lensing magnification, respectively.[^raw]

- **Generalized power-law spherical Bessel derivative identity:**
  $$\int_0^\infty dx\,x^{\alpha-1} j^{(n)}_{\ell}(x)=(-1)^n\frac{\sqrt{\pi}}{4}2^{\alpha-n}\frac{\Gamma(\alpha)}{\Gamma(\alpha-n)}\frac{\Gamma(\frac{\ell+\alpha-n}{2})}{\Gamma(\frac{3+n+\ell-\alpha}{2})}$$
  valid for $-\ell < \Re(\alpha) < 2$ when $\ell < n$ and $n - \ell < \Re(\alpha) < 2$ when $\ell \ge n$, enabling FFTLog evaluation of $j'_\ell$ and $j''_\ell$ integrals.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $C_\ell^{ab}$ | Angular power spectrum between tracers $a$ and $b$ | dimensionless |
| $\ell$ | Angular multipole | dimensionless |
| $k$ | Comoving wavenumber | $h/\text{Mpc}$ or $\text{Mpc}^{-1}$ |
| $\chi(z)$ | Comoving radial distance to redshift $z$ | $\text{Mpc}$ |
| $j_\ell(x)$, $j_\ell^{(n)}(x)$ | Spherical Bessel function of order $\ell$ and its $n$-th derivative | dimensionless |
| $P_\Phi(k)$ | Primordial curvature perturbation power spectrum | $\text{Mpc}^3$ |
| $P_\delta(k,z_1,z_2)$ | Unequal-time nonlinear matter power spectrum | $\text{Mpc}^3$ |
| $P_{\rm lin}(k,z)$ | Linear matter power spectrum | $\text{Mpc}^3$ |
| $G(z)$ | Linear growth factor | dimensionless |
| $n_z(z)$ | Normalized galaxy redshift distribution | dimensionless |
| $b(z)$ | Linear galaxy clustering bias | dimensionless |
| $b_{\rm mag}(z)$ | Lensing magnification bias parameter ($\Delta\delta_{\rm g} = b_{\rm mag}\kappa\delta_{\rm g}$) | dimensionless |
| $W^{\rm M}(z)$ | Lensing magnification window function | $\text{Mpc}^{-1}$ |
| $\epsilon_\ell$ | Upper-bound fractional error $|C_\ell^{\rm DD}/C_\ell^{\rm scaled} - 1|$ | dimensionless |

## Data, Mocks & Tools Used

- **FFTLog-and-Beyond** (`entities/fftlog-and-beyond`, candidate) — Python and C implementations of the generalized FFTLog non-Limber algorithm released alongside the paper.[^raw]
- [CosmoLike](../entities/cosmolike.md) — Cosmological likelihood and covariance software incorporating the `FFTLog-and-Beyond` module for simulated DES Y6 and LSST Y1 analyses.[^raw]
- [DES Year 6 (DES Y6)](../entities/des-y6.md) — Simulated survey configuration ($\Omega_{\rm survey} = 5000\,\text{deg}^2$, $\sigma_e = 0.279$, 5 lens/source tomographic bins) used for likelihood forecasts.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Simulated LSST Y1 survey configuration ($\Omega_{\rm survey} = 12300\,\text{deg}^2$, $\sigma_e = 0.26$, 5 lens/source tomographic bins) used for accuracy and likelihood forecasts.[^raw]
- [Planck Collaboration](../entities/planck.md) — Planck 2018 (TT,TE,EE+lowE+lensing+BAO) $n_{\rm s}$ uncertainty ($\sigma = 0.0038$) used as an informative Gaussian prior.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Photometric $3\times 2$pt survey motivating non-Limber modeling.[^raw]
- [DES Year 6 (DES Y6)](../entities/des-y6.md) — Forecasted survey setup for evaluating Limber biases.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Forecasted LSST Y1 survey setup.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration baseline $3\times 2$pt analysis context.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Current weak-lensing photometric survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Current deep weak-lensing photometric survey.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space-based photometric/spectroscopic survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Upcoming space-based photometric survey.[^raw]
- **SPHEREx** (`entities/spherex`, candidate) — Upcoming all-sky spectrophotometric survey.[^raw]
- [Planck Collaboration](../entities/planck.md) — CMB experiment providing the $n_{\rm s}$ prior.[^raw]
- **AngPow** (`entities/angpow`, candidate) — Competing Clenshaw-Curtis-Chebyshev quadrature code for non-Limber angular power spectra.[^raw]
- **FFTLog-and-Beyond** (`entities/fftlog-and-beyond`, candidate) — Public Python/C code introduced in this work.[^raw]
- [CosmoLike](../entities/cosmolike.md) — Integrated likelihood framework.[^raw]

## Concepts Covered

- **Non-Limber Angular Power Spectra** (`concepts/non-limber-angular-power-spectra`, candidate) — Exact evaluation of $C_\ell^{ab}$ beyond the Dirac-delta Bessel approximation via linear/nonlinear splitting.[^raw]
- **Limber Approximation** (`concepts/limber-approximation`, candidate) — Small-angle/broad-window approximation $j_\ell(x) \simeq \sqrt{\pi/(2\ell+1)}\delta(\ell+1/2-x)$ and its parameter biases in $2\times 2$pt/$3\times 2$pt.[^raw]
- **FFTLog** (`concepts/fftlog`, candidate) — Power-law FFT decomposition of Hankel transforms, extended here to $j'_\ell$, $j''_\ell$, and $j^{(n)}_\ell$.[^raw]
- **Galaxy Clustering** (`concepts/galaxy-clustering`, candidate) — Angular auto-correlations $C_\ell^{\rm gg}$ including density, RSD, and magnification contributions.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Cross-correlation $C_\ell^{\rm ge}$ between lens galaxy positions and source shear.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Shear-shear correlations included in $3\times 2$pt forecasts.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Linear RSD transfer function $\Delta_\ell^{\rm RSD}$ involving $j''_\ell(k\chi)$.[^raw]
- **Lensing Magnification** (`concepts/lensing-magnification`, candidate) — Magnification bias contribution $\Delta_\ell^{\rm M}$ parameterized by $b_{\rm mag}$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Included in the simulated $3\times 2$pt model via $a_{\rm IA}$ and $\eta$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Tomographic lens and source redshift distributions and shift parameters $\Delta_{z,{\rm lens}}^i, \Delta_{z,{\rm source}}^i$.[^raw]

## Limitations & Caveats

- The baseline formalism assumes a flat cosmology; curved cosmologies require modifying the selection/transfer functions and replacing spherical Bessel functions with hyperspherical Bessel functions.[^raw]
- The separation of $P_{\rm lin}(k, z_1, z_2) = P_{\rm lin}(k, 0) G(z_1) G(z_2)$ relies on scale-independent linear growth (approximations for scale-dependent growth are addressed separately in \S\ref{subsubsec:scale-dep}).[^raw]
- Applying the Limber approximation to the nonlinear term $(P_\delta - P_{\rm lin})$ requires that the nonlinear scale $k_{\rm cr}$ satisfies $k_{\rm cr} \gg 1/\Delta\chi$ (or $k_{\rm cr} \gg |\bar{\chi}_1 - \bar{\chi}_2|/(\Delta\chi_1 \Delta\chi_2)$ for unequal bins).[^raw]
- The main derivation assumes a linear galaxy bias model $b(z)$ with nonlinear matter power spectrum, though the authors note the same linear/nonlinear split can be applied to perturbative bias expansions.[^raw]
- In the likelihood forecasts, dark energy equation-of-state parameters ($w_0 = -1, w_a = 0$) and neutrino mass ($\sum m_\nu = 0$) are held fixed.[^raw]

## Key Figures

- `cl_nl_lim_approx.pdf` — Fractional differences $\epsilon_\ell$ between $C_\ell^{\rm DD}$ and $C_\ell^{\rm scaled}$ (solid) and against the full Limber $C_\ell^{\rm DD}$ (dashed) for $\ell \le 50$ across the 5 LSST Y1 lens tomographic bins.[^raw]
- `fft_bf_cls.pdf` — Comparison of non-Limber galaxy clustering angular power spectra from the FFTLog method versus brute-force quadrature.[^raw]
- `fft_bf_gls.pdf` — Comparison of non-Limber GGL angular power spectra for 5 LSST Y1 bin combinations from the FFTLog method versus brute-force quadrature.[^raw]
- `fft_bf_more.pdf` — Remaining 20 LSST Y1 lens-source bin combinations of $C_\ell^{\rm ge}$ up to $\ell = 90$ comparing FFT, brute-force, and Limber results, with fractional differences `(BF/FFT - 1)` mostly within $1\%$.[^raw]
- `nz.pdf` — Lens and source tomographic redshift distributions $n_z(z)$ used in the forecasts.[^raw]
- `lssty1_contour_2x2_lim_vs_nolim_w.pdf` — LSST Y1 parameter contours comparing Limber and non-Limber $2\times 2$pt analyses.[^raw]
- `lssty1_contour_lim_2x2_priors.pdf` — LSST Y1 $1\sigma$ and $2\sigma$ contours for Limber $2\times 2$pt fits to a non-Limber data vector under flat vs. $1\times$Planck $n_{\rm s}$ priors, illustrating shifts in $\Omega_{\rm m}$ and $\sigma_8$.[^raw]
- `lssty1_contour_lim_2x2_shear_3x2_datavnolim.pdf` — LSST Y1 contours comparing Limber $2\times 2$pt, cosmic shear, and $3\times 2$pt fits against a non-Limber data vector.[^raw]
- `desy6_contour_lim_2x2_shear_3x2_datavnolim.pdf` — DES Y6 contours comparing Limber $2\times 2$pt, cosmic shear, and $3\times 2$pt fits against a non-Limber data vector.[^raw]

[^raw]: Fang, Xiao (2020). "Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing." 2020JCAP...05..010F.
