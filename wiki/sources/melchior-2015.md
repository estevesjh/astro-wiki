---
type: Source
title: "Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data"
description: "Pathfinder weak-lensing and redMaPPer cluster-environment study of four massive galaxy clusters validating DECam Science Verification imaging, astrometry, photometry, and PSF modeling over 90 arcmin fields."
tags: ["weak-lensing", "cluster-cosmology", "des-sv"]
aliases: ["2015MNRAS.449.2219M", "1405.4285"]
bibcode: "2015MNRAS.449.2219M"
arxiv: "1405.4285"
doi: "10.1093/mnras/stv398"
year: 2015
first_author: "Melchior, P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.449.2219M"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.449.2219M"
    title: "Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data"
    author: "human:melchior"
    last_modified: "2015-01-01T00:00:00Z"
---

# Melchior (2015): Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data

## Summary
This pathfinder study analyzes Science Verification (SV; November 2012 -- February 2013) imaging from the 570-megapixel [DECam](../entities/decam.md) on the Blanco 4m telescope for four massive galaxy cluster fields—RXC J2248.7-4431 (RXJ, $z=0.348$), 1E 0657-56 (the Bullet cluster, $z=0.296$), SCSO J233227-535827 (SPTW1, $z=0.402$), and Abell 3261—in the [Dark Energy Survey (DES)](../entities/des.md).[^raw] Its dual goals are to validate DECam and its data-processing stages for weak-lensing shape measurements, and to exploit DECam's $>3\text{ deg}^2$ field of view to map cluster masses and red-sequence galaxy environments out to 90 arcmin (10–15 Mpc at the cluster redshifts).[^raw]

The authors test astrometry, photometric calibration, image quality, point spread function (PSF) modeling, and shear measurement accuracy, finding that DECam SV data are suitable for weak-lensing cluster analyses with no show-stoppers.[^raw] A flux-dependent PSF width and ellipticity complicates PSF modeling, which is mitigated by discarding the brightest stars when building `PSFEx` models.[^raw] Using photometric redshifts to select background galaxies, [redMaPPer](../entities/redmapper.md) to identify red-sequence cluster members and richness $\lambda$, and NFW profile fits to the tangential shear, the study recovers weak-lensing masses consistent with prior work, provides the first redshift, richness, and weak-lensing mass estimates for Abell 3261, and reveals degree-scale ($\sim 20\text{ Mpc}$) filamentary structures around RXJ and the Bullet cluster.[^raw]

## Key Claims & Measurements
- **Cluster sample:** Four massive clusters targeted at nominal DES depth (10 exposures of 90 s in $g,r,i,z$ and 50 s in $Y$): RXJ ($z=0.348$), Bullet ($z=0.296$), SPTW1 ($z=0.402$), and survey-mode (`ObsTac`) Abell 3261 (no prior spectroscopic redshift); ACT-CL J0102-4915 (El Gordo, $z=0.87$) was also observed but omitted due to shallow imaging.[^raw]
- **Astrometric precision:** Simultaneous multi-band fitting with `SCAMP` achieves 5 mas shifts between bands and 20 mas scatter within a band across the focal plane, improving single-epoch solutions by factors of $\sim 3$.[^raw]
- **Photometric calibration:** Local standard-star zeropoint refitting achieves $\sim 1\%$ RMS accuracy; Stellar Locus Regression (SLR) with `big-macs` on `HEALPix` `NSIDE=256` ($\sim 14\text{ arcmin}$) pixels anchored to [2MASS](../entities/2mass.md) $J$-band yields zeropoint shifts $\lesssim 0.05\text{ mag}$ ($\sim 0.02\text{ mag}$ precision), except in the low-Galactic-latitude Bullet field where the median $g$-band shift is $\sim 0.2\text{ mag}$ due to dust extinction.[^raw]
- **Image quality & source density:** Seeing in $r,i,z,Y$ ranges from $0\farcs76$ to $1\farcs15$ FWHM across the four fields ($1\farcs06$–$1\farcs4$ in $g$), with shear ellipticities of $0.016$–$0.056$; after background and quality cuts, the lensed galaxy number density is $n_{\rm gal} \approx 10\text{ arcmin}^{-2}$ (and $\approx 6\text{ arcmin}^{-2}$ in a lower-density field/selection noted in the map discussion).[^raw]
- **Weak-lensing masses & Abell 3261:** NFW profile fits yield weak-lensing masses for RXJ, Bullet, and SPTW1 in agreement with previous studies, and establish the first literature estimates of redshift, richness, and weak-lensing mass for Abell 3261.[^raw]
- **Mass maps & BCG alignment:** Reconstructed 2D mass maps show their most significant peaks at or near the cluster [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) (shifting by up to 2 arcmin under bootstrap resampling); in the Bullet cluster, the large smoothing scale merges the main cluster and subcluster peaks.[^raw]
- **Degree-scale filaments:** In the RXJ field ($z_\lambda^{\rm c}=0.344$), `redMaPPer` detects a companion cluster with $\lambda = 41 \pm 2$ at 40 arcmin south-west (12 Mpc in the plane of the sky) connected by a string of groups; in the Bullet field, a companion cluster with $\lambda = 78 \pm 3$ lies 28 arcmin north-west with correlated structure spanning over 20 Mpc (an underestimate given the $10\text{--}15^\circ$ inclination of the inner region).[^raw]
- **Redshift-slice confirmation:** `redMaPPer` groups with $\lambda \ge 5$ exhibit redshift scatter $\sigma_{z_\lambda} \le 0.015$ and $3\Delta z_\lambda \lesssim 0.03$; slicing RXJ in $\pm 0.03$ bins around $z_\lambda^{\rm c}=0.344$ confirms the filamentary structure does not bleed into adjacent redshift slices.[^raw]

## Key Equations & Formalism
*(Note: The detailed weak-lensing shear, NFW profile, and mass-richness equations from the middle sections are not included in the provided text excerpt; only the explicitly stated cosmological parameters and redshift-slice selection criteria appear below.)*

- **Adopted background cosmology:**
  $$\Omega_m = 0.3, \qquad H_0 = 100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}} \quad (h = 0.7)$$
  assuming a flat $\Lambda$CDM universe.[^raw]
- **Redshift-slice association for `redMaPPer` groups ($\lambda \ge 5$):**
  $$|z_\lambda - z_\lambda^{\rm c}| \le 3\Delta z_\lambda \lesssim 0.03$$
  where $z_\lambda$ is the `redMaPPer` group redshift, $\Delta z_\lambda$ is its uncertainty, and $z_\lambda^{\rm c}$ is the main cluster redshift (tested with fixed $\pm 0.03$ slices around $z_\lambda^{\rm c} = 0.344$ for RXJ).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | `redMaPPer` cluster optical richness estimator | dimensionless |
| $z$ | Spectroscopic cluster redshift | dimensionless |
| $z_\lambda$ | `redMaPPer` photometric redshift of a cluster or group | dimensionless |
| $z_\lambda^{\rm c}$ | `redMaPPer` photometric redshift of the main cluster | dimensionless |
| $\Delta z_\lambda$ | Uncertainty on the `redMaPPer` redshift estimate | dimensionless |
| $\sigma_{z_\lambda}$ | Scatter of `redMaPPer` redshifts relative to spectroscopic redshifts | dimensionless |
| $n_{\rm gal}$ | Galaxy number density (e.g., lensed background sample) | $\mathrm{arcmin}^{-2}$ |
| $\Omega_m$ | Present-day matter density parameter (adopted $0.3$) | dimensionless |
| $H_0$ | Hubble constant ($100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $h$ | Dimensionless Hubble parameter (adopted $0.7$) | dimensionless |

## Data, Mocks & Tools Used
- [DECam](../entities/decam.md) / **Blanco 4m Telescope** (`entities/blanco-4m`, candidate) — 570-megapixel prime-focus imager at CTIO used for $grizY$ SV observations.[^raw]
- [DESDM](../entities/desdm.md) — DES Data Management pipeline for single-epoch detrending (overscan, crosstalk, bias, dome flats, fringe, pupil-ghost, photometric zeropoints).[^raw]
- [SCAMP](../entities/scamp.md) & **UCAC4** (`entities/ucac4`, candidate) — Simultaneous multi-band/multi-exposure astrometric calibration anchored to UCAC4.[^raw]
- [SWarp](../entities/swarp.md) — $4\sigma$-clipped mean coaddition of single-epoch images into $g,r,i,z,Y$ and $riz$ detection coadds.[^raw]
- [SExtractor](../entities/sextractor.md) — Dual-image source detection on the $riz$ coadd ($1.5\sigma$ threshold in $\ge 6$ pixels) and `MAG_AUTO` / `CLASS_STAR` measurements.[^raw]
- **big-macs** (`entities/big-macs`, candidate), [HEALPix](../entities/healpix.md), & [2MASS](../entities/2mass.md) — Stellar Locus Regression photometric calibration in `NSIDE=256` pixels anchored to 2MASS $J$-band.[^raw]
- [PSFEx](../entities/psfex.md) — PSF modeling across the focal plane (with brightest stars excluded).[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder used for richness $\lambda$, $z_\lambda$, and cluster-member/group mapping, calibrated on 356 spectroscopic BCGs from [SDSS](../entities/sdss.md) DR10, [SPT](../entities/spt-sz.md), and [OzDES](../entities/ozdes.md).[^raw]
- **ObsTac** (`entities/obstac`, candidate) — Automated DES survey-mode observer tactician program used for the Abell 3261 observations.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent 5,000 $\text{deg}^2$ $grizY$ survey and SV program.[^raw]
- [DECam](../entities/decam.md) — Wide-field imager validated in this pathfinder study.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Photometric standard fields and DR10 spectroscopic BCGs for `redMaPPer` calibration.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Earlier weak-lensing survey compared in area to DES.[^raw]
- [2MASS](../entities/2mass.md) — Near-infrared $J$-band catalog used for absolute SLR calibration.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster-finding algorithm.[^raw]
- [SExtractor](../entities/sextractor.md) — Source extraction and photometry software.[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelization (`NSIDE=256`) for spatial SLR fits.[^raw]
- [SPT](../entities/spt-sz.md) — Source of spectroscopic cluster BCGs for `redMaPPer` calibration.[^raw]
- [ACT](../entities/act.md) — Source of omitted target ACT-CL J0102-4915 (El Gordo).[^raw]

## Concepts Covered
- [Weak Lensing](../concepts/weak-lensing-deltasigma.md) — Tangential shear profiles and 2D mass reconstructions of the four clusters.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Parametric density profile fitted to shear profiles to estimate cluster masses.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — `redMaPPer` $\lambda$ estimator used to characterize main clusters and surrounding groups ($\lambda \ge 5$).[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Comparison of weak-lensing masses against optical richness.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Foreground/background galaxy separation and `redMaPPer` $z_\lambda$ slicing.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Flux-dependent PSF width and ellipticity, tracking oscillations, and `PSFEx` residuals.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Cluster centroids and comparison with 2D weak-lensing mass peaks.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Suppression of chance group projections via $\pm 0.03$ redshift slicing.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) & [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Future DES science applications motivated by this pathfinder.[^raw]

## Limitations & Caveats
- **Shallow imaging for high-$z$ or precision single-cluster lensing:** Nominal DES depth ($10\times 90\text{ s}$) was too shallow for a weak-lensing analysis of El Gordo ($z=0.87$), and deeper imaging is advised for high-redshift or high-precision individual cluster studies.[^raw]
- **Flux-dependent PSF width:** Bright stars exhibit broader PSFs, requiring brightest-star exclusion in `PSFEx` to prevent systematic PSF model residuals.[^raw]
- **Spurious mass-map peaks & smoothing:** Bootstrap resampling shows occasional $2\sigma$ mass-map peaks outside known clusters are spurious noise configurations, while large smoothing merges the main and subcluster peaks in the Bullet cluster.[^raw]
- **Lack of spectroscopy on filaments:** Without spectroscopic follow-up, membership of all `redMaPPer`-detected filament galaxies at the exact cluster redshift cannot be definitively proven, though $\pm 0.03$ redshift slicing suppresses chance projections.[^raw]

## Key Figures
- `brighter_wider.pdf` — Flux-dependent PSF width (brighter-fatter effect) diagnostic.[^raw]
- `consistency.pdf` — Shear measurement consistency tests across bands, flux, size, and photo-$z$.[^raw]
- `mag_distribution.pdf` — Galaxy number density $n_{\rm gal}$ vs. $i$-band `MAG_AUTO` across detection, cleaning, shape, and lensed background samples.[^raw]
- `maps_abell3261.pdf` — Weak-lensing mass map and `redMaPPer` galaxy distribution for Abell 3261.[^raw]
- `maps_bullet.pdf` — Weak-lensing mass map and `redMaPPer` galaxy distribution for the Bullet cluster.[^raw]
- `maps_rxj.pdf` — Weak-lensing mass map and `redMaPPer` galaxy distribution for RXC J2248.7-4431.[^raw]
- `maps_sptw1.pdf` — Weak-lensing mass map and `redMaPPer` galaxy distribution for SCSO J233227-535827.[^raw]
- `mass-richness.pdf` — Weak-lensing mass versus `redMaPPer` richness $\lambda$ for the cluster sample.[^raw]
- `noise-bias.pdf` — Shape/noise-bias calibration or diagnostic plot.[^raw]
- `number-profile-photoz.pdf` — Radial galaxy number density profile as a function of photometric redshift selection.[^raw]
- `redmapper_slices_rxj.pdf` — `redMaPPer` groups ($\lambda \ge 5$) in non-overlapping redshift slices around $z_\lambda^{\rm c} = 0.344$ in the RXJ field.[^raw]
- `shear_profile_fields.pdf` — Tangential shear profiles and NFW fits for the four cluster fields.[^raw]
- `whisker_rxj_i_44_deg12.pdf` — PSF ellipticity whisker plot across the DECam focal plane for RXJ $i$-band.[^raw]

[^raw]: Melchior, P. (2015). "Mass and galaxy distributions of four massive galaxy clusters from Dark Energy Survey Science Verification data." 2015MNRAS.449.2219M.
