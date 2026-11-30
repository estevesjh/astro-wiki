---
type: Source
title: "A Detailed Description of the CAMSPEC Likelihood Pipeline and a Reanalysis of the Planck High Frequency Maps"
description: "Comprehensive description of the CamSpec likelihood pipeline and reanalysis of Planck high-frequency (nu >= 100 GHz) temperature and polarization maps across 80% of the sky."
tags: ["cmb", "cosmology", "likelihood-pipeline"]
aliases: ["2021OJAp....4E...8E", "1910.00483"]
bibcode: "2021OJAp....4E...8E"
arxiv: "1910.00483"
doi: "10.48550/arXiv.1910.00483"
year: 2021
first_author: "Efstathiou, George"
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021OJAp....4E...8E"
sources:
  - id: "raw"
    resource: "../../raw/2021OJAp....4E...8E"
    title: "A Detailed Description of the CAMSPEC Likelihood Pipeline and a Reanalysis of the Planck High Frequency Maps"
    author: "human:efstathiou"
    last_modified: "2021-01-01T00:00:00Z"
---

# Efstathiou (2021): A Detailed Description of the CAMSPEC Likelihood Pipeline and a Reanalysis of the Planck High Frequency Maps

## Summary
This paper presents a comprehensive description of the CamSpec likelihood pipeline used to analyze cosmic microwave background (CMB) temperature and polarization maps from the Planck mission since its first data release, with the goal of extracting an accurate likelihood from TT, TE, and EE spectra for testing cosmological models.[^raw] The authors synthesize their methodology across Planck high frequencies ($\nu \ge 100\,\mathrm{GHz}$), covering the CMB sky and associated foregrounds, internal consistency between temperature and polarization, and experimental systematics requiring correction during likelihood construction.[^raw]

To evaluate foreground and sky-coverage choices, the authors construct multiple temperature and polarization likelihoods using a range of Galactic sky masks and temperature foreground-cleaning methods.[^raw] Their statistically most powerful likelihood uses $80\%$ of the sky in temperature and polarization at $143$ and $217\,\mathrm{GHz}$, increasing effective sky coverage relative to the likelihoods used in the 2018 Planck data release, tightening parameter uncertainties, and reducing spectral residuals relative to the best-fit model.[^raw]

The base six-parameter $\Lambda\mathrm{CDM}$ cosmology provides an excellent fit to the Planck data with no statistically significant internal tensions across TT, TE, and EE spectra for different frequency combinations, and yields parameters fully consistent with the 2018 Planck collaboration results (`PCP18`).[^raw] The paper also examines $A_L > 1$ and $\Omega_k < 0$ tendencies, multipole-range stability, and revised constraints on extensions to base $\Lambda\mathrm{CDM}$ including neutrino mass sums, the number of relativistic species, and the tensor-to-scalar ratio, concluding that CamSpec parameters show no significant bias from Planck systematic errors.[^raw]

## Key Claims & Measurements
- The most powerful CamSpec likelihood utilizes $80\%$ of the sky in both temperature and polarization at $143\,\mathrm{GHz}$ and $217\,\mathrm{GHz}$ (within the $\nu \ge 100\,\mathrm{GHz}$ high-frequency regime), increasing effective sky coverage compared to the 2018 Planck data release likelihoods.[^raw]
- The base six-parameter $\Lambda\mathrm{CDM}$ model provides an excellent fit to the Planck data with no statistically significant internal tensions in TT, TE, and EE spectra across frequency combinations, and yields cosmological parameters consistent with `PCP18` while tightening uncertainties and reducing residuals.[^raw]
- Combining the most powerful CamSpec likelihood with the 2018 Planck low-multipole likelihoods ($\ell < 30$), the lensing amplitude $A_L$ determined from Planck power spectra alone differs from unity at no more than the $2.2\sigma$ level.[^raw]
- Tendencies for Planck temperature power spectra to favor $A_L > 1$ and positive spatial curvature $\Omega_k < 0$ reported in `PCP18` are attributed to statistical fluctuations in the multipole range $800 \lesssim \ell \lesssim 1600$ that are repeatable between detectors and frequencies.[^raw]
- The combined TTTEEE CamSpec likelihood restricted to $2 \le \ell \le 800$ yields base $\Lambda\mathrm{CDM}$ cosmological parameters very close to those obtained from the full multipole range $2 \le \ell \le 2500$, showing no evidence for anomalous parameter shifts with multipole range.[^raw]
- Revised constraints are reported for base $\Lambda\mathrm{CDM}$ extensions focusing on the sum of neutrino masses, the number of relativistic species, and the tensor-to-scalar ratio, with no evidence that CamSpec cosmological parameters are significantly affected by systematic errors in the Planck data.[^raw]

## Key Equations & Formalism
- No explicit displayed equations appear in the provided top-level LaTeX wrapper text, as the mathematical derivations and likelihood expressions reside in `\input` subfiles not included in the extracted source; only the high-frequency band threshold ($\nu \ge 100\,\mathrm{GHz}$), multipole intervals ($\ell < 30$, $2 \le \ell \le 800$, $800 \lesssim \ell \lesssim 1600$, $2 \le \ell \le 2500$), and parameter regimes ($A_L > 1$, $\Omega_k < 0$) are explicitly stated in the abstract.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\nu$ | Observing frequency of Planck high-frequency channels ($\nu \ge 100\,\mathrm{GHz}$, including $143$ and $217\,\mathrm{GHz}$) | $\mathrm{GHz}$ |
| $\ell$ | Spherical harmonic multipole ($2 \le \ell \le 2500$ full range; $\ell < 30$ low-$\ell$; $2 \le \ell \le 800$ restricted range) | dimensionless |
| $A_L$ | CMB gravitational lensing amplitude parameter ($A_L = 1$ in base $\Lambda\mathrm{CDM}$) | dimensionless |
| $\Omega_k$ | Spatial curvature density parameter ($\Omega_k < 0$ indicates positive spatial curvature) | dimensionless |
| $TT$ | Temperature–temperature CMB angular power spectrum | angular power spectrum |
| $TE$ | Temperature–$E$-mode polarization CMB cross-power spectrum | angular power spectrum |
| $EE$ | $E$-mode polarization CMB angular power spectrum | angular power spectrum |
| $\Lambda\mathrm{CDM}$ | Base six-parameter cosmological model | cosmological model |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — High-frequency ($\nu \ge 100\,\mathrm{GHz}$, $143$ and $217\,\mathrm{GHz}$) temperature and polarization maps, 2018 detset maps, and 2018 low-multipole ($\ell < 30$) likelihoods.[^raw]
- **CamSpec** (`entities/camspec`, candidate) — Likelihood pipeline extracting TT, TE, and EE CMB power-spectrum likelihoods across Galactic sky masks and foreground-cleaning methods.[^raw]
- [CosmoMC](../entities/cosmomc.md) — Markov Chain Monte Carlo software used for all cosmological parameter constraints reported in the paper.[^raw]
- **Plik** (`entities/plik`, candidate) — Planck high-$\ell$ likelihood pipeline referenced in the acknowledgments.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — Primary CMB dataset ($\nu \ge 100\,\mathrm{GHz}$ maps, 2018 detset maps, and $\ell < 30$ likelihoods).
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Referenced via `Planck-ACTpol` comparison discussions in the acknowledgments.
- **CamSpec** (`entities/camspec`, candidate) — CMB likelihood pipeline documented and applied in this reanalysis.
- [CosmoMC](../entities/cosmomc.md) — MCMC sampler and plotting suite used for parameter inference.
- **Plik** (`entities/plik`, candidate) — Parallel Planck likelihood pipeline acknowledged for constructive discussions.

## Concepts Covered
- [CMB Gravitational Lensing](../concepts/cmb-lensing.md) — Tested via the lensing amplitude parameter $A_L$ in Planck temperature power spectra.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Likelihood construction and MCMC parameter estimation via CosmoMC.
- [Dark Energy](../concepts/dark-energy.md) — Base six-parameter $\Lambda\mathrm{CDM}$ cosmology and extensions.
- **CMB Angular Power Spectra** (`concepts/cmb-power-spectra`, candidate) — TT, TE, and EE power spectra across $2 \le \ell \le 2500$ and multiple frequency combinations.
- **Galactic Foreground Cleaning** (`concepts/galactic-foreground-cleaning`, candidate) — Sky masking (up to $80\%$ sky fraction) and foreground cleaning at $\nu \ge 100\,\mathrm{GHz}$.

## Limitations & Caveats
- The provided raw source text contains only the top-level LaTeX wrapper (abstract, `\input` section list, and acknowledgments), so detailed derivations, mask definitions, and parameter constraint tables from the included subfiles are not present in this extract.[^raw]
- Planck temperature power spectra exhibit statistical fluctuations in the multipole range $800 \lesssim \ell \lesssim 1600$ (repeatable between detectors and frequencies) that drive mild tendencies toward $A_L > 1$ (up to $2.2\sigma$ from unity when combining the most powerful CamSpec likelihood with $\ell < 30$) and $\Omega_k < 0$.[^raw]
- Experimental systematics and Galactic foregrounds at $\nu \ge 100\,\mathrm{GHz}$ must be explicitly corrected when building the likelihood, although the authors find no evidence of significant systematic bias in CamSpec cosmological parameters.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Efstathiou, George (2021). "A Detailed Description of the CAMSPEC Likelihood Pipeline and a Reanalysis of the Planck High Frequency Maps." 2021OJAp....4E...8E.
