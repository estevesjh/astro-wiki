---
type: Source
title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
description: "Photometric redshift calibration of 107 million galaxies in the DECADE weak lensing catalog across four tomographic bins using SOMPZ, Balrog synthetic source injection, and clustering-redshift cross-validation."
tags: ["weak-lensing", "photometric-redshifts", "cosmic-shear", "author-selection"]
author_selection: true
aliases: ["2025OJAp....846159A", "2502.17675"]
bibcode: "2025OJAp....846159A"
arxiv: "2502.17675"
doi: "10.48550/arXiv.2502.17675"
year: 2025
first_author: "Anbajagane, D."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025OJAp....846159A"
sources:
  - id: "raw"
    resource: "../../raw/2025OJAp....846159A"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane"
    last_modified: "2025-01-01T00:00:00Z"
---

# Anbajagane (2025): The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample

## Summary

This paper presents the photometric redshift characterization and calibration for the Dark Energy Camera All Data Everywhere (DECADE) weak lensing catalog, which comprises 107 million galaxies observed with DECam in the northern Galactic cap over $5,\!412 \deg^2$.[^raw] Constructed from public DECam imaging combining large survey programs and standard community observing proposals, the DECADE dataset exhibits significant spatial inhomogeneity in observing conditions and depth compared to dedicated uniform surveys such as [DES Year 3](../entities/des-y3.md).[^raw]

The galaxy sample is divided into four tomographic bins, each containing a quarter of the total source galaxies, and the ensemble redshift distribution $n(z)$ in each bin is estimated using the Bayesian self-organizing map photo-z (SOMPZ) framework following [DES Year 3](../entities/des-y3.md) with updates from the Y3 high-redshift analysis.[^raw] SOMPZ combines wide-field photometry, deep-field photometry with high-precision redshift estimates, and a probabilistic transfer function measured via a dedicated Balrog synthetic source injection pipeline.[^raw] The resulting $n(z)$ uncertainty budget incorporates sample variance, shot noise, photometric zeropoint uncertainties, and deep-field redshift biases, achieving total mean-redshift uncertainties of $\sigma_{\langle z \rangle} \approx 0.01$.[^raw]

As an independent cross-check, the SOMPZ redshift distributions are compared against clustering redshift (WZ) estimates obtained by spatially cross-correlating the DECADE source galaxies with spectroscopic reference galaxies, marginalizing over unknown systematics with systematic functions.[^raw] The SOMPZ and WZ estimates are statistically consistent within $\Delta \langle z \rangle < 0.1$, and survey-inhomogeneity splits tested in Paper III show no significant bias in the resulting cosmological constraints.[^raw]

## Key Claims & Measurements

- **Catalog footprint and size:** The DECADE weak lensing shear catalog contains $107$ million galaxies covering $5,\!412 \deg^2$ in the northern Galactic cap.[^raw]
- **Photometric depth:** The median limiting magnitudes (at $\mathrm{S/N} = 10$ in a $2\arcsec$ aperture) are $r = 23.6$, $i = 23.2$, and $z = 22.6$, slightly shallower than [DES Year 3](../entities/des-y3.md) with slightly larger sky coverage.[^raw]
- **Tomographic binning:** The catalog is split into four tomographic bins, each containing one quarter of the total source galaxies (typical tomographic bin width $\Delta z \sim 0.3$).[^raw]
- **Mean redshift uncertainty:** Total uncertainties on the mean redshifts of the tomographic bins are $\sigma_{\langle z \rangle} \approx 0.01$ (depending on the bin), dominated by shot noise, sample variance, and photometric zeropoint uncertainties, with lower redshift sample bias than in [DES Year 3](../entities/des-y3.md).[^raw]
- **Comparison with DES Y3:** The fiducial DECADE $n(z)$ distributions are broadly similar to [DES Year 3](../entities/des-y3.md), with bins 3 and 4 tending to be slightly shallower than DES Y3.[^raw]
- **Clustering redshift consistency:** SOMPZ $n(z)$ estimates agree with independent clustering-redshift (WZ) measurements within $\Delta \langle z \rangle < 0.1$ (below the $3\sigma$ threshold in $\chi^2$ comparison), where precision is limited by WZ uncertainties; combining SOMPZ and WZ yields mean redshifts within the $1\sigma$ uncertainties of the fiducial $n(z)$ samples.[^raw]
- **Robustness to spatial inhomogeneity:** Across 30 survey-property footprint splits (varying by a factor of two in depth, seeing, extinction, etc.) and 16 object-measurement splits (size, magnitude, color) analyzed in Paper III, cosmology constraints remain statistically consistent even though mean redshifts shift across some object splits.[^raw]

## Key Equations & Formalism

*(Note: Explicit display equations from the SOMPZ and clustering-redshift methodology sections are in the middle sections of the manuscript not included in the provided text excerpt; only the directly referenced quantities are summarized below.)*

- **Tomographic redshift distribution:**
  $$n(z)$$
  Ensemble redshift probability distribution of source galaxies within each of the four tomographic bins, inferred via the Bayesian SOMPZ framework combining wide-field photometry, deep-field photometry/redshifts, and the Balrog transfer function.[^raw]
- **Mean redshift uncertainty and cross-check offset:**
  $$\sigma_{\langle z \rangle} \approx 0.01, \qquad \Delta \langle z \rangle < 0.1$$
  where $\sigma_{\langle z \rangle}$ is the total uncertainty on the bin mean redshift $\langle z \rangle$ (including sample variance, shot noise, zeropoint calibration, and redshift bias), and $\Delta \langle z \rangle$ is the difference between SOMPZ and clustering-redshift (WZ) mean-redshift estimates.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n(z)$ | Ensemble redshift distribution of source galaxies in a tomographic bin | dimensionless |
| $z$ | Galaxy redshift | dimensionless |
| $\langle z \rangle$ | Mean redshift of a tomographic bin | dimensionless |
| $\sigma_{\langle z \rangle}$ | Total uncertainty on the tomographic mean redshift | dimensionless |
| $\Delta \langle z \rangle$ | Difference in mean redshift between SOMPZ and WZ estimates | dimensionless |
| $\Delta z$ | Typical width of a weak-lensing tomographic bin | dimensionless ($\sim 0.3$) |
| $r, i, z$ | DECam broad-band photometric limiting magnitudes | AB mag ($\mathrm{S/N}=10$, $2\arcsec$ aperture) |
| $\mathrm{S/N}$ | Signal-to-noise ratio of photometric flux measurement | dimensionless |

## Data, Mocks & Tools Used

- **DECADE** (`entities/decade`, candidate) — Weak lensing shear catalog of 107 million galaxies over $5,\!412 \deg^2$ in the northern Galactic cap.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera imaging data combining public survey and community observing programs.[^raw]
- [Balrog](../entities/balrog.md) — Synthetic source injection pipeline built for DECADE to measure the wide-to-deep survey transfer function.[^raw]
- [DELVE Survey](../entities/delve.md) — Survey project acknowledging shared infrastructure and support for DECADE imaging.[^raw]
- [Gaia](../entities/gaia.md) — European Space Agency astrometric/photometric mission data used in data processing.[^raw]
- [Subaru Telescope](../entities/subaru.md) — HSC data archive used as part of the deep/reference datasets.[^raw]
- **NOIRLab Astro Data Lab** (`entities/astro-data-lab`, candidate) — Data access and distribution platform for DECADE catalogs and $n(z)$ products.[^raw]

## Entities Mentioned

- **DECADE** (`entities/decade`, candidate) — Primary weak lensing source-galaxy catalog calibrated in this paper.[^raw]
- [DECam](../entities/decam.md) — Camera on CTIO Blanco telescope providing the wide-field imaging.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Precedent weak lensing survey whose Y1 and Y3 pipelines inform DECADE.[^raw]
- [DES Year 1](../entities/des-y1.md) — Earlier DES analysis using BPZ, COSMOS, and clustering redshifts.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary methodological baseline for SOMPZ, Balrog, and WZ calibration.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming survey for which DECADE serves as a stress test of spatially inhomogeneous depth.[^raw]
- [HSC-SSP Y3](../entities/hsc-y3.md) — Hyper Suprime-Cam Year 3 cosmic shear analysis compared in the introduction.[^raw]
- [KiDS](../entities/kids.md) — Kilo-Degree Survey (KiDS+VIKING-450) compared for SOM-based redshift calibration.[^raw]
- [COSMOS](../entities/cosmos.md) — 30-band photometric redshift field referenced in the context of DES Y1 calibration.[^raw]
- [Balrog](../entities/balrog.md) — Synthetic source injection pipeline for transfer-function estimation.[^raw]

## Concepts Covered

- **Photometric Redshift Calibration** (`concepts/photometric-redshift-calibration`, candidate) — Calibration of ensemble $n(z)$ and its uncertainty budget for broad-band photometric weak-lensing surveys.[^raw]
- **Self-Organizing Map Photo-z (SOMPZ)** (`concepts/sompz`, candidate) — Bayesian two-SOM framework transferring deep-field color-redshift information to wide-field source galaxies.[^raw]
- **Clustering Redshifts (WZ)** (`concepts/clustering-redshifts`, candidate) — Spatial cross-correlation with spectroscopic reference samples used to independently validate $n(z)$.[^raw]
- **Survey Transfer Function** (`concepts/survey-transfer-function`, candidate) — Probabilistic mapping from deep-field photometry to noisy wide-field photometry via synthetic source injection.[^raw]
- **Tomographic Binning** (`concepts/tomographic-binning`, candidate) — Partitioning source galaxies into four radial bins ($\Delta z \sim 0.3$) for 2D projected cosmic shear measurements.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Spatial correlations of galaxy shape alignments used to constrain cosmology.[^raw]
- **Weak Gravitational Lensing** (`concepts/weak-gravitational-lensing`, candidate) — Bending of light from distant source galaxies by large-scale structure.[^raw]

## Limitations & Caveats

- **Coarse broad-band wavelength coverage:** Broad-band optical photometry ($r, i, z$) cannot achieve spectroscopic-level individual galaxy redshifts, requiring ensemble tomographic $n(z)$ calibration.[^raw]
- **Spatial inhomogeneity of community imaging:** Because DECADE combines diverse public DECam observing programs, depth, seeing, and extinction vary significantly across the $5,\!412 \deg^2$ footprint, requiring dedicated area-split robustness tests (Paper III).[^raw]
- **Clustering-redshift precision:** The comparison between SOMPZ and WZ is limited to $\Delta \langle z \rangle < 0.1$ by uncertainties and unknown systematics in the clustering-redshift measurements.[^raw]
- **Dominant $n(z)$ error sources:** Mean-redshift uncertainties ($\sigma_{\langle z \rangle} \approx 0.01$) remain dominated by deep-field sample variance, shot noise, and photometric zeropoint calibration uncertainties.[^raw]

## Key Figures

- `nofz_fid.pdf` — Fiducial tomographic redshift distributions $n(z)$ for the four DECADE bins, broadly similar to DES Y3 with slightly shallower bins 3 and 4.[^raw]
- `ZSample_Bias.pdf` — Redshift sample bias comparison showing lower bias in the updated DECADE dataset relative to DES Y3.[^raw]
- `SOMPZ_WZ_chi2.pdf` — $\chi^2$ consistency test between SOMPZ $n(z)$ and clustering-redshift (WZ) measurements, all below the $3\sigma$ threshold.[^raw]
- `SOMPZ_WZ_Combo.pdf` — Combined SOMPZ and WZ redshift distribution estimates.[^raw]
- `DeepSOM.pdf` — Deep-field self-organizing map (SOM) representation.[^raw]
- `WideSOM.pdf` — Wide-field self-organizing map (SOM) representation.[^raw]
- `BalrogValidation.pdf` — Validation of the DECADE Balrog synthetic source injection catalog.[^raw]
- `Balrog_Completeness.pdf` — Detection completeness of Balrog synthetic injected sources.[^raw]
- `Balrog_Triangle.pdf` — Parameter/color distribution comparison from Balrog source injection.[^raw]
- `ZSample_Mag.pdf` — Magnitude distribution of the deep-field redshift sample.[^raw]
- `reference_sample.pdf` — Reference spectroscopic sample used for clustering-redshift (WZ) cross-correlations.[^raw]
- `TAU_DEVN.pdf` — Author affiliation/project emblem included in the manuscript title block.[^raw]

[^raw]: Anbajagane, D. (2025). "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample." 2025OJAp....846159A.
