---
type: Source
title: "Mass dependence of halo baryon fractions from the kinetic Sunyaev-Zeldovich effect"
description: "Constrains the halo mass dependence of the gas baryon fraction and radial gas profile by stacking ACT 220 GHz CMB maps around DESI Legacy Survey galaxy groups with reconstructed peculiar velocities."
tags: ["cluster-cosmology", "ksz-effect", "baryonic-feedback"]
aliases: ["2026MNRAS.551g1619R", "2510.12553"]
bibcode: "2026MNRAS.551g1619R"
arxiv: "2510.12553"
doi: "10.48550/arXiv.2510.12553"
year: 2026
first_author: "Roper, Finn A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.551g1619R"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.551g1619R"
    title: "Mass dependence of halo baryon fractions from the kinetic Sunyaev-Zeldovich effect"
    author: "human:roper"
    last_modified: "2026-01-01T00:00:00Z"
---

# Roper (2026): Mass dependence of halo baryon fractions from the kinetic Sunyaev-Zeldovich effect

## Summary

This paper detects the kinetic Sunyaev--Zeldovich (kSZ) imprint of peculiar motions of galaxy groups and clusters by stacking Atacama Cosmology Telescope (ACT) Data Release 6 cosmic microwave background (CMB) temperature maps at 220 GHz around galaxy groups from the DESI Legacy Imaging Survey (DESI-LS) DR9 catalogue.[^raw] To avoid signal cancellation from opposite line-of-sight velocities, the authors perform peculiar velocity reconstruction on the photometric redshift group catalogue, separating approaching and receding systems.[^raw]

To interpret the stacked measurements, the authors construct a forward model using an all-sky halo light-cone catalogue from the **AbacusSummit** simulation suite, incorporating photometric redshift errors, redshift-space distortions, and survey masks to produce synthetic kSZ template skies.[^raw] Comparing the observed stacks against these templates reveals significant mass dependence in the halo baryon fraction within the virial radius: massive groups are consistent with the universal baryon fraction, whereas low-mass groups are substantially depleted, consistent with an extended gas profile driven by energetic baryonic feedback.[^raw]

## Key Claims & Measurements

- **Low-mass halo baryon depletion:** Within the virial radius, low-mass groups ($10^{12.5} \lesssim M / h^{-1}\mathrm{M}_\odot \lesssim 10^{14}$) have a gas fraction depleted to $0.38 \pm 0.11$ times the universal baryon fraction ($\Omega_\mathrm{b}/\Omega_\mathrm{m} = 0.1574$ in the assumed flat $\Lambda$CDM cosmology), whereas massive groups are consistent with the universal value.[^raw]
- **Weighting dependence of stacked kSZ signal:** Giving equal weight to all groups yields a signal dominated by abundant low-mass haloes (average mass $\sim 10^{13.7}\,h^{-1}\mathrm{M}_\odot$) with an amplitude below the universal baryon fraction expectation, while weighting by line-of-sight momentum shifts the average mass to $\sim 10^{14.5}\,h^{-1}\mathrm{M}_\odot$ and matches the universal baryon fraction template.[^raw]
- **Extended gas distribution:** The low virial baryon fraction in low-mass haloes is consistent with an extended gas profile in which the total baryon content reaches the universal value well beyond the virial radius.[^raw]
- **DESI-LS DR9 group sample:** From 91,739,237 groups in the full DR9 catalogue (covering $8601\,\mathrm{deg}^2$ in NGC and $9622\,\mathrm{deg}^2$ in SGC), cuts of $0.1 < z < 0.9$ and $M > 10^{12.5}\,h^{-1}\mathrm{M}_\odot$ yield 19,648,383 groups, and further post-reconstruction masking leaves 17,308,806 groups.[^raw]
- **CIB and miscentring robustness:** Cosmic infrared background (CIB) effects are found to be subdominant to the kSZ signal in the 220 GHz ACT channel.[^raw] Miscentring alone cannot explain the high fitted profile extent parameter $\alpha$ in low-mass haloes because even with $f_\mathrm{mis} = 1$ it would require $\sigma_\mathrm{mis} > 1.2\,h^{-1}\mathrm{Mpc}$ (over four times the mean DESI-LS halo radius), and measured $f_\mathrm{gas}$ remains within 10 per cent of its true value for $f_\mathrm{mis} = 1$ and $\sigma_\mathrm{mis} < 1.2\,h^{-1}\mathrm{Mpc}$.[^raw]

## Key Equations & Formalism

- **Halo gas mass fraction:**
  $$f_\mathrm{gas}(M_\mathrm{total}) \equiv M_\mathrm{gas} / M_\mathrm{total}$$
  where $M_\mathrm{gas}$ is the gas mass and $M_\mathrm{total}$ is the total halo mass.[^raw]
- **Line-of-sight kSZ temperature perturbation (non-relativistic limit):**
  $$\delta T_\mathrm{kSZ}(\hat{\bm{r}}) = - T_0\, \sigma_\mathrm{T} \int n_\mathrm{e} \left( \frac{\bm{v}}{c} \cdot \hat{\bm{r}} \right) \mathrm{d}r$$
  where $T_0$ is the present-day mean CMB temperature, $\sigma_\mathrm{T}$ is the Thomson scattering cross-section, $n_\mathrm{e}$ is the proper free electron number density, $\bm{v}$ is the bulk electron peculiar velocity, $\hat{\bm{r}}$ is the line-of-sight unit vector, and $c$ is the speed of light.[^raw]
- **Projected kSZ temperature perturbation:**
  $$\delta T_\mathrm{kSZ}(\bm{\theta}) = - T_0 \, \tau(\bm{\theta}) \frac{v_\parallel}{c}$$
  where $\tau(\bm{\theta}) = \sigma_\mathrm{T} \int n_\mathrm{e} \, \mathrm{d}r$ is the optical depth at sky position $\bm{\theta}$ and $v_\parallel = \bm{v} \cdot \hat{\bm{r}}$ is the line-of-sight peculiar velocity.[^raw]
- **Late-time clustering amplitude parameter:**
  $$S_8 \equiv (\Omega_\mathrm{m}/0.3)^{0.5}\sigma_8$$
  where $\Omega_\mathrm{m}$ is the matter density parameter and $\sigma_8$ is the amplitude of linear matter fluctuations on $8\,h^{-1}\mathrm{Mpc}$ scales.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_\mathrm{gas}$ | Halo gas mass fraction ($M_\mathrm{gas} / M_\mathrm{total}$) | dimensionless |
| $M_\mathrm{total}$ | Total halo mass | $h^{-1}\mathrm{M}_\odot$ |
| $\delta T_\mathrm{kSZ}$ | Kinetic Sunyaev--Zeldovich CMB temperature perturbation | $\mu\mathrm{K}$ |
| $T_0$ | Present-day mean CMB temperature | K |
| $\sigma_\mathrm{T}$ | Thomson scattering cross-section | $\mathrm{cm}^2$ |
| $n_\mathrm{e}$ | Free electron number density | $\mathrm{cm}^{-3}$ (proper) |
| $v_\parallel$ | Line-of-sight bulk electron peculiar velocity ($\bm{v} \cdot \hat{\bm{r}}$) | $\mathrm{km\,s}^{-1}$ |
| $\tau(\bm{\theta})$ | Line-of-sight electron optical depth | dimensionless |
| $S_8$ | Clustering amplitude parameter ($(\Omega_\mathrm{m}/0.3)^{0.5}\sigma_8$) | dimensionless |
| $\alpha$ | Fitted gas profile extent / broadening parameter | dimensionless |
| $\sigma_\mathrm{mis}$ | Rayleigh miscentring scale amplitude | $h^{-1}\mathrm{Mpc}$ |
| $f_\mathrm{mis}$ | Fraction of miscentred haloes | dimensionless |

## Data, Mocks & Tools Used

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6.02 coadded ACT + *Planck* 220 GHz CMB temperature map ($1\,\mathrm{arcmin}$ beam, $\sim 19\,000\,\mathrm{deg}^2$).[^raw]
- [Planck Collaboration](../entities/planck.md) — PR2 HFI Galactic plane and point-source masks (masking $\sim 40$ per cent of the sky), low-$\ell$ CMB coadd contribution, and fiducial flat $\Lambda$CDM cosmological parameters ($H_0 = 67.66\,\mathrm{km\,s}^{-1}\,\mathrm{Mpc}^{-1}$, $\Omega_\mathrm{b}/\Omega_\mathrm{m} = 0.1574$).[^raw]
- **DESI Legacy Imaging Survey** (`entities/desi-legacy-survey`, candidate) — DR9 galaxy group catalogue (18,000 $\mathrm{deg}^2$ $grz$ + WISE 3--5 $\mu\mathrm{m}$ photometry) used for group positions, photometric redshifts, and abundance-matched halo masses.[^raw]
- [AbacusSummit](../entities/abacussummit.md) — `AbacusSummit_huge_c000_ph201` $N$-body simulation ($7600\,h^{-1}\mathrm{Mpc}$ box, $8640^3$ particles) all-sky halo light-cone mock catalogue used for forward modelling.[^raw]
- **CompaSO** (`entities/compaso`, candidate) — Spherical-overdensity halo finder ($\Delta_\mathrm{b} = 200$ haloes, $\Delta_\mathrm{b} = 800$ subhaloes) used to construct the **AbacusSummit** halo catalogue.[^raw]
- **HEALPix / healpy** (`entities/healpy`, candidate) — Spherical pixelization and map analysis tools used to process CMB maps and kSZ templates.[^raw]

## Entities Mentioned

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary 220 GHz CMB map dataset.[^raw]
- [Planck Collaboration](../entities/planck.md) — Fiducial cosmology, low-$\ell$ CMB data, and foreground masks.[^raw]
- [DESI](../entities/desi.md) — Spectroscopic survey supported by DESI-LS target selection and future kSZ improvements.[^raw]
- [DECaLS](../entities/decals.md) — Imaging component of the DESI Legacy Surveys using [DECam](../entities/decam.md).[^raw]
- [WISE](../entities/wise.md) — 3--5 $\mu\mathrm{m}$ infrared photometry combined with optical $grz$ bands in DESI-LS.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Referenced for $S_8$ weak-lensing and miscentring comparisons.[^raw]
- [KiDS](../entities/kids.md) — Referenced for $S_8$ weak-lensing constraints.[^raw]
- [SDSS](../entities/sdss.md) — Referenced for miscentring priors and [BOSS](../entities/boss.md) kSZ+WL analyses.[^raw]
- [HSC](../entities/hsc.md) — Referenced for weak-lensing mass calibration of [XMM-Newton](../entities/xmm-newton.md) X-ray clusters and miscentring priors.[^raw]
- [eROSITA](../entities/erosita.md) — Referenced for eFEDS X-ray low-mass halo gas fraction measurements.[^raw]
- [IllustrisTNG](../entities/illustristng.md), [BAHAMAS](../entities/bahamas.md), [EAGLE](../entities/eagle.md), and [SIMBA](../entities/simba.md) — Hydrodynamic simulations cited for feedback-driven baryon expulsion in low-mass haloes.[^raw]

## Concepts Covered

- **Kinetic Sunyaev-Zeldovich Effect** (`concepts/kinetic-sunyaev-zeldovich-effect`, candidate) — Core observable used to probe free electron density and bulk peculiar velocity.[^raw]
- **Thermal Sunyaev-Zeldovich Effect** (`concepts/thermal-sunyaev-zeldovich-effect`, candidate) — Contaminant minimized by choosing the 220 GHz band near the 217 GHz tSZ null.[^raw]
- **Halo Baryon Fraction** (`concepts/halo-baryon-fraction`, candidate) — Primary physical quantity ($f_\mathrm{gas}(M_\mathrm{total})$) constrained as a function of halo mass.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Physical mechanism invoked to explain baryon depletion within the virial radius of low-mass haloes.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Cosmological context motivated by baryon redistribution suppressing small-scale matter clustering.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — DESI-LS photo-$z$ precision ($\sim 0.02$) and its impact on velocity reconstruction and mock tailoring.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Included in the **AbacusSummit** forward model for velocity reconstruction.[^raw]
- **Velocity Reconstruction** (`concepts/velocity-reconstruction`, candidate) — Used to separate approaching and receding groups to avoid kSZ stack cancellation.[^raw]
- [Miscentering](../concepts/miscentering.md) — Tested via Rayleigh offsets ($\sigma_\mathrm{mis}$, $f_\mathrm{mis}$) and ruled out as the sole cause of extended low-mass profiles.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used to compare and match the DESI-LS group catalogue with **AbacusSummit** mocks.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Referenced in validation of the **AbacusSummit** light-cone catalogue.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Referenced in validation cross-power spectra of the **AbacusSummit** light-cone.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Contrasted with gas-phase measurements as traditional galaxy formation constraints.[^raw]
- **Cosmic Infrared Background** (`concepts/cosmic-infrared-background`, candidate) — Extragalactic foreground tested at 220 GHz and found to be subdominant.[^raw]

## Limitations & Caveats

- **Diffuse outer baryons:** The kSZ measurements cannot directly determine the total baryon content of haloes because diffuse baryons lying well beyond the virial radius are difficult to detect, making it harder to robustly measure the full radial baryon profile as a function of halo mass.[^raw]
- **Group mass uncertainties:** Abundance-matched halo masses in the DESI-LS DR9 catalogue carry uncertainties of $\sim 0.2\,\mathrm{dex}$ for $M \gtrsim 10^{13.5}\,h^{-1}\mathrm{M}_\odot$ and $\sim 0.4\,\mathrm{dex}$ at lower masses.[^raw]
- **Photometric redshift and membership errors:** Photo-$z$ uncertainties ($\sim 0.02$) degrade radial velocity reconstruction and can affect group membership in low-mass systems, requiring forward modelling in the mock templates.[^raw]
- **Residual foregrounds at 220 GHz:** Although 220 GHz is near the 217 GHz tSZ null, finite bandpass width and electron temperature effects leave residual tSZ, and Doppler-shifted CIB contamination must be accounted for.[^raw]

## Key Figures

- `hists_margs_wbar.pdf` — Two-dimensional and marginalized distributions of photometric redshift and halo mass for the full and cut ($0.1 < z < 0.9$, $M > 10^{12.5}\,h^{-1}\mathrm{M}_\odot$) DESI-LS DR9 group catalogues.[^raw]
- `diag.pdf` — Reconstructed grid line-of-sight velocities versus true grid line-of-sight velocities for the **AbacusSummit** halo catalogue with RSDs and photo-$z$ errors applied.[^raw]
- `alphas_vis_with_beam.pdf` — Additional figure in raw directory (caption not present in provided excerpt).[^raw]
- `colours.pdf` — Additional figure in raw directory (caption not present in provided excerpt).[^raw]
- `fgas_M_werrorbars.pdf` — Additional figure in raw directory (caption not present in provided excerpt).[^raw]
- `horizontal_main_wsig_blurred.pdf` — Additional figure in raw directory (caption not present in provided excerpt).[^raw]
- `main_curves_wlegend.pdf` — Additional figure in raw directory (caption not present in provided excerpt).[^raw]
- `muliple_curves_with_stacks_wlegend.pdf` — Additional figure in raw directory (caption not present in provided excerpt).[^raw]

[^raw]: Roper, Finn A. (2026). "Mass dependence of halo baryon fractions from the kinetic Sunyaev-Zeldovich effect." 2026MNRAS.551g1619R.
