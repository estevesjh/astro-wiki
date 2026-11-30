---
type: Source
title: "KiDS-1000 catalogue: Weak gravitational lensing shear measurements"
description: "Presentation and null-test validation of the KiDS-1000 weak gravitational lensing shear catalogue for the SOM-calibrated gold galaxy sample."
tags: ["weak-lensing", "cosmic-shear", "shear-calibration"]
aliases: ["2021A&A...645A.105G", "2007.01845"]
bibcode: "2021A&A...645A.105G"
arxiv: "2007.01845"
doi: "10.1051/0004-6361/202038850"
year: 2021
first_author: "Giblin, Benjamin"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...645A.105G"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...645A.105G"
    title: "KiDS-1000 catalogue: Weak gravitational lensing shear measurements"
    author: "human:giblin"
    last_modified: "2021-01-01T00:00:00Z"
---

# Giblin (2021): KiDS-1000 catalogue: Weak gravitational lensing shear measurements

## Summary
This paper presents and validates the weak gravitational lensing shear catalogues from the fourth data release of the Kilo-Degree Survey (KiDS-1000), spanning 1006 square degrees of optical and near-infrared imaging (777.4 square degrees effective area after nine-band $ugriZYJHK_{\rm s}$ masking).[^raw] Weak lensing shapes are measured from the deep $r$-band OmegaCAM exposures using the *lens*fit likelihood-based model-fitting pipeline, which fits a PSF-convolved two-component bulge-and-disk model simultaneously across multiple dithered exposures, combined with a hybrid calibration scheme using *lens*fit self-calibration and $r$-band image simulations.[^raw]

For cosmological analyses, the catalogue is paired with five tomographic photometric redshift bins spanning $0.1 < z_{\rm B} \leq 1.2$ from BPZ, where a self-organising map (SOM) selection defines a `gold` sample of 21 million galaxies with well-represented spectroscopic calibration.[^raw] The paper executes a suite of point-spread function (PSF) accuracy tests, one-point and two-point shear null-tests, a COSEBIs E/B-mode decomposition, and a galaxy-galaxy lensing shear-ratio test around BOSS luminous red galaxies to demonstrate that residual systematics induce negligible bias on cosmological constraints on $S_8$.[^raw]

## Key Claims & Measurements
- **Survey footprint and depth:** KiDS-1000 covers $1006\ \mathrm{deg}^2$ in DR4 ($777.4\ \mathrm{deg}^2$ effective area across all nine $ugriZYJHK_{\rm s}$ bands in DR4.1), with a mean $r$-band seeing of $0.7\ \mathrm{arcsec}$ (scheduled below $0.8\ \mathrm{arcsec}$ FWHM) and a median $5\sigma$ point-source limiting magnitude of $r = 25.02 \pm 0.13$ (2 arcsec aperture).[^raw]
- **Gold sample size and density:** The SOM-calibrated `gold` sample contains 21 million galaxies with an effective number density of $n_{\rm eff}^{\rm gold} = 6.17\ \mathrm{arcmin}^{-2}$, representing a 20% reduction in effective number density relative to the full sample in exchange for reduced redshift systematic uncertainty.[^raw]
- **Photometric redshift calibration uncertainty:** Replacing the direct redshift calibration (DIR) method with the SOM approach reduces the uncertainty on the calibrated mean redshift across the five tomographic bins from $\sigma_{\overline{z}}^{\rm DIR} = [0.039, 0.023, 0.026, 0.012, 0.011]$ to $\sigma_{\overline{z}}^{\rm SOM} = [0.010, 0.011, 0.012, 0.008, 0.010]$.[^raw]
- **PSF model requirement:** Using the Paulin-Henriksson et al. (2008) ($\rho$-statistics) systematics model, errors in the KiDS-1000 PSF model are verified to induce less than a $0.1\sigma_{S_8}$ change in the inferred clustering parameter $S_8 = \sigma_8\sqrt{\Omega_{\rm m}/0.3}$.[^raw]
- **Empirical PSF residual systematics:** Although low-level PSF residual systematics are detected in the highest-redshift bins (originating from object selection and/or weight bias), a full MCMC cosmic shear analysis with the modelled systematic correction applied shifts $S_8$ by less than $0.06\sigma_{S_8}$ relative to the fiducial analysis.[^raw]
- **B-mode and shear-ratio null-tests:** COSEBIs B-modes are consistent with pure statistical noise, and the shear-ratio test around BOSS luminous red galaxies confirms consistent redshift scaling across tomographic source bins, while noting that marginalising over intrinsic alignments without a strong amplitude prior weakens the test's sensitivity to redshift or shear calibration biases.[^raw]

## Key Equations & Formalism
- **Cosmological clustering amplitude parameter:**
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}$$
  where $\sigma_8$ characterises the amplitude of matter fluctuations and $\Omega_{\rm m}$ is the cosmic matter density parameter; the $0.1\sigma_{S_8}$ requirement matches the typical variance between MCMC parameter inference runs using different random seeds.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Clustering amplitude parameter $\sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations on $8\,h^{-1}\mathrm{Mpc}$ scales | dimensionless |
| $\Omega_{\rm m}$ | Cosmic matter density parameter | dimensionless |
| $z_{\rm B}$ | Bayesian photometric redshift point estimate from BPZ | dimensionless |
| $n_{\rm eff}^{\rm gold}$ | Effective number density of the SOM `gold` galaxy sample | $\mathrm{arcmin}^{-2}$ |
| $\sigma_{\overline{z}}^{\rm SOM}$ | Uncertainty on the calibrated mean redshift per tomographic bin (SOM) | dimensionless |
| $\sigma_{\overline{z}}^{\rm DIR}$ | Uncertainty on the calibrated mean redshift per tomographic bin (DIR) | dimensionless |
| $\sigma_{S_8}$ | Statistical uncertainty on the inferred $S_8$ parameter | dimensionless |
| $\chi^2$ | Goodness-of-fit test statistic used to flag systematic contributions | dimensionless |
| $\theta$ | Angular separation scale | angular units |
| $r$ | KiDS weak-lensing detection and imaging band magnitude | AB mag |

## Data, Mocks & Tools Used
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — KiDS-1000 (DR4/DR4.1) $ugri$ optical imaging from the VST/OmegaCAM ($777.4\ \mathrm{deg}^2$ effective area).[^raw]
- [VIKING](../entities/viking.md) — Near-infrared $ZYJHK_{\rm s}$ imaging from VISTA combined with KiDS optical bands.[^raw]
- [lensfit](../entities/lensfit.md) — Likelihood-based bulge-and-disk model-fitting shear measurement pipeline applied to $r$-band exposures.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift estimation providing $z_{\rm B}$ point estimates for tomographic binning.[^raw]
- [THELI](../entities/theli.md) — Weak-lensing optimised $r$-band data reduction pipeline producing co-added detection images and unstacked exposures.[^raw]
- **Astro-WISE** (`entities/astro-wise`, candidate) — Multi-band optical $ugri$ co-addition pipeline for photometry.[^raw]
- [TreeCorr](../entities/treecorr.md) — Two-point correlation software package used in the null-test analyses.[^raw]
- [BOSS](../entities/boss.md) — Luminous red galaxy foreground lens sample used for the shear-ratio null-test.[^raw]
- **MICE** (`entities/mice`, candidate) — Mock galaxy simulation used to validate the SOM photometric redshift calibration methodology.[^raw]

## Entities Mentioned
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Primary Stage-III weak lensing survey analysed in this paper (KiDS-1000 / DR4).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Concurrent Stage-III weak lensing survey compared in area, depth, seeing, and PSF homogeneity.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Concurrent Stage-III weak lensing survey compared in depth and seeing ($0.58\ \mathrm{arcsec}$).[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic survey providing luminous red galaxy lenses for the shear-ratio test.[^raw]
- [SDSS](../entities/sdss.md) — SDSS-III survey infrastructure underlying BOSS.[^raw]
- [BPZ](../entities/bpz.md) — Photometric redshift code defining tomographic bins.[^raw]
- [Euclid](../entities/euclid.md) — Upcoming Stage-IV mission referenced for future high-redshift Flagship mocks and imaging.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV survey; LSST-DESC software review policy was followed for the public KiDS-1000 code.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration whose draft Software Policy guided the open-source release of the null-test pipeline.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Two-point shear correlations, COSEBIs E/B-mode decomposition, and systematic impact on $S_8$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Spatial, temporal, and flux-dependent PSF modelling, star-galaxy separation, detector-level effects, $\rho$-statistics, and empirical PSF residuals.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — BPZ point estimates, SOM `gold` calibration, and shear-ratio validation of the high-redshift tail.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Impact of intrinsic alignment model uncertainties on the constraining power of the shear-ratio test.[^raw]
- [S8 Tension / Clustering Parameter](../concepts/s8-tension.md) — Cosmological parameter $S_8 = \sigma_8\sqrt{\Omega_{\rm m}/0.3}$ used to set the $0.1\sigma_{S_8}$ systematic tolerance.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Likelihood-based *lens*fit shape fitting and full MCMC parameter inference to test systematic shifts in $S_8$.[^raw]

## Limitations & Caveats
- **SOM sample completeness trade-off:** Removing galaxies in colour-magnitude regions unrepresented by spectroscopy improves mean-redshift accuracy ($\sigma_{\overline{z}}^{\rm SOM} \leq 0.012$) at the cost of a 20% reduction in effective number density ($n_{\rm eff}^{\rm gold} = 6.17\ \mathrm{arcmin}^{-2}$).[^raw]
- **Selection and weight bias PSF residuals:** Residual PSF correlations are detected in the highest-redshift bins due to object selection and/or weight bias, though full MCMC propagation confirms a $< 0.06\sigma_{S_8}$ impact on $S_8$.[^raw]
- **High-redshift tail ($z > 1.4$) validation:** Mock galaxy catalogues lack reliable colours beyond $z > 1.4$ and clustering cross-correlations lack signal-to-noise there, leaving the shear-ratio test as the primary validation of the $z > 1.4$ tail.[^raw]
- **Intrinsic alignment degeneracy in the shear-ratio test:** When marginalising over the intrinsic alignment amplitude without a strong prior, the shear-ratio test becomes significantly less sensitive to biases in redshift or shear calibration.[^raw]

## Key Figures
- `COSEBIS_Bmodes_2Dbins_v2_goldclasses_Flag_SOM_Fid_C.png` — COSEBIs B-mode null-test across tomographic bin pairs for the SOM `gold` sample.[^raw]
- `CSys_LF_svn_309c_2Dbins_v2_goldclasses_Flag_SOM_Fid_auto_and_cross_BLIND_C.png` — Systematic correlation functions across auto- and cross-tomographic bins.[^raw]
- `K1000xBOSS_data_FitModel_MagFalse_AllBinsComparison_BlindC.png` — KiDS-1000 $\times$ BOSS shear-ratio comparison across tomographic bins.[^raw]
- `KAll.autocal.BlindC.alpha_VS_ZB.ZBcut0.1-1.2_LF_svn_309c_2Dbins_v2_goldclasses_THELI_INT.png` — PSF leakage parameter $\alpha$ as a function of photometric redshift $z_{\rm B}$ ($0.1 < z_{\rm B} \leq 1.2$).[^raw]
- `Plot_KN.BlindC.2Dgamma_tx.Ntiles475.SourceZBcut0.9-1.2.LensZcut0.2-0.7.png` — 2D tangential/cross-shear ($\gamma_{\rm t}, \gamma_\times$) galaxy-galaxy lensing null-test for $0.9 < z_{\rm B} \leq 1.2$ sources around $0.2 < z_{\rm l} < 0.7$ lenses.[^raw]
- `Plot_deltaxip_CovPatches7x7_zbin14_Landscape.png` — Spatial/patch-level $\Delta \xi_+$ consistency test across 7$\times$7 covariance patches.[^raw]
- `chip15_crstack.png` — Detector/chip-level diagnostic stack on OmegaCAM chip 15.[^raw]
- `epsf_and_depsf_K1000_V1.0.0_glab_321_X_Y_Update.png` — PSF ellipticity ($e_{\rm PSF}$) and residual ($\delta e_{\rm PSF}$) across focal-plane $(X, Y)$ coordinates.[^raw]
- `epsf_and_depsf_K1000_V1.0.0_glab_321_chip.png` — PSF ellipticity and residual per OmegaCAM CCD chip.[^raw]
- `star-col-col_492Fields.png` — Colour-colour diagram for star selection across 492 KiDS fields.[^raw]
- `star_gal_comp_LF_svn_309c_2Dbins_v2_goldclasses_Flag_SOM_Fid_auto_and_cross_BLIND_C.png` — Star-galaxy cross-correlation comparison across tomographic auto- and cross-bins.[^raw]

[^raw]: Giblin, Benjamin (2021). "KiDS-1000 catalogue: Weak gravitational lensing shear measurements." 2021A&A...645A.105G.
