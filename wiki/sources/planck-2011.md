---
type: Source
title: "Planck early results. VIII. The all-sky early Sunyaev-Zeldovich cluster sample"
description: "Presents the first all-sky S/N-selected galaxy cluster sample of 189 candidates detected blindly via the Sunyaev-Zeldovich effect with Planck, including 20 new candidates."
tags: ["cluster-cosmology", "sz-effect", "cluster-catalogs"]
aliases: ["2011A&A...536A...8P", "1101.2024"]
bibcode: "2011A&A...536A...8P"
arxiv: "1101.2024"
doi: "10.1051/0004-6361/201116459"
year: 2011
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011A&A...536A...8P"
sources:
  - id: "raw"
    resource: "../../raw/2011A&A...536A...8P"
    title: "Planck early results. VIII. The all-sky early Sunyaev-Zeldovich cluster sample"
    author: "human:planck"
    last_modified: "2011-01-01T00:00:00Z"
---

# Planck Collaboration (2011): Planck early results. VIII. The all-sky early Sunyaev-Zeldovich cluster sample

## Summary
The [Planck Collaboration](../entities/planck.md) presents the first all-sky sample of galaxy clusters detected blindly through the Sunyaev-Zeldovich (SZ) effect using Planck's six highest frequency channels.[^raw] Constructed with a matched multi-filter detection technique, the Early SZ (ESZ) sample contains 189 high-reliability cluster candidates with signal-to-noise ratios ($\mathrm{S/N}$) between 6 and 29 and an estimated purity above 95%.[^raw] Of these 189 candidates, 169 have X-ray or optical counterparts (162 in X-rays), and Planck provides the first measured SZ signal for roughly 80% of the ESZ clusters.[^raw]

Planck also releases 30 new cluster candidates, of which 20 satisfy the ESZ $\mathrm{S/N} \ge 6$ selection criterion.[^raw] At submission, 12 of these 20 ESZ candidates had been confirmed as new clusters—11 via [XMM-Newton](../entities/xmm-newton.md) snapshot observations (including two double clusters on the sky) and one via AMI and [WISE](../entities/wise.md).[^raw] The newly confirmed clusters predominantly exhibit disturbed morphologies and low X-ray luminosities, suggesting that SZ selection is uncovering a population of massive, dynamically perturbed systems under-represented in X-ray surveys.[^raw]

## Key Claims & Measurements
- **Sample size and reliability:** The ESZ sample comprises 189 candidates with $6 \le \mathrm{S/N} \le 29$, achieving a purity above 95% and 90% completeness above $E^{-2/3}(z) Y_{5R500} D_A^2 \simeq 4 \times 10^{-4}\,\mathrm{Mpc}^2$.[^raw]
- **Redshift and mass coverage:** Identified ESZ clusters span $0.01 \le z \le 0.55$ (with 86% at $z < 0.3$ among the 177 clusters with redshifts) and masses from $0.9 \times 10^{14}\,M_\odot$ to $15 \times 10^{14}\,M_\odot$ (across 167 clusters with mass estimates).[^raw]
- **New cluster discoveries:** Out of 30 released new candidates, 20 meet the ESZ $\mathrm{S/N} \ge 6$ threshold and 12 were confirmed at submission (11 by [XMM-Newton](../entities/xmm-newton.md), 1 by AMI and [WISE](../entities/wise.md)); two XMM-Newton-confirmed clusters have estimated total masses $> 10^{15}\,M_\odot$.[^raw]
- **Overlap with RASS-based catalogs:** Of the 162 SZ candidates identified in [MCXC](../entities/mcxc.md), 74 are in REFLEX (17% overlap) and 59 are in NORAS (13% overlap).[^raw] ESZ clusters account for 12% of [RASS](../entities/rass.md)-based clusters at $M < 4 \times 10^{14}\,M_\odot$ but 90% at $M \ge 9 \times 10^{14}\,M_\odot$, and 14% at $z < 0.3$ versus 31% at $z > 0.3$.[^raw]
- **Missing MCXC clusters:** Only 26 [MCXC](../entities/mcxc.md) clusters with predicted $\mathrm{S/N} \ge 6$ are absent from the ESZ sample; among the 20 with literature information, 13 host cool cores (boosting X-ray luminosity and predicted SZ signal), 3 suffer from AGN contamination in their MCXC luminosities (e.g., A689), and 4 have asymmetric morphologies or reside in superclusters (e.g., A3526, A901/A902).[^raw]
- **Comparison with SDSS-MaxBCG:** Of 20 [MaxBCG](../entities/maxbcg.md) clusters with measured $\mathrm{S/N} > 6$ in Planck, 18 are associated with ESZ clusters within 5 arcminutes; the measured SZ signal-to-optical-richness relation is lower than predicted from weak-lensing-calibrated mass–richness relations.[^raw]

## Key Equations & Formalism
- **ESZ selection criterion:**
  $$\mathrm{S/N} \ge 6$$
  where $\mathrm{S/N}$ is the matched multi-filter detection signal-to-noise ratio, spanning $6 \le \mathrm{S/N} \le 29$ in the ESZ sample.[^raw]
- **Sample completeness threshold:**
  $$E^{-2/3}(z)\, Y_{5R500}\, D_A^2 \simeq 4 \times 10^{-4}\,\mathrm{Mpc}^2$$
  where $E(z)$ is the dimensionless Hubble parameter, $Y_{5R500}$ is the integrated Compton parameter within $5R_{500}$, and $D_A$ is the angular diameter distance; the ESZ sample is 90% complete above this limit.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Compton $y$ parameter (line-of-sight integral of electron pressure) | dimensionless |
| $Y$ | Integrated SZ Compton parameter | $\mathrm{arcmin}^2$ or $\mathrm{Mpc}^2$ |
| $Y_{5R500}$ | Integrated Compton parameter within $5 R_{500}$ | $\mathrm{arcmin}^2$ |
| $Y_{5R500}^\mathrm{MaxBCG}$ | Integrated Compton parameter measured at MaxBCG cluster positions | $\mathrm{arcmin}^2$ |
| $Y_{\mathrm{X}}$ | X-ray analogue of integrated SZ signal (product of gas mass and mean temperature) | $M_\odot\,\mathrm{keV}$ |
| $R_{500}$ | Cluster radius enclosing mean density 500 times critical density | $\mathrm{Mpc}$ |
| $D_A$ | Angular diameter distance | $\mathrm{Mpc}$ |
| $E(z)$ | Dimensionless Hubble expansion factor | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $M$ | Total cluster mass | $M_\odot$ |
| $\mathrm{S/N}$ | Matched multi-filter detection signal-to-noise ratio | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — six highest frequency channels used for blind matched multi-filter SZ cluster detection and $y$-map extraction.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — snapshot observations confirming 11 new ESZ clusters and archival data for local SZ/X-ray scaling studies.[^raw]
- [MCXC](../entities/mcxc.md) — X-ray cluster compilation used to cross-identify 162 ESZ clusters and test predicted versus observed SZ detections.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey catalogs (REFLEX and NORAS) used to benchmark ESZ mass, redshift, and luminosity distributions.[^raw]
- [MaxBCG](../entities/maxbcg.md) — [SDSS](../entities/sdss.md) optical cluster catalog used to cross-match high-$\mathrm{S/N}$ optical clusters and study the optical–SZ scaling relation.[^raw]
- [WISE](../entities/wise.md) — infrared data used alongside AMI radio observations to confirm one new ESZ cluster candidate.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — primary satellite mission and collaboration producing the ESZ catalog.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for candidate confirmation and ICM scaling studies.
- [ROSAT](../entities/rosat.md) — X-ray mission whose PSPC contours and all-sky survey catalogs anchor X-ray comparisons.
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey parent catalogs (REFLEX, NORAS) compared against ESZ completeness.
- [MCXC](../entities/mcxc.md) — meta-catalog of X-ray-detected clusters used for cross-identification.
- [SDSS](../entities/sdss.md) — optical survey providing the MaxBCG cluster catalog and redshift overlap.
- [MaxBCG](../entities/maxbcg.md) — optical cluster catalog used for SZ–richness comparison.
- [SPT-SZ](../entities/spt-sz.md) — ground-based SZ survey compared in mass–redshift space.
- [ACT](../entities/act.md) — ground-based SZ survey compared in mass–redshift space.
- [Chandra](../entities/chandra.md) — X-ray observatory noted for future high-resolution follow-up.
- [WISE](../entities/wise.md) — infrared survey used in confirming one ESZ candidate.
- [Pan-STARRS](../entities/pan-starrs.md) — optical survey noted for future large-scale structure combinations.
- [Euclid](../entities/euclid.md) — future survey noted for combined large-scale structure studies.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future optical survey noted for combined large-scale structure studies.
- [SRG/eROSITA](../entities/erosita.md) — future X-ray survey noted for combined large-scale structure studies.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — using SZ-selected cluster abundance and mass calibration to constrain cosmology.
- [Halo Mass Function](../concepts/halo-mass-function.md) — detecting the rarest, most massive clusters in the exponential tail of the mass function.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — cross-checking SZ signals against X-ray ($Y_{\mathrm{X}}$, $L_{\mathrm{X}}$) and optical richness observables.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — discussed as a possible driver of the lower-than-predicted SZ signal in SDSS-MaxBCG clusters.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — weak-lensing-calibrated MaxBCG scaling used to predict $Y_{5R500}^\mathrm{MaxBCG}$.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — weak-lensing mass calibration referenced for MaxBCG and future SZ mass proxies.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — cosmological motivation for all-sky SZ cluster surveys.

## Limitations & Caveats
- **No full selection function:** At this early release stage, Planck does not provide a complete selection function for the ESZ sample due to inhomogeneous noise across the sky and early pipeline characterization.[^raw]
- **Unconfirmed candidates:** Eight of the 20 new ESZ candidates with $\mathrm{S/N} \ge 6$ remained unconfirmed at the time of submission, and optical/spectroscopic follow-up is still required to secure redshifts for all confirmed SZ clusters.[^raw]
- **X-ray/SZ prediction scatter:** Predictions from [MCXC](../entities/mcxc.md) X-ray luminosities ignore dispersion in scaling relations and can overestimate SZ signals for cool-core clusters, AGN-contaminated systems, or merging supercluster systems.[^raw]
- **SZ–optical discrepancy:** The measured SZ signal for [MaxBCG](../entities/maxbcg.md) clusters is lower than predicted from weak-lensing-calibrated richness–mass relations, indicating either an X-ray/SZ under-luminous sub-population or optical selection effects.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Planck Collaboration (2011). "Planck early results. VIII. The all-sky early Sunyaev-Zeldovich cluster sample." 2011A&A...536A...8P.
