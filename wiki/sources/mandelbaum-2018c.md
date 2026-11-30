---
type: Source
title: "The first-year shear catalog of the Subaru Hyper Suprime-Cam Subaru Strategic Program Survey"
description: "Presents and characterizes the first-year weak lensing galaxy shape catalog from 136.9 deg^2 of the Hyper Suprime-Cam Subaru Strategic Program Wide layer, defining cosmological systematics requirements and evaluating PSF and shear null tests."
tags: ["weak-lensing", "shear-catalog", "psf-systematics"]
aliases: ["2018PASJ...70S..25M", "1705.06745"]
bibcode: "2018PASJ...70S..25M"
arxiv: "1705.06745"
doi: "10.1093/pasj/psx130"
year: 2018
first_author: "Mandelbaum, Rachel"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S..25M"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S..25M"
    title: "The first-year shear catalog of the Subaru Hyper Suprime-Cam Subaru Strategic Program Survey"
    author: "human:mandelbaum"
    last_modified: "2018-01-01T00:00:00Z"
---

# Mandelbaum (2018): The first-year shear catalog of the Subaru Hyper Suprime-Cam Subaru Strategic Program Survey

## Summary
This paper presents and characterizes the galaxy shape catalog used for cosmological weak lensing measurements in the Wide layer of the first-year [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Subaru Strategic Program (SSP) survey, based on data from the S16A internal release collected over approximately 90 nights between March 2014 and April 2016.[^raw] The catalog spans $136.9\ \mathrm{deg}^2$ across six fields (HECTOMAP, VVDS, WIDE12H, GAMA15H, GAMA09H, and XMM) with a mean $i$-band seeing of $0.58''$ and a $5\sigma$ point-source depth of $i \sim 26$.[^raw] Applying conservative first-year galaxy selection cuts and a Weak Lensing Full Depth and Full Color (WLFDFC) footprint cut yields unweighted and weighted source number densities of $24.6$ and $21.8\ \mathrm{arcmin}^{-2}$, respectively.[^raw]

The authors define quantitative requirements on point-spread function (PSF) modeling, shear estimation, and image processing systematics for first-year HSC weak lensing science, and perform internal null tests to verify catalog fidelity.[^raw] The PSF models narrowly satisfy first-year requirements, while galaxy shape-related null tests are statistically consistent with zero except for star-galaxy shape correlations on scales $>1^\circ$ that require mitigation in [Cosmic shear](../concepts/cosmic-shear.md) analyses.[^raw] Combining these internal tests with external simulation and [Photometric redshifts](../concepts/photometric-redshifts.md) studies, the paper concludes that photo-$z$ calibration uncertainty is the dominant component of the systematic error budget exceeding nominal conservative requirements, and outlines algorithmic upgrades—including **metacalibration** ([metacalibration](../entities/metacalibration.md)), **Bayesian Fourier Domain (BFD)** (`entities/bfd`, candidate), and a replacement PSF modeling algorithm—for future data releases.[^raw]

## Key Claims & Measurements
- **Survey area and depth:** The first-year HSC Wide shear catalog covers $136.9\ \mathrm{deg}^2$ across six fields (HECTOMAP, VVDS, WIDE12H, GAMA15H, GAMA09H, XMM), with a mean $i$-band seeing of $0.58''$ and a $5\sigma$ point-source depth of $i \sim 26$.[^raw]
- **Source number density:** Conservative first-year galaxy selection yields unweighted and weighted source number densities of $24.6\ \mathrm{arcmin}^{-2}$ and $21.8\ \mathrm{arcmin}^{-2}$, respectively.[^raw]
- **Instrument and observing strategy:** HSC on the [Subaru Telescope](../entities/subaru.md) has a $1.5^\circ$ diameter field of view ($1.77\ \mathrm{deg}^2$) with 104 science CCDs ($0.168''\ \mathrm{pixel}^{-1}$); $i$-band observations are taken at seeing $< 0.8''$, typically at $\ge 60^\circ$ elevation (airmass $\sim 1.2$), with 20 minutes total exposure split into 6 visits separated by at least half an hour and dithered by about one third of the field-of-view radius without rotational dithering.[^raw]
- **PSF model size residuals:** Fractional PSF model size residuals evaluated on non-PSF stars are approximately $0.003$, narrowly meeting the first-year requirement of $4 \times 10^{-3}$ ($0.004$).[^raw]
- **PSF model shape residuals:** The PSF model shape correlation function satisfies $\rho_1 < 3 \times 10^{-7}$ at $0.5^\circ$ scales, within the first-year requirement of $4 \times 10^{-7}$, though star-galaxy shape correlations reveal additive systematics on scales $> 1^\circ$ that require modeling or mitigation in cosmic shear measurements.[^raw]
- **Shear calibration uncertainty:** The simulation-based shear calibration uncertainty is approximately $10^{-2}$, compared to a full-survey requirement of $6 \times 10^{-3}$ on multiplicative shear systematics.[^raw]
- **Dominant systematic error:** Stellar contamination, astrometric errors, and shear-related multiplicative biases meet first-year requirements, whereas [Photometric redshifts](../concepts/photometric-redshifts.md) errors exceed nominal conservative requirements and dominate the systematic error budget (making the PSF size residual contribution subdominant when added in quadrature).[^raw]

## Key Equations & Formalism
*(Note: Detailed mathematical derivations and definitions in the middle sections of the paper were truncated in the extracted source text; the explicit quantitative selection criteria and requirement bounds present in the available text are recorded below.)*

- **Weak Lensing Full Depth and Full Color (WLFDFC) visit and depth cut** applied within [HEALPix](../entities/healpix.md) `NSIDE=1024` pixels:
  $$(g, r, i, z, y) \ge (4, 4, 4, 6, 6), \qquad i_{\rm lim} > 25.6$$
  where $(g, r, i, z, y)$ are the numbers of visits in each broadband filter and $i_{\rm lim}$ is the $5\sigma$ PSF-photometry limiting magnitude modeled as a linear function of seeing and visit count per patch ($4200 \times 4200$ pixels, $\sim 12\ \mathrm{arcmin}$).[^raw]
- **PSF model fidelity bounds** at $0.5^\circ$ scales for first-year science:
  $$\rho_1(0.5^\circ) < 3 \times 10^{-7} \quad (\text{requirement: } 4 \times 10^{-7}), \qquad \text{fractional PSF size residual} \approx 0.003 \quad (\text{requirement: } 4 \times 10^{-3})$$
  where $\rho_1$ is the PSF model shape residual correlation function evaluated with non-PSF stars.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $i_{\rm lim}$ | $5\sigma$ PSF-photometry $i$-band limiting magnitude | AB mag |
| $\rho_1$ | PSF model shape residual correlation function | dimensionless |
| $g, r, i, z, y$ | Number of visits in the five HSC broadband filters | count per `HEALPix` pixel |
| $z$ | Galaxy or spectroscopic redshift | dimensionless |
| $S/N$ | Photometric signal-to-noise ratio | dimensionless |
| $\text{FWHM}$ | Full width at half maximum of the $i$-band PSF | arcsec |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — S16A internal release Wide-layer $grizy$ imaging data (March 2014–April 2016, ~90 nights).[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8–10 m class telescope hosting HSC.[^raw]
- **re-Gaussianization** (`entities/re-gaussianization`, candidate) — Galaxy shape measurement method used to construct the first-year shear catalog.[^raw]
- **Bayesian Fourier Domain (BFD)** (`entities/bfd`, candidate) — Alternative shear inference algorithm planned for cross-comparison.[^raw]
- [metacalibration](../entities/metacalibration.md) — Self-calibrating shear response method recommended for future HSC data releases.[^raw]
- [HEALPix](../entities/healpix.md) — Pixelization (`NSIDE=1024`) used to impose the WLFDFC depth and visit-count cuts.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — External survey acknowledged for supporting calibration/data processing.[^raw]
- [LSST](../entities/rubin-lsst.md) — Software stack developed by the LSST Project used as the basis for HSC data processing.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary survey and camera producing the first-year shear catalog.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Host telescope for HSC.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Contemporary wide-area weak lensing survey compared for area vs. depth trade-offs.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Contemporary weak lensing survey.[^raw]
- [Euclid](../entities/euclid.md) — Next-generation space-based weak lensing mission.[^raw]
- [LSST](../entities/rubin-lsst.md) — Next-generation ground-based survey for which HSC acts as a pathfinder, and provider of pipeline software.[^raw]
- [WFIRST](../entities/wfirst.md) — Next-generation space-based weak lensing mission.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Parent survey of BOSS overlapping the HSC footprint.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic survey ($z \sim 0.7$) overlapping HSC for photo-$z$ clustering calibration, cluster finding, and galaxy-galaxy lensing.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) and **ACTPol** (`entities/actpol`, candidate) — CMB surveys overlapping the HSC footprint.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey offering multi-wavelength synergy with HSC.[^raw]
- **XMM-XXL** (`entities/xmm-xxl`, candidate) — X-ray survey overlapping HSC (via [XMM-Newton](../entities/xmm-newton.md)).[^raw]
- [GAMA](../entities/gama.md), **VVDS** (`entities/vvds`, candidate), [DEEP2](../entities/deep2.md), [zCOSMOS](../entities/zcosmos.md), **VIPERS** (`entities/vipers`, candidate), **HectoMap** (`entities/hectomap`, candidate), **AEGIS** (`entities/aegis`, candidate) — Deep spectroscopic surveys overlapping HSC.[^raw]
- [VIKING](../entities/viking.md), **VIDEO** (`entities/video`, candidate), **UKIDSS** (`entities/ukidss`, candidate) — Near-/mid-infrared imaging surveys overlapping HSC.[^raw]

## Concepts Covered
- [Cosmic shear](../concepts/cosmic-shear.md) — Primary cosmological weak lensing observable targeted by the catalog.[^raw]
- [PSF and sensor effects](../concepts/psf-and-sensor-effects.md) — PSF modeling residuals ($\rho_1$, fractional size error), PSF anisotropy correction, and detector/optical dithering effects.[^raw]
- [Photometric redshifts](../concepts/photometric-redshifts.md) — Source redshift distribution uncertainty, identified as the dominant systematic exceeding nominal requirements.[^raw]
- [Intrinsic alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic affecting cosmic shear interpretation.[^raw]
- [Baryonic feedback](../concepts/baryonic-feedback.md) — Baryonic effects on the matter power spectrum as an astrophysical uncertainty.[^raw]
- [Redshift-space distortions](../concepts/redshift-space-distortions.md) — Combined with galaxy-galaxy lensing and clustering to test gravity.[^raw]
- [Cluster cosmology](../concepts/cluster-cosmology.md) and [Mass-richness relation](../concepts/mass-richness-relation.md) — Cluster weak lensing as a mass-calibration tool for cluster abundances.[^raw]
- [Dark energy](../concepts/dark-energy.md) — Constraining cosmic acceleration and structure growth via tomographic weak lensing.[^raw]

## Limitations & Caveats
- **Narrow margin on PSF requirements:** Fractional PSF model size residuals ($\approx 0.003$ vs. $0.004$) and $\rho_1$ ($< 3 \times 10^{-7}$ vs. $4 \times 10^{-7}$) only narrowly meet first-year requirements, and the existing PSF algorithm will need to be replaced for full-survey areas and to recover best-seeing regions excluded from coadds.[^raw]
- **Large-scale star-galaxy shape correlations:** Spurious star-galaxy shape correlations appear on scales $> 1^\circ$ and must be modeled or mitigated in cosmic shear analyses.[^raw]
- **Photometric redshift dominance:** Photo-$z$ calibration uncertainty exceeds nominal conservative requirements and dominates the systematic error budget, requiring better faint-end spectroscopic training samples and clustering redshifts.[^raw]
- **Simulation-based shear calibration floor and blending:** Simulation-based calibration is limited to $\sim 10^{-2}$ uncertainty by imperfect knowledge of the galaxy population, and the dataset has a high rate of unrecognized blends affecting photo-$z$s.[^raw]
- **Blinding:** Cosmological analyses using this catalog apply catalog-level and analysis-level blinding to prevent confirmation bias.[^raw]

## Key Figures
- `seeing_map_lowres.eps` / `nexpi_map_lowres.eps` — Spatial maps of the $i$-band PSF FWHM and number of $i$-band exposures across the six HSC Wide fields (referenced in Section 2.2 text).[^raw]
- `effective_number_density_map_lowres.eps` — Spatial map of the effective source number density across the survey footprint.[^raw]
- `PSF_magnidute.eps`, `PSF_residual_size_corr.eps`, `PSF_residual_size_hist.eps`, `PSF_residual_size_hist_nonpsfstars.eps`, `PSF_residual_size_mag_dependence.eps`, `PSF_residual_shape_hist_nonpsfusedstars.eps` — Diagnostics of PSF star selection, PSF model size residuals (including non-PSF stars and magnitude dependence), and PSF model shape residual distributions.[^raw]
- `ms_rho1.eps`, `ms_rho1_reqs.eps`, `ms_rho2_reqs.eps` — PSF model shape residual correlation functions ($\rho_1$, $\rho_2$) compared against first-year weak lensing requirements.[^raw]
- `ms_brightstar.eps`, `ms_cmass.eps` — Null-test shear diagnostics around bright stars and CMASS galaxies.[^raw]
- `edist_all_calib.eps`, `magdist_all_calib.eps`, `frac_size_cut.eps` — Distributions of galaxy ellipticity, magnitude, and the fraction of galaxies passing size cuts.[^raw]

[^raw]: Mandelbaum, Rachel (2018). "The first-year shear catalog of the Subaru Hyper Suprime-Cam Subaru Strategic Program Survey." 2018PASJ...70S..25M.
