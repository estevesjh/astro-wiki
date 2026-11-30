---
type: Source
title: "The COSMOS2015 Catalog: Exploring the 1 &lt; z &lt; 6 Universe with Half a Million Galaxies"
description: "Presents the near-infrared-selected COSMOS2015 photometric redshift and stellar mass catalog of over half a million galaxies across 2 deg^2, incorporating UltraVISTA-DR2, Subaru/HSC Y-band, and Spitzer/SPLASH data."
tags: ["galaxy-evolution", "photometric-redshifts", "cosmos"]
aliases: ["2016ApJS..224...24L", "1604.02350"]
bibcode: "2016ApJS..224...24L"
arxiv: "1604.02350"
doi: "10.48550/arXiv.1604.02350"
year: 2016
first_author: "Laigle, C."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016ApJS..224...24L"
sources:
  - id: "raw"
    resource: "../../raw/2016ApJS..224...24L"
    title: "The COSMOS2015 Catalog: Exploring the 1 &lt; z &lt; 6 Universe with Half a Million Galaxies"
    author: "human:laigle"
    last_modified: "2016-01-01T00:00:00Z"
---

# Laigle (2016): The COSMOS2015 Catalog: Exploring the 1 &lt; z &lt; 6 Universe with Half a Million Galaxies

## Summary

Laigle et al. (2016) present the COSMOS2015 catalog, a deep, near-infrared-selected multi-wavelength catalog providing photometric redshifts and stellar masses for more than half a million galaxies over the $2\text{ deg}^2$ [COSMOS](../entities/cosmos.md) field.[^raw] Building on earlier optically selected and first-release UltraVISTA catalogs, COSMOS2015 incorporates deeper $YJHK_{\rm s}$ imaging from UltraVISTA-DR2, $Y$-band imaging from [Subaru](../entities/subaru.md)/[Hyper Suprime-Cam (HSC)](../entities/hsc.md), and deeper infrared data from the [Spitzer](../entities/spitzer.md) Large Area Survey with Hyper-Suprime-Cam (SPLASH), alongside multi-wavelength matches to [Chandra](../entities/chandra.md), [GALEX](../entities/galex.md), MIPS/[Spitzer](../entities/spitzer.md), and PACS/SPIRE on Herschel.[^raw]

To maximize completeness for both bluer galaxies and high-redshift systems ($1 < z < 6$), source detection is performed in dual mode with [SExtractor](../entities/sextractor.md) on a $\chi^2$ sum of the $YJHK_{\rm s}$ and optical $z^{++}$ images, with all images resampled to a common $48096 \times 48096$ pixel grid at $0.15\arcsec\text{ pix}^{-1}$.[^raw] Photometric redshifts, physical parameters, and stellar masses (using BC03 templates) are derived with `LePhare`, enabling mass-selected galaxy evolution, environmental quenching, and stellar-to-halo mass relation studies back to $z \sim 4$–$6$ as well as calibration inputs for [Euclid](../entities/euclid.md).[^raw]

## Key Claims & Measurements

- The catalog contains $> 5 \times 10^5$ objects over the $2\text{ deg}^2$ [COSMOS](../entities/cosmos.md) square centered at $\mathrm{RA, Dec} = (150.1163213, 2.20973097)$, including $\sim 6 \times 10^5$ objects in the $1.5\text{ deg}^2$ UltraVISTA-DR2 region.[^raw]
- Within the $0.62\text{ deg}^2$ UltraVISTA-DR2 ultra-deep stripes (${\cal A}^{\rm UD}$), $\sim 1.5 \times 10^5$ objects are detected down to $K_{\rm s} \le 24.7$ ($3\sigma$, $3\arcsec$ diameter aperture, AB), compared to $K_{\rm s} = 24.0$ ($3\sigma$, $3\arcsec$) across the full UltraVISTA-DR2 footprint (${\cal A}^{\rm UVista}$).[^raw]
- After intersecting with the $2\text{ deg}^2$ [COSMOS](../entities/cosmos.md) area and removing optical masks, the effective unmasked areas are $0.46\text{ deg}^2$ for ${\cal A}^{\rm UD}$ and $0.92\text{ deg}^2$ for ${\cal A}^{\rm Deep}$.[^raw]
- Compared against [zCOSMOS](../entities/zcosmos.md)-bright spectroscopic redshifts, the photometric redshifts achieve a precision of $\sigma_{\Delta z/(1+z_s)} = 0.007$ with a catastrophic failure fraction of $\eta = 0.5\%$.[^raw]
- At $3 < z < 6$, comparison with COSMOS spectroscopic redshifts yields $\sigma_{\Delta z/(1+z_s)} = 0.021$ and $\eta = 13.2\%$.[^raw]
- The deepest ultra-deep regions reach a $90\%$ stellar mass completeness limit of $10^{10}\,M_\odot$ out to $z = 4$, while covering a comoving area of $54^2\text{ Mpc}^2 / h^2$ near $z \sim 1$.[^raw]
- Internal PSF variations across the field induce a photometric bias in $3\arcsec$ apertures below $0.1\text{ mag}$ even in the worst band ($IA464$), with a median difference below $0.05\text{ mag}$; for extended galaxies ($R_e = 0.5\arcsec$ or $0.8\arcsec$) with FWHM differences below $0.1\arcsec$, induced magnitude discrepancies remain below $0.05\text{ mag}$.[^raw]
- Analysis assumes a flat $\Lambda$CDM cosmology with $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_m = 0.3$, and $\Omega_\Lambda = 0.7$, with all magnitudes in the AB system.[^raw]

## Key Equations & Formalism

- **Total magnitude from $3\arcsec$ aperture photometry**:
  $${\rm MAG\_TOTAL}_{i,f} = {\rm MAG\_APER3}_{i,f} + o_i - s_f$$
  where $i$ indexes the object, $f$ indexes the filter, $o_i$ is the object-level weighted aperture-to-total offset (`total_off`), and $s_f$ is the filter-dependent systematic offset.[^raw]

- **Foreground Galactic extinction correction**:
  $${\rm MAG\_TOTAL}_{i,f} = {\rm MAG\_TOTAL}_{i,f} - EBV_i * F_f$$
  where $EBV_i$ is the Galactic reddening $E(B-V)$ at object $i$ and $F_f$ is the filter extinction factor.[^raw]

- **Elliptical galaxy surface brightness profile (for PSF-variation bias modeling)**:
  $$F_{\rm elliptical}(R_e, r) \propto \exp\left[-7.67\left(\frac{r}{R_e}\right)^{\frac{1}{4}}\right]$$
  where $r$ is the radius and $R_e$ is the effective (half-light) radius, convolved with a Moffat PSF ${\cal M}[\theta, \beta]$ and integrated inside a $3\arcsec$ aperture.[^raw]

- **Spiral galaxy surface brightness profile (for PSF-variation bias modeling)**:
  $$F_{\rm spiral}(R_e, r) \propto \exp\left[-\frac{r}{R_e}\right]$$
  where $R_e$ is the effective radius of the exponential disk.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $K_{\rm s}$ | Near-infrared $K_{\rm s}$-band magnitude | AB mag |
| $\sigma_{\Delta z/(1+z_s)}$ | Photometric redshift precision relative to spectroscopic $z_s$ | dimensionless |
| $\eta$ | Catastrophic photometric redshift failure fraction | percent |
| $M_\odot$ | Solar mass unit | $M_\odot$ |
| ${\cal A}^{\rm UD}$ | Ultra-deep stripes region of UltraVISTA-DR2 | $\text{deg}^2$ ($0.46\text{ deg}^2$ effective) |
| ${\cal A}^{\rm Deep}$ | Deep UltraVISTA-DR2 region outside ultra-deep stripes | $\text{deg}^2$ ($0.92\text{ deg}^2$ effective) |
| ${\rm MAG\_TOTAL}_{i,f}$ | Total extinction-corrected magnitude of object $i$ in filter $f$ | AB mag |
| ${\rm MAG\_APER3}_{i,f}$ | $3\arcsec$-diameter aperture magnitude of object $i$ in filter $f$ | AB mag |
| $o_i, s_f$ | Object photometric aperture offset and filter systematic offset | AB mag |
| $EBV_i, F_f$ | Galactic reddening $E(B-V)$ and filter extinction factor | mag |
| $R_e$ | Galaxy effective (half-light) radius | arcsec |

## Data, Mocks & Tools Used

- [COSMOS](../entities/cosmos.md) — $2\text{ deg}^2$ multi-wavelength survey field forming the core footprint of COSMOS2015.[^raw]
- **UltraVISTA-DR2** (`entities/ultravista`, candidate) — Deep and ultra-deep $YJHK_{\rm s}$ near-infrared imaging over $1.5\text{ deg}^2$ used in the $\chi^2$ detection image and photometry.[^raw]
- [Subaru](../entities/subaru.md) / [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — $Y$-band optical/NIR imaging added to the catalog.[^raw]
- [Spitzer](../entities/spitzer.md) / **SPLASH** (`entities/splash`, candidate) — Deep IRAC infrared data and MIPS $24\,\mu\text{m}$ catalog match.[^raw]
- [SExtractor](../entities/sextractor.md) — Dual-mode source detection and aperture/isophotal photometry extraction on the $\chi^2$ $YJHK_{\rm s}$–$z^{++}$ image.[^raw]
- **LePhare** (`entities/lephare`, candidate) — Template-fitting code used to compute photometric redshifts (`zPDF`, `zMinChi2`), AGN/star classifications, and BC03 stellar masses (`mass_med`, `mass_best`).[^raw]
- [zCOSMOS](../entities/zcosmos.md) — Spectroscopic redshift sample (zCOSMOS-bright) used to benchmark photo-$z$ precision and catastrophic failure rate.[^raw]

## Entities Mentioned

- [COSMOS](../entities/cosmos.md) — Target $2\text{ deg}^2$ extragalactic survey field.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Subaru wide-field imager providing $Y$-band imaging.
- [Subaru](../entities/subaru.md) — Telescope hosting HSC and optical imaging bands.
- [Spitzer](../entities/spitzer.md) — Space telescope providing SPLASH IRAC and MIPS $24\,\mu\text{m}$ data.
- [Hubble Space Telescope (HST)](../entities/hst.md) — ACS F814W imaging footprint matched in the catalog.
- [Chandra](../entities/chandra.md) — X-ray COSMOS-Legacy catalog matched to COSMOS2015 (`IDChandra`).
- [GALEX](../entities/galex.md) — NUV and FUV photometry matched in the catalog.
- [SExtractor](../entities/sextractor.md) — Photometry and dual-mode $\chi^2$ detection software.
- [zCOSMOS](../entities/zcosmos.md) — Spectroscopic survey used for photo-$z$ validation.
- [Euclid](../entities/euclid.md) — Future space mission for which COSMOS2015 informs simulated catalogs and spectroscopic requirements.
- **UltraVISTA** (`entities/ultravista`, candidate) — ESO VLT NIR survey providing $YJHK_{\rm s}$ DR2 imaging.
- **WIRCam** (`entities/wircam`, candidate) — NIR imaging covering the full $2\text{ deg}^2$ COSMOS field.
- [Herschel](../entities/herschel.md) — Far-IR PACS ($100, 160\,\mu\text{m}$) and SPIRE ($250, 350, 500\,\mu\text{m}$) catalog matches.

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Derivation and spectroscopic validation of `zPDF` and `zMinChi2` across $0 < z < 6$.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Completeness limits ($10^{10}\,M_\odot$ at $z = 4$) and BC03 stellar mass estimation for galaxy assembly studies.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Motivation for separating internal mass-related and environmental quenching across cosmic time.
- [Halo Model](../concepts/halo-model.md) — Context for connecting galaxy clustering and stellar-to-halo mass relations to dark matter halos.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Optical PSF homogenization and quantification of seeing-variation bias in $3\arcsec$ apertures.

## Limitations & Caveats

- Depth and completeness are spatially inhomogeneous across the $2\text{ deg}^2$ [COSMOS](../entities/cosmos.md) field due to the distinction between the UltraVISTA-DR2 ultra-deep stripes (${\cal A}^{\rm UD}$, $K_{\rm s} = 24.7$), the deep region (${\cal A}^{\rm Deep}$, $K_{\rm s} = 24.0$), and the outer WIRCam-only region.[^raw]
- PSF homogenization does not remove residual spatial PSF variations across the field, introducing a seeing-dependent aperture magnitude bias (below $0.1\text{ mag}$ in $IA464$ and $< 0.05\text{ mag}$ median).[^raw]
- High-redshift ($3 < z < 6$) photometric redshifts exhibit larger scatter ($\sigma_{\Delta z/(1+z_s)} = 0.021$) and catastrophic failure rate ($\eta = 13.2\%$) than the bright low-redshift sample ($\sigma_{\Delta z/(1+z_s)} = 0.007$, $\eta = 0.5\%$).[^raw]

## Key Figures

- `f1.pdf` — Schematic footprint of the COSMOS optical, UltraVISTA-DR2 deep/ultra-deep, and HST/ACS observations overlaid on the $\chi^2$ $YJHK_{\rm s}$–$z^{++}$ detection image.[^raw]
- `f2.pdf` — Normalized transmission curves (including atmosphere, telescope, optics, filter, and detector) for the photometric bands used in COSMOS2015.[^raw]

[^raw]: Laigle, C. (2016). "The COSMOS2015 Catalog: Exploring the 1 &lt; z &lt; 6 Universe with Half a Million Galaxies." 2016ApJS..224...24L.
