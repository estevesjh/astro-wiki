---
type: Source
title: "The Phase Space and Stellar Populations of Cluster Galaxies at z ~ 1: Simultaneous Constraints on the Location and Timescale of Satellite Quenching"
description: "Combines phase-space distributions of 424 spectroscopic galaxies in 9 GCLASS clusters at z ~ 1 with N-body zoom simulations and spectral fitting to constrain satellite quenching to a rapid timescale (0.1 < tau_Q < 0.5 Gyr) starting near 0.5 R_200."
tags: ["galaxy-clusters", "galaxy-quenching", "phase-space"]
aliases: ["2014ApJ...796...65M", "1402.7077"]
bibcode: "2014ApJ...796...65M"
arxiv: "1402.7077"
doi: "10.48550/arXiv.1402.7077"
year: 2014
first_author: "Muzzin, Adam"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014ApJ...796...65M"
sources:
  - id: "raw"
    resource: "../../raw/2014ApJ...796...65M"
    title: "The Phase Space and Stellar Populations of Cluster Galaxies at z ~ 1: Simultaneous Constraints on the Location and Timescale of Satellite Quenching"
    author: "human:muzzin"
    last_modified: "2014-01-01T00:00:00Z"
---

# Muzzin (2014): The Phase Space and Stellar Populations of Cluster Galaxies at z ~ 1: Simultaneous Constraints on the Location and Timescale of Satellite Quenching

## Summary
This paper investigates the velocity-versus-position phase space of $z \sim 1$ cluster galaxies using 424 spectroscopic redshifts across 9 clusters from the GCLASS survey, spanning halo masses $M_{200} \sim (1.0\text{--}20.0) \times 10^{14}\,M_{\odot}$. Galaxies are classified into quiescent, star-forming, and poststarburst populations using $[\mathrm{O\,II}]$ emission and $\mathrm{D}_n(4000)$. In normalized phase space ($v/\sigma_v$ versus $R/R_{200}$), the three populations occupy distinct regions: quiescent galaxies concentrate at small radii and low velocities, star-forming galaxies are broadly extended, and the 28 poststarburst galaxies trace a coherent ring-like structure at small radii and high velocities while avoiding the low-velocity core.[^raw]

To interpret this phase-space structure, the authors compare the observations—matched for spectroscopic targeting completeness—against dark-matter-only $N$-body zoom simulations of four massive clusters. Tracking subhalos after their first crossing of $R = 0.25$, $0.5$, and $1.0\,R_{200}$ in $0.2\ \mathrm{Gyr}$ steps shows that the observed poststarburst ring is reproduced only if satellite quenching begins near $R \sim 0.5\,R_{200}$ (roughly $0.7\ \mathrm{Gyr}$ after infall from $2.0\,R_{200}$) and proceeds rapidly over $0.1 < \tau_Q < 0.5\ \mathrm{Gyr}$. Independent spectral fitting of the stacked poststarburst spectrum yields a consistent linear quenching duration $\tau_Q = 0.4^{+0.3}_{-0.4}\ \mathrm{Gyr}$, pointing toward ram-pressure stripping of hot or cold gas as the dominant physical mechanism.[^raw]

## Key Claims & Measurements
- The spectroscopic sample comprises 424 cluster galaxies in 9 GCLASS clusters at $z \sim 1$ with halo masses $M_{200} \sim (1.0\text{--}20.0) \times 10^{14}\,M_{\odot}$, including 28 poststarburst galaxies.[^raw]
- Poststarburst galaxies are defined as quiescent galaxies without detected $[\mathrm{O\,II}]$ emission ($\mathrm{EW} \lesssim 1\text{--}3\,\text{\AA}$) that satisfy $\mathrm{D}_n(4000) < 1.45$; their stacked spectrum exhibits $\mathrm{EW}(\mathrm{H}_\delta) > 5\,\text{\AA}$.[^raw]
- Two-dimensional Kolmogorov-Smirnov (2D-KS) tests in $v/\sigma_v$ versus $R/R_{200}$ phase space reject the null hypothesis that poststarbursts are drawn from the same distribution as quiescent ($P = 0.038$, $\sim 2\sigma$) or star-forming ($P = 0.009$, $\sim 3\sigma$) galaxies.[^raw]
- Dark-matter-only zoom simulations (12.5 million particles per cluster, particle mass $6.16 \times 10^8\,M_{\odot}$, $M_{\mathrm{vir}} \sim 0.9\text{--}1.8 \times 10^{15}\,M_{\odot}$ at $z = 0$) reproduce the poststarburst phase-space ring when quenching begins at $R \sim 0.5\,R_{200}$ ($\sim 0.7\ \mathrm{Gyr}$ after infall from $2.0\,R_{200}$) with a quenching timescale $0.1 < \tau_Q < 0.5\ \mathrm{Gyr}$ (total time $\sim 1\ \mathrm{Gyr}$ after first infall).[^raw]
- Longer quenching timescales ($\tau_Q > 0.5\ \mathrm{Gyr}$) or quenching triggered at $R \sim R_{200}$ fail to reproduce the observed poststarburst phase-space distribution.[^raw]
- Fitting the stacked poststarburst spectrum with a linear quenching model yields a star-forming phase duration $t_1 = 2.3^{+0.5}_{-0.1}\ \mathrm{Gyr}$, quenching timescale $\tau_Q = 0.4^{+0.3}_{-0.4}\ \mathrm{Gyr}$, and post-quenching age $t_2 = 0.1^{+0.4}_{-0.1}\ \mathrm{Gyr}$.[^raw]
- Typical poststarburst stellar masses of a few $\times 10^{10}\,M_{\odot}$, cold gas fractions $f_{\mathrm{gas}} \sim 0.3$, and $\log(\mathrm{SSFR}) \sim -8.8$ imply a cold-gas consumption timescale of $\sim 0.5\ \mathrm{Gyr}$ if hot gas accretion is halted, leaving both hot-gas strangulation and cold-gas ram-pressure stripping plausible at $z \sim 1$.[^raw]

## Key Equations & Formalism
- **Poststarburst classification criteria** (quiescent galaxies lacking $[\mathrm{O\,II}]$ emission above the $\sim 1\text{--}3\,\text{\AA}$ EW detection limit):
  $$\mathrm{D}_n(4000) < 1.45, \qquad \mathrm{EW}([\mathrm{O\,II}]) \lesssim 1\text{--}3\,\text{\AA}$$
  where $\mathrm{D}_n(4000)$ measures the $4000\,\text{\AA}$ break strength as a proxy for young stellar populations.[^raw]
- **Normalized cluster phase-space coordinates** (combining the 9 clusters):
  $$\left(\frac{R}{R_{200}},\ \frac{v}{\sigma_v}\right)$$
  where $R$ is the projected clustercentric radius relative to the brightest cluster galaxy, $R_{200}$ is the cluster virial radius, $v$ is the line-of-sight velocity relative to the cluster, and $\sigma_v$ is the cluster velocity dispersion.[^raw]
- **Cold gas fraction** used to estimate gas consumption timescales:
  $$f_{\mathrm{gas}} = \frac{M_{\mathrm{gas}}}{M_{\mathrm{gas}} + M_{\mathrm{star}}}$$
  where $M_{\mathrm{gas}}$ is the cold gas mass and $M_{\mathrm{star}}$ is the galaxy stellar mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $R$ | Projected clustercentric radius relative to the BCG | Mpc or $R_{200}$ |
| $R_{200}$ | Cluster virial radius | Mpc |
| $M_{200}$ | Cluster halo mass within $R_{200}$ | $M_{\odot}$ |
| $v$ | Galaxy line-of-sight velocity relative to cluster | $\mathrm{km\,s^{-1}}$ or $\sigma_v$ |
| $\sigma_v$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $\mathrm{D}_n(4000)$ | $4000\,\text{\AA}$ spectral break index | dimensionless |
| $\tau_Q$ | Satellite quenching timescale (linear decline duration) | Gyr |
| $T$ | Simulation timestep after first crossing of quenching radius | Gyr |
| $t_1$ | Duration of normal star formation before quenching begins | Gyr |
| $t_2$ | Time elapsed since $\mathrm{SFR} = 0$ in poststarburst fit | Gyr |
| $A_V$ | V-band dust extinction | mag |
| $f_{\mathrm{gas}}$ | Cold gas mass fraction $M_{\mathrm{gas}}/(M_{\mathrm{gas}}+M_{\mathrm{star}})$ | dimensionless |
| $\mathrm{SSFR}$ | Specific star formation rate | $\mathrm{yr^{-1}}$ |

## Data, Mocks & Tools Used
- **GCLASS** (`entities/gclass`, candidate) — Spectroscopic sample of 424 cluster galaxies across 9 clusters at $z \sim 1$ selected from **SpARCS** (`entities/sparcs`, candidate) using observations from **Gemini Observatory** (`entities/gemini-observatory`, candidate).[^raw]
- Dark-matter-only $N$-body zoom simulations of four massive clusters (12.5 million particles per cluster, $6.16 \times 10^8\,M_{\odot}$ particle mass) drawn from a $512\,h^{-1}\,\mathrm{Mpc}^3$ parent volume, matched to GCLASS spectroscopic incompleteness.[^raw]

## Entities Mentioned
- **GCLASS** (`entities/gclass`, candidate) — Primary $z \sim 1$ spectroscopic cluster galaxy survey analyzed in this work.[^raw]
- **SpARCS** (`entities/sparcs`, candidate) — $42\,\mathrm{deg}^2$ optical/IR survey from which the GCLASS clusters were selected.[^raw]
- **Gemini Observatory** (`entities/gemini-observatory`, candidate) — Facility used to obtain the spectroscopic observations.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Constrains the radial location ($R \sim 0.5\,R_{200}$) and rapid timescale ($0.1 < \tau_Q < 0.5\ \mathrm{Gyr}$) of satellite quenching at $z \sim 1$.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Identified alongside hot-gas strangulation as the leading physical candidate given rapid quenching inside $R_{200}$.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Used as the cluster center reference for projected clustercentric radii $R/R_{200}$.[^raw]

## Limitations & Caveats
- The poststarburst sample contains only 28 galaxies out of 424 cluster members, limiting 2D-KS phase-space discrimination to the $\sim 2\sigma$ level.[^raw]
- The simulation comparison uses simplified toy models that assign a single quenching radius and timescale, assume a uniform stellar-to-halo mass ratio of 0.1, and do not model pre-quenched galaxies infalling from the field.[^raw]
- Selecting poststarbursts via $[\mathrm{O\,II}]$ non-detection and $\mathrm{D}_n(4000) < 1.45$ omits galaxies that quench on very long timescales as well as old galaxies that experience only minor star-formation rejuvenation before re-quenching.[^raw]
- At $z \sim 1$, the cold-gas consumption timescale ($\sim 0.5\ \mathrm{Gyr}$) overlaps the inferred quenching timescale ($0.1 < \tau_Q < 0.5\ \mathrm{Gyr}$), preventing a clean separation between hot-gas and cold-gas stripping from $z \sim 1$ data alone.[^raw]

## Key Figures
- `velocityposition3.eps` — Left: normalized $v/\sigma_v$ versus $R/R_{200}$ phase space of the 9 GCLASS clusters showing quiescent, star-forming, and poststarburst galaxies (which trace a ring avoiding the low-velocity core). Right: quiescent-to-star-forming and poststarburst-to-star-forming ratios in radial bins versus phase-space bins.[^raw]

[^raw]: Muzzin, Adam (2014). "The Phase Space and Stellar Populations of Cluster Galaxies at z ~ 1: Simultaneous Constraints on the Location and Timescale of Satellite Quenching." 2014ApJ...796...65M.
