---
type: Source
title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
description: "Blinded 2x2pt cosmological analysis combining HSC-Y1 galaxy-galaxy weak lensing and SDSS projected galaxy clustering down to nonlinear scales using Dark Emulator and a halo occupation distribution model."
tags: ["cosmology", "weak-lensing", "galaxy-clustering", "author-selection"]
author_selection: true
aliases: ["2022PhRvD.106h3520M", "2111.02419"]
bibcode: "2022PhRvD.106h3520M"
arxiv: "2111.02419"
doi: "10.48550/arXiv.2111.02419"
year: 2022
first_author: "Miyatake, Hironao"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.106h3520M"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.106h3520M"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake"
    last_modified: "2022-01-01T00:00:00Z"
---

# Miyatake (2022): Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS

## Summary
This paper presents a blinded joint $2\times 2\mathrm{pt}$ cosmological analysis combining galaxy-galaxy weak lensing ($\Delta\Sigma$) and projected galaxy clustering ($w_{gg}$) measured from the Hyper Suprime-Cam Year-1 (HSC-Y1) imaging data and spectroscopic SDSS-III/BOSS DR11 LOWZ and CMASS galaxy catalogs across $0.15 < z < 0.7$.[^raw] Rather than using flux-limited samples, the authors construct luminosity-limited lens and clustering tracer samples in three spectroscopic redshift bins, which behave as nearly volume-limited samples with weak redshift evolution and allow straightforward modeling of magnification bias.[^raw] For the weak lensing measurements, a single sample of 4 million HSC-Y1 source galaxies with photometric redshifts above $0.75$ over $\sim 140\,\mathrm{deg}^2$ ($136.9\,\mathrm{deg}^2$ full-depth full-color footprint) is used behind all three lens redshift bins, enabling self-calibration of residual photo-$z$ biases by comparing the relative $\Delta\Sigma$ amplitudes across lens redshifts.[^raw]

To extract cosmological information from mildly nonlinear scales while marginalizing over galaxy bias uncertainties, the analysis models $\Delta\Sigma$ and $w_{gg}$ from $R \simeq 3\,h^{-1}\mathrm{Mpc}$ and $R \simeq 2\,h^{-1}\mathrm{Mpc}$, respectively, up to $30\,h^{-1}\mathrm{Mpc}$ (excluding baryon acoustic oscillation scales) under a flat $\Lambda$CDM cosmology.[^raw] Theoretical predictions are computed using the $N$-body-trained `Dark Emulator` package coupled with a halo occupation distribution (HOD) prescription and roughly 20 nuisance parameters.[^raw] After unblinding, the resulting flat $\Lambda$CDM constraints are broadly consistent with both *Planck* 2018 and other Stage-III weak lensing surveys (DES and KiDS), though intersecting the $(\Omega_{\rm m}, S_8)$ posterior at $\Omega_{\rm m}=0.3$ hints at a lower $\sigma_8$ value than *Planck*.[^raw]

## Key Claims & Measurements
- **Weak lensing detection significance:** Despite the $136.9\,\mathrm{deg}^2$ HSC-Y1 footprint, the deep imaging ($i < 24.5$ `cmodel` magnitude cut, $\sim 0.6^{\prime\prime}$ seeing FWHM) yields integrated signal-to-noise ratios of $S/N \sim 15$ for $\Delta\Sigma$ over $3 \le R/[h^{-1}\mathrm{Mpc}] \le 30$ across the three SDSS lens redshift bins.[^raw]
- **Precision on $S_8$ and optimal degeneracy direction:** The joint analysis achieves a precision of $\sigma(S_8) \simeq 0.05$ on $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ in flat $\Lambda$CDM, and obtains tighter constraints along the $2\times 2\mathrm{pt}$ degeneracy direction $S_8(\alpha=0.17) \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.17}$.[^raw]
- **Robustness to galaxy-halo connection uncertainties:** Mock-catalog tests demonstrate that any systematic bias in $S_8$ from galaxy-halo connection modeling uncertainties is less than $\sim 50\%$ of the statistical uncertainty on $S_8$, unless halo assembly bias is unexpectedly large.[^raw]
- **Comparison with large-scale perturbation theory ("minimal bias"):** Interpreting small-scale nonlinear information with `Dark Emulator` yields tighter cosmological constraints than the companion large-scale perturbation-theory analysis (Sugiyama et al. 2021) on the same data vector; in 3 out of 10 noisy mock realizations, sample variance produces central-value shifts comparable to the offset observed between the two methods.[^raw]
- **Self-calibration of photo-$z$ errors:** Using a single HSC-Y1 source sample ($z_{\rm phot} > 0.75$) across three spectroscopic SDSS lens bins constrains the residual photo-$z$ bias nuisance parameter directly from the relative $\Delta\Sigma$ amplitudes.[^raw]

## Key Equations & Formalism
- **Highest density credible interval (HDI):** Central parameter values are reported as the 1D marginalized posterior mode, with 68% credible intervals defined by
  $$\int_{{\bf p}\in{\cal P}>{\cal P}_{68}}\!\mathrm{d}{\bf p}~{\cal P}({\bf p})=0.68$$
  where ${\cal P}({\bf p})$ is the 1D or 2D marginalized posterior probability density function.[^raw]
- **Clustering amplitude and optimal $2\times 2\mathrm{pt}$ degeneracy parameter:**
  $$S_8 \equiv \sigma_8\left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.5}, \qquad S_8(\alpha=0.17) \equiv \sigma_8\left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.17}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8\,h^{-1}\mathrm{Mpc}$ scales and $\Omega_{\rm m}$ is the present-day matter density parameter.[^raw]
- **Distortion ellipticity definition in the HSC-Y1 shape catalog:**
  $$(e_1, e_2) = (e\cos 2\phi, e\sin 2\phi), \qquad e = \frac{a^2 - b^2}{a^2 + b^2}$$
  where $\phi$ is the position angle and $a, b$ are the PSF-corrected major and minor axes.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma$ | Galaxy-galaxy weak lensing excess surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$; modeled over $3 \le R \le 30\,h^{-1}\mathrm{Mpc}$ |
| $w_{gg}$ | Projected galaxy auto-correlation function | $h^{-1}\mathrm{Mpc}$; modeled over $2 \le R \le 30\,h^{-1}\mathrm{Mpc}$ |
| $R$ | Comoving projected separation | $h^{-1}\mathrm{Mpc}$ |
| $z$ | Redshift | dimensionless; lens bins in $0.15 < z < 0.7$, sources $z_{\rm phot} > 0.75$ |
| $\sigma_8$ | Present-day linear matter fluctuation amplitude on $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $S_8$ | Standard lensing clustering amplitude $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $S_8(\alpha=0.17)$ | Optimal $2\times 2\mathrm{pt}$ degeneracy parameter $\sigma_8(\Omega_{\rm m}/0.3)^{0.17}$ | dimensionless |
| $(e_1, e_2)$ | PSF-corrected galaxy distortion ellipticity components | dimensionless; $e=(a^2-b^2)/(a^2+b^2)$ |
| ${\cal P}({\bf p})$ | Marginalized posterior probability density function | dimensionless |

## Data, Mocks & Tools Used
- **HSC-Y1** (`entities/hsc-y1`, candidate) — First-year Subaru Hyper Suprime-Cam wide-field weak lensing shear and photo-$z$ catalogs ($136.9\,\mathrm{deg}^2$ FDFC footprint across six fields, 4 million source galaxies with $z_{\rm phot} > 0.75$ selected from $>12$ million galaxies at $i < 24.5$).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-III/BOSS DR11 spectroscopic LOWZ and CMASS galaxy catalogs ($0.15 < z < 0.7$) used to construct luminosity-limited lens and $w_{gg}$ tracer samples.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — $N$-body-simulation-based emulator providing fast, accurate predictions of halo mass functions, halo-matter cross-correlations, and halo auto-correlations for flat $w$CDM cosmologies.[^raw]

## Entities Mentioned
- **HSC-Y1** (`entities/hsc-y1`, candidate) — Source galaxy shape and photometric redshift catalogs for $\Delta\Sigma$.[^raw]
- [HSC-Y3](../entities/hsc-y3.md) — Follow-up HSC Year 3 shape catalog ($\sim 430\,\mathrm{deg}^2$) noted for future improvements.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic LOWZ and CMASS galaxy samples.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Halo clustering emulator used for theoretical templates.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference cosmology compared against the unblinded $S_8$ and $\sigma_8$ constraints.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Stage-III weak lensing survey compared in external contour checks.[^raw]
- [KiDS (Kilo-Degree Survey)](../entities/kids.md) — Stage-III weak lensing survey compared in external contour checks.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Pipeline heritage acknowledged for HSC data reduction software.[^raw]

## Concepts Covered
- [Galaxy-galaxy weak lensing ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Measured across three spectroscopic lens bins using a single HSC-Y1 source sample.[^raw]
- **Projected Galaxy Clustering ($w_{gg}$)** (`concepts/projected-galaxy-clustering`, candidate) — Auto-correlation of luminosity-limited SDSS galaxies modeled jointly with $\Delta\Sigma$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Emulator-based halo model framework combined with an HOD prescription down to $2$–$3\,h^{-1}\mathrm{Mpc}$.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Empirical galaxy-halo connection parameterized with nuisance parameters marginalized during inference.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Emulated halo abundance ingredient within `Dark Emulator`.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Tested as a potential systematic floor; results remain unbiased unless assembly bias is unexpectedly large.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — Evaluates consistency of late-time clustering amplitude $S_8$ and $\sigma_8$ against *Planck* CMB constraints.[^raw]
- **Photometric Redshift Calibration** (`concepts/photo-z-calibration`, candidate) — Self-calibration of residual photo-$z$ bias via multi-lens-redshift $\Delta\Sigma$ amplitude ratios.[^raw]
- **Magnification Bias** (`concepts/magnification-bias`, candidate) — Modeled straightforwardly using the luminosity-limited SDSS lens sample selection.[^raw]

## Limitations & Caveats
- **Restricted sky overlap:** The HSC-Y1 FDFC footprint covers $136.9\,\mathrm{deg}^2$, limiting statistical precision ($\sigma(S_8) \simeq 0.05$) relative to the full $\sim 1{,}000\,\mathrm{deg}^2$ HSC survey or Stage-III cosmic shear surveys.[^raw]
- **Exclusion of large-scale geometrical and RSD information:** Scales above $30\,h^{-1}\mathrm{Mpc}$ (including BAO) and redshift-space distortions are intentionally excluded from this projected $2\times 2\mathrm{pt}$ analysis.[^raw]
- **Assembly bias sensitivity:** While standard galaxy-halo connection uncertainties bias $S_8$ by $<50\%$ of the statistical error, an unexpectedly large halo assembly bias could still shift the inferred cosmology.[^raw]
- **Sample variance across scale cuts:** Comparison with the large-scale perturbation-theory analysis (Sugiyama et al. 2021) shows central-value shifts driven by sample variance across different radial scale cuts.[^raw]

## Key Figures
- `bias.pdf` — Galaxy bias or systematic bias test results across scales/samples.[^raw]
- `boost.pdf` — Boost factor measurements for the HSC-Y1 $\Delta\Sigma$ lensing signal.[^raw]
- `chi2.pdf` — Goodness-of-fit $\chi^2$ summary for the joint $\Delta\Sigma + w_{gg}$ model fits.[^raw]
- `clustering_covariance.pdf` — Covariance matrix for the projected galaxy clustering $w_{gg}$ measurements.[^raw]
- `clustering_cumulative_sn_from_large_scale.pdf` — Cumulative signal-to-noise ratio of the clustering signal integrated from large scales.[^raw]
- `cmass1_deltaSigma_photoz_diff.pdf` — Sensitivity of the CMASS1 $\Delta\Sigma$ signal to photometric redshift differences.[^raw]
- `cmass2_deltaSigma_photoz_diff.pdf` — Sensitivity of the CMASS2 $\Delta\Sigma$ signal to photometric redshift differences.[^raw]
- `contour_5vs2_cosmo.pdf` — Comparison of cosmological parameter contours under 5-parameter vs. 2-parameter configurations.[^raw]
- `contour_baseline_all.pdf` — Full marginalized posterior contours for cosmological and nuisance parameters in the baseline analysis.[^raw]
- `contour_baseline_cosmo.pdf` — Baseline cosmological parameter posterior contours in flat $\Lambda$CDM.[^raw]
- `contour_baseline_nuisance.pdf` — Posterior distributions for the baseline nuisance parameters.[^raw]
- `contour_baseline_nuisance_ldm.pdf` — Baseline nuisance parameter contours (lens/dark-matter or halo-model subset).[^raw]
- `contour_baseline_nuisance_lldpz.pdf` — Baseline nuisance parameter contours including lens and photo-$z$ bias parameters.[^raw]
- `contour_external_HSC.pdf` — Comparison of this work's cosmological contours with HSC-Y1 cosmic shear results.[^raw]
- `contour_external_surveys.pdf` — Comparison of cosmological constraints against *Planck*, DES, and KiDS.[^raw]

[^raw]: Miyatake, Hironao et al. (2022). "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS." 2022PhRvD.106h3520M.
