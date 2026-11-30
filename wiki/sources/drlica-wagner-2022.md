---
type: Source
title: "The DECam Local Volume Exploration Survey Data Release 2"
description: "Presents the DECam Local Volume Exploration Survey Data Release 2 (DELVE DR2) four-band ($g, r, i, z$) catalog-level co-add, external cross-match tables on Astro Data Lab, and S/N=5 depth maps."
tags: ["optical-surveys", "data-release", "photometric-catalogs", "author-selection"]
author_selection: true
aliases: ["2022ApJS..261...38D", "2203.16565"]
bibcode: "2022ApJS..261...38D"
arxiv: "2203.16565"
doi: "10.3847/1538-4365/ac78eb"
year: 2022
first_author: "Drlica-Wagner, A."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJS..261...38D"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJS..261...38D"
    title: "The DECam Local Volume Exploration Survey Data Release 2"
    author: "human:drlica-wagner"
    last_modified: "2022-01-01T00:00:00Z"
---

# Drlica-Wagner (2022): The DECam Local Volume Exploration Survey Data Release 2

## Summary
The DECam Local Volume Exploration Survey Data Release 2 (DELVE DR2) compiles a multi-band ($g, r, i, z$) photometric catalog assembled from a catalog-level co-add of individual single-epoch DECam exposures.[^raw] The largest single exposure contributors to the DELVE DR2 dataset are the Dark Energy Survey (DES), the DECam Legacy Survey (DECaLS), and the DELVE program itself, supplemented by archival community and Target-of-Opportunity programs.[^raw]

The DELVE DR2 catalog is hosted by the Astro Data Lab in the `DELVE_DR2.OBJECTS` table (`DELVE.DR2_MAIN`), which provides 126 columns covering astrometry, adaptive aperture and PSF photometry, star--galaxy morphology classifiers, interstellar extinction, HEALPix/HTM spatial indices, and weighted-average multi-epoch quantities.[^raw] Alongside the main catalog, DELVE DR2 provides $1\farcs5$ angular cross-match tables to five external surveys: AllWISE, Gaia EDR3, NSC DR2, SDSS DR16, and unWISE DR1.[^raw] *(Note: the middle sections of the source TeX were truncated in the provided input, so only the title/author metadata, program exposure table tail, and Appendices on tables and depth are represented here.)*[^raw]

## Key Claims & Measurements
- **Main catalog schema:** The `DELVE_DR2.OBJECTS` (`DELVE.DR2_MAIN`) table hosted at Astro Data Lab contains 126 columns per object across the $g, r, i, z$ bands, derived from a catalog-level co-add of single-epoch measurements.[^raw]
- **External cross-matches:** Five cross-match tables (`DELVE_DR2.X1P5__OBJECTS__*`) match DELVE DR2 sources within $1\farcs5$ (`DISTANCE` in arcseconds) against AllWISE, Gaia EDR3, NSC DR2, SDSS DR16 (`SPECOBJ`), and unWISE DR1.[^raw]
- **$\mathrm{S/N} = 5$ depth criterion:** The 5-sigma PSF magnitude limits in $g, r, i, z$ are defined as the magnitude at which the median statistical PSF magnitude uncertainty reaches $\delta m = 0.2171\ \mathrm{mag}$.[^raw]
- **Depth map pixelization:** Sky maps of the $\mathrm{S/N} = 5$ depth are computed in $\approx 12\ \mathrm{arcmin}^2$ HEALPix pixels at resolution $N_{\rm side} = 1024$ and displayed in an equal-area McBryde--Thomas flat polar quartic projection in equatorial coordinates.[^raw]
- **Morphology classification:** `EXTENDED_CLASS_{G,R,I,Z}` encodes a `SPREAD_MODEL`-based morphology flag with discrete values $-9$ (unknown), $0$ (high-confidence star), $1$ (likely star), $2$ (likely galaxy), and $3$ (high-confidence galaxy).[^raw]

## Key Equations & Formalism
- **$\mathrm{S/N} = 5$ depth threshold** (Appendix `app:depth`):
  $$\delta m = 0.2171\ \mathrm{mag}$$
  where $\delta m$ is the median statistical uncertainty in `MAG_PSF` used to evaluate the $\mathrm{S/N} = 5$ limiting magnitude in each $N_{\rm side} = 1024$ HEALPix pixel.[^raw]
- **Extinction correction** (Table `DELVE.DR2_MAIN`):
  $$m_{\rm corr} = m - \mathrm{EXTINCTION}_{b}$$
  where $m$ is a measured magnitude (`MAG_AUTO`, `MAG_PSF`, or weighted-average equivalents) in band $b \in \{g, r, i, z\}$ and $\mathrm{EXTINCTION}_{b}$ is the Schlegel et al. (1998) interstellar extinction column.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z$ | DECam optical/near-IR passbands | dimensionless band index |
| $\delta m$ | Statistical PSF magnitude uncertainty ($\delta m = 0.2171\ \mathrm{mag}$ at $\mathrm{S/N}=5$) | mag |
| $E(B-V)$ | Galactic reddening from Schlegel et al. (1998) (`EBV`) | mag |
| $N_{\rm side}$ | HEALPix resolution parameter (`RING256`, `HPX2048`, `NEST4096`, depth maps at $1024$) | dimensionless |
| $\mathrm{S/N}$ | Signal-to-noise ratio (depth evaluated at $\mathrm{S/N}=5$) | dimensionless |
| `MAG_PSF` | Point-spread-function magnitude from best exposure in each band | mag |
| `MAG_AUTO` | Automatic aperture magnitude from best exposure in each band | mag |
| `SPREAD_MODEL` | Likelihood-based star--galaxy morphology classifier | dimensionless |
| `T_EFF` | Effective exposure time scale factor for best exposure | dimensionless |
| `DISTANCE` | Angular separation in cross-match tables (threshold $1\farcs5$) | arcsec |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — One of the largest single contributors of DECam exposures to the DELVE DR2 dataset.[^raw]
- [DECam Legacy Survey (DECaLS)](../entities/decals.md) — One of the largest single contributors of DECam exposures to DELVE DR2.[^raw]
- [DECam Local Volume Exploration Survey (DELVE)](../entities/delve.md) — Primary survey program producing the DR2 co-added catalog and depth maps.[^raw]
- **Astro Data Lab** (`entities/astro-data-lab`, candidate) — Hosts `DELVE_DR2.OBJECTS` and the five external cross-match tables.[^raw]
- [SExtractor](../entities/sextractor.md) — Provides `CLASS_STAR`, `FLAGS`, and aperture/photometric measurements in `DELVE.DR2_MAIN`.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Major exposure contributor to DELVE DR2.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR16 spectroscopic catalog (`SDSS_DR16__SPECOBJ`) cross-matched within $1\farcs5$.[^raw]
- [DECam Local Volume Exploration Survey (DELVE)](../entities/delve.md) — Subject of the data release.[^raw]
- [DECam Legacy Survey (DECaLS)](../entities/decals.md) — Major exposure contributor to DELVE DR2.[^raw]
- **Astro Data Lab** (`entities/astro-data-lab`, candidate) — Data hosting and query platform for DELVE DR2 tables.[^raw]
- **Gaia EDR3** (`entities/gaia-edr3`, candidate) — External astrometric/photometric catalog cross-matched within $1\farcs5$.[^raw]
- **AllWISE** (`entities/allwise`, candidate) — External infrared catalog cross-matched within $1\farcs5$.[^raw]
- **unWISE DR1** (`entities/unwise-dr1`, candidate) — External infrared catalog cross-matched within $1\farcs5$.[^raw]
- **NOIRLab Source Catalog (NSC) DR2** (`entities/nsc-dr2`, candidate) — External optical catalog cross-matched within $1\farcs5$.[^raw]
- [SExtractor](../entities/sextractor.md) — Source extraction and star--galaxy classification (`CLASS_STAR`, `FLAGS`).[^raw]

## Concepts Covered
- [PSF, Brighter-Fatter, and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF photometry (`MAG_PSF`) and `SPREAD_MODEL` star--galaxy separation rely on accurate PSF characterization.[^raw]
- **Photometric Survey Depth** (`concepts/photometric-survey-depth`, candidate) — $\mathrm{S/N}=5$ magnitude limit maps in $g, r, i, z$ computed in $N_{\rm side}=1024$ HEALPix pixels.[^raw]
- **Star--Galaxy Classification** (`concepts/star-galaxy-classification`, candidate) — Discrete `EXTENDED_CLASS` morphology flags derived from `SPREAD_MODEL` alongside `CLASS_STAR`.[^raw]

## Limitations & Caveats
- The `DELVE_DR2.OBJECTS` table is assembled from a catalog-level co-add of single-epoch measurements rather than an image-level co-add.[^raw]
- Extinction values in `EXTINCTION_{G,R,I,Z}` are not pre-subtracted from the reported magnitude columns and must be subtracted by the user.[^raw]
- Cross-match tables are restricted to a fixed $1\farcs5$ angular search radius between DELVE DR2 and external catalogs.[^raw]

## Key Figures
- `maglim_psf_5sig_g_n1024.pdf` — Sky map and histogram of the $g$-band $\mathrm{S/N}=5$ `MAG_PSF` magnitude limit at $N_{\rm side}=1024$ in McBryde--Thomas flat polar quartic projection.[^raw]
- `maglim_psf_5sig_r_n1024.pdf` — Sky map and histogram of the $r$-band $\mathrm{S/N}=5$ `MAG_PSF` magnitude limit at $N_{\rm side}=1024$.[^raw]
- `maglim_psf_5sig_i_n1024.pdf` — Sky map and histogram of the $i$-band $\mathrm{S/N}=5$ `MAG_PSF` magnitude limit at $N_{\rm side}=1024$.[^raw]
- `maglim_psf_5sig_area.pdf` — Cumulative area versus $\mathrm{S/N}=5$ PSF magnitude limit.[^raw]
- `maglim_psf_5sig_hist.pdf` — Histogram of $\mathrm{S/N}=5$ PSF magnitude limits.[^raw]
- `delve_dr2_footprint.pdf` — DELVE DR2 sky footprint.[^raw]
- `delve_dr2_mjd_median_n256.pdf` — Median MJD of observations across the footprint at $N_{\rm side}=256$.[^raw]
- `astrom_gaia_edr3_g_n128.pdf` — Astrometric comparison against Gaia EDR3 at $N_{\rm side}=128$.[^raw]
- `gri_offset_and_sub_v2.pdf` — Photometric $g, r, i$ offset and subtraction diagnostic.[^raw]
- `delve_galaxy_sel.pdf` — Galaxy selection diagnostic plot.[^raw]
- `delve_stellar_sel.pdf` — Stellar selection diagnostic plot.[^raw]
- `footprint_gal_g_n1024.pdf` — Galaxy density footprint in $g$-band at $N_{\rm side}=1024$.[^raw]
- `footprint_star_g_n1024.pdf` — Stellar density footprint in $g$-band at $N_{\rm side}=1024$.[^raw]
- `DELVE_DR2.pdf` — Overview figure for DELVE DR2.[^raw]

[^raw]: Drlica-Wagner, A. (2022). "The DECam Local Volume Exploration Survey Data Release 2." 2022ApJS..261...38D.
