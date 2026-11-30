---
type: Source
title: "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey"
description: "Presents a Sunyaev-Zel'dovich-selected galaxy cluster catalog over 100 square degrees from the SPTpol 95 and 150 GHz survey, pushing cluster detection to lower masses and higher redshifts than SPT-SZ."
tags: ["cosmology", "galaxy-clusters", "sunyaev-zeldovich"]
aliases: ["2020AJ....159..110H", "1907.09621"]
bibcode: "2020AJ....159..110H"
arxiv: "1907.09621"
doi: "10.3847/1538-3881/ab6a96"
year: 2020
first_author: "Huang, N."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020AJ....159..110H"
sources:
  - id: "raw"
    resource: "../../raw/2020AJ....159..110H"
    title: "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey"
    author: "human:huang"
    last_modified: "2020-01-01T00:00:00Z"
---

# Huang (2020): Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey

## Summary
This paper presents the first galaxy cluster catalog constructed from data taken with the [SPTpol](../entities/sptpol.md) receiver on the South Pole Telescope over a 100-square-degree survey field.[^raw] Cluster candidates are selected via the [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) using a matched filter applied to intensity maps at 95 and 150 GHz, reaching map noise levels of 11.2 and 6.5 $\mu$K-arcmin, respectively.[^raw] Optical and near-infrared follow-up observations from space- and ground-based telescopes—including [Spitzer Space Telescope](../entities/spitzer.md)/IRAC and Magellan/PISCO and LDSS3—are used to confirm candidates, obtain photometric and spectroscopic redshifts, and identify high-redshift systems without redshifts via near-infrared galaxy overdensities.[^raw]

Because the millimeter-wave maps are substantially deeper than the earlier 2500 deg$^2$ [SPT-SZ](../entities/spt-sz.md) survey, the catalog achieves nearly four times the surface density of confirmed clusters and detects systems to lower masses and higher redshifts.[^raw] The catalog is approximately mass-limited above $z = 0.25$ and has a median redshift of $z_{\rm{med}} = 0.60$, with 18% of redshift-confirmed clusters lying at $z > 1$ (compared to 8% in [SPT-SZ](../entities/spt-sz.md)).[^raw] Masses $M_{500}$ are estimated from detection significance $\xi$ and redshift using the fixed cosmological parameters and mass-observable scaling relation from the [SPT-SZ](../entities/spt-sz.md) 2500 deg$^2$ analysis, and are cross-checked against overlapping [Planck Collaboration](../entities/planck.md) and [XXL Survey](../entities/xxl.md) cluster catalogs.[^raw]

## Key Claims & Measurements
- The [SPTpol](../entities/sptpol.md) 100-square-degree maps reach depths of 11.2 $\mu$K-arcmin at 95 GHz and 6.5 $\mu$K-arcmin at 150 GHz, enabling cluster selection at lower mass and higher redshift than [SPT-SZ](../entities/spt-sz.md).[^raw]
- Simulations predict 8 false detections in the candidate sample, consistent with the observed number of optically/IR-unconfirmed candidates.[^raw]
- The catalog has a median redshift of $z_{\rm{med}} = 0.60$ (compared to $z_{\rm{med}} = 0.55$ in [SPT-SZ](../entities/spt-sz.md)), and 18% of clusters with measured redshifts are at $z > 1$ (versus 8% in [SPT-SZ](../entities/spt-sz.md)).[^raw]
- Of the 28 [SPT-SZ](../entities/spt-sz.md) candidates in the `ra23h30dec-55` field, 22 are recovered in this catalog; 5 unrecovered candidates are not optically confirmed, and 1 confirmed system (SPT-CL J2332-5053, $z = 0.56 \pm 0.04$) is merged into a single detection with SPT-CL J2331-5052 ($z = 0.576$, $R_{500} \approx 2\farcm8$) due to a high-significance SZ bridge in the deeper data.[^raw]
- Raising the source-finding threshold separates the merging pair into two peaks with $\theta_c = 0\farcm5$: $(\mathrm{R.A.}, \mathrm{decl.}) = (352.96122, -50.864841)$ at $\xi = 19.08$ and $(353.02512, -50.892534)$ at $\xi = 9.59$.[^raw]
- Four [Planck Collaboration](../entities/planck.md) clusters fall within the field; all four are recovered with consistent redshifts and mass scatter.[^raw]
- Over the 25 deg$^2$ overlap with the [XXL Survey](../entities/xxl.md) (which contains 154 X-ray clusters), 14 clusters are matched in [SPTpol](../entities/sptpol.md); for the 13 with XXL temperature-scaling $M_{500}$ masses, the [SPTpol](../entities/sptpol.md)-to-XXL mass ratio has a median of $1.08^{+0.06}_{-0.04}$ with 41% RMS scatter (38% after dividing out the median offset).[^raw]
- One XXL-matched system (XLSSC 549, reported at $z = 0.81$ with $M_{500} = 2.58 \pm 0.97 \times 10^{14}\,M_\odot$) is identified as a redshift mismatch corresponding to SPT-CL J2334-5308 at $z = 1.2$ ($M_{500} = 2.25 \pm 0.38 \times 10^{14}\,M_\odot$).[^raw]
- Extrapolating to [SPT-3G](../entities/spt-3g.md) (15 times the area of this survey at 3.0, 2.2, and 8.8 $\mu$K-arcmin at 95, 150, and 220 GHz), the collaboration expects to detect over 3000 galaxy clusters extending beyond $z = 2.0$ down to masses of $9 \times 10^{13}\,M_\odot$.[^raw]

## Key Equations & Formalism
- Thermal Sunyaev-Zel'dovich temperature decrement:
  $$\Delta T_{\textsc{sz}} = T_{\textsc{cmb}} f_{\textsc{sz}}(x) \int n_e \frac{k_B T_e}{m_e c^2} \sigma_{\textsc{t}} \, dl \equiv T_{\textsc{cmb}} f_{\textsc{sz}}(x) y_{\textsc{sz}}$$
  where $T_{\textsc{cmb}}$ is the CMB temperature, $n_e$ and $T_e$ are the electron number density and temperature, $\sigma_{\textsc{t}}$ is the Thomson cross section, $y_{\textsc{sz}}$ is the Compton-$y$ parameter integrated along the line of sight $dl$, and $x \equiv h\nu / (k_B T_{\textsc{cmb}})$.[^raw]
- Frequency dependence of the thermal SZE with relativistic corrections:
  $$f_{\textsc{sz}}(x) = \left( x \frac{e^x + 1}{e^x - 1} \right) \left(1 + \delta_{\rm{rc}}\right)$$
  where $\delta_{\rm{rc}}$ is the relativistic correction (amounting to several percent for massive clusters with $T_e > 5\;\mathrm{keV}$), and $f_{\textsc{sz}} < 0$ below 217 GHz produces a CMB decrement.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta T_{\textsc{sz}}$ | Thermal Sunyaev-Zel'dovich CMB temperature shift | $\mu\mathrm{K}_{\mathrm{CMB}}$ (equivalent blackbody deviation from $2.73\;\mathrm{K}$) |
| $T_{\textsc{cmb}}$ | Cosmic microwave background temperature | $\mathrm{K}$ ($2.73\;\mathrm{K}$) |
| $f_{\textsc{sz}}(x)$ | SZE frequency dependence function | dimensionless ($< 0$ below $217\;\mathrm{GHz}$) |
| $x$ | Dimensionless frequency $h\nu / (k_B T_{\textsc{cmb}})$ | dimensionless |
| $\delta_{\rm{rc}}$ | Relativistic correction to the SZE spectrum | dimensionless |
| $y_{\textsc{sz}}$ | Line-of-sight Compton-$y$ parameter | dimensionless |
| $Y_{\textsc{sz}}$ | Integrated SZE signal over cluster transverse extent | $\mathrm{arcmin}^2$ or $\mathrm{Mpc}^2$ |
| $n_e$ | Intracluster medium electron number density | $\mathrm{cm}^{-3}$ |
| $T_e$ | Intracluster medium electron temperature | $\mathrm{K}$ or $\mathrm{keV}$ |
| $\xi$ | Matched-filter SZE detection signal-to-noise ratio | dimensionless |
| $\theta_c$ | Matched-filter cluster core radius scale | $\mathrm{arcmin}$ (e.g., $0\farcm5$) |
| $M_{500}$ | Cluster mass within $R_{500}$ | $M_\odot$ |
| $R_{500}$ | Radius enclosing mean density $500\times$ critical density | $\mathrm{arcmin}$ or $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [SPTpol](../entities/sptpol.md) — 95 and 150 GHz millimeter-wave maps over 100 deg$^2$ used for matched-filter cluster detection.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC near-infrared imaging covering nearly the entire survey area for high-redshift cluster confirmation.[^raw]
- [Magellan Clay Telescope (PISCO / LDSS3)](../entities/magellan.md) — Optical *gri* imaging (PISCO) and spectroscopy for cluster confirmation and redshifts.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — 2500 deg$^2$ catalog (`bleem15b`), fixed cosmology, and mass-observable scaling relation used for mass estimation and catalog comparison.[^raw]
- [Planck Collaboration](../entities/planck.md) — SZ cluster catalog (`planck15-27`) used for redshift and mass cross-checks.[^raw]
- [XXL Survey](../entities/xxl.md) / [XMM-Newton](../entities/xmm-newton.md) — 25 deg$^2$ overlapping X-ray survey (`adami18`) used for mass and redshift comparison.[^raw]

## Entities Mentioned
- [SPTpol](../entities/sptpol.md) — Primary millimeter-wave survey instrument (100 deg$^2$ field, 500 deg$^2$ and 2700 deg$^2$ ECS planned catalogs).
- [SPT-SZ](../entities/spt-sz.md) — Preceding 2500 deg$^2$ SPT cluster survey used as baseline for scaling relations and comparison.
- [SPT-3G](../entities/spt-3g.md) — Next-generation SPT receiver (95, 150, 220 GHz) forecast to detect $>3000$ clusters.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Contemporaneous SZE cluster survey.
- [Planck Collaboration](../entities/planck.md) — All-sky CMB and SZE cluster catalog (`planck15-27`).
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory powering the [XXL Survey](../entities/xxl.md).
- [SRG/eROSITA](../entities/erosita.md) — All-sky X-ray survey; [SPTpol](../entities/sptpol.md) 100d detects $z > 1$ clusters below its threshold.
- [Dark Energy Survey (DES)](../entities/des.md) — Overlapping optical/NIR *grizY* survey covering the field.
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC infrared imaging across the survey area.
- **Herschel Space Observatory** (`entities/herschel`, candidate) — SPIRE far-infrared observations of a similar area.
- **Australia Telescope Compact Array (ATCA)** (`entities/atca`, candidate) — Radio surveys at 1.1–3.1 GHz (86 deg$^2$) and 20 GHz.

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift-independent CMB spectral distortion used for cluster selection.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Mass-limited cluster abundance as a probe of structure growth, neutrino mass, and cosmic acceleration.
- [Mass-Observable Scaling Relation](../concepts/mass-richness-relation.md) — Mapping between SZE detection significance $\xi$, redshift, and $M_{500}$ with intrinsic scatter.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-comparison of SZE, X-ray temperature-scaling ([XXL Survey](../entities/xxl.md)), and optical/IR cluster properties.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Optical and infrared follow-up redshift estimation for confirmed clusters.
- [Projection Effects](../concepts/projection-effects.md) — Noted as affecting optical/IR cluster surveys more strongly than SZE selection.
- [Percolation and Blending](../concepts/percolation.md) — Source-finding connectivity threshold merging interacting systems (SPT-CL J2331-5052 and SPT-CL J2332-5053) in deeper maps.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Motivation for wide-redshift, mass-limited cluster catalogs.

## Limitations & Caveats
- The kinematic SZE is treated as a small noise term rather than modeled separately.[^raw]
- Cluster masses $M_{500}$ are computed using a fixed cosmology and scaling relation from [SPT-SZ](../entities/spt-sz.md) (`bleem15b`), introducing correlated mass uncertainties across the sample due to intrinsic scaling-relation scatter.[^raw]
- Connected-pixel source finding in deeper mm-wave maps merges nearby interacting clusters (such as SPT-CL J2331-5052 and SPT-CL J2332-5053) into single detections, an effect that must be modeled in cosmological selection functions for future deep surveys.[^raw]
- Bright foreground stars in optical imaging can prevent optical confirmation of genuine candidates (e.g., SPT-CL J2321-5418).[^raw]

## Key Figures
- `SPT-CLJ2332_merging.pdf` — Composite PISCO *gri* optical image overlaid with $\theta_c = 0\farcm5$ match-filtered SZE significance contours for the merging system SPT-CL J2331-5052 ($z = 0.576$, $R_{500} \approx 2\farcm8$) and SPT-CL J2332-5053 ($z = 0.56 \pm 0.04$).[^raw]
- `sptpol-xxl_mass.pdf` — Comparison of $M_{500}$ masses for 13 matched clusters between [SPTpol](../entities/sptpol.md) and [XXL Survey](../entities/xxl.md), illustrating correlated scaling-relation uncertainties.[^raw]
- `completeness.pdf` — Survey completeness figure from the raw source.[^raw]
- `cutout_90.pdf` — 95/90 GHz map cutout figure from the raw source.[^raw]
- `cutout_150.pdf` — 150 GHz map cutout figure from the raw source.[^raw]
- `cutout_sz_filtered.pdf` — Filtered SZ map cutout figure from the raw source.[^raw]
- `fdr_100d.pdf` — False detection rate figure for the 100d survey from the raw source.[^raw]
- `matched_filter.pdf` — Matched-filter figure from the raw source.[^raw]
- `redshift-mass.pdf` — Redshift–mass distribution figure from the raw source.[^raw]
- `sptpol100d_highz.pdf` — High-redshift cluster figure from the raw source.[^raw]

[^raw]: Huang, N. (2020). "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey." 2020AJ....159..110H.
