---
type: Source
title: "Shapes and Shears, Stars and Smears: Optimal Measurements for Weak Lensing"
description: "Develops a geometric framework for shear space and a Laguerre-expansion methodology for optimal galaxy shape measurement, PSF deconvolution, and noise-induced bias correction in weak gravitational lensing."
tags: ["weak-lensing", "shape-measurement", "psf-correction"]
aliases: ["2002AJ....123..583B", "astro-ph/0107431"]
bibcode: "2002AJ....123..583B"
arxiv: "astro-ph/0107431"
doi: "10.1086/338085"
year: 2002
first_author: "Bernstein, G. M."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002AJ....123..583B"
sources:
  - id: "raw"
    resource: "../../raw/2002AJ....123..583B"
    title: "Shapes and Shears, Stars and Smears: Optimal Measurements for Weak Lensing"
    author: "human:bernstein"
    last_modified: "2002-01-01T00:00:00Z"
---

# Bernstein (2002): Shapes and Shears, Stars and Smears: Optimal Measurements for Weak Lensing

## Summary
Bernstein & Jarvis (2002) present a theoretical and analytical framework for optimally measuring weak gravitational shear from galaxy images in the presence of pixel noise, spatially varying point-spread functions (PSFs), and image distortions.[^raw] Motivated by the fact that weak lensing shears are typically $0.2\text{--}1\%$ (and at most a few percent) while intrinsic galaxy shape variations are $\sim 30\%$ and optical/atmospheric PSF distortions reach $1\text{--}10\%$, the authors formulate shape measurement as an estimation problem on a non-Euclidean shear manifold.[^raw]

To handle PSF convolution and image transformations analytically, the paper decomposes both galaxy images and PSFs into orthogonal 2D Laguerre expansions (a 2D generalization of the Edgeworth expansion).[^raw] Within this basis, translations, dilations, shears, and convolutions become linear matrix operations computed via fast recursion relations, enabling PSF symmetrization via spatially varying convolution kernels, arbitrary-order deconvolution, and second-order kurtosis-corrected dilution factors.[^raw] The paper also identifies noise-induced selection and centroid biases (from noise rectification) that affect weak lensing measurements even under exact PSF deconvolution, and outlines an end-to-end pipeline from raw images to calibrated shear estimates.[^raw]

## Key Claims & Measurements
- Weak gravitational shear signals are typically $0.2\text{--}1\%$ (at most a few percent), whereas intrinsic galaxy shape noise is $\sigma_{SN} \equiv \langle e^2/2 \rangle^{1/2} \approx 0.3$ ($S/N \sim 1/30$ per galaxy), and optical/atmospheric systematic distortions are $1\text{--}10\%$ (up to 50 times larger than the lensing signal).[^raw]
- Background galaxy sky density scales with apparent magnitude $m$ as $10^{\alpha m}$ with $0.3 \lesssim \alpha \lesssim 0.4$, meaning reductions in ellipticity measurement noise $\sigma_e$ directly expand usable sample size $N$ or reduce required exposure times.[^raw]
- Exploiting lensing magnification in the weak-lensing regime would require absolute photometry much better than $0.01\text{ mag}$ accuracy, whereas shear measurements probe deviations around a zero mean.[^raw]
- If the intrinsic galaxy ellipticity distribution has a cusp or pole at $e=0$ (e.g., circular disk galaxies), shear accuracy can surpass the canonical $\sigma_{SN}/\sqrt{N}$ floor as measurement noise decreases.[^raw]
- 2D Laguerre expansion coefficients under translation, dilation, shear, and PSF convolution obey separable recursion relations, and for a unit-flux circular Gaussian PSF the convolution matrix is block-diagonal and upper triangular with a closed-form inverse.[^raw]
- A second-order PSF dilution correction $R = 1 - s_\star^2 / s_o^2$ incorporates galaxy and PSF kurtosis $a_4 = b_{22}/b_{00}$ via $s^2 \equiv \frac{1-a_4}{1+a_4}\sigma^2\cosh\eta$.[^raw]

## Key Equations & Formalism
- **Linearized Lensing Amplification Matrix**:
  $$\frac{d\mathbf{x}}{d\mathbf{u}} = \mu \mathbf{S} \mathbf{R}$$
  where $\mathbf{x}$ is the observed angular position, $\mathbf{u}$ is the source-plane position, $\mu$ is the scalar magnification, $\mathbf{R}$ is a rotation matrix, and $\mathbf{S}$ is a unit-determinant symmetric shear matrix.[^raw]
- **Conformal Shear and Standard Shear Parameterizations**:
  $$\mathbf{S}_\eta = \begin{pmatrix} e^{\eta/2} & 0 \\ 0 & e^{-\eta/2} \end{pmatrix}, \qquad q = e^{-\eta}, \qquad \delta = \tanh\eta, \qquad g = \tanh\frac{\eta}{2}$$
  where $\eta$ is the conformal shear, $q \equiv b/a$ is the axis ratio, $\delta$ is the distortion, and $g$ is the reduced shear.[^raw]
- **Non-Abelian 2D Shear Addition** ($\boldsymbol{\eta}_3 = \boldsymbol{\eta}_2 \oplus \boldsymbol{\eta}_1$):
  $$\cosh\eta_3 = \cosh\eta_2 \cosh\eta_1 + \sinh\eta_2 \sinh\eta_1 \cos(\theta_2 - \theta_1)$$
  where $\boldsymbol{\eta} \equiv (\eta_+, \eta_\times) = (\eta\cos\theta, \eta\sin\theta)$ with position angle $\beta = \theta/2$.[^raw]
- **Laguerre Convolution Deconvolution Ratio**:
  $$D \equiv \frac{\sigma_i^2}{\sigma_o^2} = \frac{\sigma_i^2}{\sigma_i^2 + \sigma_\star^2} = 1 - \frac{\sigma_\star^2}{\sigma_o^2}$$
  where $\sigma_i$, $\sigma_\star$, and $\sigma_o$ are the Laguerre scale sizes of the intrinsic image, PSF, and convolved observed image, respectively.[^raw]
- **Second-Order Kurtosis-Corrected PSF Dilution**:
  $$\mathbf{e}_i = \frac{\mathbf{e}_o}{R}, \qquad R = 1 - \frac{s_\star^2}{s_o^2}, \qquad s^2 \equiv \frac{1 - a_4}{1 + a_4} \sigma^2 \cosh\eta$$
  where $\mathbf{e}_i$ and $\mathbf{e}_o$ are the intrinsic and observed ellipticities, $R$ is the resolution factor, and $a_4 = b_{22}/b_{00}$ is the kurtosis measure.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{x}, \mathbf{u}$ | Observed and source-plane angular positions | angular |
| $\mu$ | Scalar lensing magnification | dimensionless |
| $\mathbf{S}, \mathbf{R}$ | Symmetric unit-determinant shear matrix and orthogonal rotation matrix | dimensionless |
| $\eta, \boldsymbol{\eta}$ | Conformal shear and 2D shear vector $(\eta_+, \eta_\times)$ | dimensionless |
| $q$ | Ellipse axis ratio $b/a = e^{-\eta}$ | dimensionless |
| $\delta$ | Distortion $(a^2 - b^2)/(a^2 + b^2) = \tanh\eta$ | dimensionless |
| $g$ | Reduced shear $\gamma/(1-\kappa) = \tanh(\eta/2)$ | dimensionless |
| $\sigma_{SN}$ | Intrinsic RMS shape noise $\langle e^2/2\rangle^{1/2} \approx 0.3$ | dimensionless |
| $\sigma_e$ | Ellipticity measurement noise per galaxy | dimensionless |
| $b_{pq}$ | 2D Laguerre expansion coefficients of an image | flux / basis units |
| $\sigma_i, \sigma_\star, \sigma_o$ | Laguerre scale radii of intrinsic galaxy, PSF, and observed image | angular / pixels |
| $D$ | Deconvolution ratio $\sigma_i^2 / (\sigma_i^2 + \sigma_\star^2)$ | dimensionless |
| $R$ | PSF dilution resolution factor $1 - s_\star^2 / s_o^2$ | dimensionless |
| $a_4$ | Kurtosis parameter $b_{22}/b_{00}$ | dimensionless |

## Data, Mocks & Tools Used
- Theoretical and analytical methodology paper; no specific survey dataset or mock catalog from the controlled vocabulary is analyzed in the provided text, with code implementation and empirical verification deferred to a companion paper (`Paper2`).[^raw]

## Entities Mentioned
- No canonical survey, telescope, simulation, or code entities from the controlled vocabulary are explicitly named in the provided paper excerpt; the methodology is contrasted with the KSB method, Kaiser (2000), and Refregier (2001).[^raw]

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Core focus: PSF anisotropy removal via symmetrizing convolution kernels, Laguerre-basis deconvolution, and kurtosis-corrected PSF dilution ($R$).
- [Cosmic Shear](../concepts/cosmic-shear.md) — Motivation for sub-percent shear calibration and traceable measurement-noise subtraction in cosmic matter power spectrum measurements.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Traceable per-galaxy ellipticity error distributions and shear uncertainty propagation.

## Limitations & Caveats
- When measurement noise is present, closed-form expressions for the shear calibration and uncertainty require approximations, so the goal of a fully simulation-free calibration from data alone is not completely satisfied.[^raw]
- The linearized lensing map $\mathbf{u} = (d\mathbf{u}/d\mathbf{x})\mathbf{x} + \mathbf{u}_0$ breaks down near lensing caustics.[^raw]
- Noise-induced selection biases and centroid biases (arising from noise rectification) can bias weak lensing measurements even when exact PSF deconvolution is achievable.[^raw]
- The second-order dilution formula for $R$ assumes homologous elliptical isophotes with $\eta \ll 1$ and small PSF size $\sigma_\star \ll \sigma_i$, extended to finite dilution/ellipticity via an ansatz.[^raw]

## Key Figures
- `flowchart.eps` — Flowchart summarizing the conversion of raw image data into optimized, calibrated lensing shear measurements (Section 8).[^raw]
- `cb.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `emap.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `epe.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `nuvsn_jpg.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `pe_jpg.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `persp_jpg.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `psi_jpg.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]
- `response.eps` — Figure in raw directory (caption in truncated middle sections of paper text).[^raw]

[^raw]: Bernstein, G. M. (2002). "Shapes and Shears, Stars and Smears: Optimal Measurements for Weak Lensing." 2002AJ....123..583B.
