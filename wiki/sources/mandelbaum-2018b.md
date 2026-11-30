---
type: Source
title: "Weak lensing shear calibration with simulations of the HSC survey"
description: "GalSim-based image simulations using HST COSMOS galaxy cutouts and HSC observing conditions quantify and calibrate multiplicative, additive, blending, and selection shear biases for the first-year HSC weak lensing catalog to the 1 per cent level."
tags: ["weak-lensing", "shear-calibration", "image-simulations"]
aliases: ["2018MNRAS.481.3170M", "1710.00885"]
bibcode: "2018MNRAS.481.3170M"
arxiv: "1710.00885"
doi: "10.1093/mnras/sty2420"
year: 2018
first_author: "Mandelbaum, Rachel"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.481.3170M"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.481.3170M"
    title: "Weak lensing shear calibration with simulations of the HSC survey"
    author: "human:mandelbaum"
    last_modified: "2018-01-01T00:00:00Z"
---

# Mandelbaum (2018): Weak lensing shear calibration with simulations of the HSC survey

## Summary

This paper presents the image simulation suite used to calibrate ensemble weak lensing shear estimates and build the systematic error budget for the first-year [Hyper Suprime-Cam (HSC)](../entities/hsc.md) survey shear catalog.[^raw] Because empirical null tests on survey data cannot directly detect multiplicative shear calibration biases, the authors generate coadded $i$-band image simulations with `GalSim` `v1.4.2` that reproduce HSC observing conditions—including pixel-basis coadd PSF models, sky noise variances, and correlated noise from image resampling—paired with realistic galaxy morphologies from [Hubble Space Telescope (HST)](../entities/hst.md) [COSMOS](../entities/cosmos.md) F814W imaging.[^raw]

A central finding is that retaining nearby galaxies in the input *HST* postage stamps and running the full HSC detection and deblending pipeline is essential to reproduce the observed distributions of galaxy sizes and magnitudes.[^raw] Even with HSC's $0.58\arcsec$ median $i$-band seeing, unrecognized blends in ground-based imaging induce a $\sim 10$ per cent-level multiplicative shear bias in the re-Gaussianization moments-based shear estimator.[^raw] After accounting for model bias, noise bias, nearby-object light, unrecognized blends, and selection/weight biases, the multiplicative shear biases in the first-year HSC shear catalog are controlled at roughly the 1 per cent level.[^raw]

## Key Claims & Measurements

- **HSC survey source density and seeing:** The first-year HSC weak lensing shear catalog achieves a raw source number density of $24.6\ \mathrm{arcmin}^{-2}$ ($21.8\ \mathrm{arcmin}^{-2}$ effective) with a typical $i$-band seeing of $0.58\arcsec$.[^raw]
- **Simulation ensemble design:** The suite comprises $800$ subfields, each containing a $100 \times 100$ grid of galaxy postage stamps ($10^4$ objects of interest per subfield) arranged in $90^\circ$-rotated pairs to nearly cancel intrinsic shape noise, with each subfield assigned a distinct constant lensing shear, HSC coadd PSF model, and noise variance.[^raw]
- **Correlated noise characterization:** Using blank sky $21 \times 21$ pixel cutouts ($\ge 95$ per cent unflagged pixels; $\sim 80$ of $200$ random positions per $\sim 12 \times 12\arcmin$ patch), the 1-pixel separation noise correlation from coadd resampling typically ranges from $0.08$ to $0.11$ (with occasional excursions from $0.06$ to $0.13$).[^raw]
- **COSMOS *HST* parent samples:** Galaxy images are drawn from the $1.64\ \mathrm{deg}^2$ COSMOS ACS F814W survey ($575$ pointings drizzled to $0.03\arcsec/\mathrm{pix}$), comparing four parent samples: deblended *HST* images with $\mathrm{F814W} < 25.2$ and 7 per cent marginal-object cuts (Sample 1), parametric fits (Sample 2), un-deblended *HST*-selected images (Sample 3), and fiducial HSC-selected images including nearby structure (Sample 4).[^raw]
- **Nearby-object and blending bias:** Nearby galaxies and unrecognized blends produce a $\sim 10$ per cent-level multiplicative bias ($\Delta m$), while the corresponding differential additive bias ($\Delta a$) remains consistent with zero across limiting magnitudes.[^raw]
- **Parent selection sensitivity:** Switching between *HST*-based selection (Sample 3) and fiducial HSC-detectability selection (Sample 4) introduces $\sim 2$ per cent differences in multiplicative shear calibration $\Delta m$.[^raw]
- **Subsample cut stability and overall precision:** Cuts on apparent magnitude (not explicitly parameterized in the calibration) yield marginally significant ($2.5\sigma$) multiplicative biases that remain $3\times$ smaller than conservative HSC requirements, and overall multiplicative biases are controlled at the $\sim 1$ per cent level.[^raw]

## Key Equations & Formalism

- **Re-Gaussianization distortion components** $(e_1, e_2)$ used as the per-galaxy shape estimate on coadded $i$-band images:
  $$(e_\mathrm{1},e_\mathrm{2}) = \frac{1-(b/a)^2}{1+(b/a)^2}(\cos 2\phi, \sin 2\phi)$$
  where $b/a$ is the galaxy axis ratio and $\phi$ is the position angle of the major axis relative to the equatorial coordinate system.[^raw]
- **Resolution factor** $R_2$ quantifying how well-resolved a galaxy is relative to the PSF:
  $$R_2 = 1 - \frac{T_\mathrm{P}}{T_\mathrm{I}}$$
  where $T_\mathrm{P}$ is the trace of the PSF moment matrix and $T_\mathrm{I}$ is the trace of the observed (PSF-convolved) galaxy moment matrix, such that well-resolved galaxies have $R_2 \sim 1$ and poorly resolved objects have $R_2 \sim 0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $(e_1, e_2)$ | Galaxy shape distortion components | dimensionless, equatorial coordinates |
| $b/a$ | Galaxy minor-to-major axis ratio | dimensionless |
| $\phi$ | Position angle of galaxy major axis | equatorial coordinate system |
| $g$ | Reduced gravitational lensing shear | dimensionless |
| $R_2$ | Galaxy-to-PSF resolution factor | dimensionless ($0 \lesssim R_2 \lesssim 1$) |
| $T_{\mathrm{P}}$ | Trace of the PSF moment matrix | $\mathrm{pixel}^2$ or $\mathrm{arcsec}^2$ |
| $T_{\mathrm{I}}$ | Trace of the observed (PSF-convolved) galaxy moment matrix | $\mathrm{pixel}^2$ or $\mathrm{arcsec}^2$ |
| $\Delta m$ | Differential multiplicative shear calibration bias | dimensionless |
| $\Delta a$ | Differential additive shear calibration bias | dimensionless |
| $\mathrm{S/N}$ | Unforced $i$-band `cmodel` flux signal-to-noise ratio | dimensionless |

## Data, Mocks & Tools Used

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Target wide-field imaging survey providing coadd PSF models, blank-sky noise variances, resampling noise correlations, and first-year weak lensing shear catalog requirements.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) / [COSMOS](../entities/cosmos.md) — ACS F814W high-resolution galaxy cutouts ($0.03\arcsec/\mathrm{pix}$) deconvolved and re-convolved to simulate realistic galaxy morphologies and nearby objects.[^raw]
- [GalSim](../entities/galsim.md) — Open-source image simulation package (`v1.4.2`) used for Fourier-space rendering of sheared, PSF-convolved postage-stamp subfields and re-Gaussianization shape measurement.[^raw]
- **SynPipe** (`entities/synpipe`, candidate) — Complementary HSC synthetic-galaxy injection pipeline noted for addressing distinct systematics by injecting galaxies directly into real HSC data.[^raw]

## Entities Mentioned

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary survey calibrated in this study.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Telescope hosting the HSC instrument.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Source of space-based galaxy imaging.[^raw]
- [COSMOS](../entities/cosmos.md) — $1.64\ \mathrm{deg}^2$ ACS F814W field and photometric redshift catalog supplying parent galaxy samples.[^raw]
- [GalSim](../entities/galsim.md) — Image simulation and re-Gaussianization PSF-correction software.[^raw]
- **GREAT3** (`entities/great3`, candidate) — Weak lensing simulation challenge whose subfield grid and parent-sample methodology informed the HSC simulation design.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Self-calibration method discussed as the planned primary approach for future HSC releases.[^raw]
- [Pan-STARRS1 (PS1)](../entities/pan-starrs.md) — Survey acknowledged for external calibration infrastructure.[^raw]
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — LSST data management software stack upon which the HSC pipeline is built.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological observable requiring percent-level multiplicative and additive shear bias control.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Re-Gaussianization PSF correction, resolution factor $R_2$, and coadd PSF modeling.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological parameter target motivating weak lensing systematic error control.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Matched COSMOS photo-$z$ catalog and unmodeled photo-$z$ blend/selection biases.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Independent cross-check for optical shear calibration, though lacking statistical power to replace simulations for HSC.[^raw]

## Limitations & Caveats

- **Coadd-level simulation:** Simulating coadds directly rather than individual exposures omits coaddition systematics such as relative astrometric errors, sky-level misestimation, PSF modeling errors, and star-galaxy contamination (addressed empirically in companion HSC catalog tests).[^raw]
- **Single-band ($i$-band) scope:** The simulations cannot constrain photometric redshift errors, selection biases from photometric redshift cuts, or unrecognized blends of galaxies at different redshifts carrying different lensing shears.[^raw]
- **Unmodeled instrumental and higher-order effects:** Chromatic PSFs, detector defects/non-linearities, non-weak shear signals, and flexion are excluded.[^raw]
- **Spatial variation of noise correlation:** A single survey-averaged noise correlation function is used across all subfields, neglecting local variations in the 1-pixel correlation ($0.06$--$0.13$).[^raw]
- **Magnitude depth limit:** Dependence on *HST* COSMOS training data restricts the calibrated sample to $i < 24.5$.[^raw]

## Key Figures

- `noise_corr.eps` — Average pixel-to-pixel noise correlation function as a function of pixel separation measured from blank-sky HSC cutouts.[^raw]
- `bb.eps` — Additional multiplicative shear calibration bias ($\Delta m$) from nearby objects and unrecognized blends as a function of sample limiting magnitude.[^raw]
- `cosmos_coadds_dmag_comparison_0_2.eps` — Comparison of COSMOS and HSC coadd magnitude differences.[^raw]
- `msel_pedge_res_upperlim.eps` — Diagnostic of multiplicative selection bias and resolution upper limits.[^raw]
- `parentsamp_dist_mag.eps` — Magnitude distributions across the simulated parent galaxy samples.[^raw]
- `parentsamp_dist_res.eps` — Resolution factor ($R_2$) distributions across the simulated parent galaxy samples.[^raw]
- `parentsamp_sn_res_dm_da.eps` — Differential multiplicative ($\Delta m$) and additive ($\Delta a$) biases across parent samples as a function of $\mathrm{S/N}$ and resolution.[^raw]
- `s16a_v2.0_v4sims_calib_by_field_distributions_data_v_sims.eps` — Per-field comparison of galaxy property distributions between HSC data and simulations.[^raw]
- `s16a_v2.0_v4sims_calib_intrinsicshape_2d_limcolorrange.eps` — Two-dimensional intrinsic shape distribution diagnostics across color/magnitude ranges.[^raw]
- `s16a_v2.0_v4sims_calib_noise_var_comparison.eps` — Comparison of noise variance properties between HSC data and simulations.[^raw]
- `s16a_v2.0_v4sims_calib_overall_distributions_1d.eps` — Overall 1D galaxy property distributions comparing HSC data and simulations.[^raw]
- `s16a_v2.0_v4sims_calib_overall_distributions_2d.eps` — Overall 2D galaxy property distributions comparing HSC data and simulations.[^raw]
- `s16a_v2.0_v4sims_calib_psf_e.eps` — PSF ellipticity distribution comparison between HSC data and simulations.[^raw]
- `s16a_v2.0_v4sims_calib_psf_size.eps` — PSF size distribution comparison between HSC data and simulations.[^raw]
- `s16a_v2.0_v4sims_calib_sigmae_cat_estimated_ratio.eps` — Comparison of catalog-estimated to measured shape-measurement uncertainty ($\sigma_e$) ratios.[^raw]

[^raw]: Mandelbaum, Rachel (2018). "Weak lensing shear calibration with simulations of the HSC survey." 2018MNRAS.481.3170M.
