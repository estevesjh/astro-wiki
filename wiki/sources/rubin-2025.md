---
type: Source
title: "Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework"
description: "Compiles the Union3 Type Ia supernova dataset (~2,000 SNe Ia) fitted with SALT3 across the full rest-frame optical and analyzes it with the UNITY1.5 Bayesian hierarchical framework, finding weak tension with LambdaCDM favoring thawing dark energy (w_0 > -1, w_a < 0)."
tags: ["supernova-cosmology", "dark-energy", "bayesian-inference"]
aliases: ["2025ApJ...986..231R", "2311.12098"]
bibcode: "2025ApJ...986..231R"
arxiv: "2311.12098"
doi: "10.48550/arXiv.2311.12098"
year: 2025
first_author: "Rubin, David"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...986..231R"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...986..231R"
    title: "Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework"
    author: "human:rubin"
    last_modified: "2025-01-01T00:00:00Z"
---

# Rubin (2025): Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework

## Summary
This paper presents "Union3," an updated compilation of roughly 2,000 cosmologically useful Type Ia supernovae (SNe Ia) assembled from multiple surveys to span a wide redshift range, and introduces "UNITY1.5" (Unified Nonlinear Inference for Type-Ia cosmologY), an updated Bayesian hierarchical framework for inferring cosmological parameters.[^raw] Compared to earlier frequentist Union compilations and Pantheon+, Union3 routes many surveys through Landolt (1992) or Smith et al. (2002) standard stars (referred to as the Landolt-CALSPEC and Smith-CALSPEC systems) for absolute-color calibration, applies updated selection cuts, and fits light curves over the full rest-frame optical wavelength range using the SALT3 model.[^raw]

UNITY1.5 simultaneously models SN Ia standardization (light-curve shape $x_1$, color $c$, and host-galaxy properties), redshift- and host-mass-dependent population distributions prior to selection, selection effects, non-Ia outlier populations, multidimensional unexplained luminosity dispersion, and calibration systematics.[^raw] To prevent experimenter bias, the cosmology analysis was blinded by fitting separate absolute magnitudes per sample under a fixed flat $\Lambda$CDM cosmology ($\Omega_m = 0.3$) and removing per-sample magnitude offsets until all analysis choices and external dataset selections were finalized.[^raw] Combining Union3 SNe Ia with external constraints from Baryon Acoustic Oscillations (BAO), Cosmic Microwave Background (CMB), Big Bang nucleosynthesis (BBN), and local $H_0$ measurements, the authors find no evidence for spatial curvature and weak tension with $\Lambda$CDM in time-varying dark energy ($w_0$–$w_a$) models, favoring thawing dark energy ($w_0 > -1$, $w_a < 0$).[^raw]

## Key Claims & Measurements
- **Union3 Compilation Scale & Calibration:** Assembles ~2,000 SNe Ia (~1/3 larger than Pantheon+) fitted with SALT3 across the full rest-frame optical; tying Landolt (1992) and Smith et al. (2002) standards to CALSPEC white-dwarf spectrophotometry yields absolute-color calibration uncertainties of ~5 mmag per filter.[^raw]
- **Weak Tension with $\Lambda$CDM ($w_0$–$w_a$):** In flat and curved $w_0$–$w_a$ models combining SNe, BAO, and CMB, the data show weak tension with $\Lambda$CDM, favoring "thawing" dark energy ($w_0 > -1$, $w_a < 0$), with a hint of the tension already present in BAO+CMB alone.[^raw]
- **Spatial Curvature:** No evidence for spatial curvature is found across the cosmological fits.[^raw]
- **Hubble Constant Tension:** The strongest tension across all models and datasets is between early-universe-referenced $H_0$ and the local Cepheid+SN distance ladder, which persists across all dark energy models tested; by contrast, the SN+TRGB $H_0$ measurement shows no strong tension due to its lower central value and larger uncertainty.[^raw]
- **Dark Energy Task Force (DETF) Figure of Merit:** Current DETF FoM values for SNe+BAO+CMB are ~1–5, whereas future experiments such as the Nancy Grace Roman Space Telescope (SNe+CMB, flat universe) are projected to reach FoM $\gtrsim 17$.[^raw]
- **Host-Galaxy & Color Standardization:** Finds a stronger correlation between the color standardization coefficients of the reddest SNe and host-galaxy properties than between standardized luminosity and host-galaxy properties, as well as evidence for nonlinear color standardization and a strong correlation between unexplained color dispersion and the standardization coefficient for the bluest SNe.[^raw]
- **Population Evolution & Selection:** Modeling $x_1$ and $c$ population distributions before selection effects yields virtually identical cosmological constraints whether the distributions vary with both redshift and host-galaxy stellar mass or with host-galaxy stellar mass alone.[^raw]
- **Peculiar-Velocity Field:** As an analysis byproduct, UNITY1.5 recovers the posterior of the SN-only peculiar-velocity field (not interpreted in this work).[^raw]

## Key Equations & Formalism
- **Time-Varying Dark Energy Equation of State:**
  $$w(a) = w_0 + (1 - a) w_a$$
  where $a$ is the cosmological scale factor, $w_0$ is the present-day equation-of-state parameter, and $w_a$ parameterizes its time evolution; thawing models correspond to $w_0 > -1$ and $w_a < 0$.[^raw]
- **Note on Omitted Formalism:** The detailed likelihood equations for UNITY1.5 (standardization of $m_B$, $x_1$, $c$, population hyperparameters, selection functions, and unexplained dispersion) reside in Sections 3–4 of the paper, which are truncated in the provided source excerpt.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m_B$ | SN Ia peak rest-frame $B$-band apparent magnitude | mag |
| $x_1$ | SALT light-curve shape (stretch) parameter | dimensionless (population width $\sim 1$) |
| $c$ | SALT light-curve color parameter | mag (population width $\sim 0.1$ mag) |
| $R_V$ | Host-galaxy dust total-to-selective extinction ratio | dimensionless |
| $z$ | Cosmological redshift | dimensionless |
| $a$ | Cosmological scale factor, $a = (1+z)^{-1}$ | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\Omega_\Lambda$ | Present-day dark energy density parameter | dimensionless |
| $w$ | Constant dark energy equation-of-state parameter | dimensionless |
| $w_0$ | Present-day dark energy equation-of-state parameter | dimensionless |
| $w_a$ | Dark energy equation-of-state evolution parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Delta\chi^2$ | Chi-squared difference relative to best fit | dimensionless (2.296, 6.180, 11.829 for 68.3%, 95.4%, 99.7% 2D contours) |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — CALSPEC spectrophotometric standard stars used as the fundamental flux reference for absolute-color calibration.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-area survey used in cross-survey field-star calibration and SN compilation.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Used as a photometric reference for field-star calibration and linearity comparisons (aperture vs. PSF photometry).[^raw]
- [Gaia](../entities/gaia.md) — All-sky spectrophotometry/DPAC data referenced in calibration discussion and acknowledgments.[^raw]
- **SALT3** (`entities/salt3`, candidate) — Light-curve model used to fit Union3 SN Ia light curves across the full rest-frame optical wavelength range.[^raw]
- **UNITY1.5** (`entities/unity`, candidate) — Updated Bayesian hierarchical inference framework developed and released in this work.[^raw]
- **SNCosmo** (`entities/sncosmo`, candidate) — Python package used for SALT3 light-curve fitting.[^raw]
- **Stan / PyStan** (`entities/stan`, candidate) — Probabilistic programming backend used for Bayesian hierarchical inference.[^raw]
- [Astropy / NumPy / SciPy / Matplotlib / Extinction / PairV](../entities/astropy.md) — Supporting scientific Python libraries used in analysis and plotting.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Referenced for SN Ia cosmological constraints and comparison.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Referenced in footnote noting 2024 BAO evidence for time-varying dark energy.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Discussed as a future IR SN Ia survey projected to reach DETF FoM $\gtrsim 17$.[^raw]
- [Euclid Mission](../entities/euclid.md) — Discussed as a near-term high-redshift IR SN observation source.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Figure of Merit (FoM) framework used to quantify $w_0$–$w_a$ constraining power.[^raw]
- **SuperNova Legacy Survey (SNLS)** (`entities/snls`, candidate) — Discussed for spatial calibration consistency across its four fields and standard-star reporting.[^raw]
- **Pantheon+** (`entities/pantheon-plus`, candidate) — Prior SN Ia compilation compared against Union3 in sample size, calibration paths, and light-curve fitting.[^raw]

## Concepts Covered
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Primary cosmological target ($w$, $w_0$, $w_a$) constrained by Union3+UNITY1.5 with BAO and CMB.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — External distance probe combined with SNe Ia and CMB.[^raw]
- [Bayesian Hierarchical Inference](../concepts/bayesian-inference.md) — Core statistical methodology of UNITY1.5 for handling measurement errors, population priors, selection effects, and unexplained scatter simultaneously.[^raw]
- **Type Ia Supernova Standardization** (`concepts/snia-standardization`, candidate) — Calibration of SN Ia luminosities using light-curve shape ($x_1$), color ($c$), and host-galaxy properties.[^raw]
- **Photometric Calibration** (`concepts/photometric-calibration`, candidate) — Linearity, spatial uniformity, passband shifting, and CALSPEC/Landolt/Smith absolute-color calibration.[^raw]

## Limitations & Caveats
- **Unmodeled SN Ia Intrinsic Diversity:** SALT misses aspects of SN Ia diversity beyond $x_1$ and $c$, leaving residual magnitude dispersion and host-galaxy correlations whose physical origin (e.g., varying dust $R_V$ vs. intrinsic SN behavior) remains unclear.[^raw]
- **Unmeasured or Evolving Passbands:** Several low-redshift SN datasets lack direct passband scans, requiring synthetic color-term shifting of natural-system passbands using field stars (which are redder than typical low-$z$ SNe).[^raw]
- **Weak $w_0$–$w_a$ Precision:** Current DETF FoM values remain ~1–5, so constraints on time-varying dark energy are still relatively weak and require Stage IV datasets (e.g., Roman, Euclid) to confirm or exclude.[^raw]
- **Persistent $H_0$ Tension:** None of the cosmological extensions tested ameliorate the discrepancy between early-universe $H_0$ and the local Cepheid+SN distance ladder.[^raw]
- **Truncated Excerpt:** Sections 2.1.4 (partial) through Section 4 (including exact numerical macro values such as total SN count, dataset count, $\Delta\chi^2$ drops, and tension $\sigma$ levels) are not present in the provided text excerpt.[^raw]

## Key Figures
- `f1.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f2.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f10.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f11.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f12.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f13.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f14.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f15.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f16.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f17a.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f17b.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f18.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f19.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f20a.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]
- `f20b.pdf` — Extracted figure from the raw paper directory (caption not present in the provided excerpt).[^raw]

[^raw]: Rubin, David (2025). "Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework." 2025ApJ...986..231R.
