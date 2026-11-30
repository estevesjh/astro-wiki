---
type: Source
title: "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests"
description: "Final SDSS-IV eBOSS DR16 measurement of baryon acoustic oscillations at z ≈ 2.4 using the Lyα forest auto-correlation and Lyα-quasar cross-correlation."
tags: ["cosmology", "bao", "lyman-alpha-forest", "author-selection"]
author_selection: true
aliases: ["2020ApJ...901..153D", "2007.08995"]
bibcode: "2020ApJ...901..153D"
arxiv: "2007.08995"
doi: "10.3847/1538-4357/abb085"
year: 2020
first_author: "du Mas des Bourboux, Hélion"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJ...901..153D"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJ...901..153D"
    title: "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests"
    author: "human:du-mas-des-bourboux"
    last_modified: "2020-01-01T00:00:00Z"
---

# du Mas des Bourboux (2020): The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests

## Summary
This paper presents the final baryon acoustic oscillation (BAO) measurement at high redshift ($z \approx 2.4$) from the completed extended Baryon Oscillation Spectroscopic Survey (eBOSS) using the sixteenth data release (DR16) of the Sloan Digital Sky Survey (SDSS-IV), which combines ten years of BOSS (Fall 2009–Spring 2014) and eBOSS (July 2014–March 2019) observations.[^raw] The analysis uses transmitted flux fluctuations $\delta_q(\lambda)$ of neutral hydrogen Lyman-$\alpha$ ($\mathrm{Ly}\alpha$) absorption in the spectra of background quasars ($z_q > 2.10$) alongside discrete tracer quasars ($z_q > 1.77$) to measure four 3D correlation functions: the $\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)\times\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)$ and $\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)\times\mathrm{Ly}\alpha(\mathrm{Ly}\beta)$ auto-correlations, and the $\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)\times\mathrm{QSO}$ and $\mathrm{Ly}\alpha(\mathrm{Ly}\beta)\times\mathrm{QSO}$ cross-correlations.[^raw]

Compared to the earlier DR12 and DR14 analyses, DR16 adds substantial statistical power and several methodological improvements.[^raw] The quasar sample grows by $52\%$ in tracers ($z_q > 1.77$) and $23\%$ in background forests ($z_q > 2.10$) relative to DR12, while deeper co-added observations reduce the variance of both the auto- and cross-correlation functions by a factor of $0.5$ relative to DR12.[^raw] Key methodological upgrades include a new quasar redshift estimator that excludes wavelengths near and blueward of the $\mathrm{Ly}\alpha$ emission line, an expansion of the $\mathrm{Ly}\beta$ spectral region from $[97.4, 102]\,\mathrm{nm}$ to $[92, 102]\,\mathrm{nm}$, explicit modeling of spurious correlations from sky-subtraction residuals, and validation on two new sets of 3D Gaussian random field mock catalogs that include the $\mathrm{Ly}\beta$ region.[^raw]

Combining the auto- and cross-correlation measurements constrains the Hubble distance ratio $D_H(z_{\mathrm{eff}})/r_d = 8.99 \pm 0.19$ and the comoving angular-diameter distance ratio $D_M(z_{\mathrm{eff}})/r_d = 37.5 \pm 1.1$ (statistical uncertainties).[^raw] These high-redshift BAO constraints are within $1.5\sigma$ of the flat-$\Lambda\mathrm{CDM}$ prediction of Planck (2016), providing an independent low-redshift consistency check on the CMB-calibrated cosmological model.[^raw]

## Key Claims & Measurements
- **Combined BAO distance constraints (statistical):** $D_H(z_{\mathrm{eff}})/r_d = 8.99 \pm 0.19$ and $D_M(z_{\mathrm{eff}})/r_d = 37.5 \pm 1.1$, within $1.5\sigma$ of the flat-$\Lambda\mathrm{CDM}$ prediction from Planck (2016).[^raw]
- **Sample size and growth:** DR16 provides $\sim 210{,}000$ spectra for the $\mathrm{Ly}\alpha$ spectral region and $70{,}000$ for the $\mathrm{Ly}\beta$ spectral region.[^raw] Relative to DR14, DR16 adds $67{,}606$ ($25\%$) more tracer quasars ($z_q > 1.77$) and $24{,}944$ ($12\%$) more background quasars ($z_q > 2.10$); relative to DR12, it adds $117{,}940$ ($52\%$) more tracers and $44{,}257$ ($23\%$) more background quasars.[^raw]
- **Variance reduction:** The larger sample and co-addition of deeper spectra reduce the variance of both the auto- and cross-correlation functions by a factor of $0.5$ relative to DR12.[^raw]
- **Extended $\mathrm{Ly}\beta$ spectral region:** Extending the $\mathrm{Ly}\beta$ region from $[97.4, 102]\,\mathrm{nm}$ to $[92, 102]\,\mathrm{nm}$ (blueward of $\lambda_{\mathrm{Ly}\gamma} = 97.2537\,\mathrm{nm}$ while staying redward of the Lyman limit at $91.18\,\mathrm{nm}$) increases the number of $\mathrm{Ly}\alpha$ absorption pixels in the $\mathrm{Ly}\beta$ region by a factor of $\sim 2$ ($\sim 1.5$ in weighted number).[^raw]
- **Consistency with DR12:** Re-analyzing the DR12 dataset with the updated DR16 `picca` pipeline yields BAO parameters in good agreement with the original DR12 results, and fastMC tests indicate that roughly $30\%$ of statistical realizations produce shifts larger than the observed DR12-to-DR16 parameter difference.[^raw]

## Key Equations & Formalism
- **BAO distance observables:**
  $$D_M(z) = (1+z)D_A(z), \qquad D_H(z) = \frac{c}{H(z)}$$
  where $D_M(z)$ is the comoving angular-diameter distance, $D_A(z)$ is the angular-diameter distance, $D_H(z)$ is the Hubble distance, $H(z)$ is the Hubble parameter, and $c$ is the speed of light, each measured relative to the sound horizon $r_d$ ($147.3 \pm 0.5\,\mathrm{Mpc}$ in Planck 2016).[^raw]
- **DR12-to-DR16 fastMC consistency covariance and mock correlation combination:**
  $$C_{16-12} = \left(C_{16}^{-1} - C_{12}^{-1}\right)^{-1}, \qquad \xi_{16} = C_{16}\left(C_{12}^{-1}\xi_{12} + C_{16-12}^{-1}\,\xi_{16-12}\right)$$
  where $C_{12}$ and $C_{16}$ are the observed DR12 and DR16 covariance matrices, $C_{16-12}$ is the covariance of the new eBOSS-only data, and $\xi_{12}$, $\xi_{16-12}$, and $\xi_{16}$ are the corresponding mock correlation functions.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_q$ | Quasar redshift | dimensionless |
| $r_d$ | Sound horizon at the drag epoch | $\mathrm{Mpc}$ (comoving; $147.3 \pm 0.5\,\mathrm{Mpc}$ in Planck 2016) |
| $D_M(z)$ | Comoving angular-diameter distance, $(1+z)D_A(z)$ | $\mathrm{Mpc}$ |
| $D_H(z)$ | Hubble distance, $c/H(z)$ | $\mathrm{Mpc}$ |
| $D_A(z)$ | Angular-diameter distance | $\mathrm{Mpc}$ |
| $\delta_q(\lambda)$ | Fluctuation in the transmitted flux fraction along quasar $q$ | dimensionless |
| $r_\parallel$ | Radial (line-of-sight) comoving pair separation | $h^{-1}\,\mathrm{Mpc}$ |
| $r_\perp$ | Transverse comoving pair separation | $h^{-1}\,\mathrm{Mpc}$ |
| $\lambda_{\mathrm{Ly}\alpha}$ | Rest-frame wavelength of the $\mathrm{Ly}\alpha$ transition | $121.567\,\mathrm{nm}$ |
| $\lambda_{\mathrm{Ly}\gamma}$ | Rest-frame wavelength of the $\mathrm{Ly}\gamma$ transition | $97.2537\,\mathrm{nm}$ |
| $\xi_{12}, \xi_{16}$ | Measured 3D correlation functions in DR12 and DR16 | dimensionless |
| $C_{12}, C_{16}$ | Covariance matrices of the DR12 and DR16 correlation functions | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of all DR16 spectroscopic quasar and $\mathrm{Ly}\alpha$ forest data from the 2.5 m Sloan Foundation telescope at Apache Point Observatory (including BOSS, eBOSS, SEQUELS, and a small fraction of SDSS-I/II DR7 tracer quasars).[^raw]
- **eBOSS** (`entities/eboss`, candidate) — SDSS-IV survey providing the new DR16 quasar spectra (July 2014–March 2019).[^raw]
- [BOSS](../entities/boss.md) — SDSS-III predecessor survey providing the five-year Fall 2009–Spring 2014 sample included in DR16.[^raw]
- **picca** (`entities/picca`, candidate) — Publicly released Python analysis package ("Package for Igm Cosmological-Correlations Analyses") used to estimate $\delta_q(\lambda)$, compute correlations and covariances, and fit BAO models.[^raw]
- **Saclay Mocks** (`entities/saclay-mocks`, candidate) — Synthetic 3D Gaussian random field mock catalogs including the $\mathrm{Ly}\beta$ spectral region used to validate the analysis pipeline and error estimates.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference flat-$\Lambda\mathrm{CDM}$ cosmology and sound horizon $r_d = 147.3 \pm 0.5\,\mathrm{Mpc}$ for comparison.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Telescope and survey program hosting BOSS and eBOSS DR16.
- [Planck Collaboration / CMB](../entities/planck.md) — Reference CMB cosmology and $r_d$ calibration.
- **eBOSS** (`entities/eboss`, candidate) — Completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey.
- [BOSS](../entities/boss.md) — SDSS-III Baryon Oscillation Spectroscopic Survey.
- **picca** (`entities/picca`, candidate) — Analysis software suite for $\mathrm{Ly}\alpha$ forest correlations.
- **Saclay Mocks** (`entities/saclay-mocks`, candidate) — 3D Gaussian random field mock simulations.
- [DESI](../entities/desi.md) — Next-generation spectroscopic survey continuing $\mathrm{Ly}\alpha$ BAO measurements.
- **WEAVE** (`entities/weave`, candidate) — Spectroscopic survey continuing $\mathrm{Ly}\alpha$ forest BAO studies.

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard ruler at $r_d$ measured in the 3D $\mathrm{Ly}\alpha$ auto-correlation and $\mathrm{Ly}\alpha$-quasar cross-correlation.
- **Lyman-alpha Forest** (`concepts/lyman-alpha-forest`, candidate) — Neutral hydrogen absorption fluctuations $\delta_q(\lambda)$ tracing the high-redshift intergalactic medium matter density.
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — Anisotropic clustering along $(r_\parallel, r_\perp)$ modeled alongside BAO.
- **Distortion Matrix** (`concepts/distortion-matrix`, candidate) — Linear operator accounting for admixtures of true $\delta_q(\lambda)$ induced by per-forest continuum fitting.
- **Damped Lyman-alpha Systems (DLA)** (`concepts/damped-lyman-alpha-systems`, candidate) — High-column-density absorption systems masked and modeled in the correlation functions.

## Limitations & Caveats
- **Quasar redshift estimator migration:** Switching from visual-inspection redshifts ($Z_{\mathrm{VI}}$) to the automated estimator (which avoids wavelengths near and blueward of $\mathrm{Ly}\alpha$ emission) introduces random migration of quasar-pixel pairs in $r_\parallel$ space, producing a non-negligible statistical impact on the DR12-to-DR16 evolution of cross-correlation BAO parameters.[^raw]
- **Unmodeled broadband correlations:** Including ad hoc polynomial broadband terms in $(r_\perp, r_\parallel)$ improves the overall fit quality away from the BAO peak without shifting the BAO parameters, indicating residual unmodeled physical or instrumental correlations that currently prevent reliable full-shape growth-rate measurements.[^raw]
- **Excluded $\mathrm{Ly}\beta$ transitions:** $\mathrm{Ly}\beta$ absorption itself is not used because its oscillator strength is $\approx 20\%$ that of $\mathrm{Ly}\alpha$, and $\mathrm{Ly}\alpha(\mathrm{Ly}\beta)\times\mathrm{Ly}\alpha(\mathrm{Ly}\beta)$ is excluded due to superposition with $\mathrm{Ly}\beta(\mathrm{Ly}\beta)\times\mathrm{Ly}\beta(\mathrm{Ly}\beta)$.[^raw]
- **Mock realism:** Future higher-precision surveys such as DESI and WEAVE will require improved mock modeling of quasar spectral diversity and metal absorption.[^raw]

## Key Figures
- `BAO_contours.pdf` — BAO parameter confidence contours in $(D_H/r_d, D_M/r_d)$ from the auto-correlation, cross-correlation, and combined fits.[^raw]
- `auto_4_wedges.pdf` — $\mathrm{Ly}\alpha$ auto-correlation function $\xi(r)$ in four angular wedges.[^raw]
- `auto_4_wedges_zBins.pdf` — $\mathrm{Ly}\alpha$ auto-correlation in four wedges split across redshift bins.[^raw]
- `auto_1_wedge_compare_new_cosmo.pdf` — Comparison of the $\mathrm{Ly}\alpha$ auto-correlation wedge with updated cosmological models.[^raw]
- `auto_2D_cut.pdf` — 2D cut of the $\mathrm{Ly}\alpha$ auto-correlation function in $(r_\perp, r_\parallel)$.[^raw]
- `auto_correlationMatrix_log.pdf` — Logarithmic representation of the $\mathrm{Ly}\alpha$ auto-correlation covariance/correlation matrix.[^raw]
- `autoLyaLyainLyb_4_wedges.pdf` — $\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)\times\mathrm{Ly}\alpha(\mathrm{Ly}\beta)$ auto-correlation function in four wedges.[^raw]
- `cf_4wedges_4models.pdf` — Comparison of four correlation-function models across four wedges.[^raw]
- `comparison_data_mocks_auto.pdf` — Comparison between DR16 data and mock catalogs for the $\mathrm{Ly}\alpha$ auto-correlation.[^raw]
- `comparison_data_mocks_autoLyb.pdf` — Comparison between DR16 data and mocks for the $\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)\times\mathrm{Ly}\alpha(\mathrm{Ly}\beta)$ correlation.[^raw]
- `comparison_data_mocks_cross.pdf` — Comparison between DR16 data and mocks for the $\mathrm{Ly}\alpha(\mathrm{Ly}\alpha)\times\mathrm{QSO}$ cross-correlation.[^raw]
- `comparison_data_mocks_crossLyb.pdf` — Comparison between DR16 data and mocks for the $\mathrm{Ly}\alpha(\mathrm{Ly}\beta)\times\mathrm{QSO}$ cross-correlation.[^raw]
- `corr_auto_vs_drp.png` — Auto-correlation function as a function of radial separation $r_\parallel$.[^raw]
- `corr_cross_vs_drp.png` — Cross-correlation function as a function of radial separation $r_\parallel$.[^raw]
- `corr_drt0.png` — Correlation function at small transverse separation ($r_\perp \approx 0$).[^raw]

[^raw]: du Mas des Bourboux, Hélion (2020). "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests." 2020ApJ...901..153D.
