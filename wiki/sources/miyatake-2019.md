---
type: Source
title: "Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey"
description: "Weak-lensing mass calibration of eight ACTPol SZ-selected clusters using Subaru HSC first-year data yields a hydrostatic mass bias of 1 - b = 0.74^{+0.13}_{-0.12}."
tags: ["cluster-cosmology", "weak-lensing", "sz-effect", "author-selection"]
author_selection: true
aliases: ["2019ApJ...875...63M", "1804.05873"]
bibcode: "2019ApJ...875...63M"
arxiv: "1804.05873"
doi: "10.48550/arXiv.1804.05873"
year: 2019
first_author: "Miyatake, Hironao"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...875...63M"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...875...63M"
    title: "Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey"
    author: "human:miyatake"
    last_modified: "2019-01-01T00:00:00Z"
---

# Miyatake (2019): Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey

## Summary
This paper presents weak-lensing mass measurements of eight galaxy clusters selected via their thermal Sunyaev-Zel'dovich (SZ) signal at 148 GHz from the Atacama Cosmology Telescope Polarimeter (ACTPol) two-season catalog, using first-year (S16A) imaging from the Hyper Suprime-Cam (HSC) Subaru Strategic Program (SSP).[^raw] The overlap between the ACTPol D6 field and the HSC Wide XMM field spans 33.8 square degrees before bright-star masking (29.5 square degrees for HSC source galaxies after masking), containing eight clusters with $\mathrm{SNR}_{2.4} > 5$ across $0.186 \leq z \leq 1.004$ and a source-weighted mean redshift of $\langle z_l \rangle = 0.43$.[^raw]

To infer the average weak-lensing mass $\langle M_{\rm WL} \rangle$ from the stacked lensing profile, the authors model the mass-observable scaling relation, halo mass function, and SZ selection function using three distinct mass profile models: an analytic Navarro-Frenk-White (NFW) profile, an N-body simulation-based Dark Emulator profile, and a cosmological hydrodynamic Baryonic Simulations profile.[^raw] Adopting a flat $\Lambda$CDM cosmology ($\Omega_m = 0.3$, $h = 0.7$) and converting $M_{\rm 200m}$ weak-lensing masses to $M_{\rm 500c}$ to match the Universal Pressure Profile (UPP) $M_{\rm SZ}$ convention, the authors measure the ratio of SZ-estimated mass to weak-lensing mass (the hydrostatic mass bias $1 - b = M_{\rm SZ}/M_{\rm WL}$) and compare it against previous ACT, *Planck*, and SPT calibrations as well as the *Planck* primary CMB + SZ cluster count expectation.[^raw]

## Key Claims & Measurements
- **Individual and stacked lensing signal-to-noise:** Individual cluster weak-lensing measurements across $0.186 \leq z \leq 1.004$ achieve $S/N$ between $2.2$ and $8.7$, with a combined stacked weak-lensing signal-to-noise of $11.1$.[^raw]
- **Sample completeness:** Above $\mathrm{SNR}_{2.4} > 5$ in the HSC S16A overlap, the ACTPol sample is 100% pure with complete spectroscopic redshift follow-up, and is 90% complete for $M_{\rm SZ} > 3.2 \times 10^{14}\,\mathrm{M}_\odot$ averaged over $0.2 < z < 1$ (compared to $M_{\rm SZ} > 4.5 \times 10^{14}\,\mathrm{M}_\odot$ over the full 987.5 deg$^2$ ACTPol field).[^raw]
- **Average weak-lensing masses ($\langle M_{\rm WL} \rangle$):** The three profile models yield $\langle M_{\rm WL} \rangle = 4.02^{+0.65}_{-0.61} \times 10^{14}\,\mathrm{M}_\odot$ (NFW), $3.89^{+0.61}_{-0.57} \times 10^{14}\,\mathrm{M}_\odot$ (Dark Emulator), and $3.55^{+0.63}_{-0.48} \times 10^{14}\,\mathrm{M}_\odot$ (Baryonic Simulations).[^raw]
- **Modeling and fitting systematics:** The 10% mass difference between the Dark Emulator and Baryonic Simulations models is interpreted as a systematic modeling uncertainty (smaller than the current statistical error), while using a single mass-bin fit instead of the full stacked model introduces a 3–7% bias in the inferred average mass.[^raw]
- **Hydrostatic mass bias ($1 - b$):** The authors obtain $1 - b = M_{\rm SZ}/M_{\rm WL} = 0.74^{+0.13}_{-0.12}$, consistent with previous ACT (CS82-ACT) and *Planck* weak-lensing mass calibrations (including WtG, CCCP, LoCuSS, CLASH, PSZ2LenS, and HSC-*Planck* after consistent Eddington bias corrections), and falling between the WtG ($0.688 \pm 0.072$) and CCCP ($0.780 \pm 0.092$) priors used in *Planck* 2015 cluster cosmology.[^raw]
- **Sample variance:** Randomly sampling halos from simulations that satisfy the selection function increases the diagonal of the $\langle \Delta\Sigma \rangle(R)$ covariance matrix by 20–30%.[^raw]

## Key Equations & Formalism
- **Hydrostatic mass bias parametrization:**
  $$1 - b = \frac{M_{\rm SZ}}{M_{\rm true}}$$
  where $M_{\rm SZ}$ is the SZ-estimated cluster mass (corresponding to $M^{\rm UPP}_{\rm 500c}$ from the Arnaud et al. 2010 Universal Pressure Profile and scaling relation) and $M_{\rm true}$ is the true cluster mass, taken in this work to be the weak-lensing mass $M_{\rm WL}$.[^raw] *(Note: Intermediate formalism sections between Section 2.3 and Section 4.3 are truncated in the provided source excerpt.)*

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $1-b$ | Hydrostatic mass bias ratio ($M_{\rm SZ}/M_{\rm true}$) | dimensionless |
| $M_{\rm SZ}$ | SZ-estimated cluster mass ($M^{\rm UPP}_{\rm 500c}$) | $\mathrm{M}_\odot$ |
| $M_{\rm WL}$ | Weak-lensing-estimated cluster mass | $\mathrm{M}_\odot$ |
| $M_{\rm 500c}$ | Mass enclosed within $R_{\rm 500c}$ ($500\times$ critical density) | $\mathrm{M}_\odot$ |
| $M_{\rm 200m}$ | Mass enclosed within $R_{\rm 200m}$ ($200\times$ mean matter density) | $\mathrm{M}_\odot$ |
| $\langle \Delta\Sigma \rangle(R)$ | Stacked weak-lensing excess surface mass density profile | $\mathrm{M}_\odot\,\mathrm{pc}^{-2}$ |
| $\mathrm{SNR}_{2.4}$ | Cluster SZ signal-to-noise in a $2.4\arcmin$-filtered map | dimensionless |
| $\langle z_l \rangle$ | Source-galaxy-weighted mean cluster redshift | dimensionless |
| $N_{\rm cor}$ | Optical richness from the HSC CAMIRA catalog | dimensionless |
| $\Omega_m$ | Matter density parameter (adopted $\Omega_m = 0.3$) | dimensionless |
| $\sigma_8$ | Matter power spectrum normalization | dimensionless |
| $h$ | Dimensionless Hubble parameter (adopted $h = 0.7$) | dimensionless |

## Data, Mocks & Tools Used
- **Atacama Cosmology Telescope Polarimeter (ACTPol)** (`entities/actpol`, candidate) — Two-season 148 GHz SZ cluster catalog (987.5 deg$^2$ equatorial field, including the deep D6 region) providing the eight $\mathrm{SNR}_{2.4} > 5$ clusters and $M^{\rm UPP}_{\rm 500c}$ mass estimates.[^raw]
- **Hyper Suprime-Cam (HSC) SSP S16A** (`entities/hsc-s16a`, candidate) — First-year Wide XMM field imaging (29.5 deg$^2$ after bright-star masking) providing source galaxy shapes for weak-lensing measurements.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR13 optical/IR data used in the parent ACTPol catalog for cluster confirmation and redshift measurements.[^raw]
- [CAMIRA](../entities/camira.md) — Optical cluster catalog on HSC Wide S16A matched within $2\arcmin$ to provide optical richnesses ($N_{\rm cor}$) for the eight ACTPol clusters.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — N-body simulation-based halo profile emulator used to fit the stacked weak-lensing mass.[^raw]

## Entities Mentioned
- **Atacama Cosmology Telescope Polarimeter (ACTPol)** (`entities/actpol`, candidate) — Source of the 148 GHz SZ-selected cluster sample.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Wide-field prime focus camera on the Subaru Telescope providing S16A weak-lensing data.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical/IR survey used for ACTPol cluster confirmation and redshifts.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference SZ cluster catalogs, primary CMB cosmological constraints, and $1-b$ comparisons.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Comparison SZ cluster survey with distinct filter shape and scaling relation.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-redshift ($z \gtrsim 1$) weak-lensing calibration of SPT clusters.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — N-body simulation profile model for weak-lensing mass fitting.[^raw]
- [CAMIRA](../entities/camira.md) — HSC optical cluster finder providing $N_{\rm cor}$ richnesses.[^raw]

## Concepts Covered
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Weak-lensing mass calibration of SZ-selected clusters and measurement of the hydrostatic mass bias $1 - b$.[^raw]
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Measurement and covariance (including sample variance) of $\langle \Delta\Sigma \rangle(R)$ around the eight ACTPol clusters.[^raw]
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Role of observable-mass calibration in constraining $\sigma_8$ and $\Omega_m$ from cluster abundances.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Incorporated alongside the scaling relation and selection function in the stacked lensing mass model.[^raw]
- [Cluster miscentering](../concepts/miscentering.md) — Investigation of BCG-to-SZ center offsets (notably ACT-CL J0229.6-0337) and their impact on the lensing signal.[^raw]
- [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) — Discussion of the $\sim 2\sigma$ discrepancy between weak-lensing $1-b$ values and *Planck* primary CMB + SZ cluster count expectations.[^raw]

## Limitations & Caveats
- **Small sample size and statistical precision:** Only eight clusters fall in the 33.8 deg$^2$ (29.5 deg$^2$ masked) ACTPol D6–HSC S16A overlap, leaving statistical uncertainties larger than the 10% baryonic-vs-DM-only modeling systematic and preventing definitive resolution of the CMB-vs-cluster tension.[^raw]
- **Sample variance:** Sample variance increases the diagonal of the $\langle \Delta\Sigma \rangle(R)$ covariance matrix by 20–30%, yet is typically omitted in cross-survey $1-b$ comparisons.[^raw]
- **Single-bin vs. stacked modeling bias:** Fitting the stacked lensing signal with a single mass-bin model introduces a 3–7% systematic bias on the inferred average mass compared to the full selection- and scaling-relation-aware stacked model.[^raw]
- **Heterogeneous $1-b$ literature comparisons:** Direct comparison across *Planck*, ACT, and SPT requires accounting for overlapping cluster sub-samples, survey-specific selection functions, Eddington bias corrections, and differences in SPT's filter shape and scaling relation.[^raw]

## Key Figures
- `HSC_completenessMLimit_z.pdf` — Survey-averaged 90% $M_{\rm SZ}$ completeness limit as a function of redshift in the HSC S16A region for $\mathrm{SNR}_{2.4} > 5$.[^raw]
- `ACTPol_HSC-S16A_v4_201705.pdf` — Spatial overlap of the eight ACTPol SZ-selected clusters and HSC source galaxies across the 29.5 deg$^2$ XMM field.[^raw]
- `color_image.pdf` — HSC $izy$ ($z>0.6$) and $riz$ ($z<0.6$) color images of the eight clusters overlaid with ACTPol SZ $S/N$ contours, SZ centers, and BCG centers.[^raw]
- `1mbvMSZ.pdf` — Comparison of $1-b = M^{\rm UPP}_{\rm SZ}/M_{\rm WL}$ from this work (Dark Emulator) with CS82-ACT, LoCuSS, CLASH, PSZ2LenS, HSC-*Planck*, WtG, CCCP, and the *Planck* CMB+SZ cosmology band.[^raw]
- `covariance.pdf` — Covariance matrix of the stacked weak-lensing measurement.[^raw]
- `lensing_signal_Bmode.pdf` — B-mode null test of the cluster weak-lensing signal.[^raw]
- `lensing_signal_Pz_cc.pdf` — Photo-$z$ / color-cut systematic test of the lensing signal.[^raw]
- `lensing_signal_individual.pdf` — Individual weak-lensing profiles for the eight ACTPol clusters.[^raw]
- `lensing_signal_offcentering.pdf` — Off-centering systematic check for the cluster lensing signal.[^raw]
- `lensing_signal_photozs.pdf` — Photometric redshift systematic test of the lensing signal.[^raw]
- `random_signal.pdf` — Random-point lensing null test.[^raw]
- `stacked_lensing_single_mass_bin.pdf` — Stacked weak-lensing signal fit with a single mass-bin model.[^raw]
- `stacked_lensing_stacked_model.pdf` — Stacked weak-lensing signal fit with the full stacked model.[^raw]

[^raw]: Miyatake, Hironao (2019). "Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey." 2019ApJ...875...63M.
