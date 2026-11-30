---
type: Source
title: "Galaxy Clusters Discovered via the Thermal Sunyaev-Zel'dovich Effect in the 500-square-degree SPTpol Survey"
description: "Presents the deepest thermal Sunyaev-Zel'dovich galaxy cluster catalog to date from the 500-square-degree SPTpol survey, including optical/IR confirmation, mass calibration, contamination tests, and public millimeter-wave map releases."
tags: ["cluster-cosmology", "sz-clusters", "sptpol"]
aliases: ["2024OJAp....7E..13B", "2311.07512"]
bibcode: "2024OJAp....7E..13B"
arxiv: "2311.07512"
doi: "10.48550/arXiv.2311.07512"
year: 2024
first_author: "Bleem, L. E."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024OJAp....7E..13B"
sources:
  - id: "raw"
    resource: "../../raw/2024OJAp....7E..13B"
    title: "Galaxy Clusters Discovered via the Thermal Sunyaev-Zel'dovich Effect in the 500-square-degree SPTpol Survey"
    author: "human:bleem"
    last_modified: "2024-01-01T00:00:00Z"
---

# Bleem (2024): Galaxy Clusters Discovered via the Thermal Sunyaev-Zel'dovich Effect in the 500-square-degree SPTpol Survey

## Summary
This work presents the galaxy cluster catalog detected via the thermal Sunyaev-Zel'dovich (tSZ) effect in 95 and 150 GHz millimeter-wave maps from the 500-square-degree SPTpol survey, constructed from over 4,000 observations of the SPTpol 500d field.[^raw] Candidates are selected at detection significance $\xi > 4$ after subtracting moderate signal-to-noise emissive sources from the temperature maps prior to cluster finding to reduce spurious detections.[^raw] Optical and infrared imaging from DECam, WISE, and Spitzer is analyzed using the MCMF algorithm and a related IR-based code to probabilistically confirm clusters and assign redshifts, yielding a confirmed sample purity of $\sim 94\%$ and an approximately redshift-independent mass threshold at $z > 0.25$.[^raw]

Cluster masses ($M_{500c}$) are estimated via a $\xi$--mass scaling relation calibrated by matching the observed cluster abundance to a fixed $\Lambda$CDM cosmology, with relative calibration across SPT-SZ, SPTpol 100d, and SPTpol 500d using simulations.[^raw] The authors also evaluate astrophysical contamination from synchrotron radio sources (using 843 MHz SUMSS data) and dusty/radio emission (via internal 95 GHz vs. 150 GHz single-frequency detections), and compare their catalog against SPTpol 100d, SPT-SZ, ACT, DES Y3 redMaPPer, and Wen & Han (2022) samples.[^raw] Alongside the catalog, the collaboration publicly releases the coadded 95 and 150 GHz maps and associated data products.[^raw]

## Key Claims & Measurements
- The coadded SPTpol 500d millimeter-wave maps reach depths of $5.3\,\mu\mathrm{K}_{\mathrm{CMB}}\text{-arcmin}$ at 150 GHz and $11.7\,\mu\mathrm{K}_{\mathrm{CMB}}\text{-arcmin}$ at 95 GHz, with effective angular resolutions of $1\farcm{2}$ and $1\farcm{7}$, respectively.[^raw]
- The survey covers five times the area of the SPTpol 100d analysis and achieves approximately two-to-three times lower noise than the SPT-SZ and ACTpol cluster survey maps.[^raw]
- Cluster candidates are selected at significance $\xi > 4$, and the confirmed sample has an expected purity of $\sim 94\%$.[^raw]
- Confirmed clusters span $1.5 \times 10^{14} < M_{500c} < 9 \times 10^{14}\,M_\odot$ in mass and $0.03 < z \lesssim 1.6$ in redshift, with a median mass of $2.5 \times 10^{14}\,M_\odot$ and a median redshift of $z = 0.7$.[^raw]
- At $z > 0.25$, the sample is expected to be $>90\%$ complete at $M_{500c} > 3.5 \times 10^{14}\,M_\odot$; 21% of the confirmed clusters (114 systems) lie at $z > 1$.[^raw]
- Extrapolating 843 MHz SUMSS radio fluxes predicts a median SZ signal-to-noise contamination of $\Delta \xi_{\mathrm{med}} = 0.032$ ($\sim 0.8\%$ of the $\xi = 4$ threshold), with $\sim 7\%$ of candidates having predicted contamination $> \Delta \xi = 1$, though single-frequency 95 and 150 GHz checks indicate insignificant radio or CIB contamination except in $< 1\%$ of systems.[^raw]
- Cross-matching recovers 73, 97, and 141 clusters in common with SPTpol 100d, SPT-SZ, and ACT, respectively; common clusters are detected at $\sim 1.7\times$ higher signal-to-noise in SPTpol 500d than in SPT-SZ or ACT, and SPT masses are $\sim 1.07\times$ higher than ACT reported masses.[^raw]
- Spatial-redshift matching to wide-field optical/IR catalogs finds good matches for 81% (Wen & Han 2022) and 70% (DES Y3 redMaPPer) of the SPTpol sample, with matched redshift scatter $\sigma_{\delta_z}/(1+z) = 0.009$ for DES Y3 redMaPPer and $0.014$ for Wen & Han (2022) at $z < 1$, broadening to $\sigma_{\delta_z}/(1+z) = 0.04$ for Wen & Han (2022) at $z > 1$.[^raw]

## Key Equations & Formalism
- Note: The detailed derivations and scaling-relation equations reside in the middle sections of the paper not included in the provided text excerpt; only the explicit quantitative definitions and summary metrics present in the available text are recorded here.[^raw]
- Cluster candidate selection threshold:
  $$\xi > 4$$
  where $\xi$ is the thermal SZ detection significance in the matched-filtered millimeter-wave maps.[^raw]
- Redshift comparison scatter metric between SPTpol 500d and wide-field optical/IR catalogs:
  $$\frac{\sigma_{\delta_z}}{1 + z}$$
  measured at $0.009$ (DES Y3 redMaPPer, $z < 1$), $0.014$ (Wen & Han 2022, $z < 1$), and $0.04$ (Wen & Han 2022, $z > 1$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | SZ cluster detection significance | dimensionless |
| $\Delta \xi$ | Predicted contamination to SZ detection significance | dimensionless |
| $\Delta \xi_{\mathrm{med}}$ | Median predicted radio contamination to $\xi$ | dimensionless |
| $M_{500c}$ | Cluster mass within radius enclosing 500 times critical density | $M_\odot$ |
| $z$ | Cluster redshift | dimensionless |
| $\sigma_{\delta_z}/(1+z)$ | Normalized redshift scatter between matched catalogs | dimensionless |

## Data, Mocks & Tools Used
- [SPTpol](../entities/sptpol.md) — 95 and 150 GHz millimeter-wave survey maps over $500\,\mathrm{deg}^2$ used for SZ cluster detection.[^raw]
- [DECam](../entities/decam.md) — Optical imaging used for cluster confirmation and redshift estimation.[^raw]
- [WISE](../entities/wise.md) — Infrared imaging used for high-redshift cluster confirmation.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — Infrared (IRAC) imaging used for high-redshift cluster confirmation.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter algorithm (and a related IR-based code) used to probabilistically confirm SZ candidates.[^raw]
- **Sydney University Molonglo Sky Survey (SUMSS)** (`entities/sumss`, candidate) — 843 MHz radio survey data used to estimate synchrotron contamination to the SZ signal.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — DES DR2 images served alongside SPTpol maps in the NCSA sky viewer, and DES Y3 redMaPPer catalog used for cross-matching.[^raw]

## Entities Mentioned
- [SPTpol](../entities/sptpol.md) — Primary 500-square-degree millimeter-wave survey and instrument.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Earlier SPT cluster survey used for cross-matching and relative mass calibration.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Next-generation SPT survey expected to surpass SPTpol in depth and area.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — External SZ cluster catalog (ACTpol / Hilton et al. 2021) used for signal-to-noise and mass comparison.[^raw]
- [Planck](../entities/planck.md) — Cited for SZ cluster catalogs and cosmological constraints.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Future CMB survey expected to build on SPTpol methodologies.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Future CMB survey expected to build on SPTpol methodologies.[^raw]
- [DES Year 3](../entities/des-y3.md) — Optical dataset underlying the DES Y3 redMaPPer comparison sample.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder compared against the SPTpol 500d catalog.[^raw]
- [MCMF](../entities/mcmf.md) — Optical/IR confirmation tool applied to SPTpol candidates.[^raw]
- [DECam](../entities/decam.md) — Optical camera providing follow-up imaging.[^raw]
- [WISE](../entities/wise.md) — Infrared satellite providing follow-up data.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — Infrared space telescope providing IRAC follow-up data.[^raw]
- **Sydney University Molonglo Sky Survey (SUMSS)** (`entities/sumss`, candidate) — External 843 MHz radio survey for synchrotron contamination modeling.[^raw]

## Concepts Covered
- **Thermal Sunyaev-Zel'dovich Effect** (`concepts/thermal-sunyaev-zeldovich-effect`, candidate) — Primary physical observable used to detect galaxy clusters in 95 and 150 GHz maps.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Abundance matching to fixed $\Lambda$CDM cosmology for mass calibration and future cosmological analyses.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-survey mass comparisons between SPTpol 500d, SPTpol 100d, SPT-SZ, and ACT, and optical/IR matching.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Abundance matching of observed cluster counts to a fixed $\Lambda$CDM cosmology to determine $\xi$--mass scaling parameters.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Optical/IR redshift estimation and comparison against DES Y3 redMaPPer and Wen & Han (2022).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Spurious low-richness chance associations identified when cross-matching SZ detections with wide-field optical/IR catalogs.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness properties evaluated for matched wide-field optical/IR systems.[^raw]

## Limitations & Caveats
- The $\xi$--mass scaling relation parameters are calibrated by matching cluster abundance to a fixed $\Lambda$CDM cosmology rather than independent weak-lensing mass measurements in this catalog release.[^raw]
- Estimating radio contamination at 95 and 150 GHz from 843 MHz SUMSS data requires a large frequency extrapolation and may overestimate the true contamination.[^raw]
- Blind wide-field redMaPPer searches systematically underestimate matched cluster redshifts at $z > 0.9$ (beyond their stated redshift reliability), and Wen & Han (2022) do not report redshift uncertainties at $z > 1$.[^raw]
- Chance spatial associations with low-richness optical/IR over-densities occur, particularly for high-redshift SZ clusters beyond the optical survey depth, requiring probabilistic confirmation techniques.[^raw]

## Key Figures
- `500d_completeness.pdf` — Extracted figure from the raw directory showing completeness of the SPTpol 500d cluster sample.[^raw]
- `purity.pdf` — Extracted figure from the raw directory showing cluster sample purity.[^raw]
- `false_counts.pdf` — Extracted figure from the raw directory showing false detection counts.[^raw]
- `mass_redshift_plot.pdf` — Extracted figure from the raw directory showing the mass--redshift distribution of the cluster sample.[^raw]
- `mass_comparisons.pdf` — Extracted figure from the raw directory comparing cluster masses across surveys.[^raw]
- `single_band_mass_test.pdf` — Extracted figure from the raw directory testing single-frequency (95 and 150 GHz) mass consistency.[^raw]
- `95GHz_source.pdf` — Extracted figure from the raw directory related to 95 GHz source analysis.[^raw]
- `optical_matches.pdf` — Extracted figure from the raw directory showing optical catalog matches.[^raw]
- `optical_redshifts_richness.pdf` — Extracted figure from the raw directory showing optical redshifts and richnesses (corresponding to the redshift comparison discussion).[^raw]
- `Spitzer_redshift_determination.pdf` — Extracted figure from the raw directory illustrating Spitzer IRAC redshift determination.[^raw]
- `highz_clusters.pdf` — Extracted figure from the raw directory highlighting high-redshift ($z > 1$) clusters.[^raw]
- `SPT-CLJ2331-5737.pdf` — Extracted figure from the raw directory showing cluster SPT-CLJ2331-5737.[^raw]
- `SPTpol_500d_zoom_SPT-CLJ2341-5724.pdf` — Extracted figure from the raw directory showing a zoomed view of SPT-CLJ2341-5724.[^raw]
- `ABC_GTC.pdf` — Extracted figure from the raw directory.[^raw]

[^raw]: Bleem, L. E. (2024). "Galaxy Clusters Discovered via the Thermal Sunyaev-Zel'dovich Effect in the 500-square-degree SPTpol Survey." 2024OJAp....7E..13B.
