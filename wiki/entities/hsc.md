---
type: Entity
title: "Hyper Suprime-Cam (HSC)"
description: "Wide-field optical imaging camera on the 8.2m Subaru Telescope and its associated Subaru Strategic Program (HSC-SSP) weak-lensing and cluster cosmology survey."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:26:56Z }
sources:
  - id: "aihara-2022"
    resource: "../sources/aihara-2022.md"
    title: "Third data release of the Hyper Suprime-Cam Subaru Strategic Program"
    author: "human:aihara-hiroaki"
    last_modified: 2022-01-01T00:00:00Z
  - id: "andreon-2025"
    resource: "../sources/andreon-2025.md"
    title: "Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation"
    author: "human:andreon-s"
    last_modified: 2025-01-01T00:00:00Z
  - id: "chiu-2020"
    resource: "../sources/chiu-2020.md"
    title: "The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey"
    author: "human:chiu-i-non"
    last_modified: 2020-01-01T00:00:00Z
  - id: "dalal-2023"
    resource: "../sources/dalal-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra"
    author: "human:dalal-roohi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "hamana-2020"
    resource: "../sources/hamana-2020.md"
    title: "Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data"
    author: "human:hamana-takashi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "klein-2022"
    resource: "../sources/klein-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog"
    author: "human:klein-m"
    last_modified: 2022-01-01T00:00:00Z
  - id: "kwiecien-2025"
    resource: "../sources/kwiecien-2025.md"
    title: "Improving galaxy cluster selection with the outskirt stellar mass of galaxies"
    author: "human:kwiecien-matthew"
    last_modified: 2025-01-01T00:00:00Z
  - id: "li-2022"
    resource: "../sources/li-2022.md"
    title: "The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey"
    author: "human:li-xiangchong"
    last_modified: 2022-01-01T00:00:00Z
  - id: "li-2023"
    resource: "../sources/li-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear two-point correlation functions"
    author: "human:li-xiangchong"
    last_modified: 2023-01-01T00:00:00Z
  - id: "more-2023"
    resource: "../sources/more-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Measurements of clustering of SDSS-BOSS galaxies, galaxy-galaxy lensing, and cosmic shear"
    author: "human:more-surhud"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sugiyama-2023"
    resource: "../sources/sugiyama-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model"
    author: "human:sugiyama-sunao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zou-2022"
    resource: "../sources/zou-2022.md"
    title: "Photometric Redshifts and Galaxy Clusters for DES DR2, DESI DR9, and HSC-SSP PDR3 Data"
    author: "human:zou-hu"
    last_modified: 2022-01-01T00:00:00Z
---

# Hyper Suprime-Cam (HSC)

## Overview
Hyper Suprime-Cam (HSC) is the primary wide-field imaging camera mounted at the prime focus of the 8.2m [Subaru Telescope](../entities/subaru.md) on Maunakea, providing multi-band $grizy$ and narrow-band optical imaging[^aihara-2022]. Through the Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP), HSC has compiled deep wide-field imaging across multiple data releases, including the third public data release (PDR3) built from 278 observing nights between March 2014 and January 2020[^aihara-2022].

Because of its combination of wide-area coverage and deep $i$-band imaging ($5\sigma$ point-source depth $i \sim 26$ in the Wide layer), HSC serves as a cornerstone dataset for [Cosmic Shear](../concepts/cosmic-shear.md), [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md), optical cluster selection and magnification studies, and multi-wavelength cluster follow-up[^li-2023][^chiu-2020][^klein-2022]. Successive internal and public releases progress from first-year weak-lensing catalogs covering $136.9\ \mathrm{deg}^2$[^hamana-2020] to the s17A Wide layer ($\approx 380\,\mathrm{deg}^2$)[^chiu-2020] and the three-year S19A ([HSC Year 3](../entities/hsc-y3.md)) footprint of $433.48~\mathrm{deg}^2$ ($416\ \mathrm{deg}^2$ after $B$-mode cuts)[^li-2022][^sugiyama-2023].

## Key Facts
- **Subtype:** survey[^aihara-2022]
- **Domain:** Wide-field optical imaging, weak gravitational lensing, and cluster cosmology[^aihara-2022][^hamana-2020][^chiu-2020]
- **Key Specifications:**
  - **Instrument & Telescope:** Prime-focus wide-field camera on the 8.2m [Subaru Telescope](../entities/subaru.md) on Maunakea with $0.168\,\mathrm{arcsec}$ pixels and $grizy$ plus narrow-band filters[^aihara-2022][^kwiecien-2025].
  - **Depth:** Wide-layer $i$-band coadded imaging reaches a $5\sigma$ point-source depth of $i \sim 26$ ($26.0\,\mathrm{mag}$ in S16A)[^li-2023][^kwiecien-2025]; s17A Full-Depth-Full-Color $grizy$ photometry achieves $5\sigma$ $2\arcsec$-aperture depths of $26.5, 26.1, 25.9, 25.1,$ and $24.4\,\mathrm{mag}$[^chiu-2020].
  - **Footprint & Shape Catalogs:** First-year (DR1 / S16A) weak-lensing catalogs cover $136.9\ \mathrm{deg}^2$ with re-Gaussianization shapes[^hamana-2020][^kwiecien-2025]; S19A ([HSC Year 3](../entities/hsc-y3.md)) spans $433.48~\mathrm{deg}^2$ ($416\ \mathrm{deg}^2$ after $B$-mode cuts) with $>25$ million galaxies at $i < 24.5\ \mathrm{mag}$ ($n_{\mathrm{eff}} = 15\ \mathrm{arcmin}^{-2}$, $|\delta m| < 9 \times 10^{-3}$)[^li-2022][^dalal-2023][^li-2023][^sugiyama-2023].

## Relevance
HSC plays a central role across weak-lensing cosmology, optical cluster physics, and multi-wavelength cluster calibration in this wiki:
- **Cosmic shear and $3\times 2\mathrm{pt}$ cosmology:** Both the first-year ($136.9\ \mathrm{deg}^2$) and three-year ($416\ \mathrm{deg}^2$) Wide-layer shape and star catalogs enable blind cosmological constraints from real-space two-point correlation functions ($\xi_\pm$), tomographic shear power spectra ($C_\ell$), and joint $3\times 2\mathrm{pt}$ analyses with [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [BOSS](../entities/boss.md) galaxies[^hamana-2020][^dalal-2023][^li-2023][^more-2023][^sugiyama-2023].
- **Cluster weak lensing, magnification, and selection bias:** HSC s17A photometry supports weak-lensing magnification calibration of 3,029 [CAMIRA](../entities/camira.md) clusters ($N \geq 15$)[^chiu-2020], while S16A imaging and re-Gaussianization shapes enable outskirt stellar mass ($M_{\mathrm{out}}$) measurements to mitigate [Optical Selection Bias](../concepts/optical-selection-bias.md) in [redMaPPer](../entities/redmapper.md) clusters[^kwiecien-2025]. HSC DR1 shape and shear-peak catalogs also provide gravity-selected cluster samples for calibrating the Compton-$y$–mass relation with [Atacama Cosmology Telescope (ACT)](../entities/act.md) maps[^andreon-2025].
- **Multi-survey photo-$z$ and X-ray cluster follow-up:** HSC imaging supports optical confirmation, redshifts, and physical characterization of 542 X-ray cluster and group candidates in the [eROSITA](../entities/erosita.md) **eFEDS** (`entities/efeds`, candidate) survey[^klein-2022], and HSC-SSP PDR3 is combined with [Dark Energy Survey (DES)](../entities/des.md) DR2 and [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) DR9 to build unified photometric redshift, stellar mass, and cluster catalogs[^zou-2022].

## Related
- [Subaru Telescope](../entities/subaru.md) — 8.2m Maunakea telescope hosting HSC at its prime focus[^aihara-2022][^li-2022].
- [HSC Year 3](../entities/hsc-y3.md) — Three-year S19A Wide-layer shear and photometric redshift release ($416\ \mathrm{deg}^2$ unmasked)[^dalal-2023][^li-2023][^sugiyama-2023].
- [CAMIRA](../entities/camira.md) — Optical cluster finder applied to HSC s17A imaging for richness-to-mass magnification studies[^chiu-2020].
- [redMaPPer](../entities/redmapper.md) — Optical cluster catalog evaluated with HSC S16A imaging and shapes for outskirt stellar mass selection improvements[^kwiecien-2025].
- [eROSITA](../entities/erosita.md) — X-ray survey whose **eFEDS** (`entities/efeds`, candidate) cluster candidates use HSC for optical confirmation and redshifts[^klein-2022].
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ survey combined with HSC DR1 gravity-selected shear peaks for Compton-$y$–mass calibration[^andreon-2025].
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Overlapping spectroscopic survey combined with HSC-Y3 for galaxy-galaxy lensing and $3\times 2\mathrm{pt}$ cosmology[^more-2023][^sugiyama-2023].
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary weak-lensing cosmological probe measured with HSC DR1 and Y3 shape catalogs[^hamana-2020][^dalal-2023][^li-2023].
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Richness-dependent cluster bias probed with HSC S16A imaging and weak-lensing shapes[^kwiecien-2025].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Derived across HSC-SSP PDR3 alongside DES DR2 and DESI DR9 in unified catalogs[^zou-2022].
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Monitored using HSC star catalogs for PSF residual tests in cosmic shear analyses[^hamana-2020][^li-2023].

## Source History
- [andreon-2025](../sources/andreon-2025.md) — Uses HSC DR1 shape and shear-peak catalogs for gravity-selected clusters and tangential shear profiles in ACT Compton-$y$–mass scaling[^andreon-2025].
- [kwiecien-2025](../sources/kwiecien-2025.md) — Uses HSC S16A Wide-layer $grizY$ imaging ($\sim 136\,\mathrm{deg}^2$) and $i$-band re-Gaussianization shapes to test $M_{\mathrm{out}}$-based cluster selection[^kwiecien-2025].
- [dalal-2023](../sources/dalal-2023.md) — Analyzes tomographic cosmic shear power spectra ($C_\ell$) from the HSC-SSP Y3 (S19A) Wide-layer shear catalog[^dalal-2023].
- [li-2023](../sources/li-2023.md) — Measures cosmic shear two-point correlation functions ($\xi_\pm$) from $>25$ million galaxies in HSC-Y3 Wide-layer imaging ($i \sim 26$ depth)[^li-2023].
- [more-2023](../sources/more-2023.md) — Presents $3\times 2\mathrm{pt}$ measurements, mocks, and covariance matrices from HSC-Y3 $grizy$ imaging overlapping SDSS-BOSS[^more-2023].
- [sugiyama-2023](../sources/sugiyama-2023.md) — Performs blind $3\times 2\mathrm{pt}$ cosmological inference combining HSC-Y3 ($416~\mathrm{deg}^2$ post-cut) with SDSS spectroscopy[^sugiyama-2023].
- [aihara-2022](../sources/aihara-2022.md) — Releases HSC-SSP PDR3 multi-band imaging collected with HSC on the 8.2m Subaru Telescope over 278 nights (2014–2020)[^aihara-2022].
- [klein-2022](../sources/klein-2022.md) — Incorporates HSC data for optical confirmation, redshifts, and properties of 542 eROSITA eFEDS cluster and group candidates[^klein-2022].
- [li-2022](../sources/li-2022.md) — Constructs the HSC-Y3 weak-lensing shear catalog from $433.48~\mathrm{deg}^2$ of S19A Wide-layer $i$-band imaging[^li-2022].
- [zou-2022](../sources/zou-2022.md) — Produces unified public catalogs of photo-$z$s, stellar masses, and galaxy clusters for HSC-SSP PDR3, DES DR2, and DESI DR9[^zou-2022].
- [chiu-2020](../sources/chiu-2020.md) — Measures weak-lensing magnification of 3,029 CAMIRA clusters in $\approx 380\,\mathrm{deg}^2$ of HSC s17A Wide-layer $grizy$ photometry[^chiu-2020].
- [hamana-2020](../sources/hamana-2020.md) — Derives blind cosmic shear ($\xi_\pm$) cosmological constraints from the $136.9\ \mathrm{deg}^2$ HSC first-year shape and star catalogs[^hamana-2020].

[^aihara-2022]: Third data release of the Hyper Suprime-Cam Subaru Strategic Program. human:aihara-hiroaki. 2022.
[^andreon-2025]: Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation. human:andreon-s. 2025.
[^chiu-2020]: The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey. human:chiu-i-non. 2020.
[^dalal-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra. human:dalal-roohi. 2023.
[^hamana-2020]: Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data. human:hamana-takashi. 2020.
[^klein-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog. human:klein-m. 2022.
[^kwiecien-2025]: Improving galaxy cluster selection with the outskirt stellar mass of galaxies. human:kwiecien-matthew. 2025.
[^li-2022]: The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey. human:li-xiangchong. 2022.
[^li-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear two-point correlation functions. human:li-xiangchong. 2023.
[^more-2023]: Hyper Suprime-Cam Year 3 results: Measurements of clustering of SDSS-BOSS galaxies, galaxy-galaxy lensing, and cosmic shear. human:more-surhud. 2023.
[^sugiyama-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model. human:sugiyama-sunao. 2023.
[^zou-2022]: Photometric Redshifts and Galaxy Clusters for DES DR2, DESI DR9, and HSC-SSP PDR3 Data. human:zou-hu. 2022.
