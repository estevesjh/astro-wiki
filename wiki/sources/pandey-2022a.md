---
type: Source
title: "Cross-correlation of Dark Energy Survey Year 3 lensing data with ACT and P l a n c k thermal Sunyaev-Zel'dovich effect observations. II. Modeling and constraints on halo pressure profiles"
description: "Constraints on halo electron pressure profiles, AGN feedback suppression in low-mass halos, hydrostatic mass bias, and intrinsic alignment impacts from the DES Y3 shear cross-correlation with ACT and Planck thermal Sunyaev-Zel'dovich maps."
tags: ["cosmology", "thermal-sz", "weak-lensing"]
aliases: ["2022PhRvD.105l3526P", "2108.01601"]
bibcode: "2022PhRvD.105l3526P"
arxiv: "2108.01601"
doi: "10.48550/arXiv.2108.01601"
year: 2022
first_author: "Pandey, S."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.105l3526P"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.105l3526P"
    title: "Cross-correlation of Dark Energy Survey Year 3 lensing data with ACT and P l a n c k thermal Sunyaev-Zel'dovich effect observations. II. Modeling and constraints on halo pressure profiles"
    author: "human:pandey"
    last_modified: "2022-01-01T00:00:00Z"
---

# Pandey (2022): Cross-correlation of Dark Energy Survey Year 3 lensing data with ACT and P l a n c k thermal Sunyaev-Zel'dovich effect observations. II. Modeling and constraints on halo pressure profiles

## Summary

This paper is the second in a two-part series analyzing the tomographic cross-correlation between galaxy gravitational lensing shear from the first three years of the Dark Energy Survey (DES Y3) and thermal Sunyaev-Zel'dovich (tSZ) Compton-$y$ maps from the Atacama Cosmology Telescope (ACT) and *Planck*.[^raw] While the companion paper (Gatti et al. 2021) presents the measurements, validation tests, and comparisons against fixed hydrodynamical simulation predictions, this work fits parameterized halo-model pressure profiles to the same shear-$y$ measurements—which achieve a total signal-to-noise ratio of approximately $21$—to constrain the thermal state of ionized baryons across halo mass and redshift.[^raw]

Using a halo model built upon the Battaglia et al. (2012) pressure profile with added freedom in the mass dependence for low-mass halos ($M < 10^{14}\,M_\odot$), the analysis finds evidence for suppressed gas pressure in low-mass halos consistent with active galactic nuclei (AGN) feedback predictions.[^raw] The authors also infer the hydrostatic mass bias $B \equiv M_{500c}/M_{\rm SZ}$ under both *Planck*-preferred and DES-Y1-preferred fixed cosmologies, explore its redshift evolution, and introduce a model for the impact of galaxy intrinsic alignments (IA) on the shear-$y$ correlation.[^raw]

## Key Claims & Measurements

- The DES Y3 shear $\times$ ACT/*Planck* Compton-$y$ cross-correlation reaches a total signal-to-noise ratio of approximately $21$, the highest-significance shear-$y$ measurement to date.[^raw]
- The measurements are most sensitive to gas pressure in halos spanning ${\rm few}\times 10^{13}\,M_{\odot} \lesssim M \lesssim 2\times 10^{15}\,M_{\odot}$ at redshifts $z \lesssim 0.8$, bridging the halo-mass sensitivity gap between galaxy-$y$ correlations and Compton-$y$ auto-correlations.[^raw]
- Model fits prefer lower-amplitude pressure profiles in low-mass halos ($M < 10^{14}\,M_{\odot}$) relative to predictions ignoring AGN feedback, consistent with hydrodynamical simulations that include AGN feedback, and weakly prefer stronger redshift evolution than the Battaglia et al. (2012) model.[^raw]
- Adopting *Planck*-preferred cosmological parameters, the inferred constant hydrostatic mass bias is $B = 1.8 \pm 0.1$.[^raw]
- The measurements are consistent with a non-zero redshift evolution of the hydrostatic mass bias ($B(z) = B(1+z)^{\rho_B}$) with the sign and magnitude needed to reconcile cluster count measurements with the *Planck*-preferred cosmology, though allowing redshift evolution substantially increases the uncertainty on $B$.[^raw]
- Intrinsic alignments (IA) of galaxy shapes have a small but non-negligible impact on shear-$y$ cross-correlations at current noise levels.[^raw]
- Results are broadly consistent with galaxy-$y$ correlation constraints from Hill et al. (2018) and Pandey et al. (2019), as well as Compton-$y$ auto-spectrum constraints from SPT and ACT.[^raw]

## Key Equations & Formalism

- **Hydrostatic mass bias definition:**
  $$B \equiv \frac{M_{500c}}{M_{\rm SZ}}$$
  where $M_{500c}$ is the true halo mass within an overdensity of $500$ times the critical density and $M_{\rm SZ}$ is the SZ-inferred mass.[^raw]

- **Redshift-evolving hydrostatic mass bias ($P^{\rm A10z}_e$ model):**
  $$B(z) = B(1 + z)^{\rho_B}$$
  where $B$ is the $z=0$ normalization and $\rho_B$ parameterizes the power-law redshift evolution, contrasted with the constant-bias $P^{\rm A10c}_e$ model.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Compton-$y$ thermal Sunyaev-Zel'dovich parameter | dimensionless |
| $B$ | Hydrostatic mass bias ($M_{500c}/M_{\rm SZ}$) | dimensionless |
| $M_{500c}$ | Halo mass enclosing $500\times$ the critical density | $M_\odot$ |
| $M_{\rm SZ}$ | SZ-inferred halo mass | $M_\odot$ |
| $\rho_B$ | Power-law redshift-evolution exponent of $B(z)$ | dimensionless |
| $M$ | Halo mass | $M_\odot$ |
| $z$ | Redshift | dimensionless |
| $\sigma_8$ | Amplitude of linear matter fluctuations at $8\,h^{-1}\,{\rm Mpc}$ | dimensionless |
| $P^{\rm A10c}_e$ | Electron pressure profile model with constant mass bias | $\mathrm{eV\,cm^{-3}}$ / model label |
| $P^{\rm A10z}_e$ | Electron pressure profile model with redshift-evolving mass bias | $\mathrm{eV\,cm^{-3}}$ / model label |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — galaxy weak-lensing shear catalog used for the tomographic shear-$y$ cross-correlation measurements.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — high-resolution Compton-$y$ map data combined with *Planck* for the tSZ measurements.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — full-sky Compton-$y$ map data combined with ACT, and source of the *Planck*-preferred fixed cosmological parameters.[^raw]
- [DES Year 1](../entities/des-y1.md) — source of the lower-$\sigma_8$ DES-Y1-preferred fixed cosmological parameters used to test cosmology sensitivity.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — collaboration and imaging survey providing the shear data.[^raw]
- [DES Year 3](../entities/des-y3.md) — primary lensing dataset analyzed.[^raw]
- [DES Year 1](../entities/des-y1.md) — cosmological parameter baseline for sensitivity tests.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — tSZ Compton-$y$ dataset and auto-spectrum comparison.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — tSZ Compton-$y$ dataset and cosmological baseline.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — cited for Compton-$y$ auto-spectrum comparison and ongoing high-resolution tSZ mapping.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — future CMB experiment expected to reduce small-scale Compton-$y$ noise.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — future CMB experiment expected to improve constraints on low-mass, high-$z$ halos and feedback.[^raw]
- [Euclid Mission](../entities/euclid.md) — upcoming survey expected to improve shear-$y$ measurements.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — upcoming spectroscopic survey mentioned in future outlook.[^raw]
- [Nancy G. Roman Space Telescope](../entities/roman.md) — upcoming space telescope mentioned for future shear-$y$ gains.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming deep shear survey expected to advance feedback constraints.[^raw]

## Concepts Covered

- [Halo Model](../concepts/halo-model.md) — 1-halo + 2-halo framework used to model the shear-$y$ cross-correlation and halo pressure profiles.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback suppression of gas pressure in low-mass halos ($M < 10^{14}\,M_\odot$).[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — inferred $B \equiv M_{500c}/M_{\rm SZ}$ and its redshift evolution $B(z)$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — modeled for the first time in shear-$y$ cross-correlations and shown to be non-negligible.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing shear field cross-correlated with Compton-$y$ and impacted by baryonic feedback.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — implications of mass bias $B(z)$ for reconciling cluster counts with *Planck*.[^raw]
- [S_8 / sigma_8 Tension](../concepts/s8-tension.md) — comparison of inferred $B$ under *Planck* versus lower-$\sigma_8$ DES-Y1 cosmologies.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint lensing and tSZ probe of halo gas thermodynamics and mass calibration.[^raw]

## Limitations & Caveats

- Fits are performed at fixed cosmological parameters (*Planck* or DES-Y1 best-fit values), and quantitative pressure-profile and mass-bias constraints remain somewhat sensitive to the assumed cosmology.[^raw]
- Allowing redshift evolution in the hydrostatic mass bias ($B(z) = B(1+z)^{\rho_B}$) substantially increases the statistical uncertainty on $B$, requiring lower-noise $y$ maps and deeper shear catalogs for tighter constraints.[^raw]
- Cosmic infrared background (CIB) contamination affects higher-redshift regimes and requires careful mitigation, which is noted as a limitation in comparisons with earlier shear-$y$ analyses.[^raw]
- Intrinsic alignments of source galaxies introduce a non-negligible systematic contribution at current noise levels and must be explicitly modeled.[^raw]
- Halo-mass dependence of the hydrostatic mass bias and joint tSZ + kinematic SZ (kSZ) + shear analyses are deferred to future work.[^raw]

## Key Figures

- `xi_ygt_planck_act_measurement.pdf` — tomographic DES Y3 shear $\times$ ACT/*Planck* Compton-$y$ cross-correlation measurements.[^raw]
- `xigty_sens_zM.pdf` — sensitivity of the shear-$y$ correlation as a function of halo mass $M$ and redshift $z$.[^raw]
- `gty_residual_bestfit_1h2h_new_finalrun5.pdf` — best-fit 1-halo + 2-halo model residuals against the shear-$y$ measurements.[^raw]
- `gty_residual_bestfit_withA10_finalrun5.pdf` — best-fit residuals comparing against the Arnaud et al. (2010) pressure profile baseline.[^raw]
- `compare_pressure_profile_gtyonly_P0A_P0z_betaA_alphigh_finalrun5.pdf` — constrained 3D electron pressure profiles from shear-$y$ fits.[^raw]
- `compare_pressure_profile_cosmology_new_finalrun5.pdf` — comparison of inferred pressure profiles across assumed cosmologies.[^raw]
- `YM_break_model_consistency_P0A_P0z_betaA_alphigh_finalrun5.pdf` — integrated $Y$–$M$ relation and low-mass break model consistency with simulations.[^raw]
- `mass_bias_evolution_gtyonly_B_rhoB_plot2d_cosmo_new_finalrun5.pdf` — 2D constraints on hydrostatic mass bias $B$ and its redshift evolution $\rho_B$ under *Planck* and DES-Y1 cosmologies.[^raw]
- `mass_bias_comparison_cosmo_new_finalrun5.pdf` — comparison of hydrostatic mass bias constraints from this work against previous literature studies.[^raw]
- `IA_sens_sc_finalrun5.pdf` — sensitivity of the shear-$y$ cross-correlation to intrinsic alignment (IA) modeling.[^raw]
- `Clyy_comp_gty_only_P0A_P0z_betaA_alphigh_highbpl_al1_PLcosmo_finalrun5_new.pdf` — predicted Compton-$y$ auto-power spectrum $C_\ell^{yy}$ compared with SPT and ACT constraints.[^raw]
- `bPe_comparison_finalrun5.pdf` — comparison of the bias-weighted electron pressure $\langle b P_e \rangle$ across models and probes.[^raw]
- `Eth_const_finalrun5.pdf` — constraints on the cosmic thermal energy density.[^raw]
- `corr_mat_bin4.pdf` — correlation matrix of the measurement/model in tomographic bin 4.[^raw]

[^raw]: Pandey, S. (2022). "Cross-correlation of Dark Energy Survey Year 3 lensing data with ACT and P l a n c k thermal Sunyaev-Zel'dovich effect observations. II. Modeling and constraints on halo pressure profiles." 2022PhRvD.105l3526P.
