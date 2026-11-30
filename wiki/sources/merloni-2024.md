---
type: Source
title: "The SRG/eROSITA all-sky survey. First X-ray catalogues and data release of the western Galactic hemisphere"
description: "Presents the first data release (DR1) and X-ray source catalogues from the first six months of the SRG/eROSITA all-sky survey (eRASS1) over the western Galactic hemisphere, cataloguing ~930,000 soft-band (0.2–2.3 keV) and 5,466 hard-band (2.3–5.0 keV) sources."
tags: ["xray-survey", "catalogues", "erosita"]
aliases: ["2024A&A...682A..34M", "2401.17274"]
bibcode: "2024A&A...682A..34M"
arxiv: "2401.17274"
doi: "10.48550/arXiv.2401.17274"
year: 2024
first_author: "Merloni, A."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...682A..34M"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...682A..34M"
    title: "The SRG/eROSITA all-sky survey. First X-ray catalogues and data release of the western Galactic hemisphere"
    author: "human:merloni"
    last_modified: "2024-01-01T00:00:00Z"
---

# Merloni (2024): The SRG/eROSITA all-sky survey. First X-ray catalogues and data release of the western Galactic hemisphere

## Summary

The eROSITA telescope array aboard the {\it Spektrum Roentgen Gamma} (SRG) observatory began all-sky survey operations in December 2019 from a six-month halo orbit around the Earth–Sun L2 point, following its launch on July 13, 2019 and a two-month Calibration and Performance Verification (CalPV) programme.[^raw] This paper presents the first data release (DR1) and X-ray source catalogues from the first six months of survey operations (eRASS1, completed in June 2020) across the western Galactic hemisphere ($359.9442^\circ > l > 179.9442^\circ$), where proprietary data rights belong to the German eROSITA consortium (eROSITA-DE).[^raw]

In the primary 0.2–2.3 keV band, the eRASS1 main catalogue contains nearly 930,000 point-like and extended entries, increasing the number of known X-ray sources in the published literature by more than 60\%.[^raw] A complementary hard-band (2.3–5.0 keV) catalogue contains 5,466 sources, representing the first true imaging survey of the entire sky above 2 keV.[^raw] Alongside the catalogues—validated for astrometry, photometry, spurious-source flagging, and $\log N$–$\log S$ number counts—DR1 releases calibrated event files, source light curves and spectra, and all-sky maps.[^raw]

## Key Claims & Measurements

- **Main soft-band catalogue (0.2–2.3 keV):** Nearly 930,000 sources over $f_{\rm Area} = 0.5$ of the sky (western Galactic hemisphere), increasing the total number of known X-ray sources across all prior missions by $>60\%$.[^raw]
- **Hard-band catalogue (2.3–5.0 keV):** 5,466 sources over $f_{\rm Area} = 0.5$, constituting the first true imaging survey of the sky above 2 keV.[^raw]
- **Cosmic X-ray Background (CXB) resolution:** Adopting a uniform 50\%-completeness flux limit of $F_{\rm 0.5-2~keV} > 5 \times 10^{-14}~\mathrm{erg\,s^{-1}\,cm^{-2}}$, eRASS1 resolves $\sim 20\%$ of the 1–2 keV CXB into individual sources.[^raw]
- **Calibrated photon budget (0.2–2.0 keV, one hemisphere):** Total of $170 \times 10^6$ photons, partitioned into CXB ($54 \times 10^6$, 32\%), Milky Way hot Circum-Galactic Medium ($33 \times 10^6$, 19\%), instrumental/filter-wheel-closed background FWC ($32 \times 10^6$, 19\%), Local Hot Bubble LHB ($17 \times 10^6$, 10\%), Solar Wind Charge Exchange SWCX ($14 \times 10^6$, 8\%), Point Sources ($16 \times 10^6$, 9\%), and Extended Sources ($4 \times 10^6$, 2\%, of which $1.6 \times 10^6$ or 1\% are net counts from confirmed galaxy clusters).[^raw]
- **Telescope & mirror optics:** Seven co-aligned Wolter-I telescopes, each with 54 mirror shells, 360 mm outer diameter, 1,600 mm focal length, $16.1''$ average on-axis Half-Energy Width (HEW) at 1.5 keV on ground, and an intentional 0.4 mm camera defocus shift yielding $18''$ on-axis HEW for improved field-of-view-averaged angular resolution in scanning mode.[^raw]
- **Camera specifications:** Seven CCDs of $384 \times 384$ pixels ($28.8~\mathrm{mm} \times 28.8~\mathrm{mm}$), $1.03^\circ \times 1.03^\circ$ field of view, $9.6'' \times 9.6''$ pixel scale, 50 ms nominal integration time, cooled to $\approx -85^\circ\mathrm{C}$, with $^{55}$Fe calibration lines at 5.9 keV (Mn K$\alpha$), 4.5 keV (Ti K$\alpha$), and 1.5 keV (Al K$\alpha$).[^raw]
- **Mission & orbit:** SRG launched July 13, 2019; L2 halo orbit (6-month period, $\sim 750,000$~km semi-major axis in the ecliptic plane, $\sim 400,000$~km semi-minor axis perpendicular to it); designed to scan the full sky eight times over four years to detect $\gtrsim 10^5$ galaxy clusters for cosmology.[^raw]

## Key Equations & Formalism

No numbered display equations appear in the provided text excerpt; the key quantitative definitions and thresholds stated in the text are:

- **Western Galactic hemisphere boundary** (great circle through the Galactic poles and Sgr A* at $(l,b)=(359.9442^\circ,-0.04616^\circ)$):
  $$359.9442^\circ > l > 179.9442^\circ$$
  defining the eROSITA-DE sky footprint released in DR1.[^raw]

- **Uniform 50\%-completeness soft-band flux limit:**
  $$F_{\rm 0.5-2~keV} > 5 \times 10^{-14}~\mathrm{erg\,s^{-1}\,cm^{-2}}$$
  at which eRASS1 resolves approximately 20\% of the 1–2 keV cosmic X-ray background into discrete sources.[^raw]

- **CCD read-out to scan-direction angles** across the seven telescope modules (TM1–TM7):
  $$\theta_C = \left(\frac{3}{2}\pi, \frac{5}{3}\pi, \frac{\pi}{2}, \frac{\pi}{2}, \frac{\pi}{3}, \frac{\pi}{3}, \frac{5}{3}\pi\right)$$
  which averages out PSF non-circularity and camera-induced defects during scanning observations.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $l, b$ | Galactic longitude and latitude | degrees |
| $F_{\rm 0.5-2~keV}$ | Soft X-ray energy flux in the 0.5–2 keV band | $\mathrm{erg\,s^{-1}\,cm^{-2}}$ |
| $N_{\rm objects}$ | Number of catalogued X-ray sources | count |
| $f_{\rm Area}$ | Fraction of the full sky covered by a survey | dimensionless |
| $\theta_C$ | Angle between sky scan direction and CCD read-out direction | rad |
| $\mathrm{HEW}$ | Half-Energy Width of the telescope point spread function | arcsec |

## Data, Mocks & Tools Used

- [SRG/eROSITA](../entities/erosita.md) — Seven-telescope X-ray array aboard **SRG** (`entities/srg`, candidate) acquiring the eRASS1 all-sky survey data and eFEDS CalPV benchmark.[^raw]
- [eSASS](../entities/esass.md) — eROSITA Science Analysis Software System (`eSASS/NRTA`) used by the German consortium to calibrate events, detect sources, and build the DR1 catalogues and products.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Used via the 4XMM-DR12 serendipitous catalogue for photometric cross-checks and historical comparison.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Used via 2RXS and diffuse-emission maps for comparison with the previous all-sky soft X-ray survey.[^raw]
- [Chandra](../entities/chandra.md) — Referenced via the CSC2.1 serendipitous catalogue for survey comparison.[^raw]

## Entities Mentioned

- [SRG/eROSITA](../entities/erosita.md) — Primary X-ray telescope array conducting eRASS1 and eFEDS.[^raw]
- **SRG** (`entities/srg`, candidate) — Orbital observatory carrying eROSITA in an L2 halo orbit.[^raw]
- [eSASS](../entities/esass.md) — Official data-processing pipeline for eROSITA-DE.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Predecessor 0.1–2.4 keV all-sky survey (BSC, FSC, 2RXS, WGACAT).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Pointed X-ray observatory (4XMM-DR12, XMMSL2) used for photometric validation and comparison.[^raw]
- [Chandra](../entities/chandra.md) — High-resolution X-ray observatory (CSC2.1).[^raw]
- **Uhuru** (`entities/uhuru`, candidate), **Ariel-V** (`entities/ariel-v`, candidate), **HEAO-1** (`entities/heao-1`, candidate), **Einstein** (`entities/einstein`, candidate), [Swift](../entities/swift.md) — Historical and contemporary X-ray survey missions compared in Table 2.[^raw]
- [Gaia](../entities/gaia.md), [SDSS](../entities/sdss.md), [Pan-STARRS](../entities/pan-starrs.md), [DES](../entities/des.md), [HSC](../entities/hsc.md), [WISE](../entities/wise.md) — Optical/IR surveys providing multi-wavelength synergies and spectroscopic follow-up (including SDSS-V and 4MOST).[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Core science driver for eROSITA, designed to detect $\gtrsim 10^5$ galaxy clusters across eight all-sky scans to constrain cosmological geometry and structure growth.[^raw]

## Limitations & Caveats

- **Single-hemisphere proprietary split:** DR1 covers only the western Galactic hemisphere ($359.9442^\circ > l > 179.9442^\circ$, $f_{\rm Area} = 0.5$); the eastern hemisphere belongs to the Russian consortium and is excluded.[^raw]
- **Hard-band sensitivity:** Detection in 2.3–5.0 keV is substantially shallower than in 0.2–2.3 keV (5,466 vs. $\sim 930,000$ sources).[^raw]
- **On-ground vs. in-flight calibration:** The eRASS1 pipeline relies primarily on the extensive on-ground calibration database (CalDB), with full in-flight calibration analysis deferred to dedicated publications and the DR1 website.[^raw]
- **Diffuse photon-budget approximation:** The 0.2–2.0 keV photon budget (Table 1) assumes the eFEDS extragalactic diffuse spectrum model is representative of the full hemisphere.[^raw]
- **Spurious sources and artefacts:** Potential spurious detections and artefacts remain present in the raw detection lists and are flagged rather than unconditionally removed; multi-wavelength counterpart identifications are released in companion papers.[^raw]

## Key Figures

- `erass1_infographic_final.png` (referenced in text as `Figures/erass1_infographic_final.png`) — Graphical comparison of major X-ray catalogues showing total source count versus survey start epoch, discovery rate, sky fraction $f_{\rm Area}$, and energy band.[^raw]
- `1e0102.png` — Extracted figure in raw directory (1E 0102.3-7219 calibration/imaging illustration).[^raw]
- `20230502_cumfracexp_15.png` — Cumulative fractional exposure distribution across the eRASS1 footprint.[^raw]
- `ExpoCB1_transparent.png` — eRASS1 exposure map visualization.[^raw]
- `CXB_resolved_frac_12_healpix4_DR1_f1e-14.pdf` — Sky map (HEALPix) of the 1–2 keV CXB resolved fraction down to $10^{-14}~\mathrm{erg\,s^{-1}\,cm^{-2}}$.[^raw]
- `CXB_resolved_frac_12_healpix4_DR1_f5e-14.pdf` — Sky map (HEALPix) of the 1–2 keV CXB resolved fraction down to $5\times 10^{-14}~\mathrm{erg\,s^{-1}\,cm^{-2}}$.[^raw]
- `FS50_e1S_L4em6_G2_hp6.pdf` and `FS50_e1S_L4em6_G2c_hp6.pdf` — HEALPix sky maps of 50\%-completeness flux sensitivity.[^raw]
- `apetool_areacurve_0p6_2p3.pdf` — Survey area–flux sensitivity curve in the 0.6–2.3 keV band.[^raw]
- `apetool_logn_logs_0p6_2p3_new.pdf` — Source number counts ($\log N$–$\log S$) in the 0.6–2.3 keV band.[^raw]
- `completness_AGN_Flux_pap_Ldet6_5bins.png` — AGN detection completeness as a function of flux.[^raw]
- `bayesian_blocks.pdf` — Light-curve variability analysis using Bayesian blocks.[^raw]
- `Spectral_fit_ADLeo.png`, `Spectral_fit_SMSS-J1144.png`, `Spectral_fit_eRASSt-J061148-662435.png`, `Spectral_fit_eRO-QPE1.png` — Illustrative eRASS1 DR1 X-ray spectral fits for diverse source classes.[^raw]

[^raw]: Merloni, A. (2024). "The SRG/eROSITA all-sky survey. First X-ray catalogues and data release of the western Galactic hemisphere." 2024A&A...682A..34M.
