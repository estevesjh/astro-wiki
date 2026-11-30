---
type: Relationship
title: "DESI Clustering Cross-Correlated with DES Y3 Weak Lensing"
description: "DESI-DR1 spectroscopic BGS and LRG lens catalogues are cross-correlated with DES-Y3 weak lensing shear over an 851.3 deg^2 footprint overlap in joint 3x2-pt cosmological analyses."
tags: ["relationship", "cross-correlates"]
relation: "cross-correlates"
between: ["entities/desi", "entities/des-y3"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:26Z }
sources:
  - id: "porredon-2026"
    resource: "../sources/porredon-2026.md"
    title: "DESI-DR1 3 × 2 -pt analysis: consistent cosmology across weak lensing surveys"
    author: "human:porredon-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "semenaite-2026"
    resource: "../sources/semenaite-2026.md"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite-a"
    last_modified: 2026-01-01T00:00:00Z
---

# DESI Clustering Cross-Correlated with DES Y3 Weak Lensing

## Summary
Spectroscopic galaxy clustering from the Dark Energy Spectroscopic Instrument Data Release 1 ([DESI](../entities/desi.md)) is cross-correlated with weak gravitational lensing shear from the Dark Energy Survey Year 3 ([DES-Y3](../entities/des-y3.md)) over an overlapping sky area of $851.3\,\mathrm{deg}^2$ (reported as $851\,\mathrm{deg}^2$ in configuration-space fits).[^porredon-2026][^semenaite-2026] In these joint $3\times2$-pt analyses, [DESI](../entities/desi.md) Bright Galaxy Survey (BGS) and Luminous Red Galaxy (LRG) samples serve as foreground lenses for tangential shear [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) ($\gamma_t(\theta)$) around [DESI](../entities/desi.md) galaxies using [DES-Y3](../entities/des-y3.md) source shapes, combined with [DES-Y3](../entities/des-y3.md) [Cosmic Shear](../concepts/cosmic-shear.md) ($\xi_{\pm}(\theta)$) and [DESI](../entities/desi.md) galaxy clustering.[^porredon-2026][^semenaite-2026]

Two complementary analyses implement this cross-correlation alongside [KiDS](../entities/kids.md)-1000 and [HSC-Y3](../entities/hsc-y3.md) weak lensing datasets: a projected-clustering $3\times2$-pt analysis measuring $w_{\rm p}(r_{\rm p})$ that yields mutually consistent $S_8$ constraints across weak lensing surveys,[^porredon-2026] and a configuration-space $\text{shear}\times\text{RSD}$ analysis combining $\xi_{\pm}(\theta)$ and $\gamma_t(\theta)$ with full-shape clustering multipoles.[^semenaite-2026]

## Key Differences
While both studies cross-correlate the same [DESI](../entities/desi.md)-DR1 lens parent catalogue (13.1M galaxies) and [DES-Y3](../entities/des-y3.md) shear catalogue ($4{,}143\,\mathrm{deg}^2$, $>10^8$ objects, $5.6\,\mathrm{arcmin}^{-2}$, $\sigma_e = 0.26$, four tomographic bins $[0.00, 0.36, 0.63, 0.89, 2.00]$),[^porredon-2026][^semenaite-2026] they differ in their clustering observable and lens binning:

- **Projected Clustering vs. Full-Shape Multipoles:** The unified $3\times2$-pt analysis pairs [DES-Y3](../entities/des-y3.md) $\xi_{\pm}(\theta)$ and $\gamma_{\rm t}(\theta)$ with projected galaxy clustering $w_{\rm p}(r_{\rm p})$,[^porredon-2026] whereas the configuration-space $\text{shear}\times\text{RSD}$ analysis pairs $\xi_{\pm}(\theta)$ and $\gamma_t(\theta)$ with full-shape correlation function multipoles measured using **pycorr** (`entities/pycorr`, candidate) and [Corrfunc](../entities/corrfunc.md).[^semenaite-2026]
- **Lens Sample Definitions:** The projected-clustering study uses BGS lenses in $0.1 < z < 0.4$ (split into $0.1\text{--}0.2$, $0.2\text{--}0.3$, and $0.3\text{--}0.4$ with luminosity cuts) and LRG lenses in $0.4 < z < 0.8$ (split into $0.4\text{--}0.6$ and $0.6\text{--}0.8$),[^porredon-2026] whereas the full-shape analysis uses [DESI](../entities/desi.md)-DR1 Key Project BGS ($0.1 < z < 0.4$, $M_r < -21.5$) and LRG ($0.4 < z < 1.1$ in three bins) lens catalogues.[^semenaite-2026]

## Evidence
- **Footprint Overlap:** [DES-Y3](../entities/des-y3.md) overlaps [DESI](../entities/desi.md)-DR1 over $851.3\,\mathrm{deg}^2$, providing the shared sky region for measuring the galaxy-shear cross-correlation $\gamma_t(\theta)$.[^porredon-2026][^semenaite-2026]
- **Angular and Tomographic Data Vectors:** In the configuration-space $\text{shear}\times\text{RSD}$ analysis, [DES-Y3](../entities/des-y3.md) cosmic shear $\xi_{\pm}(\theta)$ is measured in 20 bins over $2.5 < \theta < 250'$ across four tomographic bins, and tangential shear $\gamma_t(\theta)$ around [DESI](../entities/desi.md) lenses is measured with [TreeCorr](../entities/treecorr.md) in 15 logarithmic bins over $0.3 < \theta < 300\,\mathrm{arcmin}$.[^semenaite-2026]
- **Shear Calibration:** The [DES-Y3](../entities/des-y3.md) source catalogue uses the self-calibrating [metacalibration](../entities/metacalibration.md) shear measurement pipeline and revised tomographic bin assignments.[^porredon-2026]
- **Pipeline Validation:** The joint configuration-space pipeline is validated on **Abacus** (`entities/abacus`, candidate) lightcone mocks matched to [DESI](../entities/desi.md) and the weak lensing survey properties.[^semenaite-2026]
- **Cosmological Consistency:** Combining [DESI](../entities/desi.md)-DR1 projected clustering with [DES-Y3](../entities/des-y3.md), [KiDS](../entities/kids.md)-1000, and [HSC-Y3](../entities/hsc-y3.md) weak lensing under a unified $3\times2$-pt framework yields mutually consistent $S_8$ constraints across the surveys.[^porredon-2026]

## Tradeoffs / Physical Mechanism
- **Shared Spectroscopic Lenses Across Imaging Surveys:** Using [DESI](../entities/desi.md)-DR1 BGS and LRG galaxies as a common spectroscopic foreground lens sample enables direct $3\times2$-pt comparisons across [DES-Y3](../entities/des-y3.md), [KiDS](../entities/kids.md)-1000, and [HSC-Y3](../entities/hsc-y3.md) under a unified framework, rather than relying on separate photometric lens catalogues.[^porredon-2026][^semenaite-2026]
- **Footprint vs. Depth Tradeoff:** Compared with [KiDS](../entities/kids.md)-1000 ($446.8\,\mathrm{deg}^2$ overlap, $6.2\,\mathrm{arcmin}^{-2}$) and [HSC-Y3](../entities/hsc-y3.md) ($434\,\mathrm{deg}^2$ total, $19.9\,\mathrm{arcmin}^{-2}$, nearly complete overlap), [DES-Y3](../entities/des-y3.md) contributes the largest overlapping area with [DESI](../entities/desi.md)-DR1 ($851.3\,\mathrm{deg}^2$) at a lower source number density ($5.6\,\mathrm{arcmin}^{-2}$).[^porredon-2026][^semenaite-2026]
- **Mock-Matched Validation:** Accurate joint fitting of [DESI](../entities/desi.md) clustering with [DES-Y3](../entities/des-y3.md) lensing in configuration space requires validating the pipeline on **Abacus** (`entities/abacus`, candidate) lightcone mocks tailored to the properties of both [DESI](../entities/desi.md) and the weak lensing surveys.[^semenaite-2026]

## Related
- [DESI](../entities/desi.md) — Spectroscopic survey providing DR1 BGS and LRG foreground lens catalogues
- [DES-Y3](../entities/des-y3.md) — Stage-III weak lensing survey providing source shapes and cosmic shear measurements
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Tangential shear $\gamma_t(\theta)$ cross-correlating DESI lenses and DES-Y3 sources
- [Cosmic Shear](../concepts/cosmic-shear.md) — Auto-correlation $\xi_{\pm}(\theta)$ of DES-Y3 source shapes included in the $3\times2$-pt vector
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Full-shape clustering multipoles combined with lensing in the $\text{shear}\times\text{RSD}$ fit
- [S8 Tension](../concepts/s8-tension.md) — Cosmological consistency context evaluated across DES-Y3, KiDS-1000, HSC-Y3, and [Planck](../entities/planck.md)
- [metacalibration](../entities/metacalibration.md) — Shear calibration pipeline for the DES-Y3 source catalogue
- [TreeCorr](../entities/treecorr.md) — Code used to measure tangential shear $\gamma_t(\theta)$

## Source History
- [porredon-2026](../sources/porredon-2026.md) — Unified $3\times2$-pt analysis combining DESI-DR1 projected clustering $w_{\rm p}(r_{\rm p})$ with DES-Y3, KiDS-1000, and HSC-Y3 weak lensing
- [semenaite-2026](../sources/semenaite-2026.md) — Joint configuration-space $\text{shear}\times\text{RSD}$ $3\times2$-pt fits combining DESI-DR1 full-shape clustering multipoles with DES-Y3, KiDS-1000, and HSC-Y3 weak lensing

[^porredon-2026]: DESI-DR1 3 × 2 -pt analysis: consistent cosmology across weak lensing surveys. human:porredon-a. 2026.
[^semenaite-2026]: Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space. human:semenaite-a. 2026.
