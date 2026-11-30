---
type: Source
title: "H I Depletion Begins Well Beyond the Virial Radius: A FAST Stacking Study of 36 Galaxy Clusters to 5 × R<SUB>200</SUB>"
description: "Spectral stacking of FASHI H I data and DESI/SGA redshifts for 36 AXES-SDSS galaxy clusters at z < 0.07 reveals H I depletion beginning out to 5 R200 and persisting at fixed g - r color."
tags: ["galaxy-clusters", "hi-stacking", "galaxy-quenching"]
aliases: ["2026ApJ..1009...29C", "2607.25800"]
bibcode: "2026ApJ..1009...29C"
arxiv: "2607.25800"
doi: "10.3847/1538-4357/ae928e"
year: 2026
first_author: "Cheng, Cheng"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026ApJ..1009...29C"
sources:
  - id: "raw"
    resource: "../../raw/2026ApJ..1009...29C"
    title: "H I Depletion Begins Well Beyond the Virial Radius: A FAST Stacking Study of 36 Galaxy Clusters to 5 × R<SUB>200</SUB>"
    author: "human:cheng"
    last_modified: "2026-01-01T00:00:00Z"
---

# Cheng (2026): H I Depletion Begins Well Beyond the Virial Radius: A FAST Stacking Study of 36 Galaxy Clusters to 5 × R<SUB>200</SUB>

## Summary
This paper investigates the neutral atomic hydrogen ($\mathrm{H\,I}$) content of galaxies in and around 36 local galaxy clusters at $z < 0.07$ out to a projected cluster-centric radius of $5\,R_{200}$ by combining the FAST All Sky $\mathrm{H\,I}$ Survey (FASHI) with spectroscopic redshifts primarily from DESI DR1 and supplemented by the Siena Galaxy Atlas 2020 (SGA).[^raw] The cluster sample is drawn from the X-ray-selected AXES-SDSS catalog (combining extended and non-overlapping compact systems) and spans halo masses $\log(M_{200}/M_\odot) \approx 14.30$–$15.10$.[^raw] Using spectral stacking to probe below individual detection limits down to stellar masses $M_* \sim 10^9\,M_\odot$, the authors trace average $\mathrm{H\,I}$ masses ($M_{\rm HI}$) and $\mathrm{H\,I}$-to-stellar mass ratios ($M_{\rm HI}/M_*$) across cluster environments.[^raw]

The study finds a steady radial decline in both $M_{\rm HI}$ and $M_{\rm HI}/M_*$ from the cluster outskirts inward to the core, dropping by $\sim 0.5\;\mathrm{dex}$ on average, and identifies $\sim 2\,R_{200}$ as a critical transition radius matched by eROSITA X-ray stacking of the hot intracluster medium.[^raw] Crucially, $M_{\rm HI}/M_*$ remains depressed relative to field galaxies even at $5\,R_{200}$, and this $\sim 0.5\;\mathrm{dex}$ deficit persists at fixed $g - r$ color—even among the bluest star-forming cluster members—demonstrating that cold gas depletion and pre-processing in infalling groups and filaments precede optical transformation and core infall.[^raw]

## Key Claims & Measurements
- **Sample size and redshift/mass range:** 36 AXES-SDSS galaxy clusters at $z < 0.07$ ($z_{\rm spec} = 0.0212$ to $0.0699$) with $\log(M_{200}/M_\odot)$ ranging from $14.3011$ to $15.1043$ and $R_{200}$ from $1.18\;\mathrm{Mpc}$ to $2.20\;\mathrm{Mpc}$.[^raw]
- **Survey depth and coverage:** FASHI covers $\sim 4000\;\mathrm{deg}^2$ at $\sim 0.5\;\mathrm{mJy\,beam^{-1}}$ ($3'$ beam at $1.5\;\mathrm{GHz}$), detecting $>40{,}000$ $\mathrm{H\,I}$ targets out to $z = 0.08$ and reaching $M_{\rm HI} \sim 10^8\,M_\odot$ at $z = 0.01$; DESI DR1 covers $\sim 9000\;\mathrm{deg}^2$ ($\mathrm{Dec} > -23.5^\circ$) to $r \sim 20\;\mathrm{AB\,mag}$, corresponding to stellar-mass completeness limits of $M_* \sim 10^{9.5}\,M_\odot$ at $z \sim 0.07$ and $M_* \sim 10^8\,M_\odot$ at $z \sim 0.02$.[^raw]
- **Radial $\mathrm{H\,I}$ depletion:** Both $M_{\rm HI}$ and $M_{\rm HI}/M_*$ decrease steadily from the outskirts toward the cluster center, dropping by $\sim 0.5\;\mathrm{dex}$ on average, with $M_{\rm HI}/M_*$ remaining lower than field galaxies even at $5\,R_{200}$.[^raw]
- **Transition radius:** Both FASHI $\mathrm{H\,I}$ depletion and eROSITA X-ray stacking of hot gas identify $\sim 2\,R_{200}$ as a critical transition radius where infalling galaxies encounter dense intracluster medium capable of stripping gas.[^raw]
- **Color-split $\mathrm{H\,I}$ deficiency:** Splitting the sample by $g - r$ color shows that cluster galaxies have $\sim 0.5\;\mathrm{dex}$ lower $M_{\rm HI}/M_*$ than field galaxies across all color bins, including the bluest star-forming members.[^raw]
- **Dynamical state:** Dividing clusters into relaxed and disturbed systems yields no statistically significant difference in $M_{\rm HI}$, though disturbed clusters show a weak trend toward higher $M_{\rm HI}$ and $M_{\rm HI}/M_*$ at inner radii.[^raw]
- **Global $M_{\rm HI}$–$M_{\rm halo}$ relation:** Total stacked $\mathrm{H\,I}$ masses within clusters and their outskirts agree broadly with TNG-Cluster cosmological simulation predictions, with observed $M_{\rm HI}$ systematically higher than simulations by up to $\sim 0.3\;\mathrm{dex}$ across a wide halo mass range.[^raw]

## Key Equations & Formalism
- **Phase-space pre-selection cut** (with member galaxies further refined in the phase-space diagram; massive galaxies flagged at $\log(M_*/M_\odot) > 11$):
  $$|z_{\rm spec} - z_{\rm cluster}| \cdot c < 3000~\mathrm{km\,s^{-1}}, \quad R \leq 5\,R_{200}$$
  where $z_{\rm spec}$ is galaxy spectroscopic redshift, $z_{\rm cluster}$ is the cluster redshift, $c$ is the speed of light, and $R$ is the projected cluster-centric separation.[^raw]
- **Adopted flat $\Lambda$CDM cosmology** (with all magnitudes in the AB system):
  $$H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad \Omega_{\rm M} = 0.3, \quad \Omega_\Lambda = 0.7$$
  used for distances, $R_{200}$, and $M_{200}$ conversions (note: the middle sections of the paper containing the spectral stacking flux-to-mass equations were truncated in the provided source excerpt).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm HI}$ | Neutral atomic hydrogen ($\mathrm{H\,I}$) mass | $M_\odot$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $M_{\rm HI}/M_*$ | $\mathrm{H\,I}$-to-stellar mass ratio | dimensionless |
| $R_{200}$ | Cluster virial radius | Mpc or arcmin |
| $M_{200}$ | Cluster halo mass within $R_{200}$ | $M_\odot$ (tabulated as $\log(M_{200}/M_\odot)$) |
| $M_{\rm halo}$ | Host dark matter halo mass | $M_\odot$ |
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $z_{\rm cluster}$ | Cluster systemic redshift | dimensionless |
| $g - r$ | Optical color index | AB mag |
| $H_0$ | Hubble constant | $70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_{\rm M}$ | Present-day matter density parameter | $0.3$ |
| $\Omega_\Lambda$ | Dark energy density parameter | $0.7$ |

## Data, Mocks & Tools Used
- **FASHI** (`entities/fashi`, candidate) / **FAST** (`entities/fast`, candidate) — blind $21\;\mathrm{cm}$ $\mathrm{H\,I}$ survey providing spectra for stacking out to $5\,R_{200}$.[^raw]
- [DESI](../entities/desi.md) — DR1 spectroscopic redshift catalog ($r \sim 20\;\mathrm{AB\,mag}$) used to identify cluster member galaxies.[^raw]
- **Siena Galaxy Atlas 2020 (SGA)** (`entities/sga`, candidate) — archival spectroscopic redshift supplement for bright galaxies and BCGs missing from DESI DR1.[^raw]
- **AXES-SDSS** (`entities/axes-sdss`, candidate) — parent X-ray-selected galaxy cluster catalog built from [ROSAT](../entities/rosat.md) RASS and [SDSS](../entities/sdss.md).[^raw]
- [eROSITA](../entities/erosita.md) — X-ray stacking comparison tracing extended hot gas to $\sim 2\,R_{200}$.[^raw]
- [IllustrisTNG](../entities/illustristng.md) / **TNG-Cluster** (`entities/tng-cluster`, candidate) — cosmological simulation benchmark for the $M_{\rm HI}$–$M_{\rm halo}$ relation.[^raw]
- [Astropy](../entities/astropy.md) and **HISS** (`entities/hiss`, candidate) — Python software used for analysis and $\mathrm{H\,I}$ spectral stacking.[^raw]

## Entities Mentioned
- **FAST** (`entities/fast`, candidate) / **FASHI** (`entities/fashi`, candidate) — Five-hundred-meter Aperture Spherical radio Telescope and its all-sky $\mathrm{H\,I}$ survey.[^raw]
- [DESI](../entities/desi.md) — Dark Energy Spectroscopic Instrument DR1.[^raw]
- **AXES-SDSS** (`entities/axes-sdss`, candidate) — All-sky X-ray Extended Sources - SDSS cluster catalog.[^raw]
- [ROSAT](../entities/rosat.md) — ROSAT All-Sky Survey (RASS) X-ray data underlying AXES.[^raw]
- [SDSS](../entities/sdss.md) — Optical imaging/spectroscopy used in AXES-SDSS and earlier group studies.[^raw]
- **Siena Galaxy Atlas 2020 (SGA)** (`entities/sga`, candidate) — Bright-galaxy spectroscopic compilation.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey used for hot-gas stacking comparison.[^raw]
- [IllustrisTNG](../entities/illustristng.md) / **TNG-Cluster** (`entities/tng-cluster`, candidate) — Cosmological magnetohydrodynamic simulation suite.[^raw]
- [Astropy](../entities/astropy.md) — Core astronomy Python library.[^raw]
- **HISS** (`entities/hiss`, candidate) — $\mathrm{H\,I}$ spectral stacking package.[^raw]
- [DECaLS](../entities/decals.md) and [WISE](../entities/wise.md) — Legacy Imaging Surveys (DECaLS, BASS, MzLS) and NEOWISE cited in acknowledgments.[^raw]
- **Arecibo** (`entities/arecibo`, candidate), **ASKAP** (`entities/askap`, candidate), **WSRT** (`entities/wsrt`, candidate), **MeerKAT** (`entities/meerkat`, candidate) — Literature and future $\mathrm{H\,I}$ cluster facilities discussed.[^raw]

## Concepts Covered
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Suppression of star formation and cold gas depletion in cluster cores and outskirts.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — ICM stripping of $\mathrm{H\,I}$ gas inside $R_{200}$ and beginning around $\sim 2\,R_{200}$.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cluster galaxies whose redshifts are supplemented via SGA.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Early-type galaxy dominance and cold-gas deficiency in dense cluster environments.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Stellar mass completeness limits ($M_* \sim 10^8$–$10^{9.5}\,M_\odot$) and distributions across radial bins.[^raw]
- **H I Spectral Stacking** (`concepts/hi-spectral-stacking`, candidate) — Co-adding $21\;\mathrm{cm}$ spectra at known spectroscopic redshifts to measure average $M_{\rm HI}$ below individual detection limits.[^raw]
- **Pre-Processing in Cluster Outskirts** (`concepts/cluster-pre-processing`, candidate) — Gas stripping and quenching in infalling groups and filaments out to $5\,R_{200}$ prior to cluster infall.[^raw]

## Limitations & Caveats
- **Magnitude-dependent spectroscopic incompleteness:** DESI DR1 ($r \sim 20\;\mathrm{AB\,mag}$) is incomplete below $M_* \sim 10^{9.5}\,M_\odot$ at $z \sim 0.07$ and $M_* \sim 10^8\,M_\odot$ at $z \sim 0.02$, though the stellar mass distributions across $R/R_{200}$ bins are broadly similar.[^raw]
- **Fiber collisions in cluster cores:** DESI focal-plane fiber collisions preferentially miss quenched, low-mass, $\mathrm{H\,I}$-poor satellites at $R \lesssim 0.5\,R_{200}$, which would bias stacked $M_{\rm HI}$ slightly upward at small radii and make the measured $\mathrm{H\,I}$ deficiency conservative.[^raw]
- **Beam blending with incomplete spectroscopy:** Combining the $3'$ FAST beam ($6'$ extraction aperture) with incomplete DESI redshifts can attribute $\mathrm{H\,I}$ flux from nearby uncatalogued galaxies to a catalogued member, potentially overestimating per-galaxy $\langle M_{\rm HI}\rangle$.[^raw]
- **Bright-galaxy incompleteness in DESI DR1:** Bright cluster galaxies and BCGs are often missing from DESI DR1 and must be supplemented with archival redshifts from SGA.[^raw]

## Key Figures
- `12349_C_SGA.pdf`, `15574_E_SGA.pdf`, `17458_E_SGA.pdf`, `20316_E_SGA.pdf`, `2416_E_SGA.pdf`, `2723_C_SGA.pdf` — R.A.–Decl. spatial distributions of DESI+SGA galaxies, phase-space-selected members, $1\times R_{200}$ circles, and massive galaxies ($\log(M_*/M_\odot) > 11$) for clusters in Appendix Figure A-1.[^raw]
- `13894_C_SGA.pdf`, `1484_C_SGA.pdf`, `20685_C_SGA.pdf`, `2236_C_SGA.pdf`, `2383_C_SGA.pdf`, `2496_E_SGA.pdf`, `3220_E_SGA.pdf` — Same R.A.–Decl. member and massive-galaxy spatial distributions for clusters in Appendix Figure A-2.[^raw]
- `25593_C_SGA.pdf`, `3307_C_SGA.pdf` — Same R.A.–Decl. member and massive-galaxy spatial distributions for clusters in Appendix Figure A-3.[^raw]

[^raw]: Cheng, Cheng (2026). "H I Depletion Begins Well Beyond the Virial Radius: A FAST Stacking Study of 36 Galaxy Clusters to 5 × R<SUB>200</SUB>." 2026ApJ..1009...29C.
