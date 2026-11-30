---
type: Source
title: "Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra"
description: "Tomographic harmonic-space cosmic shear analysis of the HSC Year 3 shear catalog ($416\\ \\mathrm{deg}^2$, $0.3 \\leq z_{\\mathrm{ph}} \\leq 1.5$), measuring $S_8 = 0.776^{+0.032}_{-0.033}$ in flat $\\Lambda$CDM."
tags: ["weak-lensing", "cosmic-shear", "hsc-y3"]
aliases: ["2023PhRvD.108l3519D", "2304.00701"]
bibcode: "2023PhRvD.108l3519D"
arxiv: "2304.00701"
doi: "10.1103/PhysRevD.108.123519"
year: 2023
first_author: "Dalal, Roohi"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.108l3519D"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.108l3519D"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra"
    author: "human:dalal"
    last_modified: "2023-01-01T00:00:00Z"
---

# Dalal (2023): Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra

## Summary
This paper presents a tomographic cosmic shear power spectrum ($C_\ell$) analysis of the three-year (Y3, S19A internal release) galaxy shear catalog from the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Subaru Strategic Program wide layer.[^raw] The catalog covers $416\ \mathrm{deg}^2$ of the northern sky with a mean $i$-band seeing of $0.59\ \mathrm{arcsec}$, an $i$-band magnitude limit of $24.5\ \mathrm{mag}$ (AB `cmodel`), and an effective galaxy number density of $15\ \mathrm{arcmin}^{-2}$ across four photometric-redshift tomographic bins spanning $0.3 \leq z_{\mathrm{ph}} \leq 1.5$.[^raw] Using a Pseudo-$C_\ell$ estimator to account for incomplete sky coverage, the authors measure cosmic shear power spectra in the multipole range $300 < \ell < 1800$ with a total signal-to-noise ratio of approximately $26.4$.[^raw]

To prevent confirmation bias, the analysis employs a blinding procedure in which figures were generated prior to unblinding and only axes were updated afterward.[^raw] The pipeline validates power spectrum recovery and estimates the covariance matrix using realistic mock shear catalogs, while jointly modeling PSF systematics, photometric redshift distribution uncertainties, multiplicative shear calibration biases, intrinsic alignments, and baryonic feedback in the matter power spectrum.[^raw] Under a flat $\Lambda$CDM cosmology ($\Omega_k = 0$, $w = -1$), the analysis constrains $S_8 \equiv \sigma_8 (\Omega_m / 0.3)^{0.5} = 0.776^{+0.032}_{-0.033}$, in agreement with other [HSC Year 3](../entities/hsc-y3.md) cosmology analyses and other Stage III cosmic shear surveys, and in $\sim 2\sigma$ tension with [Planck Collaboration](../entities/planck.md) 2018 CMB constraints ($S_8 = 0.834 \pm 0.016$).[^raw]

## Key Claims & Measurements
- **Flat $\Lambda$CDM $S_8$ constraint:** $S_8 \equiv \sigma_8 (\Omega_m / 0.3)^{0.5} = 0.776^{+0.032}_{-0.033}$, implying a $\sim 2\sigma$-level tension with *Planck* 2018 ($S_8 = 0.834 \pm 0.016$).[^raw]
- **Detection significance and scale cuts:** Cosmic shear power spectra are measured with $\mathrm{SNR} \approx 26.4$ over $300 < \ell < 1800$; scales $\ell < 300$ are excluded due to significant $B$-mode detections corresponding roughly to the $1.5\ \mathrm{deg}$ field of view of the HSC camera.[^raw]
- **Systematic robustness:** Variations in systematic error treatments and modeling choices shift the best-fit $S_8$ by at most $\sim 0.5\sigma$.[^raw]
- **Fiducial cosmological parameter constraints** (1D marginalized mode $\pm 34\%$ credible intervals, with nested-sampling MAP in parentheses): $\Omega_{\mathrm{m}} = 0.219^{+0.075}_{-0.052}\ (0.226)$, $A_{\mathrm{s}} (\times 10^{-9}) = 2.5^{+2.8}_{-1.5}\ (5.98)$, $h_0 = 0.681^{+0.066}_{-0.042}\ (0.652)$, $\omega_{\mathrm{b}} \equiv \Omega_b h^2 = 0.0215^{+0.0020}_{-0.0001}\ (0.0245)$, and $n_{\mathrm{s}} = 0.998^{+0.053}_{-0.069}\ (0.920)$.[^raw]
- **Fiducial astrophysical parameter constraints:** Baryonic feedback amplitude $A_{\mathrm{b}} = 2.43^{+0.46}_{-0.25}\ (2.97)$; intrinsic alignment parameters $A_1 = 0.10^{+0.54}_{-0.59}\ (0.07)$, $\eta_1 = 2.8^{+2.1}_{-5.4}\ (-2.4)$, $A_2 = 0.53^{+0.79}_{-0.99}\ (0.78)$, $\eta_2 = 0.4^{+2.9}_{-3.1}\ (-2.6)$, and $b_{\mathrm{ta}} = 0.37^{+0.77}_{-0.34}\ (0.38)$.[^raw]
- **Observational systematics constraints:** PSF parameters $\tilde{\alpha}_2 = -0.03^{+0.98}_{-0.97}\ (0.04)$, $\tilde{\beta}_2 = -0.1^{+1.0}_{-1.1}\ (-0.3)$, $\tilde{\alpha}_4 = 0.0^{+1.0}_{-1.1}\ (0.9)$, $\tilde{\beta}_4 = -0.02^{+0.97}_{-1.03}\ (-0.07)$; redshift shift parameters $\Delta z^{(1)} = 0.006^{+0.024}_{-0.021}\ (0.010)$, $\Delta z^{(2)} = -0.005 \pm 0.023\ (0.005)$, $\Delta z^{(3)} = -0.075^{+0.056}_{-0.059}\ (-0.046)$, $\Delta z^{(4)} = -0.157^{+0.094}_{-0.111}\ (-0.144)$; and shear calibration biases $\Delta m^{(1)} = -0.002^{+0.012}_{-0.010}\ (-0.007)$, $\Delta m^{(2)} = -0.005^{+0.010}_{-0.012}\ (0.009)$, $\Delta m^{(3)} = -0.001^{+0.010}_{-0.011}\ (0.004)$, $\Delta m^{(4)} = -0.0006^{+0.0098}_{-0.0124}\ (-0.003)$.[^raw]
- **Likelihood validation & projection effects:** On a noiseless simulated fiducial data vector in [CosmoSIS](../entities/cosmosis.md), 1D marginalized modes exhibit projection biases of $-0.77\sigma$ in $\Omega_m$ and $-0.48\sigma$ in $S_8$, whereas the Powell MAP optimizer (`maxlike`) recovers $\Omega_m$ within $0.02\sigma$ and $S_8$ within $0.01\sigma$.[^raw]

## Key Equations & Formalism
- **Lensing amplitude parameter ($S_8$)**, defined perpendicular to the cosmic shear $\Omega_m$-$\sigma_8$ degeneracy:
  $$S_8 \equiv \sigma_8 \left(\frac{\Omega_m}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the root-mean-square mass fluctuation in spheres of radius $8\ \mathrm{Mpc}/h$ and $\Omega_m$ is the matter density parameter.[^raw]
- **Dimensionless Hubble parameter and physical baryon density**:
  $$h \equiv \frac{\mathrm{H}_0}{100}, \qquad \omega_{\mathrm{b}} \equiv \Omega_b h^2$$
  where $\mathrm{H}_0$ is the Hubble constant (denoted $h_0$ in the sampled parameter table).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter, $\sigma_8 (\Omega_m / 0.3)^{0.5}$ | dimensionless |
| $\sigma_8$ | RMS mass fluctuation in spheres of radius $8\ \mathrm{Mpc}/h$ | dimensionless |
| $\Omega_m$ | Matter density parameter | dimensionless |
| $A_s$ | Primordial scalar power spectrum amplitude | dimensionless ($\times 10^{-9}$) |
| $n_s$ | Scalar spectral index | dimensionless |
| $h_0$ ($h$) | Dimensionless Hubble parameter ($\mathrm{H}_0 / 100$) | dimensionless |
| $\omega_{\rm b}$ | Physical baryon density ($\Omega_b h^2$) | dimensionless |
| $C_\ell$ | Cosmic shear angular power spectrum | dimensionless |
| $\ell$ | Angular multipole | dimensionless ($300 < \ell < 1800$) |
| $z_{\rm ph}$ | Photometric redshift | dimensionless ($0.3 \leq z_{\rm ph} \leq 1.5$) |
| $\Delta z^{(i)}$ | Redshift distribution shift parameter for bin $i$ | dimensionless |
| $\Delta m^{(i)}$ | Multiplicative shear calibration bias parameter for bin $i$ | dimensionless |
| $A_{\rm b}$ | Baryonic feedback amplitude parameter | dimensionless |
| $A_1, A_2, \eta_1, \eta_2, b_{\rm ta}$ | Intrinsic alignment model parameters | dimensionless |

## Data, Mocks & Tools Used
- [HSC Year 3](../entities/hsc-y3.md) — S19A wide-layer galaxy shear catalog ($416\ \mathrm{deg}^2$, $i < 24.5\ \mathrm{mag}$, $n_{\mathrm{eff}} = 15\ \mathrm{arcmin}^{-2}$, $|\delta m| < 9 \times 10^{-3}$).[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Likelihood inference framework, including nested sampling, the `maxlike` Powell minimizer, and the 1D `star` sampler.[^raw]
- Realistic mock shear catalogs — Used to test the accuracy of the Pseudo-$C_\ell$ power spectrum estimator and measure the data covariance matrix.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Wide-field 870-Megapixel camera on the Subaru Telescope conducting the HSC-SSP survey.[^raw]
- [HSC Year 3](../entities/hsc-y3.md) — Third-year (S19A) internal data release and shear catalog analyzed in this work.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2 m telescope hosting HSC.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation and likelihood validation software.[^raw]
- [Planck Collaboration](../entities/planck.md) — CMB reference dataset ($S_8 = 0.834 \pm 0.016$) showing $\sim 2\sigma$ tension with HSC-Y3.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Stage III weak-lensing survey compared in the $S_8$ context.[^raw]
- [DES Year 3](../entities/des-y3.md) — Contemporary Stage III cosmic shear constraints from 2PCFs and $C_\ell$s.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Stage III weak-lensing survey (KiDS-1000) compared in the $S_8$ context.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV imaging survey ($\sim 1\ \mathrm{mag}$ deeper than HSC wide) whose pipeline software is also acknowledged.[^raw]
- [Euclid Mission](../entities/euclid.md) — Stage IV space-based weak-lensing survey.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Stage IV space-based weak-lensing survey.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — Public science archive acknowledged for survey support.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic harmonic-space ($C_\ell$) cosmic shear measurement and cosmological inference.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Measurement of $S_8 = 0.776^{+0.032}_{-0.033}$, exhibiting a $\sim 2\sigma$ tension with *Planck* 2018.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Four tomographic bins over $0.3 \leq z_{\mathrm{ph}} \leq 1.5$ with nuisance shift parameters $\Delta z^{(i)}$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Five-parameter intrinsic alignment model ($A_1, \eta_1, A_2, \eta_2, b_{\mathrm{ta}}$) marginalized in the fiducial fit.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Matter power spectrum baryonic feedback parameter $A_{\mathrm{b}}$ marginalized in the fiducial fit.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Point spread function systematics parameterized by $\tilde{\alpha}_2, \tilde{\beta}_2, \tilde{\alpha}_4, \tilde{\beta}_4$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Nested sampling, MAP optimization, and projection-effect validation in non-Gaussian posteriors.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Power spectrum covariance estimated from realistic mock shear catalogs.[^raw]

## Limitations & Caveats
- **Large-scale $B$-modes:** Significant $B$-mode power is detected at $\ell < 300$ (comparable to the $1.5\ \mathrm{deg}$ HSC field of view), motivating a hard scale cut at $\ell_{\mathrm{min}} = 300$ to avoid pointing-dependent systematics.[^raw]
- **Posterior projection effects:** Non-Gaussianities in the multi-dimensional posterior shift 1D marginalized modes on a noiseless fiducial mock data vector by $-0.77\sigma$ in $\Omega_m$ and $-0.48\sigma$ in $S_8$.[^raw]
- **High-redshift $n(z)$ uncertainty:** The third and fourth tomographic bins show sizable marginalized redshift shift posteriors ($\Delta z^{(3)} = -0.075^{+0.056}_{-0.059}$, $\Delta z^{(4)} = -0.157^{+0.094}_{-0.111}$).[^raw]

## Key Figures
- `power_spectra_bb_eb_final_unblinded.pdf` — Tomographic $BB$ and $EB$ cosmic shear power spectra across the four redshift bins, showing no significant $B$-modes for $300 < \ell < 1800$ and significant $B$-modes at $\ell < 300$.[^raw]
- `constraints_2d_all_params_final_unblinded.pdf` — Marginalized 1D and 2D posteriors for all cosmological ($\Omega_m$, $S_8$, $A_s$, $\sigma_8$, $n_s$, $h_0$, $\Omega_b h^2$) and astrophysical ($A_{\mathrm{bary}}$, $A_1^{\mathrm{IA}}$, $A_2^{\mathrm{IA}}$, $\alpha_1^{\mathrm{IA}}$, $\alpha_2^{\mathrm{IA}}$, $b_{\mathrm{TA}}^{\mathrm{IA}}$) parameters in the fiducial model.[^raw]
- `blinded0_ia_flat_z3z4_prior_polychord.pdf`, `blinded0_remove_z_bins_old_gaussian_prior.pdf`, `blinded2_deltaz3_vs_deltaz4.pdf`, `cl_ratio_degeneracy_same_S8.pdf`, `constraints_2d_with_real_space_deltaz_truth_final_unblinded_kde2.pdf`, `corr_mat_final_unblinded.pdf`, `delta_cl_err_final_unblinded.pdf`, `external_comparison_same_style.pdf`, `hsc_bao_joint_analysis_single_panel.pdf`, `hscy1_comparison_single_panel.pdf`, `internal_consistency_summary_div_final_unblinded.pdf`, `modeling_consistency_summary_div_final_unblinded.pdf`, `nz_final.png` — Additional figure files present in the raw corpus.[^raw]

[^raw]: Dalal, Roohi (2023). "Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra." 2023PhRvD.108l3519D.
