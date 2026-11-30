---
type: Entity
title: "Vera C. Rubin Observatory / LSST"
description: "An 8.4-meter wide-field Stage IV optical imaging facility conducting the 10-year Legacy Survey of Space and Time (LSST) for cosmic shear and galaxy cluster cosmology."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:58Z }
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
  - id: "sheldon-2023"
    resource: "../sources/sheldon-2023.md"
    title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
    author: "human:sheldon-erin-s"
    last_modified: 2023-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# Vera C. Rubin Observatory / LSST

## Overview
The Vera C. Rubin Observatory's Simonyi Survey Telescope is an 8.4m modified Paul-Baker three-mirror anastigmat with a $3.5^\circ$ field of view (FoV), designed to conduct the 10-year Legacy Survey of Space and Time (LSST)[^megias-homar-2024]. As a Stage IV dark energy and [Cosmic Shear](../concepts/cosmic-shear.md) survey alongside [Euclid](../entities/euclid.md) and the [Nancy Grace Roman Space Telescope](../entities/roman.md), LSST will deliver wide-field optical imaging for weak gravitational lensing and galaxy cluster cosmology[^aguena-2023][^ebina-2026][^sheldon-2023].

To achieve seeing-limited image quality across its $3.5^\circ$ FoV, the observatory relies on an Active Optics System (AOS) that keeps telescope and camera optical aberrations below $0.4\ \mathrm{arcsec}$[^megias-homar-2024]. The AOS updates mirror surface and alignment perturbations every 36 seconds within a 12-second inference-and-correction window using curvature wavefront sensors (CWFSs) at the four corners of the focal plane, which record $\pm 1.5\text{ mm}$ intra- and extra-focal stellar images ("donuts") to infer annular Zernike coefficients (Noll indices 4–22)[^crenshaw-2024][^megias-homar-2024]. Imaging is captured by the **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate), whose focal plane has undergone laboratory characterization at SLAC for sensor-induced photometric, centroid, and point-spread function (PSF) anomalies[^esteves-2023], and data processing is supported by the LSST Science Pipelines[^sheldon-2023].

## Key Facts
- **Subtype:** survey / telescope[^megias-homar-2024]
- **Domain:** cosmology, weak gravitational lensing, and cluster abundance[^aguena-2023][^ebina-2026]
- **Key Specifications:** 8.4m modified Paul-Baker three-mirror anastigmat (Simonyi Survey Telescope) with a $3.5^\circ$ FoV, $< 0.4\ \mathrm{arcsec}$ optical aberration requirement, and a 10-year survey duration[^megias-homar-2024]
- **Active Optics System:** Four corner CWFSs using $\pm 1.5\text{ mm}$ out-of-focus CCD pairs to correct mirror surface and alignment every 36 seconds (12-second inference-and-correction window)[^crenshaw-2024][^megias-homar-2024]
- **Focal Plane & Calibration:** Equipped with **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate), where $1^{\prime\prime}$ corresponds to $\sim 5\text{ pixels}$ and sensor-induced PSF/centroid effects are calibrated via Bench for Optical Testing (BOT) artificial-star grids[^esteves-2023]
- **Shear Accuracy Requirement:** Stage IV weak-lensing shear measurements require accuracy at the $0.1\%$ level in the presence of galaxy blending and detector artifacts[^sheldon-2023]

## Relevance
Rubin Observatory / LSST drives stringent instrumental, algorithmic, and theoretical requirements across weak lensing and [Cluster Cosmology](../concepts/cluster-cosmology.md)[^aguena-2023][^ebina-2026][^sheldon-2023]:
- **Shear Calibration and Sensor Systematics:** Achieving $0.1\%$ shear accuracy amid galaxy blending and detector artifacts motivates tailoring `metadetection` (`mdet`) directly to the LSST Science Pipelines[^sheldon-2023] and characterizing sensor-induced PSF, photometry, and centroid anomalies in **LSSTCam** (`entities/lsstcam`, candidate)[^esteves-2023].
- **Baryonic Feedback Sensitivity:** High statistical precision in Stage IV [Cosmic Shear](../concepts/cosmic-shear.md) makes Rubin LSST sensitive to small-scale matter power suppression from [Baryonic Feedback](../concepts/baryonic-feedback.md), motivating external ionized-gas probes such as Fast Radio Burst dispersion measures[^ebina-2026].
- **Cluster Forward Modeling and Triaxiality:** Inferring cosmology from LSST cluster counts and weak lensing requires fast forward-modeling likelihood pipelines capable of $\sim 10^6$ MCMC evaluations[^aguena-2023], synthetic wide-field mocks such as [Cardinal](../entities/cardinal.md) (extending to $z = 2.35$ and $m_r = 27$ over a quarter sky)[^to-2024a], and modeling halo triaxiality beyond leading order to mitigate $\sim 20\,\%$ individual mass scatter, percent-level bias, and [Optical Selection Bias](../concepts/optical-selection-bias.md)[^fu-2026].

## Related
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — focal-plane instrument characterized for sensor-induced PSF, photometry, and centroid anomalies[^esteves-2023]
- [Cardinal](../entities/cardinal.md) — mock galaxy catalog built to support wide-field surveys including Rubin LSST[^to-2024a]
- [Dark Energy Survey (DES)](../entities/des.md) — Stage III precursor whose cluster modeling and triaxiality studies inform Rubin preparations[^aguena-2023][^fu-2026]
- [Euclid](../entities/euclid.md) — contemporaneous Stage IV cosmic shear survey sharing sensitivity to baryonic feedback[^ebina-2026]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — contemporaneous Stage IV cosmic shear survey[^ebina-2026]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary Stage IV weak-lensing cosmological probe[^ebina-2026][^sheldon-2023]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — galaxy cluster counts and weak-lensing mass calibration probe[^aguena-2023][^fu-2026]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — active-optics wavefront control and LSSTCam focal-plane sensor anomalies[^crenshaw-2024][^esteves-2023][^megias-homar-2024]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — small-scale matter power systematic for Stage IV cosmic shear[^ebina-2026]

## Source History
- [ebina-2026](../sources/ebina-2026.md) — highlights Rubin LSST's Stage IV cosmic shear susceptibility to baryonic feedback and the need for external ionized-gas constraints[^ebina-2026]
- [fu-2026](../sources/fu-2026.md) — prepares beyond-leading-order weak-lensing cluster triaxiality modeling for Rubin data using DES Y3 benchmarks[^fu-2026]
- [crenshaw-2024](../sources/crenshaw-2024.md) — develops AI wavefront estimation from corner CWFS "donuts" for the Rubin Active Optics System[^crenshaw-2024]
- [megias-homar-2024](../sources/megias-homar-2024.md) — details the Simonyi Survey Telescope optics and optimal AOS control to maintain $< 0.4\ \mathrm{arcsec}$ aberration across the 10-year LSST survey[^megias-homar-2024]
- [to-2024a](../sources/to-2024a.md) — introduces the [Cardinal](../entities/cardinal.md) mock catalogs supporting DES, DESI, and Rubin LSST[^to-2024a]
- [aguena-2023](../sources/aguena-2023.md) — motivates fast cluster-count and weak-lensing forward-modeling pipelines for DES and Rubin LSST[^aguena-2023]
- [esteves-2023](../sources/esteves-2023.md) — characterizes sensor-induced photometry, centroid, and PSF anomalies in the **LSSTCam** (`entities/lsstcam`, candidate) focal plane at SLAC[^esteves-2023]
- [sheldon-2023](../sources/sheldon-2023.md) — implements `metadetection` (`mdet`) within the LSST Science Pipelines to meet $0.1\%$ shear accuracy requirements[^sheldon-2023]

[^aguena-2023]: Building an Efficient Cluster Cosmology Software Package for Modeling Cluster Counts and Lensing. human:aguena-m. 2023.
[^crenshaw-2024]: Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System. human:crenshaw-john-franklin. 2024.
[^ebina-2026]: Probing baryonic feedback using fast radio bursts and galaxy surveys. human:ebina-haruki. 2026.
[^esteves-2023]: Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars. human:esteves-johnny-h. 2023.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. human:fu-shenming. 2026.
[^megias-homar-2024]: The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom. human:megias-homar-guillem. 2024.
[^sheldon-2023]: Metadetection Weak Lensing for the Vera C. Rubin Observatory. human:sheldon-erin-s. 2023.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. human:to-chun-hao. 2024.
