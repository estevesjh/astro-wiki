---
type: Source
title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
description: "Implementation and simulation-based validation of the metadetection weak lensing shear measurement algorithm using LSST Science Pipelines data structures and realistic image artifacts."
tags: ["weak-lensing", "shear-measurement", "rubin-lsst", "author-selection"]
author_selection: true
aliases: ["2023OJAp....6E..17S", "2303.03947"]
bibcode: "2023OJAp....6E..17S"
arxiv: "2303.03947"
doi: "10.21105/astro.2303.03947"
year: 2023
first_author: "Sheldon, Erin S."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023OJAp....6E..17S"
sources:
  - id: "raw"
    resource: "../../raw/2023OJAp....6E..17S"
    title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
    author: "human:sheldon"
    last_modified: "2023-01-01T00:00:00Z"
---

# Sheldon (2023): Metadetection Weak Lensing for the Vera C. Rubin Observatory

## Summary
This paper presents an implementation of the metadetection (`mdet`) weak gravitational lensing shear measurement algorithm tailored to the data products and algorithms of the Vera C. Rubin Observatory Legacy Survey of Space and Time (LSST) Science Pipelines (`\dm`).[^raw] Stage IV dark energy surveys such as LSST require shear measurement methods accurate to the $0.1\%$ level (a few tenths of a percent), including in the presence of galaxy blending and realistic detector/image artifacts.[^raw]

To test the pipeline under controlled conditions, the authors developed the `descwl-shear-sims` (v0.4.2) simulation suite, generating calibrated exposure (`calexp`) images with GalSim and `descwl` galaxy models, Milky Way stars sampled from LSST DESC Data Challenge 2 (DC2) catalogs, spatially variable Moffat point spread functions (PSFs), cosmic rays, bad CCD columns, saturated stars with bleed trails, and constant background errors.[^raw] Problematic pixels are masked and interpolated, and exposures are warped and coadded into small, overlapping $250 \times 250$-pixel cells (50-pixel overlap) excluding exposures that do not fully cover a cell so that the coadded PSF remains continuous.[^raw]

Across all controlled numerical experiments—including correlated noise from warping and interpolation cancelled via matched noise images—the measured multiplicative shear bias remains within LSST accuracy requirements ($|m| < 2 \times 10^{-3}$), with no significant bias increase even at high stellar densities.[^raw]

## Key Claims & Measurements
- **LSST shear accuracy goal:** The metadetection implementation achieves shear recovery within the LSST requirement band ($|m| < 2 \times 10^{-3}$, with expected higher-order nonlinear shear bias at $m \approx 0.4 \times 10^{-3}$) at $99.7\%$ confidence across all tested configurations.[^raw]
- **Cell-based coaddition geometry:** Images are warped and coadded into $250 \times 250$-pixel cells with $50$-pixel overlaps within larger LSST tracts; exposures with edges crossing a cell are rejected to guarantee a continuous PSF.[^raw]
- **Star mask apodization:** Saturated star masks are extended by $16$ pixels and smoothly apodized using a triweight kernel cumulative integral with width parameter $h = 1.5$ pixels (transitioning over $6h = 9$ pixels) to suppress FFT ringing in metadetection.[^raw]
- **Stellar density and $S/N$ sensitivity:** Including fields up to higher stellar density reduces shear uncertainty $\sigma(\gamma)/\sigma_{\min}(\gamma)$, with marginal improvement beyond $\sim 40$ stars per square arcminute; lowering the detection cut from $S/N > 12.5$ to $S/N > 10.0$ (at $T/T_{\rm PSF} > 1.2$) yields no improvement in shear sensitivity without response-weighted estimators.[^raw]
- **Simulated survey parameters:** Simulated galaxies have a raw `descwl` density of $\sim 240$ galaxies per square arcminute ($i$-band AB limit $\sim 27$), pixel scale $0.2$ arcseconds, Moffat PSF with $\beta = 2.5$ and median FWHM $0.8$ arcseconds, and stellar densities up to $100$ stars per square arcminute.[^raw]
- **Noise symmetry restoration:** Passing statistically matched noise images through the exact same masking, interpolation, and WCS warping steps cancels spurious shear response from correlated coadd noise.[^raw]

## Key Equations & Formalism
- **Triweight kernel apodization for star masks:**
  $$K(x, m, h) = \begin{cases} 0 & y < -3 \\ -\dfrac{5y^7}{69984} + \dfrac{7y^5}{2592} - \dfrac{35y^3}{864} + \dfrac{35y}{96} + \dfrac{1}{2} & -3 \le y \le 3 \\ 1 & y > 3 \end{cases}$$
  where $y = (x - m)/h$, $h = 1.5\text{ pixels}$, and $m + 3h$ equals the nominal radius of the star mask hole, smoothly transitioning the mask from $0$ to $1$ over $6h$.[^raw]
- **Per-exposure noise scaling for $N$ coadded exposures:**
  $$\sigma_{\rm exp} = n \sqrt{N}$$
  where $n$ is the target 10-year LSST coadd Gaussian noise level and $N$ is the number of individual simulated exposures combined into the coadd (typically $1$ to $10$ in these tests).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m$ | Multiplicative shear bias (also triweight kernel center in §2.5) | dimensionless (plotted as $m/10^{-3}$) |
| $\gamma$ | Gravitational lensing shear | dimensionless |
| $\sigma(\gamma)$ | Uncertainty on recovered shear | dimensionless |
| $S/N$ | Object detection signal-to-noise ratio | dimensionless |
| $T/T_{\rm PSF}$ | Ratio of object size to PSF size | dimensionless |
| $\beta$ | Moffat PSF profile shape parameter | dimensionless ($\beta = 2.5$) |
| $n$ | Target 10-year LSST coadd image noise | counts (rescaled to zero point 30) |
| $N$ | Number of simulated exposures per coadd | dimensionless ($1$–$10$) |
| $K(x, m, h)$ | Cumulative triweight apodization kernel | dimensionless ($0 \le K \le 1$) |
| $h$ | Apodization transition scale parameter | pixels ($h = 1.5$) |
| $N(z)$ | Source galaxy redshift distribution | $\mathrm{arcmin}^{-2}$ per unit $z$ |

## Data, Mocks & Tools Used
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target Stage IV imaging survey whose 10-year coadd noise, $0.2\text{ arcsec}$ pixel scale, and Science Pipelines (`w_2021_32`) data model (`calexp`) are simulated.[^raw]
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Camera pixel scale ($0.2\text{ arcsec}$) and random focal-plane rotations modeled in the `TanWCS`/`SkyWCS` projections.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration framework, DC2 star/stellar-density catalogs, and `descwl` / `descwl-shear-sims` packages.[^raw]
- [GalSim](../entities/galsim.md) — Image rendering engine used to draw galaxies, stars, and tangent-plane WCS projections.[^raw]
- **WeakLensingDeblending (`descwl`)** (`entities/descwl`, candidate) — Source of multi-component (bulge, disk, AGN) galaxy catalogs and LSST filter noise predictions.[^raw]
- **`descwl-shear-sims` (v0.4.2)** (`entities/descwl-shear-sims`, candidate) — Newly developed simulation package for controlled LSST shear recovery experiments.[^raw]

## Entities Mentioned
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Primary Stage IV survey target for the metadetection pipeline.
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Instrument geometry and camera rotation properties.
- [Dark Energy Survey (DES)](../entities/des.md) — Reference survey whose Cerro Tololo atmospheric PSF variation expectations were used to tune the variable PSF model.
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Authoring collaboration and provider of DC2 and `descwl` simulation tools.
- [GalSim](../entities/galsim.md) — Image simulation library.

## Concepts Covered
- [PSF, Brighter-Fatter, and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Spatially variable Moffat PSFs (von Karman atmospheric turbulence), saturation, bleed trails, bad CCD columns, and cosmic-ray masking.
- **Metadetection** (`concepts/metadetection`, candidate) — Shear calibration method performing detection on artificially sheared and reconvolved coadded images to eliminate blending and selection biases below $0.1\%$.
- **Metacalibration** (`concepts/metacalibration`, candidate) — Underlying PSF-deconvolution, shearing, and reconvolution formalism with orthogonal-shear noise images to cancel noise bias.
- **Cell-Based Coaddition** (`concepts/cell-based-coadds`, candidate) — Warping and summing exposures into $250 \times 250$-pixel overlapping cells while enforcing PSF continuity.

## Limitations & Caveats
- **Well-characterized data assumption:** Aside from simple constant background subtraction errors, the simulations did not test miscalibrated inputs such as inaccurate PSF models, incorrect noise variance estimates, or photometric calibration errors.[^raw]
- **Omitted physical/instrumental effects:** Non-linear detector response, object Poisson noise, optical-surface PSF variations, PSF chromaticity, and galaxy color gradients were not included.[^raw]
- **Simplified dithers and exposure counts:** Dithers were restricted to within $2$ pixels for computational efficiency, and only $1$–$10$ exposures per band were coadded (rather than hundreds of LSST exposures), making individual artifact impacts larger per exposure while reducing aggregate artifact counts.[^raw]
- **Redshift-shear joint calibration:** Even with an unbiased shear estimator, future simulations matching specific coadd cell properties (or image injections such as Balrog) will be needed to jointly calibrate redshift-dependent shear bias and $N(z)$.[^raw]

## Key Figures
- `example-image.jpg` — Simulated LSST-like image example illustrating galaxies, stars, and imaging features.[^raw]
- `example-masked-image.pdf` — Simulated image illustrating masking and interpolation of image artifacts.[^raw]

[^raw]: Sheldon, Erin S. (2023). "Metadetection Weak Lensing for the Vera C. Rubin Observatory." 2023OJAp....6E..17S.
