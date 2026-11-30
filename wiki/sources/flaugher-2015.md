---
type: Source
title: "The Dark Energy Camera"
description: "Technical description of the 570 Mpixel, 2.2-degree field-of-view Dark Energy Camera (DECam) installed at the prime focus of the Victor M. Blanco 4-meter telescope at CTIO."
tags: ["instrumentation", "wide-field-imaging", "dark-energy-survey"]
aliases: ["2015AJ....150..150F", "1504.02900"]
bibcode: "2015AJ....150..150F"
arxiv: "1504.02900"
doi: "10.48550/arXiv.1504.02900"
year: 2015
first_author: "Flaugher, B."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015AJ....150..150F"
sources:
  - id: "raw"
    resource: "../../raw/2015AJ....150..150F"
    title: "The Dark Energy Camera"
    author: "human:flaugher"
    last_modified: "2015-01-01T00:00:00Z"
---

# Flaugher (2015): The Dark Energy Camera

## Summary

The Dark Energy Camera ([DECam](../entities/decam.md)) is a 570 Mpixel wide-field optical/near-infrared imager with a $2.2^\circ$ diameter ($3\ \mathrm{deg}^2$) field of view installed at the prime focus of the 4-meter Victor M. Blanco telescope at the Cerro Tololo Inter-American Observatory (CTIO) in Chile.[^raw] Designed and built by the [Dark Energy Survey (DES)](../entities/des.md) Collaboration, DECam serves both the 525-night, $5000\ \mathrm{deg}^2$ DES wide-field and $30\ \mathrm{deg}^2$ supernova surveys and general community observing programs.[^raw] Its primary science program targets dark energy using four complementary cosmological probes: galaxy clusters, weak gravitational lensing, Type Ia supernovae, and baryon acoustic oscillations.[^raw]

The instrument comprises a five-element fused-silica optical corrector (C1–C5) housed in a steel barrel, a filter changer and 60 cm aperture shutter positioned between C3 and C4, and a vacuum Dewar cooled by a closed-loop liquid nitrogen system.[^raw] The focal plane is populated with 62 $2\mathrm{k} \times 4\mathrm{k}$ imaging CCDs and 12 $2\mathrm{k} \times 2\mathrm{k}$ guiding and focus/alignment CCDs, all $250\,\mu\mathrm{m}$ thick, fully depleted, red-sensitive devices with $15\,\mu\mathrm{m} \times 15\,\mu\mathrm{m}$ pixels ($0.263\arcsec\ \mathrm{pixel}^{-1}$).[^raw] A hexapod mount provides focus, lateral positioning, and tip/tilt alignment, while the fifth lens (C5) acts simultaneously as a field flattener and the Dewar vacuum window.[^raw]

Following laboratory integration at Fermilab through May 2011 and installation on the Blanco telescope in 2012, DECam achieved first light on September 12, 2012 (UT), delivering $1.2\arcsec$ seeing across the focal plane within 45 minutes of initial observations.[^raw] By the completion of the second DES observing season (mid-August 2014 to mid-February 2015), camera systems operated reliably during 99.7% of the 930 available observing hours.[^raw]

## Key Claims & Measurements

- **Focal plane & readout:** 570 Mpixels total across 62 $2\mathrm{k} \times 4\mathrm{k}$ science CCDs and 12 $2\mathrm{k} \times 2\mathrm{k}$ guide/focus CCDs ($250\,\mu\mathrm{m}$ thick, $15\,\mu\mathrm{m} \times 15\,\mu\mathrm{m}$ pixels, $0.263\arcsec\ \mathrm{pixel}^{-1}$ plate scale), read out in 20 s with 6–9 electrons readout noise.[^raw]
- **Field of view & focal ratio:** $2.2^\circ$ diameter ($3\ \mathrm{deg}^2$) field of view at f/2.9–f/3.0 ($56\text{--}57\,\mu\mathrm{m}\ \mathrm{arcsec}^{-1}$), slightly slower than the Blanco primary mirror's f/2.7 ($52\,\mu\mathrm{m}\ \mathrm{arcsec}^{-1}$) prime focus.[^raw]
- **Optical image quality goals:** As-designed image quality of $0.27\arcsec$ FWHM ($15\,\mu\mathrm{m}$) and as-built goal of $0.33\arcsec$ FWHM ($18\,\mu\mathrm{m}$, $R_{\mathrm{RMS}} \sim 9\,\mu\mathrm{m}$); in $u$-band, $R_{\mathrm{RMS}} < 6\,\mu\mathrm{m}$ ($0.17\arcsec$ FWHM) over the previous corrector's $0.6^\circ$ diameter field.[^raw]
- **Filter complement:** Five DES filters—$g$ (400–550 nm), $r$ (560–710 nm), $i$ (700–850 nm), $z$ (830–1000 nm), and $Y$ (950–1065 nm)—plus CTIO community $u$-band and $VR$-band (500–760 nm, added March 2014) filters, experiencing $0\text{--}14^\circ$ incidence angles.[^raw]
- **Coatings & ghosting requirements:** Coated lens surfaces (all elements except C1) are specified for reflectance $< 1.5\%$ over 340–1080 nm and $< 1.2\%$ over 480–690 nm, coating non-uniformity $< 0.7\%$, and pupil ghost intensity gradient $< 3\%$ across one 61 mm ($0.3^\circ$) CCD.[^raw]
- **Mechanical & mass budget:** Corrector length $\approx 1.9\ \mathrm{m}$ (C1 vertex $\approx 8.9\ \mathrm{m}$ from the primary mirror); overall camera assembly length $\approx 3.6\ \mathrm{m}$ and mass $\approx 4350\ \mathrm{kg}$ (excluding cage and counterweights), $> 2500\ \mathrm{kg}$ heavier than the prior assembly and requiring $5600\ \mathrm{kg}$ of Cassegrain counterweights.[^raw]
- **Survey reach & figure of merit:** Allocated 525 nights over 5 years (105 nights/year) for a $5000\ \mathrm{deg}^2$ wide survey and $30\ \mathrm{deg}^2$ supernova survey, targeting photometric redshifts to $z \sim 1.2$ for $> 300$ million galaxies, $100{,}000$ galaxy clusters, and $\sim 3000$ Type Ia supernovae, improving the [DETF](../entities/detf.md) figure of merit by a factor of 3–5 over Stage II projects.[^raw]
- **On-sky commissioning & uptime:** Achieved $1.2\arcsec$ seeing at first light on September 12, 2012 (UT), and 99.7% operational uptime across 930 observing hours during the second DES observing season.[^raw]

## Key Equations & Formalism

- **2D Gaussian image size relations** (converting between RMS radius $R_{\mathrm{RMS}}$, 1D Gaussian width $\sigma$, FWHM, and 80% encircled energy radius $R80$):
  $$R_{\mathrm{RMS}} = 2^{1/2}\sigma = \frac{2^{1/2}}{2.35}\,\mathrm{FWHM} = 0.60\,\mathrm{FWHM}$$
  $$R80 = 0.76\,\mathrm{FWHM}, \qquad R_{\mathrm{RMS}} = 0.78\,R80$$
  used to quantify optical image quality across the focal plane.[^raw]

- **Single-surface Fresnel reflection loss** (motivating anti-reflection coatings to suppress pupil and stellar ghosting):
  $$R = \left(\frac{n_s - n_0}{n_s + n_0}\right)^2$$
  where $n_s \approx 1.46$ is the refractive index of fused silica at optical wavelengths and $n_0$ is the refractive index of air, yielding $\sim 7\%$ reflective loss per uncoated lens.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\mathrm{RMS}}$ | Root-mean-square image radius | $\mu\mathrm{m}$ |
| $\mathrm{FWHM}$ | Full width at half maximum of the point-spread function | arcsec or $\mu\mathrm{m}$ |
| $\sigma$ | One-dimensional Gaussian image width | $\mu\mathrm{m}$ or arcsec |
| $R80$ | 80% encircled energy radius | arcsec or $\mu\mathrm{m}$ |
| $R$ | Single-surface Fresnel reflectance | dimensionless |
| $n_s$ | Refractive index of fused-silica lens material | dimensionless ($\approx 1.46$ at optical wavelengths) |
| $n_0$ | Refractive index of air | dimensionless |
| $w, w^{\prime}$ | Dark energy equation-of-state parameters (DETF figure of merit) | dimensionless |
| $g, r, i, z, Y, u, VR$ | DECam broadband optical/NIR filter passbands | nm (wavelength range) |

## Data, Mocks & Tools Used

- [Dark Energy Camera (DECam)](../entities/decam.md) — 570 Mpixel prime-focus imager whose design, construction, installation, and commissioning are reported here.[^raw]
- **SISPI** (`entities/sispi`, candidate) — instrument control and data acquisition software system tested at Fermilab and deployed on CTIO computers in April 2011.[^raw]
- **DECal** (`entities/decal`, candidate) — telescope top-ring calibration system (LED cones, photodiodes, and fiber projector units) installed in September 2012.[^raw]

## Entities Mentioned

- [Dark Energy Camera (DECam)](../entities/decam.md) — primary instrument described.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — collaboration and 525-night survey driving the camera requirements.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster survey whose footprint is completely overlapped by the DES wide-field survey.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 overlap for photometric calibration and factor-of-7 survey volume benchmark.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Stage II/III dark energy figure-of-merit framework.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — contemporary wide-field imager comparison.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — contemporary wide-field imager comparison.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future southern-hemisphere wide-field survey imager comparison.[^raw]

## Concepts Covered

- [Dark Energy](../concepts/dark-energy.md) — primary cosmological science driver via clusters, weak lensing, Type Ia SNe, and BAO.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$ and $w^{\prime}$ constraints quantified via the DETF figure of merit.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — DES wide-field cluster abundance and SPT SZ overlap ($\sim 100{,}000$ clusters).[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak gravitational lensing shape measurements prioritized in $r$-, $i$-, and $z$-band optical optimization.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — one of the four DES cosmological probes.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — $grizY$ imaging targeting $z \sim 1.2$ for $> 300$ million galaxies.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — $250\,\mu\mathrm{m}$ thick fully-depleted CCDs, optical image quality optimization, and pupil ghosting mitigation.[^raw]

## Limitations & Caveats

- **Uncoated C1 lens:** The largest corrector element (C1) was left uncoated due to vendor coating-uniformity limits over its size and curvature depth, as well as shipping risk.[^raw]
- **Blue-end image quality compromise:** Because the corrector was optimized primarily for $r$-, $i$-, and $z$-band weak lensing, $u$-band image quality is noticeably worse than $g$-band, though still an improvement over the prior Blanco corrector.[^raw]
- **Scope of paper:** Detailed on-sky photometric and astrometric performance characterization is deferred to a subsequent publication.[^raw]

## Key Figures

- `CageInsertion.pdf` — installation of the DECam prime-focus cage and barrel assembly into the top of the Blanco telescope in May 2012.[^raw]
- `CameraOnCrane.pdf` — imager lifted by the dome crane and fastened to the Imager Mounting System (IMS) on the Northwest Platform.[^raw]
- `CameraMount.pdf` — imager drawn up and attached to the corrector barrel prior to detaching the mounting rods and frame.[^raw]
- `CCDsAndMore.pdf`, `StuffedImagerBackside.pdf`, `DECamCrate.pdf`, `Electronics-Block-Diagram.pdf`, `VIBCables.pdf`, `acq12chmain.pdf`, `alncard.pdf`, `barrelandshroudtext.pdf`, `bodyandconetext.pdf`, `c1rotary.pdf`, `DECamPlusFilterBandpasses.pdf`, `FilterMeasurements.pdf` — additional extracted technical figures in the raw archive covering CCDs, readout crates/electronics, mechanical barrel/cone assemblies, and filter bandpasses.[^raw]

[^raw]: Flaugher, B. (2015). "The Dark Energy Camera." 2015AJ....150..150F.
