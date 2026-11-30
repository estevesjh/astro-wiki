---
type: Source
title: "The MCXC: a meta-catalogue of x-ray detected clusters of galaxies"
description: "Compilation and homogenization of 1,743 unique X-ray galaxy clusters from public ROSAT All-Sky Survey and serendipitous catalogues standardized to an overdensity of 500."
tags: ["cluster-cosmology", "x-ray-clusters", "catalogs"]
aliases: ["2011A&A...534A.109P", "1007.1916"]
bibcode: "2011A&A...534A.109P"
arxiv: "1007.1916"
doi: "10.1051/0004-6361/201015377"
year: 2011
first_author: "Piffaretti, R."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011A&A...534A.109P"
sources:
  - id: "raw"
    resource: "../../raw/2011A&A...534A.109P"
    title: "The MCXC: a meta-catalogue of x-ray detected clusters of galaxies"
    author: "human:piffaretti"
    last_modified: "2011-01-01T00:00:00Z"
---

# Piffaretti (2011): The MCXC: a meta-catalogue of x-ray detected clusters of galaxies

## Summary
Piffaretti et al. (2011) present the Meta-Catalogue of X-ray detected Clusters of galaxies ([MCXC](../entities/mcxc.md)), a homogenized compilation of 1,743 unique galaxy clusters drawn from publicly available [ROSAT All-Sky Survey (RASS)](../entities/rass.md) contiguous-area catalogues (NORAS, [REFLEX](../entities/reflex.md), BCS/eBCS, SGP, NEP, MACS, and CIZA) and deeper serendipitous X-ray catalogues (160SD, 400SD, SHARC, WARPS, and EMSS).[^raw] All cluster coordinates, redshifts, and X-ray properties are standardized into a uniform electronic format with careful deduplication across overlapping survey footprints.[^raw]

To enable consistent cosmological, Sunyaev-Zel'dovich (SZ), and multi-wavelength studies, input luminosities are systematically converted to standardized $0.1\text{--}2.4\text{ keV}$ band luminosities $L_{500}$ within $R_{500}$, the radius enclosing a mean overdensity of 500 times the critical density at the cluster redshift.[^raw] Where aperture luminosities are available ($\sim 76\%$ of MCXC clusters), $L_{500}$ is computed iteratively using the average gas density profile (AB-model) and $L\text{--}M$ scaling relation from the [REXCESS](../entities/rexcess.md) sample, yielding self-consistent total masses $M_{500}$ and radii $R_{500}$.[^raw]

## Key Claims & Measurements
- **Total sample size:** The MCXC contains 1,743 unique clusters ordered by right ascension with virtually no duplicate entries, after removing overlaps among the input catalogues and excluding objects without measured redshifts or luminosities.[^raw]
- **Cornerstone input contribution:** The merged NORAS/[REFLEX](../entities/reflex.md) catalogue contributes 879 clusters to the final MCXC (437 from NORAS and 442 from REFLEX, down from 889 input entries after removing 10 overlap duplicates).[^raw]
- **Serendipitous and other RASS contributions:** Remaining MCXC entries come from 400SD (256 of 266 input), 160SD (90 of 199), BCS/eBCS (80 of 312), WARPS (78 of 159), SGP (55 of 157), NEP (48 of 63), MACS (38 of 51), SHARC (30 of 69), as well as CIZA and EMSS.[^raw]
- **Validation against REXCESS:** Across 31 [REXCESS](../entities/rexcess.md) clusters with [XMM-Newton](../entities/xmm-newton.md) measurements, the error-weighted mean and standard deviation of $L_{500}/L_{500,\text{REXCESS}}$ are $0.965 \pm 0.141$ for all 31 clusters, $0.932 \pm 0.078$ for cool-core clusters, and $0.951 \pm 0.193$ for morphologically disturbed clusters, indicating good agreement with a slight ($\sim 1\sigma$) low bias in cool-core systems due to using the mean REXCESS gas density profile.[^raw]
- **Cross-catalogue overlap consistency:** Across 558 MCXC clusters appearing in more than one input catalogue (486 with 2 measurements, 59 with 3, 8 with 4, and 5 with 5), the error-weighted mean and standard deviation of the log-luminosity ratios are $0.999$ and $0.003$, respectively.[^raw]
- **Outlier rate:** Only 20 clusters ($\sim 4\%$ of objects with multiple measurements) show luminosity ratios exceeding a factor of 2 ($>2$ or $<0.5$); among the 14 with two estimates, 5 involve EMSS measurements and 7 are faint low-redshift systems sensitive to profile extrapolation.[^raw]
- **Adopted cosmology:** All derived quantities assume a flat $\Lambda$CDM cosmology with $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_{\rm M} = 0.3$, and $\Omega_\Lambda = 0.7$.[^raw]

## Key Equations & Formalism
- **Dimensionless Hubble parameter evolution:**
  $$h(z)^2 = \Omega_{\rm m}(1+z)^3 + \Omega_\Lambda$$
  where $h(z) = H(z)/H_0$ is the ratio of the Hubble parameter at redshift $z$ to $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, with $\Omega_{\rm m} = 0.3$ and $\Omega_\Lambda = 0.7$.[^raw]
- **Overlap luminosity ratio:**
  $$\frac{L_{500}}{L_{500,\text{MCXC}}}$$
  where $L_{500,\text{MCXC}}$ is the retained $0.1\text{--}2.4\text{ keV}$ luminosity in the MCXC and $L_{500}$ is the comparison estimate from an overlapping input catalogue, corrected for any redshift difference by multiplying by the squared ratio of luminosity distances at the two redshifts.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $H_0$ | Present-day Hubble constant | $70\text{ km s}^{-1}\text{ Mpc}^{-1}$ |
| $h(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $\Omega_{\rm M}, \Omega_{\rm m}$ | Present matter density parameter | $0.3$ |
| $\Omega_\Lambda$ | Dark energy density parameter | $0.7$ |
| $R_{500}$ | Characteristic radius enclosing $500\rho_{\rm crit}(z)$ | Mpc |
| $M_{500}$ | Total cluster mass within $R_{500}$ | $M_\odot$ |
| $L_{500}$ | Standardized $0.1\text{--}2.4\text{ keV}$ luminosity within $R_{500}$ | $\text{erg s}^{-1}$ |
| $L_{\rm ap}$ | Aperture X-ray luminosity within $R_{\rm ap}$ | $\text{erg s}^{-1}$ |
| $R_{\rm ap}$ | Detection/measurement aperture radius | arcmin or Mpc |
| $\beta, r_{\rm c}$ | Isothermal $\beta$-model slope and core radius | $\beta = 2/3$; $r_{\rm c}$ in kpc |

## Data, Mocks & Tools Used
- [RASS](../entities/rass.md) / [ROSAT](../entities/rosat.md) — Primary all-sky and pointed PSPC X-ray survey data underlying NORAS, REFLEX, BCS/eBCS, SGP, NEP, CIZA, 160SD, 400SD, SHARC, and WARPS.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Follow-up observations providing physical quantities and $L_{500}$/$M_{500}$ for the MACS sub-catalogues.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Deep observations of the [REXCESS](../entities/rexcess.md) sample used to calibrate the mean gas density profile and $L\text{--}M$ relation and to validate MCXC $L_{500}$ estimates.[^raw]
- **VizieR / CDS** (`entities/vizier`, candidate) — Astronomical database from which input catalogues were retrieved and through which the full MCXC is distributed.[^raw]

## Entities Mentioned
- [MCXC](../entities/mcxc.md) — The meta-catalogue constructed and released in this work.
- [ROSAT](../entities/rosat.md) — X-ray observatory providing the bulk of the survey and pointed observations.
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey underpinning the contiguous-area input catalogues.
- [REFLEX](../entities/reflex.md) — Southern RASS flux-limited cluster survey; combined with NORAS as the MCXC cornerstone.
- [REXCESS](../entities/rexcess.md) — Representative XMM-Newton cluster sample providing the reference gas density profile and $L\text{--}M$ relation.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory used for MACS follow-up measurements.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for REXCESS and ongoing serendipitous surveys.
- [Planck](../entities/planck.md) — SZ/CMB survey for which MCXC provides X-ray validation and scaling-relation priors.
- [SPT-SZ](../entities/spt-sz.md) — South Pole Telescope SZ survey referenced for multi-wavelength cluster studies.
- [ACT](../entities/act.md) — Atacama Cosmology Telescope SZ survey referenced for multi-wavelength cluster studies.
- [WMAP](../entities/wmap.md) — CMB experiment used with MCXC luminosities to compare X-ray-predicted and observed SZ signals.
- [XCS](../entities/xcs.md) — Ongoing XMM Cluster Survey noted as not yet publicly available in full for inclusion.
- [NORAS](../entities/noras.md) — Northern RASS cluster survey merged with REFLEX.
- [BCS / eBCS](../entities/bcs.md) — ROSAT Brightest Cluster Sample and its low-flux extension.
- [MACS](../entities/macs.md) — Massive Cluster Survey ($z \ge 0.3$) compiled from three published subsamples.
- **400SD** (`entities/400sd`, candidate) — 400 Square Degree ROSAT PSPC serendipitous cluster survey.
- **160SD** (`entities/160sd`, candidate) — 160 Square Degree ROSAT PSPC serendipitous cluster survey.
- **SGP** (`entities/sgp`, candidate) — South Galactic Pole 1-steradian RASS cluster catalogue.
- **NEP** (`entities/nep`, candidate) — ROSAT North Ecliptic Pole deep RASS survey.
- **CIZA** (`entities/ciza`, candidate) — Clusters in the Zone of Avoidance RASS catalogues (CIZAI and CIZAII).
- **SHARC** (`entities/sharc`, candidate) — Serendipitous High-Redshift Archival ROSAT Cluster survey.
- **WARPS** (`entities/warps`, candidate) — Wide Angle ROSAT Pointed Survey.
- **EMSS** (`entities/emss`, candidate) — Einstein Observatory Extended Medium Sensitivity Survey.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for homogeneous X-ray cluster samples to constrain the mass function, baryon fraction, and clustering.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Use of MCXC X-ray luminosities and universal pressure profiles to predict SZ signals and validate SZ-selected catalogues.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Linking X-ray, SZ, and lensing observables to standardized cluster masses $M_{500}$.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cosmological probe requiring accurate mass-observable scaling relations.
- **X-ray Luminosity-Mass Relation** (`concepts/luminosity-mass-relation`, candidate) — Adopted from REXCESS to convert between $L_{500}$, $M_{500}$, and $R_{500}$.

## Limitations & Caveats
- **Heterogeneous selection functions:** Because the MCXC merges flux-limited and non-flux-limited RASS and serendipitous surveys with different depths and sky masks, the meta-catalogue does not have a single uniform selection function.[^raw]
- **Cool-core profile bias:** Using the mean REXCESS gas density profile underestimates $L_{500}$ slightly in cool-core clusters ($L_{500}/L_{500,\text{REXCESS}} = 0.932 \pm 0.078$, a $\sim 1\sigma$ effect) because cool-core emission is more centrally peaked.[^raw]
- **Increased scatter in disturbed systems:** Morphologically disturbed clusters exhibit larger scatter in $L_{500}/L_{500,\text{REXCESS}}$ ($\pm 0.193$) than cool-core systems ($\pm 0.078$).[^raw]
- **Incomplete high-redshift / ongoing surveys:** Unpublished catalogues at the time of compilation (such as RDCS, [XCS](../entities/xcs.md), XDCP, and the full MACS sample) are excluded, leaving high-redshift coverage incomplete.[^raw]
- **Discrepant overlap outliers:** About $4\%$ of overlapping clusters (20 objects) show luminosity discrepancies exceeding a factor of 2, largely driven by EMSS measurements or faint low-redshift extrapolations.[^raw]

## Key Figures
- `MCXC_fig4.eps` — Figure file present in the raw directory (caption not included in the provided paper text excerpt).[^raw]
- `MCXC_fig5.eps` — Figure file present in the raw directory (caption not included in the provided paper text excerpt).[^raw]

[^raw]: Piffaretti, R. (2011). "The MCXC: a meta-catalogue of x-ray detected clusters of galaxies." 2011A&A...534A.109P.
