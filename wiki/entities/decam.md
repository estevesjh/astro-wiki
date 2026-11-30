---
type: Entity
title: "Dark Energy Camera (DECam)"
description: "A 3 deg^2 wide-field optical/near-infrared imaging camera on the 4 m Blanco Telescope at CTIO powering DES, DELVE, and DECADE."
tags: ["telescope", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:24Z }
sources:
  - id: "aguena-2021"
    resource: "../sources/aguena-2021.md"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2025d"
    resource: "../sources/anbajagane-2025d.md"
    title: "The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "drlica-wagner-2021"
    resource: "../sources/drlica-wagner-2021.md"
    title: "The DECam Local Volume Exploration Survey: Overview and First Data Release"
    author: "human:drlica-wagner-a"
    last_modified: 2021-01-01T00:00:00Z
  - id: "esteves-2023"
    resource: "../sources/esteves-2023.md"
    title: "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars"
    author: "human:esteves-johnny-h"
    last_modified: 2023-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
  - id: "schutt-2025"
    resource: "../sources/schutt-2025.md"
    title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
    author: "human:schutt-t"
    last_modified: 2025-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "zuntz-2018"
    resource: "../sources/zuntz-2018.md"
    title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
    author: "human:zuntz-j"
    last_modified: 2018-01-01T00:00:00Z
---

# Dark Energy Camera (DECam)

## Overview
The Dark Energy Camera (DECam) is a wide-field multi-band ($g, r, i, z$) imaging camera mounted on the 4 m Blanco Telescope at Cerro Tololo Inter-American Observatory (CTIO) in Chile, featuring a $3\text{ deg}^2$ field of view and a $27\text{ s}$ readout time.[^drlica-wagner-2021] It serves as the primary imaging instrument for the **Dark Energy Survey (DES)** (`entities/des`, candidate), acquiring multi-epoch $griz$ exposures across Science Verification, Year 1, Year 3, and Year 6 footprints for weak gravitational lensing and galaxy cluster cosmology.[^zuntz-2018][^rykoff-2016][^schutt-2025]

Beyond dedicated DES operations, combining new and public archival DECam exposures enables major wide-field community surveys in both Galactic hemispheres.[^drlica-wagner-2021][^anbajagane-2025b] In the southern sky, the **DECam Local Volume Exploration Survey (DELVE)** (`entities/delve`, candidate) pairs a 126-night Blanco/DECam program with archival DECam data to map faint Local Volume satellites and stellar streams across $\sim 5000\text{ deg}^2$ in DELVE DR1.[^drlica-wagner-2021] In the northern Galactic cap outside the DES footprint, the **Dark Energy Camera All Data Everywhere (DECADE)** (`entities/decade`, candidate) project amalgamates large survey programs and standard community DECam proposals into a $5,412\,\mathrm{deg}^2$ cosmic shear catalog of $107$ million galaxies.[^anbajagane-2025b][^anbajagane-2025d]

## Key Facts
- **Subtype:** telescope[^drlica-wagner-2021]
- **Domain:** Wide-field optical/near-infrared imaging, weak gravitational lensing, galaxy cluster finding, and Local Volume astrophysics[^drlica-wagner-2021][^zuntz-2018][^anbajagane-2025d]
- **Key Specifications:**
  - **Facility & Mount:** 4 m Blanco Telescope at Cerro Tololo Inter-American Observatory (CTIO), Chile.[^drlica-wagner-2021]
  - **Field of View & Readout:** $3\text{ deg}^2$ field of view with a $27\text{ s}$ readout time.[^drlica-wagner-2021]
  - **Bandpasses & Exposure Strategy:** Multi-band $g, r, i, z$ imaging; in **DES Year 1** (`entities/des-y1`, candidate), observations comprised up to $4 \times 90\text{ s}$ exposures per filter, while **DELVE** (`entities/delve`, candidate) uses $g, r, i, z$ for DELVE-WIDE, $g, r, i$ for DELVE-MC, and $g, i$ for DELVE-DEEP.[^drlica-wagner-2021][^zuntz-2018]
  - **Survey Footprints & Depths:** DES Y1 covers $1,500\text{--}1,511.13\text{ deg}^2$ down to an $r$-band limit of $M_{r,\mathrm{lim}} = 23.4$ and a median $10\sigma$ $i$-band completeness limit of $m_i = 22.7\ \mathrm{mag}$ (ranging from $22.27$ to $23.25\ \mathrm{mag}$).[^zuntz-2018][^aguena-2021] **DES Year 3** (`entities/des-y3`, candidate) spans $\sim 4100\ \mathrm{deg}^2$ of weak lensing shape coverage in the **SPT-SZ** (`entities/spt-sz`, candidate)/ACT overlap region.[^shin-2026] DECADE spans $5,412\text{ deg}^2$ with median $\mathrm{S/N} = 10$ ($2\arcsec$ aperture) limiting magnitudes of $r = 23.6$, $i = 23.2$, and $z = 22.6$, while DELVE DR1 aggregates $29,929$ exposures covering $\sim 5000\text{ deg}^2$ and $\sim 520$ million sources.[^anbajagane-2025b][^drlica-wagner-2021]

## Relevance
DECam imaging underpins the Stage-III weak lensing and optical cluster catalogs across this wiki.[^zuntz-2018][^anbajagane-2025d] In DES, DECam data support two independent Y1 weak lensing shape catalogs (`METACALIBRATION` with $34.8$ million galaxies in $riz$ and `IM3SHAPE` with $21.9$ million galaxies in $r$), Y3 weak-lensing mass calibration of $443$ **ACT DR5** (`entities/act-dr5`, candidate) Sunyaev–Zel'dovich clusters ($1 - b = 0.74^{+0.06}_{-0.05}$), and **redMaPPer cluster finder** (`entities/redmapper`, candidate) ($786$ clusters in DES SV) and **WaZP** (`entities/wazp`, candidate) ($60,547$ clusters in DES Y1A1) optical cluster samples.[^zuntz-2018][^shin-2026][^rykoff-2016][^aguena-2021]

In parallel, DECam PSF and CCD-level calibration has driven major methodological advances for cosmic shear.[^schutt-2025] In DES Y6, modeling CCD-level point-spread functions with `Piff` using **Gaia EDR3** (`entities/gaia-edr3`, candidate) and infrared star selection, linear stellar-color interpolation, and fourth-order moment diagnostics reduces $g$-band chromatic size residuals by roughly an order of magnitude and differential chromatic refraction shape residuals by $\sim 80\%$ in $g$ and $>90\%$ in $riz$, enabling $g$-band inclusion for photometric redshifts.[^schutt-2025] Moreover, DECADE demonstrates that applying the DES Y6 image processing pipeline, `Metacalibration`, and SOMPZ redshift calibration to spatially inhomogeneous community DECam exposures achieves $2\text{--}3\%$ precision on $S_8$ ($S_8 = 0.791^{+0.027}_{-0.032}$ alone; $S_8 = 0.791 \pm 0.023$ jointly with DES Y3 across $\approx 10{,}000\,\mathrm{deg}^2$), providing operational lessons for next-generation wide-field instruments such as the **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) on the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^anbajagane-2025b][^anbajagane-2025d][^schutt-2025][^esteves-2023]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — flagship southern-sky cosmological survey conducted on DECam[^zuntz-2018][^schutt-2025]
- **DES Year 1** (`entities/des-y1`, candidate) — early DES DECam release used for `METACALIBRATION`/`IM3SHAPE` shape catalogs and WaZP cluster finding[^zuntz-2018][^aguena-2021]
- **DES Year 3** (`entities/des-y3`, candidate) — DES DECam weak lensing dataset combined with DECADE and applied to ACT DR5 cluster mass calibration[^anbajagane-2025d][^shin-2026]
- **DECADE** (`entities/decade`, candidate) — $5,412\text{ deg}^2$ northern Galactic cap weak lensing survey assembled from archival and community DECam imaging[^anbajagane-2025b][^anbajagane-2025d]
- **DELVE** (`entities/delve`, candidate) — 126-night Blanco/DECam Local Volume survey combining new and archival DECam exposures[^drlica-wagner-2021]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster finder deployed on DES Science Verification imaging and cross-matched with WaZP in DES Y1[^rykoff-2016][^aguena-2021]
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — next-generation focal-plane camera for **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) motivating continued PSF and CCD-systematic modeling[^esteves-2023][^schutt-2025]
- **PSF, brighter-fatter effect, and focal-plane sensor systematics** (`concepts/psf-and-sensor-effects`, candidate) — chromatic PSF residuals, fourth-order moments, and CCD-level distortions critical for weak lensing[^schutt-2025][^esteves-2023]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — cluster detection and stacked weak-lensing mass calibration enabled by DECam imaging[^rykoff-2016][^aguena-2021][^shin-2026]

## Source History
- [shin-2026](../sources/shin-2026.md) — Used DES Year 3 weak-lensing shear data over $\sim 4100\ \mathrm{deg}^2$ to calibrate the hydrostatic mass bias of 443 ACT DR5 SZ clusters.[^shin-2026]
- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Derived $\Lambda$CDM and $w$CDM cosmic shear constraints from $107$ million galaxies across $5,412\,\mathrm{deg}^2$ of inhomogeneous DECam imaging in DECADE and its $\approx 10{,}000\,\mathrm{deg}^2$ combination with DES Y3.[^anbajagane-2025d]
- [anbajagane-2025b](../sources/anbajagane-2025b.md) — Calibrated four tomographic photometric redshift bins for the $5,412\,\mathrm{deg}^2$ DECADE DECam weak lensing sample using SOMPZ, Balrog, and clustering redshifts.[^anbajagane-2025b]
- [schutt-2025](../sources/schutt-2025.md) — Developed DES Year 6 CCD-level `Piff` PSF modeling with Gaia EDR3/IR star selection, linear color interpolation, and fourth-order moment diagnostics, enabling $g$-band inclusion.[^schutt-2025]
- [esteves-2023](../sources/esteves-2023.md) — Characterized laboratory focal-plane CCD sensor distortions (tree-rings, support-frame imprints, mid-line breaks) in $100\,\mu\text{m}$ thick back-illuminated LSSTCam sensors using artificial star grids.[^esteves-2023]
- [drlica-wagner-2021](../sources/drlica-wagner-2021.md) — Documented Blanco/DECam instrument specs ($3\text{ deg}^2$ FoV, $27\text{ s}$ readout) and DELVE DR1 ($29,929$ exposures, $\sim 520$ million sources over $\sim 5000\text{ deg}^2$).[^drlica-wagner-2021]
- [aguena-2021](../sources/aguena-2021.md) — Applied the WaZP cluster finder to $49,927,783$ galaxies over $1,511.13\ \mathrm{deg}^2$ of DES Y1A1 data, detecting $60,547$ clusters.[^aguena-2021]
- [zuntz-2018](../sources/zuntz-2018.md) — Built and validated the DES Y1 `METACALIBRATION` ($34.8$ million objects) and `IM3SHAPE` ($21.9$ million objects) weak lensing shape catalogs from $1500\text{ deg}^2$ of $griz$ DECam imaging.[^zuntz-2018]
- [rykoff-2016](../sources/rykoff-2016.md) — Applied redMaPPer v6.3 to $148\,\mathrm{deg}^2$ of DES Science Verification imaging to deliver a locally volume-limited catalog of $786$ clusters ($\lambda > 20$, $0.2 < z < 0.9$).[^rykoff-2016]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^anbajagane-2025b]: The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample. Anbajagane, D. 2025.
[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. Anbajagane, D. 2025.
[^drlica-wagner-2021]: The DECam Local Volume Exploration Survey: Overview and First Data Release. Drlica-Wagner, A. 2021.
[^esteves-2023]: Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars. Esteves, Johnny H. 2023.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. Rykoff, E. S. 2016.
[^schutt-2025]: Dark Energy Survey Year 6 Results: Point-Spread Function Modeling. Schutt, T. 2025.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. Shin, T. 2026.
[^zuntz-2018]: Dark Energy Survey Year 1 results: weak lensing shape catalogues. Zuntz, J. 2018.
