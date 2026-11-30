---
type: Relationship
title: "DES Y6 Extends DES Y3 Cosmic Shear and 3x2pt"
description: "DES Year 6 doubles the cosmic shear signal-to-noise ratio over DES Year 3 and extends the 3x2pt pipeline with deeper six-year imaging, Metadetection on cell-based coadds, griz redshift calibration to i < 24.7, and full multi-probe dark energy constraints."
tags: ["relationship", "extends"]
relation: "extends"
between: ["entities/des-y6", "entities/des-y3"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:26Z }
sources:
  - id: "bechtol-2026"
    resource: "../sources/bechtol-2026.md"
    title: "Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology"
    author: "human:bechtol-k"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026b"
    resource: "../sources/des-2026b.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Cosmic Shear"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026c"
    resource: "../sources/des-2026c.md"
    title: "Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "giannini-2026"
    resource: "../sources/giannini-2026.md"
    title: "Dark Energy Survey Year 6 results: Galaxy-galaxy lensing"
    author: "human:giannini-g"
    last_modified: 2026-01-01T00:00:00Z
  - id: "yamamoto-2025"
    resource: "../sources/yamamoto-2025.md"
    title: "Dark Energy Survey Year 6 results: cell-based coadds and METADETECTION weak lensing shape catalogue"
    author: "human:yamamoto-m"
    last_modified: 2025-01-01T00:00:00Z
  - id: "yin-2025"
    resource: "../sources/yin-2025.md"
    title: "Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies"
    author: "human:yin-b"
    last_modified: 2025-01-01T00:00:00Z
---

# DES Y6 Extends DES Y3 Cosmic Shear and 3x2pt

## Summary
[DES Year 6](../entities/des-y6.md) (Y6) represents the legacy culmination of the six-year [Dark Energy Survey (DES)](../entities/des.md) observational program, extending the predecessor [DES Year 3](../entities/des-y3.md) (Y3) [Cosmic Shear](../concepts/cosmic-shear.md) and $3\times2\mathrm{pt}$ analyses in imaging depth, catalog size, systematic calibration, and multi-probe cosmological reach.[^bechtol-2026][^des-2026a][^des-2026b][^des-2026c] Built from DES Data Release 2 (DR2) across nearly $5000\,\mathrm{deg}^2$ of [DECam](../entities/decam.md) $grizY$ imaging, Y6 expands the weak-lensing source sample by roughly $1.5\times$ relative to Y3 and doubles the cosmic shear signal-to-noise ratio ($S/N$).[^bechtol-2026][^des-2026b][^giannini-2026]

Beyond higher statistical precision, Y6 introduces a broad methodological overhaul relative to Y3: replacing [Metacalibration](../entities/metacalibration.md) with cell-based image coaddition and **Metadetection** (`entities/metadetection`, candidate), upgrading chromatic PSF and astrometric modeling, extending $griz$ tomographic [Photometric Redshifts](../concepts/photometric-redshifts.md) to $i < 24.7$, refining the [MagLim++](../entities/maglim.md) lens sample, and uniting $3\times2\mathrm{pt}$ with Type Ia supernovae and angular [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) within a single survey.[^des-2026a][^des-2026c][^giannini-2026][^yamamoto-2025][^yin-2025]

## Key Differences
Although both releases share the core DES $3\times2\mathrm{pt}$ framework combining cosmic shear, [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md), and galaxy clustering, Y6 systematically extends Y3 across data products, calibration pipelines, and cosmological modeling:[^des-2026a][^giannini-2026][^yamamoto-2025][^yin-2025]

- **Photometric and survey-property foundation:** The Y6 Gold catalog extends Y3's `mangle`-to-[HEALPix](../entities/healpix.md) survey-property map conventions using **HEALSparse** (`entities/healsparse`, candidate) and **decasu** (`entities/decasu`, candidate), while adding **XGBoost** (`entities/xgboost`, candidate) star-galaxy classification and **MaxiMask** (`entities/maximask`, candidate) cirrus mapping across nearly $5000\,\mathrm{deg}^2$.[^bechtol-2026]
- **Shear estimation and coaddition:** Y6 replaces Y3 [Metacalibration](../entities/metacalibration.md) with the first observational application of cell-based image coaddition paired with **Metadetection** (`entities/metadetection`, candidate) to self-calibrate detection and blending biases, supported by color-dependent **Piff** (`entities/piff`, candidate) PSF models and **Pixmappy** (`entities/pixmappy`, candidate) astrometry incorporating tree rings and chromatic distortions.[^des-2026a][^yamamoto-2025]
- **Source redshift calibration:** Whereas Y3 SOMPZ was restricted to $i < 23.5$ in $riz$ bands and used `Hyperrank`, Y6 incorporates $g$-band photometry, pushes the faint limit to $i < 24.7$ with **SOMF** (`entities/somf`, candidate), adds **COSMOS2020** (`entities/cosmos2020`, candidate) and **PAUS** (`entities/paus`, candidate) to deep-field calibration, and combines SOMPZ with **eBOSS** (`entities/eboss`, candidate) clustering redshifts, blending corrections, and cosmology-sensitive mode projection.[^yin-2025]
- **Lens sample, modeling, and sampling:** Y6 uses [MagLim++](../entities/maglim.md) ($\sim 9$ million galaxies in 6 tomographic bins over $0.2 < z < 1.2$, excluding bin 2 in baseline) with NIR star-galaxy separation and SOM-based contamination removal, [Balrog](../entities/balrog.md) source injection across $100\%$ of the DES-wide footprint, **HMCode2020** (`entities/hmcode2020`, candidate) ($\Theta_{\rm AGN} = 7.7$) with [BAHAMAS](../entities/bahamas.md)-calibrated scale cuts, and [Nautilus](../entities/nautilus.md) nested sampling replacing [PolyChord](../entities/polychord.md).[^des-2026a][^des-2026c][^giannini-2026]

## Evidence
- **Catalog depth and footprint expansion:** The Y6 weak-lensing shape catalog contains 151,922,791 $riz$-detected galaxies over $4422\,\mathrm{deg}^2$ ($n_{\rm eff} = 8.22\,\mathrm{galaxies\,arcmin}^{-2}$, $\sigma_{\rm e} = 0.29$), while the final tomographic cosmic shear and GGL analyses use 139,662,173 galaxies over $4031\,\mathrm{deg}^2$ ($8.29\,\mathrm{galaxies/arcmin}^2$, $50\%$ complete at $i = 24.0\,\mathrm{mag}$), representing a $\sim 1.5\times$ increase in source catalog size over [DES Year 3](../entities/des-y3.md).[^des-2026b][^giannini-2026][^yamamoto-2025][^yin-2025]
- **Doubled cosmic shear precision:** Measuring real-space cosmic shear across $\theta \in [2.5', 250']$ in four tomographic bins extending beyond $z = 1.2$ ($\langle z \rangle = [0.414, 0.538, 0.846, 1.157]$), Y6 doubles the cosmic shear $S/N$ relative to Y3 and constrains flat $\Lambda$CDM to $S_8 = 0.798^{+0.014}_{-0.015}$ (NLA) and $0.783^{+0.019}_{-0.015}$ (TATT).[^des-2026b][^yin-2025]
- **Record Stage-III GGL precision:** Combining [MagLim++](../entities/maglim.md) lenses with **Metadetection** (`entities/metadetection`, candidate) sources yields a total galaxy-galaxy lensing signal-to-noise ratio of 173 over $4031\,\mathrm{deg}^2$, the highest-precision GGL measurement from any Stage III survey.[^giannini-2026]
- **Full multi-probe dark energy extension:** Uniting Y6 $3\times2\mathrm{pt}$ ($\sim 4,300\,\mathrm{deg}^2$) with DES-SN5YR ($\sim 1,500$ SNe Ia) and Y6 angular BAO ($z_{\mathrm{eff}} = 0.85$, $\sim 16$ million galaxies) yields the first single-survey growth-plus-geometry constraint on dynamical dark energy at $2.2\sigma$ alone and $3.0\sigma$ combined with **DESI DR2** (`entities/desi-dr2`, candidate) BAO and primary CMB ([Planck](../entities/planck.md) PR4, **ACT DR6** (`entities/act-dr6`, candidate), [SPT-3G](../entities/spt-3g.md) DR1).[^des-2026c]

## Tradeoffs / Physical Mechanism
Extending [DES Year 3](../entities/des-y3.md) to deeper six-year imaging ($i < 24.7$) increases galaxy blending, faint-end color-dependent PSF sensitivity, and high-redshift photo-$z$ uncertainty, requiring algorithmic advances rather than simple catalog scaling.[^yamamoto-2025][^yin-2025] Cell-based coaddition preserves well-defined local PSF properties for **Metadetection** (`entities/metadetection`, candidate) to self-calibrate detection and blending biases, while chromatic **Piff** (`entities/piff`, candidate) PSF modeling enables reliable $g$-band photometry in the SOMPZ redshift calibration.[^yamamoto-2025][^yin-2025] Simultaneously, tighter statistical errors in Y6 heighten sensitivity to nonlinear [Baryonic Feedback](../concepts/baryonic-feedback.md) and lens-sample contamination, motivating [BAHAMAS](../entities/bahamas.md)-calibrated **HMCode2020** (`entities/hmcode2020`, candidate) scale cuts, $100\%$-footprint [Balrog](../entities/balrog.md) magnification/selection calibration, and excluding [MagLim++](../entities/maglim.md) bin 2 in the baseline $3\times2\mathrm{pt}$ analysis.[^des-2026a][^des-2026c][^giannini-2026]

## Related
- [DES Year 6](../entities/des-y6.md) — Legacy six-year DES release implementing the extended $3\times2\mathrm{pt}$, cosmic shear, GGL, and multi-probe analyses.
- [DES Year 3](../entities/des-y3.md) — Predecessor three-year DES release serving as the baseline for depth, SNR, PSF, photo-$z$, and $3\times2\mathrm{pt}$ comparisons.
- [Dark Energy Survey (DES)](../entities/des.md) — Host Stage-III imaging survey program.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Two-point weak-lensing observable whose $S/N$ doubles from Y3 to Y6.
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Lens-source cross-correlation reaching $\mathrm{SNR} = 173$ in Y6.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift calibration extended to $griz$ and $i < 24.7$ in Y6.
- [Metacalibration](../entities/metacalibration.md) — Y3 shear-calibration pipeline replaced in Y6 by **Metadetection** (`entities/metadetection`, candidate).
- [MagLim++](../entities/maglim.md) — Upgraded Y6 magnitude-limited lens galaxy sample.

## Source History
- [yamamoto-2025](../sources/yamamoto-2025.md) — Delivered the Y6 cell-based coadd and **Metadetection** (`entities/metadetection`, candidate) shape catalog of 151.9M galaxies, benchmarking depth, PSF, and image-simulation gains against Y3.
- [yin-2025](../sources/yin-2025.md) — Extended Y3 SOMPZ redshift calibration to $griz$ and $i < 24.7$ with **SOMF** (`entities/somf`, candidate), **eBOSS** (`entities/eboss`, candidate) clustering redshifts, and mode projection.
- [bechtol-2026](../sources/bechtol-2026.md) — Released the Y6 Gold photometric dataset and survey property maps extending Y3 conventions across nearly $5000\,\mathrm{deg}^2$.
- [giannini-2026](../sources/giannini-2026.md) — Measured Y6 galaxy-galaxy lensing at $\mathrm{SNR} = 173$ using [MagLim++](../entities/maglim.md) and **Metadetection** (`entities/metadetection`, candidate), noting the $\sim 1.5\times$ source increase over Y3.
- [des-2026b](../sources/des-2026b.md) — Presented the Y6 cosmic shear cosmology analysis, demonstrating doubled $S/N$ over Y3 and constraining $S_8$.
- [des-2026a](../sources/des-2026a.md) — Presented the flagship Y6 $3\times2\mathrm{pt}$ analysis, benchmarking SNR, modeling, sampling, and constraining-power gains against Y3.
- [des-2026c](../sources/des-2026c.md) — Extended Y6 $3\times2\mathrm{pt}$ into a single-survey multi-probe dynamical dark energy analysis combining growth with DES-SN5YR and DES Y6 BAO.

[^bechtol-2026]: Dark Energy Survey Year 6 Results: Photometric Dataset for Cosmology. human:bechtol-k. 2026.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. human:des-collaboration. 2026.
[^des-2026b]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Cosmic Shear. human:des-collaboration. 2026.
[^des-2026c]: Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey. human:des-collaboration. 2026.
[^giannini-2026]: Dark Energy Survey Year 6 results: Galaxy-galaxy lensing. human:giannini-g. 2026.
[^yamamoto-2025]: Dark Energy Survey Year 6 results: cell-based coadds and METADETECTION weak lensing shape catalogue. human:yamamoto-m. 2025.
[^yin-2025]: Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies. human:yin-b. 2025.
