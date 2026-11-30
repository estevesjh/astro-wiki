---
type: Source
title: "Quenched fractions in the IllustrisTNG simulations: comparison with observations and other theoretical models"
description: "Quantifies how measurement choices and sample selection biases affect central and satellite quenched fractions in IllustrisTNG across 0 <= z <= 3, and compares TNG predictions against SDSS mocks and other theoretical models."
tags: ["galaxy-evolution", "galaxy-quenching", "hydrodynamical-simulations"]
aliases: ["2021MNRAS.506.4760D", "2008.00004"]
bibcode: "2021MNRAS.506.4760D"
arxiv: "2008.00004"
doi: "10.1093/mnras/stab1950"
year: 2021
first_author: "Donnari, Martina"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.506.4760D"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.506.4760D"
    title: "Quenched fractions in the IllustrisTNG simulations: comparison with observations and other theoretical models"
    author: "human:donnari"
    last_modified: "2021-01-01T00:00:00Z"
---

# Donnari (2021): Quenched fractions in the IllustrisTNG simulations: comparison with observations and other theoretical models

## Summary
This paper presents a systematic comparison of central and satellite galaxy quenched fractions in the [IllustrisTNG](../entities/illustristng.md) cosmological magneto-hydrodynamical simulations (chiefly TNG300, complemented by TNG100 and TNG50) against observational data and other theoretical models over $0 \leq z \leq 3$ and stellar masses $M_\star = 10^{9\text{--}12}\,M_\odot$.[^raw] It demonstrates how operational measurement choices—specifically the quenched definition, physical aperture, star formation rate (SFR) averaging timescale, and observational uncertainties on $M_\star$ and SFR—as well as sample selection effects such as 2D projection, central/satellite misclassification, and host or stellar mass distribution sampling, strongly shape inferred quenched fractions.[^raw]

By constructing mock catalogs matched to [SDSS](../entities/sdss.md) selection and group-finding procedures, the authors show that TNG yields global central and satellite quenched fractions at $z=0.1$ in broad quantitative agreement with observations, while agreement as a function of halocentric distance depends on both satellite stellar mass and host halo mass.[^raw] Comparing TNG against [Illustris](../entities/illustris.md), [EAGLE](../entities/eagle.md), **Hydrangea** (`entities/hydrangea`, candidate), **Romulus** (`entities/romulus`, candidate) (Romulus25/C), and the semi-analytical model **L-Galaxies** (`entities/l-galaxies`, candidate) reveals broad qualitative consensus at $z=0$ alongside substantial model-dependent divergences in transition mass scales, satellite trends, and $z=2$ high-mass quenching.[^raw]

## Key Claims & Measurements
- **Quenched definition sensitivity:** Different criteria to separate star-forming and quenched galaxies agree below $M_\star \sim 10^{10.5}\,M_\odot$ at $z=0$ ($\sim 10\%$ quenched for centrals and $\sim 80\%$ for satellites), but diverge above $\sim 10^{10.5}\,M_\odot$ by up to $70$ percentage points for centrals and $30$ percentage points for satellites.[^raw] At $z=2$, massive central quenched fractions at $M_\star \simeq 10^{11.5}\,M_\odot$ span $30\%$ (bending main sequence without extrapolation) to $80\%$ (linearly extrapolated main sequence), and $30\text{--}100\%$ ($60\text{--}100\%$) overall for centrals (satellites) above $\sim 10^{10.7}\,M_\odot$.[^raw]
- **Aperture and SFR timescale effects:** At $z \gtrsim 2$, measuring SFR within a larger physical aperture suppresses inferred quenched fractions of massive galaxies by up to $\sim 50$ percentage points.[^raw] Averaging SFR over $200\,\mathrm{Myr}$ or $1000\,\mathrm{Myr}$ versus instantaneous gas SFR has negligible impact at $z=0$, but becomes significant at $z > 2$ where SFRs and their variability are higher.[^raw]
- **Observational uncertainties and projection effects:** Adding observational uncertainties to theoretical $M_\star$ and SFR values alters both the normalization and the mass slope/trend of the quenched fraction.[^raw] Selecting satellites using 2D projected distances rather than 3D halocentric distances lowers satellite quenched fractions by $10\text{--}30$ percentage points (up to $10\%$ overall in the abstract summary), particularly for low-mass satellites ($M_\star \lesssim 10^{10.5}\,M_\odot$) and lower-mass hosts ($M_{200c} \lesssim 10^{14}\,M_\odot$).[^raw]
- **Mass distribution sampling:** Evaluating quenched fractions above a stellar mass threshold using a sample flat in $\log M_\star$ rather than a volume-limited sample biases inferred quenched fractions high by up to $\sim 20$ percentage points across all redshifts for all but the most massive samples.[^raw]
- **Comparison with SDSS and other models:** TNG predicts up to $\sim 80\%$ quenched centrals at $z=0$ and $\sim 80\text{--}90\%$ at $z=2$, higher than other theoretical models.[^raw] At $z=0$ in hosts of $M_{200c} = 10^{14\text{--}14.5}\,M_\odot$, TNG100, TNG300, and TNG50 yield nearly mass-independent satellite quenched fractions of $\sim 90\%$ ($\sim 30$ percentage points higher than [Illustris](../entities/illustris.md)), while [SDSS](../entities/sdss.md) mock comparisons agree best in intermediate group-mass hosts ($\lesssim 10^{13\text{--}14}\,M_\odot$) and worst for the lowest-mass satellites in $\sim 10^{12}\,M_\odot$ and $\sim 10^{14.5\text{--}15}\,M_\odot$ hosts.[^raw]

## Key Equations & Formalism
- **Fixed sSFR quenched threshold (low redshift):**
  $$\mathrm{sSFR} \leq 10^{-11}\,\mathrm{yr}^{-1}$$
  where $\mathrm{sSFR} \equiv \mathrm{SFR} / M_\star$ is the specific star formation rate; at $z=2$, this is shifted to $\log(\mathrm{sSFR}/\mathrm{yr}^{-1}) < -10$ to account for main-sequence evolution.[^raw]
- **Main-sequence offset quenched criterion:**
  $$\log_{10}(\mathrm{SFR}) \leq \log_{10}(\mathrm{SFR}_{\mathrm{MS}}(M_\star, z)) - 1\,\mathrm{dex}$$
  where $\mathrm{SFR}_{\mathrm{MS}}(M_\star, z)$ is iteratively determined in $0.2\,\mathrm{dex}$ stellar mass bins (either unextrapolated or linearly extrapolated from $M_\star = 10^{8\text{--}10.5}\,M_\odot$ or $10^{9\text{--}10.2}\,M_\odot$).[^raw]
- **Host halo and galaxy aperture definitions:**
  $$M_{200c} = M(< R_{200c}) \geq 10^{12}\,M_\odot, \qquad R_{\mathrm{ap}} = 2 R_{\mathrm{star,h}}$$
  where $R_{200c}$ encloses a mean density of $200$ times the critical density of the Universe, hosts are classified as groups ($10^{12\text{--}14}\,M_\odot$) or clusters ($>10^{14}\,M_\odot$), and $M_\star$ and instantaneous SFR are summed within twice the stellar half-mass radius $R_{\mathrm{star,h}}$.[^raw]
- **Resolution-limit SFR floor:**
  $$\mathrm{SFR}_{\mathrm{floor}} \in [10^{-5}, 10^{-4}]\,M_\odot\,\mathrm{yr}^{-1}$$
  randomly assigned to galaxies whose star formation falls below the simulation resolution limit ($\mathrm{SFR} \sim 0$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\star$ | Galaxy stellar mass within $2 R_{\mathrm{star,h}}$ | $M_\odot$ |
| $\mathrm{SFR}$ | Star formation rate (instantaneous gas or $200 / 1000\,\mathrm{Myr}$ stellar) | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_\star$) | $\mathrm{yr}^{-1}$ |
| $R_{\mathrm{star,h}}$ | Galaxy stellar half-mass radius | $\mathrm{kpc}$ (3D aperture $2 R_{\mathrm{star,h}}$) |
| $R_{200c}$ | Virial radius enclosing $200 \rho_{\mathrm{crit}}$ | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $M_{200c}$ | Total host halo mass within $R_{200c}$ | $M_\odot$ |
| $z$ | Cosmological redshift | dimensionless ($0 \leq z \leq 3$) |
| $m_{\mathrm{baryon}}$ | Simulation baryon mass resolution | $M_\odot$ |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — Primary cosmological magneto-hydrodynamical simulation suite (TNG300, TNG100, TNG50) with baryon mass resolutions $m_{\mathrm{baryon}} \sim 1.1\times 10^7$, $1.4\times 10^6$, and $8.5\times 10^4\,M_\odot$, respectively.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh magneto-hydrodynamics and gravity code used to run the IllustrisTNG simulations.[^raw]
- [Subfind](../entities/subfind.md) — Subhalo identification algorithm paired with Friends-of-Friends (FoF) halo finding to classify centrals and satellites.[^raw]
- [SDSS](../entities/sdss.md) — Primary low-redshift observational reference catalog, modeled via mock catalogs matching the selection and group-finding procedures of Wetzel et al. (2012, 2013).[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite analyzed (TNG300, TNG100, TNG50).
- [Illustris](../entities/illustris.md) — Predecessor simulation compared against TNG at $z=0$ and $z=2$.
- [EAGLE](../entities/eagle.md) — Hydrodynamical simulation compared in central and satellite quenched fraction trends.
- [Horizon-AGN](../entities/horizon-agn.md) — Large-volume cosmological hydrodynamical simulation referenced in the model landscape.
- [SIMBA](../entities/simba.md) — Cosmological hydrodynamical simulation referenced for galaxy quenching.
- **Hydrangea** (`entities/hydrangea`, candidate) — Cluster zoom-in simulation suite compared at $z=0$.
- **Romulus** (`entities/romulus`, candidate) — Hydrodynamical simulations (Romulus25 and RomulusC) compared for central and satellite quenching.
- [FABLE](../entities/fable.md) — Cosmological hydrodynamical simulation referenced in the introduction.
- **L-Galaxies** (`entities/l-galaxies`, candidate) — Munich semi-analytical model compared against TNG and other hydrodynamical simulations.
- [SDSS](../entities/sdss.md) — Low-redshift galaxy survey used for mock-matched satellite and central comparisons.
- [AREPO](../entities/arepo.md) — Simulation code underlying IllustrisTNG.
- [Subfind](../entities/subfind.md) — Substructure finder used to separate centrals and satellites.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus: central vs. satellite quenched fractions, mass quenching, and environmental quenching across $0 \leq z \leq 3$.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental gas stripping mechanism driving low-mass satellite quenching in groups and clusters.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supermassive black hole (AGN) thermal and kinetic feedback driving high-mass central and satellite quenching.
- [Projection Effects](../concepts/projection-effects.md) — 2D projected versus 3D halocentric distance selection reducing inferred satellite quenched fractions.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Sample stellar mass distribution effects (volume-limited vs. flat in $\log M_\star$) on redshift-dependent quenched fractions.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Host halo mass range ($M_{200c} \geq 10^{12}\,M_\odot$) and sampling impact on satellite quenched fractions.

## Limitations & Caveats
- **No synthetic observational SED/tracer forward modeling:** Star formation rates are taken directly from simulation gas cells or recent star-particle mass over $200$ and $1000\,\mathrm{Myr}$, rather than forward-modeled from synthetic spectra or photometric tracers.[^raw]
- **No green-valley or starburst classification:** Galaxies are strictly partitioned into star-forming and quenched populations without separating starbursts or transitional green-valley systems.[^raw]
- **Central sample includes backsplash galaxies:** Galaxies outside $R_{200c}$ that were previously satellites of a group or cluster are included in the central sample.[^raw]
- **Resolution-dependent SFR floor and sample variance:** Galaxies below the numerical SFR resolution limit are assigned random SFRs in $(10^{-5}\text{--}10^{-4})\,M_\odot\,\mathrm{yr}^{-1}$, and TNG50 suffers from small-volume sample variance at the high-mass end ($M_\star \gtrsim 10^{11}\,M_\odot$).[^raw]

## Key Figures
- `Fig1_light.pdf` — SFR–$M_\star$ plane in TNG300 and resulting central and satellite quenched fractions versus $M_\star$ at $z=0$ and $z=2$ across different quenched definitions.[^raw]
- `QF_ALL_theory_apertures.pdf` — Impact of physical aperture choices on total galaxy quenched fractions in TNG.[^raw]
- `QF_ALL_theory_apertures_25.pdf` — Aperture dependence of TNG quenched fractions at snapshot 25 (high redshift).[^raw]
- `QF_ALL_theory_apertures_33.pdf` — Aperture dependence of TNG quenched fractions at snapshot 33 ($z=2$).[^raw]
- `QF_CEN_TNG_AllvsRhalf_99.pdf` — Central quenched fractions at $z=0$ comparing all gravitationally bound stars against the $2 R_{\mathrm{star,h}}$ aperture.[^raw]
- `QF_CEN_Models_99.pdf` — Comparison of central quenched fractions at $z=0$ across IllustrisTNG and other theoretical models.[^raw]
- `QF_CEN_Models_33.pdf` — Comparison of central quenched fractions at $z=2$ across IllustrisTNG and other theoretical models.[^raw]
- `Distribution_SDSS_TNG_Centrals.pdf` — Stellar mass distributions of central galaxies in SDSS and TNG.[^raw]
- `Distribution_SDSS_TNG_Centrals_mock.pdf` — Stellar mass distributions of central galaxies in SDSS and the matched TNG mock catalog.[^raw]
- `Distribution_SDSS_TNG_Satellites.pdf` — Stellar mass distributions of satellite galaxies in SDSS and TNG.[^raw]
- `Distribution_SDSS_TNG_Satellites_mock.pdf` — Stellar mass distributions of satellite galaxies in SDSS and the matched TNG mock catalog.[^raw]
- `Distribution_SDSS_TNG_Mhalo.pdf` — Host halo mass distributions in SDSS and TNG.[^raw]
- `Distribution_SDSS_TNG_Mhalo_mock.pdf` — Host halo mass distributions in SDSS and the matched TNG mock catalog.[^raw]
- `Distribution_TNG300_Mstars_redshift.pdf` — Stellar mass distribution of TNG300 galaxies as a function of redshift.[^raw]
- `Distribution_TNG300_Mstars_sat.pdf` — Stellar mass distribution of TNG300 satellite galaxies.[^raw]

[^raw]: Donnari, Martina (2021). "Quenched fractions in the IllustrisTNG simulations: comparison with observations and other theoretical models." 2021MNRAS.506.4760D.
