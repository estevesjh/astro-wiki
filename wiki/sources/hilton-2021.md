---
type: Source
title: "The Atacama Cosmology Telescope: A Catalog of &gt;4000 Sunyaev-Zel’dovich Galaxy Clusters"
description: "Presents the ACT DR5 catalog of over 4000 optically confirmed Sunyaev-Zel'dovich galaxy clusters detected at 98 and 150 GHz with AdvACT, along with redshift, mass, and multiple-system classifications."
tags: ["cluster-cosmology", "sz-catalog", "multiwavelength"]
aliases: ["2021ApJS..253....3H", "2009.11043"]
bibcode: "2021ApJS..253....3H"
arxiv: "2009.11043"
doi: "10.3847/1538-4365/abd023"
year: 2021
first_author: "Hilton, M."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJS..253....3H"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJS..253....3H"
    title: "The Atacama Cosmology Telescope: A Catalog of &gt;4000 Sunyaev-Zel’dovich Galaxy Clusters"
    author: "human:hilton"
    last_modified: "2021-01-01T00:00:00Z"
---

# Hilton (2021): The Atacama Cosmology Telescope: A Catalog of &gt;4000 Sunyaev-Zel’dovich Galaxy Clusters

## Summary
This paper presents the first galaxy cluster catalog derived from 98 and 150 GHz observations with the upgraded AdvACT receiver on the [Atacama Cosmology Telescope (ACT)](../entities/act.md) (ACT DR5 maps).[^raw] Containing $> 4000$ optically confirmed Sunyaev-Zel'dovich (SZ) galaxy clusters with redshift and mass estimates, it is the largest SZ-selected cluster catalog at the time of publication and is more than 22 times larger than the previous ACT cluster catalog.[^raw]

Optical follow-up and confirmation across the survey footprint rely on deep and wide imaging surveys including the [Dark Energy Survey (DES)](../entities/des.md) ([DES Year 3](../entities/des-y3.md)), [DECaLS](../entities/decals.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md) (HSC S19A), [Kilo-Degree Survey (KiDS)](../entities/kids.md) (KiDS DR4), and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md).[^raw] Cluster masses ($M_{\rm 500c}$) and the survey completeness limit are derived assuming an X-ray-calibrated SZ-signal–mass relation, and the authors also catalog systems of multiple SZ sources (pairs, triples, and a quadruple system) spanning $0.04 < z < 1.2$.[^raw] The cluster and source detection package (`nemo`) developed for this work is designed to scale to next-generation multi-frequency millimeter-wave maps such as those from the [Simons Observatory](../entities/simons-observatory.md).[^raw]

## Key Claims & Measurements
- **Catalog size:** $> 4000$ optically confirmed SZ-selected galaxy clusters detected in 98 and 150 GHz AdvACT observations, more than $22\times$ larger than the previous ACT cluster catalog.[^raw]
- **Confirmation completeness:** In regions overlapping with [DES Year 3](../entities/des-y3.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md) S19A, and [Kilo-Degree Survey (KiDS)](../entities/kids.md) DR4, $95\text{--}98\%$ of candidates detected with $\mathrm{SNR}_{2.4} > 6$ are confirmed as clusters.[^raw]
- **Completeness threshold:** The 90% completeness limit of the survey is evaluated for $\mathrm{SNR}_{2.4} > 5$ in terms of $M_{\rm 500c}$ assuming an X-ray-calibrated SZ-signal–mass relation.[^raw]
- **Multiple-SZ systems:** The catalog identifies 144 pairs, 15 triples, and 1 quadruple system across $0.04 < z < 1.2$ (median $z = 0.42$), with an average maximum projected separation between components of $5.8\text{ Mpc}$.[^raw]
- **Notable superclusters and mergers:** ACT DR5 detects all three components of the $z = 0.9$ RCS2 supercluster (`ACT-CL J2319.7+0030/J2319.8+0038/J2320.0+0033`), as well as candidate pre- or post-merger systems such as `ACT-CL J1233.9+1511/J1234.2+1515` at $z = 0.29$ (projected separation $8.1\text{ Mpc}$ for `ACT-CL J0000.7+0225/J2359.5+0208` at $z = 0.43$, and $3.3\text{--}7.0\text{ Mpc}$ for other listed pairs).[^raw]

## Key Equations & Formalism
- No explicit display equations appear in the provided text excerpt; mass estimation and the 90% completeness limit at $\mathrm{SNR}_{2.4} > 5$ are formulated using an X-ray-calibrated scaling relation between the SZ signal and $M_{\rm 500c}$ (Arnaud et al. 2010).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{SNR}_{2.4}$ | Matched-filter SZ detection signal-to-noise ratio at $2.4'$ scale | dimensionless |
| $M_{\rm 500c}$ | Cluster mass within a sphere of mean density $500\,\rho_{\rm crit}(z)$ | $10^{14}\,M_{\sun}$ |
| $z$ | Cluster redshift (spectroscopic or photometric) | dimensionless |
| $\nu$ | Millimeter-wave observing frequency ($98$, $150$) | $\mathrm{GHz}$ |
| $M_{\sun}$ | Solar mass | mass unit |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — 98 and 150 GHz AdvACT DR5 millimeter-wave maps used for SZ cluster detection.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — optical imaging for cluster confirmation and redshift estimation.[^raw]
- [DECaLS](../entities/decals.md) — optical imaging from the Legacy Surveys (with BASS, MzLS, and [WISE / NEOWISE](../entities/wise.md)) used for optical confirmation.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — HSC-SSP S19A deep optical imaging from the [Subaru Telescope](../entities/subaru.md) for cluster confirmation.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — KiDS DR4 optical imaging for cluster confirmation.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical imaging and spectroscopy for cluster confirmation.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — wide-field optical survey imaging referenced in acknowledgments.[^raw]
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — cosmology library used in the analysis pipeline.[^raw]
- `nemo` — open-source cluster and source detection package developed for this catalog and future [Simons Observatory](../entities/simons-observatory.md) maps (`AstroPy` and `Pixell` also used).[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — primary SZ survey instrument (AdvACT).
- [Dark Energy Survey (DES)](../entities/des.md) — optical follow-up survey.
- [DES Year 3](../entities/des-y3.md) — optical dataset yielding $95\text{--}98\%$ confirmation at $\mathrm{SNR}_{2.4} > 6$.
- [DECaLS](../entities/decals.md) — optical Legacy Surveys dataset.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — optical follow-up survey (S19A).
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — optical follow-up survey (DR4).
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical follow-up survey.
- [Pan-STARRS1](../entities/pan-starrs.md) — optical survey acknowledged.
- [WISE / NEOWISE](../entities/wise.md) — infrared data products used in Legacy Surveys.
- [Subaru Telescope](../entities/subaru.md) — telescope hosting HSC.
- [DESI](../entities/desi.md) — spectroscopic survey whose imaging footprint is supported by Legacy Surveys.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — software stack acknowledged.
- [Simons Observatory](../entities/simons-observatory.md) — next-generation mm-wave experiment targeted by `nemo`.
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — software dependency.

## Concepts Covered
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray-calibrated SZ-signal–mass relation and optical confirmation of SZ-selected clusters.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — mass scale relies on an X-ray-calibrated SZ–mass relation (Arnaud et al. 2010).
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — photometric redshifts used and flagged in the catalog (with larger uncertainties than spectroscopic redshifts) for optical follow-up and multiple-system identification.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — wide-area SZ cluster catalog construction and completeness characterization.

## Limitations & Caveats
- **X-ray mass calibration assumption:** Cluster mass estimates ($M_{\rm 500c}$) and the 90% completeness limit assume an X-ray-calibrated SZ-signal–mass relation.[^raw]
- **Photometric redshift uncertainties:** Multiple-SZ systems identified with photometric redshifts are explicitly flagged in the catalog because their redshift uncertainties are much larger than spectroscopic redshift errors.[^raw]
- **Duplicate membership in pair/triple lists:** Some clusters belong to more than one listed multiple-SZ system (e.g., a triple system may also have its constituent pairs listed separately).[^raw]
- **Truncated source text:** Exact numerical values encoded in LaTeX macros (total search area, exact confirmed count beyond $> 4000$, median/min/max redshift of the full sample, $z > 1$ count, and newly discovered cluster count) were not expanded in the provided excerpt.[^raw]

## Key Figures
- `CatalogView1-crop.pdf` — overview visualization of the ACT DR5 cluster catalog.[^raw]
- `ACT-CL_J1233p9+1511_and_J1234p2+1515.jpg` — multi-component SZ system `ACT-CL J1233.9+1511/J1234.2+1515` at $z = 0.29$ (candidate pre- or post-merger).[^raw]
- `ACT-CL_J1407p0+1048.jpg` — cutout image of `ACT-CL J1407.0+1048`.[^raw]
- `ACT-CL_J1420p5+0027_and_J1421p0+0022.jpg` — cutout image of the pair `ACT-CL J1420.5+0027` and `ACT-CL J1421.0+0022`.[^raw]
- `ACT-CL_J2319p7+0030_and_J2319p8+0038_and_J2320p0+0033.jpg` — all three components of the $z = 0.9$ RCS2 supercluster (`ACT-CL J2319.7+0030/J2319.8+0038/J2320.0+0033`).[^raw]
- `DECALS_J02156.jpg`, `DECALS_J03101.jpg`, `DECALS_J04416.jpg`, `DECALS_J09214.jpg`, `DECALS_J10236.jpg`, `DECALS_J1137.jpg`, `DECALS_J14187.jpg` — DECaLS optical cutouts of selected ACT clusters.[^raw]
- `DECaLS_WISE_J00039.jpg`, `DECaLS_WISE_J04473.jpg`, `DECaLS_WISE_J09302.jpg` — combined DECaLS and WISE cutouts of selected ACT clusters.[^raw]

[^raw]: Hilton, M. (2021). "The Atacama Cosmology Telescope: A Catalog of &gt;4000 Sunyaev-Zel’dovich Galaxy Clusters." 2021ApJS..253....3H.
