---
type: Source
title: "The ROCKSTAR Phase-space Temporal Halo Finder and the Velocity Offsets of Cluster Cores"
description: "Introduces the massively parallel 7D (6D phase-space plus time) ROCKSTAR halo finder and demonstrates coherent velocity offsets up to ~350 km/s between cluster cores and bulk halo velocities."
tags: ["simulations", "halo-finding", "cluster-dynamics"]
aliases: ["2013ApJ...762..109B", "1110.4372"]
bibcode: "2013ApJ...762..109B"
arxiv: "1110.4372"
doi: "10.1088/0004-637X/762/2/109"
year: 2013
first_author: "Behroozi, Peter S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...762..109B"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...762..109B"
    title: "The ROCKSTAR Phase-space Temporal Halo Finder and the Velocity Offsets of Cluster Cores"
    author: "human:behroozi"
    last_modified: "2013-01-01T00:00:00Z"
---

# Behroozi (2013): The ROCKSTAR Phase-space Temporal Halo Finder and the Velocity Offsets of Cluster Cores

## Summary
This paper presents [ROCKSTAR](../entities/rockstar.md) (Robust Overdensity Calculation using K-Space Topologically Adaptive Refinement), an adaptive hierarchical friends-of-friends (FOF) halo finder operating in six phase-space dimensions and one time dimension.[^raw] Unlike grid-based phase-space algorithms, [ROCKSTAR](../entities/rockstar.md) first divides the simulation volume into 3D FOF groups for parallelization, normalizes particle positions and velocities by each group's dispersions, and adaptively selects a 6D linking length so that 70% of particles link into subgroups at each refinement level.[^raw] Seed halos are placed at the lowest substructure levels, particles are assigned hierarchically in phase space, unbound particles are removed, and temporal consistency across timesteps is enforced in conjunction with a companion merger-tree code.[^raw]

Designed for next-generation cosmological surveys requiring 1%-level theoretical precision in the [Halo Mass Function](../concepts/halo-mass-function.md) and clustering statistics, the algorithm is grid-independent, orientation-independent, and massively parallel (scaling up to $10^5$ CPUs and $>10^{10}$ particles).[^raw] Using this framework on the [Bolshoi Simulation](../entities/bolshoi.md) and **Consuelo Simulation** (`entities/consuelo`, candidate), the authors also investigate the radial velocity structure of dark matter halos and show that halo cores ($r < 0.1 R_\mathrm{vir}$) exhibit systematic, coherent velocity offsets relative to the halo bulk-averaged velocity.[^raw]

## Key Claims & Measurements
- **Computational scaling and resource efficiency:** [ROCKSTAR](../entities/rockstar.md) scales up to $10^5$ CPUs on simulations exceeding $10^{10}$ particles, requiring $10$ CPU hours and $60\ \mathrm{GB}$ of memory per billion particles analyzed.[^raw]
- **Adaptive linking fraction:** At each hierarchical phase-space refinement level, the 6D linking length is adaptively chosen such that $70\%$ of the parent group's particles are linked into subgroups.[^raw]
- **Core-bulk velocity offset plateau:** Within $r < 0.1\text{--}0.2 R_\mathrm{vir}$ (for halos with $M > 10^{13}\ M_\odot$), the radially averaged velocity offset relative to the bulk velocity plateaus, consistent with tidal stripping removing $\sim 90\%$ of satellite mass/momentum at $r > 0.3 R_\mathrm{vir,host}$ and another $9\%$ by $0.1 R_\mathrm{vir,host}$ (for a $c=10$ satellite falling into a $c=5$ host).[^raw]
- **Absence of a zero-offset shell:** Across the complete $z=0$ Bolshoi sample with $10^{14} \le M / M_\odot \le 3 \times 10^{14}$, only $\ll 1\%$ of halos have any radial bin where the shell-averaged velocity matches the bulk velocity to better than $20\ \mathrm{km\ s^{-1}}$, with typical offsets of $\sim 100\ \mathrm{km\ s^{-1}}$ and scatter of $\sim 0.3\ \mathrm{dex}$.[^raw]
- **Cluster-scale core velocity offsets:** At $z=0$, the mean core-bulk velocity offset scales as $M^{0.43}$ (steeper than $\sigma_v \propto M^{1/3}$), reaching $\sim 350\ \mathrm{km\ s^{-1}}$ for massive $M \sim 2 \times 10^{15}\ M_\odot$ clusters (corresponding to $\sim 10\text{--}20\%$ of $\sigma_v$), and increases further at higher redshifts.[^raw]

## Key Equations & Formalism
- **Empirical $z=0$ core-bulk velocity offset scaling relation:**
  $$\sqrt{\langle \Delta V^2 \rangle} = 5\ \mathrm{km\ s^{-1}} \left(\frac{M}{10^{11}\ M_\odot}\right)^{0.43}$$
  where $\sqrt{\langle \Delta V^2 \rangle}$ is the root-mean-square velocity offset between the inner halo core ($r < 0.1 R_\mathrm{vir}$) and the bulk-averaged halo velocity, and $M$ is the halo mass.[^raw]
- **Circular velocity reference scale (from comparison with Gao & White 2006):**
  $$V_{200} = \sqrt{\frac{G M_{200}}{r_{200}}}$$
  where $M_{200}$ and $r_{200}$ are the mass and radius enclosing $200$ times the critical density; both $V_{200}$ and the velocity dispersion $\sigma_v$ scale as $M^{1/3}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\mathrm{vir}$ | Virial halo mass | $M_\odot$ |
| $R_\mathrm{vir}$ | Virial radius of the host halo | $\mathrm{kpc}$ or $h^{-1}\ \mathrm{Mpc}$ |
| $v_\mathrm{max}$ | Maximum circular velocity | $\mathrm{km\ s^{-1}}$ |
| $M_\mathrm{acc},\ M_\mathrm{peak},\ M_\mathrm{now}$ | Halo mass at accretion, peak, and present day | $M_\odot$ |
| $v_\mathrm{max}^\mathrm{acc},\ v_\mathrm{max}^\mathrm{peak},\ v_\mathrm{max}^\mathrm{now}$ | Maximum circular velocity at accretion, peak, and present day | $\mathrm{km\ s^{-1}}$ |
| $c$ | Halo concentration parameter | dimensionless |
| $\Delta V$ | Core-bulk velocity offset ($r < 0.1 R_\mathrm{vir}$ vs. bulk) | $\mathrm{km\ s^{-1}}$ |
| $\sigma_v$ | Halo velocity dispersion ($\propto M^{1/3}$) | $\mathrm{km\ s^{-1}}$ |
| $V_{200}$ | Circular velocity at $r_{200}$ | $\mathrm{km\ s^{-1}}$ |
| $H_0,\ h$ | Hubble constant and dimensionless parameter | $70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$, $h = 0.7$ |

## Data, Mocks & Tools Used
- [ROCKSTAR](../entities/rockstar.md) — Adaptive 6D phase-space + temporal halo finder introduced and benchmarked in this work.[^raw]
- [SUBFIND](../entities/subfind.md) — Position-space FOF substructure finder compared against [ROCKSTAR](../entities/rockstar.md) on the Bolshoi simulation.[^raw]
- [Bolshoi Simulation](../entities/bolshoi.md) — $\sim 10^{10}$-particle cosmological $N$-body simulation used for substructure and core-bulk velocity offset tests.[^raw]
- **Consuelo Simulation** (`entities/consuelo`, candidate) — Lower-resolution cosmological simulation used to test mass- and substructure-resolution dependence of core velocity offsets.[^raw]
- **LasDamas Simulations** (`entities/lasdamas`, candidate) — 200 boxes of $1\text{--}4 \times 10^9$ particles each analyzed with [ROCKSTAR](../entities/rockstar.md).[^raw]
- **Aquarius Simulation** (`entities/aquarius`, candidate) — Halos A-1 through A-5 (up to $1.4 \times 10^9$ particles in a single halo) used for high-resolution testing.[^raw]
- **RHAPSODY** (`entities/rhapsody`, candidate) — $\sim 100$ high-resolution cluster halos analyzed with [ROCKSTAR](../entities/rockstar.md).[^raw]

## Entities Mentioned
- [ROCKSTAR](../entities/rockstar.md) — Primary halo finder developed in this paper.[^raw]
- [SUBFIND](../entities/subfind.md) — Benchmark FOF-based substructure finder.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic survey motivating $1\%$-level halo mass function and clustering accuracy.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Imaging survey for which $2048^3$ simulated sky catalogs were processed with [ROCKSTAR](../entities/rockstar.md).[^raw]
- [eROSITA](../entities/erosita.md) — X-ray cluster survey motivating precision halo modeling.[^raw]
- [Planck](../entities/planck.md) — CMB mission motivating precision cosmological constraints.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Wide-field survey motivating precision halo catalogs.[^raw]
- [JWST](../entities/jwst.md) — Space observatory motivating galaxy-halo connection modeling.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation survey motivating $1\%$-level theoretical halo precision.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Simulation used in prior work (Gao & White 2006) on core-bulk velocity offsets.[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Motivation for reducing $5\text{--}10\%$ halo-finder systematics down to the $1\%$ level for dark energy constraints.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological parameter constraints limited by theoretical halo-finding uncertainties.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Impact of baryons on inner dark matter halo profiles and the matter power spectrum, plus central galaxy-halo position/velocity offsets.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Related breakdown between halo center definitions and central galaxy positions/velocities in dense cluster cores.[^raw]

## Limitations & Caveats
- Dark-matter-only $N$-body simulations neglect baryonic effects on inner halo density profiles, the matter power spectrum, and central galaxy-halo position/velocity offsets.[^raw]
- Mass resolution limits prevent robustly testing the $r < 0.1\text{--}0.2 R_\mathrm{vir}$ core velocity offset plateau for halos below $M \sim 10^{13}\ M_\odot$; lower-resolution runs (e.g., Consuelo vs. Bolshoi) resolve less substructure and yield velocity estimates slightly closer to the bulk average.[^raw]
- Using the bulk-averaged halo velocity to model galaxy peculiar velocities in cluster redshift surveys or kinetic Sunyaev-Zel'dovich observations introduces systematic errors up to $\sim 350\ \mathrm{km\ s^{-1}}$ at $z=0$ and larger at high redshift.[^raw]

## Key Figures
- `100.pdf`, `10k.pdf`, `100k.pdf` — Particle-resolution / substructure test figures from the raw directory.[^raw]
- `boundfrac_diff_corr_3_10k.pdf`, `boundfrac_diff_corr_3_100k.pdf`, `boundfrac_diff_mass_3.pdf` — Subhalo bound-fraction difference comparisons across particle resolutions and halo masses.[^raw]
- `completeness_13.5.pdf` — Substructure completeness test figure.[^raw]
- `cv_compare_12_highz.pdf`, `cv_compare_13_highz.pdf`, `cv_compare_14_highz.pdf` — Radial core-to-bulk velocity offset profiles across halo mass bins ($10^{12}$, $10^{13}$, $10^{14}\ M_\odot$) and redshifts.[^raw]
- `cv_compare_x_all.pdf`, `cv_compare_x_self.pdf`, `cv_compare_z_all.pdf` — Individual $z=0$ Bolshoi cluster ($10^{14}\text{--}3\times 10^{14}\ M_\odot$) radial velocity component offsets ($x$- and $z$-components) with and without substructure.[^raw]
- `cv_vs_bv.pdf`, `cv_vs_bv_all_scatter.pdf` — Mean core-bulk velocity offset vs. halo mass and conditional density scatter plots for $z=0$ halos.[^raw]

[^raw]: Behroozi, Peter S. (2013). "The ROCKSTAR Phase-space Temporal Halo Finder and the Velocity Offsets of Cluster Cores." 2013ApJ...762..109B.
