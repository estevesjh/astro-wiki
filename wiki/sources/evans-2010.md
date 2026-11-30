---
type: Source
title: "The Chandra Source Catalog"
description: "Presents release 1.0 of the Chandra Source Catalog, a uniformly processed virtual X-ray astrophysics facility containing 94,676 distinct point and compact X-ray sources from 135,914 ACIS detections."
tags: ["x-ray-astronomy", "catalogs", "chandra"]
aliases: ["2010ApJS..189...37E", "1005.4665"]
bibcode: "2010ApJS..189...37E"
arxiv: "1005.4665"
doi: "10.1088/0067-0049/189/1/37"
year: 2010
first_author: "Evans, Ian N."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010ApJS..189...37E"
sources:
  - id: "raw"
    resource: "../../raw/2010ApJS..189...37E"
    title: "The Chandra Source Catalog"
    author: "human:evans"
    last_modified: "2010-01-01T00:00:00Z"
---

# Evans (2010): The Chandra Source Catalog

## Summary

The *Chandra* Source Catalog (CSC) is a general-purpose virtual X-ray astrophysics facility designed to provide uniformly reduced source properties and calibrated data products for X-ray sources detected by the *Chandra* X-ray Observatory.[^raw] Release 1.0, published in 2009 March, compiles 135,914 source detections corresponding to 94,676 distinct X-ray sources on the sky from a subset of public ACIS imaging observations acquired during roughly the first eight years of the mission.[^raw] The catalog targets point and compact sources with observed spatial extents $\lesssim 30''$, providing tabulated quantities—such as positions, extents, multi-band fluxes, hardness ratios, and variability statistics—alongside file-based data products including photon event lists, images, light curves, and spectra.[^raw]

Constructing a uniform catalog from *Chandra* pointed observations requires addressing strong off-axis and energy-dependent variations of the point spread function (PSF), non-diagonal spectral response matrices, spacecraft dither across detector gaps and edges, cosmic X-ray background flares, and Poisson counting statistics in the low-count regime.[^raw] To handle multiple overlapping observations at different off-axis angles, the CSC separates individual detection records (*Source Observations Table*) from merged physical sky sources (*Master Sources Table*), using an automated overlap-matching algorithm and a multivariate optimal weighting formalism on a common tangent plane to combine source positions and error ellipses.[^raw]

## Key Claims & Measurements

- **Catalog size (Release 1.0):** 135,914 source detections corresponding to 94,676 distinct X-ray sources on the sky from public ACIS imaging observations over the first ~8 years of *Chandra* operations.[^raw]
- **Spatial extent limit:** Restricted to point and compact sources with observed spatial extents $\lesssim 30''$; fields or individual ACIS CCDs containing highly extended sources are excluded from Release 1.0.[^raw]
- **Detection and false-source thresholds:** Includes sources with flux estimates at least $3\times$ their estimated $1\,\sigma$ uncertainties in at least one energy band (typically $\sim 10$ on-axis broad-band source photons), while limiting spurious detections to $\lesssim 1$ false source per field in a $100\rm\,ks$ observation.[^raw]
- **Sky coverage ($0.5$--$7.0\rm\,keV$ ACIS broad band):** $\sim 320\text{ deg}^2$ total, comprising $\sim 310\text{ deg}^2$ brighter than $1.0\times 10^{-13}\rm\,erg\,cm^{-2}\,s^{-1}$, $\sim 135\text{ deg}^2$ brighter than $1.0\times 10^{-14}\rm\,erg\,cm^{-2}\,s^{-1}$, and $\sim 6\text{ deg}^2$ brighter than $1.0\times 10^{-15}\rm\,erg\,cm^{-2}\,s^{-1}$; projected 15-year coverage is $\sim 500\text{ deg}^2$ ($>1\%$ of the sky).[^raw]
- **Instrument and PSF characteristics:** *Chandra* operates over $0.1$--$10\rm\,keV$ with a $\sim 60$--$250\text{ arcmin}^2$ field of view; the PSF 50% enclosed energy fraction radius grows from $\sim 0.3''$ on-axis to $\sim 13''$ at $15'$ off-axis ($1.5\rm\,keV$).[^raw]
- **ACIS vs. HRC parameters:** ACIS uses ten $1024\times 1024$ CCDs (up to 6 active), $\sim 0.5''$ pixels, $100$--$200\rm\,eV$ energy resolution ($\sim 110\rm\,eV$ at $1.49\rm\,keV$), and $\sim 3.2\rm\,s$ time resolution; HRC provides $\sim 0.13''$ pixels and $\sim 15.6\,\mu\rm s$ time resolution with minimal energy resolution (planned for Release 1.1 in spring 2010).[^raw]

## Key Equations & Formalism

- **Multivariate optimal position and covariance combination:**
  $$X = \sigma^2 \sum_i \frac{X_i}{\sigma_i^2}, \qquad \sigma^2 = \left[ \sum_i \frac{1}{\sigma_i^2} \right]^{-1}$$
  where $X_i$ is the $i$th two-dimensional source position estimate on the common tangent plane and $\sigma_i^2$ is its $2 \times 2$ positional covariance matrix.[^raw]
- **Common tangent plane projection:**
  $$x_i = \frac{\hat{p}_i \cdot \hat{e}_x}{\hat{p}_i \cdot \hat{p}_0}, \qquad y_i = \frac{\hat{p}_i \cdot \hat{e}_y}{\hat{p}_i \cdot \hat{p}_0}$$
  where $\hat{p}_0 = \sum_i \hat{p}_i / |\sum_i \hat{p}_i|$ is the mean unit vector on the celestial sphere and $(\hat{e}_x, \hat{e}_y)$ are local orthonormal basis vectors along right ascension and declination at $\hat{p}_0$.[^raw]
- **Unrotated positional error covariance matrix:**
  $$\sigma_i^2 = \begin{pmatrix} \sigma^{\prime 2}_{1,i}\cos^2 \vartheta_i + \sigma^{\prime 2}_{2,i} \sin^2 \vartheta_i & (\sigma^{\prime 2}_{2,i} - \sigma^{\prime 2}_{1,i}) \cos \vartheta_i \sin \vartheta_i \\ (\sigma^{\prime 2}_{2,i} - \sigma^{\prime 2}_{1,i}) \cos \vartheta_i \sin \vartheta_i & \sigma^{\prime 2}_{1,i}\sin^2 \vartheta_i + \sigma^{\prime 2}_{2,i} \cos^2 \vartheta_i \end{pmatrix}$$
  where $\sigma'_{1,i}$ and $\sigma'_{2,i}$ ($\sigma'_{2,i} \geq \sigma'_{1,i}$) are the $1\,\sigma$ semi-minor and semi-major axis lengths on the tangent plane, and $\vartheta_i$ is the position angle of the major axis relative to the tangent-plane $y$ axis.[^raw]
- **Dominant-overlap criterion for multi-observation matching:**
  $$\frac{A[a \cap b_i]}{A[a]} > 0.67 \quad \text{and} \quad \frac{A[a \cap b_j]}{A[a \cap b_i]} < 0.33 \quad (\forall j \ne i)$$
  where $A[a]$ is the area of the overlap ellipse for detection $a$ and $A[a \cap b_i]$ is its intersection area with detection $b_i$ in another observation, used to retain a single dominant match and ignore minor secondary overlaps.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\theta$ | Off-axis angle from telescope optical axis | arcmin |
| $\phi$ | Azimuthal angle on detector | deg / rad |
| $X, X_i$ | Combined and $i$th 2D source position on tangent plane | tangent-plane coordinates |
| $\sigma^2, \sigma_i^2$ | Combined and $i$th $2 \times 2$ positional covariance matrix | $\text{angle}^2$ |
| $(\alpha_i, \delta_i)$ | Celestial coordinates (right ascension, declination) of detection $i$ | deg / rad |
| $\hat{p}_i, \hat{p}_0$ | Unit vector of detection $i$ and mean tangent-point unit vector | dimensionless |
| $(x_i, y_i)$ | Tangent-plane coordinates of detection $i$ | radians (projected) |
| $\sigma'_{1,i}, \sigma'_{2,i}$ | Tangent-plane $1\,\sigma$ semi-minor and semi-major error ellipse axes | radians (projected) |
| $\vartheta_i, \vartheta'_i$ | Position angle of error-ellipse major axis relative to tangent-plane $y$ axis | rad |
| $A[a \cap b]$ | Spatial intersection area of overlap ellipses for detections $a$ and $b$ | $\text{angle}^2$ |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — Public ACIS imaging observations from the first ~8 years of operations (with HRC planned for Release 1.1).[^raw]
- **ACIS** (`entities/acis`, candidate) — Advanced CCD Imaging Spectrometer providing $0.1$--$10\rm\,keV$ photon event lists, images, spectra, and light curves.[^raw]
- **HRC** (`entities/hrc`, candidate) — High Resolution Camera micro-channel plate detector (algorithms discussed for Release 1.1).[^raw]
- [CIAO](../entities/ciao.md) — *Chandra* Interactive Analysis of Observations portable software package supported by CSC data products.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary observatory providing all observations in the catalog.[^raw]
- [CIAO](../entities/ciao.md) — Standard analysis suite for downstream processing of CSC event lists and response products.[^raw]
- **Chandra Source Catalog (CSC)** (`entities/chandra-source-catalog`, candidate) — The released catalog and virtual X-ray astrophysics facility described in this paper.[^raw]
- **ACIS** (`entities/acis`, candidate) — Primary imaging spectrometer used in Release 1.0.[^raw]
- **HRC** (`entities/hrc`, candidate) — High-resolution timing/imaging camera covered for Release 1.1.[^raw]
- **Uhuru** (`entities/uhuru`, candidate) — Early X-ray mission cited for historical context on X-ray source catalogs.[^raw]
- **Einstein Observatory** (`entities/einstein`, candidate) — Cited for the *Einstein* IPC serendipitous source catalog.[^raw]

## Concepts Covered

- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Off-axis/energy-dependent PSF variations, ACIS spectral redistribution matrices, and spacecraft dither across CCD gaps and edges.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — $2 \times 2$ positional error ellipse covariance matrices combined via multivariate optimal weighting on a tangent plane.[^raw]
- **X-ray Source Detection and Photometry** (`concepts/xray-source-detection`, candidate) — Poisson counting statistics, $3\,\sigma$ flux thresholds, and multi-band aperture fluxes.[^raw]
- **Cross-Observation Source Matching** (`concepts/source-matching`, candidate) — Classification of overlapping detections into new, unambiguous, confused, and human-review matches.[^raw]

## Limitations & Caveats

- **Not all-sky or uniform in depth:** Built from pointed *Chandra* observations, resulting in highly non-uniform sensitivity across the $\sim 320\text{ deg}^2$ footprint.[^raw]
- **Exclusion of extended-source fields:** Release 1.0 excludes entire fields or individual ACIS CCDs containing bright extended sources ($\gtrsim 30''$), omitting regions near several prominent *Chandra* targets and introducing sample selection effects.[^raw]
- **Conservative count threshold:** Requires $\sim 10$ on-axis broad-band counts ($3\,\sigma$ flux significance) to keep false detections $\lesssim 1$ per $100\rm\,ks$ field, excluding fainter sources found in some specialized *Chandra* catalogs.[^raw]
- **No grating or HRC data in Release 1.0:** Transmission grating (slitless spectroscopy) observations are excluded, and HRC observations are deferred to Release 1.1.[^raw]
- **No per-source manual tuning:** Pipeline parameters are not manually adjusted per source; manual review is reserved only for ambiguous multi-observation overlap cases ($\mathcal{H}$).[^raw]

## Key Figures

- `f1.eps` — Distribution of CSC Release 1.0 master sources on the sky in Galactic coordinates.[^raw]
- `f2.eps` — Sky coverage of CSC Release 1.0 in the ACIS broad energy band ($0.5$--$7.0\rm\,keV$) as a function of point-source flux limit.[^raw]
- `f15.eps` — Examples of unambiguous, confused, and human-review source detection matches across overlapping observations.[^raw]

[^raw]: Evans, Ian N. (2010). "The Chandra Source Catalog." 2010ApJS..189...37E.
