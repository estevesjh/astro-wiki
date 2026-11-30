---
type: Source
title: "The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters"
description: "Optical follow-up of 470 ROSAT point sources with bright mid-IR and radio emission identifies 11 cluster candidates, confirms two new massive clusters (CHIPS1356-3421 and CHIPS1911+4455), and constrains the occurrence rate of X-ray point-source-like clusters to 2 ± 1%."
tags: ["clusters", "xray-clusters", "brightest-cluster-galaxies", "agn-feedback"]
aliases: ["2021ApJ...910...60S", "2101.01730"]
bibcode: "2021ApJ...910...60S"
arxiv: "2101.01730"
doi: "10.3847/1538-4357/abe1bc"
year: 2021
first_author: "Somboonpanyakul, Taweewat"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJ...910...60S"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJ...910...60S"
    title: "The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters"
    author: "human:somboonpanyakul"
    last_modified: "2021-01-01T00:00:00Z"
---

# Somboonpanyakul (2021): The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters

## Summary
The Clusters Hiding in Plain Sight (*CHiPS*) survey searches for galaxy clusters at $0.1 < z < 0.7$ hosting extreme brightest cluster galaxies (BCGs)—such as strong starbursts or active galactic nuclei (AGN)—that caused them to be misclassified as isolated X-ray point sources in the [ROSAT](../entities/rosat.md) All-Sky Survey catalogs (RASS-BSC and RASS-FSC).[^raw] Starting from 3,450 objects detected across X-ray ([ROSAT](../entities/rosat.md)), radio (**NVSS** / **SUMSS**), mid-IR ([WISE](../entities/wise.md)), and near-IR ([2MASS](../entities/2mass.md)), the authors apply color cuts normalized to near-IR flux and remove $|b| < 15^{\circ}$ Galactic plane sources and NED-known $z < 0.1$ or $z > 0.7$ objects, yielding 470 targets for optical follow-up.[^raw]

Optical imaging of all 470 candidates is carried out using [SDSS](../entities/sdss.md) DR14 (256 targets), [Pan-STARRS](../entities/pan-starrs.md) DR1 (64 targets), and pointed 4-band ($g, r, i, z$) observations with **PISCO** on the 6.5m [Magellan Telescope](../entities/magellan.md) (150 southern targets over 9 nights in 2017).[^raw] Using a dedicated optical cluster-finding algorithm around the X-ray positions, the survey identifies 11 cluster candidates: 6 previously known clusters with starburst- or QSO-hosting BCGs, 2 false associations of foreground/background clusters, and 3 newly discovered candidates followed up with the [Chandra X-ray Observatory](../entities/chandra.md).[^raw]

[Chandra](../entities/chandra.md) observations confirm 2 newly discovered massive galaxy clusters—CHIPS1356-3421 (surrounding PKS1353-341) and CHIPS1911+4455—while placing an upper limit of $\sim 10^{14}\,\mathrm{M}_\odot$ on the third candidate.[^raw] CHIPS1911+4455 hosts a massive blue central galaxy and a low-entropy core ($\sim 10\,\mathrm{kpc}$) resembling the Phoenix cluster, but exhibits a highly disturbed large-scale X-ray morphology.[^raw] The survey measures the occurrence rate of clusters misclassified as X-ray point sources (with bright mid-IR and radio emission) to be $2 \pm 1\%$ and the occurrence rate of Phoenix-like runaway cooling cores to be $< 1\%$, implying that [eROSITA](../entities/erosita.md) could miss $\sim 2000$ such clusters if it classifies clusters solely by extended X-ray emission.[^raw]

## Key Claims & Measurements
- **Target selection:** Cross-matching [ROSAT](../entities/rosat.md) RASS-BSC/RASS-FSC with **NVSS**/**SUMSS**, [WISE](../entities/wise.md), and [2MASS](../entities/2mass.md) yields 3,450 multiwavelength sources; applying Phoenix-like X-ray/mid-IR/radio-to-near-IR color cuts, $|b| \ge 15^{\circ}$, and $0.1 < z < 0.7$ filtering leaves 470 candidates for optical follow-up.[^raw]
- **Optical follow-up breakdown:** 256 candidates observed with [SDSS](../entities/sdss.md) DR14, 64 with [Pan-STARRS](../entities/pan-starrs.md) DR1, and 150 with **PISCO** on [Magellan](../entities/magellan.md) (5-minute total exposure per target, split into two 2.5-minute dithered exposures).[^raw]
- **Cluster candidate yield:** 11 optical cluster candidates are identified, comprising 6 rediscovered known clusters (including Abell 1835, Zwicky 3146, IRAS 09104+4109, and the Phoenix cluster), 2 false foreground/background associations, and 3 new candidates.[^raw]
- **X-ray confirmation:** [Chandra](../entities/chandra.md) follow-up confirms 2 new clusters (CHIPS1356-3421 and CHIPS1911+4455) and finds no extended ICM emission for the third candidate down to a mass upper limit of $\sim 10^{14}\,\mathrm{M}_\odot$.[^raw]
- **CHIPS1911+4455 properties:** Total mass $M_{500} = 6.0 \pm 1.0 \times 10^{14}\,\mathrm{M}_\odot$ (from the $Y_{\rm x}-M_{500}$ relation) and 0.1–2.4 keV X-ray luminosity $L_{\rm X} = 1.9 \times 10^{45}\,\mathrm{erg\,s^{-1}}$, with core entropy at $\sim 10\,\mathrm{kpc}$ comparable to the Phoenix cluster.[^raw]
- **Occurrence rates:** Clusters appearing as X-ray point sources in [ROSAT](../entities/rosat.md)-like surveys with bright mid-IR and radio emission occur at a rate of $2 \pm 1\%$, and clusters with runaway cooling cores like Phoenix occur at $< 1\%$, consistent with Chaotic Cold Accretion (CCA) flicker-noise statistics.[^raw]
- **Uniqueness of Phoenix:** No cluster at $z < 0.7$ hosts a central starburst more massive than Phoenix within a factor of $\sim 3$ in magnitude.[^raw]
- **eROSITA forecast:** Assuming $10^5$ clusters detected by [eROSITA](../entities/erosita.md), a $2\%$ misidentification fraction corresponds to $\sim 2000$ groups and clusters that could be missed if classification relies solely on extended X-ray emission.[^raw]

## Key Equations & Formalism
- **SDSS star/galaxy separation cut** (objects classified as extended galaxies with `type = 3`):
  $$\mathrm{Mag_{PSF}} - \mathrm{Mag_{cmodel}} > 0.145$$
  where $\mathrm{Mag_{PSF}}$ is the PSF magnitude and $\mathrm{Mag_{cmodel}}$ is the composite model magnitude.[^raw]
- **Reference straight-line star/galaxy separation cut** (contrasted with the magnitude-dependent exponential model used for [Pan-STARRS](../entities/pan-starrs.md) DR1 in $r$ and $i$ bands):
  $$\mathrm{Mag_{PSF}} - \mathrm{Mag_{Kron}} > 0.05$$
  where $\mathrm{Mag_{Kron}}$ is the Kron magnitude.[^raw]
- **Assumed flat $\Lambda$CDM cosmology** (used throughout for distances, luminosities, and mass estimates, with $1\sigma$ errors):
  $$H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad \Omega_{\mathrm{m}} = 0.3, \quad \Omega_{\Lambda} = 0.7$$
  where $H_0$ is the Hubble constant, $\Omega_{\mathrm{m}}$ is the total matter density parameter, and $\Omega_{\Lambda}$ is the dark energy density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift (photometric or spectroscopic) | dimensionless |
| $H_0$ | Hubble constant ($70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ assumed) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_{\mathrm{m}}$ | Total matter density parameter ($0.3$ assumed) | dimensionless |
| $\Omega_{\Lambda}$ | Dark energy density parameter ($0.7$ assumed) | dimensionless |
| $M_{500}$ | Total cluster mass within $R_{500}$ (via $Y_{\rm x}-M_{500}$) | $\mathrm{M}_\odot$ |
| $Y_{\rm x}$ | X-ray Comptonization parameter analogue ($M_{\rm gas} T_{\rm X}$) | $\mathrm{M}_\odot\,\mathrm{keV}$ |
| $L_{\rm x}$ | Cluster X-ray luminosity (0.1–2.4 keV band) | $\mathrm{erg\,s^{-1}}$ |
| $\mathrm{SFR}$ | Central galaxy star formation rate | $\mathrm{M}_\odot\,\mathrm{yr^{-1}}$ |
| $\mathrm{Mag_{PSF}}$ | Point-spread-function magnitude | mag |
| $\mathrm{Mag_{cmodel}}$ | SDSS composite model magnitude | mag |
| $\mathrm{Mag_{Kron}}$ | Pan-STARRS Kron magnitude | mag |
| $z_{\rm sdss}$ | SDSS archival photometric redshift | dimensionless |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) — RASS Bright Source Catalog (RASS-BSC) and Faint Source Catalog (RASS-FSC) used as the parent X-ray point-source catalog.[^raw]
- **NVSS** (`entities/nvss`, candidate) & **SUMSS** (`entities/sumss`, candidate) — 1.4 GHz and southern radio catalogs cross-matched with ROSAT.[^raw]
- [WISE](../entities/wise.md) & [2MASS](../entities/2mass.md) — Mid-IR and near-IR all-sky catalogs used for flux-ratio color cuts and astrometric reference.[^raw]
- [SDSS](../entities/sdss.md) — DR14 $u, g, r, i, z$ photometry (`modelMag`) and photometric redshifts ($z_{\rm sdss}$) for 256 northern candidates.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — DR1 $g, r, i, z, y$ Kron and PSF photometry for 64 candidates at $\delta > -30^\circ$.[^raw]
- [Magellan Telescope](../entities/magellan.md) — 6.5m telescope with **PISCO** (`entities/pisco`, candidate) and **LDSS-3** (`entities/ldss-3`, candidate) for 150 southern targets.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS follow-up imaging ($0.5^{\prime\prime}$ resolution) to separate central point sources from extended ICM emission.[^raw]
- [Planck](../entities/planck.md) — Compton $Y$-maps used to inspect SZ counterparts of CHIPS1356-3421, CHIPS1911+4455, and CHIPS2155-3727.[^raw]
- [SExtractor](../entities/sextractor.md), [SCAMP](../entities/scamp.md), [CIAO](../entities/ciao.md), and [astropy](../entities/astropy.md) — Image reduction, astrometric calibration, X-ray analysis, and Python data analysis tools.[^raw]

## Entities Mentioned
- [ROSAT](../entities/rosat.md) — Parent all-sky X-ray survey (RASS-BSC and RASS-FSC).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — High-resolution X-ray follow-up observatory.[^raw]
- [SDSS](../entities/sdss.md) — Northern optical follow-up imaging and photo-$z$ catalog (DR14).[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Wide-field optical survey (DR1) for $\delta > -30^\circ$.[^raw]
- [Magellan Telescope](../entities/magellan.md) — Southern 6.5m telescope hosting PISCO and LDSS-3.[^raw]
- [WISE](../entities/wise.md) — Mid-IR all-sky survey used in target color selection.[^raw]
- [2MASS](../entities/2mass.md) — Near-IR survey used for flux normalization and astrometry.[^raw]
- [Planck](../entities/planck.md) — CMB/SZ survey providing $Y$-map checks and cosmological context.[^raw]
- [eROSITA](../entities/erosita.md) — Next-generation all-sky X-ray survey for which selection-bias forecasts are made.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical survey noted for future follow-up of blue-BCG clusters.[^raw]
- [REFLEX](../entities/reflex.md) — ROSAT-based X-ray cluster survey benchmarked against CHIPS1911+4455 luminosity.[^raw]
- [DES](../entities/des.md) — Noted as unavailable at the onset of the CHiPS project.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Extreme starburst and AGN-hosting central galaxies driving X-ray point-source misclassification.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Sensitivity of cluster counts to X-ray selection functions and missing point-like systems.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — SDSS and BPZ photo-$z$ estimation used to identify galaxy overdensities around X-ray sources.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Foreground/background cluster superpositions causing 2 false associations among the 11 candidates.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift-independent cluster detection used to discover Phoenix and cross-check CHiPS candidates in *Planck* $Y$-maps.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical basis linking cluster abundance to $\Omega_{\mathrm{m}}$ and $\sigma_8$.[^raw]
- **X-ray Selection Function** (`concepts/xray-selection-function`, candidate) — Bias introduced when extended-source criteria miss cool-core or QSO-dominated clusters.[^raw]
- [AGN Feedback & Cooling Flows](../concepts/agn-feedback.md) — Kinetic and radiative feedback modes and Chaotic Cold Accretion (CCA) regulating ICM cooling.[^raw]

## Limitations & Caveats
- **Radio and mid-IR selection bias:** Requiring bright 1.4 GHz radio and mid-IR emission relative to near-IR favors Phoenix-like obscured/radio-loud systems and excludes radio-quiet or optically luminous unobscured quasars (such as H1821+643), making the $2 \pm 1\%$ occurrence rate a lower limit on all missed clusters.[^raw]
- **Redshift and Galactic-plane cuts:** Excluding $|b| < 15^{\circ}$ avoids Milky Way extinction and foreground stars, while NED filtering restricts the sample to $0.1 < z < 0.7$ (excluding low-$z$ systems like Perseus and $z > 0.7$ systems like 3C 186 and 3C 254).[^raw]
- **Matching-radius and blending losses:** Systems with large X-ray/radio positional offsets due to blended nearby radio galaxies (e.g., MACS1931.8-2634 with a $36^{\prime\prime}$ RASS–NVSS offset) or mid-IR colors just outside the cut (RXJ1504.1-0248, RXJ1532.9+3021) are missed.[^raw]
- **Optical BCG identification:** Standard red-sequence BCG finders can miss massive blue starburst BCGs such as CHIPS1911+4455 unless non-typical blue central galaxies are permitted.[^raw]

## Key Figures
- `panstar_star_gal.pdf` — Star/galaxy separation in the [Pan-STARRS](../entities/pan-starrs.md) catalog using PSF vs. Kron magnitudes in $r$ and $i$ bands (orange: stars; blue: galaxies).[^raw]
- `all_chips_v3.pdf` — Summary figure of the *CHiPS* sample (extracted in raw directory).[^raw]
- `all_hist_v5.pdf` — Histogram distribution across the *CHiPS* sample (extracted in raw directory).[^raw]
- `aplpy4_Field292_img5.pdf` — Multi-band imaging cutout for Field 292 (extracted in raw directory).[^raw]
- `hist_seeing2.pdf` — Distribution of seeing conditions for the observations (extracted in raw directory).[^raw]
- `magnitude_lim.pdf` — Limiting magnitude comparison across the optical follow-up surveys (extracted in raw directory).[^raw]
- `optical_v5.pdf` — Optical follow-up properties of *CHiPS* candidates (extracted in raw directory).[^raw]
- `paper_bpz_CHIPS1911+4455.pdf` — Photometric redshift distribution for CHIPS1911+4455 (extracted in raw directory).[^raw]
- `pisco_sdss_z.pdf` — Comparison of PISCO and SDSS photometric redshifts (extracted in raw directory).[^raw]
- `redshift_sdss-bpzv2.pdf` — Comparison between SDSS and BPZ photometric redshifts (extracted in raw directory).[^raw]
- `reflex-fit2.pdf` — Fit to the REFLEX cluster sample properties (extracted in raw directory).[^raw]
- `reflex-floor2.pdf` — Luminosity/flux floor comparison with REFLEX (extracted in raw directory).[^raw]
- `reflex-lum.pdf` — X-ray luminosity comparison with REFLEX clusters (extracted in raw directory).[^raw]
- `reflex-v3.pdf` — REFLEX comparison plot (extracted in raw directory).[^raw]
- `richness_correction.pdf` — Richness correction diagnostic for the optical cluster-finding algorithm (extracted in raw directory).[^raw]

[^raw]: Somboonpanyakul, Taweewat (2021). "The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters." 2021ApJ...910...60S.
