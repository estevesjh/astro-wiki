---
type: Source
title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
description: "Tomographic cosmic shear analysis of 450 square degrees of KiDS $ugri$ imaging that constrains $S_8 = 0.745 \\pm 0.039$ and finds a $2.3\\sigma$ tension with Planck 2015."
tags: ["weak-lensing", "cosmic-shear", "cosmology"]
aliases: ["2017MNRAS.465.1454H", "1606.05338"]
bibcode: "2017MNRAS.465.1454H"
arxiv: "1606.05338"
doi: "10.48550/arXiv.1606.05338"
year: 2017
first_author: "Hildebrandt, H."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.465.1454H"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.465.1454H"
    title: "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing"
    author: "human:hildebrandt"
    last_modified: "2017-01-01T00:00:00Z"
---

# Hildebrandt (2017): KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing

## Summary
Hildebrandt et al. (2017) present a blinded tomographic cosmic shear analysis of $\sim 450\ \mathrm{deg}^2$ (454 tiles covering $449.7\ \mathrm{deg}^2$, with an effective unmasked area of $360.3\ \mathrm{deg}^2$) of four-band $ugri$ imaging from the Kilo-Degree Survey ([KiDS](../entities/kids.md)).[^raw] Using shear measurements for nearly 15 million galaxies ($14{,}640{,}774$ objects total) in four photometric redshift bins spanning $0.1 < z_{\rm B} \le 0.9$, the authors constrain cosmological parameters under a flat $\Lambda$CDM model with a prior on $H_0$ encompassing direct measurements.[^raw]

The analysis introduces major pipeline upgrades over KiDS-DR1/2, including a patch-wide global astrometric solution in [THELI](../entities/theli.md), tile-by-tile stellar locus regression (SLR) photometric calibration in **Astro-WISE** (`entities/astro-wise`, candidate), a new 'self-calibrating' version of [lensfit](../entities/lensfit.md) validated on end-to-end image simulations, and direct photometric redshift calibration using deep spectroscopic surveys.[^raw] Covariance matrices are computed analytically—incorporating super-sample covariance (SSC) for the first time in an observational cosmic shear analysis—and cross-checked against $N$-body mock catalogues.[^raw]

For flat $\Lambda$CDM, the authors measure $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.745 \pm 0.039$, which agrees well with other low-redshift large-scale structure probes and pre-Planck CMB results, while exhibiting a $2.3\sigma$ tension in $S_8$ and 'substantial discordance' in the full parameter space relative to [Planck](../entities/planck.md) 2015.[^raw] Extending the model to $w$CDM yields results fully consistent with a cosmological constant.[^raw]

## Key Claims & Measurements
- **Flat $\Lambda$CDM $S_8$ constraint:** $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.745 \pm 0.039$ using weak external priors including an $H_0$ prior encompassing recent direct measurements.[^raw]
- **Tension with Planck 2015:** $2.3\sigma$ tension in $S_8$ and 'substantial discordance' in the full parameter space compared to [Planck](../entities/planck.md) 2015; reconciling the two would require an unaccounted multiplicative shear bias of $m \sim 0.16$ or photo-$z$ bias of $\Delta z \sim 0.14$.[^raw]
- **Intrinsic alignment amplitude:** $A_{\rm IA} = 1.10 \pm 0.64$ assuming no luminosity or redshift dependence, resolving the earlier negative amplitude tension ($A_{\rm IA} = -1.18^{+0.96}_{-1.17}$) from [CFHTLenS](../entities/cfhtlens.md)+[WMAP](../entities/wmap.md)7 via improved low-$z_{\rm B}$ redshift calibration.[^raw]
- **Survey area and image quality:** 454 tiles covering $449.7\ \mathrm{deg}^2$ ($360.3\ \mathrm{deg}^2$ effective unmasked area) across five patches (G9, G12, G15, G23, GS), with $r$-band median seeing of $0.66\ \mathrm{arcsec}$ (all $< 0.96\ \mathrm{arcsec}$) and $5\sigma$ limiting magnitudes in a $2\ \mathrm{arcsec}$ aperture of $24.3, 25.1, 24.9, 23.8$ in $u, g, r, i$.[^raw]
- **Source catalogue statistics:** $14{,}640{,}774$ total galaxies with effective number density $n_{\rm eff} = 8.53\ \mathrm{arcmin}^{-2}$ (Heymans et al. 2012 definition) or $6.85\ \mathrm{arcmin}^{-2}$ (Chang et al. 2013 definition) and weighted ellipticity dispersion $\sigma_e = 0.290$.[^raw]
- **Tomographic bin properties ($0.1 < z_{\rm B} \le 0.9$, $\Delta z_{\rm B} = 0.2$):**
  - Bin 1 ($0.1 < z_{\rm B} \le 0.3$): $3{,}879{,}823$ galaxies, $n_{\rm eff} = 2.35$ (H12) / $1.94$ (C13) $\mathrm{arcmin}^{-2}$, $\sigma_e = 0.293$, $\langle z_{\rm DIR} \rangle_{\rm weighted} = 0.736 \pm 0.036$.[^raw]
  - Bin 2 ($0.3 < z_{\rm B} \le 0.5$): $2{,}990{,}099$ galaxies, $n_{\rm eff} = 1.86$ (H12) / $1.59$ (C13) $\mathrm{arcmin}^{-2}$, $\sigma_e = 0.287$, $\langle z_{\rm DIR} \rangle_{\rm weighted} = 0.574 \pm 0.016$.[^raw]
  - Bin 3 ($0.5 < z_{\rm B} \le 0.7$): $2{,}970{,}570$ galaxies, $n_{\rm eff} = 1.83$ (H12) / $1.52$ (C13) $\mathrm{arcmin}^{-2}$, $\sigma_e = 0.279$, $\langle z_{\rm DIR} \rangle_{\rm weighted} = 0.728 \pm 0.010$.[^raw]
  - Bin 4 ($0.7 < z_{\rm B} \le 0.9$): $2{,}687{,}130$ galaxies, $n_{\rm eff} = 1.49$ (H12) / $1.09$ (C13) $\mathrm{arcmin}^{-2}$, $\sigma_e = 0.288$, $\langle z_{\rm DIR} \rangle_{\rm weighted} = 0.867 \pm 0.006$.[^raw]
- **Shear calibration:** Multiplicative bias $m$ from end-to-end image simulations is $\sim 1\%$ with $0.3\%$ statistical error and $1\%$ systematic uncertainty (a factor of 4 smaller than [CFHTLenS](../entities/cfhtlens.md)); empirical additive shear calibration per patch and tomographic bin is on average a factor of 2 smaller than [CFHTLenS](../entities/cfhtlens.md).[^raw]
- **Covariance & $w$CDM:** Analytical covariance agrees with $N$-body mocks on small scales while capturing large-scale super-sample covariance (SSC) missed by mocks; varying the dark energy equation-of-state parameter $w$ in $w$CDM is fully consistent with a cosmological constant.[^raw]

## Key Equations & Formalism
- **Lensing amplitude parameter ($S_8$):**
  $$S_8 \equiv \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}$$
  where $\sigma_8$ is the root-mean-square density fluctuation in spheres of radius $8\ \mathrm{Mpc}$ (in standard $h^{-1}\ \mathrm{Mpc}$ convention) and $\Omega_{\rm m}$ is the present-day matter density parameter.[^raw]
- **Photometric redshift outlier criterion:**
  $$\left|\frac{z_{\rm spec} - z_{\rm B}}{z_{\rm spec}}\right| > 0.15$$
  where $z_{\rm spec}$ is the spectroscopic redshift and $z_{\rm B}$ is the Bayesian point estimate from [BPZ](../entities/bpz.md); restricting the sample to $0.1 < z_{\rm B} \le 0.9$ keeps the outlier rate below $10\%$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude combination $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation in $8\ \mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $z_{\rm B}$ | [BPZ](../entities/bpz.md) Bayesian point-estimate photometric redshift | dimensionless |
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $z_{\rm DIR}$ | Weighted direct-calibration redshift distribution | dimensionless |
| $\Delta z_{\rm B}$ | Tomographic bin width ($\Delta z_{\rm B} = 0.2$) | dimensionless |
| $n_{\rm eff}$ | Effective weighted galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $\sigma_e$ | Weighted galaxy ellipticity dispersion | dimensionless |
| $m$ | Multiplicative shear calibration bias | dimensionless |
| $A_{\rm IA}$ | Intrinsic alignment amplitude | dimensionless |
| $\theta$ | Angular separation on the sky | $\mathrm{arcmin}$ |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — KiDS-450 four-band $ugri$ imaging dataset ($454$ tiles, $449.7\ \mathrm{deg}^2$ total, $360.3\ \mathrm{deg}^2$ effective)[^raw]
- **OmegaCAM** (`entities/omegacam`, candidate) — CCD mosaic camera on the **VLT Survey Telescope (VST)** (`entities/vst`, candidate) used for KiDS observations[^raw]
- **Astro-WISE** (`entities/astro-wise`, candidate) — Multi-colour $ugri$ data reduction, coaddition, and stellar locus regression photometric calibration[^raw]
- [THELI](../entities/theli.md) — $r$-band weak-lensing reduction preserving individual exposures with patch-wide global astrometric calibration[^raw]
- [SExtractor](../entities/sextractor.md) — Master $r$-band detection catalogue generation[^raw]
- [lensfit](../entities/lensfit.md) — Self-calibrating Bayesian galaxy shape measurement code[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift estimation ($z_{\rm B}$ and $P(z)$)[^raw]
- [SDSS](../entities/sdss.md) — DR12 absolute astrometric reference for northern patches (G9, G12, G15)[^raw]
- [2MASS](../entities/2mass.md) — Absolute astrometric reference for multi-colour coadds and southern patches (G23, GS)[^raw]
- **VST ATLAS** (`entities/vst-atlas`, candidate) — Overlapping $r$-band exposures used in the global astrometric solution for G23 and GS[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic survey overlapping G9, G12, G15, and G23[^raw]
- [zCOSMOS](../entities/zcosmos.md) and [DEEP2](../entities/deep2.md) — Deep spectroscopic catalogues used for photometric redshift calibration and tests[^raw]
- **athena** (`entities/athena`, candidate) — Correlation function measurement software[^raw]
- **nicaea** (`entities/nicaea`, candidate) — Theoretical cosmic shear modelling software[^raw]
- [CAMB](../entities/camb.md) and **CosmoMC** (`entities/cosmomc`, candidate) — Boltzmann solver and MCMC parameter inference[^raw]

## Entities Mentioned
- [KiDS](../entities/kids.md) — Primary weak-lensing survey analysed in this work[^raw]
- [Planck](../entities/planck.md) — CMB experiment whose 2015 results are in $2.3\sigma$ tension with KiDS-450 $S_8$[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Earlier cosmic shear survey used as a benchmark for $S_8$ tension, shear calibration, and $A_{\rm IA}$ comparison[^raw]
- [DES](../entities/des.md) — Contemporary weak-lensing survey compared in the discussion of CMB vs. lensing tension[^raw]
- [WMAP](../entities/wmap.md) — Pre-Planck CMB mission (WMAP7 joint analysis with CFHTLenS compared for $A_{\rm IA}$)[^raw]
- [COSMOS](../entities/cosmos.md) — Calibration field for direct photometric redshift tests[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), and [WFIRST](../entities/wfirst.md) — Next-generation cosmic shear surveys motivated in the introduction[^raw]
- [VIKING](../entities/viking.md) — Near-infrared survey ($ZYJHK_{\rm s}$) complementing KiDS for future photo-$z$ improvements[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe measured via tomographic two-point shear correlation functions[^raw]
- [S8 Tension](../concepts/s8-tension.md) — $2.3\sigma$ discrepancy in $S_8$ and full-parameter discordance between KiDS-450 and Planck 2015[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Four-band $ugri$ BPZ estimates calibrated via weighted direct spectroscopic calibration (DIR), angular cross-correlations, and $P(z)$[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic jointly constrained ($A_{\rm IA} = 1.10 \pm 0.64$)[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Impact on the non-linear matter power spectrum marginalised over in the theoretical model[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical covariance including super-sample covariance (SSC), validated against $N$-body mock catalogues[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Shapelet PSF modelling and Gaussianisation for photometry; small-scale shear B-modes[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$CDM extension tested and found consistent with a cosmological constant[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Referenced as a complementary large-scale structure probe[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Blinded MCMC cosmological parameter estimation[^raw]

## Limitations & Caveats
- **Small-scale B-modes:** Significant low-level shear B-modes are detected on the smallest angular scales, indicating an uncorrected systematic; restricting to $\theta \ge 4.2\ \mathrm{arcmin}$ or modelling the B-modes does not alter the cosmological conclusions or the tension with [Planck](../entities/planck.md).[^raw]
- **Four-band photo-$z$ range and outliers:** Restricting to $0.1 < z_{\rm B} \le 0.9$ is required to keep the photo-$z$ outlier rate below $10\%$, and finer tomographic binning ($\Delta z_{\rm B} < 0.2$) is precluded by four-band $ugri$ photo-$z$ uncertainties and additive shear calibration requirements.[^raw]
- **Areal coverage of cross-correlation calibration:** Angular cross-correlation redshift calibration has small areal overlap, making its statistical uncertainties dominate the error budget and yielding weaker constraints than the primary DIR method.[^raw]
- **Covariance assumptions:** $N$-body mock covariances underestimate large-scale variance due to missing super-sample covariance (SSC), requiring reliance on the analytical covariance for final constraints.[^raw]

## Key Figures
- `G12-epolar-Rpkfail.png` — Diagnostic plot for the G12 patch in the raw directory.[^raw]
- `G23-large.png` — Diagnostic plot for the G23 patch (large scale) in the raw directory.[^raw]
- `G23-small.png` — Diagnostic plot for the G23 patch (small scale) in the raw directory.[^raw]
- `G23_binarycut.png` — Binary cut diagnostic plot for the G23 patch in the raw directory.[^raw]
- `GAMA_DIR_best.pdf` — Direct photometric redshift calibration comparison using GAMA spectroscopy.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_u.pdf` — Image simulation spectroscopic-weight $u$-band magnitude histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_g.pdf` — Image simulation spectroscopic-weight $g$-band magnitude histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_r.pdf` — Image simulation spectroscopic-weight $r$-band magnitude histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_i.pdf` — Image simulation spectroscopic-weight $i$-band magnitude histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_u-g.pdf` — Image simulation spectroscopic-weight $u-g$ colour histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_g-r.pdf` — Image simulation spectroscopic-weight $g-r$ colour histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_r-i.pdf` — Image simulation spectroscopic-weight $r-i$ colour histogram.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_u-g_g-r.pdf` — Image simulation spectroscopic-weight $u-g$ vs. $g-r$ colour-colour distribution.[^raw]
- `IMSIM_Gall30th_2016-01-14_deepspecz_photoz_1000_4_specweight_histogram_g-r_r-i.pdf` — Image simulation spectroscopic-weight $g-r$ vs. $r-i$ colour-colour distribution.[^raw]
- `KIDS_3p6_-34p1_GAAP_p1p2.png` — KiDS GAAP photometry diagnostic image for pointing at $(3.6, -34.1)$.[^raw]

[^raw]: Hildebrandt, H. (2017). "KiDS-450: cosmological parameter constraints from tomographic weak gravitational lensing." 2017MNRAS.465.1454H.
