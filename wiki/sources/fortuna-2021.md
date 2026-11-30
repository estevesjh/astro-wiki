---
type: Source
title: "The halo model as a versatile tool to predict intrinsic alignments"
description: "Develops a halo-model framework for galaxy intrinsic alignments incorporating central/satellite and red/blue galaxy fractions, luminosity scaling, and radial satellite alignment to forecast Stage-III and Stage-IV cosmic shear biases."
tags: ["weak-lensing", "intrinsic-alignments", "halo-model"]
aliases: ["2021MNRAS.501.2983F", "2003.02700"]
bibcode: "2021MNRAS.501.2983F"
arxiv: "2003.02700"
doi: "10.1093/mnras/staa3802"
year: 2021
first_author: "Fortuna, Maria Cristina"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.501.2983F"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.501.2983F"
    title: "The halo model as a versatile tool to predict intrinsic alignments"
    author: "human:fortuna"
    last_modified: "2021-01-01T00:00:00Z"
---

# Fortuna (2021): The halo model as a versatile tool to predict intrinsic alignments

## Summary

This paper presents a halo-model framework for predicting the intrinsic alignment (IA) contamination to cosmic shear while accounting for the redshift- and flux-dependent composition of source galaxy samples.[^raw] Using the MICECATv2.0 mock galaxy catalogue to model realistic Stage-III and Stage-IV survey selections across six tomographic bins ($0.1 < z < 1.3$, $r < 24$), the authors separate galaxies into central/satellite and red/blue populations.[^raw] At large scales, only red central galaxies contribute coherently to the linear alignment signal, whereas satellites are randomly oriented at large separations and suppress the effective large-scale amplitude.[^raw]

At small scales, the model incorporates intra-halo satellite alignment using a radial power-law dependence informed by KiDS $\times$ GAMA group measurements, together with a luminosity cut at $M_r = -22$ and separate treatments of red and blue satellites.[^raw] Because faint-end luminosity constraints remain uncertain, the authors propagate two bracketing luminosity-scaling scenarios for red centrals—a single power law ($\beta = 1.2$) and a broken power law ($\beta_{L < L_0} = 0$, $\beta_{L \ge L_0} = 1.2$)—into simulated cosmic shear data vectors.[^raw] They find that simple effective models (NLA and NLA-$z$) recover unbiased cosmological parameters ($\Omega_m$, $S_8$, $w$) for Stage-III surveys, whereas Stage-IV surveys suffer a $> 2\sigma$ bias in $\Omega_m$ under NLA unless a redshift-dependent amplitude (NLA-$z$) is included.[^raw]

## Key Claims & Measurements

- **Stage-III mock sample (MICECATv2.0):** Selected $58\,485\,848$ galaxies over $1049\ \mathrm{deg}^2$ with $0.1 < z < 1.3$ and $r < 24$ across six $\Delta z = 0.2$ tomographic bins, with satellite fractions dropping from $f_{\mathrm{sat}} = 0.41$ in Bin 1 ($0.10 < z < 0.30$) to $f_{\mathrm{sat}} = 0.22$ in Bin 6 ($1.10 < z < 1.30$).[^raw]
- **Red-galaxy and satellite fractions across redshift:** Using $g - r > 0.61 - 0.0125(M_r + 19)$, the red fraction rises from $f^{\mathrm{red}} = 0.15$ (Bin 1) to $0.28$ (Bin 4, $0.70 < z < 0.90$) before declining to $0.25$–$0.26$ at $z > 0.9$, while the mean red central luminosity rises from $\langle L^{\mathrm{red}}_{\mathrm{cen}} \rangle / L_0 = 0.17$ (Bin 1) to $0.58$ (Bin 5, $0.90 < z < 1.10$).[^raw]
- **Two large-scale luminosity-scaling scenarios:** Because faint-end IA measurements are uncertain, forecasts bracket a single power law ($\beta = 1.2$) and a broken power law with a flat faint end ($\beta_{L < L_0} = 0$) and bright-end slope $\beta_{L \ge L_0} = 1.2$, where $L_0$ corresponds to $M_r = -22$.[^raw]
- **Central-weighted large-scale amplitude:** Weighting the large-scale linear alignment signal by the red central galaxy fraction reduces the effective IA amplitude relative to previous forecasts, yielding recovered effective IA amplitudes $< 1$.[^raw]
- **Stage-III vs. Stage-IV cosmological parameter bias:** Fitting the mock cosmic shear + IA data vectors for $(\Omega_m, S_8, w)$, both NLA and NLA-$z$ yield negligible bias for Stage-III surveys, whereas for Stage-IV surveys a simple NLA model induces a bias in $\Omega_m$ exceeding $2\sigma$, which is resolved by NLA-$z$.[^raw]
- **Redshift vs. scale dependence:** Fits are driven primarily by the lowest-redshift tomographic bins where IA is largest relative to cosmic shear, and the redshift evolution of the effective IA signal is more important than the 1-halo scale dependence under current observational constraints on satellite alignment.[^raw]

## Key Equations & Formalism

- **Linear alignment (LA) matter–intrinsic power spectrum:**
  $$P^{\mathrm{LA}}_{\delta \mathrm{I}}(k,z) = - A_\mathrm{IA} C_1 \rho_{c} \frac{\Omega_m}{D(z)} P_{\delta}^{\mathrm{lin}}$$
  where $A_{\mathrm{IA}}$ is the dimensionless IA amplitude, $C_1$ is a normalization constant, $\rho_c$ is the present-day critical density, $\Omega_m$ is the matter density parameter, $D(z)$ is the linear growth factor, and $P_{\delta}^{\mathrm{lin}}$ is the linear matter power spectrum.[^raw]
- **Linear alignment (LA) intrinsic–intrinsic power spectrum:**
  $$P^{\mathrm{LA}}_{\mathrm{II}}(k,z) = \left( A_\mathrm{IA} C_1 \rho_{c} \frac{\Omega_m}{D(z)} \right)^2 P_{\delta}^{\mathrm{lin}}$$
  giving the auto-correlation of intrinsic galaxy shapes in the linear regime.[^raw]
- **Mean satellite halo occupation in MICECATv2.0:**
  $$\langle N_\mathrm{sat} \rangle = \left[ M_\mathrm{h}/M_1 \right]^{\alpha}$$
  with $\alpha = 1$, halo mass $M_{\mathrm{h}}$, and satellite mass threshold $M_1$ calibrated as a function of $M_{\mathrm{h}}$ and the central threshold $M_{\mathrm{min}}$ to match SDSS luminosity-dependent clustering.[^raw]
- **Red-sequence colour selection:**
  $$g - r > 0.61 - 0.0125(M_r + 19)$$
  applied to $z = 0$ $k$-corrected colours in MICE to isolate the red galaxy population, qualitatively matching KiDS $\times$ GAMA selection.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $A_{\mathrm{IA}}$ | Dimensionless intrinsic alignment amplitude | dimensionless |
| $C_1$ | Linear alignment normalization constant | $M_\odot^{-1}\,h^{-2}\,\mathrm{Mpc}^3$ (standard LA convention) |
| $\rho_c$ | Present-day critical density of the Universe | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $D(z)$ | Linear growth factor | dimensionless |
| $P_{\delta}^{\mathrm{lin}}$ | Linear matter power spectrum | $h^{-3}\,\mathrm{Mpc}^3$ |
| $P^{\mathrm{LA}}_{\delta \mathrm{I}},\,P^{\mathrm{LA}}_{\mathrm{II}}$ | Matter–intrinsic and intrinsic–intrinsic LA power spectra | $h^{-3}\,\mathrm{Mpc}^3$ |
| $\beta$ | Power-law slope of the IA luminosity scaling | dimensionless |
| $L_0$ | Fiducial luminosity corresponding to $M_r = -22$ | $h=1$ absolute magnitude convention |
| $f_{\mathrm{sat}},\,f^{\mathrm{red}}$ | Satellite galaxy fraction and red galaxy fraction per bin | dimensionless |
| $M_{\mathrm{h}},\,M_1,\,M_{\mathrm{min}}$ | Host halo mass, satellite mass threshold, and central mass threshold | $h^{-1}\,M_\odot$ |
| $\Omega_m,\,\sigma_8,\,S_8,\,w$ | Matter density, clustering amplitude, lensing amplitude, and dark energy EoS | dimensionless ($S_8 \equiv \sigma_8\sqrt{\Omega_m/0.3}$) |

## Data, Mocks & Tools Used

- **MICE / MICECATv2.0** (`entities/mice`, candidate) — $N$-body simulation ($7 \times 10^{10}$ particles in $(3072\,h^{-1}\,\mathrm{Mpc})^3$) populated with hybrid HOD + SHAM to construct the $58\,485\,848$-galaxy Stage-III mock ($1049\ \mathrm{deg}^2$, $r < 24$, $0.1 < z < 1.3$) and KiDS $\times$ GAMA comparison mocks.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Overlapping KiDS $\times$ GAMA imaging used as the observational baseline for satellite radial alignment and Stage-III survey design.[^raw]
- [Galaxy and Mass Assembly (GAMA)](../entities/gama.md) — Spectroscopic group catalogue overlapping KiDS used to calibrate and test the small-scale satellite alignment and galaxy fractions.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Main sample colour/clustering reference used to validate MICE HOD/SHAM galaxy fractions and $r$-band selection.[^raw]

## Entities Mentioned

- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Stage-III weak lensing survey motivating the fiducial mock and supplying KiDS $\times$ GAMA IA constraints.
- [Galaxy and Mass Assembly (GAMA)](../entities/gama.md) — Spectroscopic survey providing group-scale satellite alignment measurements and galaxy fractions.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Reference survey for MICE HOD clustering calibration and SDSS Main sample IA comparison.
- [Euclid](../entities/euclid.md) — Next-generation Stage-IV cosmic shear survey requiring sub-percent cosmological accuracy and redshift-flexible IA modelling.
- [LSST / Vera C. Rubin Observatory](../entities/rubin-lsst.md) — Next-generation Stage-IV weak lensing survey motivating the Stage-IV bias forecast.
- **MICE / MICECATv2.0** (`entities/mice`, candidate) — Reference $N$-body mock galaxy catalogue used for all galaxy-population and tomographic-bin predictions.
- **Physics of the Accelerating Universe Survey (PAUS)** (`entities/paus`, candidate) — Upcoming survey highlighted for constraining faint central-galaxy intrinsic alignments.

## Concepts Covered

- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Central subject: large-scale linear alignment of red centrals, small-scale intra-halo satellite alignment, and GI/II contamination.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Lensing 2-point angular power spectra ($C_\ell$) contaminated by GG + GI + II signals in Stage-III and Stage-IV forecasts.
- [Halo Model](../concepts/halo-model.md) — Unified 1-halo and 2-halo formalism separating central and satellite alignment contributions across scales.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Parametrization of central and satellite galaxy occupation $\langle N_{\mathrm{sat}} \rangle = (M_{\mathrm{h}}/M_1)^\alpha$ in MICECATv2.0.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Tomographic redshift binning ($\Delta z = 0.2$ across $0.1 < z < 1.3$) and idealized $n(z)$ distributions used in the forecasts.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological parameter $w$ jointly fitted alongside $\Omega_m$ and $S_8$ to assess IA-induced biases.
- [S8 Tension](../concepts/s8-tension.md) — $S_8$ parameter recovery tested under NLA and NLA-$z$ mitigation schemes.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Noted as a source of uncertainty in hydrodynamical simulation predictions for blue/disc galaxy alignments.

## Limitations & Caveats

- **Faint-end luminosity uncertainty:** The lack of observational IA constraints for faint central galaxies dominates the prediction uncertainty, requiring the single ($\beta = 1.2$) and broken ($\beta_{L < L_0} = 0$) power-law scenarios to bracket the range of impact.[^raw]
- **Intermediate-scale modelling:** The transition between the 1-halo satellite regime and 2-halo central regime—to which cosmic shear is highly sensitive—is treated relatively simplistically and requires calibration with high-resolution hydrodynamical simulations.[^raw]
- **Neglected anisotropic satellite distribution:** The model assumes spherical satellite distributions within haloes and omits satellite segregation along the central galaxy major axis, though a free 1-halo amplitude can partially absorb this in direct data fits.[^raw]
- **Local calibration of high-$z$ mocks:** MICECATv2.0 luminosity and colour assignments are calibrated locally and evolved to high redshift, introducing unquantified uncertainty in the high-$z$, low-luminosity galaxy composition.[^raw]
- **Idealized $n(z)$:** Forecasts rely on idealized tomographic redshift distributions, preventing direct one-to-one comparison with fitted IA parameters from specific real cosmic shear analyses.[^raw]

## Key Figures

- `log_L_pdf.pdf` — Luminosity distribution of red central galaxies across the six tomographic redshift bins in the MICECATv2.0 Stage-III mock.[^raw]
- `colour_cut_gr_kcorrz0.pdf` — Colour–magnitude distribution ($g - r$ vs. $M_r$ corrected to $z = 0$) illustrating the red-sequence cut $g - r > 0.61 - 0.0125(M_r + 19)$.[^raw]
- `galaxy_fractions_gama_comparison.pdf` — Comparison of MICE mock galaxy fractions against KiDS $\times$ GAMA observational samples.[^raw]
- `AI_z_cen_fractions_log.pdf` — Red central galaxy fractions and resulting large-scale IA amplitude evolution with redshift.[^raw]
- `A_L_log_scaling_all.pdf` — Compilation of large-scale IA amplitude measurements as a function of luminosity compared against the central-weighted scaling models.[^raw]
- `A_IA_z_varying_beta_6bins.pdf` — Effective $A_{\mathrm{IA}}(z)$ across the six tomographic bins under varying luminosity-scaling slopes $\beta$.[^raw]
- `eplus_red_blue_lum_rad_jointfit.pdf` — Joint fit of the radial and luminosity dependence of satellite alignment ($\langle e_+ \rangle$) split into red and blue satellites.[^raw]
- `IA_sc_contamination_cartoon.pdf` — Schematic illustration of intrinsic alignment contamination mechanisms in cosmic shear.[^raw]
- `pks_beta_slope_vs_broken_powerlaw_with_uncertainties.pdf` — Predicted IA power spectra $P(k)$ comparing the single power-law ($\beta = 1.2$) and broken power-law luminosity scalings with observational uncertainties.[^raw]
- `nz_toy_model.pdf` — Idealized tomographic source redshift distributions $n(z)$ used in the cosmic shear forecasts.[^raw]
- `cls.pdf` — Predicted cosmic shear and IA angular power spectra ($C_\ell$) across tomographic bins.[^raw]
- `cl_gaussians_nz_impact_II_v2.pdf` — Impact of Gaussian $n(z)$ assumptions on the II angular power spectrum.[^raw]
- `corner_stageIV_beta_slope_vs_broken_powerlaw_S8.pdf` — Stage-IV cosmological parameter posterior contours (including $S_8$) comparing single and broken power-law luminosity scalings.[^raw]
- `stageIV_NLAeta_noIA_corner__legend.pdf` — Stage-IV parameter constraints comparing NLA-$z$ mitigation against no-IA/NLA baselines.[^raw]
- `wkm_appendix_plot.pdf` — Appendix diagnostic plot for the halo-model IA kernel / window function.[^raw]

[^raw]: Fortuna, Maria Cristina (2021). "The halo model as a versatile tool to predict intrinsic alignments." 2021MNRAS.501.2983F.
