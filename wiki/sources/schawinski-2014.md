---
type: Source
title: "The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies"
description: "Using SDSS, GALEX, and Galaxy Zoo visual morphologies, this paper demonstrates that the optical green valley is a superposition of two distinct quenching pathways: rapid gas-reservoir destruction in early-type galaxies and slow gas exhaustion in late-type galaxies."
tags: ["galaxy-evolution", "galaxy-quenching", "galaxy-morphology"]
aliases: ["2014MNRAS.440..889S", "1402.4814"]
bibcode: "2014MNRAS.440..889S"
arxiv: "1402.4814"
doi: "10.1093/mnras/stu327"
year: 2014
first_author: "Schawinski, Kevin"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.440..889S"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.440..889S"
    title: "The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies"
    author: "human:schawinski"
    last_modified: "2014-01-01T00:00:00Z"
---

# Schawinski (2014): The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies

## Summary
This study combines optical photometry and spectroscopy from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7, ultraviolet photometry from [GALEX](../entities/galex.md), and citizen-science visual morphologies from **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) to investigate star-formation quenching in low-redshift ($0.02 < z < 0.05$) galaxies.[^raw] By separating the $u - r$ colour-mass diagram by morphology, the paper demonstrates that the optical "green valley" is not a single transitional population through which most star-forming galaxies pass on their way to the red sequence.[^raw] Instead, colour bimodality in the total galaxy population arises from the superposition of two morphologically distinct distributions: late-type galaxies form a continuous, unimodal distribution peaking in the blue cloud and extending smoothly into the red sequence, whereas early-type galaxies cluster strongly on the red sequence with a $\sim 10\%$ tail extending into the blue cloud.[^raw]

Using dust-corrected UV-optical colours as stellar population clocks to measure the rate of change of specific star formation rate ($\frac{d}{dt}\,\mathrm{sSFR}$), the authors identify two fundamentally different quenching pathways.[^raw] Late-type galaxies quench slowly ($\tau_{\mathrm{quench}} > 1~\mathrm{Gyr}$) after their cosmic supply of cold gas is shut off—potentially at a critical dark matter halo mass around $10^{12}~M_\odot$—leaving them to exhaust their remaining gas reservoir over several gigayears while retaining their disk morphology.[^raw] In contrast, early-type galaxies undergo rapid quenching ($\tau_{\mathrm{quench}} < 250~\mathrm{Myr}$) accompanied by a near-simultaneous morphological transformation from disk to spheroid, consistent with gas-rich major mergers and rapid gas-reservoir destruction via stellar processes and/or [Baryonic Feedback](../concepts/baryonic-feedback.md) from active galactic nuclei (AGN).[^raw]

## Key Claims & Measurements
- **Sample selection and completeness:** The approximately mass-limited parent sample spans $0.02 < z < 0.05$ and $M_{z,\mathrm{Petro}} < -19.50~\mathrm{AB}$ from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7, with [GALEX](../entities/galex.md) UV photometry matched for $71\%$ of the sample.[^raw]
- **Morphological breakdown:** Using the **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) `clean` criterion ($\ge 80\%$ volunteer agreement), $18\%$ of the sample are early-type galaxies, $34\%$ are late-type galaxies, $45\%$ are indeterminate-type galaxies (predominantly composite bulge-disk systems near the S0/Sa locus), and $3\%$ are mergers.[^raw]
- **Absence of a morphological green valley:** Neither early-type nor late-type galaxies exhibit a colour-bimodality dip in the $u - r$ colour-mass diagram; late-type galaxies form a single unimodal sequence from the blue star-forming main sequence to the red sequence, while early-type galaxies populate the red sequence with a $\sim 10\%$ (by number) tail reaching the blue cloud at lower stellar masses.[^raw]
- **Distinct quenching timescales:** Dust-corrected UV-optical colours show that early-type galaxies quench rapidly with a characteristic timescale $\tau_{\mathrm{quench}} < 250~\mathrm{Myr}$ (transiting from blue cloud to red sequence in $\sim 1~\mathrm{Gyr}$ as fast as stellar evolution permits), whereas late-type galaxies quench gradually with $\tau_{\mathrm{quench}} > 1~\mathrm{Gyr}$ and remain off the main sequence for several gigayears before reaching green or red optical colours.[^raw]
- **K-correction scale:** The typical $u - r \rightarrow {}^{0.0}u - r$ K-correction to $z = 0.0$ is $\sim 0.05~\mathrm{mag}$ and does not significantly alter the results.[^raw]
- **Critical halo mass and AGN timing:** In late-type galaxies, cosmic gas-supply cutoff may occur at a halo mass of $\sim 10^{12}~M_\odot$, and optical AGN emission appears predominantly *after* quenching during the slow exponential decline phase; in early-type galaxies, visible AGN radiation appears in the green valley for hundreds of Myr *after* the rapid gas-destruction event.[^raw]

## Key Equations & Formalism
- **Sample selection cuts** defining the volume- and luminosity-limited low-redshift galaxy sample:
  $$0.02 < z < 0.05, \qquad M_{z,\mathrm{Petro}} < -19.50\;\mathrm{AB}$$
  where $z$ is the spectroscopic redshift and $M_{z,\mathrm{Petro}}$ is the Petrosian $z$-band absolute magnitude.[^raw]
- **Quenching rate and exponential star-formation decline** off the star-formation main sequence:
  $$\mathrm{SFR}(t) \propto \exp\!\left(-\frac{t - t_{\mathrm{quench}}}{\tau_{\mathrm{quench}}}\right)$$
  where $\tau_{\mathrm{quench}}$ measures the timescale over which $\mathrm{sSFR}$ declines ($\frac{d}{dt}\,\mathrm{sSFR}$), with $\tau_{\mathrm{quench}} < 250~\mathrm{Myr}$ for early-type galaxies and $\tau_{\mathrm{quench}} > 1~\mathrm{Gyr}$ for late-type galaxies.[^raw]
- **Standard $\Lambda$CDM cosmology** adopted throughout the analysis:
  $$\Omega_m = 0.3, \qquad \Omega_\Lambda = 0.7, \qquad H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$$
  (note: the paper text prints $\mathrm{H_0} = 70~\mathrm{km^{-1}~s^{-1}}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Galaxy spectroscopic redshift | dimensionless ($0.02 < z < 0.05$) |
| $M_{z,\mathrm{Petro}}$ | Petrosian $z$-band absolute magnitude | AB mag ($< -19.50$) |
| $u - r$ | Optical colour index | AB mag (K-corrected to ${}^{0.0}u - r$) |
| $\mathrm{E}(B-V)$ | Stellar continuum internal dust reddening | mag |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $\mathrm{SFR}$ | Star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ |
| $\tau_{\mathrm{quench}}$ | Characteristic star-formation quenching timescale | Myr or Gyr |
| $M_{\mathrm{BH}}$ | Supermassive black hole mass | $M_\odot$ |
| $L/L_{\mathrm{Edd}}$ | Black hole Eddington ratio | dimensionless |
| $L[\mathrm{O\,\textsc{iii}}]$ | $[\mathrm{O\,\textsc{iii}}]~\lambda 5007$ emission-line luminosity | $\mathrm{erg\,s^{-1}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 optical photometry and spectroscopy providing the parent galaxy sample.[^raw]
- [GALEX](../entities/galex.md) — Ultraviolet photometry matched via the Virtual Observatory for $71\%$ of the sample.[^raw]
- **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) — Galaxy Zoo 1 citizen-science visual morphological classifications using the `clean` ($\ge 80\%$ agreement) threshold.[^raw]
- [2MASS](../entities/2mass.md) — Near-infrared magnitudes ($J$-band) obtained via NYU-VAGC for $ugJ$ colour-colour diagnostics.[^raw]
- **NYU-VAGC** (`entities/nyu-vagc`, candidate) — Source of $z = 0.0$ K-corrections and matched 2MASS photometry.[^raw]
- **MPA-JHU Catalog** (`entities/mpa-jhu`, candidate) — Aperture- and extinction-corrected star formation rates and stellar masses.[^raw]
- **GANDALF** (`entities/gandalf`, candidate) — Spectral fitting code used for stellar continuum dust extinction $\mathrm{E}(B-V)$ and emission-line/AGN classifications.[^raw]
- **TOPCAT** (`entities/topcat`, candidate) — Virtual Observatory cross-matching of multi-wavelength catalogs.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging and spectroscopic survey.[^raw]
- [2MASS](../entities/2mass.md) — Near-infrared photometric survey.[^raw]
- [GALEX](../entities/galex.md) — Ultraviolet space telescope survey.[^raw]
- **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) — Citizen-science morphological classification project.[^raw]
- **NYU-VAGC** (`entities/nyu-vagc`, candidate) — Value-added galaxy catalog for K-corrections and multi-band matching.[^raw]
- **MPA-JHU Catalog** (`entities/mpa-jhu`, candidate) — SDSS derived stellar mass and SFR catalog.[^raw]
- **GANDALF** (`entities/gandalf`, candidate) — Gas and absorption line fitting code.[^raw]
- **TOPCAT** (`entities/topcat`, candidate) — Catalog cross-matching tool.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central topic of the paper, demonstrating two distinct morphological quenching modes (slow gas exhaustion in disks vs. rapid gas-reservoir destruction in spheroids).[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Role of stellar winds and AGN feedback (radiative, kinetic, or obscured) in destroying cold gas reservoirs during rapid early-type quenching.[^raw]
- **Star Formation Main Sequence** (`concepts/star-formation-main-sequence`, candidate) — Tight correlation between $M_*$ and $\mathrm{SFR}$ from which quenching galaxies depart.[^raw]
- **Green Valley** (`concepts/green-valley`, candidate) — Intermediate colour space in the $u - r$ colour-mass diagram shown to be a superposition of distinct morphological populations.[^raw]

## Limitations & Caveats
- **Dwarf ellipticals excluded:** The luminosity cut ($M_{z,\mathrm{Petro}} < -19.50~\mathrm{AB}$) excludes dwarf elliptical galaxies, whose quenching pathways may differ significantly.[^raw]
- **Indeterminate morphology class:** $45\%$ of the sample falls into the indeterminate category (primarily composite bulge-disk systems near S0/Sa), which mostly follow late-type quenching behaviour, with a small fraction of misclassified early types.[^raw]
- **Dust-reddened spirals:** Even after stellar-continuum $\mathrm{E}(B-V)$ correction and $ugJ$ colour-colour separation, some red late-type galaxies are dust-reddened star-forming systems rather than passively evolving disks.[^raw]
- **Observability of early-type quenching trigger:** Because visible AGN radiation appears only after galaxies reach the green valley, any AGN feedback responsible for destroying the cold gas reservoir during the merger phase must be short-lived, heavily obscured, or radiatively inefficient (kinetic).[^raw]
- **Long delay in late-type quenching:** Because several gigayears elapse between cosmic gas cutoff and arrival in the green valley, local green/red late-type galaxies do not directly capture the initial gas-cutoff event in action.[^raw]

## Key Figures
- `gallery.pdf` — Example $gri$ SDSS images ($51.2\arcsec \times 51.2\arcsec$) sorted by Galaxy Zoo morphology (early, indeterminate, late) across the blue cloud, green valley, and red sequence.[^raw]
- `colour_mass_gv.pdf` — Observed $u - r$ colour-mass diagram for all galaxies, early types, and late types, showing the absence of a green-valley dip within individual morphological classes.[^raw]
- `colour_mass_gv_nodust.pdf` — Reddening-corrected $u - r$ colour-mass diagram using GANDALF stellar continuum $\mathrm{E}(B-V)$ measurements.[^raw]
- `late_type_schema_v7.pdf` — Schematic diagram of the slow star-formation quenching pathway in late-type galaxies following cosmic gas-supply cutoff.[^raw]
- `early_type_schema_v6.pdf` — Schematic diagram of the rapid star-formation quenching and morphological transformation pathway in early-type galaxies.[^raw]
- Additional figures in raw bundle: `NUVu_qtime.pdf`, `NUVu_time.pdf`, `NUVur_diagram_indet.p.pdf`, `NUVur_diagram_indet.pdf`, `NUVur_diagram_nodust.pdf`, `NUVur_diagram_nodust_agn.pdf`, `colour_mass_env.pdf`, `colour_mass_ms_cut.pdf`, `main_sequence.pdf`, `nuvur_check.pdf`.[^raw]

[^raw]: Schawinski, Kevin (2014). "The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies." 2014MNRAS.440..889S.
