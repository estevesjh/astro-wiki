---
type: Entity
title: "Vera C. Rubin Observatory / LSST"
description: "Upcoming Stage IV wide-field optical imaging survey and 8.4m Simonyi Survey Telescope facility designed for cosmic shear and cluster cosmology."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:42Z }
sources:
  - id: "aguena-2023"
    resource: "../sources/aguena-2023.md"
    title: "Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing"
    author: "human:aguena-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "crenshaw-2024"
    resource: "../sources/crenshaw-2024.md"
    title: "Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System"
    author: "human:crenshaw-john-franklin"
    last_modified: 2024-01-01T00:00:00Z
  - id: "ebina-2026"
    resource: "../sources/ebina-2026.md"
    title: "Probing baryonic feedback using fast radio bursts and galaxy surveys"
    author: "human:ebina-haruki"
    last_modified: 2026-01-01T00:00:00Z
  - id: "esteves-2023"
    resource: "../sources/esteves-2023.md"
    title: "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars"
    author: "human:esteves-johnny-h"
    last_modified: 2023-01-01T00:00:00Z
  - id: "fu-2026"
    resource: "../sources/fu-2026.md"
    title: "Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order"
    author: "human:fu-shenming"
    last_modified: 2026-01-01T00:00:00Z
  - id: "megias-homar-2024"
    resource: "../sources/megias-homar-2024.md"
    title: "The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom"
    author: "human:megias-homar-guillem"
    last_modified: 2024-01-01T00:00:00Z
  - id: "vitorelli-2026"
    resource: "../sources/vitorelli-2026.md"
    title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
    author: "human:vitorelli-andre-z"
    last_modified: 2026-01-01T00:00:00Z
---

# Vera C. Rubin Observatory / LSST

## Overview
The Vera C. Rubin Observatory / Legacy Survey of Space and Time (LSST) is an upcoming Stage IV wide-field optical imaging survey built around the 8.4m Simonyi Survey Telescope and the **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate)[^aguena-2023][^megias-homar-2024][^ebina-2026][^esteves-2023]. Designed as a modified Paul-Baker three-mirror anastigmat with a wide $3.5^\circ$ field of view (FoV), the observatory relies on an Active Optics System (AOS) to maintain high, uniform optical quality by correcting mirror surface and alignment perturbations across survey elevation sequences[^crenshaw-2024][^megias-homar-2024].

Scientifically, Rubin/LSST is a flagship Stage IV dark-energy and structure-growth facility alongside [Euclid](../entities/euclid.md) and the [Nancy Grace Roman Space Telescope](../entities/roman.md)[^ebina-2026]. Its high statistical precision in [Cosmic Shear](../concepts/cosmic-shear.md) and [Cluster Cosmology](../concepts/cluster-cosmology.md) drives ongoing development of fast forward-modeling pipelines, baryonic-feedback mitigation strategies, triaxial cluster weak-lensing models, and focal-plane sensor characterization[^aguena-2023][^ebina-2026][^fu-2026][^esteves-2023].

## Key Facts
- **Subtype:** survey / telescope[^aguena-2023][^megias-homar-2024]
- **Domain:** Optical wide-field cosmology, [Cosmic Shear](../concepts/cosmic-shear.md), and [Cluster Cosmology](../concepts/cluster-cosmology.md)[^ebina-2026][^aguena-2023]
- **Optical System:** 8.4m Simonyi Survey Telescope, modified Paul-Baker three-mirror anastigmat with a $3.5^\circ$ FoV, $f/1.23$ focal ratio, and $R_\text{inner}/R_\text{outer} = 0.61$[^crenshaw-2024][^megias-homar-2024]
- **Active Optics System (AOS):** 228 mirror actuators, 2 hexapods, and 4 corner curvature wavefront sensor (CWFS) pairs to control telescope and camera optical aberrations[^crenshaw-2024][^megias-homar-2024]
- **Focal Plane:** Instrumented with **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) 4k$\times$4k, $100\,\mu\text{m}$ CCDs (from e2v and ITL), characterized at the SLAC Beamline Optical Testbench (BOT) for sensor-induced photometric, centroid, and PSF anomalies[^esteves-2023]

## Relevance
Rubin/LSST motivates both instrumental calibration and cosmological modeling across recent precursor studies[^esteves-2023][^aguena-2023]:
- **Optical and Sensor Systematics:** AI-based wavefront estimation and optimal degree-of-freedom control for the AOS are simulated with **Batoid** (`entities/batoid`, candidate) and [GalSim](../entities/galsim.md) to preserve uniform PSF quality across the $3.5^\circ$ FoV[^crenshaw-2024][^megias-homar-2024]. Laboratory spot-projector tests on six **LSSTCam** (`entities/lsstcam`, candidate) CCDs (Run 3 with 1,600 dithered images on R22-S11 and R02-S02; Run 5 with 2,000 dithered images starting on R03-S12 using a 450 nm $49\times 49$ spot projector) directly measure [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md)[^esteves-2023].
- **Baryonic Feedback Mitigation:** Because Stage IV [Cosmic Shear](../concepts/cosmic-shear.md) precision makes LSST susceptible to [Baryonic Feedback](../concepts/baryonic-feedback.md) on the matter power spectrum, fast radio burst and galaxy survey cross-probes are being developed to constrain small-scale baryonic suppression[^ebina-2026].
- **Cluster Cosmology and Weak Lensing:** Rubin/LSST is a primary target for fast forward-modeling cluster counts and lensing pipelines integrated with [CosmoSIS](../entities/cosmosis.md)[^aguena-2023], individual-cluster Bayesian joint-fitting frameworks for $\Delta\Sigma(R)$ scaling relations[^vitorelli-2026], and weak-lensing models of cluster triaxiality beyond leading order—where unmodeled triaxiality introduces $\sim 20\,\%$ scatter—benchmarked on [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) and [WaZP](../entities/wazp.md) catalogs[^fu-2026][^vitorelli-2026].

## Related
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Focal-plane CCD camera for Rubin/LSST[^esteves-2023]
- **Batoid** (`entities/batoid`, candidate) — Optical raytracing software used to simulate the Rubin AOS[^crenshaw-2024][^megias-homar-2024]
- [GalSim](../entities/galsim.md) — Image simulation software used to model Rubin wavefront sensing and noise[^megias-homar-2024]
- [Euclid](../entities/euclid.md) — Concurrent Stage IV space-based cosmic shear mission[^ebina-2026]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Upcoming Stage IV space-based cosmic shear mission[^ebina-2026]
- [Dark Energy Survey (DES)](../entities/des.md) — Precursor wide-field optical imaging survey used to validate Rubin cluster-lensing pipelines[^aguena-2023][^fu-2026][^vitorelli-2026]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Wavefront and CCD focal-plane anomalies characterized for Rubin/LSST[^crenshaw-2024][^esteves-2023]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary Stage IV weak-lensing probe sensitive to baryonic feedback[^ebina-2026]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Forward-modeling and individual-cluster weak-lensing inference targeted at Rubin data[^aguena-2023][^fu-2026][^vitorelli-2026]

## Source History
- [ebina-2026](../sources/ebina-2026.md) — Identifies Rubin Observatory's LSST as a Stage IV cosmic shear survey vulnerable to baryonic-feedback biases on the matter power spectrum[^ebina-2026]
- [fu-2026](../sources/fu-2026.md) — Develops beyond-leading-order cluster triaxiality weak-lensing modeling in preparation for Rubin data[^fu-2026]
- [vitorelli-2026](../sources/vitorelli-2026.md) — Connects individual-cluster Bayesian $\Delta\Sigma(R)$ scaling-relation fitting to Rubin/LSST[^vitorelli-2026]
- [crenshaw-2024](../sources/crenshaw-2024.md) — Details the $3.5^\circ$ FoV, $f/1.23$ optical parameters, 228 actuators, 2 hexapods, 4 CWFS pairs, and AI wavefront estimation for the Rubin AOS[^crenshaw-2024]
- [megias-homar-2024](../sources/megias-homar-2024.md) — Characterizes the 8.4m modified Paul-Baker Simonyi Survey Telescope and optimal AOS aberration control over LSST elevation sequences[^megias-homar-2024]
- [aguena-2023](../sources/aguena-2023.md) — Motivates fast cluster-counts and lensing forward-modeling pipelines for Rubin/LSST[^aguena-2023]
- [esteves-2023](../sources/esteves-2023.md) — Measures photometry, centroid, and PSF sensor anomalies in **LSSTCam** (`entities/lsstcam`, candidate) CCDs at the SLAC BOT[^esteves-2023]

[^aguena-2023]: Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing. human:aguena-m. 2023.
[^crenshaw-2024]: Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System. human:crenshaw-john-franklin. 2024.
[^ebina-2026]: Probing baryonic feedback using fast radio bursts and galaxy surveys. human:ebina-haruki. 2026.
[^esteves-2023]: Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars. human:esteves-johnny-h. 2023.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. human:fu-shenming. 2026.
[^megias-homar-2024]: The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom. human:megias-homar-guillem. 2024.
[^vitorelli-2026]: Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test. human:vitorelli-andre-z. 2026.
