---
type: Source
title: "Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator"
description: "Introduces a hybrid velocity-reconstruction stacking estimator that interpolates BOSS spectroscopic velocities onto denser DES photometric galaxies to detect the kSZ effect in ACT DR5 maps at 4.8σ and jointly constrain halo gas density and temperature with tSZ."
tags: ["cosmology", "ksz-effect", "tsz-effect"]
aliases: ["2023PhRvD.108b3516M", "2305.06792"]
bibcode: "2023PhRvD.108b3516M"
arxiv: "2305.06792"
doi: "10.1103/PhysRevD.108.023516"
year: 2023
first_author: "Mallaby-Kay, M."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.108b3516M"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.108b3516M"
    title: "Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator"
    author: "human:mallaby-kay"
    last_modified: "2023-01-01T00:00:00Z"
---

# Mallaby-Kay (2023): Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator

## Summary
This paper presents a hybrid estimator for measuring the kinematic Sunyaev-Zel'dovich (kSZ) effect by combining cosmic microwave background (CMB) temperature anisotropy maps with both spectroscopic and photometric optical galaxy surveys.[^raw] The method constructs a 3D velocity field from a spectroscopic catalog (which provides precise redshifts) and interpolates that velocity field onto the positions of galaxies in a denser photometric catalog, then applies aperture photometry (AP) filters to the CMB maps at the photometric galaxy locations weighted by the reconstructed line-of-sight velocities.[^raw]

Using $1000\ \mathrm{deg}^2$ of overlap between Atacama Cosmology Telescope (ACT) Data Release 5 (DR5) maps, the first three years of Dark Energy Survey (DES) data (`redMaGiC` galaxies), and Baryon Oscillation Spectroscopic Survey (BOSS) Data Release 12, the authors detect the kSZ signal at $4.8\sigma$ and reject the null (no-kSZ) hypothesis at $5.1\sigma$.[^raw] By combining the hybrid kSZ measurement with a complementary thermal Sunyaev-Zel'dovich (tSZ) measurement and fitting generalized Navarro-Frenk-White (GNFW) models, the study simultaneously constrains the free-electron density, pressure, and temperature profiles of the photometrically selected galaxy halos.[^raw]

## Key Claims & Measurements
- **kSZ detection and null rejection:** Over $1000\ \mathrm{deg}^2$ of ACT DR5 $\times$ DES Y3 $\times$ BOSS DR12 overlap (using $51{,}000$ spectroscopic objects for velocity reconstruction and $256{,}000$ photometric objects for stacking), the hybrid estimator detects the kSZ signal at $4.8\sigma$ and rejects the null hypothesis at $5.1\sigma$.[^raw]
- **Per-object efficiency:** The $5.1\sigma$ null rejection corresponds to $2.0\sigma$ per $100{,}000$ photometric objects (with a spectroscopic velocity-field tracer at $1/5^{\mathrm{th}}$ the density of the photometric catalog), compared to $2.1\sigma$ per $100{,}000$ objects in the purely spectroscopic ACT $\times$ BOSS analysis of Schaan et al. (2021) (S21, which achieved $6.5\sigma$ null rejection and $7.9\sigma$ best-fit SNR over $4000\ \mathrm{deg}^2$ and $311{,}000$ objects).[^raw]
- **tSZ model fit:** The best-fit GNFW model to the tSZ profile achieves a signal-to-noise ratio of $\sqrt{\chi^2_{\rm null} - \chi^2_{\rm best-fit}} = 16.2$.[^raw]
- **Marginalized GNFW tSZ pressure constraints:** Using priors $P_0 \in [0.1, 30]$, $\alpha_t \in [0.1, 2]$, $\beta_t \in [1, 10]$, and $\mathrm{A}_{P2H} \in [0, 5]$, MCMC sampling yields $P_0 = 2.0^{+11.0}_{-1.0}$, $\alpha_t = 0.9^{+0.6}_{-0.4}$, $\beta_t = 4.0^{+3.0}_{-2.0}$, and $\mathrm{A}_{P2H} = 0.1 \pm 0.1$.[^raw]
- **Extended gas and electron temperature:** Both the data and GNFW-based model indicate an extended gas profile whose mean temperature is close to the virial temperature expected for halos of this size, with the aperture-photometry-filtered electron temperature profile decreasing at larger radii and dropping below the virial temperature beyond the virial radius (all data points lie within $1\sigma$ of the model, with a slight preference for higher temperature/Compton-$y$ in central bins at $3\text{'}$–$4.5\text{'}$).[^raw]
- **Future survey forecasts:** Combining future surveys such as DESI ($\sim 2000\ \mathrm{objects}/\mathrm{deg}^2$, $30\ \mathrm{million}$ galaxies) and Rubin/LSST ($\sim 650{,}000\ \mathrm{objects}/\mathrm{deg}^2$, $20\ \mathrm{billion}$ galaxies) over $\sim 6{,}000\ \mathrm{deg}^2$ (Simons Observatory) or $\sim 7{,}000\ \mathrm{deg}^2$ (CMB-S4) is projected to yield substantial signal-to-noise gains over spectroscopic-only analyses.[^raw]

## Key Equations & Formalism
- **Model signal-to-noise ratio (tSZ GNFW fit):**
  $$\mathrm{SNR} = \sqrt{\chi^2_{\rm null} - \chi^2_{\rm best-fit}} = 16.2$$
  where $\chi^2_{\rm null}$ is the chi-squared of the null (zero-signal) hypothesis and $\chi^2_{\rm best-fit}$ is the chi-squared of the maximum-likelihood GNFW pressure model.[^raw]
- **Physical scaling of SZ observables (qualitative formalism stated in text):** The kSZ surface brightness scales linearly with free-electron density and coherent line-of-sight bulk velocity (unlike X-ray surface brightness, which scales as density squared), whereas the tSZ effect scales with the product of electron temperature and density (Compton-$y$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_0$ | GNFW pressure profile normalization | dimensionless |
| $\alpha_t$ | GNFW pressure profile intermediate slope parameter | dimensionless |
| $\beta_t$ | GNFW pressure profile outer slope parameter | dimensionless |
| $\mathrm{A}_{P2H}$ | Two-halo pressure profile amplitude | dimensionless |
| $y$ | Compton-$y$ parameter (tSZ amplitude) | dimensionless |
| $\chi^2_{\rm null}$ | Chi-squared statistic under the null hypothesis | dimensionless |
| $\chi^2_{\rm best-fit}$ | Chi-squared statistic for the best-fit model | dimensionless |
| $\sigma$ | Statistical detection or null-rejection significance | standard deviations |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT DR5 CMB temperature maps (including data through 2018, at 90 and 150 GHz) used for aperture photometry stacking.[^raw]
- [DES Year 3](../entities/des-y3.md) — First three years of [Dark Energy Survey (DES)](../entities/des.md) photometric data, specifically $256{,}000$ [redMaGiC](../entities/redmagic.md) galaxies over the $1000\ \mathrm{deg}^2$ overlap.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — BOSS DR12 spectroscopic catalog ($51{,}000$ objects in the overlap region) used to reconstruct the 3D velocity field.[^raw]
- [emcee](../entities/emcee.md) — MCMC sampler used to obtain posterior constraints on GNFW profile parameters.[^raw]
- **Mop-c-GT** (`entities/mop-c-gt`, candidate) — Publicly available SZ profile modeling package used in the analysis.[^raw]
- **pixell** (`entities/pixell`, candidate) — Rectangular-pixel map manipulation library used for ACT map processing.[^raw]
- [Astropy](../entities/astropy.md) and [HEALPix](../entities/healpix.md) — Core astronomical and spherical-pixelization libraries used in the pipeline.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary CMB experiment (DR5 maps).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) and [DES Year 3](../entities/des-y3.md) — Primary photometric galaxy survey.[^raw]
- [redMaGiC](../entities/redmagic.md) — Photometrically selected luminous red galaxy sample from DES.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster catalog referenced via prior SPT $\times$ DES pairwise kSZ work.[^raw]
- [BOSS / eBOSS](../entities/boss.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic survey providing DR12 velocity reconstruction and prior SDSS kSZ studies.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md), [WMAP](../entities/wmap.md), and [WISE](../entities/wise.md) — Datasets used in prior projected-field and pairwise kSZ measurements.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — CMB survey used in prior photometric pairwise kSZ measurements with DES.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Simons Observatory (SO)](../entities/simons-observatory.md), and [CMB-S4](../entities/cmb-s4.md) — Future surveys forecast for high-SNR hybrid kSZ measurements.[^raw]

## Concepts Covered
- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — Primary observable measured via the new hybrid velocity-reconstruction stacking estimator.[^raw]
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/tsz-effect`, candidate) — Complementary Compton-$y$ measurement used to constrain electron pressure and temperature.[^raw]
- **Velocity Reconstruction** (`concepts/velocity-reconstruction`, candidate) — Continuity-equation reconstruction of line-of-sight velocities from BOSS DR12 interpolated onto DES photometric positions.[^raw]
- **GNFW Pressure Profile** (`concepts/gnfw-pressure-profile`, candidate) — Parametric profile fitted to the tSZ signal to constrain $P_0$, $\alpha_t$, $\beta_t$, and $\mathrm{A}_{P2H}$.[^raw]
- **Missing Baryon Problem** (`concepts/missing-baryon-problem`, candidate) — Motivation for probing low-density ionized gas beyond halo virial radii.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Galaxy evolution and feedback mechanisms tested by extended SZ gas density and pressure profiles.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Broader cosmological and halo-thermodynamics context.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation for GNFW profile constraints.[^raw]

## Limitations & Caveats
- The modeled electron temperature profile is aperture-photometry filtered and should be interpreted as an integrated profile rather than a direct 3D radial temperature profile (the underlying radial temperature profile must drop off more steeply than the filtered profile).[^raw]
- Because photometric surveys typically observe less massive objects than spectroscopic samples and the kSZ signal scales with halo mass, future SNR forecasts cannot be scaled purely by object count without accounting for mass distributions.[^raw]
- A precise, direct comparison of the inferred density and pressure profiles against simulations or Amodeo et al. (2021) (A21) requires selecting a simulated sample representative of the DES `redMaGiC` catalog, which is left to future work.[^raw]
- The accuracy of the hybrid estimator depends on the quality of the spectroscopic velocity reconstruction, which relies on evolving reconstruction methodologies.[^raw]

## Key Figures
- `overlap.pdf` — Sky footprint overlap between the ACT DR5, DES Y3, and BOSS DR12 surveys.[^raw]
- `surveyhist.pdf` — Redshift or property distributions comparing the survey galaxy samples.[^raw]
- `BOSSCMASSVelocityreconstruction.pdf` — Reconstructed velocity field from the BOSS CMASS spectroscopic sample.[^raw]
- `Correlation.pdf` — Correlation structure of the stacked SZ measurements.[^raw]
- `Full_ksz.pdf` — Combined kSZ profile measurement from the hybrid estimator.[^raw]
- `ksz_90_model.pdf` — GNFW model fit to the 90 GHz kSZ profile.[^raw]
- `ksz_150_model.pdf` — GNFW model fit to the 150 GHz kSZ profile.[^raw]
- `ksz_90_150_norcor.pdf` — Uncorrelated or joint 90 and 150 GHz kSZ profile comparison.[^raw]
- `90_150_post.pdf` — Posterior parameter distributions from the 90 and 150 GHz kSZ fits.[^raw]
- `tsz.pdf` — Measured tSZ (Compton-$y$) stacked profile.[^raw]
- `tsz_model.pdf` — Best-fit GNFW model and $1\sigma$ posterior band for the tSZ profile in Compton-$y$ and $150\ \mathrm{GHz}$ temperature units ($\mathrm{SNR} = 16.2$).[^raw]
- `tszlike.pdf` — Posterior likelihood contours for the GNFW tSZ pressure parameters.[^raw]
- `electron_temp.pdf` — Modeled aperture-photometry-filtered electron temperature profile compared against the data, dropping below the virial temperature beyond the virial radius.[^raw]
- `full_suite_nulls.pdf` — Suite of null tests validating the hybrid kSZ estimator.[^raw]
- `prob.pdf` — Probability distribution or p-value summary from the statistical/null analysis.[^raw]

[^raw]: Mallaby-Kay, M. (2023). "Kinematic Sunyaev-Zel'dovich effect with ACT, DES, and BOSS: A novel hybrid estimator." 2023PhRvD.108b3516M.
