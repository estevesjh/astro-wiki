---
type: Source
title: "The DECam Local Volume Exploration Survey: Overview and First Data Release"
description: "Overview of the 126-night DECam Local Volume Exploration (DELVE) survey and its first public data release (DELVE DR1) covering ~5000 deg^2 and ~520 million sources."
tags: ["survey", "local-volume", "dwarf-galaxies", "author-selection"]
author_selection: true
aliases: ["2021ApJS..256....2D", "2103.07476"]
bibcode: "2021ApJS..256....2D"
arxiv: "2103.07476"
doi: "10.48550/arXiv.2103.07476"
year: 2021
first_author: "Drlica-Wagner, A."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJS..256....2D"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJS..256....2D"
    title: "The DECam Local Volume Exploration Survey: Overview and First Data Release"
    author: "human:drlica-wagner"
    last_modified: "2021-01-01T00:00:00Z"
---

# Drlica-Wagner (2021): The DECam Local Volume Exploration Survey: Overview and First Data Release

## Summary
The DECam Local Volume Exploration survey (**DELVE**, `entities/delve`, candidate) is a 126-night observing program on the 4 m Blanco Telescope at Cerro Tololo Inter-American Observatory (CTIO) in Chile designed to study faint satellite galaxies and resolved stellar substructures across diverse environments in the Local Volume.[^raw] By combining new Dark Energy Camera (**DECam**, `entities/decam`, candidate) observations with public archival DECam exposures, DELVE aims to assemble contiguous multi-band ($g, r, i, z$) coverage of the high Galactic latitude ($|b| > 10^\circ$) southern sky, alongside deeper targeted imaging around the Large and Small Magellanic Clouds (DELVE-MC) and four Local Volume Magellanic analogs—Sextans B, NGC 300, NGC 55, and IC 5152 (DELVE-DEEP).[^raw]

DELVE-WIDE targets Milky Way ultra-faint dwarf galaxies (with stellar masses $\lesssim 10^5\,M_\odot$) and tidal stellar streams to test $\Lambda$CDM structure formation, reionization, and dark matter physics on sub-galactic scales.[^raw] Wide-area DELVE exposures are processed self-consistently with the [Dark Energy Survey (DES)](../entities/des.md) Data Management (**DESDM**, `entities/desdm`, candidate) pipeline, while the crowded DELVE-MC and DELVE-DEEP fields are processed with the multiepoch point-source fitting pipeline used by **SMASH** (`entities/smash`, candidate).[^raw]

This paper introduces the DELVE program and presents the first public data release (DELVE DR1), which provides point-source and automatic aperture photometry for $\sim 520$ million astronomical sources over $\sim 5000\text{ deg}^2$ of the southern sky.[^raw] Photometric calibration is tied to **ATLAS Refcat2** (`entities/atlas-refcat2`, candidate) in the Pan-STARRS1 (PS1) system, astrometry is referenced to the Gaia-CRF2 frame, and the catalog—together with a cross-match to **Gaia EDR3** (`entities/gaia-edr3`, candidate)—is served publicly through the NOIRLab Astro Data Lab science platform.[^raw]

## Key Claims & Measurements
- **Survey allocation and footprint:** DELVE is a 126-night Blanco/DECam program ($3\text{ deg}^2$ field of view, $27\text{ s}$ readout time) covering the high Galactic latitude ($|b| > 10^\circ$) southern sky in $g, r, i, z$ (DELVE-WIDE), the Magellanic Clouds in $g, r, i$ (DELVE-MC), and four Magellanic analogs (Sextans B, NGC 300, NGC 55, IC 5152) in $g, i$ (DELVE-DEEP).[^raw]
- **DELVE DR1 catalog scale:** DELVE DR1 comprises 29,929 exposures and delivers point-source (`MAG_PSF`) and automatic aperture (`MAG_AUTO`) photometry in 215 columns for $\sim 520$ million sources across $\sim 5000\text{ deg}^2$, with a Gaia EDR3 cross-match table (`DELVE_DR1.X1P5__OBJECTS__GAIA_EDR3__GAIA_SOURCE`) containing 143,701,359 rows.[^raw]
- **Photometric zeropoint precision:** Comparison of DELVE zeropoints (calibrated against ATLAS Refcat2) with DES global-calibration zeropoints shows mean offsets $< 1\text{ mmag}$ in all four bands ($g, r, i, z$) and an rms scatter of $\sim 0.01\text{ mag}$ per CCD.[^raw]
- **Depth metric:** The $5\sigma$ ($\mathrm{S/N} = 5$) point-source depth is defined as the magnitude at which the median magnitude uncertainty reaches $\delta m = 0.2171\text{ mag}$ within $\sim 12\text{ arcmin}^2$ HEALPix pixels ($N_{\rm side} = 1024$).[^raw]
- **Early science milestone:** Early DELVE-WIDE data enabled the discovery of the ultra-faint Milky Way satellite galaxy Centaurus I.[^raw]

## Key Equations & Formalism
- **ATLAS Refcat2 (PS1) to DECam photometric transformation equations:** Derived from matched stars ($16.0 < i < 20.0\text{ mag}$) in a $\sim 20\text{ deg}^2$ region centered at $(\alpha, \delta) = (17, -30)^\circ$ and refined against DES global-calibration zeropoints:
  $$g_{\rm DECam} = g_{\rm PS1} + 0.0994(g_{\rm PS1} - r_{\rm PS1}) - 0.0319$$
  $$r_{\rm DECam} = r_{\rm PS1} - 0.1335(g_{\rm PS1} - r_{\rm PS1}) + 0.0215$$
  $$i_{\rm DECam} = i_{\rm PS1} - 0.3407(i_{\rm PS1} - z_{\rm PS1}) - 0.0013$$
  $$z_{\rm DECam} = r_{\rm PS1} - 0.2575(r_{\rm PS1} - z_{\rm PS1}) - 0.0201$$
  where $g_{\rm PS1}, r_{\rm PS1}, i_{\rm PS1}, z_{\rm PS1}$ are ATLAS Refcat2 AB magnitudes in the PS1 system and $g_{\rm DECam}, r_{\rm DECam}, i_{\rm DECam}, z_{\rm DECam}$ are AB magnitudes in the DES/DECam standard bandpasses.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $b$ | Galactic latitude | deg |
| $\alpha, \delta$ | Right ascension and declination (Gaia-CRF2) | deg |
| $g, r, i, z$ | DECam optical/near-IR photometric bands | AB mag |
| $g_{\rm PS1}, r_{\rm PS1}, i_{\rm PS1}, z_{\rm PS1}$ | ATLAS Refcat2 magnitudes in the PS1 system | AB mag |
| $g_{\rm DECam}, r_{\rm DECam}, i_{\rm DECam}, z_{\rm DECam}$ | Transformed magnitudes in the DES/DECam system | AB mag |
| $\delta m$ | Median single-band magnitude uncertainty used for $\mathrm{S/N}=5$ depth ($\delta m = 0.2171$) | mag |
| $E(B-V)$ | Interstellar reddening interpolated from Schlegel et al. (1998) | mag |
| $A_b$ | Band-dependent interstellar extinction coefficient | mag |
| $N_{\rm side}$ | HEALPix map resolution parameter (e.g., $N_{\rm side} = 1024, 2048, 4096$) | dimensionless |
| $t_{\rm eff}$ | Effective exposure time scale factor (`T_EFF`) | dimensionless |

## Data, Mocks & Tools Used
- [DELVE](../entities/delve.md) — primary 126-night Blanco/DECam survey and DR1 catalog (`DELVE_DR1.OBJECTS`).[^raw]
- [DECam](../entities/decam.md) — $3\text{ deg}^2$ wide-field imager on the 4 m Blanco Telescope at CTIO.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — DESDM processing pipeline (`DESDM`), DES standard bandpasses, and DES global-calibration zeropoints used as the photometric reference.[^raw]
- **SMASH** (`entities/smash`, candidate) — archival DECam survey data and multiepoch point-source fitting pipeline used for DELVE-MC and DELVE-DEEP.[^raw]
- [DECaLS](../entities/decals.md) — public DECam survey contributing archival sky coverage context.[^raw]
- **ATLAS Refcat2** (`entities/atlas-refcat2`, candidate) — all-sky PS1-based photometric reference catalog used to calibrate DELVE DR1 zeropoints.[^raw]
- **Gaia EDR3** (`entities/gaia-edr3`, candidate) — astrometric reference frame (Gaia-CRF2) and external catalog cross-matched within $1.5''$ in `DELVE_DR1.X1P5__OBJECTS__GAIA_EDR3__GAIA_SOURCE`.[^raw]
- [SExtractor](../entities/sextractor.md) — source detection, PSF/automatic-aperture photometry (`MAG_PSF`, `MAG_AUTO`), and morphological classification (`CLASS_STAR`, `SPREAD_MODEL`).[^raw]

## Entities Mentioned
- [DELVE](../entities/delve.md) — DECam Local Volume Exploration survey (DELVE-WIDE, DELVE-MC, DELVE-DEEP, and DR1).
- [DECam](../entities/decam.md) — Dark Energy Camera on the 4 m Blanco Telescope at CTIO.
- [Dark Energy Survey (DES)](../entities/des.md) — source of the DESDM pipeline and photometric calibration reference.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — pioneering digital sky survey for Milky Way ultra-faint satellite discovery.
- [Planck Collaboration / CMB](../entities/planck.md) — large-scale $\Lambda$CDM cosmological benchmark.
- **SMASH** (`entities/smash`, candidate) — Survey of the Magellanic Stellar History and point-source pipeline provider.
- [DECaLS](../entities/decals.md) — DECam Legacy Surveys.
- **ATLAS Refcat2** (`entities/atlas-refcat2`, candidate) — photometric calibration catalog.
- **Gaia EDR3** (`entities/gaia-edr3`, candidate) — astrometric reference and cross-match catalog.

## Concepts Covered
- **Ultra-faint dwarf galaxies** (`concepts/ultra-faint-dwarf-galaxies`, candidate) — faint stellar systems ($M_* \lesssim 10^5\,M_\odot$) probing reionization, feedback, and small-scale $\Lambda$CDM.
- **Photometric calibration** (`concepts/photometric-calibration`, candidate) — color-term transformations from PS1 (ATLAS Refcat2) to DECam AB magnitudes and CCD zeropoint validation.
- **Star–galaxy separation** (`concepts/star-galaxy-separation`, candidate) — morphological classification via `EXTENDED_CLASS`, `SPREAD_MODEL`, and `CLASS_STAR`.

## Limitations & Caveats
- **Color validity range of transformations:** The PS1-to-DECam color transformation equations are only valid for main-sequence stars with $-0.2 < (g_{\rm PS1} - r_{\rm PS1}) < 1.2\text{ mag}$ in $g, r$ and $-0.2 < (i_{\rm PS1} - z_{\rm PS1}) < 0.3\text{ mag}$ in $i, z$.[^raw]
- **Inhomogeneous archival depth and outliers:** Because DELVE DR1 combines exposures from many archival programs, depth varies across the footprint (e.g., deeper $r$-band coverage around $(\alpha, \delta) \sim (170, -40)^\circ$ from the SLAMS survey), and CCD zeropoint comparisons against DES show a small fraction of outliers beyond the $\sim 0.01\text{ mag}$ rms core.[^raw]
- **Catalog-level co-add in DR1:** DELVE DR1 objects are assembled from a catalog-level co-add of single-epoch detections rather than image-level co-adds.[^raw]

## Key Figures
- `delve_footprint_n1024.pdf` — Equal-area McBryde–Thomas projection of the DELVE-WIDE ($|b| > 10^\circ$), DELVE-MC, and DELVE-DEEP (Sextans B, NGC 300, NGC 55, IC 5152) footprints relative to the Galactic plane and DES footprint.[^raw]
- `delve_dr1_zps.pdf` — Comparison of CCD zeropoints between DELVE (ATLAS Refcat2) and DES global calibration, showing $< 0.01\text{ mag}$ standard deviation.[^raw]
- `maglim_psf_5sig_g_n1024_ring.pdf` — Sky map and histogram of the $5\sigma$ `MAG_PSF` depth across DELVE DR1 in $g, r, i, z$ (with `maglim_psf_5sig_r_n1024_ring.pdf`, `maglim_psf_5sig_i_n1024_ring.pdf`, and `maglim_psf_5sig_z_n1024_ring.pdf`).[^raw]
- `delve_dr1_fwhm.pdf` — Distribution of image FWHM across DELVE DR1 exposures.[^raw]
- `delve_stargal_sep.pdf` — Star–galaxy separation performance in DELVE DR1.[^raw]
- `delve_galaxies_n512.pdf` and `delve_stars_n512.pdf` — Sky density maps of classified galaxies and stars in DELVE DR1 ($N_{\rm side} = 512$).[^raw]
- `delve_cmd_lin.pdf` — Color–magnitude diagram demonstration from DELVE DR1.[^raw]
- `maglim_psf_5sig_area.pdf` and `maglim_psf_5sig_hist.pdf` — Cumulative area vs. $5\sigma$ PSF magnitude limit and depth histograms for DELVE DR1.[^raw]
- `lv_gxs_MB_vs_dist_lt6Mpc_DELVE4.pdf` — Absolute magnitude $M_B$ vs. distance for Local Volume galaxies within $6\text{ Mpc}$.[^raw]

[^raw]: Drlica-Wagner, A. (2021). "The DECam Local Volume Exploration Survey: Overview and First Data Release." 2021ApJS..256....2D.
