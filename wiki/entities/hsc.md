---
type: Entity
title: "Hyper Suprime-Cam (HSC)"
description: "Wide-field optical imaging survey conducted with the Hyper Suprime-Cam on the Subaru Telescope, providing deep five-band photometry and high-density weak-lensing shear catalogs."
tags: ["survey", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:55Z }
sources:
  - id: "chiu-2020"
    resource: "../sources/chiu-2020.md"
    title: "The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey"
    author: "human:chiu-i-non"
    last_modified: 2020-01-01T00:00:00Z
  - id: "chiu-2023"
    resource: "../sources/chiu-2023.md"
    title: "Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey"
    author: "human:chiu-i-non"
    last_modified: 2023-01-01T00:00:00Z
  - id: "dalal-2023"
    resource: "../sources/dalal-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra"
    author: "human:dalal-roohi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "grandis-2019"
    resource: "../sources/grandis-2019.md"
    title: "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast"
    author: "human:grandis-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "hamana-2020"
    resource: "../sources/hamana-2020.md"
    title: "Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data"
    author: "human:hamana-takashi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "hikage-2019"
    resource: "../sources/hikage-2019.md"
    title: "Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data"
    author: "human:hikage-chiaki"
    last_modified: 2019-01-01T00:00:00Z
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
  - id: "miyatake-2019"
    resource: "../sources/miyatake-2019.md"
    title: "Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey"
    author: "human:miyatake-hironao"
    last_modified: 2019-01-01T00:00:00Z
  - id: "more-2023"
    resource: "../sources/more-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Measurements of clustering of SDSS-BOSS galaxies, galaxy-galaxy lensing, and cosmic shear"
    author: "human:more-surhud"
    last_modified: 2023-01-01T00:00:00Z
  - id: "semenaite-2026"
    resource: "../sources/semenaite-2026.md"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "siegel-2026a"
    resource: "../sources/siegel-2026a.md"
    title: "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters"
    author: "human:siegel-jared-c"
    last_modified: 2026-01-01T00:00:00Z
  - id: "sugiyama-2023"
    resource: "../sources/sugiyama-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model"
    author: "human:sugiyama-sunao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "umetsu-2020b"
    resource: "../sources/umetsu-2020b.md"
    title: "Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data"
    author: "human:umetsu-keiichi"
    last_modified: 2020-01-01T00:00:00Z
---

# Hyper Suprime-Cam (HSC)

## Overview
The **Hyper Suprime-Cam (HSC)** Subaru Strategic Program (SSP) is a deep, multi-band ($grizy$) optical imaging survey carried out on the [Subaru Telescope](../entities/subaru.md), whose Wide layer underpins both cosmological weak-lensing measurements and cluster mass calibration[^hikage-2019][^li-2022][^more-2023]. Its first-year data release (S16A) covers $136.9\ \mathrm{deg}^2$ across six disjoint fields (`XMM`, `GAMA09H`, `GAMA15H`, `HECTOMAP`, `VVDS`, and `WIDE12H`) observed over roughly 90 nights, reaching a conservative depth of $i < 24.5\ \mathrm{mag}$ with a median $i$-band PSF FWHM of $\sim 0\farcs58$[^hikage-2019][^hamana-2020].

By the three-year internal data release (S19A, [HSC-Y3](../entities/hsc-y3.md)), acquired between March 2014 and April 2019 and processed with **hscPipe v7** (`entities/hscpipe`, candidate), the Wide-layer weak-lensing catalog expanded to $416\ \mathrm{deg}^2$ in the northern sky[^li-2022][^dalal-2023]. With a mean $i$-band seeing of $0.59\ \mathrm{arcsec}$, an $i$-band magnitude limit of $24.5\ \mathrm{mag}$ (AB `cmodel`), and more than 25 million source galaxies at an effective number density of $15\ \mathrm{arcmin}^{-2}$, HSC provides notably deeper, higher-number-density weak-lensing shapes over a smaller footprint than contemporaneous Stage-III wide surveys[^dalal-2023][^li-2023].

## Key Facts
- **Subtype:** survey[^hikage-2019]
- **Domain:** weak-lensing cosmology, $3\times 2\mathrm{pt}$ large-scale structure, and galaxy cluster mass calibration[^dalal-2023][^sugiyama-2023][^umetsu-2020b]
- **Key Specifications:**
  - **Telescope & Bands:** Operated on the [Subaru Telescope](../entities/subaru.md) with $grizy$-band optical imaging and $i$-band shape measurements[^hikage-2019][^li-2022][^more-2023].
  - **First-Year (Y1 / S16A) Wide Layer:** $136.9\ \mathrm{deg}^2$ across six fields (`XMM`, `GAMA09H`, `GAMA15H`, `HECTOMAP`, `VVDS`, `WIDE12H`), $\sim 9.6$ million galaxies, median $i$-band PSF FWHM $\sim 0\farcs58$, magnitude cut $i < 24.5$ across $0.3 \le z \le 1.5$[^hikage-2019][^hamana-2020].
  - **S17A Wide Footprint:** $\approx 380\ \mathrm{deg}^2$ Full-Depth-Full-Color area excluding bright-star masks[^chiu-2020].
  - **Three-Year ([HSC-Y3](../entities/hsc-y3.md) / S19A) Wide Layer:** $416\ \mathrm{deg}^2$, $>25$ million galaxies, $n_{\mathrm{eff}} = 15\ \mathrm{arcmin}^{-2}$, mean $i$-band seeing $0.59\ \mathrm{arcsec}$, AB `cmodel` limit $i < 24.5\ \mathrm{mag}$[^dalal-2023][^li-2023].
  - **Reduction & Shape Calibration:** Processed with **hscPipe v7** (`entities/hscpipe`, candidate); galaxy shapes measured with **re-Gaussianization** (`entities/regaussianization`, candidate) and calibrated via HSC-like image simulations, with conservative masking applied to regions exhibiting fourth-order PSF shape residuals (such as a rectangular region in `GAMA09H`)[^li-2022][^li-2023].

## Relevance
Across the literature compiled in this wiki, HSC serves three primary roles:
1. **Deep Cosmic Shear & $3\times 2\mathrm{pt}$ Cosmology:** HSC Y1 and [HSC-Y3](../entities/hsc-y3.md) constrain cosmological parameters through real-space two-point correlation functions ($\xi_\pm$), tomographic angular power spectra ($C_\ell$), and joint $3\times 2\mathrm{pt}$ analyses combined with spectroscopic galaxy samples from [SDSS](../entities/sdss.md) / [BOSS](../entities/boss.md) and [DESI](../entities/desi.md)-DR1[^hikage-2019][^hamana-2020][^dalal-2023][^li-2023][^more-2023][^sugiyama-2023][^semenaite-2026].
2. **Weak-Lensing Cluster Mass & Magnification Calibration:** HSC imaging enables individual and stacked $\Delta\Sigma$ weak-lensing mass measurements for SZ-selected clusters from ACTPol ($29.5\ \mathrm{deg}^2$ post-mask overlap in `XMM`) and X-ray-selected XXL DR2 groups and clusters ($21.4\ \mathrm{deg}^2$ overlap in `HSC-XMM`), as well as weak-lensing magnification calibration of `CAMIRA` optical clusters and forecasted mass calibration for [SRG/eROSITA](../entities/erosita.md)[^miyatake-2019][^umetsu-2020b][^chiu-2020][^grandis-2019].
3. **Optical Cluster Confirmation & Multi-Probe Gas Studies:** HSC photometry supports [MCMF](../entities/mcmf.md) optical confirmation of X-ray cluster candidates in the [SRG/eROSITA](../entities/erosita.md) **eFEDS** (`entities/efeds`, candidate) field, and its overlapping weak-lensing data are combined with [DES](../entities/des.md) and [KiDS](../entities/kids.md) to measure halo masses and satellite fractions for joint X-ray and kSZ constraints on [Baryonic Feedback](../concepts/baryonic-feedback.md)[^chiu-2023][^siegel-2026a].

## Related
- [Subaru Telescope](../entities/subaru.md) — host telescope for the HSC SSP survey[^hikage-2019]
- [HSC-Y3](../entities/hsc-y3.md) — three-year (S19A) internal data release and weak-lensing cosmology dataset[^li-2022][^dalal-2023]
- [DES](../entities/des.md) — complementary Stage-III wide-field optical lensing survey; compared in [DES-Y3 vs. HSC-Y3](../relationships/des-y3-vs-hsc-y3.md) and combined in multi-probe halo-mass and cosmology analyses[^siegel-2026a]
- [KiDS](../entities/kids.md) — complementary Stage-III imaging survey combined with HSC in joint lensing and baryonic feedback analyses[^semenaite-2026][^siegel-2026a]
- [SDSS](../entities/sdss.md) and [BOSS](../entities/boss.md) — spectroscopic galaxy samples cross-correlated with HSC-Y3 in $3\times 2\mathrm{pt}$ analyses[^more-2023][^sugiyama-2023]
- [DESI](../entities/desi.md) — spectroscopic DR1 clustering combined with HSC-Y3 weak lensing in configuration-space $3\times 2\mathrm{pt}$ fits[^semenaite-2026]
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey using HSC photometry for **eFEDS** (`entities/efeds`, candidate) optical confirmation and forecasted cluster mass calibration[^grandis-2019][^chiu-2023]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary cosmological observable measured from HSC Y1 and Y3 shape catalogs[^hikage-2019][^hamana-2020][^dalal-2023][^li-2023]
- [Stacked Cluster Weak Lensing (ΔΣ)](../concepts/weak-lensing-deltasigma.md) — radial lensing profile measured around X-ray and SZ clusters using HSC background galaxies[^miyatake-2019][^umetsu-2020b]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — fourth-order PSF shape residuals addressed via masking in HSC-Y3 cosmic shear[^li-2023]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — tomographic binning of HSC source galaxies across $0.3 \le z \le 1.5$[^hamana-2020]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — constrained using HSC, DES, and KiDS weak-lensing halo masses alongside kSZ and X-ray gas profiles[^siegel-2026a]

## Source History
- [hikage-2019](../sources/hikage-2019.md) — Presents the first-year ($136.9\ \mathrm{deg}^2$, six-field) HSC SSP tomographic cosmic shear power spectrum analysis[^hikage-2019].
- [miyatake-2019](../sources/miyatake-2019.md) — Uses S16A HSC Wide `XMM` imaging ($29.5\ \mathrm{deg}^2$ post-masking overlap) for weak-lensing mass calibration of eight ACTPol SZ clusters[^miyatake-2019].
- [grandis-2019](../sources/grandis-2019.md) — Includes HSC alongside [DES](../entities/des.md), [Euclid](../entities/euclid.md), and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) in forecasts of weak-lensing mass calibration for eROSITA cluster counts[^grandis-2019].
- [chiu-2020](../sources/chiu-2020.md) — Uses the HSC s17A Wide footprint ($\approx 380\ \mathrm{deg}^2$) to measure the richness-to-mass relation of 3,029 `CAMIRA` clusters via weak-lensing magnification[^chiu-2020].
- [hamana-2020](../sources/hamana-2020.md) — Performs a blind real-space cosmic shear ($\xi_\pm$) analysis of the HSC Y1 catalog ($\sim 9.6$ million galaxies across $136.9\ \mathrm{deg}^2$)[^hamana-2020].
- [umetsu-2020b](../sources/umetsu-2020b.md) — Uses Y1 HSC SSP imaging over $21.4\ \mathrm{deg}^2$ in `HSC-XMM` to measure $\Delta\Sigma$ for 136 XXL DR2 X-ray groups and clusters[^umetsu-2020b].
- [li-2022](../sources/li-2022.md) — Introduces the [HSC-Y3](../entities/hsc-y3.md) (S19A) shear catalog reduced with **hscPipe v7** (`entities/hscpipe`, candidate) and **re-Gaussianization** (`entities/regaussianization`, candidate)[^li-2022].
- [chiu-2023](../sources/chiu-2023.md) — Uses HSC imaging (with DESI Legacy Imaging Survey) and [MCMF](../entities/mcmf.md) for optical confirmation of eFEDS X-ray cluster candidates[^chiu-2023].
- [dalal-2023](../sources/dalal-2023.md) — Measures tomographic cosmic shear power spectra ($C_\ell$) from the $416\ \mathrm{deg}^2$ HSC-Y3 shear catalog ($n_{\mathrm{eff}} = 15\ \mathrm{arcmin}^{-2}$)[^dalal-2023].
- [li-2023](../sources/li-2023.md) — Presents blinded HSC-Y3 real-space cosmic shear ($\xi_\pm$) cosmology over $>25$ million galaxies with `GAMA09H` fourth-order PSF residual masking[^li-2023].
- [more-2023](../sources/more-2023.md) — Presents $3\times 2\mathrm{pt}$ weak-lensing and clustering measurements, mocks, and systematic tests combining HSC-Y3 $grizy$ imaging with SDSS-BOSS galaxies[^more-2023].
- [sugiyama-2023](../sources/sugiyama-2023.md) — Derives blind $3\times 2\mathrm{pt}$ cosmological constraints by combining $\approx 416\ \mathrm{deg}^2$ of HSC-Y3 imaging with SDSS DR11 spectroscopic lenses[^sugiyama-2023].
- [semenaite-2026](../sources/semenaite-2026.md) — Combines HSC-Y3 weak lensing with KiDS-1000, DES-Y3, and DESI-DR1 full-shape clustering in a configuration-space $3\times 2\mathrm{pt}$ analysis[^semenaite-2026].
- [siegel-2026a](../sources/siegel-2026a.md) — Incorporates HSC weak-lensing measurements alongside DES and KiDS in a joint X-ray, kSZ, and GGL study of cluster/group gas expulsion[^siegel-2026a].

[^chiu-2020]: The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey. human:chiu-i-non. 2020.
[^chiu-2023]: Cosmological constraints from galaxy clusters and groups in the eROSITA final equatorial depth survey. human:chiu-i-non. 2023.
[^dalal-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra. human:dalal-roohi. 2023.
[^grandis-2019]: Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast. human:grandis-s. 2019.
[^hamana-2020]: Cosmological constraints from cosmic shear two-point correlation functions with HSC survey first-year data. human:hamana-takashi. 2020.
[^hikage-2019]: Cosmology from cosmic shear power spectra with Subaru Hyper Suprime-Cam first-year data. human:hikage-chiaki. 2019.
[^li-2022]: The three-year shear catalog of the Subaru Hyper Suprime-Cam SSP Survey. human:li-xiangchong. 2022.
[^li-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear two-point correlation functions. human:li-xiangchong. 2023.
[^miyatake-2019]: Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey. human:miyatake-hironao. 2019.
[^more-2023]: Hyper Suprime-Cam Year 3 results: Measurements of clustering of SDSS-BOSS galaxies, galaxy-galaxy lensing, and cosmic shear. human:more-surhud. 2023.
[^semenaite-2026]: Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space. human:semenaite-a. 2026.
[^siegel-2026a]: Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters. human:siegel-jared-c. 2026.
[^sugiyama-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the minimal bias model. human:sugiyama-sunao. 2023.
[^umetsu-2020b]: Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data. human:umetsu-keiichi. 2020.
