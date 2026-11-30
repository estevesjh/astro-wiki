---
type: Source
title: "Atomic and molecular gas in IllustrisTNG galaxies at low redshift"
description: "Compares the post-processed atomic (HI) and molecular (H2) gas content of IllustrisTNG galaxies at low redshift against six observational metrics."
tags: ["galaxy-formation", "neutral-gas", "hydrodynamic-simulations"]
aliases: ["2019MNRAS.487.1529D", "1902.10714"]
bibcode: "2019MNRAS.487.1529D"
arxiv: "1902.10714"
doi: "10.48550/arXiv.1902.10714"
year: 2019
first_author: "Diemer, Benedikt"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:16:08Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.487.1529D"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.487.1529D"
    title: "Atomic and molecular gas in IllustrisTNG galaxies at low redshift"
    author: "human:diemer"
    last_modified: "2019-01-01T00:00:00Z"
---

# Diemer (2019): Atomic and molecular gas in IllustrisTNG galaxies at low redshift

## Summary

This paper compares the atomic ($\mathrm{H\,I}$) and molecular ($\mathrm{H_2}$) hydrogen content of galaxies in the [IllustrisTNG](../entities/illustristng.md) simulations (TNG100 and TNG300) against low-redshift observations using the post-processing $\mathrm{H\,I}$–$\mathrm{H_2}$ transition framework introduced in Diemer et al. (2018). Because [IllustrisTNG](../entities/illustristng.md) tracks total neutral hydrogen via an equilibrium interstellar-medium (ISM) sub-grid model rather than separating atomic and molecular phases directly, comparing these post-processed predictions to observations tests whether the simulation's star formation and feedback prescriptions produce realistic gas reservoirs.[^raw]

The comparison is organized around six observational metrics primarily at $z \approx 0$: the cosmic abundance of $\mathrm{H\,I}$ and $\mathrm{H_2}$, their mass functions, gas fractions as a function of stellar mass, the $\mathrm{H_2}$–star formation rate (SFR) correlation, the spatial distribution of gas (including the $\mathrm{H\,I}$ mass–size relation and radial surface density profiles), and correlations between gas content and galaxy morphology. Overall, [IllustrisTNG](../entities/illustristng.md) shows good agreement with observations—particularly for gas fractions, the $\mathrm{H_2}$ depletion time, and the $\mathrm{H\,I}$ mass–size relation—and represents a dramatic improvement over the original [Illustris](../entities/illustris.md) simulation.[^raw]

Despite these successes, the analysis identifies several tensions that are robust across different $\mathrm{H\,I}$–$\mathrm{H_2}$ modelling prescriptions. Specifically, [IllustrisTNG](../entities/illustristng.md) overpredicts the cosmic $\mathrm{H\,I}$ abundance at $z = 0$ by roughly a factor of two, overestimates the $\mathrm{H\,I}$ mass function around $10^9\ M_\odot$, produces an excess population of satellite galaxies with little or no neutral gas, exhibits central $\mathrm{H\,I}$ holes in a fraction of massive galaxies, and fails to reproduce the observed strong correlation between neutral gas content and galaxy morphology.[^raw]

## Key Claims & Measurements

- **Cosmic $\mathrm{H\,I}$ and $\mathrm{H_2}$ abundance:** At $z = 0$, the cosmic abundance of $\mathrm{H\,I}$ in [IllustrisTNG](../entities/illustristng.md) is $\Omega_{\mathrm{H\,I}} \approx 8 \times 10^{-4}$ in units of the critical density, roughly twice the value measured by 21-cm surveys. The cosmic $\mathrm{H_2}$ abundance also appears slightly higher than $z = 0$ observational estimates, though this discrepancy is inconclusive due to selection biases and uncertain CO-to-$\mathrm{H_2}$ conversion factors.[^raw]
- **$\mathrm{H\,I}$ and $\mathrm{H_2}$ mass functions:** The simulated $\mathrm{H\,I}$ mass function agrees well with **ALFALFA** (`entities/alfalfa`, candidate) observations overall, but overestimates galaxy counts around $M_{\mathrm{H\,I}} \sim 10^9\ M_\odot$. The $\mathrm{H_2}$ mass function shows no significant disagreement with observations from the **Herschel Reference Survey** (`entities/herschel-reference-survey`, candidate) and FCRAO.[^raw]
- **Gas fractions and gas-poor satellites:** Median $\mathrm{H\,I}$ and $\mathrm{H_2}$ fractions ($M_{\mathrm{H\,I}}/M_*$ and $M_{\mathrm{H_2}}/M_*$) and their scatter generally match the homogenized Calette et al. (2018) compilation, although $\mathrm{H_2}$ fractions are somewhat low at the highest stellar masses. However, [IllustrisTNG](../entities/illustristng.md) produces an excess of satellite galaxies—about $25\%$ at some stellar masses—with little or no neutral gas.[^raw]
- **$\mathrm{H_2}$–SFR correlation and depletion time:** The $\mathrm{H_2}$ mass–SFR relation matches **xCOLD GASS** (`entities/xcold-gass`, candidate) to better than a factor of two, yielding an approximately constant molecular gas depletion time of $t_{\rm depl} \approx 1\ {\rm Gyr}$ at $z = 0$ and reproducing the observed redshift evolution $t_{\rm depl} \propto (1 + z)^{-0.57}$ up to $z = 2$.[^raw]
- **$\mathrm{H\,I}$ mass–size relation and radial profiles:** TNG100 matches the observed $\mathrm{H\,I}$ mass–size relation ($R_{\mathrm{H\,I}}$–$M_{\mathrm{H\,I}}$, slope $\approx 0.5$) to $14\%$ accuracy at $z = 0$ ($14\%$ above Wang et al. 2014 at $z = 0$, within $1\%$ at $z = 1$, and $9\%$ and $11\%$ below at $z = 2$ and $z = 4$, respectively), independent of the $\mathrm{H\,I}$–$\mathrm{H_2}$ model or UV background prescription. Radial $\mathrm{H\,I}$ surface density profiles agree well with **Bluedisk** (`entities/bluedisk`, candidate), though some massive galaxies show excessive central $\mathrm{H\,I}$ holes, and the $\mathrm{H_2}$ spatial extent is somewhat larger than observed.[^raw]
- **Morphology correlation:** Neutral gas content in [IllustrisTNG](../entities/illustristng.md) does not exhibit the expected correlation with galaxy morphology, resulting in simulated early-type galaxies (ETGs) with overly high gas fractions (strongly dependent on the morphological classification criterion).[^raw]
- **Comparison to Illustris-1:** The original [Illustris](../entities/illustris.md)-1 simulation overestimates the neutral gas content of galaxies at $z = 0$ by up to an order of magnitude, demonstrating a major improvement in [IllustrisTNG](../entities/illustristng.md).[^raw]
- **Individual galaxy analogues:** TNG100 Milky Way analogues ($\mathrm{SFR} \in [0.5, 2]\ M_\odot/{\rm yr}$, $M_* \approx 5 \times 10^{10}\ M_\odot$) have median molecular fractions $M_{\mathrm{H_2}}/M_{\rm H} \approx 0.3$–$0.4$ (versus $\approx 0.1$ observed). A TNG100 Malin 1 analogue has $M_{\rm n} = 1.4 \times 10^{11}\ M_\odot$ (about three times the observed $M_{\mathrm{H\,I}} = 4 \times 10^{10}\ M_\odot$) and a molecular fraction of $0.03$–$0.1$ (versus $< 0.03$ observed).[^raw]

## Key Equations & Formalism

- **Molecular gas depletion time** (and its observed redshift parameterization from Tacconi et al. 2018):
  $$t_{\rm depl} \equiv \frac{M_{\mathrm{H_2}}}{\mathrm{SFR}} \approx 1\ {\rm Gyr} \times (1 + z)^{-0.57}$$
  where $M_{\mathrm{H_2}}$ is the molecular hydrogen mass and $\mathrm{SFR}$ is the star formation rate.[^raw]
- **$\mathrm{H\,I}$ disc radius definition:**
  $$\Sigma_{\mathrm{H\,I}}(R_{\mathrm{H\,I}}) = 1\ M_\odot\,{\rm pc}^{-2}$$
  where $R_{\mathrm{H\,I}}$ is the face-on radius at which the $\mathrm{H\,I}$ surface density $\Sigma_{\mathrm{H\,I}}$ drops below $1\ M_\odot/{\rm pc}^2$.[^raw]
- **Neutral gas fraction:**
  $$f_{\rm neutral} = \frac{M_{\rm n}}{M_{\rm gas}}$$
  where $M_{\rm n}$ is the neutral hydrogen mass and $M_{\rm gas}$ is the total gas mass including helium and metals.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm gas}$ | Total gas mass (including He and metals) | $M_\odot$ |
| $M_{\rm H}$ | Total hydrogen mass | $M_\odot$ |
| $M_{\mathrm{H\,I}}$ | Atomic hydrogen mass | $M_\odot$ |
| $M_{\mathrm{H_2}}$ | Molecular hydrogen mass | $M_\odot$ |
| $M_{\rm n}$ | Neutral hydrogen mass | $M_\odot$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $f_{\rm neutral}$ | Neutral hydrogen fraction of all gas | dimensionless |
| $\Sigma_{\mathrm{H\,I}}$ | Atomic hydrogen surface mass density | $M_\odot\,{\rm pc}^{-2}$ |
| $R_{\mathrm{H\,I}}$ | $\mathrm{H\,I}$ radius at $\Sigma_{\mathrm{H\,I}} = 1\ M_\odot\,{\rm pc}^{-2}$ | kpc |
| $t_{\rm depl}$ | Molecular gas depletion time ($M_{\mathrm{H_2}} / \mathrm{SFR}$) | Gyr |
| $\alpha_{\mathrm{CO}}$ | CO-to-$\mathrm{H_2}$ conversion factor ($2.0$ adopted for HRS) | $M_\odot\,({\rm K\,km\,s^{-1}\,pc^2})^{-1}$ |
| $h$ | Dimensionless Hubble parameter ($0.6774$ in IllustrisTNG) | dimensionless |

## Data, Mocks & Tools Used

- [IllustrisTNG](../entities/illustristng.md) — Primary cosmological magnetohydrodynamical simulation suite (TNG100 and TNG300) post-processed for $\mathrm{H\,I}$ and $\mathrm{H_2}$ abundances.[^raw]
- [Illustris](../entities/illustris.md) — Original Illustris-1 simulation used as a baseline comparison for $z = 0$ neutral gas content.[^raw]
- **ALFALFA** (`entities/alfalfa`, candidate) — Blind 21-cm $\alpha.100$ survey ($\sim 30{,}000$ sources at $z < 0.06$) providing the $z = 0$ $\mathrm{H\,I}$ mass function and cosmic $\mathrm{H\,I}$ abundance.[^raw]
- **xCOLD GASS** (`entities/xcold-gass`, candidate) — IRAM CO survey (combining COLD GASS and xCOLD GASS-low for $M_* > 10^9\ M_\odot$) used for the $\mathrm{H_2}$–SFR relation and gas fractions.[^raw]
- **Herschel Reference Survey** (`entities/herschel-reference-survey`, candidate) — Local sample of 323 galaxies (15–25 Mpc) providing the primary $\mathrm{H_2}$ mass function constraint (rescaled to $\alpha_{\mathrm{CO}} = 2.0\ M_\odot / ({\rm K\ km/s\ pc}^2)$).[^raw]
- **Bluedisk** (`entities/bluedisk`, candidate) — Resolved 21-cm survey (25 control + 25 $\mathrm{H\,I}$-rich galaxies, $10^{10} < M_* < 10^{11}\ M_\odot$) used for radial $\mathrm{H\,I}$ surface density profiles.[^raw]
- [SDSS](../entities/sdss.md) — Optical spectroscopic and photometric properties underlying xCOLD GASS, GASS, and the Calette et al. (2018) compilation.[^raw]
- [Colossus](../entities/colossus.md) — Python cosmology toolkit used in the analysis alongside NumPy, SciPy, and Matplotlib.[^raw]

## Entities Mentioned

- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite analyzed (TNG100, TNG300)
- [Illustris](../entities/illustris.md) — Baseline simulation (Illustris-1)
- [EAGLE](../entities/eagle.md) — Comparison cosmological simulation with prior post-processed $\mathrm{H\,I}$/$\mathrm{H_2}$ studies
- [SDSS](../entities/sdss.md) — Optical survey providing host/satellite selection and stellar properties
- [Colossus](../entities/colossus.md) — Cosmology Python package used in analysis
- **ALFALFA** (`entities/alfalfa`, candidate) — 21-cm blind $\mathrm{H\,I}$ survey
- **xCOLD GASS** (`entities/xcold-gass`, candidate) — Local CO survey for $M_{\mathrm{H_2}}$ and SFR
- **GASS** (`entities/gass`, candidate) — $\mathrm{H\,I}$ survey of massive galaxies
- **ALMA** (`entities/alma`, candidate) — Sub-mm interferometer for high-$z$ CO and dust continuum observations
- **FAST** (`entities/fast`, candidate) — Five-hundred-meter Aperture Spherical radio Telescope for deep $\mathrm{H\,I}$ follow-up

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Excessive feedback proposed as a possible driver of gas-poor satellites and central $\mathrm{H\,I}$ holes
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Link between molecular gas reservoirs, star formation efficiency, and quenching
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental gas stripping in satellites discussed relative to the gas-poor satellite excess
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Weak correlation between simulated neutral gas fractions and galaxy morphology (ETG vs. LTG)
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Calibration target for sub-grid galaxy formation models in cosmological simulations
- **$\mathrm{H\,I}$ Mass Function** (`concepts/hi-mass-function`, candidate) — Number density of galaxies as a function of atomic hydrogen mass
- **$\mathrm{H_2}$ Depletion Time** (`concepts/h2-depletion-time`, candidate) — Ratio $t_{\rm depl} \equiv M_{\mathrm{H_2}}/\mathrm{SFR}$ and its $(1+z)^{-0.57}$ evolution
- **$\mathrm{H\,I}$ Mass–Size Relation** (`concepts/hi-mass-size-relation`, candidate) — Tight power-law relation between $R_{\mathrm{H\,I}}$ and $M_{\mathrm{H\,I}}$
- **$\mathrm{H\,I}$-to-$\mathrm{H_2}$ Transition** (`concepts/hi-to-h2-transition`, candidate) — Post-processing conversion of neutral gas into atomic and molecular phases

## Limitations & Caveats

- **Post-processing of $\mathrm{H_2}$:** [IllustrisTNG](../entities/illustristng.md) uses an equilibrium sub-grid ISM model (Springel & Hernquist 2003) that does not directly track molecular hydrogen; post-processed $\mathrm{H\,I}$–$\mathrm{H_2}$ fractions carry systematic modelling uncertainties of factors of $2$–$3$.[^raw]
- **CO-to-$\mathrm{H_2}$ conversion factor:** Observational $\mathrm{H_2}$ masses are not measured directly and rely on CO tracers with uncertain, potentially mass- and environment-dependent conversion factors ($\alpha_{\mathrm{CO}}$ / $x_{\mathrm{CO}}$), limiting precision to factors of a few.[^raw]
- **Selection, aperture, and upper-limit biases:** Heterogeneous observational surveys suffer from selection biases toward gas-rich systems, beam/aperture effects, and upper-limit censoring (particularly for ETGs below the Calette et al. 2018 cutoff), though SDSS fibre collisions ($55''$, corresponding to $140\ {\rm kpc}$ only at $z \approx 0.14$) are shown to have limited impact on low-$z$ GASS/COLD GASS satellites.[^raw]
- **Low-redshift focus:** The study is restricted primarily to $z \approx 0$ (aside from $\Omega_{\mathrm{H\,I}}$, $t_{\rm depl}$, and $R_{\mathrm{H\,I}}$–$M_{\mathrm{H\,I}}$ evolution), leaving high-redshift ALMA molecular gas comparisons largely to future work.[^raw]

## Key Figures

- `omega.pdf` — Cosmic abundance of $\mathrm{H\,I}$ and $\mathrm{H_2}$ ($\Omega_{\mathrm{H\,I}}$, $\Omega_{\mathrm{H_2}}$) across redshift compared to 21-cm, DLA, and CO observations.[^raw]
- `mfunc_hi.pdf` — Simulated $z = 0$ $\mathrm{H\,I}$ mass function compared to ALFALFA measurements.[^raw]
- `mfunc_h2.pdf` — Simulated $z = 0$ $\mathrm{H_2}$ mass function compared to Herschel Reference Survey and FCRAO constraints.[^raw]
- `mstar_fstar_split_hi_nosplit.pdf` — $\mathrm{H\,I}$ gas fraction as a function of stellar mass for the full galaxy sample compared to Calette et al. (2018).[^raw]
- `mstar_fstar_split_h2_nosplit.pdf` — $\mathrm{H_2}$ gas fraction as a function of stellar mass for the full galaxy sample compared to Calette et al. (2018).[^raw]
- `mstar_fstar_split_hi_apertures.pdf` — Effect of observational aperture definitions on simulated $\mathrm{H\,I}$ gas fractions vs. stellar mass.[^raw]
- `mstar_fstar_split_h2_apertures.pdf` — Effect of observational aperture definitions on simulated $\mathrm{H_2}$ gas fractions vs. stellar mass.[^raw]
- `mstar_fstar_split_hi_split_concentration.pdf` — $\mathrm{H\,I}$ gas fractions split by galaxy concentration (ETG vs. LTG proxy) as a function of stellar mass.[^raw]
- `mstar_fstar_split_h2_split_concentration.pdf` — $\mathrm{H_2}$ gas fractions split by galaxy concentration (ETG vs. LTG proxy) as a function of stellar mass.[^raw]
- `sfr_h2_z0.pdf` — Correlation between $\mathrm{H_2}$ mass and SFR at $z = 0$ compared to xCOLD GASS.[^raw]
- `sfr_h2_z2.pdf` — Correlation between $\mathrm{H_2}$ mass and SFR at $z = 2$ illustrating depletion time evolution.[^raw]
- `prof_hi_control.pdf` — Radial $\mathrm{H\,I}$ surface density profiles (scaled by $R_{\mathrm{H\,I}}$) compared to the Bluedisk control sample.[^raw]
- `prof_hi_rich.pdf` — Radial $\mathrm{H\,I}$ surface density profiles (scaled by $R_{\mathrm{H\,I}}$) compared to the Bluedisk $\mathrm{H\,I}$-rich sample.[^raw]
- `morphology_indicators.pdf` — Comparison of morphological classification indicators used to separate simulated ETGs and LTGs.[^raw]
- `mstar_etg_fraction.pdf` — Fraction of early-type galaxies as a function of stellar mass under different morphological criteria.[^raw]

[^raw]: Diemer, Benedikt (2019). "Atomic and molecular gas in IllustrisTNG galaxies at low redshift." 2019MNRAS.487.1529D.
