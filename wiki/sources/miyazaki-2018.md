---
type: Source
title: "A large sample of shear-selected clusters from the Hyper Suprime-Cam Subaru Strategic Program S16A Wide field mass maps"
description: "Constructs a sample of 65 weak-lensing shear-selected galaxy cluster candidates (SN > 4.7) over ~160 deg^2 of HSC-SSP S16A Wide mass maps, finding high optical purity, an X-ray under-luminous population in stacked RASS data, and low concentration (c_500 ~ 2.5)."
tags: ["weak-lensing", "cluster-cosmology", "shear-selected-clusters"]
aliases: ["2018PASJ...70S..27M", "1802.10290"]
bibcode: "2018PASJ...70S..27M"
arxiv: "1802.10290"
doi: "10.1093/pasj/psx120"
year: 2018
first_author: "Miyazaki, Satoshi"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S..27M"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S..27M"
    title: "A large sample of shear-selected clusters from the Hyper Suprime-Cam Subaru Strategic Program S16A Wide field mass maps"
    author: "human:miyazaki"
    last_modified: "2018-01-01T00:00:00Z"
---

# Miyazaki (2018): A large sample of shear-selected clusters from the Hyper Suprime-Cam Subaru Strategic Program S16A Wide field mass maps

## Summary
This paper presents a weak-lensing search for galaxy clusters across $\sim 160\ \mathrm{deg}^2$ of the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Subaru Strategic Program (HSC-SSP) S16A Wide-field survey, spanning six fields (`XMM`, `GAMA09H`, `WIDE12H`, `GAMA15H`, `VVDS`, and `HECTOMAP`).[^raw] Using $i$-band imaging with a median seeing of $0.56\ \mathrm{arcsec}$ FWHM and a conservative magnitude cut of $i < 24.5$ (yielding a raw source galaxy number density of $n_{\rm g} = 25\ \mathrm{arcmin}^{-2}$), the authors reconstruct two-dimensional aperture-mass ($M_{\rm ap}$) signal-to-noise ($\nu$) maps using a truncated Gaussian compensated filter with scale $\theta_s = 1.5'$.[^raw]

They identify 65 mass-map peaks with $\nu > 4.7$ and cross-match them with optical and X-ray cluster catalogs to evaluate purity and baryonic properties.[^raw] All 39 peaks with $\nu > 5.1$ have counterparts in optical cluster catalogs, and only 2 of the 65 peaks are probable false positives.[^raw] Upper limits and stacking of [ROSAT](../entities/rosat.md) All-Sky Survey ([RASS](../entities/rass.md)) images reveal an X-ray under-luminous cluster population whose average X-ray luminosity is roughly half that of X-ray-selected clusters of the same mass, while stacked weak-lensing profiles are well described by a [Navarro-Frenk-White (NFW) profile](../concepts/nfw-profile.md) with $c_{500} \sim 2.5$, indicating minimal orientation or internal-structure selection bias.[^raw]

## Key Claims & Measurements
- **Sample size and purity:** Across $\sim 160\ \mathrm{deg}^2$ of HSC-SSP S16A Wide data, 65 mass-map peaks are detected at $\nu > 4.7$; all 39 peaks with $\nu > 5.1$ have optical cluster counterparts, and only 2 of the 65 peaks are likely false positives.[^raw]
- **Imaging depth and source density:** The $i$-band imaging achieves a median seeing of $0.56\ \mathrm{arcsec}$ FWHM (1200 s total exposure from at least six 200 s dithered exposures) and a raw source density of $n_{\rm g} = 25\ \mathrm{arcmin}^{-2}$ at $i < 24.5$.[^raw]
- **Stacked X-ray luminosity:** Individual [RASS](../entities/rass.md) upper limits point to an X-ray under-luminous cluster population, and stacking RASS images yields a statistical X-ray detection with an average X-ray luminosity about half that of X-ray-selected clusters at the same mass.[^raw]
- **Stacked dark matter profile:** The stacked radial dark matter distribution is well fit by an NFW profile with a low concentration $c_{500} \sim 2.5$, implying weak selection bias in halo orientation or internal structure.[^raw]
- **Reduced shear effect on peak SN:** Approximating shear with reduced shear slightly boosts the peak signal-to-noise ratio $\nu$ by $2\%$ at $\nu = 4.7$ and $5\%$ at $\nu = 9.0$.[^raw]
- **Survey depth sensitivity:** Analytic [Halo Model](../concepts/halo-model.md) predictions (validated against 100 mock shear catalogs) show that $\nu > 5$ peak counts scale steeply with depth, increasing by a factor of $\sim 20$ when $n_{\rm g}$ rises from $10\ \mathrm{arcmin}^{-2}$ to $30\ \mathrm{arcmin}^{-2}$ (assuming $n_{\rm g} = 30\bar{z}_m^3\ \mathrm{arcmin}^{-2}$).[^raw]
- **Cluster member dilution:** Modeling satellite galaxy dilution in Appendix 2 reduces predicted peak counts $N_{\rm peak}$ by $\sim 4\%$ at $\nu = 5$ and $\sim 10\%$ at $\nu = 7$, which is insufficient to account for the difference between observed peak counts and the [Planck](../entities/planck.md) 2015 halo-model prediction.[^raw]

## Key Equations & Formalism
- **Aperture mass estimator:**
  $$M_{\rm ap}(\boldsymbol{\theta}_0) = \int d^2\theta\, \gamma_T(\boldsymbol{\theta}, \boldsymbol{\theta}_0)\, Q(|\boldsymbol{\theta}-\boldsymbol{\theta}_0|)$$
  where $\gamma_T$ is the tangential shear relative to $\boldsymbol{\theta}_0$ and $Q(\theta)$ is the shear filter associated with the compensated convergence filter $U(\theta)$.[^raw]
- **Truncated Gaussian compensated filter:**
  $$U_{\rm G}(\theta) = \frac{1}{\pi\theta_s^2}\exp\left(-\frac{\theta^2}{\theta_s^2}\right) - U_0, \qquad Q_{\rm G}(\theta) = \frac{1}{\pi\theta^2}\left[1 - \left(1 + \frac{\theta^2}{\theta_s^2}\right)\exp\left(-\frac{\theta^2}{\theta_s^2}\right)\right]$$
  for $\theta \le \theta_{\rm out}$ (with $\theta_s = 1.5'$, $\theta_{\rm out} = 15'$), and $U_{\rm G}=Q_{\rm G}=0$ for $\theta > \theta_{\rm out}$, where $U_0$ enforces $\int d\theta\,\theta U(\theta)=0$.[^raw]
- **Discrete aperture mass and noise variance:**
  $$M_{\rm ap}(\boldsymbol{\theta}_0) = \frac{1}{\bar{W}(\boldsymbol{\theta}_0)}\sum_i w_i \epsilon_{T,i}(\boldsymbol{\theta}_i, \boldsymbol{\theta}_0)\, Q(|\boldsymbol{\theta}_i - \boldsymbol{\theta}_0|), \qquad \sigma^2(\boldsymbol{\theta}_0) = \frac{1}{2\{\bar{W}(\boldsymbol{\theta}_0)\}^2}\sum_i \left\{w_i |\epsilon_{T,i}| Q(|\boldsymbol{\theta}_i - \boldsymbol{\theta}_0|)\right\}^2$$
  where $\bar{W}(\boldsymbol{\theta}_0) = (\pi\theta_{\rm out}^2)^{-1}\sum (1+m_i)w_i$, $w_i$ is the shear weight, $m_i$ is the multiplicative bias, $\epsilon_{T,i}$ is the tangential ellipticity, and $\nu(\boldsymbol{\theta}_0) = M_{\rm ap}(\boldsymbol{\theta}_0)/\sigma(\boldsymbol{\theta}_0)$.[^raw]
- **Halo-model peak number density:**
  $$\frac{dN}{d\Omega}(\nu_1,\nu_2) = \int dz\, \frac{dV}{dzd\Omega} \int dM\, \frac{dn}{dM} \int dc\, \frac{dp}{dc}\, S(M,z,c;\nu_1,\nu_2)$$
  where $dn/dM$ is the Tinker (2008) [Halo Mass Function](../concepts/halo-mass-function.md), $dp/dc$ is a log-normal concentration distribution around the Diemer & Kravtsov (2015) relation, and $S$ is the complementary error-function selection accounting for $\sigma_{\rm noise}$ and line-of-sight large-scale structure variance $\sigma_{\rm LSS}^2 = \int \frac{\ell d\ell}{2\pi}|\hat{U}(\ell)|^2 C_\ell$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm ap}(\boldsymbol{\theta}_0)$ | Weak-lensing aperture mass at sky position $\boldsymbol{\theta}_0$ | dimensionless |
| $\nu(\boldsymbol{\theta}_0)$ | Aperture-mass signal-to-noise ratio ($M_{\rm ap}/\sigma$) | dimensionless |
| $U_{\rm G}(\theta)$ | Compensated truncated Gaussian convergence filter | $\mathrm{arcmin}^{-2}$ |
| $Q_{\rm G}(\theta)$ | Tangential-shear filter corresponding to $U_{\rm G}(\theta)$ | $\mathrm{arcmin}^{-2}$ |
| $\theta_s$ | Gaussian filter angular scale ($\theta_s = 1.5'$) | $\mathrm{arcmin}$ |
| $\theta_{\rm out}$ | Outer truncation radius of the filter ($\theta_{\rm out} = 15'$) | $\mathrm{arcmin}$ |
| $n_{\rm g}$ | Raw source galaxy number density ($25\ \mathrm{arcmin}^{-2}$ for $i<24.5$) | $\mathrm{arcmin}^{-2}$ |
| $\gamma_T$ | Tangential shear component | dimensionless |
| $\epsilon_{T,i}$ | Tangential ellipticity component of the $i$-th source galaxy | dimensionless |
| $w_i, m_i$ | Shear weight and multiplicative shear bias of the $i$-th galaxy | dimensionless |
| $\sigma_{\rm noise}, \sigma_{\rm LSS}$ | Shape-noise and line-of-sight LSS rms in $M_{\rm ap}$ | dimensionless |
| $c_{500}$ | NFW halo concentration parameter relative to $R_{500}$ | dimensionless |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — S16A Wide-field $i$-band imaging ($\sim 160\ \mathrm{deg}^2$, median seeing $0.56''$) and shape catalog ($i < 24.5$, $n_{\rm g} = 25\ \mathrm{arcmin}^{-2}$) processed with the HSC pipeline (`LSST-Stack`) using re-Gaussianization PSF correction and `mizuki` photometric redshifts.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — X-ray All-Sky Survey data used for upper-limit checks and X-ray stacking of the shear-selected cluster sample.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2 m telescope hosting HSC on Maunakea.[^raw]
- **Mock Shear Catalogs** (`entities/hsc-mock-catalogs`, candidate) — 100 ray-traced mock shear catalogs (from Oguri et al. 2017 / Takahashi et al. 2017) with randomized galaxy orientations used to validate the analytic halo-model peak-count predictions.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary survey instrument and S16A Wide dataset.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2 m host telescope for HSC and earlier Suprime-Cam weak-lensing cluster searches.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray mission providing the RASS data.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey used for X-ray upper limits and stacking.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Prior 4 m wide-field weak-lensing survey used for comparison of depth and peak searches.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Referenced in Appendix 2 for comparison of cluster member dilution effects ($\sim 10\%$ at $\nu \sim 4$).[^raw]
- [eROSITA](../entities/erosita.md) — Upcoming all-sky X-ray survey noted as complementary to shear-selected cluster selection functions.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmology ($\Omega_{\rm M}=0.287$, $\Omega_\Lambda=0.713$, $\sigma_8=0.820$, $h=0.693$) adopted as the fiducial model.[^raw]
- [Planck](../entities/planck.md) — Planck15 cosmology compared against observed peak counts in Appendix 2.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Source of the `LSST-Stack` software suite underlying the HSC reduction pipeline.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Mass-selected cluster catalogs for testing structure formation and constraining cosmological parameters via peak counts.[^raw]
- [Halo Model](../concepts/halo-model.md) — Analytic prediction of weak-lensing peak number counts $dN/d\Omega(\nu_1,\nu_2)$ combining $dn/dM$, $dp/dc$, $\sigma_{\rm noise}$, and $\sigma_{\rm LSS}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker (2008) mass function used in the peak-count model.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Used both to model the stacked radial dark matter profile ($c_{500}\sim 2.5$) and to compute $\kappa_{\rm peak}(M,c,z)$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight LSS ($\sigma_{\rm LSS}$) and foreground/background projections that can generate false or boosted peaks.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — `mizuki` photo-$z$ PDFs used to select background galaxies for radial profile fitting and to compute $\langle D_{ls}/D_s\rangle$.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Cosmic shear power spectrum $C_\ell$ used to compute $\sigma_{\rm LSS}$ via Limber projection of the matter power spectrum.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Noted in Appendix 2 as an unmodeled effect (radial alignment of cluster members could produce negative peaks).[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF correction via re-Gaussianization and bright-star/object flagging in the shape catalog.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Contrasted with shear selection, which avoids bias toward optically or X-ray luminous systems.[^raw]

## Limitations & Caveats
- **Projection and noise contamination:** Broad lensing kernels along the line of sight mean foreground/background structures can boost small halos or create false peaks (2 of 65 peaks at $\nu > 4.7$ are probable false positives).[^raw]
- **Reduced shear approximation:** Using reduced shear in place of shear slightly inflates $\nu$ by $2\%$ at $\nu = 4.7$ and $5\%$ at $\nu = 9.0$.[^raw]
- **Cluster member dilution and intrinsic alignments:** Appendix 2 models satellite dilution with a simplified NFW satellite distribution ($\sim 4\%$–$10\%$ reduction in $N_{\rm peak}$ for $\nu=5$–$7$) and omits radial intrinsic alignments of cluster members, which could further suppress peak heights.[^raw]
- **Foreground/masking spatial inhomogeneity:** Bright-star flags and survey boundaries create spatially varying $\sigma_{\rm noise}$, requiring area-weighted summation over $\Omega_i$ in halo-model predictions.[^raw]

## Key Figures
- `XMM.24.5.1.5.gauss_withcbar_small.eps` — Weak-lensing SN ($\nu$) mass map of the `XMM` S16A field with $\theta_s = 1.5'$ truncated Gaussian smoothing.[^raw]
- `GAMA09H.24.5.1.5.gauss_small.eps` — Weak-lensing SN ($\nu$) mass map of the `GAMA09H` S16A field.[^raw]
- `WIDE12H.24.5.1.5.gauss_small.eps` — Weak-lensing SN ($\nu$) mass map of the `WIDE12H` S16A field.[^raw]
- `GAMA15H.24.5.1.5.gauss_small.eps` — Weak-lensing SN ($\nu$) mass map of the `GAMA15H` S16A field.[^raw]
- `VVDS.24.5.1.5.gauss_small.eps` — Weak-lensing SN ($\nu$) mass map of the `VVDS` S16A field.[^raw]
- `HECTOMAP.24.5.1.5.gauss_small.eps` — Weak-lensing SN ($\nu$) mass map of the `HECTOMAP` S16A field.[^raw]
- `MockSnHist.mockpart36.modelpart36.eps` — Comparison of analytic halo-model peak counts against 100 mock shear catalogs under WMAP9 cosmology ($m = 0$).[^raw]
- `pc_ngal.eps` — Predicted number of $\nu > 5$ mass-map peaks per $1000\ \mathrm{deg}^2$ as a function of source galaxy number density $n_{\rm g}$.[^raw]
- Additional raw figures present in the paper directory: `MockSnHist.obspart39.modelpart39.error.eps`, `PhistSum36x3_PeakDistributionFunction_small.eps`, `d_sn_39.eps`, `mcrelationstack500_0.3Mpc_1.7Mpc.eps`, `mcxc_stack.eps`, `nzpart39.eps`, `rdsigmaallphotoz0.3Mpc_1.7Mpc_x.eps`.[^raw]

[^raw]: Miyazaki, Satoshi (2018). "A large sample of shear-selected clusters from the Hyper Suprime-Cam Subaru Strategic Program S16A Wide field mass maps." 2018PASJ...70S..27M.
