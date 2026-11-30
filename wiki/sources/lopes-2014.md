---
type: Source
title: "NoSOCS in SDSS - IV. The role of environment beyond the extent of galaxy clusters"
description: "Environmental study of 6,415 cluster and 4,815 field galaxies in SDSS up to R >= 3 R_200, showing that star formation quenches before morphological transformation and supporting group pre-processing."
tags: ["galaxy-evolution", "morphology-density-relation", "galaxy-quenching"]
aliases: ["2014MNRAS.437.2430L", "1310.6309"]
bibcode: "2014MNRAS.437.2430L"
arxiv: "1310.6309"
doi: "10.48550/arXiv.1310.6309"
year: 2014
first_author: "Lopes, P. A. A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.437.2430L"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.437.2430L"
    title: "NoSOCS in SDSS - IV. The role of environment beyond the extent of galaxy clusters"
    author: "human:lopes"
    last_modified: "2014-01-01T00:00:00Z"
---

# Lopes (2014): NoSOCS in SDSS - IV. The role of environment beyond the extent of galaxy clusters

## Summary

This paper investigates how galaxy properties—color, spectral type, and structural concentration—and the scaling relations among them vary from the cores of galaxy clusters out to $R \gtrsim 3 \times R_{200}$ and into low-density field regions.[^raw] Using a low-redshift ($z \le 0.100$) sample of 152 groups and clusters drawn from the Northern Sky Optical Cluster Survey (NoSOCS) and the Cluster Infall Regions in SDSS (CIRS) sample, combined with [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) spectroscopy and a comparison field sample, the study traces environmental transformation across both bright ($M_r \le M^*+1$) and faint ($M^*+1 < M_r \le M^*+3$) galaxy populations.[^raw]

Environment is quantified both locally via the fifth-nearest-neighbour surface density $\Sigma_5$ (corrected for SDSS fiber collisions) and globally via cluster-centric radius ($R/R_{200}$), velocity dispersion ($\sigma_P$), X-ray luminosity ($L_X$), and Dressler–Shectman substructure.[^raw] Galaxies are classified into early- and late-type populations using $(u-r)$ color, PCA spectral class $e_{\mathrm{class}}$, and $r$-band concentration index $C = R_{90}/R_{50}$, and are further split by concentration into classical discs ($C \le 2.4$), intermediate types ($2.4 < C \le 2.8$), and bulges ($C > 2.8$).[^raw]

The results reveal a smooth transition between cluster and field galaxy populations, with local density acting as the primary driver of galaxy evolution rather than parent halo mass.[^raw] Star formation and color are quenched faster and at lower densities than galaxy structure ($F_D > F_B, F_L$), while cluster mass shows no significant effect on population fractions except for the disc fraction in cluster cores and the scatter of the color–stellar mass relation, supporting a two-stage scenario dominated by pre-processing in galaxy groups prior to cluster accretion.[^raw]

## Key Claims & Measurements

- **Cluster and galaxy sample:** 6,415 spectroscopic member galaxies selected via a modified shifting-gapper technique across 152 groups and clusters ($z \le 0.100$), spanning $150 \lesssim \sigma_P \lesssim 950\ \mathrm{km\,s^{-1}}$ and $10^{13} \lesssim M_{200} \lesssim 10^{15}\ M_\odot$ (cosmology: $\Omega_{\mathrm{m}} = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$).[^raw]
- **Luminosity subsamples:** 5,106 bright cluster members with $M_r \le M^*+1$ ($z \le 0.100$) and 1,309 faint cluster members with $M^*+1 < M_r \le M^*+3$ ($z \le 0.045$), paired with 2,986 bright field galaxies ($z \le 0.100$) and 1,829 faint field galaxies ($z \le 0.045$) located $> 4.0\ \mathrm{Mpc}$ and $|\Delta z| \ge 0.06$ from any cataloged cluster.[^raw]
- **Faster quenching than morphological transformation:** The fraction of disc-dominated galaxies ($F_D$, $C < 2.6$) is systematically higher than the fractions of blue ($F_B$, $u-r < 2.2$) and star-forming ($F_L$, $e_{\mathrm{class}} > -0.05$) galaxies for both bright and faint samples, indicating that color and star formation transform faster than structural parameters.[^raw]
- **Radial transition zones:** Galaxy population fractions vary weakly outside $R_{200}$ (where local density for bright cluster galaxies is $\sim 2\ \mathrm{galaxies\,Mpc^{-2}}$), drop rapidly once inside $R_{200}$, and decline even faster within $R \sim 0.3 \times R_{200}$; faint blue galaxies also exhibit a small increase within $R \sim 0.4 \times R_{200}$ before dropping in the innermost bin, and faint galaxies show environmental signatures out to $> 1.8 \times R_{200}$.[^raw]
- **Weak dependence on parent halo mass:** Population fractions ($F_B$, $F_L$, $F_D$) show no significant dependence on cluster mass ($\sigma_P$ or $L_X$), except for $F_D$ and $F_L$ in the very central regions (where $F_D$ is slightly higher in groups than in massive clusters) and a reduced scatter in the $(g-r)_0$–$M_*$ red sequence (plus an excess of low-mass bulges) in massive clusters.[^raw]
- **Intermediate-type galaxies drive relation evolution:** Splitting by concentration shows that intermediate-type galaxies ($2.4 < C \le 2.8$) undergo the strongest environmental evolution in both $e_{\mathrm{class}}$–$M_*$ and $(g-r)_0$–$M_*$ relations, becoming more massive, passive, and redder as local density increases.[^raw]
- **Stellar mass and luminosity segregation:** Massive galaxies show low $F_B$, $F_L$, and $F_D$ with weak environmental variation, whereas low-mass galaxies show strong environmental dependence once they reach densities typical of cluster outskirts; bright field galaxies depend on local density, while faint field galaxies are nearly independent of environment.[^raw]

## Key Equations & Formalism

- **Local galaxy surface density estimator ($\Sigma_5$):**
  $$\Sigma_5 = \frac{5}{\pi d_5^2}$$
  where $d_5$ is the projected distance (in $\mathrm{Mpc}$) to the 5th nearest galaxy brighter than $M^*+1.0$ within a velocity offset $|\Delta v| \le 1000\ \mathrm{km\,s^{-1}}$, computed after applying a nearest-neighbour fiber-collision correction (affecting $\sim 6\%$ of SDSS main galaxies).[^raw]

- **Rest-frame absolute magnitude:**
  $$M_x = m_x - DM - k_{\mathrm{corr}} - Qz$$
  where $x \in \{u, g, r, i\}$ is the SDSS band, $DM$ is the distance modulus, $k_{\mathrm{corr}}$ is the SDSS $k$-correction, and $Qz$ ($Q = -1.4$) is the evolutionary correction.[^raw]

- **Structural concentration index:**
  $$C = \frac{R_{90}}{R_{50}}$$
  where $R_{90}$ and $R_{50}$ are the radii enclosing 90\% and 50\% of the $r$-band galaxy light (galaxies with $C < 2.6$ are classified as disc-dominated and $C > 2.6$ as bulge-dominated; further split into $C \le 2.4$, $2.4 < C \le 2.8$, and $C > 2.8$ for relation analysis).[^raw]

- **Modified shifting-gapper radial cut:**
  $$\Delta R_{\max} = 0.75 \times sep_{\mathrm{biw}}$$
  where $\Delta R_{\max}$ is the maximum allowed radial offset between consecutive galaxies before terminating member selection within a $2.50\ h^{-1}\ \mathrm{Mpc}$ aperture, and $sep_{\mathrm{biw}}$ is the biweight typical separation of inner galaxies within $0.50\ h^{-1}\ \mathrm{Mpc}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{200}$ | Cluster virial radius (overdensity 200) | $\mathrm{Mpc}$ (or $h^{-1}\,\mathrm{Mpc}$) |
| $M_{200}$ | Cluster mass enclosed within $R_{200}$ | $M_\odot$ |
| $\sigma_P$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $L_X$ | Cluster X-ray luminosity from RASS | X-ray luminosity |
| $\Sigma_5$ | Local galaxy surface density (5th nearest neighbour) | $\mathrm{galaxies\,Mpc^{-2}}$ |
| $d_5$ | Projected distance to 5th nearest neighbour ($|\Delta v| \le 1000\ \mathrm{km\,s^{-1}}$) | $\mathrm{Mpc}$ |
| $M_r$ | $r$-band absolute magnitude | $\mathrm{mag}$ |
| $(u-r)$ | Rest-frame $u-r$ galaxy color | $\mathrm{mag}$ (blue/red cut at $2.2$) |
| $C$ | $r$-band concentration index ($R_{90}/R_{50}$) | dimensionless (cut at $2.6$) |
| $e_{\mathrm{class}}$ | SDSS PCA spectral classification parameter | dimensionless (cut at $-0.05$) |
| $F_B, F_L, F_D$ | Fractions of blue, star-forming, and disc galaxies | dimensionless |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4, DR5, and DR7 photometry, $ugri$ magnitudes, $k$-corrections, and spectroscopy for cluster members, interlopers, and the field sample.[^raw]
- [ROSAT](../entities/rosat.md) — ROSAT All Sky Survey (RASS) data used to estimate cluster X-ray luminosities $L_X$.[^raw]
- **NoSOCS** (`entities/nosocs`, candidate) — Supplemental Northern Sky Optical Cluster Survey (derived from DPOSS / POSS-II) providing 127 low-redshift clusters before the modified shifting-gapper cut.[^raw]
- **CIRS** (`entities/cirs`, candidate) — Cluster Infall Regions in SDSS, contributing 56 X-ray-selected $z \le 0.100$ clusters overlapping SDSS DR4.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric and spectroscopic dataset (DR4/DR5/DR7) for cluster and field samples.[^raw]
- [ROSAT](../entities/rosat.md) — Source of X-ray luminosities ($L_X$) for cluster mass proxy analysis.[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Referenced for prior large-scale environment and SFR–density studies extending to low densities.[^raw]
- **NoSOCS** (`entities/nosocs`, candidate) — Optical cluster catalog from DPOSS/POSS-II forming the core of the cluster sample.[^raw]
- **CIRS** (`entities/cirs`, candidate) — X-ray-selected cluster infall catalog supplementing NoSOCS at high mass.[^raw]
- **DPOSS / POSS-II** (`entities/dposs`, candidate) — Digitized Second Palomar Observatory Sky Survey on which NoSOCS is based.[^raw]

## Concepts Covered

- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Extended to $R \gtrsim 3 \times R_{200}$ and low-density field regions across bright and faint luminosity bins.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Investigated via color $(u-r)$, $(g-r)_0$, and spectral $e_{\mathrm{class}}$ fractions, showing star formation halts prior to morphological transformation.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a mechanism stripping cold gas within $\sim R_{200}$ and hot gas haloes out to larger radii in cluster outskirts.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Cluster richness ($N_{\mathrm{gals}}$) and optical luminosity ($L_{\mathrm{opt}}$) estimated for the NoSOCS+CIRS sample.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Cited as the reason for excluding three interacting clusters (Abell 1035B, Abell 1291A, Abell 1291B) with biased $\sigma_P$ and mass estimates.[^raw]
- **Group Pre-processing** (`concepts/group-preprocessing`, candidate) — Central physical interpretation for why galaxy transformation occurs largely before accretion into massive clusters.[^raw]

## Limitations & Caveats

- **SDSS spectroscopic completeness and fiber collisions:** The sample is restricted to $z \le 0.100$ for $M_r \le M^*+1$ and $z \le 0.045$ for $M^*+1 < M_r \le M^*+3$ to avoid incompleteness biases; fiber collisions ($55''$ minimum separation, $\sim 6\%$ incompleteness) require nearest-neighbour redshift and magnitude substitution.[^raw]
- **Sample reduction from modified shifting gapper:** Requiring at least 10 members for virial analysis after setting $\Delta R_{\max} = 0.75 \times sep_{\mathrm{biw}}$ reduces the cluster sample from 180 to 152 systems, excluding some lower-mass groups.[^raw]
- **Projection-biased systems excluded:** Three interacting systems (Abell 1035B, Abell 1291A, Abell 1291B) are excluded due to projection-biased $\sigma_P$ and mass estimates.[^raw]
- **Concentration as a broad morphological cut:** Concentration $C$ does not provide as sharp a separation as $(u-r)$ or $e_{\mathrm{class}}$, and adopting $C = 2.6$ (versus the cluster-region median $C = 2.4$ at $u-r \sim 2.2$) trades completeness against contamination to remain consistent with literature conventions.[^raw]
- **Distinguishing internal vs. environmental processes:** For bright field galaxies, the observed density dependence cannot cleanly separate environmental effects from internal feedback processes.[^raw]

## Key Figures

- `fig01.eps` — Correlation between $(u-r)$ color and $e_{\mathrm{class}}$ and concentration $C$ for bright galaxies ($M_r \le M^*+1$) in cluster regions, illustrating population separation cuts.[^raw]
- `fig02.eps` — Same as `fig01.eps`, for faint galaxies ($M^*+1 < M_r \le M^*+3$).[^raw]
- `fig03.eps`–`fig15.eps` — Environmental variations of $F_B$, $F_L$, and $F_D$ and galaxy property relations ($e_{\mathrm{class}}$–$M_*$, $(g-r)_0$–$M_*$, color–size) across local density $\Sigma_5$, cluster radius $R/R_{200}$, stellar mass $M_*$, X-ray luminosity $L_X$, and velocity dispersion $\sigma_P$ (referenced in text via labels `fig:denbins`, `fig:denbins2`, `fig:radbins`, `fig:den_stmassbins`, `fig:rad_stmassbins`, `fig:lxbins`, `fig:lxbins2`, `fig:vdispbins`).[^raw]

[^raw]: Lopes, P. A. A. (2014). "NoSOCS in SDSS - IV. The role of environment beyond the extent of galaxy clusters." 2014MNRAS.437.2430L.
