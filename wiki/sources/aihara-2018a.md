---
type: Source
title: "The Hyper Suprime-Cam SSP Survey: Overview and survey design"
description: "Overview of the 300-night Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP) imaging survey, detailing the instrument, three-layer survey design, observing strategy, and hscPipe data processing."
tags: ["cosmology", "imaging-survey", "weak-lensing"]
aliases: ["2018PASJ...70S...4A", "1704.05858"]
bibcode: "2018PASJ...70S...4A"
arxiv: "1704.05858"
doi: "10.1093/pasj/psx066"
year: 2018
first_author: "Aihara, Hiroaki"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S...4A"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S...4A"
    title: "The Hyper Suprime-Cam SSP Survey: Overview and survey design"
    author: "human:aihara"
    last_modified: "2018-01-01T00:00:00Z"
---

# Aihara (2018): The Hyper Suprime-Cam SSP Survey: Overview and survey design

## Summary
The Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP) is a 300-night multi-band imaging survey conducted over roughly six years (beginning in March 2014) with the Hyper Suprime-Cam (HSC) at the prime focus of the 8.2-meter Subaru Telescope on Maunakea, carried out by a collaboration of astronomers from Japan, Taiwan, and Princeton University.[^raw] HSC delivers a $1.5^\circ$ diameter field of view ($1.77\,\mathrm{deg}^2$) with $0.168''$ pixels across 104 science CCDs, giving it the largest \'etendue of existing wide-field optical imaging cameras prior to LSST.[^raw] The survey is structured in three nested layers—Wide ($1400\,\mathrm{deg}^2$ in $grizy$), Deep ($26\,\mathrm{deg}^2$ across four fields), and UltraDeep ($3.5\,\mathrm{deg}^2$ across two HSC pointings)—using both five broad-band ($grizy$) and four narrow-band filters.[^raw]

The scientific program targets fundamental questions in cosmology and galaxy evolution, including the nature of dark matter and dark energy, potential deviations from General Relativity on cosmological scales, galaxy assembly from the local Universe out to redshift 7, and cosmic reionization.[^raw] Weak gravitational lensing shape measurements in the broad-band images map the large-scale dark matter distribution and enable cross-correlations with spectroscopic galaxy surveys (SDSS/BOSS) and Cosmic Microwave Background (CMB) temperature and polarization fluctuations.[^raw] The HSC-SSP is part of the broader Subaru Measurements of Images and Redshifts (SuMIRe) project, which pairs HSC imaging with future wide-field multi-object spectroscopy from the Prime Focus Spectrograph (PFS).[^raw]

Data are reduced with `hscPipe`, a software pipeline closely allied with the LSST data management stack that processes exposures on a pre-defined grid of $1.7 \times 1.7\,\mathrm{deg}^2$ `tracts` subdivided into $9 \times 9$ `patches` ($\sim 12\,\mathrm{arcmin}$ on a side).[^raw] Photometric and astrometric calibrations are anchored against SDSS and Pan-STARRS1 using short 30-second exposures alongside the science visits, while synthetic source injection (`SynPipe`) is used to validate photometric performance and characterize blending in the Wide layer.[^raw]

## Key Claims & Measurements
- **Survey allocation and layers:** 300 Subaru nights over ~6 years (2014–2019), comprising a Wide layer of $1400\,\mathrm{deg}^2$ in $grizy$ to $5\,\sigma$ point-source depth $r \approx 26$, a Deep layer of $26\,\mathrm{deg}^2$ in four fields ($\sim 1\,\mathrm{mag}$ fainter), and an UltraDeep layer of $3.5\,\mathrm{deg}^2$ in two HSC pointings (nearly another magnitude fainter).[^raw]
- **Instrument specifications:** $\sim 3.2\,\mathrm{tons}$ camera weight; $1.5^\circ$ diameter field of view ($1.77\,\mathrm{deg}^2$); vignetting of $0$ at $0.15^\circ$ and $26\%$ at the edge; $15\,\mu\mathrm{m} \simeq 0.168''$ pixel scale; 116 Hamamatsu Photonics KK $2048 \times 4096$ CCDs (104 science, 4 autoguide, 8 focus-monitoring); $\sim 8\times$ larger survey power than Suprime-Cam.[^raw]
- **Detector performance:** CCD quantum efficiency is $40\%$ at $4000\,\text{\AA}$ and $10{,}000\,\text{\AA}$, peaking at $95\%$ (at $-100^\circ\mathrm{C}$); CTE is $0.999999$; gain is $3.0\,e^-/\mathrm{ADU}$; readnoise is $4.5\,e^-$; saturation is $150{,}000\,e^-$; readout time is $20\,\mathrm{s}$ ($\sim 35\,\mathrm{s}$ total overhead between exposures).[^raw]
- **Filter system:** 5 broad-band filters ($grizy$) and 4 narrow-band filters, with 6 filters installed in the exchanger at a time ($\sim 30\,\mathrm{min}$ exchange time).[^raw]
- **Image quality and observing thresholds:** Median seeing in the $i$-band is $0.6''$; visits are retaken if quick-look checks fail seeing ($< 1.2''$) or sky transparency ($> 0.7$) criteria.[^raw]
- **Exposure times and cadence:** Wide-layer total exposure is $10$–$20\,\mathrm{min}$ per band split into 4–6 visits ($4$ exposures in $gr$, $6$ in $izy$) separated by $> 30\,\mathrm{min}$, plus one $30\,\mathrm{s}$ bright-star exposure per field and filter; Deep-layer visits are $180\,\mathrm{s}$ ($gr$) and $270\,\mathrm{s}$ ($izy$); UltraDeep-layer visits are $300\,\mathrm{s}$ in all bands.[^raw]
- **Calibration accuracy:** `hscPipe` targets $1\%$ rms photometric precision (nearing this goal relative to SDSS and Pan-STARRS1) and achieves $20\,\mathrm{mas}$ rms astrometric precision.[^raw]

## Key Equations & Formalism
- **Wide-layer dither position angle parameterization:**
  $$\theta_{\rm dith} = \theta_0 + \left(\frac{2\pi}{N_{\rm dith}}\right) \times j$$
  where $\theta_{\rm dith}$ is the position angle from the west-east direction for the $j$-th visit, $N_{\rm dith}$ is the number of dithered exposures, $j = 0, 1, 2$ for $gr$ ($\theta_0 \simeq 63^\circ$), and $j = 0, 1, \dots, 4$ for $izy$ ($\theta_0 \simeq 27^\circ$), paired with radial offset $\Delta r_{\rm dith} = 0.6^\circ$ in equatorial fields and $0.3^\circ$ in the northern sky field.[^raw]
- **Deep and UltraDeep five-pointing dither pattern:**
  $$(\Delta\mathrm{RA}, \Delta\mathrm{Dec}) \in \{(0,0),\, (150,-150),\, (300,75),\, (-150,150),\, (-300,-75)\}\,\mathrm{arcsec}$$
  around each fiducial pointing to fill the $\sim 12''$ and $\sim 53''$ inter-CCD gaps, combined with a random offset within a $7.5\,\mathrm{arcmin}$ radius for each five-pointing set.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g, r, i, z, y$ | HSC broad-band photometric filters | AB magnitude (filter bands) |
| $\Delta r_{\rm dith}$ | Angular separation between fiducial and dithered pointing centers | degrees ($0.6^\circ$ equatorial, $0.3^\circ$ northern) |
| $\theta_{\rm dith}$ | Dither position angle from the west-east direction | degrees / radians |
| $\theta_0$ | Reference dither position angle in the Wide layer | degrees ($\simeq 63^\circ$ in $gr$, $\simeq 27^\circ$ in $izy$) |
| $N_{\rm dith}$ | Number of dithered exposures in the Wide-layer pattern | dimensionless |
| $\Delta\mathrm{RA}, \Delta\mathrm{Dec}$ | Right ascension and declination dither offsets in Deep/UltraDeep | arcsec |
| $\mathrm{QE}$ | CCD quantum efficiency at $-100^\circ\mathrm{C}$ | percent |
| $\mathrm{CTE}$ | CCD charge transfer efficiency | dimensionless |
| $\mathrm{FWHM}$ | Full width at half maximum of the seeing / PSF | arcsec |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) on the [Subaru Telescope](../entities/subaru.md) — primary wide-field imaging instrument for the 300-night SSP survey.[^raw]
- [hscPipe](../entities/hscpipe.md) — primary image-reduction and catalog pipeline, allied with the [LSST](../entities/rubin-lsst.md) software stack.[^raw]
- **SynPipe** (`entities/synpipe`, candidate) — Python-based synthetic star and galaxy injection pipeline interfacing with `hscPipe` to test photometry and blending.[^raw]
- [PSFex](../entities/psfex.md) — customized PSF modeling tool used within `hscPipe`.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) & [Pan-STARRS1](../entities/pan-starrs.md) — external imaging surveys used for real-time transparency monitoring and photometric/astrometric calibration.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — prime-focus wide-field camera on Subaru.[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2-meter host telescope on Maunakea.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — wide-field imaging/spectroscopic reference survey for calibration and cross-correlation.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic galaxy survey cross-correlated with HSC weak lensing.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — wide-field $grizy$ survey used for photometric comparison.[^raw]
- [DECaLS](../entities/decals.md) — $grz$ imaging survey supporting [DESI](../entities/desi.md).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — 5,000 $\mathrm{deg}^2$ southern-sky weak-lensing imaging survey.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — 154 $\mathrm{deg}^2$ weak-lensing survey to $i'=25.5$.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — 1,500 $\mathrm{deg}^2$ 4-band weak-lensing survey to $r=24.9$.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming wide-field survey sharing software lineage with `hscPipe`.[^raw]

## Concepts Covered
- [Dark Energy](../concepts/dark-energy.md) — testing cosmic acceleration and potential modifications of General Relativity.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak gravitational lensing shape measurements to map dark matter.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — weak lensing measurements of galaxy clusters and cross-correlations with spectroscopic galaxies.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — cross-correlations of HSC weak lensing with CMB temperature and polarization fluctuations.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF modeling (`PSFex`), chip non-linearity, and the brighter-fatter effect in CCDs.[^raw]

## Limitations & Caveats
- Vignetting increases from $0$ at $0.15^\circ$ to $26\%$ at the outer edge of the $1.5^\circ$ diameter field of view.[^raw]
- The filter exchanger holds 6 filters at a time and requires $\sim 30$ minutes to swap filters.[^raw]
- Small Deep and UltraDeep field footprints cannot accommodate the $0.3^\circ$–$0.6^\circ$ Wide-layer dithers and instead use a compact five-pointing dither pattern with $7.5\,\mathrm{arcmin}$ random offsets.[^raw]
- While `hscPipe` astrometry reaches $20\,\mathrm{mas}$ rms and photometry is nearing the $1\%$ rms goal, systematic astrometric residuals and photometric calibration refinements remain ongoing work.[^raw]
- Exposures failing the seeing ($< 1.2''$) or sky transparency ($> 0.7$) thresholds must be re-observed.[^raw]

## Key Figures
- `ccdLayout.pdf` — focal-plane layout of the 116 CCD chips (104 science, 4 autoguide, 8 focus-monitoring) across the $1.5^\circ$ diameter field of view with $\sim 12''$ and $\sim 53''$ gaps.[^raw]
- `hsc_filters_rv.pdf` — total HSC broad-band and narrow-band transmission curves (optics, filters, CCDs, atmosphere at airmass 1.2) compared with the night-sky emission spectrum.[^raw]
- `dist_all_4paper_wolabel_rv.pdf` — pointing and dither strategy across the HSC-Wide layer showing fiducial $0.75^\circ$-radius pointings and visit-count coverage.[^raw]
- `hist_all.pdf` — distribution of the number of visits per sky position in the HSC DR1 Wide layer across filters.[^raw]
- `deep_dither_rv.pdf` — five-pointing dithering pattern for a single set of exposures in the Deep or UltraDeep layer.[^raw]
- `COSMOS_map_rv.pdf` — survey field map for the COSMOS region.[^raw]
- `DEEP2_map.pdf` — survey field map for the DEEP2 region.[^raw]
- `ELAIS_map.pdf` — survey field map for the ELAIS region.[^raw]
- `XMM-LSS_map.pdf` — survey field map for the XMM-LSS region.[^raw]
- `wide_fall_illust_rv.pdf` — illustration of the HSC-Wide fall equatorial footprint.[^raw]
- `wide_north_illust_largefont.pdf` — illustration of the HSC-Wide northern sky footprint.[^raw]
- `wide_spring_illust_rv.pdf` — illustration of the HSC-Wide spring equatorial footprint.[^raw]

[^raw]: Aihara, Hiroaki (2018). "The Hyper Suprime-Cam SSP Survey: Overview and survey design." 2018PASJ...70S...4A.
