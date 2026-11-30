---
type: Source
title: "A New Method For Galaxy Cluster Detection. I. The Algorithm"
description: "Introduces the Cluster-Red-Sequence (CRS) algorithm for detecting galaxy clusters and estimating their redshifts using only two-band optical/near-IR imaging straddling the 4000 A break."
tags: ["cluster-cosmology", "cluster-detection", "red-sequence"]
aliases: ["2000AJ....120.2148G", "astro-ph/0004092"]
bibcode: "2000AJ....120.2148G"
arxiv: "astro-ph/0004092"
doi: "10.1086/301557"
year: 2000
first_author: "Gladders, Michael D."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000AJ....120.2148G"
sources:
  - id: "raw"
    resource: "../../raw/2000AJ....120.2148G"
    title: "A New Method For Galaxy Cluster Detection. I. The Algorithm"
    author: "human:gladders"
    last_modified: "2000-01-01T00:00:00Z"
---

# Gladders (2000): A New Method For Galaxy Cluster Detection. I. The Algorithm

## Summary
This paper introduces the Cluster-Red-Sequence (CRS) method, a two-band optical/near-IR galaxy cluster detection algorithm designed to identify clusters from low ($z \sim 0$) to high ($z \gtrsim 1.0$) redshifts while minimizing line-of-sight projection contamination.[^raw] Rather than relying solely on projected 2D galaxy surface-density enhancements or multi-band photometric redshifts, the CRS method detects clusters simultaneously as overdensities in projected angular position, color, and magnitude by exploiting the tight, universal color-magnitude relation (the red sequence) of passively evolving cluster early-type galaxies.[^raw]

The physical basis of the method is that cluster elliptical galaxies form a coeval, homogeneous stellar population at high redshift ($z_f > 2$) and are therefore as red as or redder than all other normal galaxies at the same or lower redshifts.[^raw] When observed through two filters straddling the $4000\,\text{\AA}$ break, a color cut isolating a red sequence at a given redshift eliminates nearly all foreground galaxies, preventing the accumulation of foreground projection overburden at higher redshifts and simultaneously providing a precise photometric redshift estimator from the red-sequence color.[^raw]

This paper (Paper I of a two-paper series) presents the observational motivation, algorithmic framework, and an empirical validation on spectroscopic redshift data from the CNOC2 Redshift Survey, establishing that the CRS method can recover structures down to galaxy groups while separating closely projected systems in redshift space.[^raw]

## Key Claims & Measurements
- **Sensitivity limit:** Testing against the CNOC2 Redshift Survey demonstrates that the CRS method reliably detects structures down to low-mass groups with velocity dispersions of $\sim 300\ {\rm km\ s^{-1}}$.[^raw]
- **Redshift accuracy:** Cluster redshifts for all detected structures are estimated from the red-sequence color to an accuracy of $\sim 10\%$, without requiring multi-band ($\ge 4$ filter) photometric redshift datasets.[^raw]
- **Low-$z$ red-sequence scatter benchmark:** Previous work (L\'{o}pez-Cruz & Yee 2000a, LCY00) showed that the $B-R$ red-sequence color at fixed apparent $R$ magnitude exhibits a scatter of $\Delta z = 0.008$ about the mean color-redshift relation at low redshift.[^raw]
- **De-blending in projection and velocity:** In the CNOC2 test patch (`CNOC0223+00`), the CRS method successfully separated two galaxy groups separated by only $4.5\ {\rm arcmin}$ ($0.9\ h^{-1}\ {\rm Mpc}$) in projected angular separation and $\sim 1750\ {\rm km\ s^{-1}}$ in velocity space.[^raw]
- **Fiducial cosmology:** All calculations in the paper assume $H_0 = 70\ {\rm km\ s^{-1}\ Mpc^{-1}}$, $\Omega_M = 0.2$, and $\Omega_\lambda = 0.0$.[^raw]

## Key Equations & Formalism
*(Note: The detailed algorithmic equations in \S4 are omitted from the provided text excerpt; only the fiducial cosmological parameterization and map quantities present in the excerpt are recorded below.)*

- **Fiducial cosmological parameters:**
  $$H_0 = 70\ {\rm km\ s^{-1}\ Mpc^{-1}}, \quad \Omega_M = 0.2, \quad \Omega_\lambda = 0.0$$
  used throughout for converting angular separations and redshifts to physical scales (e.g., proper Mpc).[^raw]
- **Normalized slice significance maps:**
  $$0 < \sigma_{ij} < 5$$
  denoting the normalized overdensity significance in pixel $(i,j)$ within individual redshift slices (displayed at a uniform pixel scale of $0.125\ h^{-1}$ proper Mpc from $z \sim 0.1$ to $z \sim 0.6$ in `Gladders.fig8.eps`).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $z_f$ | Formation redshift of cluster elliptical stellar populations ($z_f > 2$) | dimensionless |
| $\Delta z$ | Redshift scatter about the mean red-sequence color-redshift relation | dimensionless |
| $\sigma_{ij}$ | Normalized cluster detection significance in map pixel $(i,j)$ | dimensionless |
| $H_0$ | Hubble constant ($70$) | ${\rm km\ s^{-1}\ Mpc^{-1}}$ |
| $\Omega_M$ | Matter density parameter ($0.2$) | dimensionless |
| $\Omega_\lambda$ | Cosmological constant density parameter ($0.0$) | dimensionless |
| $M_I$ | Absolute $I$-band magnitude (fixed at $-22$ for model tracks) | mag |
| $(V - I_c)_{AB}$ | Apparent $V - I_c$ color in the AB magnitude system | mag |
| $(I_c)_{AB}$ | Apparent $I_c$ magnitude in the AB system | mag |
| $B - R$ | Optical color used for low-$z$ red-sequence redshift calibration | mag |
| $h$ | Dimensionless Hubble parameter ($H_0 / 100\ {\rm km\ s^{-1}\ Mpc^{-1}}$) | dimensionless |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — Two-filter HST imaging of the core of Abell 2390 ($z = 0.231$) from Gladders et al. (1998) used to illustrate the cluster red sequence in `Gladders.fig1.eps`.[^raw]
- **CNOC2 Redshift Survey** — Spectroscopic galaxy redshift dataset (Yee et al. 2000b), specifically patch `CNOC0223+00`, used to test CRS cluster recovery and redshift estimation.[^raw]
- **Coleman, Wu, & Weedman (1980) & Kodama (1997) models** — Empirical galaxy spectral energy distribution tracks and theoretical red-sequence slopes used to construct the simulated $(V - I_c)_{AB}$ vs. $(I_c)_{AB}$ color-magnitude diagram in `Gladders.fig2.eps`.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Provided two-filter core imaging of Abell 2390 ($z=0.231$).[^raw]
- **Red-Sequence Cluster Survey (RCS)** — Wide-field observational program initiated by the authors to apply the CRS method (selection functions deferred to Paper II).[^raw]
- **CNOC1 & CNOC2 Redshift Surveys** — Canadian Network for Observational Cosmology surveys used for optical richness vs. X-ray luminosity comparisons (CNOC1) and CRS algorithm validation (CNOC2).[^raw]
- **Abell Catalog** — Classical optical cluster catalog discussed as a benchmark for projection contamination.[^raw]

## Concepts Covered
- [Projection Effects](../concepts/projection-effects.md) — Identifies line-of-sight projection as the dominant cause of false positives in optical cluster catalogs and shows how two-filter red-sequence color cuts suppress foreground contamination.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Contrasts optical vs. X-ray cluster selection biases (gas-poor clusters, optically dark clusters, fossil groups) and motivates computable selection functions from homogeneous cluster ellipticals.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Discusses the moderate correlation between optical richness and X-ray luminosity in CNOC1 clusters at $0.1 < z < 0.55$.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Explains why centrally concentrated cluster early-type galaxies yield higher contrast against the field background.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Demonstrates that red-sequence color in two filters straddling the $4000\,\text{\AA}$ break acts as a $\sim 10\%$ precision cluster redshift estimator.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Frames cluster detection from $z \sim 0$ to $z \gtrsim 1.0$ as a key probe of cosmological models and large-scale structure.[^raw]

## Limitations & Caveats
- **Dependence on red-sequence presence:** The algorithm assumes that a red sequence of early-type galaxies is a ubiquitous, near-universal signature of galaxy clusters; systems lacking a significant galaxy or early-type population (e.g., hypothetical optically dark clusters or low-mass fossil groups) would be missed.[^raw]
- **Filter requirement:** Effective foreground suppression requires a two-filter pair specifically chosen to straddle the $4000\,\text{\AA}$ break across the target redshift range.[^raw]
- **Evolutionary uncertainties at $z > 1$:** While cluster elliptical evolution appears smooth and homogeneous, field and cluster galaxy evolution at $z > 1$ remains less well constrained and requires careful modeling in selection functions.[^raw]
- **Truncated algorithmic details in excerpt:** Detailed mathematical implementation (\S4) and full selection-function simulations (deferred to Paper II) are not contained in the provided text excerpt.[^raw]

## Key Figures
- `Gladders.fig1.eps` — Observed color-magnitude diagram for Abell 2390 ($z=0.231$) from two-filter HST core imaging (Gladders et al. 1998), distinguishing morphologically selected early-type galaxies from other field/cluster galaxies.[^raw]
- `Gladders.fig2.eps` — Simulated $(V - I_c)_{AB}$ vs. $(I_c)_{AB}$ color-magnitude diagram showing model tracks at fixed $M_I = -22$ across spectral types and expected red-sequence slopes across redshift.[^raw]
- `Gladders.fig3.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).[^raw]
- `Gladders.fig4.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).[^raw]
- `Gladders.fig5.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).[^raw]
- `Gladders.fig6.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).[^raw]
- `Gladders.fig7.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).[^raw]
- `Gladders.fig8.eps` — Individual normalized $\sigma_{ij}$ maps ($0 < \sigma_{ij} < 5$) for patch `CNOC0223+00` across redshift slices from $z \sim 0.1$ to $z \sim 0.6$ at $0.125\ h^{-1}$ proper Mpc pixel scale.[^raw]
- `Gladders.fig9.eps` — Example CRS candidate clusters in the CNOC2 database matched to spectroscopic redshift structures, illustrating separation of two groups $4.5\ {\rm arcmin}$ ($0.9\ h^{-1}\ {\rm Mpc}$) and $\sim 1750\ {\rm km\ s^{-1}}$ apart.[^raw]
- `Gladders.fig10.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).[^raw]

[^raw]: Gladders, Michael D. (2000). "A New Method For Galaxy Cluster Detection. I. The Algorithm." 2000AJ....120.2148G.
