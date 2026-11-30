---
type: Source
title: "Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data"
description: "Measures tomographic cosmic shear power spectra over 136.9 deg^2 of Subaru HSC first-year data to constrain S_8 = 0.800^{+0.029}_{-0.028} (alpha = 0.45) in flat LambdaCDM."
tags: ["weak-lensing", "cosmic-shear", "cosmological-parameters"]
aliases: ["2019PASJ...71...43H", "1809.09148"]
bibcode: "2019PASJ...71...43H"
arxiv: "1809.09148"
doi: "10.1093/pasj/psz010"
year: 2019
first_author: "Hikage, Chiaki"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019PASJ...71...43H"
sources:
  - id: "raw"
    resource: "../../raw/2019PASJ...71...43H"
    title: "Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data"
    author: "human:hikage"
    last_modified: "2019-01-01T00:00:00Z"
---

# Hikage (2019): Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data

## Summary
This paper presents a tomographic cosmic shear power spectrum analysis using the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) first-year weak lensing shear catalog, covering $136.9~\mathrm{deg}^2$ across six disjoint fields (`XMM`, `GAMA09H`, `GAMA15H`, `HECTOMAP`, `VVDS`, and `WIDE12H`) observed over roughly 90 nights on the [Subaru Telescope](../entities/subaru.md).[^raw] Thanks to a median $i$-band PSF FWHM of $\sim 0\farcs58$ and a conservative magnitude cut of $i < 24.5$ within $0.3 \leq z \leq 1.5$, the catalog achieves a high effective galaxy number density of $\sim 17~\mathrm{arcmin}^{-2}$.[^raw] Using a pseudo-$C_\ell$ estimator across four tomographic redshift bins in the multipole range $300 \leq \ell \leq 1900$, the authors detect the cosmic shear power spectra at a total signal-to-noise ratio of $16$.[^raw]

The cosmological analysis is performed blindly using importance nested sampling with [MultiNest](../entities/multinest.md), incorporating an analytic covariance matrix that combines Gaussian, non-Gaussian one-halo trispectrum, and super-sample covariance (SSC) terms validated against realistic mock shear catalogs.[^raw] Systematic uncertainties—including [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md), multiplicative and additive shear biases calibrated on [HST](../entities/hst.md) [COSMOS](../entities/cosmos.md) image simulations, [Photometric Redshifts](../concepts/photometric-redshifts.md) errors, [Intrinsic Alignments](../concepts/intrinsic-alignments.md), and small-scale [Baryonic Feedback](../concepts/baryonic-feedback.md)—are explicitly modeled and tested.[^raw] In flat $\Lambda$CDM, the HSC first-year power spectra prefer slightly lower $S_8$ than [Planck](../entities/planck.md) 2015 CMB constraints, though Bayesian evidence ratio tests indicate no statistically significant discordance.[^raw]

## Key Claims & Measurements
- The HSC first-year shear catalog covers $136.9~\mathrm{deg}^2$ (after masking $\sim 16\%$ of the area around bright stars) with an effective galaxy number density of $\sim 17~\mathrm{arcmin}^{-2}$ at $i < 24.5$ and $0.3 \leq z \leq 1.5$.[^raw]
- Four-bin tomographic cosmic shear power spectra are measured with a total signal-to-noise ratio of $16$ over $300 \leq \ell \leq 1900$.[^raw]
- For a flat $\Lambda$CDM model, HSC cosmic shear alone constrains $S_8 \equiv \sigma_8 (\Omega_{\rm m}/0.3)^\alpha = 0.800^{+0.029}_{-0.028}$ for $\alpha = 0.45$, and $S_8 = 0.780^{+0.030}_{-0.033}$ for $\alpha = 0.5$ (68\% credible intervals).[^raw]
- Compared to *Planck* 2015 TT + lowP ($S_8(\alpha=0.5) = 0.848 \pm 0.024$), HSC prefers a slightly lower $S_8$, but the Bayesian evidence ratio test shows no significant evidence for discordance.[^raw]
- Unaccounted additional systematic errors beyond the fiducial model can shift the best-fit $S_8$ by up to $\sim 0.6\sigma$ in either direction.[^raw]
- Nested sampling with [MultiNest](../entities/multinest.md) ($N_{\rm live}=2000$, ${\tt tol}=0.1$, ${\tt efr}=0.3$) achieves run-to-run standard deviations of $6.5 \times 10^{-4}$ in $S_8$, $1.4 \times 10^{-3}$ in $\Omega_{\rm m}$, and $0.041$ in $\log X$ across 8 independent runs.[^raw]

## Key Equations & Formalism
- Re-Gaussianization galaxy ellipticity definition:
  $$\bm{e} = (e_1, e_2) = \frac{1 - (b/a)^2}{1 + (b/a)^2} (\cos 2\phi, \sin 2\phi)$$
  where $b/a$ is the observed minor-to-major axis ratio and $\phi$ is the position angle of the major axis.[^raw]
- Per-galaxy observed shear estimator with ensemble multiplicative bias $\langle m \rangle$ and per-object additive bias $\bm{c}$:
  $$\bm{\gamma}^{\rm (obs)} = \frac{1}{1 + \langle m \rangle} \left(\frac{\bm{e}}{2\mathcal{R}} - \bm{c}\right), \quad \mathcal{R} = 1 - \langle e_{\rm rms}^2 \rangle$$
  where $\mathcal{R}$ is the shear responsivity, $e_{\rm rms}$ is the intrinsic RMS ellipticity per component, and galaxies carry inverse-variance weights $w = (\sigma_e^2 + e_{\rm rms}^2)^{-1}$.[^raw]
- Non-Gaussian one-halo trispectrum covariance contribution:
  $$T_\delta^{\rm 1h}(k_1, k_2, k_3, k_4) = \int dM \frac{dn}{dM} \left(\frac{M}{\bar{\rho}_{\rm m}}\right)^4 \prod_{n=1}^{4} \tilde{u}_{\rm NFW}(k_n; M, z)$$
  where $M = M_{200m}$, $dn/dM$ is the [Halo Mass Function](../concepts/halo-mass-function.md), and $\tilde{u}_{\rm NFW}$ is the Fourier transform of the normalized [NFW Profile](../concepts/nfw-profile.md).[^raw]
- Super-sample covariance decomposition:
  $${\rm Cov}^{\rm (SSC)} = {\rm Cov}^{\rm (HSV)} + {\rm Cov}^{\rm (HSV-BC)} + {\rm Cov}^{\rm (BC)}$$
  combining halo sample variance (HSV), beat coupling (BC), and their cross-term driven by background density variance $(\sigma_W^L)^2$ convolved with the survey window $\tilde{W}(\bm{\ell})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8(\alpha)$ | Clustering amplitude parameter $\sigma_8(\Omega_{\rm m}/0.3)^\alpha$ | dimensionless ($\alpha = 0.45$ or $0.5$) |
| $\ell$ | Angular multipole | dimensionless ($300 \leq \ell \leq 1900$) |
| $C_b^{(ij)}$ | Binned cosmic shear power spectrum between tomographic bins $i, j$ | dimensionless |
| $\bm{e} = (e_1, e_2)$ | Galaxy distortion / ellipticity components | dimensionless |
| $\mathcal{R}$ | Shear responsivity $1 - \langle e_{\rm rms}^2 \rangle$ | dimensionless |
| $m, \bm{c}$ | Multiplicative and additive shear measurement biases | dimensionless |
| $w$ | Inverse-variance galaxy shape weight $(\sigma_e^2 + e_{\rm rms}^2)^{-1}$ | dimensionless |
| $T_\delta^{\rm 1h}$ | One-halo matter trispectrum | $(h^{-1}\mathrm{Mpc})^9$ |
| $(\sigma_W^L)^2$ | Survey-window-convolved linear background density variance | dimensionless |
| $A_{\rm IA}, \eta_{\rm eff}$ | Intrinsic alignment amplitude and redshift-evolution parameters | dimensionless |
| $X(\mathcal{L}_i)$ | Remaining prior volume fraction in nested sampling | dimensionless |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — first-year Wide-layer $grizy$ imaging and $i$-band shape catalog ($136.9~\mathrm{deg}^2$).[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2-meter telescope hosting HSC.[^raw]
- [HST](../entities/hst.md) / [COSMOS](../entities/cosmos.md) — space-based galaxy sample used in HSC image simulations to calibrate shear errors and biases.[^raw]
- [COLOSSUS](../entities/colossus.md) — Python package used to compute the halo mass function, NFW profiles, and halo bias for non-Gaussian and SSC covariance terms.[^raw]
- [MultiNest](../entities/multinest.md) — importance nested sampling tool for posterior and Bayesian evidence estimation, checked with `nestcheck`.[^raw]
- [Planck](../entities/planck.md) — 2015 TT + lowP CMB likelihoods used for concordance comparison and joint analyses.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — primary survey and first-year shear catalog
- [Subaru Telescope](../entities/subaru.md) — primary observatory
- [Planck](../entities/planck.md) — CMB reference dataset
- [DES](../entities/des.md) / [DES Y1](../entities/des-y1.md) — Stage III cosmic shear comparison survey
- [KiDS](../entities/kids.md) — Stage III cosmic shear comparison survey (KiDS-450)
- [CFHTLenS](../entities/cfhtlens.md) / [CFHTLS](../entities/cfhtls.md) — Stage II cosmic shear comparison survey
- [SDSS](../entities/sdss.md) — prior survey where re-Gaussianization PSF correction was validated
- [HST](../entities/hst.md) / [COSMOS](../entities/cosmos.md) — shear calibration simulation input
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV survey context
- [WFIRST](../entities/wfirst.md) — Stage IV survey context
- [Euclid](../entities/euclid.md) — Stage IV survey context
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Stage III / Stage IV survey classification
- [COLOSSUS](../entities/colossus.md) — covariance halo-model computation tool
- [MultiNest](../entities/multinest.md) — nested sampling parameter inference

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — tomographic pseudo-$C_\ell$ power spectrum measurement and cosmological inference
- [S8 Tension](../concepts/s8-tension.md) — comparison of HSC $S_8$ with *Planck* 2015 and other lensing surveys
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — tidal alignment nuisance parameters ($A_{\rm IA}$, $\eta_{\rm eff}$)
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — source redshift distributions, scatters, and biases
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — re-Gaussianization PSF correction and modeling residuals
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — small-scale matter power spectrum uncertainties
- [Halo Model](../concepts/halo-model.md) — 1-halo trispectrum and SSC covariance modeling
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function in covariance calculation
- [NFW Profile](../concepts/nfw-profile.md) — Fourier-space halo density profile for trispectrum and SSC
- [Covariance Estimation](../concepts/covariance-estimation.md) — analytic Gaussian + non-Gaussian + SSC covariance validated on mocks
- [Bayesian Inference](../concepts/bayesian-inference.md) — importance nested sampling and evidence ratio concordance tests
- [Dark Energy](../concepts/dark-energy.md) — flat $\Lambda$CDM and dark energy equation of state extensions
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — external distance probes in joint constraints
- [CMB Lensing](../concepts/cmb-lensing.md) — excluded from primary *Planck* comparison, included in joint BAO/SN analysis

## Limitations & Caveats
- The HSC first-year shear catalog covers $136.9~\mathrm{deg}^2$, a fraction of the full $1400~\mathrm{deg}^2$ Wide survey, limiting statistical precision relative to full-survey expectations.[^raw]
- Cosmic shear alone leaves $\Omega_{\rm b}h^2$, $n_s$, and $h$ prior-dominated; $\eta_{\rm eff}$ is also prior-dominated, and the $h$ prior affects $\Omega_{\rm m}$ and $\sigma_8$ individually (though not $S_8$).[^raw]
- Additional systematic errors not included in the fiducial model can shift best-fit $S_8$ by up to $\sim 0.6\sigma$.[^raw]
- Comparisons use *Planck* 2015 TT + lowP because final *Planck* 2018 likelihoods were not yet available at the time of writing.[^raw]

## Key Figures
- `clcov.pdf` — comparison between the analytic correlation coefficient matrix of the four-bin tomographic cosmic shear power spectra (lower right) and the difference relative to HSC mock shear catalogs (upper left).[^raw]
- `cl_mock_err.pdf` — comparison of diagonal covariance components between the analytic model and HSC mock shear catalogs.[^raw]
- `cl_mock.pdf` — mock catalog validation of the pseudo-$C_\ell$ cosmic shear power spectrum estimator.[^raw]
- `cl_psf.pdf` — PSF systematic leakage power spectrum diagnostics.[^raw]
- `cl_unblind.pdf` — unblinded tomographic cosmic shear power spectra measurements.[^raw]
- `cl_best.pdf` — best-fit theoretical cosmic shear power spectra compared to the HSC measurements.[^raw]
- `flat_Omm-S8.pdf` — flat $\Lambda$CDM posterior contours in the $\Omega_{\rm m}$–$S_8$ plane.[^raw]
- `flat_IA-S8.pdf` — posterior constraints in the $A_{\rm IA}$–$S_8$ plane.[^raw]
- `flat_Omm-S8_IA.pdf` — impact of intrinsic alignment modeling on $\Omega_{\rm m}$–$S_8$ constraints.[^raw]
- `flat_Omm-S8_baryon.pdf` — impact of baryonic feedback modeling on $\Omega_{\rm m}$–$S_8$ constraints.[^raw]
- `S8_sys.pdf` — comparison of $S_8$ constraints across systematic error tests and internal consistency checks.[^raw]
- `S8_LCDM_ref.pdf` — comparison of HSC flat $\Lambda$CDM $S_8$ constraints against *Planck* and other weak lensing surveys.[^raw]
- `Omm-S8_wCDM.pdf` — $w$CDM constraints in the $\Omega_{\rm m}$–$S_8$ plane.[^raw]
- `Omm-sig8_wCDM.pdf` — $w$CDM constraints in the $\Omega_{\rm m}$–$\sigma_8$ plane.[^raw]
- `S8-w.pdf` — joint constraints in the $S_8$–$w$ plane.[^raw]

[^raw]: Hikage, Chiaki (2019). "Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data." 2019PASJ...71...43H.
