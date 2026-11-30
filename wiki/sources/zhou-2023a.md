---
type: Source
title: "Target Selection and Validation of DESI Luminous Red Galaxies"
description: "Presents the optical-infrared target selection, bright-star veto masks, imaging systematics assessment, and spectroscopic redshift validation of the DESI Luminous Red Galaxy (LRG) sample."
tags: ["cosmology", "target-selection", "lrg", "desi"]
aliases: ["2023AJ....165...58Z", "2208.08515"]
bibcode: "2023AJ....165...58Z"
arxiv: "2208.08515"
doi: "10.48550/arXiv.2208.08515"
year: 2023
first_author: "Zhou, Rongpu"
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023AJ....165...58Z"
sources:
  - id: "raw"
    resource: "../../raw/2023AJ....165...58Z"
    title: "Target Selection and Validation of DESI Luminous Red Galaxies"
    author: "human:zhou"
    last_modified: "2023-01-01T00:00:00Z"
---

# Zhou (2023): Target Selection and Validation of DESI Luminous Red Galaxies

## Summary

The [DESI](../entities/desi.md) 5-year redshift survey is targeting 8 million luminous red galaxies (LRGs) across $0.4 < z < \sim 1.0$ to trace large-scale structure via [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) and [Redshift-Space Distortions](../concepts/redshift-space-distortions.md), as well as to serve as gravitational lenses for background galaxies and the cosmic microwave background.[^raw] Using $g$, $r$, and $z$ optical photometry ($4000$--$10000\,\text{\AA}$) combined with forced photometry in the [WISE](../entities/wise.md) $W1$ band ($3.4\,\mu\mathrm{m}$) from the **DESI Legacy Imaging Surveys DR9** (`entities/legacy-surveys-dr9`, candidate), the selection achieves a target density of $605\ \mathrm{deg}^{-2}$ and a comoving number density of $5 \times 10^{-4}\ h^3\mathrm{Mpc}^{-3}$ over $0.4 < z < 0.8$, substantially exceeding previous LRG surveys such as [SDSS](../entities/sdss.md), [BOSS](../entities/boss.md), and **eBOSS** (`entities/eboss`, candidate) in both density and redshift reach.[^raw]

To maintain uniform target density and redshift distributions across the $19700\ \mathrm{deg}^2$ imaging footprint, separate color-magnitude cuts are implemented for the Southern ($\delta < \sim 32^\circ$, DECam) and Northern ($\delta > \sim 32^\circ$, BASS/MzLS) regions, accounting for non-linear photometric differences between telescope and filter systems.[^raw] The selection exploits the rest-frame $1.6\,\mu\mathrm{m}$ bump to suppress stellar contamination to $0.5\%$ and uses a $z$-band fiber magnitude limit ($z_{\mathrm{fiber}} < 21.60$ in the South) alongside sliding $r - W1$ vs. $W1$ cuts to select luminous galaxies at $z > 0.4$.[^raw] Dedicated circular and custom geometric veto masks built from [WISE](../entities/wise.md), [Gaia](../entities/gaia.md) EDR3, Tycho-2, and [2MASS](../entities/2mass.md) remove $8.5\%$ of the area affected by bright-star halos, diffraction spikes, and imaging artifacts, yielding $98.9\%$ confident redshifts with a $0.2\%$ catastrophic failure rate in Survey Validation and early Main Survey data.[^raw]

## Key Claims & Measurements

- **Sample scale and density:** Over its 5-year survey ($\sim 14800\ \mathrm{deg}^2$ within the $19700\ \mathrm{deg}^2$ imaging footprint), [DESI](../entities/desi.md) will observe 8 million LRGs in $0.4 < z < \sim 1.0$, with a masked target density of $605\ \mathrm{deg}^{-2}$ and a comoving density of $5 \times 10^{-4}\ h^3\mathrm{Mpc}^{-3}$ in $0.4 < z < 0.8$.[^raw]
- **Spectroscopic performance:** After applying the LRG veto mask, $98.9\%$ of observed LRG targets yield confident redshifts ($1.1\%$ rejected by the redshift quality cut), with a catastrophic failure rate of $0.2\%$ among confident redshifts.[^raw]
- **Contamination rates:** Spectroscopically confirmed stellar contamination is $0.5\%$, and spectroscopically confirmed quasars account for $1.6\%$ of LRG targets.[^raw]
- **Veto mask coverage:** The target mask covers $1.0\%$ of the unmasked optical footprint, while the full LRG veto mask (including the target mask, [WISE](../entities/wise.md) $W1 < 10.0$ masks, [Gaia](../entities/gaia.md) EDR3 $G < 18$ masks supplemented with Tycho-2 $V_T < 10$, and custom artifact/large-galaxy masks) removes $8.5\%$ of the area; mask radii are set empirically where the differential LRG density excess/deficit falls below $10\%$.[^raw]
- **Stellar mass catalog accuracy (photometric redshifts):** Using 5-fold cross-validation against **S82-MGC** (`entities/s82-mgc`, candidate) stellar masses, the photometric-redshift-based stellar mass predictions achieve $\sigma_{\mathrm{NMAD}} = 0.127\ \mathrm{dex}$, outlier fraction $f_{\mathrm{outlier}} = 1.93\%$ ($|\Delta \log_{10}(M_\star)| > 0.5\ \mathrm{dex}$), and bias $\langle \Delta \log_{10}(M_\star) \rangle = -0.0044\ \mathrm{dex}$ (with bias $< 0.1\ \mathrm{dex}$ and $\sigma_{\mathrm{NMAD}} < 0.2\ \mathrm{dex}$ across all stellar masses).[^raw]
- **Stellar mass catalog accuracy (spectroscopic redshifts):** Testing with [DESI](../entities/desi.md) spectroscopic redshifts improves the stellar mass accuracy to $\sigma_{\mathrm{NMAD}} = 0.086$, $f_{\mathrm{outlier}} = 0.75\%$, and $\langle \Delta \log_{10}(M_\star) \rangle = -0.0006\ \mathrm{dex}$, demonstrating that redshift errors are a major contributor to stellar mass uncertainty.[^raw]

## Key Equations & Formalism

- **Southern LRG target selection cuts** (AB, Galactic-extinction-corrected magnitudes):
  $$z_\mathrm{fiber} < 21.60$$
  $$z - W1 > 0.8 \times (r - z) - 0.6$$
  $$(g - W1 > 2.9)\ \mathrm{OR}\ (r - W1 > 1.8)$$
  $$((r - W1 > 1.8 \times (W1 - 17.14))\ \mathrm{AND}\ (r - W1 > W1 - 16.33))\ \mathrm{OR}\ (r - W1 > 3.3)$$
  where $z_\mathrm{fiber}$ is the $z$-band fiber magnitude (`FIBERFLUX_Z`), $z - W1$ removes stars via the $1.6\,\mu\mathrm{m}$ bump, the $g - W1$ / $r - W1$ cut removes low-redshift and blue galaxies, and the sliding $r - W1$ vs. $W1$ cut acts as a redshift-dependent luminosity cut.[^raw]

- **Stellar-rejection cut for the Legacy Survey stellar mass catalog**:
  $$r - W1 > 1.75 \times (r - z) - 1.1$$
  applied to objects with positive fluxes in $g, r, z, W1, W2$ (objects failing these criteria are assigned $-99$).[^raw]

- **Stellar mass prediction bias and normalized median absolute deviation ($\sigma_\mathrm{NMAD}$)**:
  $$\Delta \log_{10}(\mathrm{M}_{\star}) = \log_{10}(\mathrm{True\ Stellar\ Mass}) - \log_{10}(\mathrm{Predicted\ Stellar\ Mass})$$
  $$\sigma_\mathrm{NMAD} = 1.4826 \times \mathrm{Median}\left(\left|\Delta \log_{10}(\mathrm{M}_{\star})\right|\right)$$
  used in 5-fold cross-validation to evaluate average prediction bias $\langle \Delta \log_{10}(\mathrm{M}_{\star}) \rangle$ and outlier-robust scatter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic or photometric redshift | dimensionless |
| $g, r, z$ | Optical broadband magnitudes | AB mag, extinction-corrected |
| $W1, W2$ | {\it WISE} near-infrared magnitudes ($3.4\,\mu\mathrm{m}$, $4.6\,\mu\mathrm{m}$) | AB mag, forced photometry |
| $z_\mathrm{fiber}$ | $z$-band flux within a DESI fiber aperture (`FIBERFLUX_Z`) | AB mag |
| $\delta$ | Declination (North/South boundary at $\delta \approx 32^\circ$) | degrees |
| $G$ | {\it Gaia} EDR3 broadband magnitude | mag |
| $V_T$ | Tycho-2 visual magnitude | mag |
| $z_{\mathrm{guess}}$ | Predicted DECam $z$-band magnitude from {\it Gaia} photometry | AB mag |
| $\Delta \log_{10}(\mathrm{M}_{\star})$ | True minus predicted log stellar mass residual | dex |
| $\sigma_\mathrm{NMAD}$ | Normalized median absolute deviation of stellar mass residuals | dex |
| $f_\mathrm{outlier}$ | Fraction of objects with $\lvert \Delta \log_{10}(\mathrm{M}_{\star}) \rvert > 0.5\ \mathrm{dex}$ | dimensionless / % |

## Data, Mocks & Tools Used

- [DESI](../entities/desi.md) — Survey Validation (SV1, SV3) and first 2 months of Main Survey spectroscopy used to validate redshift efficiency, contamination, and stellar mass estimates.[^raw]
- **DESI Legacy Imaging Surveys DR9** (`entities/legacy-surveys-dr9`, candidate) — Primary $grz$ and forced $W1$ imaging catalog for target selection.[^raw]
- [DECaLS](../entities/decals.md) and [DES](../entities/des.md) via [DECam](../entities/decam.md) — Southern ($\delta < \sim 32^\circ$) $grz$ optical imaging.[^raw]
- **BASS** (`entities/bass`, candidate) and **MzLS** (`entities/mzls`, candidate) — Northern ($\delta > \sim 32^\circ$) $g, r$ (Bok 90Prime) and $z$ (Mayall Mosaic-3) imaging.[^raw]
- [WISE](../entities/wise.md) / **AllWISE** (`entities/allwise`, candidate) / **unWISE** (`entities/unwise`, candidate) — $W1$ forced photometry and bright-star ($W1 < 10.0$) circular veto masks.[^raw]
- [Gaia](../entities/gaia.md) (EDR3 and DR2), **Tycho-2** (`entities/tycho-2`, candidate), and [2MASS](../entities/2mass.md) — Bright-star reference catalogs used to construct the $G < 18$ circular veto mask and $J$-band color transformations for missing bright stars.[^raw]
- **S82-MGC** (`entities/s82-mgc`, candidate) — Stripe 82 Massive Galaxy Catalog used to train and 5-fold cross-validate the stellar mass prediction model.[^raw]

## Entities Mentioned

- [DESI](../entities/desi.md) — Primary 5-year spectroscopic survey and instrument.[^raw]
- [SDSS](../entities/sdss.md) — Earlier LRG survey compared in redshift and number density.[^raw]
- [BOSS](../entities/boss.md) — Earlier LRG survey compared in redshift and number density.[^raw]
- **eBOSS** (`entities/eboss`, candidate) — Earlier LRG survey compared in redshift and number density.[^raw]
- [DECam](../entities/decam.md) — Southern imaging camera on the Blanco 4m telescope.[^raw]
- [DECaLS](../entities/decals.md) — Southern Legacy Survey component.[^raw]
- [DES](../entities/des.md) — Southern imaging dataset incorporated into LS DR9.[^raw]
- [WISE](../entities/wise.md) — Infrared photometry ($W1$) and bright-star masking.[^raw]
- [Gaia](../entities/gaia.md) — EDR3 astrometric/photometric catalog for bright-star veto masks.[^raw]
- [2MASS](../entities/2mass.md) — $J$-band photometry for Tycho-2 bright-star magnitude transformations.[^raw]

## Concepts Covered

- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Primary cosmological distance-scale probe targeted by the DESI LRG sample.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Growth-of-structure and gravity probe enabled by LRG peculiar velocities.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used to compute luminosity distances in the Legacy Survey stellar mass catalog, contributing to stellar mass scatter.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Cross-correlation science enabled by using LRGs as massive dark matter halo lenses.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Stellar mass completeness and prediction validation across the LRG sample.[^raw]

## Limitations & Caveats

- Non-linear magnitude- and color-dependent photometric differences between the North (BASS/MzLS) and South (DECam) imaging footprints prevent using a single constant offset, requiring separate color cuts and separate North/South [Gaia](../entities/gaia.md) veto mask radius-magnitude relations (notably stronger excess targets around $10 < G < 16$ stars in the North).[^raw]
- Spectroscopic redshift efficiency depends on both source brightness ($z_\mathrm{fiber}$) and effective exposure time.[^raw]
- Photometric redshift errors dominate the uncertainty in the Legacy Survey stellar mass catalog ($\sigma_\mathrm{NMAD} = 0.127\ \mathrm{dex}$ with photo-$z$ vs. $0.086$ with DESI spec-$z$), and training on one redshift source while testing on another degrades accuracy.[^raw]
- A small number of large galaxies unmasked due to a bug in LS DR9 and localized imaging artifacts required additional custom veto masks identified via DBSCAN clustering.[^raw]

## Key Figures

- `main_dndz_1.pdf` — Redshift distribution ($dN/dz$ per $\mathrm{deg}^2$, $\Delta z = 0.05$) of the DESI LRG sample compared with SDSS, BOSS, and eBOSS, alongside a constant $5 \times 10^{-4}\ h^3\mathrm{Mpc}^{-3}$ comoving density curve.[^raw]
- `density_lrg_256_lrgmask_1.png` — HEALPix ($\mathrm{NSIDE}=256$) surface density map of DESI LRG targets across the LS DR9 footprint after applying the LRG veto masks.[^raw]
- `gaia_mask_radius_vs_magnitude.pdf` — Empirical radius-magnitude relation for the [Gaia](../entities/gaia.md) EDR3 circular veto mask.[^raw]
- `WISE_LRG_minimum_masking.png` and `WISE_LRG_clean.png` — Relative LRG densities near [WISE](../entities/wise.md) stars ($8 < W1 < 8.5$) in 2D ecliptic coordinates and 1D radial profiles before and after applying the veto masks.[^raw]
- `gaia_LRG_minimum_masking.png` and `gaia_LRG_clean.png` — Relative LRG densities near [Gaia](../entities/gaia.md) stars ($7 < G < 7.5$) in $\Delta\mathrm{RA}$–$\Delta\mathrm{DEC}$ and radial profiles in the South before and after applying the veto masks.[^raw]
- Additional extracted figures in `raw/2023AJ....165...58Z`: `all_lrg_selections_crop_1.png`, `all_lrgs_dndz.pdf`, `example_spectra.png`, `failure_rate_in_2d.pdf`, `main_dchi2_vs_z.pdf`, `main_dchi2_vs_zfiber.pdf`, `main_failure_rate_vs_efftime.pdf`, `main_failure_rate_vs_zfiber.pdf`.[^raw]

[^raw]: Zhou, Rongpu (2023). "Target Selection and Validation of DESI Luminous Red Galaxies." 2023AJ....165...58Z.
