---
type: Source
title: "Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue"
description: "Construction, PSF modelling, photometric calibration, star-galaxy separation, and EAzY photometric redshifts for the 8-band (ugrizJHKs) DES Year 3 Deep Fields imaging and 1.6-million-source cosmology catalogue."
tags: ["cosmology", "deep-fields", "photometry", "photometric-redshifts"]
aliases: ["2022MNRAS.509.3547H", "2012.12824"]
bibcode: "2022MNRAS.509.3547H"
arxiv: "2012.12824"
doi: "10.48550/arXiv.2012.12824"
year: 2022
first_author: "Hartley, W. G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.509.3547H"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.509.3547H"
    title: "Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue"
    author: "human:hartley"
    last_modified: "2022-01-01T00:00:00Z"
---

# Hartley (2022): Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue

## Summary

The [Dark Energy Survey (DES)](../entities/des.md) [DES Year 3](../entities/des-y3.md) weak lensing and galaxy clustering cosmology analysis relies on deep, multi-wavelength imaging on a consistent instrumental and photometric footing with the 5,100 sq. deg. Wide Survey (WS) to calibrate source detection transfer functions (`Balrog`), redshift distributions (`SOMPZ`), and shear priors (`BFD` and image simulations).[^raw] This paper constructs a homogeneous set of optical ($ugrizY$) [Dark Energy Camera (DECam)](../entities/decam.md) images across 11 deep fields (the 10 DES supernova fields plus [COSMOS](../entities/cosmos.md)) totalling $\sim 30$ sq. deg. in $ugriz$, combining DES SN cadence exposures with dedicated $uY$ campaigns and community DECam observations.[^raw] Exposures are ranked by PSF FWHM to produce three coadd tiers (`SE_TRUTH`, `COADD_TRUTH`, and `DEEPEST`) optimizing the trade-off between depth and angular resolution.[^raw]

For the [DES Year 3](../entities/des-y3.md) cosmology catalogue, the four fields with full 8-band optical plus near-infrared ($ugrizJHKs$) coverage from [VISTA](../entities/vista.md) (**VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate)) are combined: SN-C3, SN-X3, SN-E2, and [COSMOS](../entities/cosmos.md), spanning $5.88$ sq. deg. after masking.[^raw] Sources are detected on $r+i+z$ `COADD_TRUTH` stacks, deblended and measured with the `fitvd` model-fitting code, tightly calibrated in PSF, astrometry, and zero-point relative to the DES WS, separated into stars and galaxies using colours, and assigned [Photometric Redshifts](../concepts/photometric-redshifts.md) with `EAzY`.[^raw]

## Key Claims & Measurements

- The full DES Deep Fields optical dataset comprises 11 fields (10 SN fields plus [COSMOS](../entities/cosmos.md)) covering $\sim 30$ sq. deg. in $ugriz$ and reaching a maximum $i$-band depth of $26.75$ mag (AB, $10\sigma$, $2\arcsec$).[^raw]
- The `DEEPEST` coadd tier targets FWHMs of $1.2\arcsec$ ($g$), $1.0\arcsec$ ($r$), $1.0\arcsec$ ($i$), and $0.9\arcsec$ ($z$), reaching $\approx 3000\times$ the depth of a typical single DES WS exposure in $z$-band for SN-C3 and SN-X3.[^raw]
- The DES Y3 8-band ($ugrizJHKs$) cosmology catalogue covers $5.88$ sq. deg. after masking across four fields: SN-C3 ($1.70$ sq. deg., $462,739$ sources, 13 chips excluded), SN-X3 ($1.52$ sq. deg., $430,555$ sources, 16 chips excluded), SN-E2 ($1.42$ sq. deg., $386,946$ sources, 17 chips excluded), and [COSMOS](../entities/cosmos.md) ($1.24$ sq. deg., $403,147$ sources, 3 chips excluded).[^raw]
- The catalogue contains $2.8$ million detected objects ($1,683,387$ post-masking) drawn from `COADD_TRUTH` images at consistent depths of $r = 25.7$, $i = 25$, and $z = 24.3$ mag (field $i$-band $10\sigma$, $2\arcsec$ depths: $25.06$, $25.04$, $25.06$, and $25.54$ mag; $i$-band FWHM $0.72\arcsec$--$0.94\arcsec$).[^raw]
- Source extraction achieves $>90\%$ completeness down to $i = 25$ mag in each field and $\ge 90\%$ agreement in galaxy number counts across the magnitude range relevant to DES Y3 cosmology.[^raw]
- PSF modelling accuracy is within $1\%$ across the required range in all optical and near-infrared bands.[^raw]
- Relative and WS-anchored photometric zero-point uncertainties are $0.5\%$ in $g, r, i, z$, $0.8\%$ in $J, H, Ks$, and $5.5\%$ in $u$.[^raw]
- Colour-based star-galaxy separation validated against [Hubble Space Telescope (HST)](../entities/hst.md) COSMOS morphology separates stars and galaxies to $i \sim 22$, with stellar completeness degrading to $90\%$ by $i = 22.5$.[^raw]
- `EAzY` photometric redshifts achieve ${\rm NMAD} = 0.023$ at $i < 23$ and remain accurate to $i = 24$, while the point-redshift outlier fraction rises to $26.1\%$ in the deepest faint sample due to reduced photometric information rather than catastrophic template failures.[^raw]

## Key Equations & Formalism

- Single-exposure effective exposure time (proportional to $(S/N)^2$ for a faint point source of fixed magnitude):
  $$T_{\rm eff,i} \propto T_i \frac{\eta_i^2}{s_i \times FWHM_i^2}$$
  where $T_i$ is exposure duration, $\eta_i$ is atmospheric transmission relative to a clear night, $s_i$ is sky noise variance, and $FWHM_i$ is PSF size, normalized to unity for a typical 90 s DES WS exposure in clear, dark conditions.[^raw]
- Cumulative effective exposure time for the $N$ best-seeing exposures (ordered by increasing $FWHM_i$):
  $$T_{\rm eff}(N) = \sum_{i=1}^{N} T_{{\rm eff},i}$$
  defining the optimal noise level achievable for a given resolution cut.[^raw]
- Effective coadd PSF FWHM for the $N$-exposure stack:
  $$FWHM(N) = \frac{\sum_{i=1}^{N} T_{{\rm eff},i} FWHM_i}{T_{\rm eff}(N)}$$
  which parameterizes the depth-versus-resolution trade-off for `SE_TRUTH`, `COADD_TRUTH`, and `DEEPEST` coadds.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_i$ | Single-exposure integration time | s |
| $T_{\rm eff,i}$ | Effective exposure time of exposure $i$ | normalized to 90 s clear dark DES WS exposure |
| $T_{\rm eff}(N)$ | Cumulative effective exposure time of $N$ ordered exposures | dimensionless (WS-normalized) |
| $\eta_i$ | Atmospheric transmission relative to a clear night | dimensionless |
| $s_i$ | Sky noise variance level | counts$^2$ (normalized) |
| $FWHM_i$ | Single-exposure PSF full width at half-maximum | arcsec |
| $FWHM(N)$ | $T_{\rm eff}$-weighted coadd PSF FWHM | arcsec |
| $S/N$ | Signal-to-noise ratio | dimensionless |
| ${\rm NMAD}$ | Normalized median absolute deviation of photo-$z$ errors | dimensionless |
| $u, g, r, i, z, Y, J, H, Ks$ | Optical (DECam) and near-infrared (VISTA) passbands | AB mag |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — source of SN and WS optical imaging and primary cosmology consumer (`3x2pt`, [Balrog](../entities/balrog.md), `SOMPZ`, image simulations).[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — optical $ugrizY$ imager on the Blanco 4m telescope.[^raw]
- [VISTA](../entities/vista.md) (**VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate)) — near-infrared $JHKs$ imaging in SN-C3, SN-X3, SN-E2, and [COSMOS](../entities/cosmos.md).[^raw]
- [SExtractor](../entities/sextractor.md), [PSFEx](../entities/psfex.md), [SCAMP](../entities/scamp.md), [SWarp](../entities/swarp.md) — source detection, PSF modelling, astrometric solution, and image coaddition.[^raw]
- **fitvd** (`entities/fitvd`, candidate) — deblended multi-band model-fitting photometry code across $ugrizJHKs$.[^raw]
- **EAzY** (`entities/eazy`, candidate) — template-fitting photometric redshift estimation.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — parent survey and Wide Survey calibration anchor.[^raw]
- [DES Year 3](../entities/des-y3.md) — primary cosmology release supported by this catalogue.[^raw]
- [DES Year 1](../entities/des-y1.md) — earlier DES release context.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — optical camera for DES and community deep-field exposures.[^raw]
- [COSMOS](../entities/cosmos.md) — equatorial deep field included in the 4-field cosmology catalogue.[^raw]
- [Balrog](../entities/balrog.md) — injection pipeline using Deep Fields sources as truth tables.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — COSMOS morphological truth for star-galaxy separation and image simulations.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — comparable wedding-cake optical survey context.[^raw]
- [SExtractor](../entities/sextractor.md) — catalogue extraction software.[^raw]
- [VISTA](../entities/vista.md) — near-infrared survey telescope providing $JHKs$ data via **VIDEO** (`entities/video`, candidate) and **UltraVISTA** (`entities/ultravista`, candidate).[^raw]
- **SOMPZ** (`entities/sompz`, candidate) — self-organising map photometric redshift calibration framework.[^raw]
- **PAUS** (`entities/paus`, candidate) — narrow-band photo-$z$ validation reference in COSMOS.[^raw]

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — 8-band `EAzY` photo-$z$ estimation, PIT calibration diagnostics, and `SOMPZ` redshift calibration.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — sub-percent PSF modelling across DECam and VISTA bands for consistent multi-band colours.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak lensing shear calibration via `BFD` priors and HST-seeded image simulations.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — part of the DES Y3 `3x2pt` cosmology analysis supported by the Deep Fields.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — one of the principal DES dark energy probes.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — primary cosmological goal of DES.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — galaxy cluster abundance as a principal DES probe.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — extragalactic science application enabled by multi-field deep $ugrizJHKs$ data.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — extragalactic galaxy clustering application in deep fields.[^raw]
- **Star-Galaxy Separation** (`concepts/star-galaxy-separation`, candidate) — colour-based classification validated against HST morphology.[^raw]
- **Sample Variance** (`concepts/sample-variance`, candidate) — motivation for combining multiple widely separated degree-scale fields.[^raw]

## Limitations & Caveats

- 49 DECam chips across SN-C3 (13), SN-X3 (16), SN-E2 (17), and [COSMOS](../entities/cosmos.md) (3) are excluded due to scattered light or large-scale image defects, reducing the unmasked 8-band area to $5.88$ sq. deg. and the catalogue from $2.8$ million to $1,683,387$ objects.[^raw]
- The $u$-band zero-point uncertainty ($5.5\%$) is significantly larger than in $griz$ ($0.5\%$) and $JHKs$ ($0.8\%$).[^raw]
- Colour-based star-galaxy separation loses completeness at faint magnitudes, dropping to $90\%$ stellar completeness by $i = 22.5$.[^raw]
- At faint magnitudes, photo-$z$ predictive power declines ($26.1\%$ point-redshift outlier fraction in the deepest sample), and increasing PIT KL-divergence with concave PIT histograms indicates slightly under-dispersed PDFs and minor opposing biases between faint and spectroscopic samples that are not corrected within `EAzY` without band-to-band flux covariance or magnitude-dependent template error adjustments.[^raw]
- Only 4 of the 11 Deep Fields have full 8-band $ugrizJHKs$ coverage for Y3 cosmology; doubling the area using remaining SN fields and VEILS is deferred to DES DR2.[^raw]

## Key Figures

- `desy3deepfields.pdf` — Schematic layout of the DES Y3 Deep Fields (10 SN pointings and COSMOS) and overlapping VISTA coverage.[^raw]
- `X3_C55_colour_figure_reduce.png` — $grz$ colour cutout of half a DECam chip in SN-X3 comparing `SE_TRUTH`, `COADD_TRUTH`, and `DEEPEST` coadds.[^raw]
- `deep_i_27Nov2020.pdf` — $i$-band effective exposure time versus PSF FWHM trade-off across the 10 DES SN fields for `SE_TRUTH`, `COADD_TRUTH`, and `DEEPEST`.[^raw]
- `dpsf_DEEP_DECam_final.pdf` — PSF modelling residual diagnostics for DECam optical bands.[^raw]
- `dpsf_DEEP_VIRCAM_final.pdf` — PSF modelling residual diagnostics for VISTA/VIRCAM near-infrared bands.[^raw]
- `completeness_iband.pdf` — $i$-band source detection completeness versus magnitude.[^raw]
- `gold_comp_gband_gals.pdf` — Galaxy number-count and photometry comparison against DES Y3 Gold in $g$-band.[^raw]
- `gold_comp_grband.pdf` — $g$ and $r$ band comparison against DES Y3 Gold.[^raw]
- `calibrate_noadjust_stars_gr_ri_17_20_02.pdf` — Stellar locus ($g-r$ vs. $r-i$) photometric calibration diagnostic.[^raw]
- `calibrate_noadjust_rs_gals_gKs_iz_17_22_02.pdf` — Galaxy colour locus ($g-Ks$ vs. $i-z$) calibration diagnostic.[^raw]
- `VISTA-fixedto-DES-offsets-gpy.png` — Astrometric offsets between VISTA and DES Deep Fields.[^raw]
- `COSMOS_C28-griz-healsparse-UV-intersect.png` — COSMOS DECam $griz$ and UltraVISTA coverage intersection mask.[^raw]
- `COSMOS_DECam_bg.pdf` — COSMOS DECam background diagnostic.[^raw]
- `Nearest_Neighbors_classes_allcol_psf.png` — Colour-based star-galaxy separation diagnostic using nearest neighbours.[^raw]
- `eazy_diagnostics_comb_spec.pdf` — `EAzY` photometric redshift performance against the combined spectroscopic sample.[^raw]

[^raw]: Hartley, W. G. (2022). "Dark Energy Survey Year 3 Results: Deep Field optical + near-infrared images and catalogue." 2022MNRAS.509.3547H.
