---
type: Source
title: "The first and second data releases of the Kilo-Degree Survey"
description: "Presentation, data products, pipeline overview, quality assessment, and early science results for the first two public data releases (KiDS-ESO-DR1 and KiDS-ESO-DR2) of the Kilo-Degree Survey."
tags: ["weak-lensing", "surveys", "photometry"]
aliases: ["2015A&A...582A..62D", "1507.00742"]
bibcode: "2015A&A...582A..62D"
arxiv: "1507.00742"
doi: "10.1051/0004-6361/201526601"
year: 2015
first_author: "de Jong, Jelte T. A."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015A&A...582A..62D"
sources:
  - id: "raw"
    resource: "../../raw/2015A&A...582A..62D"
    title: "The first and second data releases of the Kilo-Degree Survey"
    author: "human:de-jong"
    last_modified: "2015-01-01T00:00:00Z"
---

# de Jong (2015): The first and second data releases of the Kilo-Degree Survey

## Summary
The Kilo-Degree Survey ([KiDS](../entities/kids.md)) is an ESO Public Survey on the VLT Survey Telescope (VST) using the 268-megapixel OmegaCAM wide-field imager to map 1500 square degrees of extragalactic sky in four optical bands ($u$, $g$, $r$, $i$).[^raw] Paired with its near-infrared sister survey [VIKING](../entities/viking.md) on VISTA ($Z$, $Y$, $J$, $H$, $K_s$), the combined program is designed to deliver nine-band photometry with a primary science driver of mapping the large-scale matter distribution and constraining cosmic expansion via weak gravitational lensing tomography and photometric redshifts out to $z \sim 0.5$.[^raw]

This paper presents the first two public data releases, KiDS-ESO-DR1 (issued July 2013; 50 tiles) and KiDS-ESO-DR2 (issued February 2015; 98 tiles), totaling 148 survey tiles or $\approx 160\ \mathrm{deg}^2$ observed in all four optical filters, prioritized in the [GAMA](../entities/gama.md) equatorial and southern fields.[^raw] The data products—produced with a fine-tuned [Astro-WISE](../entities/astro-wise.md) pipeline alongside **Pulecenella** (`entities/pulecenella`, candidate) masking and **KiDS-CAT** (`entities/kids-cat`, candidate) source extraction—include calibrated coadded images, weight maps, flag masks, single-band source lists with 27 aperture magnitudes, and a combined $r$-band-detected multi-band source catalogue.[^raw]

The achieved data quality closely matches survey design specifications, with sub-arcsecond $r$-band seeing suitable for galaxy shape measurements, stable intra-tile photometry, and precise astrometry.[^raw] Early science applications demonstrated with KiDS-ESO-DR1 and -DR2 include weak gravitational lensing studies, galaxy structural parameter measurements, high-redshift galaxy cluster searches, the discovery of nine $5.7 < z < 6.4$ quasars, and the identification of strong gravitational lens candidates.[^raw]

## Key Claims & Measurements
- KiDS-ESO-DR1 (50 tiles, observed 2011–2012 including Early Science Time) and KiDS-ESO-DR2 (98 tiles, observed 2012–2013) together release 148 four-band ($ugri$) survey tiles covering $\approx 160\ \mathrm{deg}^2$ (out of the planned 1500 $\mathrm{deg}^2$ across KiDS-North and KiDS-South).[^raw]
- Typical $5\sigma$ AB limiting magnitudes in a $2''$ aperture are $24.3$ ($u$), $25.1$ ($g$), $24.9$ ($r$), and $23.8$ ($i$).[^raw]
- Typical PSF FWHM values are $1.0''$ ($u$), $0.8''$ ($g$), $0.65''$ ($r$, with typical $< 0.7''$ and FOV size variations usually $< 15\%$), and $0.85''$ ($i$).[^raw]
- Coadded images have a uniform pixel scale of $0.2''$ (native OmegaCAM pixel scale $0.21''$ across 32 $2\mathrm{k}\times 4\mathrm{k}$ E2V CCDs with a $1\ \mathrm{deg}^2$ FOV).[^raw]
- Prior to global homogenization, intra-tile photometry is stable at the $\sim 2\%$ level in $gri$ and $\sim 4\%$ level in $u$, with astrometric 2D RMS typically $0.03''$.[^raw]
- The $r$-band-detected multi-band source catalogue is $98\%$ complete to $r \simeq 24.0$.[^raw]
- Early science highlights include the discovery of nine high-redshift QSOs at $5.7 < z < 6.4$ (combining KiDS and [VIKING](../entities/viking.md)), $i$-band drop-out rejection of $\sim 50\%$ of $Z$-band drop-out candidates at $z > 6.4$, and 18 potential strong gravitational lens candidates (half with high significance) identified from a control sample of 600 candidates overlapping [SDSS](../entities/sdss.md) ($0.1 < z_{\rm phot} < 0.5$, $r < 20$).[^raw]

## Key Equations & Formalism
- Coadded image flux-to-magnitude conversion (pixel values $f$ are fluxes relative to magnitude $0$):
  $$m = -2.5 \log_{10} f$$
  where $m$ is the AB magnitude corresponding to pixel value $f$.[^raw]
- Colour-term transformations between the KiDS instrumental AB system and the [SDSS](../entities/sdss.md) DR8 PSF photometric system (derived after rejecting 10 tiles with median offsets $> 0.1$ mag):
  $$u_{\rm{KiDS}} - u_{\rm{SDSS}} = (-0.050 \pm 0.002)(u_{\rm{SDSS}} - g_{\rm{SDSS}})$$
  $$g_{\rm{KiDS}} - g_{\rm{SDSS}} = (-0.052 \pm 0.002)(g_{\rm{SDSS}} - r_{\rm{SDSS}})$$
  $$r_{\rm{KiDS}} - r_{\rm{SDSS}} = (-0.033 \pm 0.002)(g_{\rm{SDSS}} - r_{\rm{SDSS}})$$
  $$i_{\rm{KiDS}} - i_{\rm{SDSS}} = (+0.012 \pm 0.002)(r_{\rm{SDSS}} - i_{\rm{SDSS}})$$
  relating instrumental KiDS magnitudes to SDSS DR8 magnitudes.[^raw]
- Einstein ring angular radius for strong gravitational lens searches:
  $$\theta_{\rm E} \sim 1'' \times \frac{D_{\rm ds}}{D_{\rm s}} \frac{\sigma_v}{220~\mathrm{km\,s^{-1}}}$$
  where $D_{\rm ds}$ and $D_{\rm s}$ are the angular diameter distances between lens and source and to the source, respectively, and $\sigma_v$ is the lens velocity dispersion (allowing detection of arcs down to $\sigma_v > 180\ \mathrm{km\,s^{-1}}$ at typical $r$-band $\mathrm{FWHM} \sim 0.7''$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m$ | AB magnitude corresponding to pixel flux $f$ | AB mag |
| $f$ | Coadded pixel flux relative to magnitude $0$ | dimensionless |
| $u, g, r, i$ | KiDS optical broad-band filters | AB mag (instrumental) |
| $Z, Y, J, H, K_s$ | VIKING near-infrared broad-band filters | AB mag |
| $u_{\rm{KiDS}}, g_{\rm{KiDS}}, r_{\rm{KiDS}}, i_{\rm{KiDS}}$ | KiDS instrumental AB magnitudes | AB mag |
| $u_{\rm{SDSS}}, g_{\rm{SDSS}}, r_{\rm{SDSS}}, i_{\rm{SDSS}}$ | SDSS DR8 PSF AB magnitudes | AB mag |
| $\theta_{\rm E}$ | Angular Einstein ring radius | arcsec |
| $\sigma_v$ | Lens velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $D_{\rm ds}, D_{\rm s}$ | Angular diameter distances (lens-to-source, observer-to-source) | Mpc |
| $z_{\rm{phot}}$ | Photometric redshift | dimensionless |
| $M_{200}$ | Parent dark matter halo mass | $M_\odot$ |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — primary 4-band ($ugri$) optical imaging survey data (DR1 and DR2, 148 tiles).[^raw]
- **VST** (`entities/vst`, candidate) and **OmegaCAM** (`entities/omegacam`, candidate) — 2.6 m survey telescope and 268-megapixel ($1\ \mathrm{deg}^2$ FOV) CCD camera used for KiDS observations.[^raw]
- [Astro-WISE](../entities/astro-wise.md) — primary data processing, calibration, lineage tracking, and archive system.[^raw]
- **Pulecenella** (`entities/pulecenella`, candidate) — automated masking software for saturated pixels, reflection halos, and read-out spikes.[^raw]
- **KiDS-CAT** (`entities/kids-cat`, candidate) — source extraction software used to build single-band and multi-band catalogues.[^raw]
- **2DPHOT** (`entities/2dphot`, candidate) — galaxy surface brightness modeling tool used for structural parameters and strong-lens subtraction.[^raw]
- [VIKING](../entities/viking.md) — near-infrared sister survey on VISTA providing complementary $ZYJHK_s$ photometry.[^raw]

## Entities Mentioned
- [KiDS](../entities/kids.md) — subject of the DR1 and DR2 data releases.[^raw]
- [VIKING](../entities/viking.md) — near-infrared counterpart survey on VISTA.[^raw]
- [SDSS](../entities/sdss.md) — reference survey used for colour-term calibration, cluster depth comparison, and strong-lens control sample overlap.[^raw]
- [GAMA](../entities/gama.md) — spectroscopic survey whose fields (G9, G12, G15, G23) are prioritized by KiDS and VIKING.[^raw]
- [2dF](../entities/2df.md) — 2dFGRS spectroscopic footprint overlapping KiDS-North and KiDS-South.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — optical survey compared in depth for high-$z$ QSO searches.[^raw]
- **VPHAS+** (`entities/vphas-plus`, candidate) and **VST ATLAS** (`entities/vst-atlas`, candidate) — companion ESO Public Surveys on the VST.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary science driver (weak gravitational lensing tomography using $r$-band galaxy shapes).[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — derived from 4-band $ugri$ (and 9-band KiDS+VIKING) photometry for lensing tomography and strong-lens candidate selection.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — sub-arcsecond $r$-band PSF size ($\sim 0.65''$), $< 15\%$ FOV PSF variation, and OmegaCAM active optics/wavefront sensing.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — secondary science driver probing galaxy clusters out to $z \sim 0.4$–$0.8$, beyond SDSS completeness ($z \sim 0.35$).[^raw]
- **Strong Gravitational Lensing** (`concepts/strong-gravitational-lensing`, candidate) — visual and automated searches for lensing arcs around massive galaxies and clusters.[^raw]

## Limitations & Caveats
- Photometric calibration in DR1/DR2 uses nightly zero-points rather than global photometric homogenization, leaving tile-to-tile zero-point offsets due to atmospheric extinction variations (with 10 tiles showing $> 0.1$ mag offsets relative to SDSS excluded from the colour-term fit).[^raw]
- The $i$-band observations are significantly less uniform in quality than $u$, $g$, and $r$ because they are predominantly executed when the Moon is above the horizon.[^raw]
- Early survey observing efficiency was lower than anticipated, delaying full 1500 $\mathrm{deg}^2$ completion toward 2019 (though operational improvements since early 2014 increased survey speed).[^raw]
- Dedicated weak-lensing shape measurement catalogues are produced by a separate pipeline rather than directly inside the DR1/DR2 public source lists.[^raw]

## Key Figures
- `fig1a.pdf` — Sky distribution of survey tiles released in KiDS-ESO-DR1 (blue) and KiDS-ESO-DR2 (green) in KiDS-North, overlaid on the full KiDS footprint (grey) and GAMA fields (black dashed).[^raw]
- `fig1b.pdf` — Sky distribution of survey tiles released in KiDS-ESO-DR1 (blue) and KiDS-ESO-DR2 (green) in KiDS-South, overlaid on the full KiDS footprint (grey) and GAMA fields (black dashed).[^raw]
- `fig2.pdf` — 2D stellar histograms, isodensity contours, and linear colour-term fits comparing KiDS $ugri$ aperture-corrected magnitudes to SDSS DR8 PSF magnitudes.[^raw]

[^raw]: de Jong, Jelte T. A. (2015). "The first and second data releases of the Kilo-Degree Survey." 2015A&A...582A..62D.
