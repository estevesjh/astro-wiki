---
type: Source
title: "Shear calibration biases in weak-lensing surveys"
description: "Quantifies PSF non-Gaussianity and shear selection calibration biases in weak-lensing shape estimators and introduces the re-Gaussianization PSF-correction method."
tags: ["weak-lensing", "psf-correction", "shear-calibration"]
aliases: ["2003MNRAS.343..459H", "astro-ph/0301054"]
bibcode: "2003MNRAS.343..459H"
arxiv: "astro-ph/0301054"
doi: "10.1046/j.1365-8711.2003.06683.x"
year: 2003
first_author: "Hirata, Christopher"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2003MNRAS.343..459H"
sources:
  - id: "raw"
    resource: "../../raw/2003MNRAS.343..459H"
    title: "Shear calibration biases in weak-lensing surveys"
    author: "human:hirata"
    last_modified: "2003-01-01T00:00:00Z"
---

# Hirata (2003): Shear calibration biases in weak-lensing surveys

## Summary

This paper investigates overall shear calibration biases arising from converting observed, PSF-convolved galaxy images into gravitational shear estimators in weak-lensing surveys.[^raw] Unlike spatially varying PSF anisotropy, overall multiplicative calibration biases do not appear in standard systematics tests such as $E/B$-mode decomposition or star-galaxy correlation checks when seeing is uniform across a field, yet they directly bias cosmological parameters such as the linear fluctuation amplitude $\sigma_8$.[^raw] The author shows that PSF non-Gaussianity—such as diffraction rings in space-based imaging or Kolmogorov turbulence tails ($g \propto r^{-11/3}$) in ground-based observations—can induce up to a 15 per cent error on $\sigma_8$ depending on the PSF-correction method.[^raw]

To address this, the paper generalizes the circular Laguerre (shapelet) expansion to elliptical Gaussian adaptive moments and develops two perturbative PSF-correction schemes: a "linear" first-order moment correction (extending the Bernstein & Jarvis 2002 framework for radial fourth moments) and a real-space "re-Gaussianization" method.[^raw] In simulation comparisons across existing methods (including KSB95 with Luppino & Kaiser pre-seeing polarizability, Bernstein & Jarvis 2002, and the linear method), re-Gaussianization reduces the shear calibration error to order 1 per cent even for poorly resolved galaxies.[^raw]

The paper also identifies a new type of shear selection bias: because object-detection algorithms preferentially detect circular objects, galaxies aligned orthogonally to the intrinsic shear are preferentially selected.[^raw] This effect leads to up to roughly an 8 per cent underestimation of the shear signal, depends on detection threshold and galaxy-to-PSF angular size ratio, and is expected to scale with redshift, biasing growth-factor extraction unless explicitly corrected.[^raw]

## Key Claims & Measurements

- PSF non-Gaussianity can induce up to a 15 per cent error on the linear matter fluctuation amplitude $\sigma_8$ depending on the weak-lensing shape measurement method, potentially explaining discrepancies among early cosmic shear $\sigma_8$ determinations.[^raw]
- Standard null tests such as the $45^\circ$ rotation test ($E/B$ decomposition) and stellar PSF calibration cannot detect overall multiplicative shear calibration biases or shear selection bias.[^raw]
- The real-space re-Gaussianization method reduces shear calibration error to of order 1 per cent even for poorly resolved galaxies.[^raw]
- A newly identified shear selection bias—caused by detection algorithms preferentially selecting circularized galaxies aligned orthogonally to the intrinsic shear—underestimates the lensing signal by up to roughly 8 per cent and scales with redshift, inducing errors in growth-factor measurements if uncorrected.[^raw]
- Ground-based PSFs exhibit a power-law wing $g \propto r^{-11/3}$ from Kolmogorov turbulence at large radii, which enters the galaxy weight function when the galaxy size is comparable to or larger than the PSF and degrades moment-based corrections that weight the PSF only on the PSF core scale.[^raw]

## Key Equations & Formalism

- **Adaptive Moments and Ellipticity Definition**: Minimizing the least-squares Gaussian residual defines the adaptive centroid $\mathbf{x}_0$ and covariance matrix $\mathbf{M}$ with elliptical Gaussian weight $w(\mathbf{x}) = \exp[-\frac{1}{2}(\mathbf{x}-\mathbf{x}_0)^T \mathbf{M}^{-1} (\mathbf{x}-\mathbf{x}_0)]$, yielding the spin-2 ellipticity tensor $\mathbf{e} = (e_+, e_\times)$ and trace $T^{(I)}$:
  $$M_{ij} = 2 \frac{\int_{\mathbf{R}^2} (\mathbf{x}-\mathbf{x}_0)_i (\mathbf{x}-\mathbf{x}_0)_j w(\mathbf{x}) I(\mathbf{x}) \,\mathrm{d}^2\mathbf{x}}{\int_{\mathbf{R}^2} w(\mathbf{x}) I(\mathbf{x}) \,\mathrm{d}^2\mathbf{x}}, \quad e^{(I)}_+ = \frac{M_{xx}-M_{yy}}{T^{(I)}}, \quad e^{(I)}_\times = \frac{2M_{xy}}{T^{(I)}}, \quad T^{(I)} = M_{xx}+M_{yy}$$
  where $I(\mathbf{x})$ is the measured galaxy image.[^raw]

- **Elliptical Laguerre Basis Functions**: Transforming coordinates via $(u, v)^T = \mathbf{M}^{-1/2} (x, y)^T$ with $D = \det(\mathbf{M})$ gives orthonormal basis functions:
  $$\psi_{pq}(u,v) = \frac{1}{\sqrt{\pi D \cdot p!q!}} e^{-(u^2+v^2)/2} \Lambda_{pq}(u,v)$$
  where $\Lambda_{pq}(u,v)$ are two-variable polynomials with angular momentum quantum number $m = p - q$ and order $N = p + q$, and adaptive moments force reduced coefficients $\beta_{01} = \beta_{11} = \beta_{02} = 0$.[^raw]

- **Linear PSF Correction ($\bar{L} = \{22\}$)**: After circularizing the PSF best-fit Gaussian and aligning the measured galaxy along the $x$-axis ($e^{(I)}_\times = 0$), the intrinsic galaxy ellipticity and resolution factor $R$ corrected for radial kurtosis ($\beta_{22}$) are:
  $$e^{(f)}_+ = \frac{-\eta + (1-2\mu)e^{(I)}}{1 - 2\mu - \eta e^{(I)} - T_g/T_I}, \qquad R = \frac{1 - 2\mu - \eta e^{(I)} - T_g/T_I}{-\eta + (1-2\mu)e^{(I)}} e^{(I)}$$
  where $T_g$ and $T_I$ are the PSF and observed image traces, $\mu = c_{11}/c_{00}$ is the dilation correction, and $\eta = 2\sqrt{2}\,c_{02}/c_{00}$ is the shear correction from non-Gaussianity.[^raw]

- **KSB95 / Luppino & Kaiser Pre-Seeing Shear Polarizability**: In circular Laguerre moments ($b_{11} = 0$), the pre-seeing shear polarizability hypertensor accounting for finite PSF size is:
  $$[P^\gamma]_{\alpha\beta} = [P^{\mathrm{sh}}(I)]_{\alpha\beta} - [P^{\mathrm{sm}}(I)]_{\alpha\gamma} [P^{\mathrm{sh}-1}(g)]_{\gamma\delta} [P^{\mathrm{sm}}(g)]_{\delta\beta}$$
  where $P^{\mathrm{sh}}$ and $P^{\mathrm{sm}}$ are the shear and smear polarizability hypertensors of the measured galaxy $I$ and PSF $g$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f(\mathbf{x})$ | Intrinsic (pre-seeing) galaxy surface brightness profile | flux per unit solid angle |
| $g(\mathbf{x})$ | Point spread function (PSF) profile | normalized integral |
| $I(\mathbf{x})$ | Observed PSF-convolved galaxy image | flux per unit solid angle |
| $\mathbf{M}$ | Adaptive second-moment covariance matrix | $\mathrm{arcsec}^2$ or $\mathrm{pixel}^2$ |
| $T^{(I)}, T_g$ | Trace of adaptive covariance matrix ($M_{xx}+M_{yy}$) | $\mathrm{arcsec}^2$ or $\mathrm{pixel}^2$ |
| $\mathbf{e} = (e_+, e_\times)$ | Spin-2 ellipticity tensor from adaptive moments | dimensionless |
| $R$ | Resolution factor relating observed and intrinsic ellipticity | dimensionless |
| $\psi_{pq}(u,v)$ | Elliptical Laguerre basis function of indices $(p,q)$ | inverse length |
| $\beta_{pq}$ | Reduced Laguerre expansion coefficient ($b_{pq}/b_{00}$) | dimensionless |
| $\mu, \eta$ | Perturbative dilation and shear corrections from non-Gaussianity | dimensionless |
| $P^{\mathrm{sh}}, P^{\mathrm{sm}}$ | KSB shear and smear polarizability hypertensors | dimensionless |
| $P^\gamma$ | Luppino & Kaiser pre-seeing shear polarizability hypertensor | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Motivation for the linear PSF-correction method tailored to SDSS PHOTO adaptive moments.[^raw]
- **Image Simulations** (`entities/image-simulations`, candidate) — Used to compare KSB95, Bernstein & Jarvis (2002), linear PSF correction, and re-Gaussianization across galaxy sizes, ellipticities, and PSF models (details in truncated simulation section).[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced for PHOTO reduction weak-lensing pipeline.[^raw]
- [CFHT Legacy Survey (CFHTLS)](../entities/cfhtls.md) — Mentioned as an upcoming wide-field cosmic shear survey.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Mentioned as a proposed deep, wide-area weak-lensing project.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Referenced under its early name DMT/LSST as a proposed future survey.[^raw]
- **NOAO Deep Survey** (`entities/noao-deep-survey`, candidate) — Mentioned as an upcoming weak-lensing survey.[^raw]
- **Deep Lens Survey** (`entities/deep-lens-survey`, candidate) — Mentioned as an upcoming weak-lensing survey.[^raw]
- **SNAP** (`entities/snap`, candidate) — Mentioned as a proposed space-based weak-lensing mission.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe affected by multiplicative shear calibration and selection biases.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Core focus: PSF dilution, PSF non-Gaussianity (diffraction rings and Kolmogorov $r^{-11/3}$ wings), and adaptive moment / re-Gaussianization corrections.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Noted as an additional weak-lensing systematic alongside calibration and selection biases.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift distribution errors noted as an additional weak-lensing systematic.[^raw]
- **Shear Calibration Bias** (`concepts/shear-calibration-bias`, candidate) — Multiplicative errors in converting observed galaxy shapes to shear estimators.[^raw]
- **Shear Selection Bias** (`concepts/shear-selection-bias`, candidate) — Preferential detection of galaxies aligned orthogonally to the intrinsic shear, causing up to ~8% signal underestimation.[^raw]

## Limitations & Caveats

- Truncating the Laguerre expansion in the linear PSF-correction method (e.g., $\bar{L} = \{22\}$) neglects higher-order radial moments ($\beta_{33}, \beta_{44}$) and angular moments ($p \neq q$), which can matter for realistic PSFs and non-concentric galaxy isophotes.[^raw]
- Higher-order perturbative corrections or direct matrix-inversion deconvolution risk amplifying pixel noise or producing unstable shear estimators if not carefully regularized.[^raw]
- Circularizing the best-fit Gaussian to the PSF via a shear transformation does not increase PSF size like a rounding kernel, but leaves spin-2 moments beyond $b_{02}$ unremoved.[^raw]
- Shear selection bias depends on the detection threshold and relative galaxy-to-PSF angular size and cannot be diagnosed by $E/B$-mode null tests, requiring explicit simulation-based calibration.[^raw]
- Note on available text: middle sections of the raw LaTeX source (between Section 2.3 and Appendix B, including the simulation comparison and shear selection bias sections) were truncated in the input excerpt.[^raw]

## Key Figures

- `figure1.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure2.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure3.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure4.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure5.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure6.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure7.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]
- `figure8.eps` — Extracted figure from the raw directory (caption/details in truncated section).[^raw]

[^raw]: Hirata, Christopher (2003). "Shear calibration biases in weak-lensing surveys." 2003MNRAS.343..459H.
