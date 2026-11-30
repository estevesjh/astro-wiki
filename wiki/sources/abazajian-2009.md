---
type: Source
title: "The Seventh Data Release of the Sloan Digital Sky Survey"
description: "Final data release of SDSS-II (DR7), delivering five-band imaging over 10^4 deg^2, spectroscopy of 10^6 galaxies, 10^5 quasars, and nearly half a million stars, along with improved spectroscopic wavelength calibration, emission-line handling, and SEGUE stellar parameter pipelines."
tags: ["survey", "spectroscopy", "data-release"]
aliases: ["2009ApJS..182..543A", "0812.0649"]
bibcode: "2009ApJS..182..543A"
arxiv: "0812.0649"
doi: "10.1088/0067-0049/182/2/543"
year: 2009
first_author: "Abazajian, Kevork N."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJS..182..543A"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJS..182..543A"
    title: "The Seventh Data Release of the Sloan Digital Sky Survey"
    author: "human:abazajian"
    last_modified: "2009-01-01T00:00:00Z"
---

# Abazajian (2009): The Seventh Data Release of the Sloan Digital Sky Survey

## Summary

The Seventh Data Release (DR7) marks the final data release of the Sloan Digital Sky Survey II (SDSS-II), fulfilling the original survey goals of five-band imaging over $10^4\,\mathrm{deg}^2$ with $\le 2\%$ rms photometric calibration errors, spectroscopy of $10^6$ galaxies and $10^5$ quasars, stellar spectroscopy of nearly half a million stars, and repeat imaging over $250\,\mathrm{deg}^2$ for supernova searches.[^raw] By the time of DR7, more than 2200 refereed papers had been published using SDSS data or results across extragalactic, quasar, Galactic halo, white dwarf, and asteroid science.[^raw]

In the spectroscopic and stellar-parameter pipelines, DR7 introduces targeted fixes over DR6: moonlight-affected sky-line fits now combine a Gaussian with a stellar template to remove blue-end wavelength biases up to $20\,\mathrm{km\,s^{-1}}$ (affecting 10 of 410 SEGUE plates); second- and higher-order wavelength-solution terms are constrained to vary continuously with fiber number for plates with weak arc lamps; and the spectral combination spline tracks wavelength- and fiber-dependent resolution so strong, sharp emission lines (such as $[\mathrm{O\,\textsc{iii}}]\,\lambda\lambda 4959,5007$) are no longer erroneously clipped as cosmic rays.[^raw] Radial velocity templates based on the ELODIE library are augmented with synthetic grids for hot stars ($6000\text{--}9500\,\mathrm{K}$) and carbon-enhanced stars ($4000\text{--}6000\,\mathrm{K}$), while the SEGUE Stellar Parameter Pipeline (SSPP) fixes a $\sim 0.3\,\mathrm{dex}$ metallicity underestimate near solar metallicity and adds late-K and M subdwarf classification.[^raw]

DR7 also outlines the transition to SDSS-III, a new operational phase using the $2.5\,\mathrm{m}$ telescope through 2014 comprising four surveys: SEGUE-2 (expanding distant halo star counts by a factor of 2.5), BOSS (spectroscopy of 1.5 million luminous red galaxies to $z \approx 0.7$ and 160,000 quasars at $2.3 < z < 3$ for BAO), MARVELS (radial-velocity planet monitoring of 11,000 bright stars), and APOGEE ($R \approx 20{,}000$ $H$-band spectroscopy of $10^5$ giant stars to $H = 13.5$).[^raw]

## Key Claims & Measurements

- **SDSS / SDSS-II Cumulative Scope:** Five-band imaging over $10^4\,\mathrm{deg}^2$ with $\le 2\%$ rms photometric calibration errors, spectroscopy of $10^6$ galaxies, $10^5$ quasars, close to $5 \times 10^5$ stars, and $250\,\mathrm{deg}^2$ of repeat supernova imaging; over 2200 refereed papers published to date.[^raw]
- **Moonlight Sky-Line Wavelength Bias:** Fitting an isolated emission line in bright-moon sky spectra without accounting for a nearby strong solar $\mathrm{Fe\,I}$ absorption line skewed the blue-end wavelength solution by up to $20\,\mathrm{km\,s^{-1}}$; DR7 fixes this using a Gaussian-plus-stellar-template fit (affecting 10 out of 410 SEGUE plates).[^raw]
- **Stellar Radial Velocity Precision & Offset:** Duplicate observations of $\sim 5000$ stars per SEGUE plate pair were used to prune an offset ELODIE template; plate-to-plate mean velocity systematics are $\sim 2\,\mathrm{km\,s^{-1}}$, and single-observation rms velocity errors are $\sim 5.5\,\mathrm{km\,s^{-1}}$ at $g = 18.5$ degrading to $12\,\mathrm{km\,s^{-1}}$ at $g = 19.5$.[^raw]
- **Persistent DR6 Radial Velocity Zero-Point Offset:** A $7\,\mathrm{km\,s^{-1}}$ systematic underestimate in pipeline-reported stellar radial velocities remains in DR7; it is corrected in SSPP outputs but not elsewhere in the CAS or DAS.[^raw]
- **Emission-Line Saturation Threshold:** Individual 15-minute spectroscopic exposures saturate at wavelength-dependent flux densities of $2000\text{--}10{,}000 \times 10^{-17}\,\mathrm{erg\,s^{-1}\,cm^{-2}\,\AA^{-1}}$.[^raw]
- **SSPP Near-Solar Metallicity Correction:** DR6 SSPP underestimated metallicities by $\sim 0.3\,\mathrm{dex}$ near solar metallicity; DR7 resolves this by adding super-solar synthetic spectra to `NGS1` and `NGS2`, recalibrating `CaIIK2`, `ACF`, `CaIIT`, and `ANNRR`, and adding `CaIIK3` and a noise-added synthetic-spectra neural network.[^raw]
- **SDSS-III Survey Targets:** SEGUE-2 increases distant halo stars by $2.5\times$; BOSS targets $1.5 \times 10^6$ LRGs ($z \approx 0.7$) and $160{,}000$ quasars ($2.3 < z < 3$); MARVELS monitors $11{,}000$ bright stars (periods from hours to 2 years); APOGEE obtains $R \approx 20{,}000$ $H$-band spectra of $10^5$ giant stars to $H = 13.5$.[^raw]

## Key Equations & Formalism

*(Note: The provided paper excerpt contains no numbered display equations; the quantitative criteria and parameter-grid definitions explicitly stated in the text are summarized below.)*

- **$[\mathrm{O\,\textsc{iii}}]$ Emission-Line Doublet Ratio Check:**
  $$F([\mathrm{O\,\textsc{iii}}]\,\lambda 5007) : F([\mathrm{O\,\textsc{iii}}]\,\lambda 4959) = 3 : 1$$
  Used to verify that the improved resolution-tracking spline in DR7 preserves strong unresolved emission lines rather than clipping them as cosmic rays.[^raw]
- **Hot-Star Synthetic Radial-Velocity Grid Bounds:**
  $$6000\,\mathrm{K} \le T_{\mathrm{eff}} \le 9500\,\mathrm{K} \; (\Delta = 500\,\mathrm{K}), \quad -2.5 < [\mathrm{Fe/H}] < -0.5 \; (\Delta = 0.5\,\mathrm{dex}), \quad \log g \in \{2, 4\}$$
  Synthetic spectra generated from Castelli & Kurucz (2003) models matched to ELODIE resolving power and wavelength coverage.[^raw]
- **Carbon-Enhanced Synthetic Grid Bounds:**
  $$4000\,\mathrm{K} \le T_{\mathrm{eff}} \le 6000\,\mathrm{K}, \quad -4 \le [\mathrm{Fe/H}] \le -1, \quad 1 \le [\mathrm{C/Fe}] \le 4, \quad 2 \le \log g \le 4$$
  Synthetic carbon-enhanced spectra added to reduce repeat-observation radial-velocity scatter for carbon stars to match the full sample.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\mathrm{eff}}$ | Stellar effective temperature | $\mathrm{K}$ |
| $\log g$ | Surface gravity | $\mathrm{dex}$ ($\mathrm{cm\,s^{-2}}$) |
| $[\mathrm{Fe/H}]$ | Iron-to-hydrogen metallicity relative to solar | $\mathrm{dex}$ |
| $[\mathrm{C/Fe}]$ | Carbon-to-iron abundance ratio relative to solar | $\mathrm{dex}$ |
| $g$ | SDSS $g$-band apparent magnitude | $\mathrm{mag}$ |
| $H$ | $H$-band apparent magnitude (APOGEE target limit) | $\mathrm{mag}$ |
| $R$ | Spectroscopic resolving power ($\lambda / \Delta\lambda$) | dimensionless |
| $z$ | Cosmological redshift | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS and SDSS-II 2.5m telescope imaging and spectroscopic survey data culminating in DR7.[^raw]
- **SEGUE** (`entities/segue`, candidate) — Sloan Extension for Galactic Understanding and Exploration; 410 spectroscopic plates and stellar radial-velocity/parameter sample.[^raw]
- **SEGUE Stellar Parameter Pipeline (SSPP)** (`entities/sspp`, candidate) — Stellar atmospheric parameter and metallicity estimation pipeline (`NGS1`, `NGS2`, `CaIIK2`, `CaIIK3`, `ACF`, `CaIIT`, `ANNRR`).[^raw]
- **ELODIE Library** (`entities/elodie`, candidate) — Empirical stellar spectral template library used for radial-velocity cross-correlation, supplemented by Castelli & Kurucz (2003) and Gustafsson et al. (2008) synthetic grids.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary survey (SDSS, SDSS-II, and transition to SDSS-III).[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Baryon Oscillation Spectroscopic Survey (SDSS-III), targeting 1.5M LRGs and 160,000 quasars for BAO.[^raw]
- **SEGUE / SEGUE-2** (`entities/segue`, candidate) — Galactic stellar spectroscopy surveys in SDSS-II and SDSS-III.[^raw]
- **MARVELS** (`entities/marvels`, candidate) — SDSS-III Multi-object APO Radial Velocity Exoplanet Large-area Survey.[^raw]
- **APOGEE** (`entities/apogee`, candidate) — SDSS-III APO Galactic Evolution Experiment ($H$-band spectroscopy of $10^5$ giants).[^raw]

## Concepts Covered

- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Target cosmological observable for the upcoming SDSS-III BOSS survey via the galaxy and quasar correlation function.[^raw]
- **Spectroscopic Wavelength Calibration** (`concepts/spectroscopic-wavelength-calibration`, candidate) — Sky/arc-line fitting, moonlight solar $\mathrm{Fe\,I}$ contamination removal, and fiber-continuous higher-order constraints.[^raw]
- **Stellar Metallicity & Radial Velocity Estimation** (`concepts/stellar-parameters`, candidate) — Template matching (ELODIE + synthetic grids), SSPP metallicity calibration, and subdwarf (`sdK`/`sdM`, `esdK`/`esdM`, `usdK`/`usdM`) classification.[^raw]

## Limitations & Caveats

- **Uncorrected $7\,\mathrm{km\,s^{-1}}$ Velocity Offset Outside SSPP:** The $7\,\mathrm{km\,s^{-1}}$ systematic underestimate in stellar radial velocities from DR6 persists in DR7; it is corrected in SSPP outputs but not elsewhere in the CAS or DAS.[^raw]
- **Unflagged Saturated Emission Lines:** Extremely bright emission lines that saturate individual 15-minute exposures ($2000\text{--}10{,}000 \times 10^{-17}\,\mathrm{erg\,s^{-1}\,cm^{-2}\,\AA^{-1}}$) still appear clipped and are not explicitly flagged, though they typically exhibit zero inverse variance.[^raw]
- **Low-Metallicity SSPP Offset:** The SSPP still assigns slightly higher metallicities for metal-poor stars with $[\mathrm{Fe/H}] < -2.7$, with calibration deferred to SEGUE-2.[^raw]

## Key Figures

- `f10.eps` — Comparison of DR6 and DR7 spectra of SDSS J153704.18+551550.6 (Mrk 487), showing that DR6 erroneously clipped the strong $[\mathrm{O\,\textsc{iii}}]\,\lambda 5007$ emission line (and partially clipped $\lambda 4959$) as a cosmic ray, whereas the improved DR7 spline algorithm preserves both lines in the physical $3:1$ ratio.[^raw]
- `f1.eps`, `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f6.eps`, `f7.eps`, `f8.eps`, `f9.eps` — Present in the raw directory; their captions fall within the truncated portion of the provided paper text.

[^raw]: Abazajian, Kevork N. (2009). "The Seventh Data Release of the Sloan Digital Sky Survey." 2009ApJS..182..543A.
