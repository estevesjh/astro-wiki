---
type: Source
title: "Planck 2018 results. VIII. Gravitational lensing"
description: "Final Planck full-mission CMB gravitational lensing reconstruction over ~70% of the sky, achieving a 40-sigma lensing power spectrum detection, 9-sigma polarization-only detection, joint CIB lensing maps, delensing, and cosmological parameter constraints."
tags: ["cmb-lensing", "cosmology", "planck"]
aliases: ["2020A&A...641A...8P", "1807.06210"]
bibcode: "2020A&A...641A...8P"
arxiv: "1807.06210"
doi: "10.1051/0004-6361/201833886"
year: 2020
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020A&A...641A...8P"
sources:
  - id: "raw"
    resource: "../../raw/2020A&A...641A...8P"
    title: "Planck 2018 results. VIII. Gravitational lensing"
    author: "human:planck"
    last_modified: "2020-01-01T00:00:00Z"
---

# Planck Collaboration (2020): Planck 2018 results. VIII. Gravitational lensing

## Summary
This paper presents the final official [Planck Collaboration](../entities/planck.md) full-mission cosmic microwave background (CMB) gravitational lensing reconstruction analysis, using the 2018 High Frequency Instrument (HFI) maps and the foreground-cleaned SMICA CMB temperature and polarization maps over roughly 70% of the sky.[^raw] Compared to the 2015 release, the analysis introduces an updated mask that reduces point-source contamination, a faster real-space spin-1 quadratic estimator implementation, a multiplicative Monte Carlo band-power correction, and anisotropic noise filtering for polarization.[^raw]

The baseline minimum-variance (MV) reconstruction combining temperature and polarization yields the most significant detection of CMB lensing to date at $40\,\sigma$ over the conservative multipole range $8 \le L \le 400$ on 67% of the sky, while polarization alone yields a $9\,\sigma$ detection.[^raw] Combining the CMB lensing reconstruction with high-frequency [Planck](../entities/planck.md) maps tracing the cosmic infrared background (CIB) over 58% of the sky produces an improved realization of the lensing potential down to small scales, enabling the detection of CMB acoustic peak sharpening at $15\,\sigma$ ($11\,\sigma$ from Planck lensing alone) and a $9\,\sigma$ reduction in lensing $B$-mode power via delensing.[^raw]

From the Planck lensing likelihood alone, the paper places a 3.5% constraint on $\sigma_8 \Omega_{\rm m}^{0.25}$, which exhibits a flatter degeneracy direction than lower-redshift galaxy weak lensing ($\sigma_8 \Omega_{\rm m}^{0.5}$).[^raw] Combining Planck lensing with [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) and a baryon density prior yields tight constraints on $\sigma_8$, $\Omega_{\rm m}$, and $H_0$, while combining with [DES Year 1](../entities/des-y1.md) lensing breaks parameter degeneracies to deliver the tightest lensing-only constraints on these parameters.[^raw]

## Key Claims & Measurements
- **Minimum-variance lensing detection:** $40\,\sigma$ detection of the CMB lensing power spectrum over $8 \le L \le 400$ on $67\%$ of the sky using the baseline MV estimator.[^raw]
- **Polarization-only lensing detection:** $9\,\sigma$ detection of the CMB lensing power spectrum from polarization alone, improved by new inhomogeneous noise filtering.[^raw]
- **Joint CMB + CIB lensing map:** Best-estimate lensing potential reconstructed over $58\%$ of the sky by combining Planck CMB lensing with high-frequency CIB maps.[^raw]
- **Delensing detections:** Acoustic peak sharpening detected at $11\,\sigma$ using Planck lensing alone and $15\,\sigma$ when combined with the CIB (removing $\sim 40\%$ of the lensing effect), alongside a $9\,\sigma$ detection of reduced $B$-mode polarization power.[^raw]
- **Cosmological parameter constraint:** $3.5\%$ constraint on $\sigma_8 \Omega_{\rm m}^{0.25}$ from the Planck lensing likelihood alone.[^raw]
- **Mask and point-source reduction:** Improved unapodized mask reduces the point-source bias correction amplitude by a factor of $1.9$ relative to 2015, leaving a marginal $1.7\,\sigma$ detection of point-source contamination.[^raw]
- **Filtering and estimator approximations:** Neglecting $C_\ell^{TE}$ in $\mathrm{Cov}^{-1}$ during independent $T$ and polarization filtering increases reconstruction noise by $3\%$ on $L \le 400$ and causes MV $N^{(0)}$ to exceed $TT$ $N^{(0)}$ by at most $2\%$ at $L \simeq 1000$ and above; including $B^{\rm WF}$ in the quadratic estimator changes band powers and covariances by at most $0.4\%$ (polarization-only) and $0.05\%$ (MV).[^raw]
- **Curl null test:** A $\sim 3\,\sigma$ deficit of curl power persists on small scales across analysis choices, motivating the restriction of baseline cosmology results to $8 \le L \le 400$ (while also releasing the aggressive $8 \le L \le 2048$ likelihood).[^raw]

## Key Equations & Formalism
- **Wiener-filtered CMB multipoles:**
  $$
  \begin{pmatrix} T^{\rm WF} \\ E^{\rm WF} \\ B^{\rm WF} \end{pmatrix} \equiv C^{\rm fid} \mathcal{T}^\dagger \mathrm{Cov}^{-1} \begin{pmatrix} T^{\rm dat} \\ {}_2P^{\rm dat} \\ {}_{-2}P^{\rm dat} \end{pmatrix}
  $$
  where $C^{\rm fid}$ is the fiducial lensed CMB spectrum matrix, $\mathcal{T} \equiv \mathcal{B}\mathcal{Y}$ is the transfer function combining beam/pixel convolution $\mathcal{B}$ and spin-weighted spherical harmonics $\mathcal{Y}$, and $\mathrm{Cov} = \mathcal{T} C^{\rm fid} \mathcal{T}^\dagger + N$ is the pixel-space covariance.[^raw]
- **Spin-1 real-space quadratic lensing displacement estimator:**
  $$
  {}_1\hat{d}(\hat{\mathbf{n}}) = -\sum_{s = 0,\pm 2} {}_{-s}\bar{X}(\hat{\mathbf{n}}) \left[\eth_s X^{\rm WF}\right]\!(\hat{\mathbf{n}})
  $$
  where $\bar{X}(\hat{\mathbf{n}}) \equiv [\mathcal{B}^\dagger \mathrm{Cov}^{-1} X^{\rm dat}]\!(\hat{\mathbf{n}})$ are the inverse-variance-weighted maps and $\eth_s X^{\rm WF}$ are spin-raised gradients of the Wiener-filtered maps, decomposed into gradient ($\hat{g}_{LM}$) and curl ($\hat{c}_{LM}$) multipoles.[^raw]
- **Mean-field-subtracted and normalized lensing potential:**
  $$
  \hat{\phi}_{LM} \equiv \frac{1}{\mathcal{R}^\phi_L} \left(\hat{g}_{LM} - \langle \hat{g}_{LM} \rangle_{\rm MC}\right)
  $$
  where $\mathcal{R}^\phi_L$ is the analytic isotropic full-sky response function and $\langle \hat{g}_{LM} \rangle_{\rm MC}$ is the Monte Carlo mean-field bias (estimated from 300 simulations for maps, or 30 independent simulations per map for cross-spectrum estimation).[^raw]
- **Bias-subtracted lensing power spectrum:**
  $$
  \hat{C}_L^{\phi\phi} \equiv \hat{C}_L^{\hat{\phi}_1\hat{\phi}_2} - \left.\Delta C_L^{\hat{\phi}_1\hat{\phi}_2}\right|_{\rm RDN0} - \left.\Delta C_L^{\hat{\phi}_1\hat{\phi}_2}\right|_{\rm N1} - \left.\Delta C_L^{\hat{\phi}_1\hat{\phi}_2}\right|_{\rm PS}
  $$
  subtracting realization-dependent disconnected noise ($\mathrm{RDN0}$), non-primary connected 4-point lensing bias ($N^{(1)}$), and unclustered point-source contamination ($\mathrm{PS}$).[^raw]
- **Binned convergence power spectrum with multiplicative Monte Carlo correction:**
  $$
  \hat{C}_{L_b}^{\kappa\kappa} \equiv \left(\sum_L \mathcal{B}_b^L \hat{C}_L^{\kappa\kappa}\right) \left(\frac{\sum_L \mathcal{B}_b^L C_L^{\kappa\kappa,\rm fid}}{\sum_L \mathcal{B}_b^L \langle \hat{C}_L^{\kappa\kappa} \rangle_{\rm MC}}\right)
  $$
  where $C_L^{\kappa\kappa} = L^2(L+1)^2 C_L^{\phi\phi}/4$ and $\mathcal{B}_b^L$ are approximate inverse-variance binning weights.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\phi_{LM}, \hat{\phi}_{LM}$ | True and reconstructed CMB lensing potential multipoles | dimensionless |
| $\kappa, C_L^{\kappa\kappa}$ | Lensing convergence and its angular power spectrum, $L^2(L+1)^2 C_L^{\phi\phi}/4$ | dimensionless |
| $\alpha^{\rm MV}_{LM}$ | Wiener-filtered MV lensing deflection scalar field, $\sqrt{L(L+1)}\hat{\phi}^{\rm MV}_{LM}$ | dimensionless |
| $\ell, L$ | CMB temperature/polarization multipole ($100 \le \ell \le 2048$) and lensing multipole ($8 \le L \le 400$ conservative) | dimensionless |
| $T, E, B$ | CMB temperature and $E$/$B$-mode polarization multipoles | $\mu\mathrm{K}$ (map units) |
| ${}_{\pm 2}P$ | Spin-$\pm 2$ polarization Stokes combination $Q \pm iU$ | $\mu\mathrm{K}$ (map units) |
| $\mathcal{R}^\phi_L$ | Isotropic full-sky lensing estimator response function | dimensionless |
| $N^{(0)}, \mathrm{RDN0}$ | Disconnected Gaussian noise bias and its realization-dependent estimator | dimensionless |
| $N^{(1)}, \mathrm{MCN1}$ | $\mathcal{O}(C_L^{\phi\phi})$ connected 4-point lensing bias and its simulation-based estimator | dimensionless |
| $\Omega_{LM}, C_L^{\Omega\Omega}$ | Curl-like deflection multipoles and power spectrum | dimensionless |
| $f_{\rm sky}$ | Unmasked sky fraction used in power-spectrum normalization ($0.67$ baseline MV) | dimensionless |
| $\sigma_8 \Omega_{\rm m}^{0.25}$ | Well-constrained amplitude-matter-density parameter combination for CMB lensing | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — 2018 HFI maps and **SMICA** (`entities/smica`, candidate) foreground-cleaned temperature and polarization CMB maps, plus high-frequency CIB maps.[^raw]
- **FFP10 Simulations** (`entities/ffp10`, candidate) — Planck Full Focal Plane simulations (300 realizations for released map mean-field subtraction; 60 independent realizations for cross-spectrum mean-field subtraction) used for bias removal and normalization.[^raw]
- **LensIt** (`entities/lensit`, candidate) — Public CMB lensing quadratic estimator toolbox implementing the real-space spin-1 estimators.[^raw]
- [HEALPix](../entities/healpix.md) — Spherical harmonic and pixelization framework used in map processing and lensing reconstruction.[^raw]
- [DES Year 1](../entities/des-y1.md) — First-year galaxy weak-lensing data from the [Dark Energy Survey (DES)](../entities/des.md) combined with Planck lensing to break the $\sigma_8$–$\Omega_{\rm m}$ degeneracy.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — Primary experiment providing the 2018 HFI, SMICA CMB, and CIB maps and FFP10 simulations.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Galaxy weak-lensing survey providing external low-redshift lensing data.[^raw]
- [DES Year 1](../entities/des-y1.md) — First-year DES lensing likelihood combined with Planck lensing for joint $\sigma_8$ and $\Omega_{\rm m}$ constraints.[^raw]
- **SMICA** (`entities/smica`, candidate) — Component-separated CMB map (and tSZ-deprojected variant) used as the baseline input.[^raw]
- **FFP10 Simulations** (`entities/ffp10`, candidate) — Simulation suite for mean-field, $N^{(0)}$, and multiplicative Monte Carlo corrections.[^raw]
- **LensIt** (`entities/lensit`, candidate) — Public quadratic estimator software package released alongside the analysis.[^raw]
- [HEALPix](../entities/healpix.md) — Pixelization and harmonic transform library used for sky maps.[^raw]

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Core physical signal reconstructed via quadratic estimators on $T$, $E$, and $B$ maps, plus joint CIB estimation and delensing.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — External galaxy clustering probe combined with Planck lensing and a baryon density prior to constrain $\sigma_8$, $\Omega_{\rm m}$, and $H_0$.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Lower-redshift galaxy weak lensing compared against CMB lensing ($\sigma_8 \Omega_{\rm m}^{0.5}$ vs. $\sigma_8 \Omega_{\rm m}^{0.25}$ degeneracy directions).[^raw]
- [S_8 / sigma_8 Tension](../concepts/s8-tension.md) — Amplitude parameter $\sigma_8$ and $\sigma_8 \Omega_{\rm m}^{0.25}$ constraints in comparison with low-redshift galaxy lensing surveys.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Band-power covariance modeling, Monte Carlo mean-field noise trade-offs, and $N^{(1)}$ deconvolution tests.[^raw]

## Limitations & Caveats
- **Small-scale curl deficit:** A $\sim 3\,\sigma$ deficit of curl power persists on small scales and appears correlated with sky direction, potentially indicating an unidentified instrumental or systematic effect (though it may be statistical).[^raw]
- **Small-scale foreground sensitivity ($L > 400$):** Reconstructed lensing power at $L > 400$ is less stable to foreground modeling and map choices, so baseline cosmology constraints are restricted to the conservative range $8 \le L \le 400$.[^raw]
- **Suboptimal baseline filtering:** Independently filtering temperature and polarization (neglecting $C_\ell^{TE}$ in $\mathrm{Cov}^{-1}$) and assuming isotropic noise in the baseline filter incur a $3\%$ noise penalty on $L \le 400$ and make MV $N^{(0)}$ up to $2\%$ higher than $TT$ $N^{(0)}$ at $L \gtrsim 1000$.[^raw]
- **CIB limitations:** While high-frequency CIB maps improve the lensing potential realization and delensing efficiency, the CIB does not provide robust independent information on the lensing power spectrum itself.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Planck Collaboration (2020). "Planck 2018 results. VIII. Gravitational lensing." 2020A&A...641A...8P.
