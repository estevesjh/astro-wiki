---
type: Source
title: "KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear"
description: "Simulation-based inference cosmological analysis of KiDS-1000 cosmic shear pseudo-angular power spectra using log-normal forward simulations with variable depth and anisotropic PSF shear biases."
tags: ["weak-lensing", "cosmic-shear", "simulation-based-inference"]
aliases: ["2025A&A...694A.223V", "2404.15402"]
bibcode: "2025A&A...694A.223V"
arxiv: "2404.15402"
doi: "10.1051/0004-6361/202450487"
year: 2025
first_author: "von Wietersheim-Kramsta, Maximilian"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...694A.223V"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...694A.223V"
    title: "KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear"
    author: "human:von-wietersheim-kramsta"
    last_modified: "2025-01-01T00:00:00Z"
---

# von Wietersheim-Kramsta (2025): KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear

## Summary
This paper presents `KiDS-SBI`, a simulation-based inference (SBI) cosmological analysis of cosmic shear two-point statistics (pseudo-$C_\ell$ angular power spectra) from the fourth data release of the ESO Kilo-Degree Survey (KiDS-1000), covering an effective shape-measurement area of $773.3\ \mathrm{deg}^2$ across five tomographic bins.[^raw] The forward model uses `Levin`'s method for non-Limber projections of the matter power spectrum and generates log-normal random matter fields on the curved sky for arbitrary flat $\Lambda$CDM cosmologies, incorporating field-level intrinsic alignments, effective baryonic feedback prescriptions, shear measurement and photometric redshift calibration uncertainties, and angular anisotropies from variable survey depth and point spread function (PSF) variations.[^raw]

Using density estimation likelihood-free inference (DELFI) with ensembles of neural density estimators and active learning across $18{,}000$ forward-simulated realisations, the authors infer a 12-dimensional posterior over cosmological and astrophysical parameters without assuming an explicit Gaussian likelihood.[^raw] They find that the learnt likelihood is approximately Gaussian at a fixed cosmology, but the cosmology dependence of the covariance—driven by cosmic variance scaling with $S_8$—widens the $S_8$ uncertainty by $\sim 10\%$ compared to a fixed-covariance Gaussian likelihood analysis.[^raw] Under their anisotropic systematics model, they obtain $S_8 = 0.731 \pm 0.033$ ($68\%$), with a posterior predictive goodness-of-fit probability-to-exceed (PTE) of $0.42$, reinforcing a $2.9\sigma$ tension with *Planck* 2018 cosmic microwave background (CMB) constraints.[^raw]

## Key Claims & Measurements
- **Main $S_8$ constraint (anisotropic systematics model):** $S_8 \equiv \sigma_8 (\Omega_{\mathrm{m}} / 0.3)^{0.5} = 0.731 \pm 0.033$ ($68\%$ marginal mean and confidence interval) inferred from $18{,}000$ forward simulations in flat $\Lambda$CDM.[^raw]
- **Goodness-of-fit for SBI:** Using a Bayesian posterior predictive $\chi^2$ test based on Gelman et al. (1996), the anisotropic systematics forward model fits the KiDS-1000 data well at the maximum a posteriori (MAP) cosmology with a probability-to-exceed of $0.42$.[^raw]
- **Tension with early-Universe CMB:** The KiDS-SBI $S_8$ measurement is in $2.9\sigma$ tension with *Planck* 2018 TT,TE,EE+lowE CMB constraints, consistent with previous KiDS-1000 Gaussian-likelihood analyses ($3.0\sigma$ in Asgari et al. 2021; $2.8\sigma$ with variable depth in Loureiro et al. 2021; $3.1\sigma$ beyond $\Lambda$CDM in Tröster et al. 2021).[^raw]
- **Cosmology-dependent covariance impact:** At a fixed cosmology, the learnt likelihood is approximately Gaussian, but cosmic variance scaling with $S_8$ introduces measurable cosmology dependence in the covariance that increases the nominal $S_8$ uncertainty by $\sim 10\%$ relative to a fixed-covariance Gaussian likelihood.[^raw]
- **Impact of variable depth and anisotropic PSF shear bias:** Neglecting variable survey depth and anisotropic PSF shear-calibration residuals in the forward model (the standard isotropic systematics model) causes $S_8$ to be overestimated by $\sim 5\%$ ($0.9\sigma$ shift in the marginal $S_8$) and decreases the marginal $1\sigma$ confidence interval by $6\%$.[^raw]
- **Individual systematic contributions:** Comparing against Loureiro et al. (2021), variable depth alone shifts $S_8$ by approximately $0.38\sigma$, while PSF modelling residual variations account for approximately $0.36\sigma$, driven primarily by their impact on the uncertainty model rather than the mean shear signal (though the two effects are correlated via shared observational conditions such as seeing and telescope thermal effects).[^raw]
- **Model comparison:** While KiDS-1000 data are consistent with the anisotropic systematics model and both effects are independently measured in KiDS-1000, the Bayesian evidence shows no clear preference between the anisotropic and isotropic systematics models.[^raw]
- **KiDS-1000 survey properties:** Total nominal KiDS coverage is $\sim 1{,}350\ \mathrm{deg}^2$ across KiDS-North ($\mathrm{DEC} \approx 0^\circ$) and KiDS-South ($\mathrm{DEC} \approx -30^\circ$) with 9-band $ugriZYJHK_{\mathrm{s}}$ photometry (combined with VIKING), with DR4 (KiDS-1000) covering an effective shape-measurement area of $773.3\ \mathrm{deg}^2$ at a native OmegaCAM pixel scale of $0.213\ \mathrm{arcsec}$.[^raw]

## Key Equations & Formalism
- **Growth of structure parameter ($S_8$):**
  $$S_8 \equiv \sigma_8 \left(\frac{\Omega_{\mathrm{m}}}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the root-mean-square amplitude of the matter overdensity field at $8\ \mathrm{Mpc}\ h^{-1}$ and $\Omega_{\mathrm{m}}$ is the matter density parameter.[^raw]
- **Photometric-to-spectroscopic redshift mapping:**
  $$P(z|z_{\mathrm{ph}})$$
  where $z$ is the spectroscopic redshift and $z_{\mathrm{ph}}$ is the photometric redshift estimated via `BPZ` and calibrated with a self-organising map on a $99\%$ complete spectroscopic subsample.[^raw]
- *(Note: The detailed forward-model equations, non-Limber `Levin` projection integrals, and DELFI neural density estimation formulations appear in the truncated middle sections of the source text.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Growth of structure parameter, $\sigma_8 (\Omega_{\mathrm{m}} / 0.3)^{0.5}$ | dimensionless |
| $\sigma_8$ | RMS matter overdensity fluctuation amplitude at $8\ \mathrm{Mpc}\ h^{-1}$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Total matter density parameter | dimensionless |
| $\mathbf{d}$ | Observed or simulated cosmic shear summary data vector (pseudo-$C_\ell$) | dimensionless |
| $z$ | Spectroscopic / true redshift | dimensionless |
| $z_{\mathrm{ph}}$ | Maximum-posterior photometric redshift from `BPZ` | dimensionless |
| $\chi$ | Comoving radial distance | $\mathrm{Mpc}\ h^{-1}$ or $\mathrm{Mpc}$ (Planck 2018 cosmology) |
| $n(z)$ | Source galaxy redshift distribution per tomographic bin | $\mathrm{redshift}^{-1}$ |
| $w_i$ | `lensfit` inverse-variance shear weight for galaxy $i$ | dimensionless |
| $\chi^2$ | Chi-square goodness-of-fit statistic | dimensionless |

## Data, Mocks & Tools Used
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — KiDS-1000 (DR4) cosmic shear gold sample across $773.3\ \mathrm{deg}^2$ in five tomographic bins.[^raw]
- [VIKING](../entities/viking.md) — VISTA Kilo-degree Infrared Galaxy survey providing near-infrared $ZYJHK_{\mathrm{s}}$ bands combined with optical $ugri$ photometry.[^raw]
- **OmegaCAM** (`entities/omegacam`, candidate) — CCD mosaic camera on the **VLT Survey Telescope (VST)** (`entities/vst`, candidate) with $0.213\ \mathrm{arcsec}$ native pixel scale.[^raw]
- **Astro-WISE** (`entities/astro-wise`, candidate) and [Theli](../entities/theli.md) — Image processing pipelines for VST+VIKING photometry and $r$-band shear imaging, respectively.[^raw]
- [lensfit](../entities/lensfit.md) — Bayesian galaxy shape measurement code providing shear estimates and weights $w_i$.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift template-fitting code used to assign source galaxies to five tomographic bins.[^raw]
- **KiDS-SBI** (`entities/kids-sbi`, candidate) — Curved-sky log-normal forward-simulation and DELFI inference pipeline developed in this work.[^raw]
- **Levin** (`entities/levin`, candidate) — Integration module used for non-Limber projections of angular power spectra.[^raw]
- **DELFI** (`entities/delfi`, candidate) — Density estimation likelihood-free inference framework using ensembles of neural density estimators.[^raw]
- Scientific Python stack: `NumPy`, `SciPy`, `AstroPy`, `HealPy`, `GetDist`, `Jupyter Lab`, `numba`, and `Matplotlib`.[^raw]

## Entities Mentioned
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Primary weak-lensing survey analysed (KiDS-1000 DR4).[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) and [HSC-Y3](../entities/hsc-y3.md) — Stage-III weak lensing survey compared in $S_8$ consistency checks.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) and [DES Year 3](../entities/des-y3.md) — Stage-III weak lensing survey compared for $S_8$ and SBI methodology (Gatti et al. 2023; Jeffrey et al. 2024).[^raw]
- [Planck](../entities/planck.md) — Planck 2018 CMB TT,TE,EE+lowE constraint used as the early-Universe reference ($2.9\sigma$ tension in $S_8$) and fiducial cosmology for $\chi(z)$ mapping.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — Cluster abundance probe mentioned in the context of $S_8$ comparisons.[^raw]
- [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), and [Roman](../entities/roman.md) — Upcoming Stage-IV weak-lensing surveys motivated by this forward-modelling study.[^raw]
- [BPZ](../entities/bpz.md) — Photometric redshift estimation code for KiDS-1000.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing two-point statistics (pseudo-$C_\ell$ angular power spectra) in flat $\Lambda$CDM.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Late-Universe vs. early-Universe *Planck* CMB discrepancy in $S_8$, found at $2.9\sigma$ under SBI.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Simulation-based inference (SBI / DELFI) via neural likelihood estimation, active learning, and Bayesian posterior predictive goodness-of-fit ($\chi^2$ PTE).[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Cosmology-dependent covariance from cosmic variance scaling with $S_8$ and its $\sim 10\%$ widening of $S_8$ uncertainties.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Field-level intrinsic galaxy alignment prescriptions in the log-normal forward model.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Effective baryonic feedback prescriptions included in the forward model.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — SOM-calibrated $P(z|z_{\mathrm{ph}})$ redshift distributions and calibration uncertainties across five tomographic bins.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Anisotropic PSF residual shear biases and variable survey depth across the KiDS-1000 footprint.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Mentioned in introduction for $S_8$ comparisons with SRG/eROSITA and other cluster abundance studies.[^raw]

## Limitations & Caveats
- **Summary statistics restricted to two-point pseudo-$C_\ell$:** Higher-order or field-level cosmic shear statistics are left for future work so that results can be directly compared to standard Gaussian-likelihood KiDS-1000 analyses and log-normal matter field approximations remain accurate.[^raw]
- **Log-normal matter fields:** The forward model constructs log-normal random matter fields on the curved sky, which are primarily accurate for two-point statistics rather than strongly non-Gaussian higher-order statistics.[^raw]
- **Unmodelled `lensfit` weights:** `KiDS-SBI` does not explicitly model per-galaxy `lensfit` weights $w_i$ in the forward simulations (all galaxies are weighted equally by default), although weights are carried through when measuring summary statistics on the real data and calibrated via linear multiplicative shear bias per tomographic bin.[^raw]
- **Convergence and validation requirements:** Because the implicit likelihood is learned by neural density estimators rather than known analytically, extensive convergence and robustness tests are required to ensure the learned likelihood is unbiased.[^raw]
- **Single-probe scope:** The forward model currently includes only cosmic shear and does not yet incorporate galaxy clustering or galaxy-galaxy lensing (nor magnification bias, non-linear galaxy bias, or field-level baryonic feedback).[^raw]
- **Correlated systematics:** Variable depth and PSF shear variation residuals share common observational drivers (e.g., atmospheric seeing, telescope thermal effects), making it physically approximate to isolate their individual impacts.[^raw]

## Key Figures
- `kids_1000_footprint.pdf` — Spatial map of the KiDS-1000 footprint (Mollweide full-sky projection and zoomed-in Cartesian projections of KiDS-North and KiDS-South).[^raw]
- `kids_1000_binning.pdf` — Redshift distributions $n(z)$ of the five KiDS-1000 tomographic source galaxy bins as a function of redshift $z$ and comoving distance $\chi$, overlaid with spherical matter shell boundaries.[^raw]
- `gelman_map_goodness_of_fit_chi2.pdf` — Goodness-of-fit $\chi^2$ distribution based on Gelman et al. (1996) at the MAP cosmology.[^raw]
- `kids1000_north_level_map.pdf`, `kids1000_north_level_map_zoom.pdf`, `kids1000_south_level_map.pdf` — KiDS-1000 North and South survey depth/level maps (extracted figure files in raw directory).[^raw]
- `kids1000_north_psf_map.pdf`, `kids1000_south_psf_map.pdf` — KiDS-1000 North and South PSF maps (extracted figure files in raw directory).[^raw]
- `a1_bias.pdf`, `a2_bias.pdf`, `c1_bias.pdf`, `c2_bias.pdf`, `chi_a_var.pdf`, `data_nautilus_sbi_novd_vd_planck_4_params_5_models.pdf`, `data_nautilus_sbi_novd_vd_planck_7_params_5_models.pdf` — Additional extracted analysis figure files in raw directory.[^raw]

[^raw]: von Wietersheim-Kramsta, Maximilian (2025). "KiDS-SBI: Simulation-based inference analysis of KiDS-1000 cosmic shear." 2025A&A...694A.223V.
