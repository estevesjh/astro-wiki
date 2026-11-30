---
type: Source
title: "The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations"
description: "Introduces the MORIA extension to SPARTA to construct publicly available halo catalogs and compressed 2D HDF5 merger trees for 14 Erebos N-body simulations across multiple spherical overdensity, splashback, and subhalo mass definitions."
tags: ["simulations", "splashback-radius", "halo-catalogs"]
aliases: ["2020ApJS..251...17D", "2007.09149"]
bibcode: "2020ApJS..251...17D"
arxiv: "2007.09149"
doi: "10.3847/1538-4365/abbf51"
year: 2020
first_author: "Diemer, Benedikt"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJS..251...17D"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJS..251...17D"
    title: "The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations"
    author: "human:diemer"
    last_modified: "2020-01-01T00:00:00Z"
---

# Diemer (2020): The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations

## Summary
Dark matter halo studies—including halo mass functions, abundance matching, and halo occupation modeling—depend sensitively on how halo boundaries, masses, and host--subhalo classifications are defined.[^raw] Conventional spherical overdensity (SO) definitions ($R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, $R_{\rm 200m}$) suffer from pseudo-evolution, omit backsplash halos outside $R_{\rm vir}$, and miss mass stripping that begins near $2 R_{\rm vir}$, whereas the dynamically motivated splashback radius $R_{\rm sp}$ traces the first apocenter of orbiting particles and subhalos.[^raw] Because existing halo catalogs typically provide only one or a few definitions and a single set of host--subhalo relations, systematic comparisons across boundary definitions have been difficult.[^raw]

To address this gap, this paper introduces the **MORIA** (`entities/moria`, candidate) extension to the [SPARTA](../entities/sparta.md) particle-tracking framework, combining dynamically measured splashback and SO properties with [Rockstar](../entities/rockstar.md) catalogs and [Consistent-Trees](../entities/consistent-trees.md) merger trees across $14$ $N$-body simulations of the **Erebos** (`entities/erebos`, candidate) suite (plus three lower-resolution convergence test runs).[^raw] The resulting public catalogs include all-particle and bound-only SO masses, multiple apocenter-percentile splashback definitions ($R_{\rm sp,mn}$, $R_{\rm sp,50\%}$, $R_{\rm sp,75\%}$, $R_{\rm sp,90\%}$), a particle-tracking tracer mass definition ($M_{\rm \Delta,tcr}$) for subhalos, and separate host--subhalo relations for every boundary definition.[^raw]

In addition, the paper introduces a compressed two-dimensional HDF5 merger tree format that stores halo histories as 2D arrays indexed by snapshot and halo, updates the fitting model for the splashback--SO relation, and evaluates how dynamical $R_{\rm sp}$ percentiles relate to the steepest-slope radius $R_{\rm steep}$ in stacked density profiles.[^raw]

## Key Claims & Measurements
- The **Erebos** (`entities/erebos`, candidate) suite comprises $14$ production $N$-body simulations with $1024^3$ particles each (and three $256^3$ test runs `TestSim200`, `TestSim100`, and `TestSim50` with $193$, $96$, and $48$ snapshots): seven [WMAP](../entities/wmap.md)-cosmology boxes ($L = 31.25$ to $2000\,h^{-1}\,\mathrm{Mpc}$, $m_{\rm p} = 2.1 \times 10^6$ to $5.6 \times 10^{11}\,h^{-1}\,M_\odot$), three [Planck](../entities/planck.md)-cosmology boxes ($L = 125, 250, 500\,h^{-1}\,\mathrm{Mpc}$, $m_{\rm p} = 1.6 \times 10^8$ to $1.0 \times 10^{10}\,h^{-1}\,M_\odot$), and four self-similar Einstein--de Sitter power-law runs ($L = 100\,h^{-1}\,\mathrm{Mpc}$, spectral slopes $n = -1.0, -1.5, -2.0, -2.5$).[^raw]
- The [WMAP](../entities/wmap.md) simulations adopt $\Omega_{\rm m} = 0.27$, $\Omega_{\rm b} = 0.0469$, $h = 0.7$, $\sigma_8 = 0.82$, and $n_{\rm s} = 0.95$, while the [Planck](../entities/planck.md) simulations adopt $\Omega_{\rm m} = 0.32$, $\Omega_{\rm b} = 0.0491$, $h = 0.67$, $\sigma_8 = 0.834$, and $n_{\rm s} = 0.9624$.[^raw]
- Catalogs impose a cut of $N_{\rm 200m,peak} \ge 200$ particles, while splashback radii and masses are reliable for halos with $\ge 500$ (ideally $\ge 1000$) particles; combining boxes from $62.5$ to $2000\,h^{-1}\,\mathrm{Mpc}$ at $z = 0$ spans more than five orders of magnitude in resolved halo mass at a $1000$-particle threshold.[^raw]
- Gravitational unbinding has negligible impact on host halos but is critical for subhalos, where unbinding outcomes depend strongly on prior determination of halo membership.[^raw]
- Linear fits relating the dynamical-time accretion rate $\Gamma_{\rm dyn}$ to the fixed-redshift-interval accretion rate $\Gamma_{\rm DK14}$ in the [WMAP](../entities/wmap.md) sample yield $\Gamma_0 = [0.51, 1.43, 0.88]$ and $\gamma = [0.74, 0.53, 0.78]$ at $z = [1, 2, 4]$, while at $z = 0$ and $0.5$ the two definitions are virtually identical.[^raw]
- No single apocenter percentile reproduces the steepest-slope radius $R_{\rm steep}$ and mass $M_{\rm steep}$ across all accretion rates, halo masses, and redshifts; higher $\Gamma_{\rm dyn}$ shifts $R_{\rm steep}$ toward lower percentiles.[^raw]
- An updated model for the splashback--SO connection agrees within a few percent with the earlier [SPARTA](../entities/sparta.md) calibration despite algorithmic improvements.[^raw]

## Key Equations & Formalism
- Circular velocity at spherical overdensity $\Delta$:
  $$V_\Delta \equiv \sqrt{\frac{G M_\Delta}{R_\Delta}}$$
  where $M_\Delta$ is the mass enclosed within the spherical overdensity radius $R_\Delta$.[^raw]
- Peak height:
  $$\nu \equiv \nu_{\rm 200m} = \frac{\delta_{\rm c}}{\sigma(M_{\rm 200m}, z)}$$
  where $\delta_{\rm c}$ is the linear collapse threshold and $\sigma(M_{\rm 200m}, z)$ is the linear matter power spectrum variance computed using the Eisenstein & Hu (1998) transfer function.[^raw]
- Splashback overdensity with respect to the mean matter density $\rho_{\rm m}$:
  $$\Delta_{\rm sp} \equiv \frac{3 M_{\rm sp}}{4 \pi R_{\rm sp}^3 \rho_{\rm m}}$$
  where $M_{\rm sp}$ is the splashback mass estimated separately from the splashback radius $R_{\rm sp}$.[^raw]
- Dynamical crossing time and logarithmic mass accretion rate:
  $$t_{\rm dyn} \equiv \frac{2 R_{\rm 200m}}{V_{\rm 200m}}, \qquad \Gamma_{\rm dyn} = \frac{\Delta \log(M)}{\Delta \log(a)}$$
  where $t_{\rm dyn}$ is independent of halo mass and approaches $1/5$ of the Hubble time at high redshift, and $\Gamma_{\rm dyn}$ measures logarithmic mass growth over one dynamical time.[^raw]
- Linear conversion between dynamical and fixed-redshift-interval accretion rates:
  $$\Gamma_{\rm DK14} = \Gamma_0 + \gamma \Gamma_{\rm dyn}$$
  where $\Gamma_0$ and $\gamma$ are redshift-dependent linear fit coefficients used to map $\Gamma_{\rm dyn}$ onto the More et al. (2015) $R_{\rm steep}$ fitting formula.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho_{\rm m}$ | Mean matter density of the universe | comoving / physical density |
| $\rho_{\rm c}$ | Critical density of the universe | comoving / physical density |
| $R_{\rm X}$ | Halo boundary radius for definition $X$ ($R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, $R_{\rm 200m}$) | $h^{-1}\,\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $M_{\rm X}$ | Mass enclosed inside $R_{\rm X}$ | $h^{-1}\,M_\odot$ |
| $M_{\rm \Delta,all}$ | Spherical overdensity mass computed from all particles | $h^{-1}\,M_\odot$ |
| $M_{\rm \Delta,bnd}$ | Spherical overdensity mass computed from bound particles only | $h^{-1}\,M_\odot$ |
| $M_{\rm \Delta,tcr}$ | Spherical overdensity mass computed from subhalo tracer particles only | $h^{-1}\,M_\odot$ |
| $V_{\rm max}$, $V_{\rm peak}$ | Maximum circular velocity and its peak value over halo history | $\mathrm{km\,s^{-1}}$ |
| $\nu$ | Peak height $\delta_{\rm c} / \sigma(M_{\rm 200m}, z)$ | dimensionless |
| $R_{\rm sp}$ | Splashback radius ($R_{\rm sp,mn}$, $R_{\rm sp,50\%}$, $R_{\rm sp,75\%}$, $R_{\rm sp,90\%}$) | $h^{-1}\,\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $M_{\rm sp}$ | Splashback mass estimated separately from $R_{\rm sp}$ | $h^{-1}\,M_\odot$ |
| $\Delta_{\rm sp}$ | Splashback overdensity with respect to $\rho_{\rm m}$ | dimensionless |
| $t_{\rm dyn}$ | Dynamical crossing time $2 R_{\rm 200m} / V_{\rm 200m}$ | $\mathrm{Gyr}$ |
| $\Gamma_{\rm dyn}$ | Logarithmic mass accretion rate over $t_{\rm dyn}$ | dimensionless |

## Data, Mocks & Tools Used
- **Erebos** (`entities/erebos`, candidate) — $14$-simulation $N$-body suite ($1024^3$ particles, plus $3$ test runs) providing the particle snapshots.[^raw]
- [CAMB](../entities/camb.md) — generated initial linear matter power spectra for the $\Lambda$CDM simulations.[^raw]
- [2LPTic](../entities/2lptic.md) and [Gadget-2](../entities/gadget-2.md) — generated initial conditions and evolved the $N$-body simulations.[^raw]
- [Rockstar](../entities/rockstar.md) and [Consistent-Trees](../entities/consistent-trees.md) — constructed base 6D phase-space halo catalogs and merger trees.[^raw]
- [SPARTA](../entities/sparta.md) and **MORIA** (`entities/moria`, candidate) — tracked particle apocenters, computed SO and tracer masses, and recombined catalogs into 2D HDF5 merger trees.[^raw]
- [Colossus](../entities/colossus.md) — performed cosmological and fitting-function calculations.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — reference $\Lambda$CDM cosmology for seven **Erebos** (`entities/erebos`, candidate) boxes and three test runs.[^raw]
- [Planck](../entities/planck.md) — reference $\Lambda$CDM cosmology for three **Erebos** (`entities/erebos`, candidate) boxes.[^raw]
- [Bolshoi](../entities/bolshoi.md) — simulation whose WMAP7 cosmological parameters match the primary Erebos cosmology.[^raw]
- **SHELLFISH** (`entities/shellfish`, candidate) — 3D density-field splashback shell finder compared against [SPARTA](../entities/sparta.md) in visualizations.[^raw]
- [Subfind](../entities/subfind.md) — cited as an example of gravitational unbinding for subhalo mass definitions.[^raw]
- **gotetra** (`entities/gotetra`, candidate) — tetrahedron-based density field code used to render halo density visualizations.[^raw]

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — primary physical boundary definition measured from particle first-apocenter distributions and compared against $R_{\rm steep}$ and SO radii.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — key cosmological observable affected by halo boundary definition (investigated in companion work).[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — application requiring accurate separation of host halos and subhalos across boundary definitions.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — galaxy--halo connection modeling impacted by host--subhalo classification and mass definition.[^raw]
- **Spherical Overdensity Definitions** (`concepts/spherical-overdensity`, candidate) — comparison of $R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, and $R_{\rm 200m}$ thresholds and mass definitions.[^raw]
- **Subhalo Unbinding and Overmerging** (`concepts/subhalo-unbinding`, candidate) — numerical stripping, unbinding sensitivity, and tracer-particle subhalo mass definitions.[^raw]
- **Pseudo-Evolution of Halo Mass** (`concepts/pseudo-evolution`, candidate) — unphysical growth of SO radii/masses driven by evolving background reference densities.[^raw]

## Limitations & Caveats
- The $1024^3$ particle count per simulation limits the dynamic range of subhalo-to-host mass ratios within a single box compared to ultralarge $N$-body runs, and combining box sizes does not resolve small subhalos inside massive hosts.[^raw]
- The suite includes only two $\Lambda$CDM cosmologies ([WMAP](../entities/wmap.md) and [Planck](../entities/planck.md)), making it unsuitable for cosmological parameter forecasts.[^raw]
- Splashback radii and masses are only reliable for halos with at least $500$ (ideally $1000$) particles, and the $N_{\rm 200m,peak} \ge 200$ cut can introduce selection effects at the low-mass end.[^raw]
- All-particle SO and splashback definitions should be trusted only for host halos, whereas bound-only and tracer definitions are appropriate for subhalos.[^raw]
- Because of end-of-simulation apocenter corrections, splashback quantities should be used at $z \ge 0.13$ in the $\Lambda$CDM runs (or $\gtrsim 0.2\,t_{\rm dyn}$ before the final snapshot in general).[^raw]
- Sparse snapshot spacing in the self-similar runs ($\sim 4$ snapshots per $t_{\rm dyn}$) can bias splashback radii by a few percent.[^raw]
- A bug in the release causes ghost-halo positions to be missing at the final snapshot of each simulation.[^raw]

## Key Figures
- `density_halo_80623847_z_t030_w220.pdf` — projected density slab ($0.3\,R_{\rm 200m}$) at $z = 0$ for a slowly accreting $\sim 1.5 \times 10^{14}\,h^{-1}\,M_\odot$ halo from `L0125-WMAP7`, comparing SO circles ($R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, $R_{\rm 200m}$), [SPARTA](../entities/sparta.md) apocenter radii ($R_{\rm sp,mn}$, $R_{\rm sp,75\%}$, $R_{\rm sp,90\%}$), the More et al. (2015) $R_{\rm steep}$ prediction, and the **SHELLFISH** (`entities/shellfish`, candidate) 3D shell.[^raw]
- `density_halo_80304133_y_t030_w220.pdf` — companion projected density slab at $z = 0$ for a rapidly accreting $\sim 1.5 \times 10^{14}\,h^{-1}\,M_\odot$ halo from `L0125-WMAP7`, illustrating $R_{\rm 200m} \approx R_{\rm sp,75\%}$ and a less spherical **SHELLFISH** (`entities/shellfish`, candidate) shell.[^raw]
- `fitcomp_sp-apr-p50.pdf` — comparison of fitting functions for the 50th-percentile splashback definition.[^raw]
- `invalidfrac_R200c_all_spa_z013_wmap7.pdf`, `invalidfrac_R200m_all_spa_z013_wmap7.pdf`, `invalidfrac_R500c_all_spa_z013_wmap7.pdf`, `invalidfrac_Rvir_all_spa_z013_wmap7.pdf` — invalid/incomplete halo fraction diagnostics for all-particle SO definitions at $z = 0.13$ in the [WMAP](../entities/wmap.md) simulations.[^raw]
- `invalidfrac_Rsp-apr-p75_z013_wmap7.pdf`, `invalidfrac_Rsp-apr-p75_z220_wmap7.pdf`, `invalidfrac_Rsp-apr-p75_z400_wmap7.pdf`, `invalidfrac_Rsp-apr-p75_z220_selfsimilar.pdf` — invalid/incomplete halo fraction diagnostics for $R_{\rm sp,75\%}$ across redshifts ($z = 0.13, 2.2, 4.0$) in [WMAP](../entities/wmap.md) and self-similar runs.[^raw]
- `ratio_test100_M200m_bnd_spa_M200m_bnd_cat_pidcat_z00.pdf`, `ratio_test100_M500c_bnd_spa_M500c_bnd_cat_pidcat_z00.pdf` — comparison of bound-only SO masses ($M_{\rm 200m,bnd}$ and $M_{\rm 500c,bnd}$) between [SPARTA](../entities/sparta.md) and the base catalog in `TestSim100` at $z = 0$.[^raw]
- `ratio_wmap7_Msp-apr-p75_M200m_bnd_cat_pidcat_z01.pdf`, `ratio_wmap7_Msp-apr-p75_M200m_bnd_cat_pidcat_z40.pdf` — mass ratios between $M_{\rm sp,75\%}$ and bound $M_{\rm 200m}$ in the [WMAP](../entities/wmap.md) simulations at $z = 0.1$ and $z = 4.0$.[^raw]

[^raw]: Diemer, Benedikt (2020). "The Splashback Radius of Halos from Particle Dynamics. III. Halo Catalogs, Merger Trees, and Host-Subhalo Relations." 2020ApJS..251...17D.
