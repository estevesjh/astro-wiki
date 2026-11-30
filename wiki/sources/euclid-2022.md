---
type: Source
title: "Euclid preparation. I. The Euclid Wide Survey"
description: "Defines and optimizes the six-year Euclid Reference Survey (RSD_2021A), detailing the step-and-stare Wide Survey footprint (~14,514 deg^2), calibration schedule, sky-background Region-of-Interest, and expected photometric and spectroscopic depths."
tags: ["survey-design", "cosmology", "euclid", "author-selection"]
author_selection: true
aliases: ["2022A&A...662A.112E", "2108.01201"]
bibcode: "2022A&A...662A.112E"
arxiv: "2108.01201"
doi: "10.48550/arXiv.2108.01201"
year: 2022
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022A&A...662A.112E"
sources:
  - id: "raw"
    resource: "../../raw/2022A&A...662A.112E"
    title: "Euclid preparation. I. The Euclid Wide Survey"
    author: "human:euclid"
    last_modified: "2022-01-01T00:00:00Z"
---

# Euclid Collaboration (2022): Euclid preparation. I. The Euclid Wide Survey

## Summary
The European Space Agency's **Euclid** mission is designed to constrain dark energy and modified gravity through weak gravitational lensing and galaxy clustering over a six-year baseline from an orbit around the Sun–Earth Lagrange point L2.[^raw] This paper presents the construction of the Euclid Reference Survey Definition (`RSD_2021A`), which schedules the Euclid Wide Survey (EWS), Deep Fields (EDFs), and Auxiliary/calibration fields (EAFs/EDAs) in a step-and-stare observing mode subject to spacecraft pointing, straylight, sky-background, and calibration-cadence constraints.[^raw]

Each EWS pointing comprises a Reference Observation Sequence (ROS) of four dithered frames simulated at the pixel level to quantify effective sky coverage.[^raw] Using updated sky-background models to define the Euclid Region-of-Interest (RoI), purpose-built scheduling software first places the mandatory Auxiliary and Deep field observations and then tiles and schedules EWS transits across the RoI to prioritize low-background sky areas, maintain compact footprints, and preserve spacecraft thermal stability via a diffusion algorithm.[^raw]

The resulting `RSD_2021A` schedule achieves an EWS footprint of $14\,514\,\mathrm{deg}^2$ ($\approx 14\,500\,\mathrm{deg}^2$), fulfilling all operational constraints and serving as a close proxy for the final flight survey.[^raw] Although this falls $\sim 3\%$ ($486\,\mathrm{deg}^2$) short of the nominal $15\,000\,\mathrm{deg}^2$ target due to bright-star skipping, Galactic/ecliptic geometry, and increased calibration and dither times, the dark energy Figure of Merit (FoM) remains well above the mission requirement of 400.[^raw]

## Key Claims & Measurements
- **Total EWS footprint (`RSD_2021A`):** Covers $14\,514\,\mathrm{deg}^2$ ($\approx 14\,500\,\mathrm{deg}^2$) over the 6-year (2190-day) mission baseline, falling $486\,\mathrm{deg}^2$ ($\sim 3\%$, or 1.5 months of EWS time) short of the nominal $15\,000\,\mathrm{deg}^2$ goal.[^raw]
- **Annual EWS progression:** Cumulative EWS area grows as $2\,656\,\mathrm{deg}^2$ (Year 1, $18.3\%$), $5\,418\,\mathrm{deg}^2$ (Year 2, $37.3\%$), $8\,126\,\mathrm{deg}^2$ (Year 3, $56.0\%$), $10\,526\,\mathrm{deg}^2$ (Year 4, $72.5\%$), $12\,673\,\mathrm{deg}^2$ (Year 5, $87.3\%$), and $14\,514\,\mathrm{deg}^2$ (Year 6, $100.0\%$).[^raw]
- **Mission time allocation (`RSD_2021A`):** Out of 2190 total days, 1432 days are allocated to EWS observations, 427 days to calibrations, EDAs, and EDFs, 39 days to Science Operations Planning (SOP), and 292 days remain unallocated (accumulating with a 6-month periodicity where the Galactic and ecliptic planes intersect).[^raw]
- **Observing efficiency:** With a ROS duration close to $4400\,\mathrm{s}$ per field, a common field of view of $0.53\,\mathrm{deg}^2$, and a $3\%$ average field overlap, the effective EWS area increases at $10.1\,\mathrm{deg}^2\,\mathrm{day}^{-1}$; reaching $15\,000\,\mathrm{deg}^2$ under current overheads requires unallocated time $< 240$ days.[^raw]
- **Photometric and spectroscopic depths:** Estimated $5\sigma$ point-source AB magnitude limits are $26.2$ (visible) and $24.5$ (near-infrared); diffuse-emission surface brightness limits are $29.8\,\mathrm{mag\,arcsec^{-2}}$ (visible) and $28.4\,\mathrm{mag\,arcsec^{-2}}$ (near-infrared); and the spectroscopic $\mathrm{H}_\alpha$ line flux limit is $2\times 10^{-16}\,\mathrm{erg\,cm^{-2}\,s^{-1}}$ at $1600\,\mathrm{nm}$.[^raw]
- **Cosmological Figure of Merit (FoM):** For a $w_0$–$w_a$ CDM model with no external priors, the dark energy FoM scales from $500$ down to $\approx 480$ for `RSD_2021A`, comfortably exceeding the mission requirement of $\mathrm{FoM} > 400$.[^raw]
- **Euclid Deep Fields (EDF):** Companion deep fields cover $\approx 40\,\mathrm{deg}^2$ at substantially greater depth.[^raw]

## Key Equations & Formalism
- **Linear growth of large-scale structure:**
  $$\frac{{\rm d}\ln (\delta)}{{\rm d}\ln(a)} \, \simeq \, \Omega_{\rm m}^\gamma$$
  where $\delta \equiv \delta\rho/\rho$ is the matter density contrast, $a \equiv 1/(1+z)$ is the cosmic scale factor, $\Omega_{\rm m}$ is the mean matter density divided by the critical density, and $\gamma$ is the growth index ($\gamma \simeq 0.55$ for linear $\Lambda$CDM).[^raw]
- **Dark energy equation-of-state parameterization:**
  $$w = w_0 + w_a\,(1-a)$$
  where $w = p/(\rho c^2)$ is the dark energy equation-of-state parameter and $(w_0, w_a)$ are the Taylor-expansion coefficients around $a = 1$ used to define the $2\sigma$ dark energy FoM.[^raw]
- **EWS observing-time budget (`RSD_2021A`):**
  $$T_{\mathrm{EWS}} = 2190 - 427 - 39 - 292 = 1432\,\mathrm{days}$$
  accounting for total mission duration ($2190\,\mathrm{days}$), calibrations/EDAs/EDFs ($427\,\mathrm{days}$), SOP ($39\,\mathrm{days}$), and unallocated time ($292\,\mathrm{days}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cosmological redshift | dimensionless |
| $a$ | Cosmic scale factor, $1/(1+z)$ | dimensionless |
| $\delta$ | Matter density contrast, $\delta\rho/\rho$ | dimensionless |
| $\Omega_{\rm m}$ | Mean matter density in units of critical density | dimensionless |
| $\gamma$ | Linear structure growth index ($\simeq 0.55$ in $\Lambda$CDM) | dimensionless |
| $H(z)$ | Cosmic expansion rate (Hubble parameter) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $w(a)$ | Dark energy equation-of-state parameter, $p/(\rho c^2)$ | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state Taylor parameters | dimensionless |
| $\mathrm{FoM}$ | Dark energy Figure of Merit (inverse $2\sigma$ $w_0$–$w_a$ ellipse area) | dimensionless |
| $\mathrm{H}_\alpha$ | Hydrogen Balmer-alpha emission line | $1600\,\mathrm{nm}$ reference |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Space mission operating in step-and-stare mode at L2 with visible and near-infrared imaging and spectroscopy.[^raw]
- **Euclid Reference Survey (`RSD_2021A`)** (`entities/euclid-rsd-2021a`, candidate) — Purpose-built survey scheduling and pixel-level dither simulation framework.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Ground-based optical survey providing complementary observations for photometric redshifts (illustrated in transmission comparisons).[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — ESA cosmology mission conducting the EWS, EDFs, and EAFs/EDAs.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB observations cited for spatial flatness and cosmological context, and contrasted as a single-scanning all-sky mission.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Source of the dark energy Figure of Merit (FoM) definition (`Albrecht06`).[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Complementary ground-based survey for photometric redshifts.[^raw]
- [Herschel](../entities/herschel.md) — Contrasted as a typical pointed observatory mission.[^raw]
- [Gaia](../entities/gaia.md) — Contrasted as an all-sky mission with a single scanning strategy.[^raw]

## Concepts Covered
- **Dark Energy Equation of State & Figure of Merit** (`concepts/dark-energy-fom`, candidate) — $w_0$–$w_a$ parameterization and FoM scaling with survey area ($\approx 480$ vs. $500$ nominal).[^raw]
- **Survey Strategy & Tiling** (`concepts/survey-strategy`, candidate) — L2 step-and-stare scheduling, 4-frame dithering, RoI definition, thermal-stability diffusion algorithm, and bright-star skipping.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Telescope and instrument optimization for pristine PSF and reduced straylight, plus PSF calibration cadence constraints.[^raw]
- **Weak Gravitational Lensing** (`concepts/weak-lensing`, candidate) — Primary Euclid cosmological probe driving visible imaging depth ($26.2\,\mathrm{mag}$) and RoI quality.[^raw]
- **Galaxy Clustering** (`concepts/galaxy-clustering`, candidate) — Primary Euclid cosmological probe driving near-infrared $\mathrm{H}_\alpha$ spectroscopy ($2\times 10^{-16}\,\mathrm{erg\,cm^{-2}\,s^{-1}}$) and Galactic-plane avoidance.[^raw]

## Limitations & Caveats
- **Bright-star tile skipping:** In `RSD_2021A`, tiles affected by blinding stars are skipped entirely rather than shifted via local tessellations, contributing to the $486\,\mathrm{deg}^2$ shortfall.[^raw]
- **Incomplete PSF calibration cadence:** Stringent stability constraints prevent full insertion of all planned PSF calibrations in the final years of `RSD_2021A`; resolving this is expected to remove $\approx 10$ days ($\sim 100\,\mathrm{deg}^2$) from EWS coverage.[^raw]
- **Unallocated time from pointing constraints:** Sun-angle pointing limits and the intersection of the Galactic and ecliptic planes produce 292 unallocated days with a 6-month periodicity.[^raw]
- **Evolving reference solution:** `RSD_2021A` is a pre-launch proxy; final flight area may shift with ROS updates, calibration plan changes, overlap adjustments, or double exposures near the ecliptic plane.[^raw]

## Key Figures
- `AllSkyEuclid.DerivationEWS.CAR.Paper.pdf` — All-sky Cartesian projection illustrating the derivation of the Euclid Wide Survey footprint.[^raw]
- `AllSkyEuclid.EWSBlindingStarsCAR.CAR.Paper.pdf` — All-sky map of blinding stars impacting EWS tile selection.[^raw]
- `AllSkyEuclid.EuclidGround.CAR.Paper.pdf` — All-sky comparison of the EWS footprint with complementary ground-based survey coverage.[^raw]
- `AllSkyEuclid.EuclidWidePerYear.CAR.Paper.pdf` — Year-by-year progression of the EWS footprint across the six-year mission.[^raw]
- `AllSkyEuclid.ForegroundGalacticDust.CAR.Paper.pdf` — All-sky foreground Galactic dust map used in defining the RoI.[^raw]
- `AllSkyEuclid.LocalUniverseLSBNISP.CAR.Paper.pdf` — All-sky map highlighting low-surface-brightness NISP sensitivity across the local Universe.[^raw]
- `AllSkyEuclid.MollweideReferenceSurvey.MOL.Paper.pdf` — Mollweide projection of the `RSD_2021A` Euclid Reference Survey.[^raw]
- `AllSkyEuclid.TrueSkyEWS.CAR.Paper.pdf` — All-sky map of the true sky coverage achieved by the EWS.[^raw]
- `DithersMaps.png` — Pixel-level simulation of the four-frame EWS dither pattern and effective coverage.[^raw]
- `Euclid.EOL.2020.pdf` — End-of-life/mission timeline overview for Euclid survey operations.[^raw]
- `EuclidWide-ComplementaryObservations-TotalTransmissions.Rubin.GalaxySpectrum.pdf` — Total filter transmission curves comparing Euclid bands with Rubin Observatory complementary observations and a galaxy spectrum.[^raw]
- `FIG_GC_extrap_counts_map.pdf` — Extrapolated galaxy-clustering target counts map across the sky.[^raw]
- `FIG_dented_patchsource.pdf` — Illustration of dented/irregular patch geometry in survey tiling.[^raw]
- `FIG_example_tessellation.pdf` — Example sky tessellation used for EWS tile placement.[^raw]
- `FIG_instantaneous_visibility.pdf` — Instantaneous sky visibility window imposed by spacecraft Sun-angle constraints.[^raw]

[^raw]: Euclid Collaboration (2022). "Euclid preparation. I. The Euclid Wide Survey." 2022A&A...662A.112E.
