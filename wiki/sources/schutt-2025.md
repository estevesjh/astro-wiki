---
type: Source
title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
description: "Presents the DES Year 6 point-spread function modeling using Piff with Gaia/IR star selection, linear color-dependent interpolation, and fourth-order moment diagnostics."
tags: ["weak-lensing", "psf-modeling", "des-y6", "author-selection"]
author_selection: true
aliases: ["2025OJAp....8E..26S", "2501.05781"]
bibcode: "2025OJAp....8E..26S"
arxiv: "2501.05781"
doi: "10.48550/arXiv.2501.05781"
year: 2025
first_author: "Schutt, T."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025OJAp....8E..26S"
sources:
  - id: "raw"
    resource: "../../raw/2025OJAp....8E..26S"
    title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
    author: "human:schutt"
    last_modified: "2025-01-01T00:00:00Z"
---

# Schutt (2025): Dark Energy Survey Year 6 Results: Point-Spread Function Modeling

## Summary

This paper presents the point-spread function (PSF) modeling for the Dark Energy Survey Year 6 (DES Y6) weak gravitational lensing (WL) shear analysis using the `Piff` (PSFs in the Full Field-of-View) software package (v1.2.4 for modeling, v1.3.3 for fourth-order diagnostics).[^raw] Accurate PSF estimation is essential for cosmic shear measurements because errors in PSF size introduce multiplicative shear bias and errors in PSF shape cause additive shear bias.[^raw] Compared to DES Y3—where color-dependent residuals and galaxy contamination forced the exclusion of $g$-band data—the Y6 analysis introduces two major modeling upgrades: (i) improved star-galaxy separation using external Gaia Early Data Release 3 (EDR3) and infrared (IR) $K$-band photometry from VHS and VIKING, and (ii) empirical color-dependent PSF interpolation via a first-order polynomial in stellar color.[^raw]

For each charge-coupled device (CCD) exposure, `Piff` fits a `PixelGrid` parametric surface brightness profile with `BasisPolynomial` interpolation across sky coordinates and color, iteratively rejecting outliers and reserving a fraction of stars for validation.[^raw] In addition to second-order size and ellipticity checks, the Y6 validation suite incorporates fourth-order moment diagnostics ($\langle \bm{q}_4\bm{q}_4 \rangle$), which can contaminate WL shear measurements at levels comparable to second-order residuals.[^raw] These improvements substantially suppress chromatic seeing, optical aberration, and differential chromatic refraction (DCR) residuals, enabling the inclusion of $g$-band photometry as a fourth band for photometric redshift estimation in DES Y6 WL while motivating ongoing composite-model development in `Piff` for next-generation surveys such as the Vera C. Rubin Observatory's Legacy Survey of Space and Time (LSST).[^raw]

## Key Claims & Measurements

- **DES Y3 baseline precision:** The DES Y3 cosmic shear analysis constrained $S_8 \equiv \sigma_8\sqrt{\Omega_m/0.3} = 0.776 \pm 0.017$ (a $2\%$ constraint), motivating stricter systematic control for DES Y6.[^raw]
- **Star-galaxy selection parameters:** DES Y6 `Piff` star selection uses the `SizeMag` algorithm with `impurity=0.05`, initialized from Gaia stars passing color cuts via `Properties`, followed by `reject_where`, `hsm_size_reject`, and `min_snr=20`.[^raw]
- **$g$-band chromatic size improvement:** Size residuals arising from chromatic seeing and optical chromatic aberrations are reduced by roughly an order of magnitude in the $g$ band relative to DES Y3.[^raw]
- **DCR shape residual reduction:** Shape residuals caused by differential chromatic refraction (DCR) are corrected by $\sim 80\%$ in the $g$ band and $>90\%$ in the $riz$ bands, bringing $g$-band DCR residuals down to an amplitude comparable to Y3 $r$-band residuals.[^raw]
- **Second-order $\rho$-statistic improvement:** Compared to DES Y3, the two-point correlation function of second-order PSF residuals, $\langle \bm{q}_2\bm{q}_2 \rangle$ (denoted $\rho_1$ in Y3), decreases by a factor of $\sim 5\text{--}10$ at angular separations of $\sim 10'\text{--}200'$ for the combined $riz$ bands.[^raw]
- **Fourth-order moment dominance:** The two-point correlation function of fourth-order PSF residuals, $\langle \bm{q}_4\bm{q}_4 \rangle$, has the highest amplitude among the $\rho$ statistics at angular scales of $10'\text{--}100'$.[^raw]
- **Small-scale atmospheric correlations:** Both PSF error autocorrelations ($\langle \bm{q}_2\bm{q}_2 \rangle$ and $\langle \bm{q}_4\bm{q}_4 \rangle$) exhibit significant amplitude at angular scales below $\sim 10'$, attributed largely to atmospheric turbulence.[^raw]
- **$g$-band usage recommendation:** While $g$-band PSF models show a quadratic color dependence in size residuals and larger $\rho$ statistics at large scales—warranting caution for precise $g$-band galaxy shape measurements—they are sufficiently accurate for $g$-band photometry in the Y6 WL photometric redshift pipeline.[^raw]

## Key Equations & Formalism

- **WCS transformation between detector and sky coordinates:**
  $$I(x,y) = I(u,v) \left| \begin{matrix} \frac{du}{dx} & \frac{dv}{dx} \\ \frac{du}{dy} & \frac{dv}{dy} \end{matrix} \right|$$
  where $I(x,y)$ is the PSF surface brightness profile in detector coordinates (photons/pixel), $I(u,v)$ is the profile in sky coordinates (photons/arcsec$^2$), and the Jacobian determinant is the pixel area $A_{\rm pix}$ (arcsec$^2$/pixel).[^raw]

- **PSF unit-flux normalization:**
  $$\int du\,dv\,I(u,v) = \int dx\,dy\,I(x,y) = 1$$
  ensuring the PSF model acts as a flux-conserving convolution kernel.[^raw]

- **Model pixel-count estimator for star $i$ at pixel $\alpha$:**
  $$\hat{d}_{i\alpha} = f_i A_\mathrm{pix} I(u_{i\alpha}-u_i,v_{i\alpha}-v_i)$$
  where $f_i$ is the star's flux at sky coordinates $(u_i, v_i)$ and $(u_{i\alpha}, v_{i\alpha})$ are the pixel coordinates.[^raw]

- **Maximum-likelihood objective function:**
  $$-2 \log \mathcal{L}(\bm{d}_i) = \sum_{\alpha \in i} \left[ \frac{\left(d_{i\alpha} - \hat{d}_{i\alpha}\right)^2}{\sigma_{i\alpha}^2 + \hat{d}_{i\alpha}} + \log\left( \sigma_{i\alpha}^2 + \hat{d}_{i\alpha}\right) \right]$$
  where $d_{i\alpha}$ are the sky-subtracted pixel counts in photoelectrons and $\sigma_{i\alpha}^2$ is the read and background variance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $I(x,y)$ | PSF surface brightness profile in detector coordinates | photons/pixel |
| $I(u,v)$ | PSF surface brightness profile in sky coordinates | photons/arcsec$^2$ |
| $(x,y)$ | Detector pixel coordinates | pixels |
| $(u,v)$ | Sky coordinates | arcsec |
| $A_{\rm pix}$ | Pixel area (WCS Jacobian determinant) | arcsec$^2$/pixel |
| $d_{i\alpha}$ | Observed sky-subtracted pixel counts for star $i$, pixel $\alpha$ | photoelectrons |
| $\hat{d}_{i\alpha}$ | Model-predicted pixel counts for star $i$, pixel $\alpha$ | photoelectrons |
| $f_i$ | Flux of star $i$ | photoelectrons |
| $\sigma_{i\alpha}^2$ | Read and background noise variance at pixel $\alpha$ | photoelectrons$^2$ |
| $\bm{p}$ | Vector of PSF model parameters | dimensionless / model-dependent |
| $\mathcal{L}(\bm{d}_i)$ | Likelihood of pixel data $\bm{d}_i$ given the PSF model | dimensionless |
| $\langle \bm{q}_2\bm{q}_2 \rangle$ | Two-point correlation of second-order PSF residuals ($\rho_1$) | dimensionless |
| $\langle \bm{q}_4\bm{q}_4 \rangle$ | Two-point correlation of fourth-order PSF residuals | dimensionless |
| $S_8$ | Lensing amplitude parameter $S_8 \equiv \sigma_8\sqrt{\Omega_m/0.3}$ | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — six-year (Y6) wide-field optical imaging data in $griz$ bands.[^raw]
- [DES Year 6 (DES Y6)](../entities/des-y6.md) — primary dataset for PSF modeling and shear validation.[^raw]
- [DES Year 3](../entities/des-y3.md) — baseline PSF modeling and cosmic shear results used for performance comparisons.[^raw]
- **Piff** (`entities/piff`, candidate) — PSF modeling software (v1.2.4 for Y6 modeling; v1.3.3 for fourth-order moment diagnostics) using `PixelGrid` and `BasisPolynomial`.[^raw]
- **Gaia EDR3** (`entities/gaia-edr3`, candidate) — external astrometric and photometric star catalog used to initialize high-purity star selection.[^raw]
- **VHS / VIKING** (`entities/vhs-viking`, candidate) — infrared $K$-band photometry catalogs used to improve star-galaxy separation.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera optical system and CCDs on the Blanco telescope.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — collaboration and survey providing the Y6 imaging dataset.[^raw]
- [DES Year 6 (DES Y6)](../entities/des-y6.md) — six-year weak lensing survey dataset.[^raw]
- [DES Year 3](../entities/des-y3.md) — three-year survey dataset and previous PSF benchmark.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming wide-field survey for which `Piff` will serve as default PSF modeling software.[^raw]
- **Piff** (`entities/piff`, candidate) — open-source PSF estimation package.[^raw]
- **Gaia EDR3** (`entities/gaia-edr3`, candidate) — external stellar reference catalog.[^raw]
- **VHS / VIKING** (`entities/vhs-viking`, candidate) — near-infrared surveys providing $K$-band data.[^raw]
- [DECam](../entities/decam.md) — wide-field camera and focal plane.[^raw]
- **despyPIFF** (`entities/despypiff`, candidate) — DES pipeline wrapper used to run `Piff` on survey images.[^raw]

## Concepts Covered

- [PSF, brighter-fatter effect, and focal-plane sensor systematics](../concepts/psf-and-sensor-effects.md) — core focus of the paper, covering chromatic PSF modeling, tree-ring sensor diffusion variations, optical aberrations, and atmospheric turbulence.[^raw]
- **Differential chromatic refraction (DCR)** (`concepts/differential-chromatic-refraction`, candidate) — wavelength-dependent atmospheric refraction mitigated by linear color interpolation.[^raw]
- **Star-galaxy separation** (`concepts/star-galaxy-separation`, candidate) — `SizeMag` locus selection combined with Gaia EDR3 and IR $K$-band color cuts.[^raw]
- **$\rho$ statistics** (`concepts/rho-statistics`, candidate) — two-point correlation diagnostics of second-order ($\langle \bm{q}_2\bm{q}_2 \rangle$) and fourth-order ($\langle \bm{q}_4\bm{q}_4 \rangle$) PSF residuals.[^raw]
- **Fourth-order PSF moments** (`concepts/fourth-order-psf-moments`, candidate) — higher-order shape and size residuals that bias WL shear measurements.[^raw]
- [Cosmic shear](../concepts/cosmic-shear.md) — cosmological weak lensing application motivating the PSF precision requirements.[^raw]
- [$S_8$ / $\sigma_8$ cosmological tension](../concepts/s8-tension.md) — DES Y3 $S_8$ constraint cited as the precision benchmark.[^raw]

## Limitations & Caveats

- **Quadratic $g$-band color residuals:** The linear color interpolation leaves a clear quadratic dependence of size residuals on color in the $g$ band.[^raw]
- **$g$-band shear caution:** Because $g$-band PSF models exhibit larger $\rho$ statistics at large scales and quadratic color residuals, they are recommended for $g$-band photometry rather than precision $g$-band galaxy shape measurements.[^raw]
- **Tree-ring sensor patterns:** Static spatial patterns in size residuals ("tree rings") caused by sensor doping and diffusion variations are not yet modeled in the single-CCD `PixelGrid` approach.[^raw]
- **Non-zero fourth-order mean size residual:** The finite cutout size of the `PixelGrid` model truncates PSF wings, contributing to a non-zero mean fourth-order size residual.[^raw]
- **Small-scale atmospheric and density residuals:** PSF error autocorrelations remain significant below $\sim 10'$ due to atmospheric turbulence, and modestly larger size residuals appear in regions of higher stellar density.[^raw]
- **Individual CCD modeling:** Fitting is performed per CCD rather than across the full focal plane, and a physically motivated composite model (optics + atmosphere + sensor diffusion) is deferred to future `Piff` releases for LSST.[^raw]

## Key Figures

- `DESY6_VHS_VISTA_overlap_v3.pdf` — Footprint overlap between DES Y6 and VHS/VISTA infrared imaging.[^raw]
- `psf_vs_allobj_sizemag_v4.pdf` — Size-magnitude diagram illustrating PSF star selection relative to all detected objects.[^raw]
- `gmr_gmi_imz_vhs-novhs-gaia-nogaia_v5.pdf` — Color-color diagrams comparing Gaia and VHS stellar selections.[^raw]
- `reserve-vs-psf-stars_histos_foot+fg-131k-v2_goodexp_griz_v5.pdf` — Distributions comparing reserve stars and PSF fitting stars across $griz$ bands.[^raw]
- `dTfrac_vs_rad0-65_g_gi-splits_y3+y6_2+4order_v1.pdf` — Fractional PSF size residuals versus focal-plane radius in $g$ band comparing Y3 and Y6 for second- and fourth-order moments.[^raw]
- `de22_vs_iz0-0.7_griz_bandsplit_v2.pdf` and `de42_vs_iz0-0.7_griz_bandsplit_v2.pdf` — Second- and fourth-order PSF ellipticity residuals versus $i-z$ color across $griz$ bands.[^raw]
- `de22_vs_dcr2-0.8-0.6_g_gi-splits_v4.pdf`, `de42_vs_dcr2-0.8-0.6_g_gi-splits_v3.pdf`, and `de42_vs_dcr2-0.8-0.6_r_gi-splits_v3.pdf` — Second- and fourth-order ellipticity residuals versus DCR parameter in $g$ and $r$ bands split by $g-i$ color.[^raw]
- `de42_vs_mag15-23_griz_bandsplit_v5.pdf` and `de42_vs_mag15-23_riz_gi-splits_v3.pdf` — Fourth-order PSF residuals as a function of magnitude across bands and color splits.[^raw]
- `piff-starcolor_2+4etan+detan-vs-rad_30bins-griz-unifwt_bandsplit_v3.pdf` — Tangential second- and fourth-order PSF residuals versus radial distance across $griz$ bands.[^raw]
- `qq_rhos_weights_comp_fid-mdet-bfd_vert_v1.pdf` and `qq_rhos_weights_comp_fid-only_horizontal_v2.pdf` — Two-point correlation functions ($\rho$ statistics) of second- and fourth-order PSF residuals across shear weighting schemes.[^raw]

[^raw]: Schutt, T. (2025). "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling." 2025OJAp....8E..26S.
