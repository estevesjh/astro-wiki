---
type: Source
title: "A multicomponent matched filter cluster confirmation tool for eROSITA: initial application to the RASS and DES-SV data sets"
description: "Introduces the Multi-Component Matched Filter (MCMF) optical cluster confirmation and photometric redshift algorithm for X-ray surveys, confirming 88 clusters at 0.05 < z < 0.8 from 2RXS over 208.7 deg^2 of DES-SV."
tags: ["cluster-cosmology", "xray-clusters", "matched-filter"]
aliases: ["2018MNRAS.474.3324K", "1706.06577"]
bibcode: "2018MNRAS.474.3324K"
arxiv: "1706.06577"
doi: "10.1093/mnras/stx2929"
year: 2018
first_author: "Klein, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.474.3324K"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.474.3324K"
    title: "A multicomponent matched filter cluster confirmation tool for eROSITA: initial application to the RASS and DES-SV data sets"
    author: "human:klein"
    last_modified: "2018-01-01T00:00:00Z"
---

# Klein (2018): A multicomponent matched filter cluster confirmation tool for eROSITA: initial application to the RASS and DES-SV data sets

## Summary
This paper introduces the Multi-Component Matched Filter ([MCMF](../entities/mcmf.md)) cluster confirmation tool, designed for automated optical follow-up of large X-ray source catalogs such as those expected from [eROSITA](../entities/erosita.md) ($\sim 10^5$ cluster candidates) using [Dark Energy Survey (DES)](../entities/des.md) imaging.[^raw] Because most X-ray candidates at high redshift and low mass lack sufficient photons for X-ray-only redshifts, MCMF combines X-ray positional and flux priors with a multi-color red-sequence (RS) matched filter to compute a position- and color-weighted optical richness $\lambda_{\mathrm{MCMF}}(z)$ along the line of sight to each X-ray source.[^raw]

Peaks in $\lambda_{\mathrm{MCMF}}(z)$ yield photometric redshifts, richnesses, and uncertainties, and are calibrated against the richness distribution along random lines of sight without X-ray detections to quantify the probability of chance optical-X-ray superpositions.[^raw] As a pilot study, the authors apply MCMF to all sources—regardless of X-ray extent—in the Second [ROSAT](../entities/rosat.md) All-Sky Survey source catalog (**2RXS**, `entities/2rxs`, candidate) over the $208.7\,\mathrm{deg}^2$ unmasked SPT-East region of the **DES Science Verification (DES-SV)** (`entities/des-sv`, candidate) dataset.[^raw]

The method confirms 88 [ROSAT All-Sky Survey (RASS)](../entities/rass.md)-selected clusters across $0.05 < z < 0.8$ and masses $2\times 10^{13}$ to $2\times 10^{15}\,\mathrm{M}_\odot$, reaching sources up to ten times fainter than previous RASS cluster samples.[^raw] Cross-checks against [South Pole Telescope (SPT)](../entities/spt-sz.md)-selected clusters, [MCXC](../entities/mcxc.md), and [redMaPPer](../entities/redmapper.md) demonstrate consistent photometric redshifts, richnesses, and scaling-relation behavior, and indicate that full-DES follow-up of 2RXS will yield 1500 to 2500 clusters prior to eROSITA.[^raw]

## Key Claims & Measurements
- **Confirmed RASS+DES-SV cluster sample:** 88 2RXS-selected clusters confirmed by MCMF over $208.7\,\mathrm{deg}^2$ (225 tiles) of DES-SV, spanning $0.05 < z < 0.8$ and mass $2\times 10^{13}$ to $2\times 10^{15}\,\mathrm{M}_\odot$, following up X-ray sources up to 10 times fainter than typical prior RASS cluster samples.[^raw]
- **High-purity subsample:** Restricting to a conservative cut of $P_{\mathrm{cut}} > 0.999$ yields 39 clusters with an expected random-superposition contamination of 3%, roughly 10 times the number of [REFLEX](../entities/reflex.md) clusters in the same footprint.[^raw]
- **Photometric redshift accuracy:** Tested on 29 spectroscopically confirmed SPT-selected clusters using mock X-ray count rates derived from SZE masses, MCMF achieves $\delta z / (1+z) = 0.010$ ($\langle \sigma_z / (1+z) \rangle \approx 0.010$).[^raw]
- **X-ray luminosity--richness relation:** The sample exhibits a well-defined $L_{\mathrm{X}}$--$\lambda_{\mathrm{MCMF}}$ relation with intrinsic scatter $\delta \ln(\lambda_{\mathrm{MCMF}} \mid L_{\mathrm{X}}) = 0.21$, and SPT clusters lie on the high-mass extension of the RASS $\lambda_{\mathrm{MCMF}}$--mass relation.[^raw]
- **Survey completeness and full-DES forecast:** The confirmed sample is primarily RASS-limited out to $z \sim 0.9$ even at DES-SV depth, leading to a projected sample of 1500 to 2500 clusters when applied to the full DES footprint.[^raw]
- **DES-SV SPT-East data quality:** Across 223 measured tiles, median $10\sigma$ limiting magnitudes in $2''$ apertures are $24.26$ ($g$), $23.97$ ($r$), $23.22$ ($i$), and $22.59$ ($z$)—roughly $0.3\,\mathrm{mag}$ shallower than final DES depth—with stellar-locus orthogonal scatter of $\sigma_{\mathrm{gr-ri}} = 15\,\text{mmag}$, $\sigma_{\mathrm{ri-iz}} = 31\,\text{mmag}$, and $\sigma_{\mathrm{gr-rJ}} = 56\,\text{mmag}$, and an overall median bright-end repeatability scatter of $11.7\,\text{mmag}$ ($9.6$, $13.7$, $13.8$, and $11.7\,\text{mmag}$ in $griz$).[^raw]
- **2RXS catalog properties:** 2RXS contains $\sim 135{,}000$ detections with an estimated $\sim 30\%$ full-sky spurious fraction, reduced to $22\%$ in SPT-East due to higher exposure near the south ecliptic pole; only $0.4\%$ of 2RXS sources in the footprint show $>3\sigma$ variability, and $\sim 10\%$ are expected to be galaxy clusters.[^raw]
- **redMaPPer cross-match:** Matching at $P_\lambda, P_S > 0.98$ yields 41 common systems with a median center offset of $0.33'$ between MCMF and redMaPPer, and median offsets to 2RXS of $1.0'$ (MCMF) and $1.1'$ (redMaPPer), alongside strong agreement in photometric redshifts and between $\lambda_{\mathrm{MCMF}}$ and $\lambda_{\mathrm{RM}}$.[^raw]

## Key Equations & Formalism
- **Optical $k\sigma$ limiting magnitude** (defined from sky noise in $1000$ randomly positioned $2''$-diameter apertures excluding object flux):
  $$m_{\mathrm{lim,k\sigma}} = Z - 2.5\log_{10}{kS_{\mathrm{sky}}}$$
  where $Z$ is the coadd zeropoint and $S_{\mathrm{sky}}$ is the median absolute deviation of the measured sky background.[^raw]
- **Matched-filter richness and superposition significance** (summarized qualitatively from the provided text, as the detailed matched-filter equations lie in the truncated middle sections): For each 2RXS source, the X-ray count rate (within a minimum $5'$ aperture) is converted into a redshift-dependent X-ray luminosity and mass constraint that sets the physical search radius; galaxies are weighted by radial, magnitude, and red-sequence color filters relative to the local/global background to obtain $\lambda_{\mathrm{MCMF}}(z)$, and counterpart significance is calibrated against random lines of sight without 2RXS detections at similar X-ray exposure time.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\mathrm{MCMF}}$ | MCMF position- and color-weighted optical cluster richness | dimensionless |
| $\lambda_{\mathrm{RM}}$ | redMaPPer optical cluster richness | dimensionless |
| $L_{\mathrm{X}}$ | X-ray luminosity inferred from 2RXS count rate | X-ray luminosity |
| $z$ | Cluster redshift (photometric or spectroscopic) | dimensionless |
| $\delta z / (1+z)$ | Photometric redshift accuracy | dimensionless |
| $\delta \ln(\lambda_{\mathrm{MCMF}} \mid L_{\mathrm{X}})$ | Intrinsic log-normal scatter of $\lambda_{\mathrm{MCMF}}$ at fixed $L_{\mathrm{X}}$ | dimensionless |
| $P_{\mathrm{cut}}$ | Optical counterpart confirmation probability threshold | dimensionless |
| $P_\lambda, P_S$ | MCMF richness and significance probability cuts | dimensionless |
| $m_{\mathrm{lim,k\sigma}}$ | $k\sigma$ aperture limiting magnitude | mag |
| $Z$ | Coadd photometric zeropoint | mag |
| $S_{\mathrm{sky}}$ | Median absolute deviation of sky background in $2''$ apertures | flux counts |
| $\sigma_{\mathrm{gr-ri}}, \sigma_{\mathrm{ri-iz}}, \sigma_{\mathrm{gr-rJ}}$ | Orthogonal RMS scatter around stellar loci | mmag |
| $\Omega_M, H_0$ | Flat $\Lambda$CDM matter density and Hubble constant ($\Omega_M=0.3$, $H_0=70$) | dimensionless, $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) / **2RXS** (`entities/2rxs`, candidate) — primary all-sky X-ray source catalog ($\sim 135{,}000$ detections) providing source positions and count rates.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / **DES-SV** (`entities/des-sv`, candidate) — $griz$ optical imaging over $208.7\,\mathrm{deg}^2$ (225 tiles of $62'\times 62'$) acquired with [DECam](../entities/decam.md) between November 2012 and February 2013.[^raw]
- [MCMF](../entities/mcmf.md) — multi-component matched filter cluster confirmation and photometric redshift pipeline developed in this work.[^raw]
- **CosmoDM** (`entities/cosmodm`, candidate) — data reduction and coaddition pipeline (prototyped for [Euclid](../entities/euclid.md)).[^raw]
- **SCAMP** (`entities/scamp`, candidate) & [2MASS](../entities/2mass.md) — astrometric calibration ($200\,\text{mas}$ external scatter) and $J$-band stellar-locus photometric calibration.[^raw]
- [SExtractor](../entities/sextractor.md) — dual-image-mode PSF-corrected model-fitting photometry on $i+z$ detection coadds.[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — 29 spectroscopically confirmed SZE clusters used for photo-$z$ validation and high-mass scaling checks via mock X-ray count rates.[^raw]
- [redMaPPer](../entities/redmapper.md) & [MCXC](../entities/mcxc.md) — external optical and X-ray cluster catalogs cross-matched in the DES-SV footprint.[^raw]

## Entities Mentioned
- [eROSITA](../entities/erosita.md) — target upcoming all-sky X-ray survey ($\sim 10^5$ expected cluster candidates).
- [ROSAT](../entities/rosat.md) / [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — X-ray mission and all-sky survey supplying 2RXS.
- **2RXS** (`entities/2rxs`, candidate) — second RASS source catalog.
- [Dark Energy Survey (DES)](../entities/des.md) / **DES-SV** (`entities/des-sv`, candidate) — optical survey and Science Verification dataset.
- [DECam](../entities/decam.md) — camera used for DES-SV observations.
- [MCMF](../entities/mcmf.md) — optical cluster confirmation tool presented here.
- [redMaPPer](../entities/redmapper.md) — red-sequence optical cluster finder used for cross-comparison.
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — millimeter-wave SZE cluster survey.
- [MCXC](../entities/mcxc.md) — Meta-Catalog of X-ray Detected Clusters.
- [REFLEX](../entities/reflex.md) & **SHARC** (`entities/sharc`, candidate) — earlier RASS/ROSAT cluster surveys referenced for comparison.
- [Euclid](../entities/euclid.md), [SDSS](../entities/sdss.md), [Pan-STARRS1](../entities/pan-starrs.md), **Blanco Cosmology Survey (BCS)** (`entities/bcs`, candidate) — comparison/context optical surveys.
- [2MASS](../entities/2mass.md), **CosmoDM** (`entities/cosmodm`, candidate), **SCAMP** (`entities/scamp`, candidate), [SExtractor](../entities/sextractor.md) — calibration and catalog-generation tools.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological motivation for large, well-characterized X-ray/optical cluster samples.
- [Cluster Richness](../concepts/cluster-richness.md) — position-, magnitude-, and red-sequence color-weighted optical richness $\lambda_{\mathrm{MCMF}}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — $L_{\mathrm{X}}$--$\lambda_{\mathrm{MCMF}}$ and $\lambda_{\mathrm{MCMF}}$--mass scaling relations with $\delta \ln(\lambda_{\mathrm{MCMF}} \mid L_{\mathrm{X}}) = 0.21$.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — red-sequence cluster redshift estimation reaching $\delta z / (1+z) = 0.010$.
- [Projection Effects](../concepts/projection-effects.md) — random line-of-sight superposition contamination calibrated via non-X-ray sightlines.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — combining X-ray flux/position priors (RASS/eROSITA) with optical follow-up (DES) and SZE masses (SPT).
- [Miscentering](../concepts/miscentering.md) — comparison of MCMF, redMaPPer, and 2RXS cluster centers ($0.33'$ optical offset; $1.0'$--$1.15'$ X-ray offset).
- [Percolation](../concepts/percolation.md) — masking by foreground lower-redshift clusters causing apparent underdensities at higher redshift (e.g., $z > 0.5$ in triple-peak sightlines).

## Limitations & Caveats
- **Spurious X-ray sources and point-source superpositions:** 2RXS has a $\sim 22\%$ spurious fraction in SPT-East (and $\sim 30\%$ full-sky), and chance alignments between spurious X-ray detections or X-ray point sources and optical red-sequence clumps cannot be fully excluded (one matched system appears to be an X-ray point source associated with outskirts of a larger redMaPPer cluster).[^raw]
- **No X-ray extent or hardness pre-selection:** Due to the $\sim 4'$ RASS PSF and low photon counts, source extent, hardness ratio, and variability were not used to pre-filter 2RXS, meaning $\sim 90\%$ of input sources are non-clusters.[^raw]
- **Shallower DES-SV depth and conservative star-galaxy separation:** DES-SV is $\sim 0.3\,\mathrm{mag}$ shallower than final DES depth; morphological star-galaxy separation (`spread_model < 0.0025`) is only applied down to $i \sim 22\,\mathrm{mag}$, with per-tile completeness cuts at $i = 22.2$--$22.7$.[^raw]
- **Simplified X-ray properties:** A full cosmological analysis of the MCMF sample would require re-extraction of X-ray properties and improved mass-observable calibration beyond the 2RXS count-rate estimates used here.[^raw]

## Key Figures
- `RASSfootrprimag.jpeg` — DES-SV footprint overlaid on the RASS exposure time map (top panel of Fig. 1).[^raw]
- `SVz012.jpeg` — Galaxy density map of DES-SV galaxies with colors consistent with the red sequence at $z = 0.12$ (bottom panel of Fig. 1).[^raw]
- `DESSVquality.pdf` — SPT-East $10\sigma$ limiting magnitude distributions in $griz$ and stellar-locus / repeatability scatter distributions (Fig. 2).[^raw]
- `SPT-E0431-4937_ccol.pdf`, `SPT04314937centbright.jpg` — Richness-vs-redshift profile and $5'\times 5'$ $grz$ pseudo-color image for a confirmed RASS cluster at $z = 0.22$ (Fig. 3a).[^raw]
- `SPT-E0546-6231_ccol.pdf`, `SPT054662318733brightcen.jpg` — Richness-vs-redshift profile and $5'\times 5'$ $grz$ pseudo-color image for a confirmed RASS cluster at $z = 0.40$ (Fig. 3b).[^raw]
- `SPT-E0449-4838_ccol.pdf`, `SPT04494838centbright.jpg` — Richness-vs-redshift profile and $5'\times 5'$ $grz$ pseudo-color image for a confirmed RASS cluster at $z = 0.77$ (Fig. 3c).[^raw]
- `SPT-E0428-5335_ccol.pdf` — Richness-vs-redshift profile for a RASS sightline showing three significant redshift peaks at $z = 0.05$, $0.24$, and $0.87$, illustrating high-$z$ masking by foreground clusters (Fig. 4).[^raw]
- `HighZrassSPT.jpg`, `ScalingRelDep.pdf`, `Xraystars2.pdf`, `Xraystars3.pdf`, `globclustGALclust2.jpg` — Additional figures present in the raw directory whose sections were omitted in the provided text excerpt.[^raw]

[^raw]: Klein, M. (2018). "A multicomponent matched filter cluster confirmation tool for eROSITA: initial application to the RASS and DES-SV data sets." 2018MNRAS.474.3324K.
