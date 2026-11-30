---
type: Source
title: "The Seventeenth Data Release of the Sloan Digital Sky Surveys: Complete Release of MaNGA, MaStar, and APOGEE-2 Data"
description: "Final public data release (DR17) of SDSS-IV, delivering complete MaNGA, MaStar, and APOGEE-2 datasets alongside SDSS-RM results and an overview of the successor SDSS-V survey."
tags: ["survey", "spectroscopy", "data-release"]
aliases: ["2022ApJS..259...35A", "2112.02026"]
bibcode: "2022ApJS..259...35A"
arxiv: "2112.02026"
doi: "10.3847/1538-4365/ac4414"
year: 2022
first_author: "Abdurro'uf"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJS..259...35A"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJS..259...35A"
    title: "The Seventeenth Data Release of the Sloan Digital Sky Surveys: Complete Release of MaNGA, MaStar, and APOGEE-2 Data"
    author: "human:abdurro-uf"
    last_modified: "2022-01-01T00:00:00Z"
---

# Abdurro'uf (2022): The Seventeenth Data Release of the Sloan Digital Sky Surveys: Complete Release of MaNGA, MaStar, and APOGEE-2 Data

## Summary

This paper documents the seventeenth data release (DR17) of the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), representing the final public data release of the **SDSS-IV** (`entities/sdss-iv`, candidate) collaboration after twenty-one years of SDSS operations.[^raw] DR17 makes all **SDSS-IV** (`entities/sdss-iv`, candidate) data public, completing the program's releases for **MaNGA** (`entities/manga`, candidate), **MaStar** (`entities/mastar`, candidate), and **APOGEE-2** (`entities/apogee-2`, candidate), as well as ongoing analyses of the **SDSS-RM** (`entities/sdss-rm`, candidate) reverberation mapping program.[^raw]

In the reverberation mapping component (**SDSS-RM** (`entities/sdss-rm`, candidate)), optical imaging and spectroscopy across a broad range of quasar luminosity and redshift enabled lag measurements for low-ionization broad emission lines ($\mathrm{H}\alpha$, $\mathrm{H}\beta$, and $\mathrm{Mg\,\textsc{ii}}$) as well as longer $\mathrm{C\,\textsc{iv}}$ lags from multi-year light curves, continuum lags constraining accretion disk sizes, and black hole mass–host galaxy correlations at $z > 0.3$.[^raw] The paper also outlines the transition to **SDSS-V** (`entities/sdss-v`, candidate), which began observations in late 2020 at Apache Point Observatory (APO) and early 2021 at Las Campanas Observatory (LCO) using robotic focal plane systems (FPS) and three scientific Mappers.[^raw]

## Key Claims & Measurements

- DR17 marks the final public release of all **SDSS-IV** (`entities/sdss-iv`, candidate) data, concluding the survey program after 21 years of [SDSS](../entities/sdss.md) operations.[^raw]
- **SDSS-RM** (`entities/sdss-rm`, candidate) measured short ($< 6\,\mathrm{months}$) reverberation mapping lags for low-ionization broad emission lines ($\mathrm{H}\alpha$, $\mathrm{H}\beta$, and $\mathrm{Mg\,\textsc{ii}}$) from 2014 data, and longer $\mathrm{C\,\textsc{iv}}$ lags using four years (2014–2017) of imaging and spectroscopy.[^raw]
- **SDSS-RM** (`entities/sdss-rm`, candidate) enabled constraints on black hole mass–host galaxy correlations at $z > 0.3$, continuum lags for accretion disk sizes, and studies of quasar emission/absorption-line variability.[^raw]
- **SDSS-V** (`entities/sdss-v`, candidate) is designed as a multi-epoch spectroscopic survey targeting nearly $6 \times 10^{6}$ sources with existing [BOSS / eBOSS](../entities/boss.md) and APOGEE spectrographs on 2.5 m telescopes at APO and LCO.[^raw]
- Within **SDSS-V** (`entities/sdss-v`, candidate), the Black Hole Mapper (BHM) targets nearly $5 \times 10^{5}$ accreting supermassive black holes and X-ray sources, including systems newly discovered by [SRG/eROSITA](../entities/erosita.md).[^raw]
- The Local Volume Mapper (LVM) in **SDSS-V** (`entities/sdss-v`, candidate) uses wide-field optical integral-field spectrographs ($R \sim 4000$, $\lambda = 3600\text{--}9800\,\text{\AA}$) fed by a 16 cm telescope (with optical spectrograph designs based on [DESI](../entities/desi.md)) to map $\sim 2800\,\mathrm{deg}^2$ of sky with tens of millions of spectra.[^raw]
- The eighteenth SDSS data release (DR18), containing the first **SDSS-V** (`entities/sdss-v`, candidate) targeting and related data, was anticipated for 2022.[^raw]

## Key Equations & Formalism

No display equations appear in the provided paper text excerpt (the middle technical sections of the manuscript were truncated in the raw extract; only inline parameter bounds such as $z > 0.3$, $R \sim 4000$, $\lambda = 3600\text{--}9800\,\text{\AA}$, and lag timescales $< 6\,\mathrm{months}$ are present).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\rm eff}$ | Stellar effective temperature | K |
| $R$ | Spectral resolving power of LVM spectrographs | dimensionless ($R \sim 4000$) |
| $\lambda$ | Wavelength coverage of LVM optical spectrographs | $\text{\AA}$ ($3600\text{--}9800\,\text{\AA}$) |
| $z$ | Quasar / host-galaxy redshift | dimensionless ($z > 0.3$) |
| $\mathrm{H}\alpha$ | Hydrogen Balmer-alpha broad emission line | spectral feature |
| $\mathrm{H}\beta$ | Hydrogen Balmer-beta broad emission line | spectral feature |
| $\mathrm{Mg\,\textsc{ii}}$ | Singly ionized magnesium broad emission line | spectral feature |
| $\mathrm{C\,\textsc{iv}}$ | Triply ionized carbon broad emission line | spectral feature |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — overarching survey program releasing DR17 across APO and LCO 2.5 m telescopes.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — optical spectrographs used in SDSS and carried forward into **SDSS-V** (`entities/sdss-v`, candidate) MWM and BHM programs.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey providing newly discovered X-ray sources targeted by the **SDSS-V** (`entities/sdss-v`, candidate) Black Hole Mapper.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — optical spectrograph design basis for the **SDSS-V** (`entities/sdss-v`, candidate) Local Volume Mapper.[^raw]
- [2MASS](../entities/2mass.md), [Spitzer Space Telescope](../entities/spitzer.md), [WISE](../entities/wise.md), and [Gaia](../entities/gaia.md) — external survey datasets acknowledged as supporting data products.[^raw]
- [Astropy](../entities/astropy.md) — core Python astronomy package used alongside IPython, Matplotlib, NumPy, SciPy, and TOPCAT.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — parent multi-generation survey program (DR17).[^raw]
- **SDSS-IV** (`entities/sdss-iv`, candidate) — fourth generation of SDSS concluded by DR17.[^raw]
- **MaNGA** (`entities/manga`, candidate) — integral-field spectroscopy survey completed in DR17.[^raw]
- **MaStar** (`entities/mastar`, candidate) — empirical stellar spectral library completed in DR17.[^raw]
- **APOGEE-2** (`entities/apogee-2`, candidate) — near-infrared Galactic spectroscopic survey completed in DR17.[^raw]
- **SDSS-RM** (`entities/sdss-rm`, candidate) — reverberation mapping quasar monitoring program.[^raw]
- **SDSS-V** (`entities/sdss-v`, candidate) — successor multi-epoch spectroscopic survey (MWM, BHM, LVM).[^raw]
- [BOSS / eBOSS](../entities/boss.md) — optical spectrographs used for MWM and BHM targeting.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — X-ray mission supplying BHM targets.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — design heritage for LVM spectrographs.[^raw]
- [2MASS](../entities/2mass.md), [Spitzer Space Telescope](../entities/spitzer.md), [WISE](../entities/wise.md), [Gaia](../entities/gaia.md) — external survey datasets acknowledged in DR17.[^raw]
- [Astropy](../entities/astropy.md) — Python software library used in analysis and data release preparation.[^raw]

## Concepts Covered

- **Reverberation Mapping** (`concepts/reverberation-mapping`, candidate) — measurement of broad-line and continuum lags in quasars to constrain broad-line region structure, accretion disk sizes, and black hole masses.[^raw]
- **Integral Field Spectroscopy** (`concepts/integral-field-spectroscopy`, candidate) — spatially resolved spectroscopy across galaxies (**MaNGA** (`entities/manga`, candidate)) and the Milky Way / Local Group ISM (LVM in **SDSS-V** (`entities/sdss-v`, candidate)).[^raw]
- **Asteroseismology** (`concepts/asteroseismology`, candidate) — combined with spectroscopy in the **SDSS-V** (`entities/sdss-v`, candidate) Milky Way Mapper to probe stellar interiors and evolution across $T_{\rm eff}$ regimes.[^raw]
- **Supermassive Black Holes** (`concepts/supermassive-black-holes`, candidate) — black hole mass–host galaxy correlations at $z > 0.3$ and accretion physics targeted by **SDSS-RM** (`entities/sdss-rm`, candidate) and BHM.[^raw]
- **Interstellar Medium** (`concepts/interstellar-medium`, candidate) — parsec-to-galaxy-scale ISM and star-formation physics mapped by the **SDSS-V** (`entities/sdss-v`, candidate) Local Volume Mapper.[^raw]

## Limitations & Caveats

- Because the middle sections of the paper text were truncated in the provided raw input, detailed per-survey sample sizes, targeting completeness, pipeline changes, and calibration uncertainties for **MaNGA** (`entities/manga`, candidate), **MaStar** (`entities/mastar`, candidate), and **APOGEE-2** (`entities/apogee-2`, candidate) are not present in this extract.[^raw]
- Analyses of the final **SDSS-RM** (`entities/sdss-rm`, candidate) dataset were still underway at the time of DR17, with long-timescale high-redshift lag measurements continuing under the **SDSS-V** (`entities/sdss-v`, candidate) BHM program.[^raw]
- Several **SDSS-V** (`entities/sdss-v`, candidate) components (such as additional small telescopes at APO and DR18 public distribution) were forward-looking plans at the time of publication.[^raw]

## Key Figures

- `figure1.png` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure2.pdf` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure3.pdf` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure4.png` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure5.png` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure6.pdf` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure7.png` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure8a.png` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]
- `figure8b.png` — figure from the DR17 paper (caption/details truncated in the provided excerpt).[^raw]

[^raw]: Abdurro'uf (2022). "The Seventeenth Data Release of the Sloan Digital Sky Surveys: Complete Release of MaNGA, MaStar, and APOGEE-2 Data." 2022ApJS..259...35A.
