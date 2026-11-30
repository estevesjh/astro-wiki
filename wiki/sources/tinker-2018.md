---
type: Source
title: "Halo histories versus galaxy properties at z = 0 II: large-scale galactic conformity"
description: "Uses SDSS DR7 group catalogs and mock catalogs to show that large-scale (> 1 Mpc) galactic conformity in central galaxy quenched fractions is minimal, and that previously reported signals are largely driven by satellite contamination."
tags: ["galaxy-evolution", "assembly-bias", "galactic-conformity"]
aliases: ["2018MNRAS.477..935T", "1702.01121"]
bibcode: "2018MNRAS.477..935T"
arxiv: "1702.01121"
doi: "10.48550/arXiv.1702.01121"
year: 2018
first_author: "Tinker, Jeremy L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.477..935T"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.477..935T"
    title: "Halo histories versus galaxy properties at z = 0 II: large-scale galactic conformity"
    author: "human:tinker"
    last_modified: "2018-01-01T00:00:00Z"
---

# Tinker (2018): Halo histories versus galaxy properties at z = 0 II: large-scale galactic conformity

## Summary

This paper investigates large-scale galactic conformity at $z = 0$ as a probe of halo [Assembly Bias](../concepts/assembly-bias.md) using volume-limited galaxy group catalogs constructed from [SDSS](../entities/sdss.md) DR7.[^raw] Focusing on projected separations $R_p > 1\ \mathrm{Mpc}$ to isolate correlations between distinct dark matter halos, the analysis measures the quenched fraction $f_{\mathrm{Q}}$ of central secondary galaxies around quenched versus star-forming "pure" central primary galaxies ($p_{\mathrm{sat}} < 0.01$) across the stellar mass range $10^{9.7} \le M_{\mathrm{gal}}/M_\odot \le 10^{10.9}$.[^raw] Across this mass range, the SDSS DR7 data show little to no statistically significant evidence for large-scale galactic conformity.[^raw]

To interpret these measurements, the study compares the observations against mock galaxy catalogs built on the **Chinchilla simulation** (`entities/chinchilla`, candidate) using the halo age-matching prescription, in which older halos are matched to more quenched galaxies at fixed stellar mass.[^raw] Strong age-matching models—using half-mass redshift $z_{\mathrm{half}}$, the standard formation epoch $a_c(M_{\mathrm{halo}})$, or fractional halo growth since $z = 0.8$—predict a $\gtrsim 3\sigma$ conformity signal that is inconsistent with the SDSS DR7 measurements.[^raw] By contrast, weaker age-matching implementations based on peak halo mass $a_c(M_{\mathrm{peak}})$ or short redshift baselines ($\Delta z = 0.1$) do not produce a detectable signal in SDSS data, indicating that galactic conformity is insensitive to weak assembly bias.[^raw]

Finally, the paper re-examines the strong large-scale conformity signal in specific star formation rates reported by Kauffmann et al. (2013) (K13) and the smaller 1–4% signal found in PRIMUS.[^raw] When the group catalog is used to remove the small fraction of satellite galaxies that pass the K13 isolation criterion, the K13 conformity signal largely disappears.[^raw] Furthermore, modest 2–5% conformity signals at $1 < R_p < 3\ \mathrm{Mpc}$ can arise without halo assembly bias—for instance, from backsplash/splashback galaxies or if passive and star-forming central galaxies of the same stellar mass occupy halos of different masses.[^raw]

## Key Claims & Measurements

- **No significant large-scale conformity in SDSS DR7:** Over $10^{9.7} \le M_{\mathrm{gal}}/M_\odot \le 10^{10.9}$ at scales $R_p > 1\ \mathrm{Mpc}$, there is minimal statistical evidence for any difference between the quenched fraction of central secondaries around quenched primaries ($f_{\mathrm{Q,r}}$) and star-forming primaries ($f_{\mathrm{Q,b}}$).[^raw]
- **Pure central selection removes group-finder bias:** Standard central classification ($p_{\mathrm{sat}} < 0.5$) suffers from satellite misclassification impurities; restricting primaries to "pure centrals" with $p_{\mathrm{sat}} < 0.01$ retains $\sim 90\%$ of centrals while increasing sample purity to $\sim 99\%$ and eliminating artificial conformity in mocks with no assembly bias.[^raw]
- **Strong age-matching models ruled out:** Halo age-matching models defined by $z_{\mathrm{half}}$, $a_c(M_{\mathrm{halo}})$, or halo growth since $z = 0.8$ predict a $\gtrsim 3\sigma$ conformity signal extending out to $10\ \mathrm{Mpc}$ and beyond, which is not observed in SDSS DR7.[^raw]
- **Weak age-matching models undetectable:** Age-matching models using $a_c(M_{\mathrm{peak}})$ (which removes tidal stripping and splashback artifacts) or short growth intervals ($\Delta z = 0.1$) produce conformity signals too weak to be detected in SDSS DR7.[^raw]
- **K13 conformity signal driven by satellite contamination:** The strong reduction in neighbor star formation rates around low-star-forming primaries reported by K13 is almost entirely eliminated when removing the small fraction of satellite galaxies not excluded by the K13 isolation criterion.[^raw]
- **Non-assembly-bias conformity at $1 < R < 3\ \mathrm{Mpc}$:** Small conformity signals (1–4% or 2–5% differences in neighbor quenched fractions, consistent with PRIMUS measurements at $0.2 < z < 1$) can be generated without halo assembly bias via differential halo occupation between passive and star-forming galaxies or splashback galaxies.[^raw]

## Key Equations & Formalism

- **Pure central and quenched galaxy selection criteria:**
  $$p_{\mathrm{sat}} < 0.01, \qquad D_n(4000) > 1.6$$
  where $p_{\mathrm{sat}}$ is the group-finder satellite probability (increasing central purity from the $p_{\mathrm{sat}} < 0.5$ baseline to $\sim 99\%$), and $D_n(4000) > 1.6$ marks the minimum between the red sequence and star-forming main sequence in MPA-JHU spectral reductions.[^raw]
- **Conformity pair-counting window:**
  $$R_p > 1\ \mathrm{Mpc}, \qquad \Delta v \le 500\ \mathrm{km\,s^{-1}}$$
  where $R_p$ is the projected separation and $\Delta v$ is the line-of-sight velocity difference between secondary central galaxies and primary pure-central galaxies in narrow ($0.1$ or $0.2\ \mathrm{dex}$) bins of fixed stellar mass $M_{\mathrm{gal}}$.[^raw]
- **Monotonic peak halo mass history:**
  $$M_{\mathrm{peak}}(z) = \max_{z' \ge z} M_{\mathrm{halo}}(z')$$
  where $M_{\mathrm{peak}}(z)$ is the highest halo mass attained at any redshift $\ge z$, removing artificial "old halo" rankings caused by tidal stripping or splashback encounters in $M_{\mathrm{halo}}(z)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\mathrm{gal}}$ | Galaxy stellar mass | $M_\odot$ |
| $M_{\mathrm{halo}}$ | Host dark matter halo mass | $M_\odot$ |
| $M_{\mathrm{peak}}(z)$ | Peak halo mass at any redshift $\ge z$ | $M_\odot$ |
| $p_{\mathrm{sat}}$ | Group-finder probability that a galaxy is a satellite | dimensionless; pure centrals $p_{\mathrm{sat}} < 0.01$ |
| $D_n(4000)$ | $4000\,\text{\AA}$ break spectral index used as quiescence proxy | dimensionless; quenched $D_n(4000) > 1.6$ |
| $f_{\mathrm{Q}}$ | Quenched fraction of galaxies | dimensionless |
| $f_{\mathrm{Q,r}}, f_{\mathrm{Q,b}}$ | Quenched fraction of secondaries around quenched vs. star-forming primaries | dimensionless |
| $f_{\mathrm{Q,cen}}$ | Quenched fraction of central galaxies | dimensionless |
| $R_p$ | Projected physical separation from primary galaxy | $\mathrm{Mpc}$ |
| $\Delta v$ | Line-of-sight velocity separation from primary galaxy | $\mathrm{km\,s^{-1}}$ |
| $z_{\mathrm{half}}$ | Halo half-mass formation redshift | dimensionless |
| $a_c$ | Halo formation epoch scale factor (Wechsler et al. 2002) | dimensionless |
| $n_{\mathrm{sat}}$ | Number of satellite galaxies per host halo | dimensionless |
| $\chi^2/\nu$ | Reduced chi-squared comparing $f_{\mathrm{Q,b}}$ and $f_{\mathrm{Q,r}}$ | dimensionless |

## Data, Mocks & Tools Used

- [SDSS](../entities/sdss.md) — DR7 spectroscopic sample, NYU Value-Added Galaxy Catalog (VAGC) stellar masses, and MPA-JHU $D_n(4000)$ measurements used to construct volume-limited group catalogs.[^raw]
- **Chinchilla simulation** (`entities/chinchilla`, candidate) — Primary $400\ h^{-1}\mathrm{Mpc}$ box ($2048^3$ particles, mass resolution $5.91 \times 10^8\ h^{-1}M_\odot$, flat $\Lambda$CDM with $\Omega_m = 0.286$, $\sigma_8 = 0.82$, $h = 0.7$, $n_s = 0.96$) used to build age-matching and no-assembly-bias mock catalogs covering $5{,}156\ \mathrm{deg}^2$ out to $z = 0.138$.[^raw]
- [MultiDark](../entities/multidark.md) — MultiDark Planck simulation used to construct mock galaxy samples at $z \sim 0.3$.[^raw]
- [Rockstar](../entities/rockstar.md) — Halo finder applied to the Chinchilla N-body simulation.[^raw]
- [Consistent Trees](../entities/consistent-trees.md) — Merger-tree code used to track halo mass growth and $M_{\mathrm{peak}}(z)$ histories.[^raw]

## Entities Mentioned

- [SDSS](../entities/sdss.md) — Source of DR7 galaxy group catalogs and spectral quiescence indicators.[^raw]
- **Chinchilla simulation** (`entities/chinchilla`, candidate) — Primary dark matter simulation for $z = 0$ mock group catalogs.[^raw]
- [MultiDark](../entities/multidark.md) — Simulation used for $z \sim 0.3$ mock comparisons.[^raw]
- [Bolshoi](../entities/bolshoi.md) — Simulation project acknowledged alongside MultiDark.[^raw]
- [Rockstar](../entities/rockstar.md) — Dark matter halo finder.[^raw]
- [Consistent Trees](../entities/consistent-trees.md) — Halo merger-tree tracking algorithm.[^raw]
- [PRIMUS](../entities/primus.md) — Higher-redshift galaxy survey ($0.2 < z < 1$) whose 1–4% conformity signal is compared to non-assembly-bias models.[^raw]

## Concepts Covered

- [Assembly Bias](../concepts/assembly-bias.md) — Tested at $z = 0$ via age-matching predictions for large-scale galactic conformity.[^raw]
- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Primary observable: correlation between quenched fractions of primary and secondary central galaxies at $R_p > 1\ \mathrm{Mpc}$.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Modeled as a largely stochastic process whose efficiency increases with halo mass rather than halo formation history at low $M_{\mathrm{gal}}$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Used to populate mock halos with centrals and satellites, and invoked via differential halo occupation between passive and star-forming centrals.[^raw]
- [Halo Model](../concepts/halo-model.md) — Framework distinguishing one-halo (central-satellite) from two-halo ($R_p > 1\ \mathrm{Mpc}$) conformity.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Splashback encounters strip halo mass ($M_{\mathrm{halo}} < M_{\mathrm{peak}}$), artificially inflating assembly bias in $M_{\mathrm{halo}}$-based age definitions and contributing to $1 < R < 3\ \mathrm{Mpc}$ conformity.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Mentioned in discussing AGN-heating models for small- and large-scale conformity.[^raw]

## Limitations & Caveats

- **Stellar mass as a proxy for halo mass:** Measurements are performed in bins of fixed stellar mass $M_{\mathrm{gal}}$ as an approximation to fixed halo mass; if passive and star-forming centrals at fixed $M_{\mathrm{gal}}$ occupy different halo masses, this can induce a small apparent conformity signal without assembly bias.[^raw]
- **Group-catalog halo mass bias:** Assigning halo masses from total group stellar mass assumes a near one-to-one relation between central $M_{\mathrm{gal}}$ and $M_{\mathrm{halo}}$ regardless of central color, potentially underestimating halo masses around quiescent centrals and overestimating them around star-forming centrals (affecting one-halo conformity studies).[^raw]
- **Degeneracy with quenching mass threshold:** Using conformity alone cannot distinguish whether central quenching probability is governed primarily by $M_{\mathrm{halo}}$ or $M_{\mathrm{gal}}$, nor can it cleanly separate weak assembly bias ($a_c(M_{\mathrm{peak}})$) from splashback galaxies and differential halo occupation.[^raw]
- **Satellite assembly bias excluded:** The mock catalogs assign satellite $M_{\mathrm{gal}}$ and $D_n(4000)$ independently of host halo age, though prior work indicates satellite assembly bias has minimal impact on large-scale conformity.[^raw]

## Key Figures

- `conformity_tests.pdf` — Conformity signal ($f_{\mathrm{Q}}$ vs. $R_p$) around $M_{\mathrm{gal}} = 10^{10}\ M_\odot$ primaries in SDSS and a no-assembly-bias mock, showing that restricting primaries to pure centrals ($p_{\mathrm{sat}} < 0.01$) eliminates group-finder misclassification bias.[^raw]
- `conformity_age_m50.pdf` — Conformity predictions in $\log M_{\mathrm{gal}}/M_\odot = [9.7, 9.9]$ across age-matching definitions (fractional growth baselines vs. $z_{\mathrm{half}}$, $a_c(M_{\mathrm{halo}})$, and $a_c(M_{\mathrm{peak}})$).[^raw]
- `conformity_data.pdf` — Measured SDSS DR7 conformity signal across stellar mass bins compared against $\Delta z = 0.8$ and $a_c(M_{\mathrm{peak}})$ age-matching predictions, with jackknife errors and $\chi^2/\nu$ values.[^raw]
- `chi2.pdf` — Present in the raw figure set (from truncated middle sections of the source text).[^raw]
- `gk_conformity.pdf` — Present in the raw figure set (from truncated middle sections of the source text).[^raw]
- `gk_groups.pdf` — Present in the raw figure set (from truncated middle sections of the source text).[^raw]
- `gk_tests.pdf` — Present in the raw figure set (from truncated middle sections of the source text).[^raw]

[^raw]: Tinker, Jeremy L. (2018). "Halo histories versus galaxy properties at z = 0 II: large-scale galactic conformity." 2018MNRAS.477..935T.
