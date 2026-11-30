---
type: Source
title: "Euclid: I. Overview of the Euclid mission"
description: "Overview of the ESA Euclid mission, its VIS and NISP instruments, survey architecture, commissioning results, and cosmological and legacy science objectives."
tags: ["cosmology", "euclid", "weak-lensing", "galaxy-clustering", "space-mission", "author-selection"]
author_selection: true
aliases: ["2025A&A...697A...1E", "2405.13491"]
bibcode: "2025A&A...697A...1E"
arxiv: "2405.13491"
doi: "10.1051/0004-6361/202450810"
year: 2025
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...697A...1E"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...697A...1E"
    title: "Euclid: I. Overview of the Euclid mission"
    author: "human:euclid"
    last_modified: "2025-01-01T00:00:00Z"
---

# Euclid Collaboration (2025): Euclid: I. Overview of the Euclid mission

## Summary

Launched on 1 July 2023 into an orbit around the Sun–Earth Lagrange point L2, the **Euclid** mission is designed to measure the growth of cosmic structure over a significant fraction of the age of the Universe and thereby probe the origin of accelerated cosmic expansion, test deviations from General Relativity (GR), examine inflationary scenarios, and constrain the $\Lambda$CDM model.[^raw] The spacecraft carries two instruments sharing a common field of view (FOV) of about $0.54\,\mathrm{deg}^2$: the optical VIS imager for diffraction-limited shape measurements of roughly $1.5\times 10^9$ galaxies, and the Near-Infrared Spectrometer and Photometer (NISP) for near-infrared imaging ($Y_{\rm E}$, $J_{\rm E}$, and $H_{\rm E}$) and slitless spectroscopy.[^raw]

Over its nominal six-year mission, Euclid executes the Euclid Wide Survey (EWS) across $14\,000\,\mathrm{deg}^2$ of extragalactic sky and the Euclid Deep Survey (EDS) across $53\,\mathrm{deg}^2$ in the Euclid Deep Fields (EDFs), alongside dedicated calibration fields.[^raw] Following commissioning—during which stray light at certain spacecraft aspect angles (AAs) required an overhaul of the observing plan with a modest reduction in survey speed—and a 24-hour Early Release Observations (ERO) programme, the scientific survey began on 14 February 2024 at a rate of approximately $10\,\mathrm{deg}^2\,\mathrm{day}^{-1}$.[^raw]

Beyond its primary cosmological probes of weak gravitational lensing and galaxy clustering, Euclid delivers legacy datasets for extragalactic astrophysics, Galactic science, microlensing synergies with the *Nancy Grace Roman Space Telescope*, and Solar System science.[^raw] In particular, the four-cycle observing sequence of VIS and NISP exposures enables the serendipitous detection and near-infrared colour and light-curve characterisation of high-inclination Solar System objects (SSOs), complementing optical surveys such as *Gaia* and the Vera C. Rubin Observatory / LSST.[^raw]

## Key Claims & Measurements

- **Launch and nominal mission:** Euclid launched on 1 July 2023 into an L2 orbit with a nominal mission duration of 6 years; regular scientific survey operations began on 14 February 2024 at a survey rate of $\sim 10\,\mathrm{deg}^2\,\mathrm{day}^{-1}$.[^raw]
- **Survey footprints:** The Euclid Wide Survey (EWS) covers $14\,000\,\mathrm{deg}^2$ of extragalactic sky, while the Euclid Deep Survey (EDS) covers $53\,\mathrm{deg}^2$.[^raw]
- **Instrument capabilities:** VIS and NISP share a common $\mathrm{FOV} \approx 0.54\,\mathrm{deg}^2$; VIS is designed to measure shapes for approximately 1.5 billion galaxies, paired with NISP near-IR photometry ($Y_{\rm E}$, $J_{\rm E}$, $H_{\rm E}$) and spectroscopy.[^raw]
- **Public data release schedule:** First public data releases are planned for early 2025 (a single visit over the EDFs) and mid-2026 (approximately $2500\,\mathrm{deg}^2$ of the EWS).[^raw]
- **Roman Galactic Bulge Time Domain Survey (GBTDS) synergy:** Covering the Roman GBTDS area requires 9 Euclid pointings (up to 42 hours using four standard Reference Observing Sequence, ROS, cycles per pointing) accessible for up to 23 days near the spring and autumn equinoxes; early Euclid precursor imaging extends the proper-motion baseline from 5 years to 8 years, improving planet mass measurement precision via PSF skewness by $(8/5)^3 \simeq 4$.[^raw]
- **Solar System objects:** Approximately $150\,000$ SSOs are predicted to be observed serendipitously over the mission, predominantly at high ecliptic inclinations because the EWS avoids low ecliptic latitudes.[^raw]

## Key Equations & Formalism

- **Proper-motion planet mass precision scaling (Roman–Euclid synergy):** Measurement precision for proper-motion-based microlensing events relying on PSF skewness scales with the cube of the observation time baseline $t$:
  $$\left(\frac{t_{\mathrm{Euclid+Roman}}}{t_{\mathrm{Roman}}}\right)^3 = \left(\frac{8\,\mathrm{yr}}{5\,\mathrm{yr}}\right)^3 \simeq 4$$
  where $t_{\mathrm{Roman}} = 5\,\mathrm{yr}$ is the baseline of Roman alone and $t_{\mathrm{Euclid+Roman}} = 8\,\mathrm{yr}$ is the extended baseline with first-year Euclid precursor observations.[^raw]
- *(No additional numbered theoretical equations appear in the provided excerpt of this mission-overview paper.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Lambda\mathrm{CDM}$ | Standard cosmological model with cosmological constant $\Lambda$ and cold dark matter | dimensionless model |
| $\mathrm{FOV}$ | Common field of view of VIS and NISP ($\approx 0.54$) | $\mathrm{deg}^2$ |
| $Y_{\rm E}$ | Euclid NISP near-infrared photometric passband | filter / AB mag |
| $J_{\rm E}$ | Euclid NISP near-infrared photometric passband | filter / AB mag |
| $H_{\rm E}$ | Euclid NISP near-infrared photometric passband | filter / AB mag |
| $\mathrm{AA}$ | Spacecraft solar aspect angle | $\mathrm{deg}$ |
| $t$ | Observation time baseline for microlensing proper-motion measurements | $\mathrm{yr}$ |

## Data, Mocks & Tools Used

- [Euclid](../entities/euclid.md) — Space mission orbiting L2, acquiring optical and near-IR imaging and spectroscopy.[^raw]
- **VIS** (`entities/vis`, candidate) — Optical imager delivering diffraction-limited shapes for $\sim 1.5\times 10^9$ galaxies.[^raw]
- **NISP** (`entities/nisp`, candidate) — Near-infrared spectrometer and photometer providing $Y_{\rm E}$, $J_{\rm E}$, $H_{\rm E}$ imaging and slitless spectroscopy.[^raw]
- **Euclid Wide Survey (EWS)** (`entities/euclid-wide-survey`, candidate) — $14\,000\,\mathrm{deg}^2$ primary cosmological survey.[^raw]
- **Euclid Deep Survey (EDS)** (`entities/euclid-deep-survey`, candidate) — $53\,\mathrm{deg}^2$ deep survey over the Euclid Deep Fields.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Ground-based optical survey highlighted for joint Solar System object colour and orbit determination with Euclid.[^raw]

## Entities Mentioned

- [Euclid](../entities/euclid.md) — Primary space mission described in this overview.[^raw]
- **VIS** (`entities/vis`, candidate) — Visual imaging instrument on Euclid.[^raw]
- **NISP** (`entities/nisp`, candidate) — Near-infrared imaging and spectroscopic instrument on Euclid.[^raw]
- **Euclid Wide Survey (EWS)** (`entities/euclid-wide-survey`, candidate) — $14\,000\,\mathrm{deg}^2$ extragalactic survey.[^raw]
- **Euclid Deep Survey (EDS)** (`entities/euclid-deep-survey`, candidate) — $53\,\mathrm{deg}^2$ deep survey.[^raw]
- **Nancy Grace Roman Space Telescope** (`entities/roman-space-telescope`, candidate) — Space mission whose GBTDS microlensing fields benefit from Euclid precursor imaging.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Complementary optical survey for 5–6 million SSOs and joint Euclid analyses.[^raw]
- [Gaia](../entities/gaia.md) — Space astrometry/spectrophotometry mission providing optical reflectance spectra for $>60\,000$ SSOs.[^raw]
- [VISTA](../entities/vista.md) — ESO survey telescope (VHS survey) providing prior NIR broad-band colours for $34\,998$ SSOs.[^raw]

## Concepts Covered

- **Weak Gravitational Lensing** (`concepts/weak-gravitational-lensing`, candidate) — Primary cosmological probe enabled by VIS galaxy shape measurements.[^raw]
- **Galaxy Clustering** (`concepts/galaxy-clustering`, candidate) — Primary cosmological probe enabled by NISP spectroscopy and photometry.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF skewness measurements for microlensing proper motions and diffraction-limited optical PSF control.[^raw]
- **Solar System Objects** (`concepts/solar-system-objects`, candidate) — Serendipitous detection, NIR colours, phase effects, and hour-long light curves of high-inclination SSOs.[^raw]

## Limitations & Caveats

- **Stray light and aspect-angle constraints:** Commissioning revealed elevated stray light over a wide range of spacecraft aspect angles, requiring an overhaul of the observing plan and a more restricted orientation range, causing a modest reduction in survey speed.[^raw]
- **Solar aspect-angle windows for Roman GBTDS:** Pointing restrictions limit Euclid access to the Roman GBTDS fields to periods of up to 23 days near the spring and autumn equinoxes.[^raw]
- **SSO phase-angle and ecliptic-latitude biases:** Euclid's observing geometry introduces high phase angles that can affect SSO colours, and avoidance of low ecliptic latitudes biases the Euclid SSO sample toward high-inclination populations and reduces total SSO counts relative to ecliptic-plane surveys.[^raw]

## Key Figures

- `AllSkyEuclid.MollweideReferenceSurvey.MOL.article.jpg` — All-sky Mollweide projection of the Euclid reference survey footprint.[^raw]
- `AllSkyEuclid.MollweideTrueSkyEWS.MOL.jpg` — All-sky Mollweide projection of the Euclid Wide Survey footprint on the sky.[^raw]
- `NISP_FM_open3_clip.png` — Flight model hardware view of the NISP instrument.[^raw]
- `1d-spectrum.png` — Example 1D spectrum illustrating NISP spectroscopic capability.[^raw]
- `EUDF_cutout.jpg` — Image cutout from a Euclid Deep Field.[^raw]
- `M0416_EWS_NEW2.png` — Euclid Wide Survey imaging cutout of the galaxy cluster MACS J0416.[^raw]
- `DPS_overview_cropped.pdf` — Overview diagram of the Euclid Data Processing System / survey architecture.[^raw]
- `FS2_WL_overview.png` — Weak lensing overview from the Flagship 2 simulation.[^raw]
- `Fiducial-Photo-d-d.pdf` — Fiducial photometric galaxy clustering forecast.[^raw]
- `Fiducial-Photo-g_e-g_e.pdf` — Fiducial photometric weak lensing (cosmic shear) forecast.[^raw]
- `Fiducial-spectro.pdf` — Fiducial spectroscopic galaxy clustering forecast.[^raw]
- `GCphot-nonlinear.pdf` — Photometric galaxy clustering nonlinear-scale modelling comparison.[^raw]
- `HOWLS_rescaled.pdf` — Rescaled galaxy-lensing / survey forecast comparison.[^raw]
- `ISTL_Pell_NoPurityCorrection_z1p5.pdf` — Angular power spectrum $P(\ell)$ forecast at $z=1.5$ without purity correction.[^raw]
- `NNPZ.png` — Nearest-neighbour photometric redshift (NNPZ) diagnostic plot.[^raw]

[^raw]: Euclid Collaboration (2025). "Euclid: I. Overview of the Euclid mission." 2025A&A...697A...1E.
