---
type: Source
title: "Dark Energy Survey year 3 results: point spread function modelling"
description: "Introduces the Piff (PSFs In the Full FOV) software package for sky-coordinate point-spread function modeling in the Dark Energy Survey Year 3 weak lensing analysis, reducing large-scale PSF shape-residual correlations by over an order of magnitude relative to Y1."
tags: ["weak-lensing", "psf-modeling", "des-y3"]
aliases: ["2021MNRAS.501.1282J", "2011.03409"]
bibcode: "2021MNRAS.501.1282J"
arxiv: "2011.03409"
doi: "10.1093/mnras/staa3679"
year: 2021
first_author: "Jarvis, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.501.1282J"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.501.1282J"
    title: "Dark Energy Survey year 3 results: point spread function modelling"
    author: "human:jarvis"
    last_modified: "2021-01-01T00:00:00Z"
---

# Jarvis (2021): Dark Energy Survey year 3 results: point spread function modelling

## Summary

This paper introduces **Piff** (`entities/piff`, candidate) (PSFs In the Full FOV), a modular Python software package developed to model the point-spread function (PSF) for the [Dark Energy Survey (DES)](../entities/des.md) [DES Year 3](../entities/des-y3.md) weak lensing analysis.[^raw] In the [DES Year 1](../entities/des-y1.md) analysis, PSF modeling with [PSFEx](../entities/psfex.md) in detector pixel coordinates left a non-negligible mean size offset and focal-plane residual patterns correlated with astrometric distortions in [DECam](../entities/decam.md) (including detector "tree rings").[^raw] **Piff** (`entities/piff`, candidate) addresses these limitations by fitting and interpolating the effective PSF (ePSF) directly in local tangent-plane sky coordinates $(u, v)$ using the world coordinate system (WCS) Jacobian transformation, supporting arbitrary non-FITS WCS solutions and multi-detector fitting across DECam's 62 $2\mathrm{k}\times 2\mathrm{k}$ CCDs.[^raw]

For DES Y3, **Piff** (`entities/piff`, candidate) (version 0.2.4) uses a $17 \times 17$ `PixelGrid` surface brightness model with $0.30\,\mathrm{arcsec}$ model pixels (about 15\% larger than the $0.263\,\mathrm{arcsec}$ data pixels), Lanczos interpolation kernels ($n=3$), and `centered-PSF` mode (`centered=True`), where stellar positions are treated as free parameters to absorb input astrometric uncertainties.[^raw] Diagnostic tests on Y3 reserve stars demonstrate substantially smaller PSF residuals than in Y1, with the large-scale $\rho_1$ shape-residual statistic reduced by more than an order of magnitude.[^raw] However, $g$-band rho statistics remain an order of magnitude or more higher than in $r$, $i$, and $z$, leading to the exclusion of $g$-band data from the DES Y3 weak lensing analysis.[^raw] The paper also outlines ongoing developments for [DES Year 6](../entities/des-y6.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), including a Zernike-based DECam optical wavefront model, a multi-component composite PSF (optical + atmospheric + CCD charge diffusion), `fixed-star` astrometry using [Gaia](../entities/gaia.md), and chromatic ($g-r$) PSF interpolation.[^raw]

## Key Claims & Measurements

- [DECam](../entities/decam.md) spans a $2.2\,\mathrm{deg}$ diameter field of view across 62 $2\mathrm{k}\times 2\mathrm{k}$ CCDs that are not perfectly coplanar, producing moderate PSF discontinuities at CCD boundaries.[^raw]
- [DES Year 1](../entities/des-y1.md) cosmic shear constrained $\sigma_8(\Omega_m/0.3)^{0.5}$ to 3.5\% uncertainty, requiring tighter control of PSF modeling systematics for [DES Year 3](../entities/des-y3.md).[^raw]
- The DES Y3 weak lensing PSF model uses **Piff** (`entities/piff`, candidate) v0.2.4 in sky coordinates $(u, v)$ with a $17 \times 17$ `PixelGrid` at $0.30\,\mathrm{arcsec}$ pixel scale (roughly 15\% larger than the $0.263\,\mathrm{arcsec}$ data pixels), Lanczos kernel order $n=3$, and `centered=True` (`centered-PSF`) mode.[^raw]
- The large-scale $\rho_1$ PSF shape-residual correlation in DES Y3 is more than an order of magnitude smaller than in DES Y1.[^raw]
- In the $g$ band, all five $\rho$ statistics are an order of magnitude or more larger than in the $r$, $i$, and $z$ bands (especially at large scales), attributed to differential chromatic refraction (DCR) or non-stellar contamination; consequently, $g$-band data are excluded from the DES Y3 weak lensing analysis.[^raw]
- A DECam optical wavefront model derived from out-of-focus "donut" exposures incorporates Zernike decompositions up to order 38 and fits 10 or 11 free parameters per in-focus exposure.[^raw]
- Switching the input PSF star catalog to [Gaia](../entities/gaia.md) would reduce the number of available PSF stars by roughly half, while eliminating galaxy contamination and enabling `fixed-star` mode with precise proper-motion- and parallax-corrected stellar positions.[^raw]

## Key Equations & Formalism

- **Sky-to-image coordinate transformation and WCS Jacobian pixel area:**
  $$I_\mathrm{image}(x,y) = I_\mathrm{sky}(u,v) \left| \begin{matrix} \frac{du}{dx} & \frac{dv}{dx} \\ \frac{du}{dy} & \frac{dv}{dy} \end{matrix} \right|$$
  where the determinant is the sky pixel area $A_\mathrm{pix}$, and the profile is normalized to unit flux ($\int du\,dv\,I_\mathrm{sky}(u,v) = \int dx\,dy\,I_\mathrm{image}(x,y) = 1$).[^raw]

- **Stellar pixel data model and log-likelihood:**
  $$d_{i\alpha} = f_i A_\mathrm{pix} I(u_{i\alpha}-u_i, v_{i\alpha}-v_i)$$
  $$-2 \log \mathcal{L}(\hat{\mathbf{d}}_i) = \sum_{\alpha \in i} \left[ \frac{(\hat{d}_{i\alpha} - d_{i\alpha})^2}{\sigma_{i\alpha}^2 + d_{i\alpha}} + \log\left(\sigma_{i\alpha}^2 + d_{i\alpha}\right) \right]$$
  where $\hat{d}_{i\alpha}$ and $d_{i\alpha}$ are the observed and modeled sky-subtracted photoelectron counts in pixel $\alpha$ of star $i$ with flux $f_i$ and read/background variance $\sigma_{i\alpha}^2$.[^raw]

- **Sheared and dilated analytic radial profile coordinates:**
  $$\begin{pmatrix} u^\prime \\ v^\prime \end{pmatrix} = \frac{s}{\sqrt{1-g_1^2-g_2^2}} \begin{pmatrix} 1+g_1 & g_2 \\ g_2 & 1-g_1 \end{pmatrix} \begin{pmatrix} u \\ v \end{pmatrix}$$
  where $g_1, g_2$ are shear parameters, $s$ is the dilation scale, and $I_p(u,v) = f(\sqrt{{u^\prime}^2 + {v^\prime}^2})$ is convolved with the pixel response $P(u,v)$ via [GalSim](../entities/galsim.md).[^raw]

- **PixelGrid PSF expansion:**
  $$I(u,v) = \sum_{k=1}^{N_\mathrm{pix}} p_k K(u-u_k) K(v-v_k)$$
  where $p_k$ are the $N_\mathrm{pix}$ grid amplitudes at regular sky-coordinate centers $(u_k, v_k)$ and $K(x) = L_n(x)$ is the Lanczos interpolation kernel of order $n$ (default $n=3$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $(u, v)$ | Local tangent-plane sky coordinates ($+u$ west, $+v$ north) | arcsec |
| $(x, y)$ | Detector image pixel coordinates | pixels |
| $I(u, v)$ | Effective PSF surface brightness profile in sky coordinates | $\mathrm{arcsec}^{-2}$ (unit-normalized) |
| $A_\mathrm{pix}$ | Sky area of a detector pixel from WCS Jacobian determinant | $\mathrm{arcsec}^2\,\mathrm{pixel}^{-1}$ |
| $f_i$ | Total flux of star $i$ | photoelectrons |
| $\hat{d}_{i\alpha}, d_{i\alpha}$ | Observed and modeled sky-subtracted counts in pixel $\alpha$ of star $i$ | photoelectrons |
| $\sigma_{i\alpha}^2$ | Read and background noise variance in pixel $\alpha$ of star $i$ | $\mathrm{photoelectrons}^2$ |
| $\mathbf{p}, \hat{\mathbf{p}}_i$ | PSF parameter vector and its maximum-likelihood estimate for star $i$ | model-dependent |
| $g_1, g_2, s$ | Analytic PSF shear components and dilation factor | dimensionless |
| $L_n(x)$ | Lanczos interpolation kernel of order $n$ ($n=3$ default) | dimensionless |
| $\rho_1$ | PSF shape-residual two-point correlation statistic | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Primary imaging dataset ($g, r, i, z$ bands) used to build and validate the **Piff** (`entities/piff`, candidate) v0.2.4 PSF models.[^raw]
- [DECam](../entities/decam.md) — 62-CCD, $2.2\,\mathrm{deg}$ FOV camera on the Blanco telescope providing the imaging and out-of-focus wavefront data.[^raw]
- **Piff** (`entities/piff`, candidate) — Sky-coordinate PSF modeling software introduced in this work (v0.2.4 used for DES Y3; v1.0 described in the paper).[^raw]
- [PSFEx](../entities/psfex.md) — Pixel-coordinate PSF modeling package used in DES Y1, serving as the baseline for comparison.[^raw]
- [GalSim](../entities/galsim.md) — Used to convolve analytic PSF profiles with the WCS-projected pixel response $P(u,v)$.[^raw]
- [Gaia](../entities/gaia.md) — Reference stellar catalog evaluated for purity and planned `fixed-star` astrometric PSF modeling in DES Y6.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Collaboration and wide-field optical survey.[^raw]
- [DES Year 1](../entities/des-y1.md) — Prior survey release using [PSFEx](../entities/psfex.md) for PSF estimation.[^raw]
- [DES Year 3](../entities/des-y3.md) — Target survey release for **Piff** (`entities/piff`, candidate) v0.2.4 PSF modeling.[^raw]
- [DES Year 6](../entities/des-y6.md) — Future survey release targeted for optical, composite, Gaia, and chromatic PSF upgrades.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera focal plane and optics.[^raw]
- **Piff** (`entities/piff`, candidate) — PSF modeling software package introduced in this paper.[^raw]
- [PSFEx](../entities/psfex.md) — Previous-generation PSF modeling software.[^raw]
- [GalSim](../entities/galsim.md) — Galaxy and PSF image simulation toolkit.[^raw]
- [Gaia](../entities/gaia.md) — Astrometric and photometric stellar catalog.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future survey for which **Piff** (`entities/piff`, candidate) is being tested on simulated images.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration testing **Piff** (`entities/piff`, candidate) on simulated LSST images.[^raw]

## Concepts Covered

- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Sky-coordinate ePSF modeling, WCS Jacobian distortion, detector tree rings, charge diffusion, and differential chromatic refraction.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing science driver requiring tight control of PSF size and shape residuals ($\rho$ statistics).[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Parameter covariance $(\mathbf{J}^T \mathbf{J})^{-1}$ from non-linear least-squares fits passed to Gaussian process interpolation.[^raw]

## Limitations & Caveats

- Large-scale $\rho$ statistics in the $g$ band are an order of magnitude or more higher than in $r$, $i$, and $z$ (likely due to differential chromatic refraction or non-stellar contamination), requiring exclusion of $g$-band data from the DES Y3 weak lensing analysis.[^raw]
- **Piff** (`entities/piff`, candidate) v0.2.4 does not include chromatic (color-dependent) interpolation or a separated composite model for optical, atmospheric, and CCD charge-diffusion components.[^raw]
- Using `centered=True` (`centered-PSF`) forces the PSF model centroid to zero and absorbs astrometric offsets into stellar positions rather than modeling atmospheric centroid shifts.[^raw]
- The analytic `Moffat` profile option does not yet support fitting the concentration parameter $\beta$ as a free parameter.[^raw]
- Unit-flux normalization of the PSF model requires care when interacting with aperture-flux zero-point calibrations for photometry.[^raw]

## Key Figures

- `D00355231_z_c10_r2150p01_fs.pdf` — Diagnostic figure for DECam exposure `D00355231` in $z$ band (`c10`).[^raw]
- `checkerboard.pdf` — Checkerboard diagnostic plot.[^raw]
- `colours_matching.pdf` — Color-matching diagnostic plot.[^raw]
- `dcr_r.pdf` — Differential chromatic refraction (DCR) diagnostic in $r$ band.[^raw]
- `dpsf_mag_colsplits.pdf` — PSF residual splits by magnitude and color.[^raw]
- `gaia.pdf` — Comparison against the Gaia stellar catalog.[^raw]
- `psf_resid_hex.png` — Hexbin map of PSF residuals across the focal plane.[^raw]
- `psf_whiskers.pdf` — Whisker plot of the PSF ellipticity pattern.[^raw]
- `quiver_gp_residuals_validation.pdf` — Quiver plot of Gaussian process interpolation validation residuals.[^raw]
- `quiver_poly_residuals_validation.pdf` — Quiver plot of polynomial interpolation validation residuals.[^raw]
- `quiver_sim_with_noise_all.pdf` — Quiver plot of simulated PSF residuals with noise.[^raw]
- `quiver_sim_without_noise_all.pdf` — Quiver plot of simulated PSF residuals without noise.[^raw]
- `resid_whiskers.pdf` — Whisker plot of PSF shape residuals.[^raw]
- `rho1_all_g.pdf` — $\rho_1$ PSF shape-residual statistic in the $g$ band.[^raw]
- `rho1_all_riz.pdf` — $\rho_1$ PSF shape-residual statistic in the $r$, $i$, and $z$ bands.[^raw]

[^raw]: Jarvis, M. (2021). "Dark Energy Survey year 3 results: point spread function modelling." 2021MNRAS.501.1282J.
