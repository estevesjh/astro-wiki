---
type: Source
title: "Infrared-enhanced Photometric Redshifts for the Dark Energy Survey Y6 Gold catalogue"
description: "Value-added DNF photometric redshift catalogue for DES Y6 Gold enhanced with unWISE W1 and W2 forced photometry via DECaLS DR10, reducing photo-z bias, scatter, and outliers relative to optical-only DES."
tags: ["photometric-redshifts", "des-y6", "infrared"]
aliases: ["2026arXiv260707771P", "2607.07771"]
bibcode: "2026arXiv260707771P"
arxiv: "2607.07771"
doi: "10.48550/arXiv.2607.07771"
year: 2026
first_author: "Puebla, M. M."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:23:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260707771P"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv260707771P"
    title: "Infrared-enhanced Photometric Redshifts for the Dark Energy Survey Y6 Gold catalogue"
    author: "human:puebla"
    last_modified: "2026-01-01T00:00:00Z"
---

# Puebla (2026): Infrared-enhanced Photometric Redshifts for the Dark Energy Survey Y6 Gold catalogue

## Summary

Optical-only wide-field imaging surveys such as the [Dark Energy Survey (DES)](../entities/des.md) suffer from spectral energy distribution (SED) degeneracies at intermediate and high redshifts, where features like the $4000\ \text{\AA}$ break shift out of the $grizY$ filter set.[^raw] To mitigate this limitation, this work investigates the addition of near- and mid-infrared photometry from the **VISTA Hemisphere Survey (VHS)** (`entities/vhs`, candidate) DR5 ($J, K_s$) and [WISE](../entities/wise.md) (**AllWISE** (`entities/allwise`, candidate) and **unWISE** (`entities/unwise`, candidate) $W1, W2$ via [DECaLS](../entities/decals.md) DR10 forced photometry) to the [DES Year 6](../entities/des-y6.md) Gold catalogue using the [DNF](../entities/dnf.md) (Directional Neighbourhood Fitting) algorithm.[^raw]

Cross-matching a DES Y6 Gold spectroscopic training sample of $545{,}796$ galaxies ($i < 26$, highest `FLAG_DES` quality) within a $1''$ matching radius yields $236{,}512$ galaxies in the common comparative subsample (`DES+all`) after basic magnitude cuts.[^raw] Evaluating [Photometric Redshifts](../concepts/photometric-redshifts.md) across $grizY$, $grizYJK_s$, $grizYW_1W_2$, and $grizYJK_sW_1W_2$ shows that adding [WISE](../entities/wise.md) $W1$ and $W2$ significantly reduces bias, scatter, and outlier fraction—especially at higher redshifts—whereas adding VHS $J, K_s$ at the explored depths yields only marginal gains at $z < 1.5$ and reduces sky coverage.[^raw] Based on these results, the authors release an updated value-added DES Y6 Gold catalogue on **CosmoHub** (`entities/cosmohub`, candidate) incorporating [DNF](../entities/dnf.md) photo-$z$ estimates computed with **unWISE** (`entities/unwise`, candidate) forced photometry from [DECaLS](../entities/decals.md) DR10.[^raw]

## Key Claims & Measurements

- **DES Y6 Gold & Spectroscopic Sample:** The [DES Year 6](../entities/des-y6.md) Gold dataset covers $\sim 5000\ \mathrm{deg}^2$ in $g, r, i, z, Y$ ($400\text{--}1060\ \mathrm{nm}$), containing $\sim 448$ million galaxies and $\sim 120$ million stars with median PSF FWHMs of $1.13''$ ($g$), $0.99''$ ($r$), $0.90''$ ($i$), $0.87''$ ($z$), and $0.93''$ ($Y_{\rm DES}$).[^raw] The spectroscopic reference sample comprises $545{,}796$ galaxies ($545{,}068$ after basic magnitude cuts) with $i < 26$ and highest `FLAG_DES` quality.[^raw]
- **Cross-Match Statistics ($1''$ Radius):** Positional matching with [TOPCAT](../entities/topcat.md) yields $318{,}157$ BEST matches ($281{,}349$ after magnitude cuts) for DES+VHS DR5, $377{,}225$ for DES+**AllWISE** (`entities/allwise`, candidate), $544{,}359$ ($511{,}504$ after magnitude cuts) for DES+**unWISE** (`entities/unwise`, candidate) via [DECaLS](../entities/decals.md) DR10 forced photometry, and $254{,}243$ ($236{,}512$ after magnitude cuts) for the combined `DES+all` comparative sample.[^raw]
- **DES+WISE Photo-$z$ Gains:** Adding [WISE](../entities/wise.md) $W1$ and $W2$ photometry improves [DNF](../entities/dnf.md) photo-$z$ performance relative to optical-only DES by more than $50\%$ in bias and $15\%$ in scatter, while reducing outliers to $25\%$, with statistically significant improvements particularly at higher redshifts.[^raw]
- **Marginal Impact of VHS at $z < 1.5$:** Adding VHS $J$ and $K_s$ bands (which cover $16{,}730\ \mathrm{deg}^2$ in DR5 with median PSF FWHMs of $1.01''$ and $0.93''$, respectively) provides only marginal improvement beyond DES+WISE at $z < 1.5$ at the explored DES and VHS depths, while restricting footprint overlap.[^raw]
- **Comparison with Template-Based DES+VHS:** Using [DNF](../entities/dnf.md) achieves an outlier fraction below $5\%$ for $z < 0.9$, substantially improving over the $10\text{--}13\%$ reported by Banerji et al. (2015) with template fitting, and yields systematically lower scatter at low redshifts.[^raw]
- **Signal-to-Noise Threshold:** Low signal-to-noise ($\mathrm{S/N} < 10$) infrared data does not contribute any improvement beyond the optical-only DES dataset.[^raw]
- **Public Catalogue Release:** The updated DES Y6 Gold photo-$z$ catalogue using **unWISE** (`entities/unwise`, candidate) + [DECaLS](../entities/decals.md) DR10 $W1, W2$ forced photometry is hosted on **CosmoHub** (`entities/cosmohub`, candidate).[^raw]

## Key Equations & Formalism

*(Note: Explicit display equations for the DNF estimator and photo-$z$ metrics are omitted from the provided text excerpt; the formal selection criteria and band configurations reported in the text are summarized below.)*

- **Optical Quality & Magnitude Selection:**
  $$i < 26 \quad (\text{with highest } \texttt{FLAG\_DES} \text{ spectroscopic quality})$$
  applied to the [DES Year 6](../entities/des-y6.md) Gold spectroscopic sample prior to cross-matching.[^raw]
- **Photometric Band Configurations:**
  $$\text{DES+VHS}: grizYJK_s \quad (7\ \text{bands}), \qquad \text{DES+WISE}: grizYW_1W_2 \quad (7\ \text{bands}), \qquad \text{DES+all}: grizYJK_sW_1W_2 \quad (9\ \text{bands})$$
  cross-matched within an angular radius of $1''$ (with $1.3''$ and $1.5''$ tested for completeness).[^raw]
- **Infrared Signal-to-Noise Threshold:**
  $$\mathrm{S/N} < 10$$
  regime in which infrared measurements provide no measurable improvement over optical-only DES photometry.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, Y_{\rm DES}$ | DES optical broad-band magnitudes ($400\text{--}1060\ \mathrm{nm}$) | AB mag |
| $J, H, K_s$ | VHS near-infrared Petrosian magnitudes | mag |
| $W1, W2, W3, W4$ | WISE mid-infrared bands ($3.4, 4.6, 12, 22\ \mu\mathrm{m}$) | mag |
| $z$ | Spectroscopic or photometric redshift | dimensionless |
| $\sigma_{68}$ | $68\%$ photometric redshift scatter metric | dimensionless |
| $\mathrm{S/N}$ | Signal-to-noise ratio of infrared photometry | dimensionless |
| $\mathrm{FWHM}$ | Point spread function full width at half maximum | arcsec ($''$) |

## Data, Mocks & Tools Used

- [DES Year 6](../entities/des-y6.md) Gold catalogue (`DR2` refined compilation) — primary optical $grizY$ photometry and spectroscopic training sample (`FLAG_DES`, $545{,}796$ galaxies).[^raw]
- **VISTA Hemisphere Survey (VHS)** (`entities/vhs`, candidate) DR5 — near-infrared $J, K_s$ Petrosian magnitudes ($H$ excluded due to match-count loss; $Y$ overlaps DES).[^raw]
- [WISE](../entities/wise.md) (**AllWISE** (`entities/allwise`, candidate) 2013 release and **unWISE** (`entities/unwise`, candidate) via [DECaLS](../entities/decals.md) DR10) — mid-infrared $W1$ ($3.4\ \mu\mathrm{m}$) and $W2$ ($4.6\ \mu\mathrm{m}$) photometry and forced photometry.[^raw]
- [DNF](../entities/dnf.md) — Directional Neighbourhood Fitting training-based photo-$z$ estimator (DES Y6 Gold reference algorithm).[^raw]
- [TOPCAT](../entities/topcat.md) — `CDS Upload X-Match` tool used for $1''$ positional sky cross-matching.[^raw]
- **CosmoHub** (`entities/cosmohub`, candidate) — data platform hosting the released DES Y6 Gold + unWISE photo-$z$ catalogue.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — wide-field optical survey ($5000\ \mathrm{deg}^2$, $grizY$).[^raw]
- [DES Year 6](../entities/des-y6.md) — Gold catalogue and spectroscopic training dataset analyzed here.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera on the Victor M. Blanco 4m telescope at CTIO.[^raw]
- **VISTA Hemisphere Survey (VHS)** (`entities/vhs`, candidate) — ESO near-infrared survey ($16{,}730\ \mathrm{deg}^2$ in DR5).[^raw]
- [WISE](../entities/wise.md) — mid-infrared space telescope ($W1\text{--}W4$).[^raw]
- **AllWISE** (`entities/allwise`, candidate) — 2013 cryogenic + post-cryogenic WISE data release.[^raw]
- **unWISE** (`entities/unwise`, candidate) — deeper WISE coadds used for forced photometry.[^raw]
- **NEOWISE** (`entities/neowise`, candidate) — post-cryogenic WISE mission phase contributing to AllWISE/unWISE.[^raw]
- [DECaLS](../entities/decals.md) — Legacy Surveys DR10 providing optical forced photometry on unWISE over the DES footprint.[^raw]
- [DNF](../entities/dnf.md) — Directional Neighbourhood Fitting photo-$z$ algorithm.[^raw]
- [2MASS](../entities/2mass.md) — shallower near-infrared survey compared to VHS ($30\times$ shallower).[^raw]
- **DENIS** (`entities/denis`, candidate) — earlier near-infrared southern sky survey compared to VHS.[^raw]
- **IRAS** (`entities/iras`, candidate) — earlier infrared space mission compared to WISE.[^raw]
- **AKARI** (`entities/akari`, candidate) — earlier infrared space mission compared to WISE.[^raw]
- [KiDS](../entities/kids.md) — wide-field optical+IR survey cited as prior context.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming wide-field survey (Data Preview 1 compared with Euclid).[^raw]
- [Euclid](../entities/euclid.md) — space observatory whose early $YJH$ combination with Rubin DP1 is compared.[^raw]
- [TOPCAT](../entities/topcat.md) — tabular cross-matching and visualization software.[^raw]
- **CosmoHub** (`entities/cosmohub`, candidate) — catalogue distribution platform.[^raw]

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — central subject: training-based DNF estimation and optical+IR metric improvements (bias, $\sigma_{68}$ scatter, outlier fraction).[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — median PSF FWHM across DECam ($0.87''\text{--}1.13''$), VHS ($0.93''\text{--}1.03''$), and WISE ($6.1''\text{--}12.0''$) motivating the $1''$ cross-match radius.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak gravitational lensing and galaxy clustering motivation for the $i < 26$ cut and photo-$z$ precision.[^raw]

## Limitations & Caveats

- **Missing $u$-Band Coverage:** DES lacks $u$-band photometry, limiting constraints on the Balmer break at low redshifts; adding VHS or WISE IR data does not fully compensate for this low-$z$ gap.[^raw]
- **High-Redshift Training Scarcity ($z > 1.2$):** Training-based [DNF](../entities/dnf.md) performance degrades slightly in the highest redshift bin ($z > 1.2$) due to the scarcity of high-redshift galaxies in the spectroscopic training sample.[^raw]
- **Colour-Coverage Mismatch:** Metrics measured on the spectroscopic cross-matched sample are not strictly extrapolable to the full [DES Year 6](../entities/des-y6.md) Gold photometric catalogue because of differences in colour coverage between the training set and the full sample.[^raw]
- **VHS Depth & Footprint Constraints:** At the explored DES and VHS depths, VHS $J, K_s$ bands add negligible improvement at $z < 1.5$ while further restricting the overlapping sky area, and requiring VHS $H$-band severely reduces match counts.[^raw]
- **Low-S/N Infrared Cut:** Infrared detections with $\mathrm{S/N} < 10$ do not improve photo-$z$ estimates over DES optical-only photometry.[^raw]

## Key Figures

- `decam_filters.pdf` — DECam $g, r, i, z, Y$ filter transmission response curves.[^raw]
- `des.pdf` — sky coverage map of the matched DES spectroscopic dataset.[^raw]
- `unwise.pdf` — sky coverage map of the matched DES+unWISE spectroscopic dataset.[^raw]
- `angular_distance.pdf` — distribution of angular separations between matched DES–VHS and DES–AllWISE sources.[^raw]
- `i_mag_distribution.pdf` — $i$-band magnitude distributions for DES+AllWISE, DES+VHS, DES+VHS+AllWISE, and DES+unWISE.[^raw]
- `F_bias_vhs.pdf` — photometric redshift bias as a function of photo-$z$ for DES+VHS compared against Banerji et al. (2015).[^raw]
- `F_sigma68_no_normalized_vhs.pdf` — photometric redshift scatter ($\sigma_{68}$) as a function of photo-$z$ for DES+VHS compared against Banerji et al. (2015).[^raw]
- `F_bias_pz.pdf` — photometric redshift bias as a function of photo-$z$.[^raw]
- `F_bias_median_mag.pdf` — median photometric redshift bias as a function of magnitude.[^raw]
- `F_outliers_pz.pdf` — outlier fraction as a function of photo-$z$.[^raw]
- `F_outliers_mag.pdf` — outlier fraction as a function of magnitude.[^raw]
- `F_sigma68_pz.pdf` — $\sigma_{68}$ scatter as a function of photo-$z$.[^raw]
- `F_sigma68_mag.pdf` — $\sigma_{68}$ scatter as a function of magnitude.[^raw]
- `F_sigma68_pz_unwisefull.pdf` — $\sigma_{68}$ scatter as a function of photo-$z$ for the full unWISE sample.[^raw]
- `heatmap-data-20260613_173540.png` — data coverage/distribution heatmap extracted in the raw directory.[^raw]

[^raw]: Puebla, M. M. (2026). "Infrared-enhanced Photometric Redshifts for the Dark Energy Survey Y6 Gold catalogue." 2026arXiv260707771P.
