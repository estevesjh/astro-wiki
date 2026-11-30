---
type: Entity
title: "James Webb Space Telescope (JWST)"
description: "Space-based observatory referenced across wide-field cosmology surveys as a spectroscopic and characterization follow-up facility for high-redshift quasars, galaxies, and galaxy clusters."
tags: ["telescope", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:58Z }
sources:
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
  - id: "euclid-2019"
    resource: "../sources/euclid-2019.md"
    title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
    author: "human:euclid-collaboration"
    last_modified: 2019-01-01T00:00:00Z
  - id: "laureijs-2011"
    resource: "../sources/laureijs-2011.md"
    title: "Euclid Definition Study Report"
    author: "human:laureijs-r"
    last_modified: 2011-01-01T00:00:00Z
  - id: "lsst-2009"
    resource: "../sources/lsst-2009.md"
    title: "LSST Science Book, Version 2.0"
    author: "human:lsst-science-collaboration"
    last_modified: 2009-01-01T00:00:00Z
---

# James Webb Space Telescope (JWST)

## Overview
The James Webb Space Telescope (JWST) appears in wide-field optical and near-infrared cosmology survey plans as a targeted follow-up observatory rather than a wide-area cosmological survey instrument.[^laureijs-2011][^lsst-2009] Across pre-launch and mission-planning literature for **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), **Euclid** (`entities/euclid`, candidate), and the **Wide-Field Infrared Survey Telescope (WFIRST / Roman)** (`entities/roman-wfirst`, candidate), JWST is positioned to provide detailed follow-up observations of rare high-redshift sources and distant galaxy clusters discovered over large sky areas.[^lsst-2009][^laureijs-2011][^euclid-2019][^eifler-2021]

Specifically, wide-field photometric surveys rely on JWST to obtain follow-up spectroscopy of $z$-band dropout quasars at $z \sim 7$,[^lsst-2009] observe $z > 6$ and $z > 8$ legacy candidates identified in deep survey fields,[^laureijs-2011] and characterize the physical properties of high-redshift galaxy clusters needed to refine mock selection models.[^euclid-2019]

## Key Facts
- **Subtype:** telescope
- **Domain:** cosmology, extragalactic astronomy[^eifler-2021][^euclid-2019][^laureijs-2011][^lsst-2009]
- **Key Specifications:** Referenced in the supporting survey-planning literature as a space-based spectroscopic and characterization follow-up facility complementing wide-area optical/near-infrared surveys; detailed instrumental parameters are not specified in the cited sources.[^laureijs-2011][^lsst-2009][^euclid-2019]

## Relevance
JWST serves as a critical bridge between wide-field discovery surveys and detailed physical characterization of the high-redshift Universe:[^laureijs-2011][^euclid-2019][^lsst-2009]
- **High-redshift quasar follow-up:** **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) uses its $y$-band filter to select $z$-band dropout quasars ($(S/N)_y > 5$ and $(S/N)_z \le 2$) out to $z \sim 7.5$ down to $\approx 10^{45}\ \mathrm{erg\,s^{-1}}$, relying on JWST as a planned spectroscopic follow-up facility for $z \sim 7$ candidates.[^lsst-2009]
- **Deep-survey legacy follow-up:** The **Euclid** (`entities/euclid`, candidate) Deep Survey ($40\,\mathrm{deg}^2$, reaching two magnitudes deeper than its $15,000\,\mathrm{deg}^2$ wide survey) is forecast to yield thousands of $z > 6$ objects and tens of $z > 8$ candidates for follow-up with JWST and **E-ELT** (`entities/e-elt`, candidate).[^laureijs-2011]
- **High-redshift galaxy cluster characterization:** In **Euclid** (`entities/euclid`, candidate) cluster-finding benchmarks (forecasting $>10^5$ clusters down to $10^{13.5}\,\mathrm{M}_\odot$ and up to $z = 2$), uncertainties in distant cluster space densities, structural profiles, and star formation rates limit absolute mock performance estimates, and JWST is expected to characterize these high-redshift cluster properties.[^euclid-2019]
- **Stage 4 survey landscape:** Multi-probe cosmology forecasts for **Wide-Field Infrared Survey Telescope (WFIRST / Roman)** (`entities/roman-wfirst`, candidate) reference JWST alongside contemporary and upcoming space and ground-based missions in the Stage 4 survey landscape.[^eifler-2021]

## Related
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — Wide-field six-band optical survey whose $z \sim 7$ $z$-band dropout quasar candidates are planned targets for JWST spectroscopic follow-up.[^lsst-2009]
- **Euclid** (`entities/euclid`, candidate) — Wide and deep optical/near-infrared survey generating $z > 6$ and $z > 8$ deep-survey targets and high-redshift galaxy clusters for JWST follow-up and characterization.[^laureijs-2011][^euclid-2019]
- **E-ELT** (`entities/e-elt`, candidate) — Ground-based follow-up facility paired with JWST for targeting Euclid Deep Survey $z > 6$ and $z > 8$ candidates.[^laureijs-2011]
- **Wide-Field Infrared Survey Telescope (WFIRST / Roman)** (`entities/roman-wfirst`, candidate) — Near-infrared space cosmology mission situating JWST within the broader Stage 4 multi-probe survey landscape.[^eifler-2021]
- **Optical cluster selection bias** (`concepts/optical-selection-bias`, candidate) — Selection-function modeling at high redshift benefits from JWST characterization of distant cluster properties.[^euclid-2019]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — Relies on calibrated high-redshift cluster properties and selection functions in wide optical/NIR surveys.[^euclid-2019]

## Source History
- [eifler-2021](../sources/eifler-2021.md) — Mentions JWST among contemporary and upcoming missions in the Stage 4 cosmology survey landscape alongside Roman, Euclid, LSST, and Spitzer.[^eifler-2021]
- [euclid-2019](../sources/euclid-2019.md) — Identifies JWST as a future facility expected to characterize the physical properties of high-redshift galaxy clusters.[^euclid-2019]
- [laureijs-2011](../sources/laureijs-2011.md) — Lists JWST alongside E-ELT as follow-up observatories for $z > 6$ and $z > 8$ candidates discovered in the Euclid Deep Survey.[^laureijs-2011]
- [lsst-2009](../sources/lsst-2009.md) — Identifies JWST as the planned spectroscopic follow-up facility for LSST $z \sim 7$ $z$-band dropout quasars.[^lsst-2009]

[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Eifler, Tim. 2021.
[^euclid-2019]: Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection. Euclid Collaboration. 2019.
[^laureijs-2011]: Euclid Definition Study Report. Laureijs, R. 2011.
[^lsst-2009]: LSST Science Book, Version 2.0. LSST Science Collaboration. 2009.
