---
type: Source
title: "The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources"
description: "Presents the NORAS catalog of 378 X-ray-selected galaxy clusters and 117 non-cluster sources from the ROSAT All-Sky Survey, reanalyzed with Growth Curve Analysis."
tags: ["cluster-cosmology", "xray-clusters", "noras"]
aliases: ["2000ApJS..129..435B", "astro-ph/0003219"]
bibcode: "2000ApJS..129..435B"
arxiv: "astro-ph/0003219"
doi: "10.48550/arXiv.astro-ph/0003219"
year: 2000
first_author: "Böhringer, H."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000ApJS..129..435B"
sources:
  - id: "raw"
    resource: "../../raw/2000ApJS..129..435B"
    title: "The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources"
    author: "human:bohringer"
    last_modified: "2000-01-01T00:00:00Z"
---

# Böhringer (2000): The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources

## Summary

The Northern [ROSAT All-Sky Survey (RASS)](../entities/rass.md) (**NORAS** (`entities/noras`, candidate)) Galaxy Cluster Survey constructs an X-ray-selected sample of galaxy clusters in the northern celestial hemisphere ($\delta \ge 0^\circ$, $|b_{II}| \ge 20^\circ$) for cosmological large-scale structure studies.[^raw] Starting from the first processing of the RASS (RASS I, containing 49,441 sources with detection likelihood $L > 10$), the authors assembled a primary sample of 495 X-ray sources with count rates $\ge 0.06\ \mathrm{counts\ s^{-1}}$ in the $0.1\text{--}2.4\ \mathrm{keV}$ band and an extent likelihood $L \ge 7$.[^raw] Optical follow-up observations (including at the Multiple Mirror Telescope) identified 378 (76%) of these sources as galaxy clusters and 117 as non-cluster counterparts.[^raw]

Because the standard RASS I processing sorted photons into non-overlapping $2^\circ$-wide strips and approximated source shapes via a convolution of two 2D Gaussians, it severely underestimated both the count rates and angular extents of extended cluster halos.[^raw] To obtain accurate X-ray fluxes and extent parameters, the authors reanalyzed all 495 sources on the merged photon database of the second RASS processing (RASS II) using a new technique called **Growth Curve Analysis (GCA)** (`concepts/growth-curve-analysis`, candidate), which is designed to be robust, straightforward to model in simulations, and suitable for visual diagnostic inspection.[^raw]

To quantify the completeness of the RASS I extended-source selection as a function of flux limit, the authors performed a supplementary search in RASS II over a northern test region spanning right ascensions $9^{\mathrm{h}}$ to $14^{\mathrm{h}}$.[^raw] This search recovered X-ray emission from 85 additional Abell clusters and 56 probable cluster candidates among newly identified extended sources.[^raw] Comparing the NORAS number counts against the southern [REFLEX](../entities/reflex.md) Cluster Survey indicates that the primary RASS I extended-source sample is about 50% complete at $F_x(0.1\text{--}2.4\ \mathrm{keV}) = 3 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$, rising to about 82% completeness when the supplementary sample in the $9^{\mathrm{h}}\text{--}14^{\mathrm{h}}$ test region is included.[^raw]

## Key Claims & Measurements

- **Primary RASS I sample and cluster fraction:** Out of 495 RASS I sources selected with $\delta \ge 0^\circ$, $|b_{II}| \ge 20^\circ$, count rate $\ge 0.06\ \mathrm{counts\ s^{-1}}$ ($0.1\text{--}2.4\ \mathrm{keV}$), and extent likelihood $\ge 7$, optical follow-up confirms 378 (76%) as galaxy clusters and 117 as non-cluster sources (with redshifts complete for all but 9 clusters at publication).[^raw]
- **RASS I exposure statistics:** Within the NORAS survey area, the RASS I strip-based data have a mean exposure time of $397\ \mathrm{s}$ and a median exposure time of $402\ \mathrm{s}$.[^raw]
- **Spurious detection threshold:** RASS I required a maximum-likelihood detection threshold of $L > 10$, keeping the estimated fraction of spurious sources below 1%.[^raw]
- **Non-cluster contamination in extent-selected RASS II Bright Source Catalog checks:** Using an extent limit of $25\ \mathrm{arcsec}$ and an extent likelihood limit of 7 with a $5\ \mathrm{arcmin}$ optical cross-identification radius, less than 2–3% of non-cluster sources (stars and AGN) fall into the upper-right extended-source quadrant.[^raw]
- **Supplementary search ($9^{\mathrm{h}} \le \alpha \le 14^{\mathrm{h}}$):** Reanalysis of RASS II data in this test region yielded X-ray detections of 85 additional Abell clusters and 56 very probable cluster candidates among newly found extended sources.[^raw]
- **Sample completeness vs. REFLEX:** Relative to the REFLEX Cluster Survey number counts, the primary NORAS RASS I extended-source sample has an estimated completeness of $\sim 50\%$ at $F_x(0.1\text{--}2.4\ \mathrm{keV}) = 3 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$, increasing to $\sim 82\%$ in the $9^{\mathrm{h}}\text{--}14^{\mathrm{h}}$ test region when the supplementary sample is included.[^raw]
- **X-ray vs. optical selection comparison:** Prior optical surveys (e.g., ENACS on ACO clusters at $z \le 0.1$) showed $\sim 10\%$ of rich optical clusters lacked redshift-space clustering peaks, whereas X-ray luminosity correlates more tightly with cluster mass (with a dispersion of roughly a factor of 1.6 in mass at fixed luminosity, citing Reiprich & Böhringer 1999 / in prep.) and suffers less from [Projection Effects](../concepts/projection-effects.md).[^raw]

## Key Equations & Formalism

- **Maximum-likelihood detection and extent statistic** (Section 2):
  $$L = -\ln P$$
  where $P$ is the probability of a spurious source detection (or spurious source extent detection in the case of extent likelihood). Sources in RASS I satisfy $L > 10$, and NORAS extent-selected candidates satisfy $L_{\rm ext} \ge 7$.[^raw]

- **Dimensionless Hubble parameter and cosmological baseline** (Section 1):
  $$h_{50} = \frac{H_0}{50\ \mathrm{km\ s^{-1}\ Mpc^{-1}}}$$
  with baseline cosmological parameters $H_0 = 50\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, $\Omega_0 = 1$, and $\Lambda_0 = 0$ adopted throughout the paper.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta$ | Celestial declination | degrees ($\delta \ge 0^\circ$) |
| $b_{II}$ | Galactic latitude | degrees ($|b_{II}| \ge 20^\circ$) |
| $F_x$ | X-ray flux in the $0.1\text{--}2.4\ \mathrm{keV}$ band | $\mathrm{erg\ s^{-1}\ cm^{-2}}$ |
| $L$ | Source detection or extent likelihood ($-\ln P$) | dimensionless |
| $P$ | Probability of a spurious source or extent detection | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$ ($50\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) |
| $h_{50}$ | Dimensionless Hubble parameter, $H_0 / (50\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$ | dimensionless |
| $\Omega_0$ | Cosmic matter density parameter | dimensionless ($\Omega_0 = 1$) |
| $\Lambda_0$ | Cosmological constant parameter | dimensionless ($\Lambda_0 = 0$) |
| $z$ | Cluster redshift | dimensionless |

## Data, Mocks & Tools Used

- [ROSAT](../entities/rosat.md) — X-ray telescope and Position Sensitive Proportional Counter (PSPC) operating in the $0.1\text{--}2.4\ \mathrm{keV}$ broad band (channels 11–240).[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Both RASS I (49,441 sources in $2^\circ$-wide ecliptic-longitude strips) for initial candidate selection and RASS II (merged $6.4^\circ \times 6.4^\circ$ photon database with improved attitude) for Growth Curve Analysis and completeness testing.[^raw]
- **Multiple Mirror Telescope (MMT)** (`entities/mmt`, candidate) — Optical follow-up spectroscopy for cluster identification and redshifts.[^raw]
- **Abell / ACO Catalog** (`entities/abell-catalog`, candidate) — Optical cluster catalog used to test X-ray completeness in the $9^{\mathrm{h}}\text{--}14^{\mathrm{h}}$ test region.[^raw]

## Entities Mentioned

- [ROSAT](../entities/rosat.md) — Space X-ray observatory and PSPC instrument that conducted the all-sky survey.[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Primary X-ray survey dataset (RASS I and RASS II).[^raw]
- **NORAS** (`entities/noras`, candidate) — Northern ROSAT All-Sky galaxy cluster survey presented in this work.[^raw]
- [REFLEX](../entities/reflex.md) — Complementary southern RASS cluster survey used as a completeness benchmark.[^raw]
- **ROSAT Brightest Cluster Sample (BCS)** (`entities/bcs`, candidate) — Earlier northern RASS cluster sample (Ebeling et al. 1998) compared against NORAS.[^raw]
- **Abell / ACO Catalog** (`entities/abell-catalog`, candidate) — Optical cluster catalog cross-matched for completeness and extent-likelihood diagnostics.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for constructing well-defined X-ray cluster catalogs to trace large-scale structure and test cosmological models.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discussed as a major source of spurious systems ($\sim 10\%$) in optical catalogs compared to centrally concentrated X-ray emission.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Contrasted with X-ray luminosity as a noisier optical mass proxy.[^raw]
- **Growth Curve Analysis (GCA)** (`concepts/growth-curve-analysis`, candidate) — New X-ray source characterization technique introduced to measure fluxes and extents without the biases of RASS I Gaussian-convolution fitting.[^raw]
- **X-Ray Luminosity-Mass Relation** (`concepts/xray-luminosity-mass-relation`, candidate) — Cited as having a factor of $\sim 1.6$ dispersion in mass at fixed X-ray luminosity, tighter than optical richness.[^raw]

## Limitations & Caveats

- **Incompleteness of the RASS I extent-selected sample:** Because RASS I underestimated the flux and extent of extended sources, the primary 378-cluster sample is not a complete flux-limited sample, reaching only $\sim 50\%$ completeness at $F_x(0.1\text{--}2.4\ \mathrm{keV}) = 3 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ relative to REFLEX.[^raw]
- **RASS I strip & Gaussian-model biases:** RASS I discarded overlapping-strip exposures (preventing deeper coverage near the ecliptic poles) and modeled source extent by convolving two 2D Gaussians, which underestimates emission in the outer King-profile wings of cluster X-ray halos.[^raw]
- **AGN / point-source confusion:** In cases where X-ray extent is marginal, cluster emission can be confused with an AGN inside the cluster or a foreground/background point source.[^raw]
- **Incomplete follow-up redshifts:** At the time of publication, spectroscopic redshifts were complete for all but 9 of the 378 identified clusters.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Böhringer, H. (2000). "The Northern ROSAT All-Sky (NORAS) Galaxy Cluster Survey. I. X-Ray Properties of Clusters Detected as Extended X-Ray Sources." 2000ApJS..129..435B.
