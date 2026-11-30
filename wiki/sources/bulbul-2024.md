---
type: Source
title: "The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere"
description: "Presents the first SRG/eROSITA All-Sky Survey (eRASS1) catalog of 12,247 optically confirmed galaxy groups and clusters over 13,116 deg^2, together with a 5,259-cluster high-purity cosmology sample."
tags: ["x-ray", "cluster-catalog", "erosita"]
aliases: ["2024A&A...685A.106B", "2402.08452"]
bibcode: "2024A&A...685A.106B"
arxiv: "2402.08452"
doi: "10.1051/0004-6361/202348264"
year: 2024
first_author: "Bulbul, E."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...685A.106B"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...685A.106B"
    title: "The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere"
    author: "human:bulbul"
    last_modified: "2024-01-01T00:00:00Z"
---

# Bulbul (2024): The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere

## Summary
This paper presents the first catalog of galaxy groups and clusters detected in the soft X-ray band ($0.2\text{--}2.3\ \mathrm{keV}$) during the first six months of the Spectrum-Roentgen-Gamma ([SRG/eROSITA](../entities/erosita.md)) All-Sky Survey (eRASS1, executed December 12, 2019 to June 11, 2020) across the Western Galactic Hemisphere ($359.9442\ \mathrm{deg} > l > 179.9442\ \mathrm{deg}$).[^raw] Starting from 26,682 extended X-ray sources in the [eSASS](../entities/esass.md) soft-band catalog and performing optical confirmation over the DESI Legacy Survey DR9 and DR10 footprint (after masking Galactic and foreground contaminants), the primary catalog comprises 12,247 confirmed clusters and groups across an effective area of $13{,}116\ \mathrm{deg}^2$.[^raw]

To support precision [cluster cosmology](../concepts/cluster-cosmology.md), the authors also define a stricter cosmology sample of 5,259 clusters in the $12{,}791\ \mathrm{deg}^2$ overlap with DESI Legacy Survey DR10-south, achieving $\sim 95\%$ purity with reduced reliance on optical richness cleaning.[^raw] X-ray properties—including count rate, flux, luminosity, ICM temperature, gas mass, total mass, gas mass fraction, and $Y_X$—are derived via forward modeling within $300\ \mathrm{kpc}$ and $R_{500}$ apertures with Galactic absorption, $K$-factor, and X-ray background treatments.[^raw] Accounting for survey completeness and purity through the selection function, the measured $\log N\text{--}\log S$ and X-ray luminosity function (XLF) agree broadly with previous X-ray surveys and show no significant XLF evolution over $0.003 < z < 1.3$.[^raw]

## Key Claims & Measurements
- **Primary eRASS1 catalog:** 12,247 optically confirmed galaxy groups and clusters detected in $0.2\text{--}2.3\ \mathrm{keV}$ over $13{,}116\ \mathrm{deg}^2$ with $\mathrm{EXT} > 0$, $\mathrm{EXT\_LIKE} > 3$, and $\mathrm{DET\_LIKE\_0} > 5$.[^raw]
- **Discovery fraction:** 8,361 clusters ($68\%$) are new discoveries without known counterparts in cross-matched X-ray, SZ, and optical catalogs.[^raw]
- **Redshift and mass coverage:** Spans $0.003 < z < 1.32$ with median $z_{\rm best, med} = 0.31$; the abstract reports a mass range of $5 \times 10^{12}\ M_{\rm sun}$ to $2 \times 10^{15}\ M_{\rm sun}$, while the conclusions report $10^{12}\ M_{\rm sun}$ to $4 \times 10^{15}\ M_{\rm sun}$ with a median of $3.2 \times 10^{14}\ M_{\rm sun}$.[^raw]
- **Primary purity and flux limit:** Estimated purity is $86\%$ at an approximate flux limit of $4 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$; a mixture model cleaning method using X-ray and optical properties raises purity to $95\%$.[^raw]
- **Cosmology sample:** 5,259 clusters with $\mathrm{EXT\_LIKE} > 6$ in $12{,}791\ \mathrm{deg}^2$ of DESI Legacy Survey DR10-south, achieving $\sim 95\%$ purity ($<5\%$ contamination); raising the cut to $\mathrm{EXT\_LIKE} > 10$ yields $98\%$ purity while reducing the sample size by $\sim 3\times$.[^raw]
- **Soft-band parent catalog:** 1,277,486 total X-ray sources with $\mathrm{DET\_LIKE\_0} > 5$, of which 26,682 ($\sim 2\%$) are extended ($\mathrm{EXT} > 0$, $\mathrm{EXT\_LIKE} > 3$).[^raw]
- **Cross-survey luminosity comparison:** Band-averaged luminosities agree for 62 clusters common to eFEDS and eRASS1, whereas eRASS1 luminosities for massive clusters are on average $\sim 15\%$ lower than [Chandra X-ray Observatory](../entities/chandra.md) measurements.[^raw]
- **X-ray luminosity function:** Measured across $[5 \times 10^{41}\text{--}2 \times 10^{45}]\ \mathrm{erg\ s^{-1}}$ in 18 logarithmic bins ($\ge 10$ clusters per bin), consistent within $2\sigma$ across three redshift bins ($0.003 < z_{\rm best} < 0.3$, $0.3 < z_{\rm best} < 0.6$, $z_{\rm best} > 0.6$) and in broad agreement with WARPS, XXL, [COSMOS](../entities/cosmos.md), and SPIDERS.[^raw]

## Key Equations & Formalism
- **Primary and cosmology X-ray extent selection criteria:**
  $$\mathrm{EXT} > 0, \quad \mathrm{EXT\_LIKE} > 3, \quad \mathrm{DET\_LIKE\_0} > 5 \quad (\text{primary}); \qquad \mathrm{EXT\_LIKE} > 6 \quad (\text{cosmology})$$
  where $\mathrm{EXT}$ is the source extent from PSF-convolved $\beta$-model fitting (core radius $r_c$ varied between $8\arcsec$ and $60\arcsec$), $\mathrm{EXT\_LIKE}$ is the extent likelihood, and $\mathrm{DET\_LIKE\_0}$ is the $0.2\text{--}2.3\ \mathrm{keV}$ detection likelihood.[^raw]
- **X-ray luminosity function (XLF) selection-corrected formalism** (detailed intermediate derivations were truncated in the provided source excerpt):
  $$\frac{\mathrm{d}N}{\mathrm{d}L}, \quad P_{\rm det}(L_j, z_j), \quad V_{{\rm eff},j}[L_j, F_{\rm lim}, A]$$
  where $L_j$ and $z_j$ are the luminosity and redshift of cluster $j$, $P_{\rm det}(L_j, z_j)$ is the sky-averaged detection probability from the selection function, and $V_{{\rm eff},j}$ is the survey-effective volume for flux limit $F_{\rm lim} = 5\times 10^{-14}$ (in the text's flux units) and survey area $A = 13{,}116\ \mathrm{deg}^2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm best}$ | Best cluster redshift estimate | dimensionless |
| $z_{\rm best, med}$ | Median cluster redshift of the sample | dimensionless |
| $R_{500}$ | Overdensity radius enclosing $500\times$ critical density | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $r_c$ | $\beta$-model core radius in PSF fitting | arcsec ($8\arcsec\text{--}60\arcsec$) |
| $Y_X$ | X-ray mass proxy (product of gas mass and ICM temperature) | $M_\odot\ \mathrm{keV}$ |
| $L_j$ | Cluster X-ray luminosity of the $j$-th cluster | $\mathrm{erg\ s^{-1}}$ |
| $P_{\rm det}(L_j, z_j)$ | Sky-averaged cluster detection probability | dimensionless |
| $V_{{\rm eff},j}$ | Survey-effective volume for cluster $j$ | $\mathrm{Mpc}^3$ (comoving) |
| $F_{\rm lim}$ | Survey flux limit used in XLF volume calculation | $\mathrm{erg\ s^{-1}\ cm^{-2}}$ |
| $A$ | Effective survey sky coverage | $\mathrm{deg}^2$ |
| $\mathrm{EXT\_LIKE}$ | X-ray source extent likelihood (`EXT_LIKE`) | dimensionless |
| $\mathrm{DET\_LIKE\_0}$ | Soft-band X-ray detection likelihood (`DET_LIKE_0`) | dimensionless |

## Data, Mocks & Tools Used
- [SRG/eROSITA](../entities/erosita.md) — First All-Sky Survey (eRASS1) $0.2\text{--}2.3\ \mathrm{keV}$ event data, images, and exposure maps ($3.6 \times 3.6\ \mathrm{deg}^2$ tiles, $4\arcsec$ pixels)[^raw]
- [eSASS](../entities/esass.md) — Standard eROSITA Science Analysis Software System (`eSASSusers_211214_0_4`), including `ermldet` PSF-convolved $\beta$-model fitting[^raw]
- [DECaLS](../entities/decals.md) — Dark Energy Camera Legacy Survey component of DESI Legacy Survey DR9/DR10 used for optical confirmation[^raw]
- **BASS** (`entities/bass`, candidate) and **MzLS** (`entities/mzls`, candidate) — Northern optical imaging components of the DESI Legacy Surveys[^raw]
- **Astropy**, **SciPy**, **NumPy**, **Matplotlib** — Python packages used for analysis and plotting[^raw]

## Entities Mentioned
- [SRG/eROSITA](../entities/erosita.md) — Soft X-ray telescope aboard SRG conducting eRASS1 and eFEDS
- [eSASS](../entities/esass.md) — Data reduction and source detection pipeline
- [DECaLS](../entities/decals.md) — Optical imaging survey in DESI Legacy Survey DR9/DR10
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Prior all-sky X-ray survey (NORAS, REFLEX, WARPS)
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory used for flux/luminosity cross-calibration
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory (XXL Survey) compared in $\log N\text{--}\log S$ and XLF
- [COSMOS](../entities/cosmos.md) — Chandra $2\ \mathrm{deg}^2$ survey compared in XLF
- [SDSS](../entities/sdss.md) — SDSS-V spectroscopic follow-up program
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak lensing follow-up referenced from eFEDS studies
- [Planck Collaboration / CMB](../entities/planck.md) — SZ cluster survey context
- **eFEDS** (`entities/efeds`, candidate) — $140\ \mathrm{deg}^2$ eROSITA performance verification survey
- [4MOST](../entities/4most.md) — Spectroscopic optical follow-up program
- **SPIDERS** (`entities/spiders`, candidate) — Spectroscopic identification survey compared in XLF
- **WARPS** (`entities/warps`, candidate) — Wide Angle ROSAT Pointed Survey compared in XLF
- [XXL Survey](../entities/xxl.md) — $\sim 50\ \mathrm{deg}^2$ XMM-Newton survey compared in XLF and $\log N\text{--}\log S$

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary science driver via cluster abundance and mass function evolution
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical mass distribution constrained by eRASS1 counts
- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — Optical richness contamination avoided via strict X-ray `EXT_LIKE` selection
- [Stacked Cluster Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak lensing mass calibration context for eFEDS and eRASS1
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint X-ray, optical, and SZ cluster comparison and calibration
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological acceleration and growth-of-structure tests
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Complementary geometrical cosmological probe
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Optical confirmation and cluster redshift estimation
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback and ICM thermodynamics context
- [Splashback Radius](../concepts/splashback-radius.md) — Galaxy distribution at cluster boundaries referenced from eFEDS
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF-convolved $\beta$-model fitting and telescope module noise suppression
- **X-ray Luminosity Function** (`concepts/x-ray-luminosity-function`, candidate) — Selection-corrected $\mathrm{d}N/\mathrm{d}L$ across $0.003 < z < 1.3$
- **X-ray Selection Function** (`concepts/x-ray-selection-function`, candidate) — Completeness and purity modeling $P_{\rm det}(L_j, z_j)$

## Limitations & Caveats
- **Chandra luminosity offset:** For massive clusters, eRASS1 luminosities are on average $\sim 15\%$ lower than [Chandra X-ray Observatory](../entities/chandra.md) measurements, representing an active calibration investigation.[^raw]
- **Depth inhomogeneity and ecliptic pole masking:** Vignetted exposure varies from $<0.1\ \mathrm{ks}$ at the ecliptic equator to $\sim 29\ \mathrm{ks}$ near the ecliptic pole, and a large fraction of the deep pole region is excluded due to missing DESI Legacy Survey coverage.[^raw]
- **Purity-completeness tradeoff:** The primary $\mathrm{EXT\_LIKE} > 3$ catalog retains $\sim 14\%$ contamination ($86\%$ purity) to maximize high-$z$ and group completeness, requiring either mixture-model cleaning or stricter cuts ($\mathrm{EXT\_LIKE} > 6$ or $> 10$) for cosmology.[^raw]
- **Misclassified point-source clusters:** Compact clusters and groups misclassified in the eRASS1 point-source sample are excluded here and deferred to a separate catalog.[^raw]

## Key Figures
- `fig1.png` — Distribution of extent likelihood $\mathrm{EXT\_LIKE}$ versus detection likelihood $\mathrm{DET\_LIKE\_0}$ for all 26,682 extended sources (`EXT > 0`) in the eRASS1 soft-band catalog.[^raw]
- `fig10a.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig10b.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig11.pdf` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig12a.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig12b.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig13.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig14a.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig14b.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig15.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig16.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig17.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig18.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig19.png` — Included in raw directory (caption in truncated middle section of source text).[^raw]
- `fig20a.pdf` — X-ray luminosity function of the full eRASS1 cluster sample compared with literature results from [COSMOS](../entities/cosmos.md), WARPS, XXL-100, XXL-C1, and SPIDERS.[^raw]

[^raw]: Bulbul, E. (2024). "The SRG/eROSITA All-Sky Survey. The first catalog of galaxy clusters and groups in the Western Galactic Hemisphere." 2024A&A...685A.106B.
