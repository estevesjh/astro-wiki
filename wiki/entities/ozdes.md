---
type: Entity
title: "OzDES"
description: "A 100-night spectroscopic follow-up survey on the Anglo-Australian Telescope using the 2dF/AAOmega system to measure supernova host-galaxy and cluster redshifts across the Dark Energy Survey supernova fields."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:01Z }
sources:
  - id: "dark-2016"
    resource: "../sources/dark-2016.md"
    title: "The Dark Energy Survey: more than dark energy - an overview"
    author: "human:dark-energy-survey-collaboration"
    last_modified: 2016-01-01T00:00:00Z
  - id: "melchior-2015"
    resource: "../sources/melchior-2015.md"
    title: "Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data"
    author: "human:melchior-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "popovic-2026"
    resource: "../sources/popovic-2026.md"
    title: "The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration"
    author: "human:popovic-b"
    last_modified: 2026-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
  - id: "toy-2023"
    resource: "../sources/toy-2023.md"
    title: "Rates and properties of Type Ia supernovae in galaxy clusters within the dark energy survey"
    author: "human:toy-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "vincenzi-2024"
    resource: "../sources/vincenzi-2024.md"
    title: "The Dark Energy Survey Supernova Program: Cosmological Analysis and Systematic Uncertainties"
    author: "human:vincenzi-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "wetzell-2022"
    resource: "../sources/wetzell-2022.md"
    title: "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue"
    author: "human:wetzell-v"
    last_modified: 2022-01-01T00:00:00Z
---

# OzDES

## Overview
OzDES is an auxiliary 100-night spectroscopic follow-up survey conducted on the Anglo-Australian Telescope (AAT) targeting the [Dark Energy Survey (DES)](../entities/des.md) supernova (SN) fields.[^dark-2016][^vincenzi-2024] Using the [2dF](../entities/2df.md) fibre positioner and the AAOmega spectrograph, it obtains spectroscopic redshifts for SN host galaxies across the ten $\sim 3\ \mathrm{deg}^2$ (27–30 deg$^2$ total) DES-SN fields, as well as spectroscopic redshifts for galaxy cluster members and brightest cluster galaxies (BCGs) within the DES footprint.[^vincenzi-2024][^popovic-2026][^wetzell-2022][^melchior-2015]

In addition to enabling DES five-year Type Ia supernova (DES-SN5YR) cosmological analyses, OzDES produces the OzDES Global Redshift Catalog, which serves as an archival spectroscopic reference for calibrating photometric cluster finders and measuring cluster velocity dispersions.[^vincenzi-2024][^wetzell-2022][^rykoff-2016]

## Key Facts
- **Subtype:** survey
- **Domain:** Observational cosmology, supernova spectroscopy, and galaxy clusters[^vincenzi-2024][^wetzell-2022]
- **Key Specifications:** 100-night spectroscopic program on the Anglo-Australian Telescope using the [2dF](../entities/2df.md) fibre positioner and AAOmega spectrograph across the ten $\sim 3\ \mathrm{deg}^2$ DES supernova fields; contributed primarily to the 7,000 host-galaxy spectroscopic redshifts obtained in the DES-SN5YR program.[^dark-2016][^vincenzi-2024][^popovic-2026]

## Relevance
OzDES underpins both time-domain and cluster-cosmology science within [DES](../entities/des.md). For the DES five-year Type Ia supernova program (DES-SN5YR and its `DES-Dovekie` reanalysis), OzDES provided the bulk of the 7,000 spectroscopic host-galaxy redshifts needed to place photometrically classified SNe Ia ($\sim 1600$ likely SNe Ia in `DES-Dovekie`) on the Hubble diagram and to compare cluster versus field SN Ia rates and properties at $0.1 \leq z < 0.7$.[^vincenzi-2024][^popovic-2026][^toy-2023]

For optical cluster cosmology, OzDES spectroscopy calibrated the [redMaPPer](../entities/redmapper.md) red-sequence model and photometric redshifts from early DES Science Verification data through [DES Year 3](../entities/des-y3.md).[^melchior-2015][^rykoff-2016][^wetzell-2022] Combined with [SDSS](../entities/sdss.md) DR14, the OzDES Global Redshift Catalog enabled dynamical velocity-dispersion measurements for 126 DES Y3 [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$), revealing a bimodal velocity dispersion–richness relation driven by high-velocity-dispersion outliers from line-of-sight [projection effects](../concepts/projection-effects.md).[^wetzell-2022]

## Related
- [Dark Energy Survey (DES)](../entities/des.md) — parent imaging and supernova survey whose ten SN fields OzDES targets[^dark-2016][^vincenzi-2024]
- [2dF](../entities/2df.md) — fibre positioner on the AAT used with AAOmega for OzDES observations[^vincenzi-2024]
- [redMaPPer](../entities/redmapper.md) — cluster-finding algorithm calibrated and dynamically tested using OzDES BCG and member redshifts[^melchior-2015][^rykoff-2016][^wetzell-2022]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — external spectroscopic survey combined with OzDES for redMaPPer calibration and DES Y3 cluster velocity dispersions[^melchior-2015][^wetzell-2022]
- [GAMA](../entities/gama.md) & [BOSS](../entities/boss.md) — spectroscopic surveys used alongside OzDES for DES SV redMaPPer calibration and footprint definitions[^rykoff-2016]
- [Dark Energy](../concepts/dark-energy.md) — primary cosmological constraint enabled by OzDES host-galaxy redshifts in DES-SN5YR[^vincenzi-2024][^popovic-2026]
- [Projection Effects](../concepts/projection-effects.md) — systematic effect probed in DES Y3 clusters using OzDES Global Redshift Catalog velocity dispersions[^wetzell-2022]

## Source History
- [popovic-2026](../sources/popovic-2026.md) — uses OzDES AAOmega spectroscopic host-galaxy redshifts for the `DES-Dovekie` reanalysis of the DES-SN5YR sample.[^popovic-2026]
- [vincenzi-2024](../sources/vincenzi-2024.md) — documents OzDES (2dF/AAOmega on the AAT) as the primary source of the 7,000 SN host-galaxy spectroscopic redshifts in DES-SN5YR.[^vincenzi-2024]
- [toy-2023](../sources/toy-2023.md) — uses OzDES host-galaxy redshifts to compare 66 cluster SNe Ia and 1024 field SNe Ia at $0.1 \leq z < 0.7$.[^toy-2023]
- [wetzell-2022](../sources/wetzell-2022.md) — uses the OzDES Global Redshift Catalog for cluster member spectroscopy to measure velocity dispersions of 126 DES Y3 redMaPPer clusters.[^wetzell-2022]
- [dark-2016](../sources/dark-2016.md) — summarizes OzDES as a 100-night spectroscopic follow-up survey on the AAT targeting DES SN fields.[^dark-2016]
- [rykoff-2016](../sources/rykoff-2016.md) — uses OzDES redshifts alongside GAMA and BOSS for calibrating redMaPPer v6.3 on DES SVA1 Gold data.[^rykoff-2016]
- [melchior-2015](../sources/melchior-2015.md) — includes OzDES redshifts among 356 spectroscopic BCGs calibrating redMaPPer in DES SV cluster fields.[^melchior-2015]

[^dark-2016]: The Dark Energy Survey: more than dark energy - an overview. human:dark-energy-survey-collaboration. 2016.
[^melchior-2015]: Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data. human:melchior-p. 2015.
[^popovic-2026]: The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration. human:popovic-b. 2026.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. human:rykoff-e-s. 2016.
[^toy-2023]: Rates and properties of Type Ia supernovae in galaxy clusters within the dark energy survey. human:toy-m. 2023.
[^vincenzi-2024]: The Dark Energy Survey Supernova Program: Cosmological Analysis and Systematic Uncertainties. human:vincenzi-m. 2024.
[^wetzell-2022]: Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue. human:wetzell-v. 2022.
