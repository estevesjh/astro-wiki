---
type: Source
title: "The SRG/eROSITA All-Sky Survey: Constraints on AGN feedback in galaxy groups"
description: "Joint Bayesian X-ray imaging and spectral analysis of 1,178 eRASS1 galaxy groups in eRASS:4 data, providing entropy and temperature measurements across 271 stacked bins to constrain AGN feedback models."
tags: ["galaxy-groups", "agn-feedback", "x-ray-entropy"]
aliases: ["2024A&A...691A.188B", "2401.17276"]
bibcode: "2024A&A...691A.188B"
arxiv: "2401.17276"
doi: "10.1051/0004-6361/202449399"
year: 2024
first_author: "Bahar, Y. E."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...691A.188B"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...691A.188B"
    title: "The SRG/eROSITA All-Sky Survey: Constraints on AGN feedback in galaxy groups"
    author: "human:bahar"
    last_modified: "2024-01-01T00:00:00Z"
---

# Bahar (2024): The SRG/eROSITA All-Sky Survey: Constraints on AGN feedback in galaxy groups

## Summary

Galaxy groups ($5 \times 10^{12} < M_{500c} < 10^{14}~M_{\odot}$, $T \sim 0.1\text{--}2$~keV) have shallower gravitational potential wells than massive galaxy clusters, making the thermodynamic state of their intra-group medium (IGrM) a sensitive probe of non-gravitational feedback from central active galactic nuclei (AGN) and supernovae.[^raw] Previous X-ray entropy studies relied on small ($< 100$ objects), archival samples lacking well-defined selection functions.[^raw] This work analyzes stacked eRASS:4 X-ray observations of 1,178 galaxy groups selected from the primary SRG/eROSITA first All-Sky Survey (eRASS1) catalog in the Western Galactic hemisphere ($359.9442^\circ > l > 179.9442^\circ$), which has a well-calibrated selection function.[^raw]

For all 1,178 groups (median redshift $z = 0.11$, median mass $M_{500c} = 6.5 \times 10^{13}~M_{\odot}$), the authors perform Bayesian X-ray imaging analysis while co-fitting nearby clusters and bright point sources, then group systems with similar count and temperature properties into 271 bins for joint Bayesian spectral fitting.[^raw] This yields average electron number density, temperature, and entropy ($S = T / n_{\rm e}^{2/3}$) measurements at three characteristic radii—$0.15r_{500c}$, $r_{2500c}$, and $r_{500c}$—incorporating three major systematic uncertainties.[^raw]

The measured entropy follows a power-law-like increase with temperature at higher IGrM temperatures and shows a slight flattening for cooler groups ($T < 1.44$~keV).[^raw] After applying the calibrated mass-redshift selection function to state-of-the-art cosmological hydrodynamic simulations, the Magneticum simulations reproduce the observed entropy best across all three radii, whereas MillenniumTNG and OWLS underpredict entropy in the outskirts ($r_{2500c}$ and $r_{500c}$).[^raw] Comparison with the AGN-free OWLS reference (REF) run demonstrates that AGN feedback in galaxy groups has a stronger impact on entropy in the outskirts than in the core ($0.15r_{500c}$).[^raw]

## Key Claims & Measurements

- **Sample size and properties:** 1,178 X-ray selected galaxy groups ($5 \times 10^{12} < M_{500c} < 10^{14}~M_{\odot}$) from eRASS1 with median $z = 0.11$ and median $M_{500c} = 6.5 \times 10^{13}~M_{\odot}$, stacked into 271 bins in eRASS:4 data for joint spectral analysis.[^raw]
- **Parent eRASS1 catalog:** 12,247 optically confirmed groups and clusters across $0.003 < z < 1.32$ with 86% purity (and 12,705 extended sources across $0.01 < z < 1.35$ with 14% contamination prior to cleaning), selected using extent likelihood $\mathcal{L}_{\rm ext} > 3$ and identified with `eROMaPPer` on DESI Legacy Survey DR9/DR10.[^raw]
- **Entropy–temperature trend:** Average IGrM entropy is probed down to $T = 0.7$~keV, rising as a power-law-like relation at higher temperatures and flattening slightly at $T < 1.44$~keV.[^raw]
- **Comparison with archival X-ray studies:** Measurements at $0.15r_{500c}$, $r_{2500c}$, and $r_{500c}$ agree within uncertainties with Sun et al. (2009) and Johnson et al. (2009), with the largest mismatch against Sun et al. (2009) occurring at $T(r < r_{500c}) < 1.15$~keV due to archival ROSAT/Chandra selection and completeness differences.[^raw]
- **Core ($0.15r_{500c}$) simulation comparison:** Observed entropy agrees well with OWLS out to $T = 1.79$~keV, while sample-averaged predictions from MillenniumTNG and Magneticum lie higher than observations though within simulation scatter.[^raw]
- **Outskirts ($r_{2500c}$ and $r_{500c}$) simulation comparison:** Observed entropy agrees well with Magneticum down to $T = 0.79$~keV; OWLS matches the low-temperature flattening but diverges at higher temperatures, and MillenniumTNG shows a significant negative offset across all temperatures.[^raw]
- **Outskirts vs. core AGN impact:** Comparison against the OWLS REF run (without AGN feedback) shows that AGN feedback elevates entropy more strongly at $r_{2500c}$ and $r_{500c}$ than at $0.15r_{500c}$ in galaxy groups, opposite to the trend in galaxy clusters.[^raw]
- **Fiducial cosmology:** Flat $\Lambda$CDM with $\Omega_m = 0.3089$, $\Omega_b = 0.0486$, $\sigma_8 = 0.8147$, and $H_0 = 67.74$~km~s$^{-1}$~Mpc$^{-1}$ (Planck 2016), with $1\sigma$ error bars.[^raw]

## Key Equations & Formalism

- **IGrM entropy:**
  $$S = \frac{T}{n_{\rm e}^{2/3}}$$
  where $T$ denotes $k_B T$ in units of keV and $n_{\rm e}$ is the electron number density.[^raw]
- **Galaxy group mass selection criterion:**
  $$5 \times 10^{12} < M_{500c} < 10^{14}~M_{\odot}$$
  corresponding to plasma temperatures $T \lesssim 2$~keV, where $r_{500c}$ is the radius enclosing a mean density 500 times the critical density of the Universe at the system's redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S$ | Intra-group medium entropy ($T / n_{\rm e}^{2/3}$) | $\mathrm{keV\,cm^2}$ |
| $T$ | IGrM plasma temperature ($k_B T$) | keV |
| $n_{\rm e}$ | Electron number density | $\mathrm{cm^{-3}}$ |
| $M_{500c}$ | Total halo mass within $r_{500c}$ | $M_{\odot}$ |
| $r_{500c}$ | Radius enclosing 500 times critical density | Mpc |
| $r_{2500c}$ | Radius enclosing 2500 times critical density | Mpc |
| $L_X$ | Soft-band (0.5--2 keV) X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $\mathcal{L}_{\rm ext}$ | eROSITA X-ray extent likelihood | dimensionless |
| $\mathcal{L}_{\rm det}$ | eROSITA X-ray detection likelihood | dimensionless |
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $z_{\lambda}$ | Photometric redshift from `eROMaPPer` | dimensionless |
| $\Delta T_{\rm heat}$ | Subgrid AGN heating temperature parameter in OWLS | K |

## Data, Mocks & Tools Used

- [SRG/eROSITA](../entities/erosita.md) — Source of the eRASS1 primary group catalog and stacked eRASS:4 imaging and spectral data.[^raw]
- [eSASS](../entities/esass.md) — eROSITA Science Analysis Software System used for X-ray data reduction and source detection.[^raw]
- **eROMaPPer** (`entities/erompper`, candidate) — Optical identification pipeline based on [redMaPPer](../entities/redmapper.md) applied to DESI Legacy Survey DR9 and DR10.[^raw]
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamic simulations compared against eRASS1 entropy measurements.[^raw]
- [MillenniumTNG](../entities/millenniumtng.md) — Cosmological hydrodynamic simulations compared against eRASS1 entropy measurements.[^raw]
- [OWLS](../entities/owls.md) — OverWhelmingly Large Simulations (including the AGN-free REF run) compared against eRASS1 entropy measurements.[^raw]
- [emcee](../entities/emcee.md), [Colossus](../entities/colossus.md), and [XSPEC](../entities/xspec.md) — Software packages (via `PyXspec` for spectral fitting) used for Bayesian modeling and cosmological calculations.[^raw]

## Entities Mentioned

- [SRG/eROSITA](../entities/erosita.md) — Soft X-ray telescope on SRG providing the eRASS1 and eRASS:4 datasets.
- [eSASS](../entities/esass.md) — Pipeline used for eROSITA source detection and data processing.
- **eROMaPPer** (`entities/erompper`, candidate) — Optical confirmation pipeline tailored for eROSITA extended sources.
- [redMaPPer](../entities/redmapper.md) — Red-sequence matched-filter cluster finder underlying `eROMaPPer`.
- [Chandra](../entities/chandra.md) — X-ray observatory used in the archival S09 group study compared in this work.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used in previous group entropy studies (Johnson et al. 2009).
- [ROSAT](../entities/rosat.md) — Soft X-ray survey observatory used in earlier group entropy measurements and archival target selection.
- [Planck](../entities/planck.md) — Source of the adopted flat $\Lambda$CDM cosmological parameters.
- [Magneticum](../entities/magneticum.md) — Hydrodynamic simulation suite that best reproduces the observed group entropy.
- [MillenniumTNG](../entities/millenniumtng.md) — Hydrodynamic simulation suite compared with eRASS1 group entropy.
- [OWLS](../entities/owls.md) — OverWhelmingly Large Simulations used to test AGN feedback models and the AGN-free REF baseline.
- [Colossus](../entities/colossus.md) — Cosmology and halo-property Python package used in the analysis.
- [emcee](../entities/emcee.md) — MCMC sampler used in the Bayesian analysis.
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package (via `PyXspec`).

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar/supernova feedback effects on IGrM entropy and gas ejection in galaxy groups.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight galaxy superposition affecting optical group catalogs, mitigated by X-ray selection.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Photometric redshifts ($z_\lambda$) used when spectroscopic redshifts are unavailable.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Joint Bayesian X-ray imaging, count-rate ($L_X$–$T$–$M_{500c}$), and binned spectral fitting framework.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — High-mass cutoff at $M_\star \sim 10^{11}~M_{\odot}$ motivating AGN feedback beyond stellar feedback.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Prevention of excessive cooling and star formation in group halos via AGN feedback.

## Limitations & Caveats

- Multi-wavelength (e.g., radio–X-ray) cross-matching is deferred to future work because combining catalogs complicates modeling the population-level selection function.[^raw]
- The selection function applied to simulations depends only on mass and redshift; a profile-dependent selection function or full forward-modeled synthetic eROSITA observations would enable a more realistic comparison.[^raw]
- eRASS1 sensitivity limits current group entropy measurements to $T \gtrsim 0.7$~keV; probing cooler IGrM regimes ($T < 0.5$~keV) requires deeper future eROSITA surveys.[^raw]
- Interpreting simulation offsets via the OWLS $\Delta T_{\rm heat}$ parameter assumes the Booth & Schaye (2009) subgrid model captures gas properties accurately, whereas MillenniumTNG, Magneticum, and OWLS employ distinct AGN feedback implementations (including the omission of magnetic fields in MillenniumTNG).[^raw]

## Key Figures

- `cnt_mass_dist_with_hist.pdf` — Count and mass distribution with histograms for the eRASS1 galaxy group sample.[^raw]
- `S0p15r500_T_cc.pdf`, `S0p15r500_T_nc_ez.pdf`, `S0p15r500_T_simcomp_ez.pdf` — Core ($0.15r_{500c}$) entropy–temperature relations and comparisons with literature and simulations.[^raw]
- `Sr2500_T_cc.pdf`, `Sr2500_T_nc_ez.pdf`, `Sr2500_T_simcomp_ez.pdf` — Mid-region ($r_{2500c}$) entropy–temperature relations and comparisons with literature and simulations.[^raw]
- `Sr500_T_cc_wcbar.pdf`, `Sr500_T_nc_wcbar_ez.pdf`, `Sr500_T_simcomp_ez.pdf` — Outskirts ($r_{500c}$) entropy–temperature relations and comparisons with literature and simulations.[^raw]
- `OWLS_comp_comb_ez.pdf` — Combined comparison of observed eRASS1 group entropy against OWLS simulation runs.[^raw]
- `J024933.9-311126_image_corr_0.3_1.8.pdf`, `J024933.9-311126_image_corr_opt.pdf`, `J045547.0-572404_image_corr_0.3_1.8.pdf`, `J045547.0-572404_image_corr_opt.pdf` — Soft X-ray ($0.3\text{--}1.8$~keV) and optical images of example eRASS1 galaxy groups.[^raw]

[^raw]: Bahar, Y. E. (2024). "The SRG/eROSITA All-Sky Survey: Constraints on AGN feedback in galaxy groups." 2024A&A...691A.188B.
