---
type: Source
title: "The SPTpol Extended Cluster Survey"
description: "Presents the SPTpol Extended Cluster Survey SZ-selected galaxy cluster catalog, radio contamination tests, and multiwavelength mass-richness and miscentering comparisons with Planck PSZ2 and DES Year 3 redMaPPer."
tags: ["cluster-cosmology", "sz-clusters", "multiwavelength-calibration"]
aliases: ["2020ApJS..247...25B", "1910.04121"]
bibcode: "2020ApJS..247...25B"
arxiv: "1910.04121"
doi: "10.3847/1538-4365/ab6993"
year: 2020
first_author: "Bleem, L. E."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJS..247...25B"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJS..247...25B"
    title: "The SPTpol Extended Cluster Survey"
    author: "human:bleem"
    last_modified: "2020-01-01T00:00:00Z"
---

# Bleem (2020): The SPTpol Extended Cluster Survey

## Summary
This paper presents the galaxy cluster catalog from the [SPTpol](../entities/sptpol.md) Extended Cluster Survey, combining Sunyaev-Zel'dovich (SZ) detections with optical follow-up imaging—including the Magellan/PISCO imager—to confirm massive clusters across redshift and mass.[^raw] Approximately two-thirds of the confirmed clusters are reported for the first time in this work, and cluster masses are estimated from a $\xi$-mass scaling relation calibrated by fitting the observed SZ cluster density at $\xi > 5$ and $z > 0.25$ to a fixed spatially flat $\Lambda$CDM cosmology.[^raw]

The authors assess radio-source contamination using 1.4 GHz NVSS observations and perform multiwavelength cross-identifications combining this survey and [SPT-SZ](../entities/spt-sz.md) with the [Planck](../entities/planck.md) PSZ2 catalog and the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) catalog.[^raw] Together with [SPT-SZ](../entities/spt-sz.md) and the SPTpol 100d survey, this catalog brings the total number of SZ-detected clusters reported by the South Pole Telescope to more than 1,000.[^raw]

## Key Claims & Measurements
- Approximately two-thirds of the confirmed clusters in the catalog are first reported in this work, with additional confirmed systems at $4 < \xi < 5$ from incomplete follow-up and unambiguous strong gravitational lensing identified in a subset of systems.[^raw]
- The cluster sample has a median redshift of $z = 0.49$, includes $20$ clusters at $z > 1$, and has a median mass of $M_{500c} \sim 4.4 \times 10^{14}\, M_\odot\, h^{-1}$ inferred from the $\xi$-mass scaling relation at $\xi > 5$ and $z > 0.25$ in a fixed spatially flat $\Lambda$CDM cosmology.[^raw]
- Using 1.4 GHz NVSS data, the median radio contamination is $0.05$ in units of SZ detection significance $\xi$ ($\sim 1\%$ of the SZ signal at $\xi = 5$); only $\sim 5\%$ of $\xi > 5$ candidates (and $< 4\%$ of confirmed clusters at $\xi \gtrsim 4$) have predicted radio contamination $> 10\%$ of the SZ signal.[^raw]
- Combined SPTpol Extended Cluster Survey and [SPT-SZ](../entities/spt-sz.md) catalogs contain the majority of [Planck](../entities/planck.md) PSZ2 clusters at $z > 0.25$ within the SPT footprint and show general agreement with previous *Planck*-versus-SPT mass comparisons.[^raw]
- Matching SPT candidates ($\xi > 4.5$, false association probability $< 5\%$) with the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) volume-limited catalog at $z > 0.25$ reveals a significant tail of large SZ-to-central-galaxy offsets not seen in earlier smaller samples.[^raw]
- The SPT-derived optical richness-mass ($\lambda$-$M$) relation intersects previous weak-lensing-based relations at $\lambda = 60$ but prefers a $28\%$ shallower slope, a difference significant at the $4.0\sigma$ level under the assumed fixed cosmology.[^raw]
- Combined with [SPT-SZ](../entities/spt-sz.md) and SPTpol 100d, the total number of SPT SZ-detected clusters exceeds $1{,}000$.[^raw]

## Key Equations & Formalism
- *Note:* The available excerpt omits the main body derivations; no explicit display equations appear in the provided text. The formalism described in the excerpt centers on:
  - The SZ detection significance-to-mass ($\xi$-$M_{500c}$) scaling relation fitted to the cluster number density at $\xi > 5$ and $z > 0.25$ in a fixed spatially flat $\Lambda$CDM cosmology.[^raw]
  - The optical richness-mass ($\lambda$-$M$) scaling relation constrained via SZ-derived cluster masses and compared against weak-lensing calibrations at $\lambda = 60$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | SZ cluster detection significance | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $M_{500c}$ | Spherical overdensity mass within $R_{500c}$ | $M_\odot\, h^{-1}$ |
| $\lambda$ | Optical cluster richness (redMaPPer) | dimensionless |
| $\Lambda\mathrm{CDM}$ | Spatially flat cosmological constant + cold dark matter model | — |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $M_\odot$ | Solar mass | mass unit |

## Data, Mocks & Tools Used
- [SPTpol](../entities/sptpol.md) — SZ millimeter-wave survey observations used to detect the cluster sample.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Combined with the SPTpol Extended Cluster Survey for multiwavelength cross-matching against *Planck* PSZ2 and DES Y3 redMaPPer.[^raw]
- [DECam](../entities/decam.md) / [DES Year 3](../entities/des-y3.md) — Optical imaging and Year 3 [redMaPPer](../entities/redmapper.md) cluster catalog used for cross-identification, miscentering, and richness-mass studies.[^raw]
- [Planck](../entities/planck.md) — PSZ2 SZ cluster catalog used for footprint completeness and mass consistency checks.[^raw]
- **NVSS** (`entities/nvss`, candidate) — 1.4 GHz radio survey used to estimate radio contamination of the SZ signal.[^raw]
- **Magellan/PISCO** (`entities/pisco`, candidate), **Magellan/LDSS3C** (`entities/ldss3c`, candidate), **Magellan/FourStar** (`entities/fourstar`, candidate), [Hubble Space Telescope (HST)](../entities/hst.md) (WFC3), [Spitzer](../entities/spitzer.md) (IRAC), and **AAT (2dF+AAOmega)** (`entities/aat`, candidate) — Follow-up optical, infrared, and spectroscopic facilities acknowledged for cluster confirmation and redshifts.[^raw]

## Entities Mentioned
- [SPTpol](../entities/sptpol.md) — Primary survey producing the Extended Cluster Survey catalog.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Earlier SPT survey combined with this work for cross-matching and total cluster counts.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Ongoing 1500 deg$^2$ SPT survey expected to reach $\sim 10^{14}\, M_\odot\, h^{-1}$ and detect $\gtrsim 4{,}000$ clusters.[^raw]
- [Planck](../entities/planck.md) — PSZ2 cluster catalog compared against SPT masses and completeness.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — Optical survey providing the Year 3 redMaPPer cluster catalog.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used in DES Y3 for richness, centering, and matching comparisons.[^raw]
- [DECam](../entities/decam.md) — Blanco optical imager acknowledged in survey/follow-up facilities.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — WFC3 observations acknowledged in facilities.[^raw]
- [Spitzer](../entities/spitzer.md) — IRAC observations acknowledged in facilities.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — Optical survey acknowledged in the manuscript.[^raw]
- [eROSITA](../entities/erosita.md) — Upcoming wide-area X-ray cluster survey noted as complementary.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming wide-area optical survey noted as complementary.[^raw]
- [Euclid](../entities/euclid.md) — Upcoming space-based optical/IR survey noted as complementary.[^raw]
- [WFIRST](../entities/wfirst.md) — Upcoming space-based IR survey noted as complementary.[^raw]
- [AdvACT / ACT](../entities/act.md) — Upcoming/ongoing SZ survey noted as complementary.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Future SZ survey noted as complementary.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Next-generation CMB/SZ survey noted as complementary.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Inferring cluster masses and scaling relations from SZ number counts under a fixed $\Lambda$CDM cosmology.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Constraining the $\lambda$-$M$ relation with SPT SZ masses and comparing its slope against weak-lensing calibrations.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ from DES Y3 redMaPPer compared at $\lambda = 60$ and across $\xi > 4.5$.[^raw]
- [Miscentering](../concepts/miscentering.md) — Offset distribution between the SZ center and central galaxy, revealing a tail to large separations.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint consistency checks across SPT SZ, *Planck* PSZ2, DES redMaPPer, and weak lensing.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Referenced via previous weak-lensing $\lambda$-$M$ calibrations compared to the SPT-derived relation.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Highlighted indirectly through the $4.0\sigma$ slope tension between SZ-calibrated and weak-lensing-calibrated $\lambda$-$M$ relations.[^raw]

## Limitations & Caveats
- The NVSS radio contamination test is performed on an SZ-selected sample and therefore provides a lower limit, as clusters hosting extremely bright radio sources could be missed by SZ selection altogether (though expected to be rare at $z > 0.25$).[^raw]
- Follow-up confirmation at $4 < \xi < 5$ is more incomplete than the primary $\xi > 5$ sample.[^raw]
- The $\xi$-mass and $\lambda$-mass scaling relation inferences assume a fixed spatially flat $\Lambda$CDM cosmology; reconciling the $4.0\sigma$ shallower $\lambda$-$M$ slope with weak-lensing results would require a significant shift in the assumed cosmology or further systematic investigation.[^raw]

## Key Figures
- `sptpol_summerfield_footprint.pdf` — Footprint of the SPTpol Extended Cluster Survey.[^raw]
- `pisco_redshift_tuning.pdf` — Redshift tuning for Magellan/PISCO follow-up imaging.[^raw]
- `GTC_lambda.pdf` — Optical richness ($\lambda$) comparison plot.[^raw]
- `SPT-CLJ0543-4250_merging_des.pdf` — Merging cluster SPT-CLJ0543-4250 in DES imaging.[^raw]
- `lambda-M.pdf` — Optical richness-mass ($\lambda$-$M$) scaling relation.[^raw]
- `lambda_xi.pdf` — Optical richness ($\lambda$) versus SZ detection significance ($\xi$).[^raw]
- `mass_redshift_with_histogram.pdf` — Cluster mass ($M_{500c}$) versus redshift ($z$) distribution with histograms.[^raw]
- `miscentering_model1.pdf` — SZ-to-central-galaxy miscentering offset distribution (model 1).[^raw]
- `miscentering_model2.pdf` — SZ-to-central-galaxy miscentering offset distribution (model 2).[^raw]
- `planck_mass_comparison.pdf` — Comparison between SPT and *Planck* PSZ2 cluster masses.[^raw]
- `redmapper_spt_probabilites.pdf` — Association probabilities between SPT and DES redMaPPer clusters.[^raw]
- `redshift_source.pdf` — Cluster redshift distribution by confirmation source.[^raw]
- `specs_completeness.pdf` — Survey completeness of the SPTpol Extended Cluster Survey.[^raw]
- `specs_lenses.pdf` — Strong gravitational lensing systems identified in the survey.[^raw]

[^raw]: Bleem, L. E. (2020). "The SPTpol Extended Cluster Survey." 2020ApJS..247...25B.
