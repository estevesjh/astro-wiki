---
type: Source
title: "The Dark Energy Survey Data Release 2"
description: "Presents the second public data release of the Dark Energy Survey (DES DR2), comprising 6 years of wide-area grizY optical/near-infrared imaging over ~5000 deg^2 and a coadded source catalog of ~691 million objects."
tags: ["survey", "wide-field-imaging", "data-release"]
aliases: ["2021ApJS..255...20A", "2101.05765"]
bibcode: "2021ApJS..255...20A"
arxiv: "2101.05765"
doi: "10.3847/1538-4365/ac00b3"
year: 2021
first_author: "Abbott, T. M. C."
journal: "ApJS"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJS..255...20A"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJS..255...20A"
    title: "The Dark Energy Survey Data Release 2"
    author: "human:abbott"
    last_modified: "2021-01-01T00:00:00Z"
---

# Abbott (2021): The Dark Energy Survey Data Release 2

## Summary
The Dark Energy Survey Data Release 2 (DES DR2) is the second public data release of the [Dark Energy Survey (DES)](../entities/des.md), assembled from all six years (Y1–Y6, 2013 August 15 to 2019 January 9) of wide-area science operations and all five years of supernova survey observations with the [Dark Energy Camera (DECam)](../entities/decam.md) on the 4 m Blanco telescope at Cerro Tololo Inter-American Observatory (CTIO).[^raw] Covering $\sim 5000\ \mathrm{deg}^2$ of the southern high-Galactic-latitude sky in five broad photometric bands ($grizY$) alongside a $\sim 27\ \mathrm{deg}^2$ time-domain supernova survey in $griz$, DES DR2 delivers reduced single-epoch CCD images, coadded image tiles, a coadd-derived source catalog, and associated data products totaling roughly 18 TB of coadd images and 3 TB of tables.[^raw]

All [DES Year 1](../entities/des-y1.md)–DR1 data were reprocessed as input to DES DR2 using updated calibration products, astrometric alignment against [Gaia](../entities/gaia.md) DR2 in the Gaia-CRF2 reference frame, and rederived photometric zero points via the Forward Global Calibration Method (FGCM).[^raw] Relative to DR1, DR2 also introduces improved masking of detector defects (including the Year 5 CCD 46 "light bulb" defect and Year 6 CCD 41 Amp B charge-transfer inefficiency), refined artificial-satellite trail masking, subsampled and wider PSFEx models ($11.''2$ extent), a lowered single-epoch [SourceExtractor](../entities/sextractor.md) detection threshold ($\sim 3\sigma$), and stricter tile-coaddition coverage requirements ($>50\%$ of each tile covered in all five $grizY$ bands to a depth of $\ge 3$ exposures per band).[^raw]

DES DR2 includes 76,217 quality-selected wide-area single-epoch exposures combined into 10,169 coadded image tiles of $0.534\ \mathrm{deg}^2$ each, yielding $\sim 691$ million distinct astronomical objects.[^raw] After basic quality selection, benchmark galaxy and stellar samples contain 543 million and 145 million objects, respectively, making DES DR2 the largest photometric data set at its achieved depth and photometric precision at the time of release.[^raw]

## Key Claims & Measurements
- **Total and coadded exposures:** DES DR2 comprises 96,263 DECam exposures (83,706 wide-area and 12,557 supernova/other programs) across 681 distinct nights for the coadd inputs; 76,217 wide-area exposures pass baseline quality thresholds ($g$: 16,248; $r$: 16,117; $i$: 15,792; $z$: 15,731; $Y$: 12,329).[^raw]
- **Sky coverage:** Individual-band coadd coverage (excluding bright-star and artifact masks) is $g = 5055$, $r = 4988$, $i = 5023$, $z = 5031$, and $Y = 5080\ \mathrm{deg}^2$, with a five-band $grizY$ union footprint of $4913\ \mathrm{deg}^2$ across 10,169 tiles ($0.534\ \mathrm{deg}^2$ per tile, down from 10,338 tiles in DR1).[^raw]
- **Object counts and star–galaxy classification:** The coadd catalog contains $\sim 691$ million distinct objects, including 543 million benchmark galaxies (`EXTENDED_COADD >= 2`, $19.0 \le \mathrm{mag\_auto\_}i \le 22.5$, efficiency $>99\%$) and 145 million benchmark stars ($0 \le \mathrm{EXTENDED\_COADD} \le 1$, $19.0 \le \mathrm{mag\_auto\_}i \le 22.5$, efficiency $>94\%$, contamination $<3\%$), with a spurious object rate $\lesssim 1\%$.[^raw]
- **Image quality (PSF FWHM & airmass):** Median airmass is 1.2 ($>99\%$ at airmass $<1.4$), and median single-epoch delivered PSF FWHM is $g = 1.''11$, $r = 0.''95$, $i = 0.''88$, $z = 0.''83$, and $Y = 0.''90$.[^raw]
- **Astrometric precision:** Median single-epoch astrometric repeatability is $g = 34$, $r = 28$, $i = 29$, $z = 34$, and $Y = 53\ \mathrm{mas}$, and median coadd internal astrometric relative precision is $\sim 27\ \mathrm{mas}$ tied to Gaia-CRF2.[^raw]
- **Photometric precision and accuracy:** Single-epoch photometric repeatability is $g = 2.4$, $r = 2.1$, $i = 2.2$, $z = 1.8$, and $Y = 2.7\ \mathrm{mmag}$; coadd photometric uniformity against Gaia DR2 $G$ band has standard deviation $<3\ \mathrm{mmag}$ ($2.15\ \mathrm{mmag}$); absolute photometric statistical uncertainty is $2.2\ \mathrm{mmag}$ ($griz$) and $3.3\ \mathrm{mmag}$ ($Y$), with systematic uncertainty of $\sim 11\ \mathrm{mmag}$ ($11\ \mathrm{mmag}$ in $gri$ and $12\ \mathrm{mmag}$ in $zY$).[^raw]
- **Depth and completeness:** Median coadded catalog depth (`MAG_APER_4`, $1.''95$ diameter aperture at $\mathrm{S/N} = 10$) is $g = 24.7$, $r = 24.4$, $i = 23.8$, $z = 23.1$, and $Y = 21.7\ \mathrm{mag}$, while 95% completeness limits are $g = 24.6$, $r = 24.3$, $i = 24.0$, $z = 23.7$, and $Y = 23.4\ \mathrm{mag}$; single-epoch PSF $\mathrm{S/N}=10$ limits are $g = 23.57$, $r = 23.34$, $i = 22.78$, $z = 22.10$, and $Y = 20.69\ \mathrm{mag}$ (45 s $Y$ exposure).[^raw]
- **Saturation limits:** Single-epoch median point-source saturation limits are $g = 15.2$, $r = 15.7$, $i = 15.8$, $z = 15.5$, and $Y = 13.6\ \mathrm{mag}$ (90 s $griz$, 45 s $Y$).[^raw]

## Key Equations & Formalism
- **Single-epoch pixel flux density calibration:** Reduced single-epoch CCD image pixel values $I(\mathrm{pix})$, stored in units of total corrected photoelectrons, convert to flux density $F$ in nanojanskys via the FGCM photometric zero point $\mathrm{ZP}$:
  $$F = 3.63 \times I(\mathrm{pix}) \times 10^{(30 - \mathrm{ZP})/2.5}\ [\mathrm{nJy}]$$
  where $I(\mathrm{pix})$ is the calibrated pixel count in photoelectrons and $\mathrm{ZP}$ is the single-epoch AB magnitude zero point.[^raw]
- **Coadd tile photometric scaling:** Coadded tile images ($10{,}000 \times 10{,}000$ pixels at $0.''263\ \mathrm{pix}^{-1}$, covering $0^\circ.7306 \times 0^\circ.7306$ with $\sim 30''$ overlap) are rescaled to a uniform AB zero point $\mathrm{ZP} = 30$ across all $grizY$ bands, with pixel values expressed in picomaggies so that the flux-to-magnitude conversion is identical across all five bands.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, Y$ | DES broadband optical/near-infrared photometric filters | AB magnitudes |
| $I(\mathrm{pix})$ | Calibrated single-epoch pixel value | total corrected photoelectrons |
| $F$ | Calibrated source flux density | $\mathrm{nJy}$ |
| $\mathrm{ZP}$ | Photometric zero point (fixed to $30$ for coadd tiles) | AB magnitude |
| $\mathrm{S/N}$ | Signal-to-noise ratio | dimensionless |
| $\mathrm{FWHM}$ | Point-spread function full width at half maximum | $\mathrm{arcsec}$ |
| $\theta$ | Angular separation from PSF center (extended PSF modeling) | $\mathrm{arcsec}$ |
| `MAG_APER_4` | Coadd aperture magnitude in a $1.''95$ diameter aperture | AB magnitude |
| `MAG_AUTO` | Kron-like automatic aperture magnitude | AB magnitude |
| `WAVG_MAG_PSF` | Weighted-average single-epoch PSF magnitude | AB magnitude |
| `WAVG_SPREAD_MODEL` | Weighted-average single-epoch star–galaxy morphological classifier | dimensionless |
| `EXTENDED_COADD` | Coadd morphological star–galaxy classification index | integer ($0\text{–}1$ stars, $\ge 2$ galaxies) |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — 6-year wide-area ($grizY$) and 5-year supernova ($griz$) imaging data set[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — 570 megapixel, $3\ \mathrm{deg}^2$ prime-focus imager on the 4 m Blanco telescope at CTIO[^raw]
- [DES Data Management (DESDM)](../entities/desdm.md) — NCSA pipeline for First Cut, Final Cut single-epoch detrending, and multiepoch coaddition[^raw]
- [Gaia](../entities/gaia.md) — Gaia DR2 / Gaia-CRF2 external astrometric reference catalog and $G$-band photometric uniformity benchmark[^raw]
- **Forward Global Calibration Method (FGCM)** (`entities/fgcm`, candidate) — relative and absolute single-epoch photometric zero-point calibration[^raw]
- [SourceExtractor](../entities/sextractor.md) — single-epoch and double-image-mode coadd source detection (on $r+i+z$ detection image) and photometry[^raw]
- [PSFEx](../entities/psfex.md) — subsampled single-epoch ($11.''2$) and coadd PSF modeling[^raw]
- [SCAMP](../entities/scamp.md) — internal and Gaia DR2 external astrometric alignment[^raw]
- [SWarp](../entities/swarp.md) — LANCZOS3 sinc-interpolated coadd image and $r+i+z$ detection-image construction[^raw]
- [HEALPix](../entities/healpix.md) — `nside=4096` sky pixelization for coverage and exposure-overlap maps[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — primary survey described in this release[^raw]
- [DES Year 1](../entities/des-y1.md) — earlier data release and value-added products referenced for comparison[^raw]
- [DES Year 3](../entities/des-y3.md) — upcoming cosmological value-added release referenced[^raw]
- [DES Year 6](../entities/des-y6.md) — final 52-night observing season included in DR2[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — survey camera on the CTIO 4 m Blanco telescope[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — overlapping survey footprint motivating the DES wide-area boundary[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 overlap region used for footprint design and calibration[^raw]
- [Gaia](../entities/gaia.md) — Gaia DR2 / Gaia-CRF2 astrometric and photometric reference[^raw]
- [SourceExtractor](../entities/sextractor.md) — catalog extraction software[^raw]
- [HEALPix](../entities/healpix.md) — sky-map pixelization scheme[^raw]

## Concepts Covered
- [Dark Energy](../concepts/dark-energy.md) — primary science driver via weak lensing, galaxy clusters, LSS/BAO, and Type Ia supernovae[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak gravitational lensing probe enabled by DES wide-area imaging[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — galaxy cluster counts probe enabled by DES wide-area imaging[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — large-scale galaxy clustering probe enabled by DES wide-area imaging[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — brighter-fatter correction, extended PSF wings, CCD 46 light-bulb defect, CCD 41 Amp B CTI, and coadd PSF discontinuities[^raw]

## Limitations & Caveats
- **Coadd PSF discontinuities:** The coadd PSF model cannot fully capture discontinuities across single-epoch image boundaries, limiting coadd PSF measurement precision to no better than a few percent; weighted-average single-epoch quantities (`WAVG_MAG_PSF`, `WAVG_SPREAD_MODEL`) are provided as a mitigation, while multiepoch/multiband/multiobject fitting is deferred to cosmology value-added releases.[^raw]
- **Detector and transient artifacts:** Specific hardware defects required dedicated masking in later seasons, including the Year 5 CCD 46 (N15) "light bulb" spurious-charge pixel and sporadic Year 6 CCD 41 (N10) Amp B charge-transfer inefficiency, alongside masking of cosmic rays, bright stars, saturation/bleed trails, and artificial satellites.[^raw]
- **Absolute photometric systematic floor:** The $\sim 11\text{–}12\ \mathrm{mmag}$ absolute photometric systematic uncertainty reflects the half-difference between two absolute color-calibration methods (STIS/NICMOS standard `c26202` vs. DA white dwarf models) rather than spatial nonuniformity in the DES DR2 data.[^raw]
- **Stricter tile acceptance in DR2:** Requiring $>50\%$ tile coverage in all five $grizY$ bands with $\ge 3$ exposures per band reduces the coadd tile count from 10,338 (DR1) to 10,169 (DR2).[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Abbott, T. M. C. (2021). "The Dark Energy Survey Data Release 2." 2021ApJS..255...20A.
