---
type: Entity
title: "GalSim"
description: "Astronomical image simulation toolkit used to inject synthetic galaxies for cluster source-obscuration modeling and to generate calibrated exposures for weak-lensing shear pipeline validation."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:15Z }
sources:
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
  - id: "murata-2019"
    resource: "../sources/murata-2019.md"
    title: "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data"
    author: "human:murata-ryoma"
    last_modified: 2019-01-01T00:00:00Z
  - id: "sheldon-2023"
    resource: "../sources/sheldon-2023.md"
    title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
    author: "human:sheldon-erin-s"
    last_modified: 2023-01-01T00:00:00Z
  - id: "simet-2017"
    resource: "../sources/simet-2017.md"
    title: "Weak lensing measurement of the mass-richness relation of SDSS redMaPPer clusters"
    author: "human:simet-melanie"
    last_modified: 2017-01-01T00:00:00Z
---

# GalSim

## Overview

GalSim is an astronomical image simulation code used in weak gravitational lensing analyses both to forward-model galaxy images for shear measurement calibration and to inject synthetic background sources into real survey imaging.[^sheldon-2023][^kleinebreil-2025] In Stage IV weak-lensing pipeline development for the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), GalSim provides the image-rendering engine inside the `descwl-shear-sims` (v0.4.2) simulation suite, generating calibrated exposures (`calexp`) with `descwl` galaxy models, spatially variable Moffat point spread functions (PSFs), and realistic detector artifacts.[^sheldon-2023]

In galaxy cluster weak-lensing mass calibration, GalSim is applied directly to survey mosaics to quantify how foreground and cluster member galaxies obscure background lensing sources.[^kleinebreil-2025] By injecting simulated galaxies into **KiDS-1000** (`entities/kids-1000`, candidate) $r$-band mosaics, analysts construct empirical detection-probability and contamination models parameterized by cluster redshift and optical richness without relying on color cuts that would invalidate cosmic-shear calibrations.[^kleinebreil-2025]

## Key Facts

- **Subtype:** code
- **Domain:** weak-lensing[^sheldon-2023][^kleinebreil-2025]
- **Key Specifications:**
  - **End-to-end shear validation (`descwl-shear-sims` v0.4.2):** Renders `calexp` images using GalSim and `descwl` galaxy models at a raw galaxy density of $\sim 240\ \mathrm{arcmin}^{-2}$ ($i$-band AB limit $\sim 27$) and $0.2\ \mathrm{arcsec}$ pixel scale, combined with spatially variable Moffat PSFs ($\beta = 2.5$), **LSST Dark Energy Science Collaboration (DESC)** (`entities/lsst-desc`, candidate) DC2 Milky Way stars, cosmic rays, bad CCD columns, saturated star bleed trails, and constant background errors.[^sheldon-2023]
  - **Survey mosaic image injections:** Injects synthetic galaxies into **KiDS-1000** (`entities/kids-1000`, candidate) $r$-band mosaics across five tomographic bins to measure radial source detection probabilities around **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) clusters.[^kleinebreil-2025]

## Relevance

Accurate weak-lensing shear recovery and source-obscuration modeling are essential to both cosmic shear and cluster mass calibration across Stage III and Stage IV surveys.[^sheldon-2023][^kleinebreil-2025] In **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) testing, GalSim-based `descwl-shear-sims` experiments demonstrate that metadetection (`mdet`) achieves multiplicative shear bias within LSST accuracy requirements ($|m| < 2 \times 10^{-3}$, with expected higher-order nonlinear shear bias $m \approx 0.4 \times 10^{-3}$) at $99.7\%$ confidence, even in the presence of galaxy blending, high stellar densities, star mask apodization, and correlated warping noise.[^sheldon-2023]

In **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) cluster weak lensing with **KiDS-1000** (`entities/kids-1000`, candidate), GalSim image injections reveal a $5$–$12\%$ drop in weighted background source detection probability at $R = 1\ \mathrm{Mpc}$ due to optical obscuration by cluster and foreground galaxies, depending on tomographic bin, cluster redshift $z_\mathrm{cl}$, and optical richness $\lambda$.[^kleinebreil-2025] Controlling related systematics—including shear calibration uncertainty, source obscuration, member-galaxy dilution, and mock shear validation—is likewise central to weak-lensing **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate) measurements in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) and **HSC-SSP** (`entities/hsc-ssp`, candidate).[^simet-2017][^murata-2019]

## Related

- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — Target Stage IV survey for GalSim-based `descwl-shear-sims` metadetection validation.[^sheldon-2023]
- **LSST Dark Energy Science Collaboration (DESC)** (`entities/lsst-desc`, candidate) — Provides DC2 Milky Way star catalogs used in `descwl-shear-sims` GalSim simulations.[^sheldon-2023]
- **KiDS-1000** (`entities/kids-1000`, candidate) — Weak-lensing survey whose $r$-band mosaics receive GalSim galaxy injections to measure cluster obscuration.[^kleinebreil-2025]
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray cluster sample whose KiDS-1000 weak-lensing mass calibration incorporates GalSim obscuration corrections.[^kleinebreil-2025]
- **PSF, brighter-fatter effect, and focal-plane sensor systematics** (`concepts/psf-and-sensor-effects`, candidate) — Spatially variable Moffat PSFs and CCD defects modeled in GalSim-rendered `calexp` test images.[^sheldon-2023]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — Cluster lensing observable sensitive to shear calibration and source obscuration.[^kleinebreil-2025][^murata-2019][^simet-2017]
- **Cluster optical richness estimator (lambda)** (`concepts/cluster-richness`, candidate) — Cluster property parameterizing the GalSim-derived background detection probability and contamination model.[^kleinebreil-2025]

## Source History

- [kleinebreil-2025](../sources/kleinebreil-2025.md) — Injects simulated galaxies with GalSim into **KiDS-1000** (`entities/kids-1000`, candidate) $r$-band mosaics to model optical obscuration ($5$–$12\%$ detection drop at $R = 1\ \mathrm{Mpc}$) around 237 **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) clusters.[^kleinebreil-2025]
- [sheldon-2023](../sources/sheldon-2023.md) — Uses GalSim with `descwl` galaxy models in `descwl-shear-sims` (v0.4.2) to validate **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) metadetection shear recovery to $|m| < 2 \times 10^{-3}$ at $99.7\%$ confidence.[^sheldon-2023]
- [murata-2019](../sources/murata-2019.md) — Constrains the richness-mass relation of 1,747 **HSC-SSP** (`entities/hsc-ssp`, candidate) S16A **CAMIRA** (`entities/camira`, candidate) clusters using stacked weak lensing (shear calibration systematic uncertainty $0.01$) and 2,268 mock shear and halo catalogs for covariance validation.[^murata-2019]
- [simet-2017](../sources/simet-2017.md) — Calibrates the weak-lensing mass–richness relation of 5,570 **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters to $7\%$ precision while accounting for shear calibration errors, source obscuration, and member-galaxy dilution.[^simet-2017]

[^kleinebreil-2025]: The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3. Kleinebreil, F. 2025.
[^murata-2019]: The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data. Murata, Ryoma. 2019.
[^sheldon-2023]: Metadetection Weak Lensing for the Vera C. Rubin Observatory. Sheldon, Erin S. 2023.
[^simet-2017]: Weak lensing measurement of the mass-richness relation of SDSS redMaPPer clusters. Simet, Melanie. 2017.
