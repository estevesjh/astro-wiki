---
type: Source
title: "Cosmos Photometric Redshifts with 30-Bands for 2-deg<SUP>2</SUP>"
description: "Computes and validates 30-band UV-to-mid-IR photometric redshifts for 607,617 galaxies in the 2-deg^2 COSMOS field using Le Phare with emission-line modeling."
tags: ["photometric-redshifts", "cosmos", "galaxy-evolution"]
aliases: ["2009ApJ...690.1236I", "0809.2101"]
bibcode: "2009ApJ...690.1236I"
arxiv: "0809.2101"
doi: "10.48550/arXiv.0809.2101"
year: 2009
first_author: "Ilbert, O."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...690.1236I"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...690.1236I"
    title: "Cosmos Photometric Redshifts with 30-Bands for 2-deg<SUP>2</SUP>"
    author: "human:ilbert"
    last_modified: "2009-01-01T00:00:00Z"
---

# Ilbert (2009): Cosmos Photometric Redshifts with 30-Bands for 2-deg<SUP>2</SUP>

## Summary
This paper presents a 30-band photometric redshift catalog (COSMOS-30) over the 2-deg$^2$ [COSMOS](../entities/cosmos.md) field, spanning UV ([GALEX](../entities/galex.md)), optical/NIR ([Subaru](../entities/subaru.md), CFHT, UKIRT, NOAO), and mid-IR ([Spitzer](../entities/spitzer.md)/IRAC) photometry across an unmasked area of $1.73\text{-deg}^2$.[^raw] Using the $\chi^2$ template-fitting code **Le Phare** (`entities/le-phare`, candidate) calibrated against large VLT-VIMOS ([zCOSMOS](../entities/zcosmos.md)) and Keck-DEIMOS spectroscopic samples, the authors iteratively calibrate photometric zero-point offsets, apply two template-dependent dust extinction laws, and introduce an emission-line prescription linking [O II], H$\beta$, H$\alpha$, and Ly$\alpha$ fluxes to the UV continuum.[^raw]

Incorporating emission lines improves the photometric redshift dispersion by a factor of 2.5, while the 12 Subaru medium bands drive a factor of 3 improvement over broad-band-only surveys at $z < 1.25$ and deep NIR/IRAC data suppress catastrophic failures at $z > 1.25$.[^raw] At $i^+_{\rm AB} < 26.0$, the resulting catalog contains 607,617 objects (excluding 1,887 [XMM-Newton](../entities/xmm-newton.md) X-ray/AGN sources treated separately) and provides magnitude-dependent galaxy redshift distributions $n(z)$ consistent with [CFHTLS](../entities/cfhtls.md) weak-lensing measurements.[^raw]

## Key Claims & Measurements
- **Catalog size:** Across the $1.73\text{-deg}^2$ unmasked region, the catalog contains 126,071 sources at $i^+ < 24$, 293,627 at $i^+ < 25$, and 607,617 at $i^+ < 26$ (excluding 1,887 XMM-COSMOS sources).[^raw]
- **Bright-sample accuracy:** Against 4,148 (4,146 in Table 2) zCOSMOS-bright galaxies ($17.5 < i^+ < 22.5$, median $z_{\rm s} = 0.48$), the normalized dispersion is $\sigma_{\Delta z/(1+z_{\rm s})} = 0.007$ with a catastrophic failure rate $\eta = 0.7\%$.[^raw]
- **Faint and IR-selected accuracy:** At $i^+_{\rm AB} < 24$ and $z < 1.25$, the accuracy is $\sigma_{\Delta z/(1+z_{\rm s})} = 0.012$; for MIPS-faint galaxies ($22.5 < i^+ < 24.0$, $N = 116$), $\sigma_{\Delta z/(1+z_{\rm s})} = 0.011$ ($\eta = 0.0\%$), while for zCOSMOS-faint ($1.5 < z_{\rm s} < 3$, $N = 147$, median $i^+ = 24.0$), $\sigma_{\Delta z/(1+z_{\rm s})} = 0.054$ ($\eta = 20.4\%$) and $\sigma_{\Delta z/(1+z_{\rm s})} = 0.06$ at $z \sim 2, i^+_{\rm AB} \sim 24$.[^raw]
- **Extrapolated 1$\sigma$ uncertainties ($z < 1.25$):** Using the photometric redshift probability functions, the estimated accuracy is $\sigma_{\Delta z} = 0.02$, $0.04$, and $0.07$ at $i^+ \sim 24$, $25$, and $25.5$, respectively, degrading strongly at $i^+ > 25.5$.[^raw]
- **Emission-line and medium-band gains:** Modeling emission lines ([O II], H$\beta$, H$\alpha$, Ly$\alpha$) reduces photo-$z$ dispersion by a factor of 2.5; overall accuracy is 2–6 times better than earlier COSMOS ($\sigma_{\Delta z/(1+z_{\rm s})} = 0.03$ at $i^+ < 22.5$), [CFHTLS](../entities/cfhtls.md)-DEEP (3$\times$), and COMBO-17 (2$\times$ at $i^+ < 23$).[^raw]
- **Median redshift evolution:** The median redshift of magnitude-selected samples increases from $z_{\rm m} = 0.66$ at $22.0 < i^+_{\rm auto} < 22.5$ to $z_{\rm m} = 1.06$ at $24.5 < i^+_{\rm auto} < 25.0$ (mean $z$ from 0.66 to 1.25).[^raw]

## Key Equations & Formalism
- **Photometric redshift residual:**
  $$\Delta z = z_{\rm s} - z_{\rm p}$$
  where $z_{\rm s}$ is the spectroscopic redshift and $z_{\rm p}$ is the photometric redshift, used to define the normalized dispersion $\sigma_{\Delta z/(1+z_{\rm s})}$.[^raw]
- **Galaxy redshift distribution parametrization (following Fu et al. 2008):**
  $$n(z) = A \frac{(z^a + z^{ab})}{(z^b + c)}$$
  where $n(z)$ is the number of galaxies per deg$^2$, $A$ is the normalization factor, and $a$, $b$, and $c$ are free shape parameters fitted per $i^+_{\rm auto}$ apparent magnitude bin.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm p}$ | Photometric redshift estimate | dimensionless |
| $z_{\rm s}$ | Spectroscopic redshift | dimensionless |
| $\Delta z$ | Redshift residual ($z_{\rm s} - z_{\rm p}$) | dimensionless |
| $\sigma_{\Delta z/(1+z_{\rm s})}$ | Normalized photometric redshift dispersion | dimensionless |
| $\eta$ | Catastrophic failure fraction | percent (`%`) |
| $i^+_{\rm AB}$ | Subaru Suprime-Cam $i^+$-band apparent magnitude | mag (AB) |
| $s_f$ | Systematic photometric zero-point offset in filter $f$ | mag |
| $n(z)$ | Galaxy redshift distribution per unit area | $\mathrm{deg}^{-2}$ |
| $a, b, c$ | Shape parameters of the $n(z)$ fitting function | dimensionless |
| $A$ | Normalization parameter of the $n(z)$ fitting function | $\mathrm{deg}^{-2}$ |
| $z_{\rm m}$ | Median redshift of a magnitude-selected sample | dimensionless |
| $\Omega_{\rm m}, \Omega_\Lambda, h$ | Cosmological density and Hubble parameters ($0.3, 0.7, 0.7$) | dimensionless |

## Data, Mocks & Tools Used
- [COSMOS](../entities/cosmos.md) — 2-deg$^2$ multi-wavelength survey field ($1.73\text{-deg}^2$ unmasked) providing the 30-band photometric catalog.[^raw]
- [Subaru](../entities/subaru.md) — Suprime-Cam 20-band optical imaging (6 broad, 12 medium, 2 narrow bands) down to $i^+ \sim 26.2$ (5$\sigma$).[^raw]
- [GALEX](../entities/galex.md) — FUV (1551.3 Å) and NUV (2306.5 Å) imaging deblended using $u^*$-band priors.[^raw]
- [Spitzer](../entities/spitzer.md) — Cycle 2 S-COSMOS IRAC 4-band mid-IR imaging (3.6–8.0 $\mu$m).[^raw]
- [zCOSMOS](../entities/zcosmos.md) — VLT-VIMOS bright ($i^* \le 22.5$) and faint ($1.5 \lesssim z \lesssim 3$) spectroscopic calibration/validation samples.[^raw]
- [SExtractor](../entities/sextractor.md) — Dual-mode photometry on PSF-matched (1.5\arcsec) UV–NIR images and IRAC bands.[^raw]
- **Le Phare** (`entities/le-phare`, candidate) — $\chi^2$ SED template-fitting code used to compute photometric redshifts.[^raw]

## Entities Mentioned
- [COSMOS](../entities/cosmos.md) — Primary 2-deg$^2$ equatorial survey field.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — ACS $I_{\rm F814W} = 27.8$ mag (5$\sigma$) COSMOS imaging.[^raw]
- [Subaru](../entities/subaru.md) — Optical broad-, medium-, and narrow-band photometry via Suprime-Cam.[^raw]
- [GALEX](../entities/galex.md) — UV (FUV, NUV) photometry.[^raw]
- [Spitzer](../entities/spitzer.md) — Mid-IR IRAC photometry (S-COSMOS).[^raw]
- [zCOSMOS](../entities/zcosmos.md) — VLT-VIMOS spectroscopic redshift survey for calibration and testing.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Broad-band survey (including D2 overlapping COSMOS) compared for photo-$z$ accuracy and $n(z)$.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Source of 1,887 X-ray/AGN detections excluded from this galaxy catalog.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Multi-wavelength COSMOS X-ray coverage.[^raw]
- [SExtractor](../entities/sextractor.md) — Photometric extraction tool.[^raw]

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — 30-band template-fitting photo-$z$ calibration, emission-line modeling, and error characterization.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Homogenizing UV–NIR images to a 1.5\arcsec PSF and aperture-correcting GALEX/IRAC fluxes.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing $n(z)$ comparison with CFHTLS-D2 and Fu et al. (2008) $\sigma_8(\Omega_{\rm m}/0.25)^{0.64} = 0.785 \pm 0.043$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Motivated as a systematic requiring accurate photo-$z$ foreground/background separation.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Motivated as a key science application of deep photo-$z$ catalogs.[^raw]

## Limitations & Caveats
- **Faint-end degradation:** Photo-$z$ accuracy degrades strongly at $i^+ > 25.5$, where exploitation of COSMOS-30 redshifts requires caution.[^raw]
- **High-redshift ($z > 1.25$) precision:** While NIR ($J$, $K$) and IRAC data limit catastrophic failures relative to optical-only surveys, accuracy at $z \sim 2$ ($i^+_{\rm AB} \sim 24$) drops to $\sigma_{\Delta z/(1+z_{\rm s})} = 0.06$ with $\eta \approx 20\%$ in faint spectroscopic/MIPS samples (pending $Y$, $H$, and UltraVISTA data).[^raw]
- **AGN exclusion:** The 1,887 XMM-COSMOS X-ray/AGN and variable sources are excluded because they require specialized AGN/galaxy composite templates.[^raw]
- **PSF/aperture approximations:** GALEX and Spitzer/IRAC fluxes rely on point-source aperture corrections and added quadrature error floors (0.1–0.3 mag) rather than full 1.5\arcsec PSF matching.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Ilbert, O. (2009). "Cosmos Photometric Redshifts with 30-Bands for 2-deg<SUP>2</SUP>." 2009ApJ...690.1236I.
