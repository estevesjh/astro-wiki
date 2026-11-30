---
type: Source
title: "The Massive and Distant Clusters of WISE Survey 2: Equatorial First Data Release"
description: "Presents the first data release of MaDCoWS2, a catalog of 22,970 galaxy cluster candidates at 0.1 < z < 2 over 1461 deg^2 using CatWISE2020, DESI Legacy Imaging Surveys DR9, and the PZWav cluster finder."
tags: ["cluster-cosmology", "galaxy-clusters", "high-redshift"]
aliases: ["2024ApJ...967..123T", "2403.16976"]
bibcode: "2024ApJ...967..123T"
arxiv: "2403.16976"
doi: "10.3847/1538-4357/ad3c44"
year: 2024
first_author: "Thongkham, Khunanon"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024ApJ...967..123T"
sources:
  - id: "raw"
    resource: "../../raw/2024ApJ...967..123T"
    title: "The Massive and Distant Clusters of WISE Survey 2: Equatorial First Data Release"
    author: "human:thongkham"
    last_modified: "2024-01-01T00:00:00Z"
---

# Thongkham (2024): The Massive and Distant Clusters of WISE Survey 2: Equatorial First Data Release

## Summary

The Massive and Distant Clusters of *WISE* Survey 2 (**MaDCoWS2**, `entities/madcows2`, candidate) is the successor to **MaDCoWS** (`entities/madcows`, candidate), designed to detect galaxy clusters over $0.1 < z < 2$ using deeper optical and infrared photometry and full photometric redshift probability distribution functions (PDFs) rather than color-magnitude cuts.[^raw] Combining $g$, $r$, and $z$ photometry from the DECam Legacy Survey ([DECaLS](../entities/decals.md)) in [DESI](../entities/desi.md) Legacy Imaging Surveys DR9 with W1 ($3.4\,\mu\mathrm{m}$) and W2 ($4.6\,\mu\mathrm{m}$) photometry from **CatWISE2020** (`entities/catwise2020`, candidate), the authors apply the three-dimensional [PZWav](../entities/pzwav.md) overdensity algorithm to identify clusters in sky position and photometric redshift.[^raw]

This Equatorial First Data Release (DR1) covers $1461\;\mathrm{deg}^2$ ($1838\;\mathrm{deg}^2$ unmasked) centered on the fall and spring equatorial fields of the Hyper Suprime-Cam ([HSC](../entities/hsc.md)) Subaru Strategic Program, yielding $22,970$ galaxy cluster candidates at $\mathrm{S/N} > 5$, including $1312$ candidates at $z > 1.5$.[^raw] The catalog is cross-checked against six external cluster catalogs ([ACT](../entities/act.md), **eFEDS** (`entities/efeds`, candidate), [XXL](../entities/xxl.md), [CAMIRA](../entities/camira.md), [redMaPPer](../entities/redmapper.md), and **MaDCoWS** (`entities/madcows`, candidate)) to characterize completeness, redshift accuracy, positional offsets, and $\mathrm{S/N}$ scaling relations.[^raw]

## Key Claims & Measurements

- **Survey footprint and catalog size:** MaDCoWS2 DR1 covers $1461\;\mathrm{deg}^2$ ($1838\;\mathrm{deg}^2$ without masking) in the HSC equatorial fields and contains $22,970$ cluster candidates with $\mathrm{S/N} > 5$ spanning $0.1 < z < 2$, including $1312$ candidates at $z > 1.5$ (the full future release will cover $>8000\;\mathrm{deg}^2$, or $>6000\;\mathrm{deg}^2$ effective area).[^raw]
- **Photometric depths:** **CatWISE2020** (`entities/catwise2020`, candidate) reaches $5\sigma$ limits of $\mathrm{W1} = 17.43$ and $\mathrm{W2} = 16.47$ (Vega) with $90\%$ completeness at $\mathrm{W1} = 17.7$ and $\mathrm{W2} = 17.5$ across $\sim 1.89$ billion all-sky sources, while DECaLS DR9 provides $5\sigma$ limits of $g = 24.9$, $r = 24.2$, and $z = 23.3$.[^raw]
- **Catalog matching model:** Cross-matching **CatWISE2020** (`entities/catwise2020`, candidate) to DECaLS in $10^\circ \times 10^\circ$ tiles yields a real-match probability well-described by a complementary error function, with best-fit parameters $\sigma = 3.40 \pm 0.01^{\prime\prime}$ and $\mu = 1.64 \pm 0.02^{\prime\prime}$ for the tile centered at $\alpha = 15^\circ, \delta = -35^\circ$.[^raw]
- **Rediscovery fractions at $\mathrm{S/N} > 5$:** MaDCoWS2 recovers $92\%$ of [ACT](../entities/act.md), $62\%$ of **eFEDS** (`entities/efeds`, candidate), $66\%$ of [XXL](../entities/xxl.md), $60\%$ of [CAMIRA](../entities/camira.md), $87\%$ of [redMaPPer](../entities/redmapper.md), and $60\%$ of **MaDCoWS** (`entities/madcows`, candidate) clusters in the overlap region.[^raw]
- **Photometric redshift accuracy:** Across all six external catalogs, the median of $|\delta z / (1 + z_{\rm Ref})|$ is $< 0.02$ and the standard deviation is $< 0.06$.[^raw]
- **Positional offsets:** Median positional offsets relative to external catalogs are $1.99^{\prime\prime}$ (ACT), $3.21^{\prime\prime}$ (eFEDS), $3.71^{\prime\prime}$ (XXL), $0.5^{\prime\prime}$ (CAMIRA), $0.47^{\prime\prime}$ (redMaPPer), and $2.8^{\prime\prime}$ (MaDCoWS), with standard deviations of $35^{\prime\prime}$, $43^{\prime\prime}$, $34^{\prime\prime}$, $47^{\prime\prime}$, $44^{\prime\prime}$, and $21^{\prime\prime}$, respectively; offsets concentrate below $0.25\;\mathrm{Mpc}$.[^raw]
- **$\mathrm{S/N}$ scaling relations:** Fitting redshift-dependent power-law relations between MaDCoWS2 $\mathrm{S/N}$ and $M_{500}^{\rm ACT}$, $L_{\rm 500kpc}^{\rm eFEDS}$, $M_{\rm gas,500kpc}^{\rm XXL}$, and richness $\lambda$ shows that the $\mathrm{S/N}\text{--}\lambda_{\rm MaDCoWS}$ relation has the lowest scatter, followed by $\lambda_{\rm CAMIRA}$ and $\lambda_{\rm redMaPPer}$.[^raw]
- **Highest-$\mathrm{S/N}$ candidate:** `MOO2 J02199+01304` ($\alpha = 34.976^\circ, \delta = 1.507^\circ$) has $\mathrm{S/N} = 20.2$ ($\mathrm{S/N}_G = 30.6$), $z_{\rm phot} = 0.350 \pm 0.039$, and $z_{\rm spec} = 0.365$, matching ACT-CL J0219.9+0130.[^raw]

## Key Equations & Formalism

- **Real-match fraction as a function of angular separation $s$:**
  $$f_{\rm real} = 1 - \frac{r}{t}$$
  where $r$ is the number of random matches (constructed by shifting **CatWISE2020** (`entities/catwise2020`, candidate) by $5^\prime$ in Right Ascension and normalized at large separation) and $t$ is the total number of observed nearest matches.[^raw]
- **Complementary error function model for real-match probability:**
  $$\mathrm{erfc}(z) = 1 - \frac{2}{\sqrt{\pi}} \int_0^z e^{-t^2}\,dt \;, \quad \text{where} \quad z = \frac{s - \mu}{\sigma}$$
  where $s$ is the nearest-match angular separation, $\mu$ is the mean, and $\sigma$ is the Gaussian width, which scales linearly with local source number density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster or galaxy redshift | dimensionless |
| $z_{\rm phot}$ | MaDCoWS2 cluster photometric redshift | dimensionless |
| $\epsilon_{z_{\rm phot}}$ | Uncertainty on cluster photometric redshift | dimensionless |
| $\delta z / (1 + z_{\rm Ref})$ | Normalized redshift residual relative to reference catalog | dimensionless |
| $\mathrm{S/N}$ | PZWav cluster detection signal-to-noise ratio | dimensionless |
| $\mathrm{S/N}_G$ | Alternative Gaussian-based cluster signal-to-noise ratio | dimensionless |
| $s$ | Angular separation of nearest positional match | $\mathrm{arcsec}$ |
| $f_{\rm real}$ | Fraction of real CatWISE2020–LS positional matches | dimensionless |
| $\mu, \sigma$ | Mean and width of complementary error function fit to $f_{\rm real}(s)$ | $\mathrm{arcsec}$ |
| $R_e$ | Galaxy half-light radius in LS DR9 | $\mathrm{arcsec}$ |
| $\lambda$ | Cluster optical richness (CAMIRA, redMaPPer, MaDCoWS) | dimensionless |
| $M_{500}^{\rm ACT}$ | ACT cluster total mass within $R_{500}$ | $M_\odot$ |
| $M_{\rm gas,500kpc}^{\rm XXL}$ | XXL cluster gas mass within $500\;\mathrm{kpc}$ | $M_\odot$ |
| $L_{\rm 500kpc}^{\rm eFEDS}$ | eFEDS X-ray luminosity within $500\;\mathrm{kpc}$ | $\mathrm{erg\,s^{-1}}$ |

## Data, Mocks & Tools Used

- **CatWISE2020** (`entities/catwise2020`, candidate) — Infrared W1/W2 catalog from [WISE](../entities/wise.md) and **NEOWISE** (`entities/neowise`, candidate) unWISE coadds used as the reference selection catalog.[^raw]
- [DECaLS](../entities/decals.md) / [DESI](../entities/desi.md) Legacy Imaging Surveys DR9 — Optical $g, r, z$ photometry and morphological shape models used for photometric redshifts and extended-galaxy filtering.[^raw]
- [HSC](../entities/hsc.md) Subaru Strategic Program DR3 — Deep optical imaging and [CAMIRA](../entities/camira.md) cluster catalog used for validation in the equatorial fields.[^raw]
- [Gaia](../entities/gaia.md) DR2 — Parallax measurements ($\ge 5\sigma$) used to remove foreground stars.[^raw]
- [PZWav](../entities/pzwav.md) — Three-dimensional wavelet/density cluster-finding algorithm using sky positions and full photometric redshift PDFs.[^raw]
- [Astropy](../entities/astropy.md) — Used for catalog cross-matching (`astropy.coordinates`) and analysis, alongside `NumPy`, `SciPy`, `pandas`, `lmfit`, `Matplotlib`, and `PyMC`.[^raw]

## Entities Mentioned

- **MaDCoWS2** (`entities/madcows2`, candidate) — Primary survey and DR1 cluster catalog presented in this paper.
- **MaDCoWS** (`entities/madcows`, candidate) — Predecessor all-sky *WISE* cluster survey ($0.7 \le z \le 1.5$) used as a baseline and comparison catalog.
- [WISE](../entities/wise.md) — Space telescope providing the W1 and W2 infrared imaging.
- **NEOWISE** (`entities/neowise`, candidate) — Post-cryogenic reactivation mission contributing to the 12-epoch unWISE coadds.
- **CatWISE2020** (`entities/catwise2020`, candidate) — All-sky W1/W2 catalog built from unWISE coadds with `crowdsource`.
- [DECaLS](../entities/decals.md) — DECam Legacy Survey providing $g, r, z$ optical photometry.
- [DESI](../entities/desi.md) — Dark Energy Spectroscopic Instrument Legacy Imaging Surveys framework.
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam Subaru Strategic Program defining the DR1 equatorial footprint and deep validation imaging.
- [PZWav](../entities/pzwav.md) — Cluster-finding algorithm used by MaDCoWS2 (and planned for [Euclid](../entities/euclid.md)).
- [ACT](../entities/act.md) — Atacama Cosmology Telescope SZ cluster catalog used for cross-comparison and $M_{500}^{\rm ACT}$ scaling.
- **eFEDS** (`entities/efeds`, candidate) — [eROSITA](../entities/erosita.md) Final Equatorial Depth Survey X-ray cluster catalog used for comparison and $L_{\rm 500kpc}^{\rm eFEDS}$ scaling.
- [XXL](../entities/xxl.md) — [XMM-Newton](../entities/xmm-newton.md) X-ray cluster survey used for comparison and $M_{\rm gas,500kpc}^{\rm XXL}$ scaling.
- [CAMIRA](../entities/camira.md) — HSC optical cluster catalog used for comparison and richness scaling.
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster catalog used for comparison and richness scaling.
- [Euclid](../entities/euclid.md) — Future space mission that will also employ [PZWav](../entities/pzwav.md) and benefit from MaDCoWS2.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field optical survey expected to benefit from MaDCoWS2.
- [SDSS](../entities/sdss.md), [Pan-STARRS](../entities/pan-starrs.md), [ROSAT](../entities/rosat.md), [Planck](../entities/planck.md), [SPT-SZ](../entities/spt-sz.md), [Spitzer](../entities/spitzer.md), [XMM-Newton](../entities/xmm-newton.md), [DECam](../entities/decam.md), [DES](../entities/des.md) — Referenced surveys and facilities for cluster discovery context, cosmology ($\Lambda$CDM from Planck 2020), and instrumentation.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for building large statistical cluster samples across $0.1 < z < 2$.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Full $p(z)$ estimation from $g, r, z, \mathrm{W1}, \mathrm{W2}$ photometry and mismatch PDF modeling.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ from CAMIRA, redMaPPer, and MaDCoWS compared against MaDCoWS2 $\mathrm{S/N}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Redshift-dependent power-law scaling relations between $\mathrm{S/N}$ and cluster mass, gas mass, X-ray luminosity, and richness.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-survey validation linking optical/IR $\mathrm{S/N}$ to SZ ($M_{500}^{\rm ACT}$) and X-ray ($L_{\rm 500kpc}^{\rm eFEDS}, M_{\rm gas,500kpc}^{\rm XXL}$) observables.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Millimeter cluster selection in ACT, SPT, and Planck contrasted with optical/IR depth and mass reach.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Transition from protoclusters to quenched cluster cores around $z \sim 1.5\text{--}2$ motivating the high-$z$ search.

## Limitations & Caveats

- **Spurious deblending of extended galaxies:** The `crowdsource` point-source detection algorithm in **CatWISE2020** (`entities/catwise2020`, candidate) can fragment resolved nearby galaxies into multiple detections lacking optical counterparts, mimicking high-redshift galaxies; this requires bright-star/artifact flag cuts (`cc_flag == 0`, `ab_flag == 0`), galaxy masks, and rejection of $z > 1$ objects with $s > 2^{\prime\prime}$ within $2.5 R_e$ of low-$z$ ($z < 0.5$, $m_z < 17$) extended galaxies.[^raw]
- **Crowded-field mismatching:** The probability of spurious positional matches between **CatWISE2020** (`entities/catwise2020`, candidate) and DECaLS increases with local source density, requiring density-dependent $\sigma$ and $\mu$ parameters in the match-probability model.[^raw]
- **Incomplete sky coverage in DR1:** DR1 is restricted to $1461\;\mathrm{deg}^2$ in the HSC equatorial fields, limiting the overlap sample size with external catalogs compared to the planned $>8000\;\mathrm{deg}^2$ full DECaLS release.[^raw]

## Key Figures

- `10R20_-40D-30.MC2_Fig_sep.pdf` — Distribution of nearest-match angular separation $s$ (observed, shifted random, and real difference) and real-match fraction $f_{\rm real}(s)$ fitted with a complementary error function for the tile at $\alpha = 15^\circ, \delta = -35^\circ$.[^raw]
- `MOO2_1163.png` — Cluster candidate figure for MOO2 1163.[^raw]
- `MOO2_1163_w.png` — Wide-field or *WISE* panel figure for MOO2 1163.[^raw]
- `MOO2_11708.png` — Cluster candidate figure for MOO2 11708.[^raw]
- `MOO2_11708_w.png` — Wide-field or *WISE* panel figure for MOO2 11708.[^raw]
- `MOO2_11844.png` — Cluster candidate figure for MOO2 11844.[^raw]
- `MOO2_11844_w.png` — Wide-field or *WISE* panel figure for MOO2 11844.[^raw]
- `MOO2_12.png` — Cluster candidate figure for MOO2 12.[^raw]
- `MOO2_12242.png` — Cluster candidate figure for MOO2 12242.[^raw]
- `MOO2_12242_w.png` — Wide-field or *WISE* panel figure for MOO2 12242.[^raw]
- `MOO2_12760.png` — Cluster candidate figure for MOO2 12760.[^raw]
- `MOO2_12760_w.png` — Wide-field or *WISE* panel figure for MOO2 12760.[^raw]
- `MOO2_13.png` — Cluster candidate figure for MOO2 13.[^raw]
- `MOO2_1396.png` — Cluster candidate figure for MOO2 1396.[^raw]
- `MOO2_1396_w.png` — Wide-field or *WISE* panel figure for MOO2 1396.[^raw]

[^raw]: Thongkham, Khunanon (2024). "The Massive and Distant Clusters of WISE Survey 2: Equatorial First Data Release." 2024ApJ...967..123T.
