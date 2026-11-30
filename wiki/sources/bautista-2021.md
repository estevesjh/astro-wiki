---
type: Source
title: "The completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: measurement of the BAO and growth rate of structure of the luminous red galaxy sample from the anisotropic correlation function between redshifts 0.6 and 1"
description: "Configuration-space anisotropic BAO and full-shape RSD analysis of the completed SDSS-IV eBOSS DR16 luminous red galaxy sample at z_eff = 0.698, yielding joint distance and growth-rate constraints consistent with flat LambdaCDM."
tags: ["cosmology", "baryon-acoustic-oscillations", "redshift-space-distortions"]
aliases: ["2021MNRAS.500..736B", "2007.08993"]
bibcode: "2021MNRAS.500..736B"
arxiv: "2007.08993"
doi: "10.1093/mnras/staa2800"
year: 2021
first_author: "Bautista, Julian E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.500..736B"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.500..736B"
    title: "The completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: measurement of the BAO and growth rate of structure of the luminous red galaxy sample from the anisotropic correlation function between redshifts 0.6 and 1"
    author: "human:bautista"
    last_modified: "2021-01-01T00:00:00Z"
---

# Bautista (2021): The completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: measurement of the BAO and growth rate of structure of the luminous red galaxy sample from the anisotropic correlation function between redshifts 0.6 and 1

## Summary
This paper presents the cosmological clustering analysis in configuration space of the completed SDSS-IV eBOSS Data Release 16 (DR16) luminous red galaxy (LRG) sample over $0.6 < z < 1$ at an effective redshift of $z_{\rm eff} = 0.698$.[^raw] The dataset combines 174,816 eBOSS LRGs with 202,642 high-redshift ($z > 0.6$) BOSS CMASS galaxies, yielding 402,052 weighted galaxies across 9,463~deg$^2$ (including 4,242~deg$^2$ observed by eBOSS) and an effective comoving volume of $2.72\,\mathrm{Gpc}^3$.[^raw]

The authors measure the monopole, quadrupole, and hexadecapole moments ($\xi_\ell$) of the two-point correlation function to extract both geometrical and dynamical cosmological constraints.[^raw] Post-reconstruction multipoles are used for the BAO-only distance measurement, while pre-reconstruction multipoles are modeled with two full-shape RSD approaches (CLPT and TNS) to constrain the linear growth rate of structure.[^raw] Systematic uncertainties—including modeling inaccuracies, fiducial cosmology choices, redshift failures, fiber collisions, completeness, and the radial integral constraint—are quantified using 1,000 `EZmock` realizations, 84 `Nseries` N-body mocks, and 27 `OuterRim` realizations.[^raw]

Combining the configuration-space BAO and RSD measurements with the parallel Fourier-space power spectrum ($P_\ell$) analysis of Gil-Marín et al. (2020) yields consensus constraints of $D_M/r_d = 17.65 \pm 0.30$, $D_H/r_d = 19.77 \pm 0.47$, and $f\sigma_8 = 0.473 \pm 0.044$ at $z_{\rm eff} = 0.698$.[^raw] These results supersede the highest-redshift bin of BOSS DR12 ($0.5 < z < 0.75$), remain independent of the two lower-redshift BOSS bins, and are in good agreement with General Relativity in a flat $\Lambda$CDM model with Planck 2018 parameters.[^raw]

## Key Claims & Measurements
- **Combined DR16 sample:** Combines 174,816 eBOSS LRGs and 202,642 BOSS CMASS galaxies ($z > 0.6$) into 402,052 weighted LRGs over $0.6 < z < 1.0$ ($z_{\rm eff} = 0.698$) and $V_{\rm eff} = 2.72\,\mathrm{Gpc}^3$ ($1.43\,\mathrm{Gpc}^3$ from CMASS and $1.28\,\mathrm{Gpc}^3$ from eBOSS).[^raw]
- **Configuration-space BAO-only ($\xi_\ell$):** $D_M/r_d = 17.86 \pm 0.33$ and $D_H/r_d = 19.34 \pm 0.54$.[^raw]
- **Configuration-space full-shape RSD ($\xi_\ell$):** $D_M/r_d = 17.42 \pm 0.40$, $D_H/r_d = 20.46 \pm 0.70$, and $f\sigma_8 = 0.460 \pm 0.050$ (combining CLPT: $D_M/r_d = 17.39 \pm 0.43$, $D_H/r_d = 20.46 \pm 0.68$, $f\sigma_8 = 0.471 \pm 0.052$; and TNS: $D_M/r_d = 17.45 \pm 0.38$, $D_H/r_d = 20.45 \pm 0.72$, $f\sigma_8 = 0.451 \pm 0.047$).[^raw]
- **Configuration-space joint BAO+RSD ($\xi_\ell$):** $D_M/r_d = 17.65 \pm 0.31$, $D_H/r_d = 19.81 \pm 0.47$, and $f\sigma_8 = 0.483 \pm 0.047$.[^raw]
- **Final consensus BAO+RSD ($\xi_\ell + P_\ell$, combining with Gil-Marín et al. 2020):** $D_M/r_d = 17.65 \pm 0.30$, $D_H/r_d = 19.77 \pm 0.47$, and $f\sigma_8 = 0.473 \pm 0.044$ (including systematic errors).[^raw]
- **Spherically averaged distance:** Converting the DR16 consensus result gives $D_V(z=0.698)/r_d = 16.26 \pm 0.20$, reducing the uncertainty by a factor of two relative to DR14 ($16.08^{+0.41}_{-0.40}$ at $z_{\rm eff} = 0.72$) and reducing the $f\sigma_8$ error by a factor of three relative to DR14 ($0.454 \pm 0.134$).[^raw]
- **Systematic error budget:** Total systematic uncertainties inflate the parameter errors by 6 per cent for $\alpha_\perp$, 13 per cent for $\alpha_\parallel$, and 20 per cent for $f\sigma_8$.[^raw]
- **Spectroscopic pipeline performance:** Using `idlspec2d` `v5_13_0` and `redrock`, 96.5 per cent of LRG spectra yield a confident redshift estimate with less than 1 per cent catastrophic redshift errors.[^raw]

## Key Equations & Formalism
- **Total galaxy clustering weight:**
  $$w = w_{\rm noz} w_{\rm cp} w_{\rm syst} w_{\rm FKP}$$
  where $w_{\rm noz}$ corrects for redshift failures, $w_{\rm cp}$ corrects for fiber collisions, $w_{\rm syst}$ corrects for photometric target-density systematics via multi-linear regression against stellar density, seeing, and galactic extinction, and $w_{\rm FKP}$ is the optimal Feldman-Kaiser-Peacock weight.[^raw]
- **Close-pair fiber collision weight:**
  $$w_{\rm cp} = \frac{N_{\rm targ}}{N_{\rm spec}}$$
  where $N_{\rm targ}$ is the number of targets in a collision group (galaxies closer than $62^{\prime\prime}$) and $N_{\rm spec}$ is the number of objects in that group with an observed spectrum.[^raw]
- **Fiducial growth rate for density-field reconstruction:**
  $$f = \Omega_m^{6/11}(z=0.7) = 0.815$$
  used alongside fixed galaxy bias $b = 2.3$ and a $15\,h^{-1}\,\mathrm{Mpc}$ smoothing scale during BAO reconstruction.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm eff}$ | Effective redshift of the combined DR16 LRG sample | dimensionless ($0.698$) |
| $D_M(z)/r_d$ | Comoving angular diameter distance relative to the BAO sound horizon scale | dimensionless |
| $D_H(z)/r_d$ | Hubble distance relative to the BAO sound horizon scale | dimensionless |
| $D_V(z)/r_d$ | Spherically averaged distance relative to the BAO sound horizon scale | dimensionless |
| $f\sigma_8(z)$ | Product of linear growth rate $f$ and linear matter fluctuation amplitude $\sigma_8$ | dimensionless |
| $\xi_\ell$ | Configuration-space two-point correlation function multipoles | dimensionless |
| $P_\ell$ | Fourier-space power spectrum multipoles | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $\alpha_\perp, \alpha_\parallel$ | Transverse and line-of-sight BAO/AP dilation parameters | dimensionless |
| $w_{\rm noz}$ | Inverse-probability redshift-failure weight | dimensionless |
| $w_{\rm cp}$ | Close-pair fiber-collision up-weighting factor | dimensionless |
| $w_{\rm syst}$ | Photometric systematic regression weight | dimensionless |
| $w_{\rm FKP}$ | Feldman-Kaiser-Peacock optimal variance weight | dimensionless |
| $b$ | Linear galaxy bias assumed during reconstruction | dimensionless ($2.3$) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-IV 2.5-meter telescope at Apache Point Observatory, DR13 optical photometry for target selection, and `idlspec2d` `v5_13_0` spectroscopic reduction pipeline.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Completed eBOSS DR16 LRG spectroscopic sample ($0.6 < z < 1.0$) combined with $z > 0.6$ BOSS DR12 CMASS galaxies.[^raw]
- [WISE](../entities/wise.md) — Infrared photometry combined with SDSS DR13 optical photometry for eBOSS LRG target selection.[^raw]
- **EZmock, Nseries, OuterRim, and MD-Patchy mocks** — 1,000 `EZmock` realizations for covariance matrices, observational systematics, and method correlations; 84 `Nseries` N-body mocks (with 2,048 `MD-Patchy` mocks for covariance) and 27 `OuterRim` realizations for RSD model validation.[^raw]
- **redrock & eboss_clustering** — `redrock` PCA/stellar-template redshift fitter and public `eboss_clustering` reconstruction code.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Parent survey (SDSS-II, SDSS-III, SDSS-IV) and spectroscopic instrumentation.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — BOSS CMASS and eBOSS DR14/DR16 LRG, ELG, quasar, and Ly$\alpha$ clustering programs.[^raw]
- [WISE](../entities/wise.md) — Infrared imaging used in eBOSS LRG target selection.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Planck 2018 flat $\Lambda$CDM reference cosmology for comparing consensus BAO+RSD contours.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Next-generation spectroscopic survey requiring sub-percent systematic control.[^raw]
- [Euclid Mission](../entities/euclid.md) — Next-generation spectroscopic survey requiring sub-percent systematic control.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Historical BAO detection reference.[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Post-reconstruction standard-ruler distance measurements ($D_M/r_d$, $D_H/r_d$) from correlation function multipoles.[^raw]
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — Pre-reconstruction full-shape modeling (CLPT and TNS) to measure $f\sigma_8(z)$ and test General Relativity.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Mock-based covariance matrices from 1,000 `EZmock` and 2,048 `MD-Patchy` realizations, plus cross-method correlation estimation for BAO+RSD and $\xi_\ell+P_\ell$ consensus.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Single-HOD galaxy population in the `Nseries` N-body mocks used to test RSD modeling into the non-linear regime.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Late-time cosmic acceleration and gravity tests via combined expansion and growth-rate histories.[^raw]

## Limitations & Caveats
- The close-pair fiber-collision weight $w_{\rm cp} = N_{\rm targ}/N_{\rm spec}$ (affecting ~4 per cent of LRG targets within $62^{\prime\prime}$) is an approximation valid only on scales larger than $62^{\prime\prime}$, though Appendix A shows results are insensitive to more exact pairwise-inverse-probability weighting.[^raw]
- The redshift-failure weight $w_{\rm noz}$ (accounting for the 3.5 per cent of targets without reliable redshifts) assumes unobserved galaxies are statistically equivalent to observed ones at fixed CCD trace position and spectrograph signal-to-noise.[^raw]
- Survey masks remove 17 per cent of the initial footprint (11 per cent from quasar fiber-assignment priority collisions), and the `Nseries` N-body mocks used for RSD model testing represent BOSS CMASS at $z = 0.55$ rather than the exact eBOSS LRG selection at $z_{\rm eff} = 0.698$.[^raw]
- Systematic uncertainties still contribute noticeably to the final error budget, inflating uncertainties by 6, 13, and 20 per cent on $\alpha_\perp$, $\alpha_\parallel$, and $f\sigma_8$, respectively, highlighting challenges for percent-level next-generation surveys like DESI and Euclid.[^raw]

## Key Figures
- `DR16_LRG_BAO_bestfit_xi0.pdf` — Best-fit BAO model compared to the measured post-reconstruction correlation function monopole $\xi_0$.[^raw]
- `DR16_LRG_BAO_bestfit_xi2.pdf` — Best-fit BAO model compared to the measured post-reconstruction correlation function quadrupole $\xi_2$.[^raw]
- `DR16_LRG_RSD_v7_2_bestfits_mono.pdf` — Best-fit full-shape RSD model compared to the pre-reconstruction correlation function monopole.[^raw]
- `DR16_LRG_RSD_v7_2_bestfits_quad_scaler1.pdf` — Best-fit full-shape RSD model compared to the pre-reconstruction correlation function quadrupole.[^raw]
- `DR16_LRG_RSD_v7_2_bestfits_hexa_scaler1.pdf` — Best-fit full-shape RSD model compared to the pre-reconstruction correlation function hexadecapole.[^raw]
- `DR16_LRG_consensus_bao_planck.pdf` — BAO-only constraints compared with Planck 2018 flat $\Lambda$CDM predictions.[^raw]
- `DR16_LRG_consensus_rsd_planck.pdf` — Full-shape RSD constraints compared with Planck 2018 flat $\Lambda$CDM predictions.[^raw]
- `DR16_LRG_consensus_bao_rsd_planck.pdf` — Final consensus BAO+RSD contours for $D_M/r_d$, $D_H/r_d$, and $f\sigma_8$ at $z_{\rm eff} = 0.698$ compared with Planck 2018 flat $\Lambda$CDM.[^raw]
- `DR16_LRG_consensus_bao_rsd_alternative_planck.pdf` — Alternative combination ordering for the final consensus BAO+RSD contours, showing virtually identical results.[^raw]
- `EZmockv7_pre_postrecon_alpha_para_value_v72.pdf` — Pre- vs. post-reconstruction $\alpha_\parallel$ values across `EZmock` realizations.[^raw]
- `EZmockv7_pre_postrecon_alpha_para_error_v72.pdf` — Pre- vs. post-reconstruction $\alpha_\parallel$ uncertainties across `EZmock` realizations.[^raw]
- `EZmockv7_pre_postrecon_alpha_perp_value_v72.pdf` — Pre- vs. post-reconstruction $\alpha_\perp$ values across `EZmock` realizations.[^raw]
- `EZmockv7_pre_postrecon_alpha_perp_error_v72.pdf` — Pre- vs. post-reconstruction $\alpha_\perp$ uncertainties across `EZmock` realizations.[^raw]
- `Ezmock_BAOvsRSD.pdf` — Comparison and correlation of BAO-only and full-shape RSD parameter fits on `EZmock` catalogs.[^raw]
- `Distrib_Unitary_means_all_new.pdf` — Distribution of mock mean parameter residuals used in systematic validation.[^raw]

[^raw]: Bautista, Julian E. (2021). "The completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: measurement of the BAO and growth rate of structure of the luminous red galaxy sample from the anisotropic correlation function between redshifts 0.6 and 1." 2021MNRAS.500..736B.
