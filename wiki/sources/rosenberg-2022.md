---
type: Source
title: "CMB power spectra and cosmological parameters from Planck PR4 with CamSpec"
description: "Constructs and validates high-ell CamSpec CMB power spectrum likelihoods from Planck PR4 (NPIPE) maps, finding full consistency with PR3 and ~10% tighter LCDM parameter constraints."
tags: ["cmb", "cosmological-parameters", "planck-pr4"]
aliases: ["2022MNRAS.517.4620R", "2205.10869"]
bibcode: "2022MNRAS.517.4620R"
arxiv: "2205.10869"
doi: "10.1093/mnras/stac2744"
year: 2022
first_author: "Rosenberg, Erik"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.517.4620R"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.517.4620R"
    title: "CMB power spectra and cosmological parameters from Planck PR4 with CamSpec"
    author: "human:rosenberg"
    last_modified: "2022-01-01T00:00:00Z"
---

# Rosenberg (2022): CMB power spectra and cosmological parameters from Planck PR4 with CamSpec

## Summary
This paper presents high-multipole cosmic microwave background (CMB) temperature and polarization angular power spectra and cosmological parameter constraints derived from the **NPIPE** (`entities/npipe`, candidate) (PR4) processing of [Planck Collaboration](../entities/planck.md) High Frequency Instrument (HFI) data.[^raw] Using the 100, 143, and 217 GHz A/B detector-set maps (alongside 353 and 545 GHz maps as galactic dust templates), the authors construct new **CamSpec** (`entities/camspec`, candidate) pseudo-$C_\ell$ likelihoods (`PR4_12.6`) and compare them directly against the 2018 PR3 release (`PR3_12.6`) and **Plik** (`entities/plik`, candidate).[^raw]

The **NPIPE** (`entities/npipe`, candidate) pipeline introduces substantial mapmaking changes relative to PR3, including a global signal estimate, inclusion of repointing maneuver data (~8% more integration time), $1^\circ$ destriping baselines for $1/f$ noise, independent systematic template fitting on A/B detector splits, and additional templates for polarization efficiency/angle and analog-to-digital converter nonlinearity (ADCNL).[^raw] Despite these differences, the resulting PR4 power spectra and $\Lambda\mathrm{CDM}$ cosmological parameters are highly consistent with PR3, demonstrating the robustness of Planck cosmology to mapmaking methodology.[^raw]

Because of the lower noise in **NPIPE** (`entities/npipe`, candidate) maps—especially in polarization—the `PR4_12.6` TTTEEE likelihood yields ~10% tighter constraints on most $\Lambda\mathrm{CDM}$ parameters.[^raw] For single-parameter extensions $\Omega_k$ and $A_L$, PR4 polarization reduces uncertainties and shifts central values closer to standard $\Lambda\mathrm{CDM}$ expectations, while external comparisons show broad consistency with **HiLLiPoP** (`entities/hillipop`, candidate), [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR4, and [SPT-3G](../entities/spt-3g.md).[^raw]

## Key Claims & Measurements
- **Integration time and missing pixels:** Including repointing maneuver data in **NPIPE** (`entities/npipe`, candidate) increases integration time by ~8% and eliminates the missing polarization pixels present in PR3 half-mission maps (which ranged from 2,500 pixels in 100 GHz HM1 to 115,000 pixels in 217 GHz HM2).[^raw]
- **$\Lambda\mathrm{CDM}$ parameter precision:** Lower noise in **NPIPE** (`entities/npipe`, candidate) yields ~10% tighter constraints on most $\Lambda\mathrm{CDM}$ parameters in TTTEEE compared to PR3, driven primarily by improvements in polarization.[^raw]
- **Constraints on $\Omega_k$ and $A_L$:** Relative to PR3, **NPIPE** (`entities/npipe`, candidate) polarization shrinks the error bars on $\Omega_k$ and $A_L$ from EE by 40% and 25% respectively, and by 15% and 8% in TTTEEE, accompanied by shifts toward the $\Lambda\mathrm{CDM}$ values.[^raw]
- **Polarization $\theta_*$ comparison:** Both `PR4_12.6` EE and **HiLLiPoP** (`entities/hillipop`, candidate) (PR4) EE prefer lower values of $\theta_*$ relative to PR3 EE or TT, with **HiLLiPoP** (`entities/hillipop`, candidate) favoring an even lower $\theta_*$ than `PR4_12.6`.[^raw]
- **ACT DR4 & SPT-3G $\chi^2$ comparison:** Using the `PR4_12.6` best-fit $\Lambda\mathrm{CDM}$ model, reduced $\chi^2$ values are 1.21 for ACT TTTEEE (vs. 1.16 for `PR3_12.6`), 1.57 for ACT TT (vs. 1.48 for `PR3_12.6`), 1.10 for ACT TEEE (vs. 1.09 for `PR3_12.6`), and 0.98 for SPT-3G TEEE (vs. 0.98 for `PR3_12.6`).[^raw]
- **ACT calibration effect:** Allowing a free calibration parameter reduces the ACT TT reduced $\chi^2$ from 1.57 to 1.30 for `PR4_12.6` (and from 1.48 to 1.28 for `PR3_12.6`), indicating that ACT DR4's calibration to PR3 explains most of the TT difference.[^raw]
- **High-$\ell$ spectral residuals:** ACT DR4 Wide TT is consistently high by ~10–20 $\mu\mathrm{K}^2$ in $D_\ell$ over $1000 \lesssim \ell \lesssim 1700$, while ACT DR4 Wide EE is ~5 $\mu\mathrm{K}^2$ low for $\ell > 2500$ relative to `PR4_12.6`.[^raw]

## Key Equations & Formalism
- **NPIPE time-ordered data model:**
  $$\mathbf{d} = \mathsf{P}\mathbf{m} + \mathsf{F}\mathbf{a} + \mathbf{n}, \qquad \mathbf{d}_\mathrm{clean} = \mathbf{d} - \mathsf{F}\mathbf{a}$$
  where $\mathbf{d}$ is the time-ordered data, $\mathsf{P}$ is the pointing matrix, $\mathbf{m}$ is the sky map, $\mathbf{n}$ is white noise, and $\mathsf{F}$ is a matrix of time-domain systematic and astrophysical templates with amplitudes $\mathbf{a}$.[^raw]
- **Power-spectrum dust cleaning:**
  $$C^{X_{\nu_1}Y_{\nu_2}\mathrm{clean}} = \left(1+\alpha^{X_{\nu_1}}\right)\left(1+\alpha^{Y_{\nu_2}}\right)C^{X_{\nu_1}Y_{\nu_2}} - (1 + \alpha^{X_{\nu_1}})\alpha^{Y_{\nu_2}}C^{X_{\nu_1}Y_{\nu_T}} - (1 + \alpha^{Y_{\nu_2}})\alpha^{X_{\nu_1}}C^{Y_{\nu_2}X_{\nu_T}} + \alpha^{X_{\nu_1}}\alpha^{Y_{\nu_2}}C^{X_{\nu_T}Y_{\nu_T}}$$
  where $\alpha^{X_\nu}$ are cleaning coefficients for $X, Y \in \{T, E, B\}$ and $\nu_T$ is the dust template frequency (545 GHz for TT, 353 GHz for TE and EE).[^raw]
- **Temperature spectrum calibration:**
  $$\chi^2 = \sum_k \frac{\left(c_{{\nu_1}{\nu_2}}D_k^{{\nu_1}{\nu_2}} - D_k^{143\times 143}\right)^2}{\sigma^2_{{\nu_1}{\nu_2}}}$$
  where $c_{\nu_1\nu_2}$ is the multiplicative calibration factor for temperature bandpowers $D_k^{\nu_1\nu_2}$ relative to $143\times 143$ over $50 \le \ell \le 500$, and $\sigma_{\nu_1\nu_2}$ is the bandpower scatter.[^raw]
- **Effective polarization efficiency calibration:**
  $$\chi^2 = \sum_{\ell_1\ell_2}\left(C^k_{\ell_1} - c_kC_{\ell_1}^\mathrm{theory}\right)\left(M^k\right)^{-1}_{\,\,\ell_1\ell_2}\left(C^k_{\ell_2} - c_kC_{\ell_2}^\mathrm{theory}\right)$$
  where $c_k$ is the calibration factor for TE or EE cross-spectrum $k$, $C_\ell^\mathrm{theory}$ is the reference $\Lambda\mathrm{CDM}$ theory spectrum, and $M^k$ is the spectrum covariance matrix.[^raw]
- **Beam-mismatch temperature-to-polarization leakage correction:**
  $$\bar{\bar{C}}_\ell^{TE} = W_\ell^{TETE}\tilde{C}_\ell^{TE} + W_\ell^{TETT}\tilde{C}_\ell^{TT}, \qquad \bar{\bar{C}}_\ell^{EE} = W_\ell^{EEEE}\tilde{C}_\ell^{EE} + W_\ell^{EETT}\tilde{C}_\ell^{TT}$$
  where $\bar{\bar{C}}_\ell$ is the beam-convolved spectrum, $\tilde{C}_\ell$ is the beam-corrected spectrum, and $W_\ell$ are off-diagonal beam transfer matrix elements computed with **QuickPol** (`entities/quickpol`, candidate).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\ell$ | Multipole moment | dimensionless |
| $C_\ell^{XY}$ | Angular power spectrum for $X, Y \in \{T, E, B\}$ | $\mu\mathrm{K}^2$ |
| $D_\ell$ | Rescaled angular power spectrum $\ell(\ell+1)C_\ell / (2\pi)$ | $\mu\mathrm{K}^2$ |
| $\alpha^{X_\nu}$ | Dust-cleaning coefficient at frequency $\nu$ for field $X$ | dimensionless |
| $c_{\nu_1\nu_2}$ | Multiplicative TT spectrum calibration factor relative to $143\times 143$ | dimensionless |
| $c_k$ | Effective polarization efficiency calibration factor for spectrum $k$ | dimensionless |
| $W_\ell$ | Beam transfer function / beam-mismatch leakage matrix | dimensionless |
| $M^k_{\ell_1\ell_2}$ | Power spectrum covariance matrix for spectrum $k$ | $\mu\mathrm{K}^4$ |
| $\Omega_k$ | Spatial curvature density parameter | dimensionless |
| $A_L$ | Phenomenological CMB lensing amplitude scaling parameter | dimensionless |
| $\theta_*$ | Angular scale of the sound horizon at recombination | radians |
| $\tau$ | Optical depth to reionization | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — PR3 (2018) half-mission HFI maps (100, 143, 217, 353, 545 GHz) and FFP10 end-to-end simulations used as the baseline reference.[^raw]
- **NPIPE (Planck PR4)** (`entities/npipe`, candidate) — PR4 A/B detector-set frequency maps, `wcov_mcscaled` pixel covariances, half-ring A/B maps, and NPIPE end-to-end simulations from NERSC.[^raw]
- **CamSpec** (`entities/camspec`, candidate) — High-$\ell$ pseudo-$C_\ell$ likelihood framework used to construct `PR4_12.6` and `PR3_12.6`.[^raw]
- **QuickPol** (`entities/quickpol`, candidate) — Used to compute beam transfer functions $W_\ell$ and off-diagonal TP leakage matrices.[^raw]
- [CAMB](../entities/camb.md), [Cobaya](../entities/cobaya.md), and [GetDist](../entities/getdist.md) — Used for theoretical CMB power spectra, MCMC parameter inference (with fast-dragging), and posterior analysis (`planck_NPIPE_highl_CamSpec` and `planck_2018_highl_CamSpec2021`).[^raw]
- [HEALPix](../entities/healpix.md), **PSpipe / pspy** (`entities/pspipe`, candidate), and [Astropy](../entities/astropy.md) — Used for sky map pixelization, pseudo-$C_\ell$ computation, and data analysis.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — Space CMB mission providing PR3 and PR4 HFI data.[^raw]
- **NPIPE (Planck PR4)** (`entities/npipe`, candidate) — Independent Planck PR4 mapmaking and calibration pipeline.[^raw]
- **SRoll / SRoll2** (`entities/sroll`, candidate) — Generalized destriping algorithm used in PR3 and extended in 2019.[^raw]
- **CamSpec** (`entities/camspec`, candidate) — High-$\ell$ Planck likelihood package evaluated with PR4 maps.[^raw]
- **Plik** (`entities/plik`, candidate) — Baseline Planck 2018 high-$\ell$ likelihood used for parameter comparisons.[^raw]
- **HiLLiPoP** (`entities/hillipop`, candidate) — Alternative pseudo-$C_\ell$ likelihood applied to NPIPE maps.[^raw]
- **Commander / SimAll** (`entities/commander`, candidate) — Low-$\ell$ temperature and polarization likelihoods combined with high-$\ell$ likelihoods.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Ground-based CMB experiment (ACT DR4) compared against `PR4_12.6`.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Ground-based CMB experiment compared against `PR4_12.6` in TE and EE.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used for theoretical CMB spectra.[^raw]
- [Cobaya](../entities/cobaya.md) — Bayesian sampling framework hosting the public PR3 and PR4 CamSpec likelihoods.[^raw]
- [GetDist](../entities/getdist.md) — Posterior analysis and plotting package.[^raw]
- [HEALPix](../entities/healpix.md) — Spherical pixelization scheme used for Planck maps and masks.[^raw]

## Concepts Covered
- **CMB Angular Power Spectra** (`concepts/cmb-power-spectra`, candidate) — High-$\ell$ TT, TE, and EE power spectra from Planck PR4.[^raw]
- **Pseudo-C_ell Estimator** (`concepts/pseudo-cl`, candidate) — Mode-coupling deconvolution on masked skies (`mask80` plus point-source masks).[^raw]
- **Spectral Dust Cleaning** (`concepts/dust-cleaning`, candidate) — Power-spectrum-level galactic dust removal using 353 and 545 GHz templates.[^raw]
- **Temperature-to-Polarization Leakage** (`concepts/temperature-to-polarization-leakage`, candidate) — Beam-mismatch and ADCNL TP leakage modeling and triplet consistency tests.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Data-split noise estimation and pixel/spectrum covariance modeling.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing smoothing of acoustic peaks parameterized by $A_L$.[^raw]
- **LCDM Extensions (Omega_k, A_L)** (`concepts/lcdm-extensions`, candidate) — Single-parameter extensions beyond flat $\Lambda\mathrm{CDM}$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation from high-$\ell$ and low-$\ell$ CMB likelihoods.[^raw]

## Limitations & Caveats
- The 100 GHz channel is omitted from the TT likelihood because CO and synchrotron emission are not accurately captured by the simple foreground model and 100 GHz is noisier at high multipoles.[^raw]
- The **NPIPE** (`entities/npipe`, candidate) low-$\ell$ EE polarization transfer function (induced by the polarization template prior during destriping) is neglected because the CamSpec likelihoods only use $\ell \ge 30$.[^raw]
- Polarization calibration factors $c_k$ are fit against a fixed $\Lambda\mathrm{CDM}$ theory spectrum to avoid noise-driven instability; any resulting overall multiplicative bias is absorbed into the likelihood's $c_\mathrm{TE}$ and $c_\mathrm{EE}$ nuisance parameters.[^raw]
- Comparisons with [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR4 are affected by ACT's prior calibration to PR3 temperature spectra, and further map-based relative calibration work would be required for a fully quantitative comparison.[^raw]

## Key Figures
- `map_spectrum_npipe12_5.pdf` — Comparison of NPIPE 12.6 EE calibration factors $c_{ij}$ measured directly from EE spectra against predictions from triplets of TE spectra.[^raw]
- `leakage2.pdf` — Temperature-to-polarization leakage diagnostic plot.[^raw]
- `corrnoise_143x217_all_1col.pdf` — Correlated noise check for $143\times 217$ data splits.[^raw]
- `corrnoise_app_100all.pdf` — Appendix correlated noise diagnostic for 100 GHz splits.[^raw]
- `corrnoise_app_143217all.pdf` — Appendix correlated noise diagnostic for 143 and 217 GHz splits.[^raw]
- `fig5_1_npipe_undeconvolved_infill_1col.pdf` — Undeconvolved NPIPE spectrum/infill comparison figure.[^raw]
- `npipe_TT_spec_residual_TTTEEE_fgsub.pdf` — Foreground-subtracted NPIPE TT power spectrum residuals for the TTTEEE fit.[^raw]
- `npipe_TTcoadd_spec_residual_TT_fgsub.pdf` — Foreground-subtracted coadded NPIPE TT power spectrum residuals.[^raw]
- `npipe_ee_spec_residual_TTTEEE_fgsub.pdf` — Foreground-subtracted NPIPE EE power spectrum residuals for the TTTEEE fit.[^raw]
- `npipe_rd12_EE_residual_b61.pdf` — NPIPE EE power spectrum residuals.[^raw]
- `NP126_TT_TE_EE_triangle_thetastar.pdf` — Triangle contour plot comparing TT, TE, and EE constraints including $\theta_*$ for `PR4_12.6`.[^raw]
- `NPIPE12_5_cutTE_TTTEEE_vs_CamSpec_12_6_TTTEEE_vs_plikTTTEEE_vs_hillipop_thetastar.pdf` — Parameter comparison across `NPIPE12_5`, `CamSpec 12.6`, `Plik`, and `HiLLiPoP` including $\theta_*$.[^raw]
- `npipe_act_TT_thNPTT.pdf` — `PR4_12.6` and ACT DR4 TT power spectra and residuals relative to the best-fit `PR4_12.6` TT model.[^raw]
- `npipe_act_spt_TE_thNPTE.pdf` — `PR4_12.6`, ACT DR4, and SPT-3G TE power spectra and residuals relative to the best-fit `PR4_12.6` TE model.[^raw]
- `npipe_act_spt_EE_thNPEE.pdf` — `PR4_12.6`, ACT DR4, and SPT-3G EE power spectra and residuals relative to the best-fit `PR4_12.6` EE model.[^raw]

[^raw]: Rosenberg, Erik (2022). "CMB power spectra and cosmological parameters from Planck PR4 with CamSpec." 2022MNRAS.517.4620R.
