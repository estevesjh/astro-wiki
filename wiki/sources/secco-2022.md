---
type: Source
title: "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty"
description: "Cosmological constraints from Dark Energy Survey Year 3 cosmic shear, demonstrating robustness to intrinsic alignment, baryonic feedback, and neutrino-mass modeling uncertainties and finding a 2.3-sigma difference with Planck 2018."
tags: ["weak-lensing", "cosmic-shear", "intrinsic-alignments"]
aliases: ["2022PhRvD.105b3515S", "2105.13544"]
bibcode: "2022PhRvD.105b3515S"
arxiv: "2105.13544"
doi: "10.48550/arXiv.2105.13544"
year: 2022
first_author: "Secco, L. F."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.105b3515S"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.105b3515S"
    title: "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty"
    author: "human:secco"
    last_modified: "2022-01-01T00:00:00Z"
---

# Secco (2022): Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty

## Summary

This paper presents the cosmological analysis of cosmic shear from the [DES Year 3](../entities/des-y3.md) data, with a primary focus on astrophysical modeling choices and robustness to theoretical uncertainties.[^raw] Modeling assumptions are first validated in a blinded fashion on synthetic data from theory pipelines and N-body mocks (including MICE), after which cosmological constraints are derived from shear catalogs calibrated and internally tested in the companion paper.[^raw]

The fiducial analysis adopts a 5-parameter Tidal Alignment and Tidal Torquing (TATT) model for intrinsic alignments (IA) and conservative angular scale cuts designed to suppress baryonic physics—the dominant small-scale systematic—using a gravity-only matter power spectrum.[^raw] Relaxing these fiducial assumptions (e.g., simplifying TATT to NLA, varying redshift dependence or per-bin IA amplitudes, fixing neutrino mass, or freeing baryonic feedback parameters) yields consistent cosmological posteriors within $1\sigma$.[^raw]

Across the full parameter space, DES Y3 cosmic shear exhibits a $2.3\sigma$ discrepancy ($p = 0.02$) relative to [Planck Collaboration](../entities/planck.md) 2018, driven primarily by a lower $S_8$ value, while remaining within $0.5\sigma$ of low-redshift BAO+SNe probes and in qualitative agreement with external weak-lensing surveys ([Hyper Suprime-Cam (HSC)](../entities/hsc.md) Y1 and [Kilo-Degree Survey (KiDS)](../entities/kids.md)-1000).[^raw]

## Key Claims & Measurements

- **Statistical precision on $S_8$:** DES Y3 cosmic shear achieves a $3\%$ statistical uncertainty on the lensing amplitude parameter $S_8$, requiring every source of systematic uncertainty to be controlled to better than $1\%$ of the signal.[^raw]
- **Tension with Planck 2018:** Full-parameter-space tension metrics yield a $2.3\sigma$ difference ($p$-value $= 0.02$) between DES Y3 cosmic shear and Planck 2018, driven by a lower $S_8$ in DES Y3 (an increase from $1.0\sigma$ in [DES Year 1](../entities/des-y1.md)); the datasets are considered statistically consistent.[^raw]
- **Consistency with low-$z$ and external lensing probes:** Low-redshift BAO+SNe probes sensitive to $\Omega_{\mathrm{m}}$ agree within $0.5\sigma$ under the same metrics, and DES Y3 agrees qualitatively with HSC Y1 and KiDS-1000, which also prefer lower nominal $S_8$ than Planck 2018.[^raw]
- **Dark energy equation of state ($w\mathrm{CDM}$):** At DES Y3 constraining power, cosmic shear does not significantly add information on $w$ beyond its prior, so no meaningful constraint on $w$ is reported.[^raw]
- **Baryonic physics and small-scale systematics:** Conservative scale cuts keep residual baryonic biases—inferred from hydrodynamic simulations with varying feedback strength—well below $0.3\sigma$ in the $\Omega_{\mathrm{m}} \times S_8$ plane, and render the selected scales insensitive to nonlinear matter power spectrum uncertainties and higher-order shear contributions.[^raw]
- **Intrinsic alignment robustness and model selection:** Fiducial 5-parameter TATT captures complex IA signals as well as NLA on synthetic data and MICE mocks; posteriors on IA and cosmological parameters remain consistent within $1\sigma$ when simplifying TATT to NLA (with free or fixed redshift dependence) or allowing free $a_1^i$ amplitudes per redshift bin $i$.[^raw]
- **Bayesian evidence and IA amplitudes:** Bayesian evidence-based model selection shows a weak preference for simpler IA parameterizations, and best-fit IA amplitudes in DES Y3 are smaller than in DES Y1 (while remaining mutually consistent).[^raw]
- **Stability to neutrinos and baryonic feedback:** Cosmological posteriors are stable when fixing neutrino mass or freeing baryonic feedback parameters.[^raw]
- **Observational systematics (from companion paper):** Redshift calibration variations (photometric vs. spectroscopic samples and uncertainty modeling) and blending corrections from image simulations each shift posteriors by $\lesssim 0.5\sigma$, while additive shear systematics (PSF contamination, B-modes) are negligible.[^raw]

## Key Equations & Formalism

No explicit display equations appear in the provided source excerpt; the formalism referenced in the conclusions centers on the cosmological parameters $\Omega_{\mathrm{m}}$, $S_8$, and $w$ (in $w\mathrm{CDM}$), the 5-parameter TATT intrinsic alignment model, the NLA model with per-redshift-bin amplitudes $a_1^i$, and Bayesian evidence for IA model selection.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter ($\sigma_8$–$\Omega_{\mathrm{m}}$ combination) | dimensionless |
| $\Omega_{\mathrm{m}}$ | Matter density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter in $w\mathrm{CDM}$ | dimensionless |
| $a_1^i$ | Intrinsic alignment amplitude in redshift bin $i$ | dimensionless |
| $p$ | Statistical consistency $p$-value ($p = 0.02$ vs. Planck 2018) | dimensionless |
| $\sigma$ | Standard deviation / tension significance metric | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Primary cosmic shear dataset analyzed for cosmological constraints.[^raw]
- **MICE Simulations** (`entities/mice`, candidate) — N-body simulations used to test and validate the TATT intrinsic alignment modeling assumptions.[^raw]
- [Astropy](../entities/astropy.md) — Python astronomy library used in the analysis.[^raw]
- [GetDist](../entities/getdist.md) — Posterior analysis and plotting package used for corner plots and parameter contours.[^raw]
- **Matplotlib** (`entities/matplotlib`, candidate) — Plotting library used to generate figures.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical imaging survey.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary cosmic shear dataset.[^raw]
- [DES Year 1](../entities/des-y1.md) — Prior DES cosmic shear release used for IA amplitude and Planck-tension comparison.[^raw]
- [Planck Collaboration](../entities/planck.md) — CMB dataset (Planck 2018) compared against DES Y3 in full parameter space.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — External weak-lensing survey (HSC Y1) compared qualitatively in $S_8$.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — External weak-lensing survey (KiDS-1000) compared qualitatively in $S_8$.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming Stage-IV survey cited for future prospects.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV survey cited for future prospects.[^raw]
- **MICE Simulations** (`entities/mice`, candidate) — N-body simulation suite used for IA model testing.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological observable used to constrain $\Omega_{\mathrm{m}}$ and $S_8$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modeled with 5-parameter TATT as fiducial choice and compared against NLA and per-bin $a_1^i$ variants.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Dominant small-scale systematic mitigated via conservative scale cuts and tested against hydrodynamic simulations.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — $2.3\sigma$ lower $S_8$ relative to Planck 2018, qualitatively consistent with HSC Y1 and KiDS-1000.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Tested via $w\mathrm{CDM}$ extension; unconstrained beyond prior at DES Y3 statistical power.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — External low-$z$ probe (BAO+SNe) consistent within $0.5\sigma$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Redshift calibration uncertainty tested in companion paper ($\sim 0.5\sigma$ stability).[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Additive PSF contamination and B-modes verified negligible in companion paper.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Used for parameter posteriors and Bayesian evidence-based IA model selection.[^raw]

## Limitations & Caveats

- **Small-scale astrophysical modeling:** Theoretical uncertainties in baryonic physics and intrinsic alignments are the limiting systematics, requiring conservative scale cuts that discard small-scale information unless constrained by external data (e.g., SZ maps) or improved hydrodynamic simulations.[^raw]
- **Dark energy equation of state:** DES Y3 cosmic shear alone does not meaningfully constrain $w$ in $w\mathrm{CDM}$ beyond the prior.[^raw]
- **Sample-dependence of IA:** Although DES Y3 IA amplitudes are smaller than DES Y1 and consistent with other surveys, quantitative cross-survey IA comparisons remain limited by differences in sample selection and modeling.[^raw]
- **Two-point statistics only:** Non-Gaussian shear statistics (e.g., peak statistics and three-point correlations) are noted as future complementary probes not included in the fiducial 2-point analysis.[^raw]

## Key Figures

- `1x2pt_iatest_tatt_nla_s8omm_final.pdf` — Comparison of $S_8$–$\Omega_{\mathrm{m}}$ constraints under TATT and NLA intrinsic alignment models.[^raw]
- `2pt_NG_final_2ptunblind_02_26_21_wnz_maglim_covupdate_mean_final.pdf` — Cosmic shear two-point correlation function measurements and model fit.[^raw]
- `S8summary1D_revisedlensing.pdf` — One-dimensional $S_8$ posterior summary across lensing analyses.[^raw]
- `S8xOm.pdf` — Fiducial DES Y3 cosmic shear constraints in the $S_8$–$\Omega_{\mathrm{m}}$ plane.[^raw]
- `S8xOm_external_WL.pdf` — Comparison of $S_8$–$\Omega_{\mathrm{m}}$ contours with external weak-lensing surveys.[^raw]
- `S8xa1_external_WL.pdf` — Constraints in the $S_8$–$a_1$ plane compared with external weak-lensing surveys.[^raw]
- `TATT_NLA_vs_ext_2_maglim_v5_noDES_SN_BAO.pdf` — Comparison of TATT and NLA models against external probes.[^raw]
- `all_systematics.pdf` — Summary of systematic bias tests on cosmological parameters.[^raw]
- `iaeff_z_maglim_final.pdf` — Effective intrinsic alignment amplitude as a function of redshift.[^raw]
- `k_window.pdf` — Wavenumber ($k$) window functions illustrating scale sensitivity.[^raw]
- `map3.pdf` — Three-point aperture mass / higher-order shear test figure.[^raw]
- `mice_ia_1x2pt_v2_getdist.pdf` — Intrinsic alignment validation tests on MICE simulations.[^raw]
- `neutrinos_hmcode.pdf` — Stability of cosmological posteriors to fixed neutrino mass and baryonic feedback modeling.[^raw]
- `sigma8xOm.pdf` — Constraints in the $\sigma_8$–$\Omega_{\mathrm{m}}$ plane.[^raw]
- `slightly_less_giant_cornerplot_prior_maglim.pdf` — Multi-parameter posterior corner plot with priors.[^raw]

[^raw]: Secco, L. F. (2022). "Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty." 2022PhRvD.105b3515S.
