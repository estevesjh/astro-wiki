---
type: Entity
title: "PRIsm MUlti-object Survey (PRIMUS)"
description: "Intermediate-redshift low-resolution prism spectroscopic survey of faint galaxies across ~9.1 deg^2 at 0 < z < 1.2."
tags: ["survey", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:26Z }
sources:
  - id: "aird-2012"
    resource: "../sources/aird-2012.md"
    title: "PRIMUS: The Dependence of AGN Accretion on Host Stellar Mass and Color"
    author: "human:aird-james"
    last_modified: 2012-01-01T00:00:00Z
  - id: "behroozi-2013b"
    resource: "../sources/behroozi-2013b.md"
    title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
    author: "human:behroozi-peter-s"
    last_modified: 2013-01-01T00:00:00Z
  - id: "behroozi-2019"
    resource: "../sources/behroozi-2019.md"
    title: "UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10"
    author: "human:behroozi-peter"
    last_modified: 2019-01-01T00:00:00Z
  - id: "berti-2017"
    resource: "../sources/berti-2017.md"
    title: "PRIMUS: One- and Two-halo Galactic Conformity at 0.2 &lt; z &lt; 1"
    author: "human:berti-angela-m"
    last_modified: 2017-01-01T00:00:00Z
  - id: "calderon-2018"
    resource: "../sources/calderon-2018.md"
    title: "Small- and large-scale galactic conformity in SDSS DR7"
    author: "human:calderon-victor-f"
    last_modified: 2018-01-01T00:00:00Z
  - id: "derose-2019b"
    resource: "../sources/derose-2019b.md"
    title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "leauthaud-2017"
    resource: "../sources/leauthaud-2017.md"
    title: "Lensing is low: cosmology, galaxy formation or new physics?"
    author: "human:leauthaud-alexie"
    last_modified: 2017-01-01T00:00:00Z
  - id: "tinker-2018"
    resource: "../sources/tinker-2018.md"
    title: "Halo histories versus galaxy properties at z = 0 II: large-scale galactic conformity"
    author: "human:tinker-jeremy-l"
    last_modified: 2018-01-01T00:00:00Z
---

# PRIsm MUlti-object Survey (PRIMUS)

## Overview
The PRIsm MUlti-object Survey (**PRIMUS**) is an intermediate-redshift, faint-galaxy low-resolution prism spectroscopic survey ($\lambda/\Delta\lambda \sim 40$) conducted with the **IMACS** (`entities/imacs`, candidate) spectrograph on the [Magellan I Baade 6.5-meter telescope](../entities/magellan.md) at Las Campanas Observatory.[^berti-2017][^aird-2012] Covering $9.1\ \mathrm{deg}^2$ in total over $0 < z < 1.2$, PRIMUS targets extragalactic fields including [COSMOS](../entities/cosmos.md), CDFS, **ELAIS-S1** (`entities/elais-s1`, candidate), and **XMM-LSS** (`entities/xmm-lss`, candidate) (spanning XMM-CFHTLS and XMM-SXDS subfields), with overlapping multi-wavelength coverage from [GALEX](../entities/galex.md), [Spitzer Space Telescope](../entities/spitzer.md), [CFHTLS](../entities/cfhtls.md), [Chandra X-ray Observatory](../entities/chandra.md), and [XMM-Newton](../entities/xmm-newton.md).[^berti-2017][^aird-2012]

## Key Facts
- **Subtype:** survey
- **Domain:** galaxy-evolution[^berti-2017][^aird-2012]
- **Key Specifications:** Low-resolution prism spectroscopy ($\lambda/\Delta\lambda \sim 40$) with **IMACS** (`entities/imacs`, candidate) on the [Magellan I Baade 6.5-meter telescope](../entities/magellan.md) over $9.1\ \mathrm{deg}^2$ at $0 < z < 1.2$, incorporating density-dependent, sparse-sampling, and post-targeting completeness weights; subsets include $60{,}071$ galaxies with robust redshifts ($Q \ge 3$) over $5.5\ \mathrm{deg}^2$ at $0.2 < z < 1.0$, and a $\sim 25{,}000$-galaxy sample across three X-ray fields (including $1.78\ \mathrm{deg}^2$ in **XMM-LSS** (`entities/xmm-lss`, candidate)).[^berti-2017][^aird-2012]

## Relevance
Across the studies in this wiki, PRIMUS provides intermediate-redshift spectroscopic benchmarks for galaxy evolution, active galactic nucleus (AGN) demographics, empirical galaxy-halo modeling, and photometric redshift calibration:
- **Stellar mass functions and galaxy-halo modeling:** PRIMUS supplies [Stellar Mass Function](../concepts/stellar-mass-function.md) constraints from $z = 0$ to $z = 1$ (and $0 < z < 4$ constraints alongside $z \sim 0.5$ quenched/star-forming correlation functions) used to anchor empirical star-formation-history models and **UniverseMachine** (`entities/universemachine`, candidate).[^behroozi-2013b][^behroozi-2019]
- **Galactic conformity and assembly bias:** Using $60{,}071$ galaxies at $0.2 < z < 1.0$, PRIMUS delivered the first spectroscopic measurement of both one-halo ($5.3\%$, $3.6\sigma$) and two-halo ($1.1\%$, $2.5\sigma$) galactic conformity out to $5\ \mathrm{Mpc}$ projected separation, serving as a higher-redshift ($0.2 < z < 1$) reference in [Assembly Bias](../concepts/assembly-bias.md) and [Galaxy Quenching](../concepts/galaxy-quenching.md) analyses compared against $z = 0$ [SDSS](../entities/sdss.md) DR7 studies.[^berti-2017][^tinker-2018][^calderon-2018]
- **AGN accretion distributions:** Combining $\sim 25{,}000$ PRIMUS galaxies at $0.2 < z < 1.0$ with hard ($2\text{--}10\ \mathrm{keV}$) X-ray catalogs from [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) identified 242 AGNs, showing that AGN incidence follows a universal, stellar-mass-independent power-law Eddington ratio distribution with slope $-0.65$.[^aird-2012]
- **Weak-lensing photo-$z$ and mock catalog calibration:** PRIMUS redshifts overlapping **CFHT Stripe 82 Survey (CS82)** (`entities/cs82`, candidate) are used alongside [DEEP2](../entities/deep2.md) and **VVDS** (`entities/vvds`, candidate) to calibrate [Photometric Redshifts](../concepts/photometric-redshifts.md) ([BPZ](../entities/bpz.md)) biases in [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) measurements, and to calibrate the red-fraction redshift evolution $\mathcal{W}_{\mathrm{red}}(M_r, z)$ in the [Buzzard mock galaxy catalogs](../entities/buzzard.md) for [DES Year 1](../entities/des-y1.md).[^leauthaud-2017][^derose-2019b]

## Related
- [Magellan I Baade 6.5-meter telescope](../entities/magellan.md) — Host telescope for the **IMACS** (`entities/imacs`, candidate) spectrograph used to carry out PRIMUS[^berti-2017][^aird-2012]
- [COSMOS](../entities/cosmos.md) — Extragalactic survey field covered by PRIMUS spectroscopy and multi-wavelength follow-up[^berti-2017][^aird-2012]
- [CFHTLS](../entities/cfhtls.md) — Ground-based optical imaging survey providing photometry for PRIMUS targeting, $K$-corrections, and subfields[^berti-2017][^aird-2012]
- [Chandra X-ray Observatory](../entities/chandra.md) — Space X-ray observatory providing hard X-ray point-source catalogs overlapping PRIMUS fields[^aird-2012]
- [XMM-Newton](../entities/xmm-newton.md) — Space X-ray observatory providing hard X-ray catalogs across PRIMUS fields including **XMM-LSS** (`entities/xmm-lss`, candidate)[^berti-2017][^aird-2012]
- [GALEX](../entities/galex.md) — UV imaging survey combined with PRIMUS redshifts for SED fitting[^berti-2017]
- [Spitzer Space Telescope](../entities/spitzer.md) — Mid-IR IRAC imaging combined with PRIMUS redshifts for SED fitting[^berti-2017]
- [SDSS](../entities/sdss.md) — Low-redshift spectroscopic survey paired with PRIMUS in stellar mass function fits and galactic conformity comparisons[^behroozi-2013b][^behroozi-2019][^tinker-2018][^calderon-2018]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Synthetic sky catalog suite using PRIMUS to calibrate red-fraction redshift evolution[^derose-2019b]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Key $0 < z < 4$ observable constrained using PRIMUS data[^behroozi-2013b][^behroozi-2019]
- [Assembly Bias](../concepts/assembly-bias.md) — Framework tested with PRIMUS intermediate-redshift galactic conformity measurements[^berti-2017][^tinker-2018]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Weak-lensing [BPZ](../entities/bpz.md) bias calibration supported by overlapping PRIMUS spectroscopy[^leauthaud-2017]

## Source History
- [behroozi-2019](../sources/behroozi-2019.md) — Supplies $0 < z < 4$ stellar mass functions and $z \sim 0.5$ quenched/star-forming correlation functions for UniverseMachine.[^behroozi-2019]
- [derose-2019b](../sources/derose-2019b.md) — Calibrates the red-fraction redshift evolution $\mathcal{W}_{\mathrm{red}}(M_r, z)$ in the Buzzard synthetic sky catalogs.[^derose-2019b]
- [calderon-2018](../sources/calderon-2018.md) — Cited as an intermediate-redshift spectroscopic survey in [SDSS](../entities/sdss.md) DR7 galactic conformity comparisons.[^calderon-2018]
- [tinker-2018](../sources/tinker-2018.md) — Referenced as a higher-redshift ($0.2 < z < 1$) galaxy survey compared against $z = 0$ conformity results.[^tinker-2018]
- [berti-2017](../sources/berti-2017.md) — Provides $60{,}071$ galaxies ($Q \ge 3$) across $5.5\ \mathrm{deg}^2$ at $0.2 < z < 1.0$ for the first spectroscopic measurement of one-halo and two-halo galactic conformity.[^berti-2017]
- [leauthaud-2017](../sources/leauthaud-2017.md) — Calibrates [BPZ](../entities/bpz.md) photometric redshift biases over CS82 alongside [DEEP2](../entities/deep2.md) and **VVDS** (`entities/vvds`, candidate).[^leauthaud-2017]
- [behroozi-2013b](../sources/behroozi-2013b.md) — Supplies consistent $z = 0\text{--}1$ stellar mass function constraints for empirical star formation history modeling.[^behroozi-2013b]
- [aird-2012](../sources/aird-2012.md) — Supplies $\sim 25{,}000$ galaxy spectra across **XMM-LSS** (`entities/xmm-lss`, candidate), [COSMOS](../entities/cosmos.md), and **ELAIS-S1** (`entities/elais-s1`, candidate) to measure AGN Eddington ratio distributions at $0.2 < z < 1.0$.[^aird-2012]

[^aird-2012]: PRIMUS: The Dependence of AGN Accretion on Host Stellar Mass and Color. human:aird-james. 2012.
[^behroozi-2013b]: The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8. human:behroozi-peter-s. 2013.
[^behroozi-2019]: UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10. human:behroozi-peter. 2019.
[^berti-2017]: PRIMUS: One- and Two-halo Galactic Conformity at 0.2 &lt; z &lt; 1. human:berti-angela-m. 2017.
[^calderon-2018]: Small- and large-scale galactic conformity in SDSS DR7. human:calderon-victor-f. 2018.
[^derose-2019b]: The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs. human:derose-joseph. 2019.
[^leauthaud-2017]: Lensing is low: cosmology, galaxy formation or new physics?. human:leauthaud-alexie. 2017.
[^tinker-2018]: Halo histories versus galaxy properties at z = 0 II: large-scale galactic conformity. human:tinker-jeremy-l. 2018.
