---
type: Source
title: "Photometric Properties of 48 Clusters of Galaxies. I. The Butcher-Oemler Effect"
description: "Presents gri CCD photometry of 48 galaxy clusters at 0.03 < z < 0.38 to measure the Butcher-Oemler blue galaxy fraction and test for anomalously red cluster galaxies."
tags: ["galaxy-clusters", "butcher-oemler-effect", "photometry"]
aliases: ["2000AJ....119.1562M", "astro-ph/0001043"]
bibcode: "2000AJ....119.1562M"
arxiv: "astro-ph/0001043"
doi: "10.1086/301318"
year: 2000
first_author: "Margoniner, V. E."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000AJ....119.1562M"
sources:
  - id: "raw"
    resource: "../../raw/2000AJ....119.1562M"
    title: "Photometric Properties of 48 Clusters of Galaxies. I. The Butcher-Oemler Effect"
    author: "human:margoniner"
    last_modified: "2000-01-01T00:00:00Z"
---

# Margoniner (2000): Photometric Properties of 48 Clusters of Galaxies. I. The Butcher-Oemler Effect

## Summary
This paper presents Thuan & Gunn $g$, $r$, and $i$ CCD photometry for 48 galaxy clusters—44 Abell clusters and 4 cluster candidates identified in POSS-II plates—observed with the CTIO 0.9m telescope across four runs between March 1997 and November 1998.[^raw] Using 21 clusters with published spectroscopic redshifts to calibrate an empirical relation between redshift and mean $gri$ magnitudes, the authors derive photometric redshifts for the remaining 27 clusters with an estimated accuracy of $\sim 0.03$, spanning $0.03 < z < 0.38$.[^raw]

Color-magnitude diagrams ($g-r$ vs. $r$ and $r-i$ vs. $r$) are constructed for the full sample to investigate the evolution of cluster galaxy populations via the Butcher-Oemler effect and to test for a reported population of anomalously red galaxies.[^raw] While the full sample exhibits a strong increase in the blue galaxy fraction $f_B$ with redshift—more consistent with the steeper Rakos & Schombert (1995) trend than with Butcher & Oemler (1984)—clusters in the well-sampled $0.08 \lesssim z \lesssim 0.2$ interval span a wide range of $f_B$ values consistent with no redshift evolution, highlighting the impact of selection effects across cluster samples.[^raw]

## Key Claims & Measurements
- **Sample & Redshift Coverage:** 44 Abell clusters plus 4 POSS-II cluster candidates (48 total; 21 with spectroscopic redshifts, 27 with photometric redshifts accurate to $\sim 0.03$) covering $0.03 < z < 0.38$ (from $z = 0.0325$ for A189 to $z = 0.3750$ for A370).[^raw]
- **Photometric Precision:** Color equation rms residuals per observing run are at most $0.025\ \mathrm{mag}$ in $g$, $0.017\ \mathrm{mag}$ in $r$, and $0.009\ \mathrm{mag}$ in $i$; external magnitude residuals from repeat observations of Abell 2700 across three nights are $0.042\ \mathrm{mag}$ ($g$), $0.017\ \mathrm{mag}$ ($r$), and $0.048\ \mathrm{mag}$ ($i$).[^raw]
- **Blue Galaxy Fraction ($f_B$):** Measured within $R \le 0.70\ \mathrm{Mpc}$ over $M^* - 1 \le M_r \le M^* + 3$ (with $M^* = -20.91$ for $h = 0.75$), $f_B$ spans from $-0.120 \pm 0.002$ (A2026) to $0.606 \pm 0.141$ (A1993).[^raw]
- **Butcher-Oemler Trend vs. Scatter:** Across the full redshift baseline, $f_B(z)$ rises steeply in closer agreement with Rakos & Schombert (1995) than Butcher & Oemler (1984); however, between $z \sim 0.08$ and $0.2$ (and $z \sim 0.2\text{--}0.3$ when adding Smail et al. 1998 X-ray clusters), $f_B$ exhibits large scatter consistent with no evolution.[^raw]
- **Anomalously Red Galaxies:** Following the Garilli et al. (1996) selection ($\ge 0.3\ \mathrm{mag}$ redder than the early-type locus in both $g-r$ and $r-i$), all detected red outliers lie near the image limiting magnitude ($20.5 < r < 22$) and have colors consistent with stars or field galaxies at $z \sim 0.7$.[^raw]

## Key Equations & Formalism
- **Photometric Calibration Color Equation (Eq. 1):**
  $$g_{\mathrm{cal}} = g_{\mathrm{inst}} + A + B \sec(z) + C(g - r)_{\mathrm{inst}}$$
  where $g_{\mathrm{cal}}$ and $g_{\mathrm{inst}}$ are calibrated and instrumental $g$-band magnitudes, $A$ is the nightly magnitude zero point, $B$ is the run-averaged extinction coefficient, $\sec(z)$ is the airmass, and $C$ is the color-term coefficient (with analogous equations for $r$ and $i$ using $g-r$ and $g-i$).[^raw]
- **Luminosity Window for Color-Magnitude & Blue Fraction Analysis:**
  $$M^* - 1 \le M_r \le M^* + 3, \qquad M^* = -20.91\ (h = 0.75)$$
  defining the absolute magnitude interval used to compute $f_B$ within $R \le 0.70\ \mathrm{Mpc}$ (with color-magnitude fits typically using $M^* - 1$ to $M^* + 2$, extended to $M^* + 3$ or $M^* + 4$ for low-redshift clusters to avoid $r < 16.0$ saturation).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i$ | Thuan & Gunn (1976) optical passbands ($5118, 6798, 8100\ \mathrm{\AA}$) | mag |
| $A_g, A_r, A_i$ | Nightly photometric zero-point coefficients | mag |
| $B$ | Atmospheric extinction coefficient | mag airmass$^{-1}$ |
| $C$ | Color-term coefficient in calibration equation | dimensionless |
| $z$ | Cluster redshift (spectroscopic or photometric) | dimensionless |
| $f_B$ | Butcher-Oemler fraction of blue galaxies | dimensionless |
| $M^*$ | Characteristic $r$-band absolute magnitude ($M^* = -20.91$) | mag ($h = 0.75$) |
| $M_r$ | Galaxy $r$-band absolute magnitude | mag |
| $R$ | Projected cluster-centric radius ($R \le 0.70\ \mathrm{Mpc}$ for $f_B$) | Mpc ($H_0 = 67\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) |
| $T_{\mathrm{exp}}$ | CCD exposure time | s |

## Data, Mocks & Tools Used
- **CTIO 0.9m Telescope / Tek 2K-3 CCD** (`entities/ctio-09m`, candidate) — $2048 \times 2048$ CCD ($0.396''\ \mathrm{pix}^{-1}$, $\sim 13.5' \times 13.5'$ field) used for $gri$ imaging across four observing runs (1997–1998).[^raw]
- **Abell Cluster Catalog (ACO)** (`entities/abell`, candidate) — source of 44 optically selected clusters in the sample.[^raw]
- **POSS-II** (`entities/poss-ii`, candidate) — photographic plate survey from which 4 cluster candidates (`P861C01`, `P887C04`, `P887C05`, `P887C18`) were selected.[^raw]
- **FOCAS** (`entities/focas`, candidate) — modified Faint Object Classification and Analysis System used for object detection ($2\sigma$ sky threshold, 25-pixel minimum area), total/aperture photometry ($5.15''$ radius), and PSF-based star/galaxy classification.[^raw]
- **ROSTAT** (`entities/rostat`, candidate) — used to compute median colors, magnitudes, and bi-weight dispersions in $0.5\ \mathrm{mag}$ bins.[^raw]
- **GaussFit** (`entities/gaussfit`, candidate) — used for Orthogonal Regression M-Estimates (`orm`) linear fits to the color-magnitude relation.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — cited for high-redshift morphological and color-magnitude studies of Butcher-Oemler and early-type cluster galaxies.
- **CTIO 0.9m Telescope** (`entities/ctio-09m`, candidate) — primary observational facility.
- **Abell Cluster Catalog (ACO)** (`entities/abell`, candidate) — primary cluster sample source.
- **POSS-II** (`entities/poss-ii`, candidate) — source of four cluster candidates.
- **FOCAS** (`entities/focas`, candidate) — catalog extraction and star/galaxy classification software.

## Concepts Covered
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — discussed via gas stripping/truncation of star formation transforming spirals into S0s in dense cluster cores.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — empirically calibrated from mean $gri$ magnitudes of 21 spectroscopic clusters to estimate redshifts for 27 clusters ($\sigma_z \sim 0.03$).
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — highlighted as a potential driver of the Butcher-Oemler trend when comparing visually selected optical clusters to X-ray-selected samples.
- [Projection Effects](../concepts/projection-effects.md) — noted as a source of false, bluer structures in visually selected cluster catalogs.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — referenced via early-type dominance in local cluster cores and radial segregation of blue galaxies.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — shutter timing corrections for short exposures ($T_{\mathrm{exp}} < 20\ \mathrm{s}$) and empirical PSF modeling ($\sim 35$ stars per frame) for object classification.
- **Butcher-Oemler Effect** (`concepts/butcher-oemler-effect`, candidate) — primary subject of the paper's $f_B(z)$ measurements.
- **Color-Magnitude Relation** (`concepts/color-magnitude-relation`, candidate) — measured in $g-r$ and $r-i$ vs. $r$ to define the early-type red sequence and blue/red galaxy populations.

## Limitations & Caveats
- **Inhomogeneous Selection & Projection Contamination:** The sample combines 44 visually selected Abell clusters and 4 POSS-II candidates; false structures from line-of-sight projections and selection biases across redshift can mimic or distort evolutionary trends in $f_B$.[^raw]
- **Photometric Redshift Uncertainty:** 27 of the 48 clusters rely on empirical $gri$ photometric redshifts ($\sigma_z \sim 0.03$), which enter the physical aperture ($0.70\ \mathrm{Mpc}$) and absolute magnitude cuts ($M^* - 1$ to $M^* + 3$).[^raw]
- **Saturation & Limiting Magnitude Bounds:** Objects brighter than $r = 16.0$ risk CCD saturation (requiring faintward extension of the color-magnitude fit to $M^*+3$ or $M^*+4$ for low-$z$ clusters), while the average completeness limit $r \sim 22.0$ restricts faint-end sampling and leaves anomalously red candidates near the detection limit where star/galaxy separation and field contamination dominate.[^raw]
- **Title Typo in Source LaTeX:** The manuscript LaTeX `\title` reads "47 Clusters", whereas the abstract, text, and Table 3 present 48 clusters (44 Abell + 4 POSS-II candidates).[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Margoniner, V. E. (2000). "Photometric Properties of 48 Clusters of Galaxies. I. The Butcher-Oemler Effect." 2000AJ....119.1562M.
