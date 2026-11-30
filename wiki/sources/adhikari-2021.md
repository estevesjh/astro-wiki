---
type: Source
title: "Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock"
description: "Measures galaxy number density profiles and the splashback radius in AdvACT SZ-selected clusters using DES galaxies, mapping color-split profile shapes to subhalo infall times to constrain cluster galaxy quenching timescales."
tags: ["cluster-astrophysics", "splashback-radius", "galaxy-quenching"]
aliases: ["2021ApJ...923...37A", "2008.11663"]
bibcode: "2021ApJ...923...37A"
arxiv: "2008.11663"
doi: "10.3847/1538-4357/ac0bbc"
year: 2021
first_author: "Adhikari, Susmita"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJ...923...37A"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJ...923...37A"
    title: "Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock"
    author: "human:adhikari"
    last_modified: "2021-01-01T00:00:00Z"
---

# Adhikari (2021): Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock

## Summary

This paper measures the projected number density profiles of galaxies and the splashback feature in massive galaxy clusters selected via the Sunyaev--Zeldovich (SZ) effect in the Advanced Atacama Cosmology Telescope (AdvACT / ACT DR5) survey, using optical galaxy data from the Dark Energy Survey (DES).[^raw] For the complete galaxy sample, the measured splashback radius is consistent with theoretical expectations from cold dark matter (CDM)-only $N$-body simulations.[^raw]

Splitting the galaxies by color reveals pronounced differences in the shapes of their projected density and logarithmic slope profiles.[^raw] Red and green-valley galaxies exhibit a splashback-like minimum in their density slope consistent with theoretical predictions, whereas the bluest galaxies display a weaker slope minimum at a smaller radius.[^raw] By mapping galaxies onto subhalos split by infall time in CDM-only $N$-body simulations (from the MultiDark / CosmoSim database), the authors show that the location of the steepest slope, $r_{\rm smin}$, traces a discontinuity in dark matter halo phase space between single-stream infall and multi-stream virialized orbits, enabling splashback to be used as a cosmic clock for galaxy quenching.[^raw]

## Key Claims & Measurements

- **Total-sample splashback radius:** For SZ-selected clusters in ACT DR5, the splashback radius measured using the complete galaxy sample is $2.4^{+0.3}_{-0.4}\ \mathrm{Mpc}\ h^{-1}$, consistent with theoretical expectations from CDM-only $N$-body simulations.[^raw]
- **Color-dependent slope minima ($r_{\rm smin}$):** Red galaxies show a sharp slope minimum at $2.2\ \mathrm{Mpc}\ h^{-1}$ (consistent with the total-sample splashback location, though deeper and sharper in the red sample), green galaxies show a splashback-like minimum consistent with theoretical predictions, and blue galaxies exhibit a weak minimum shifted to a smaller radius.[^raw]
- **Infall time estimates by galaxy color:** Mapping $r_{\rm smin}$ to simulated subhalos split by infall time indicates that red galaxies have resided in their host clusters for more than $3.2\ \mathrm{Gyr}$ on average, green galaxies for about $2.2\ \mathrm{Gyr}$ (at least $2.3\ \mathrm{Gyr}$ on average, having nearly reached apocenter), and blue galaxies are largely in the infall stream, have not reached splashback, and were likely accreted between $1.1$ and $1.5\ \mathrm{Gyr}$ ago.[^raw]
- **Quenching timescales from full radial profiles:** Fitting a simple quenching model to the full color fraction profiles between $0.5\ \mathrm{Mpc}\ h^{-1}$ and $2.6\ \mathrm{Mpc}\ h^{-1}$ yields a delay time $t_{\rm d} = 1.0^{+0.1}_{-0.3}\ \mathrm{Gyr}$ (comparable to the cluster pericenter crossing time) followed by rapid exponential quenching with timescale $t_{\rm q} = 0.6^{+0.1}_{-0.1}\ \mathrm{Gyr}$.[^raw]
- **Quenching outside the virial radius:** Using color ratio profiles outside the cluster virial radius (where satellite galaxies are likely to occupy group-sized halos), the total quenching time is longer, with $0.8 < t_{\rm d} < 2.7\ \mathrm{Gyr}$ and $t_{\rm q} < 0.7\ \mathrm{Gyr}$.[^raw]

## Key Equations & Formalism

*(Note: Explicit display equations from the body sections were not present in the truncated source excerpt; the key measured and fitted quantities from the provided text are summarized below.)*[^raw]

- **Splashback and slope-minimum scale:** The steepest-slope radius $r_{\rm smin}$ traces the phase-space boundary between the single-stream infall region and the multi-stream virialized region, yielding $r_{\rm smin} = 2.4^{+0.3}_{-0.4}\ \mathrm{Mpc}\ h^{-1}$ for the full sample and $r_{\rm smin} = 2.2\ \mathrm{Mpc}\ h^{-1}$ for red galaxies.[^raw]
- **Two-stage quenching parameterization:** Galaxy quenching in clusters is parameterized by a post-infall delay time $t_{\rm d} = 1.0^{+0.1}_{-0.3}\ \mathrm{Gyr}$ followed by an exponential quenching timescale $t_{\rm q} = 0.6^{+0.1}_{-0.1}\ \mathrm{Gyr}$ inside clusters (and $0.8 < t_{\rm d} < 2.7\ \mathrm{Gyr}$, $t_{\rm q} < 0.7\ \mathrm{Gyr}$ outside the virial radius).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\rm smin}$ | Radius of the steepest logarithmic density slope minimum | $\mathrm{Mpc}\ h^{-1}$ |
| $t_{\rm d}$ | Delay time between cluster infall and onset of quenching | $\mathrm{Gyr}$ |
| $t_{\rm q}$ | Exponential galaxy quenching timescale | $\mathrm{Gyr}$ |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $\Lambda\mathrm{CDM}$ | Standard cold dark matter cosmological model with a cosmological constant | model |

## Data, Mocks & Tools Used

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Provided the AdvACT (ACT DR5) SZ-selected galaxy cluster sample.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Provided optical galaxy photometry used to measure projected number density and color-fraction profiles; [DES Year 6](../entities/des-y6.md) is noted as a future extension to fainter galaxies.[^raw]
- [MultiDark / CosmoSim](../entities/multidark.md) — CDM-only $N$-body simulations used to build mock galaxy catalogs and map subhalo infall times to observed galaxy color profiles.[^raw]

## Entities Mentioned

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — AdvACT / ACT DR5 SZ-selected cluster catalog.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical galaxy survey data used for density and color profiles.[^raw]
- [DES Year 6](../entities/des-y6.md) — Upcoming DES release noted for probing fainter, lower-stellar-mass galaxies.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — Future low-mass X-ray cluster survey noted for extending the analysis.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Future SZ survey noted for extending the analysis to lower-mass clusters and groups.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Future SZ survey noted for extending the analysis to lower-mass clusters and groups.[^raw]

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — Measured at $2.4^{+0.3}_{-0.4}\ \mathrm{Mpc}\ h^{-1}$ for the total galaxy sample and used as a physical boundary and cosmic clock for cluster galaxy evolution.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Constrained via color-split density profiles and subhalo infall-time mapping to a delay time $t_{\rm d} = 1.0^{+0.1}_{-0.3}\ \mathrm{Gyr}$ and exponential timescale $t_{\rm q} = 0.6^{+0.1}_{-0.1}\ \mathrm{Gyr}$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context for SZ-selected massive clusters, halo accretion histories, and future optical/X-ray/SZ surveys.[^raw]

## Limitations & Caveats

- **Statistical-only error bars and CDM-only simulations:** Quoted uncertainties are statistical and derived from comparisons with $\Lambda$CDM simulations without baryons.[^raw]
- **Inner-radius baryonic systematics:** Baryonic physics can significantly affect galaxy distributions and subhalo orbits in the innermost radial bins, though restricting the primary analysis to cluster outskirts ($0.5\text{--}2.6\ \mathrm{Mpc}\ h^{-1}$) mitigates this sensitivity; comparison with hydrodynamic simulations is deferred to future work.[^raw]
- **Mass and redshift scope:** The analysis focuses on the most massive SZ-selected clusters and mean trends across redshift, without yet splitting quenching timescales by host cluster properties or stellar mass.[^raw]

## Key Figures

- `clusterdistribution.pdf` — Distribution of the cluster sample.[^raw]
- `slope_fit_advact_SNRgt4_m22_5.pdf` — Density slope profile fit for the AdvACT ($\mathrm{SNR} > 4$) cluster sample.[^raw]
- `frac_fit_3d_advact_model-fid.pdf` — 3D color fraction profile fit under the fiducial model for AdvACT clusters.[^raw]
- `sp_params_fraction_3d_quenching_SNRgt4_M19_87_model-fid.pdf` — Constraints on quenching model parameters from the 3D fraction profiles ($\mathrm{SNR} > 4$).[^raw]
- `chisq_a_new.pdf` — $\chi^2$ parameter constraints.[^raw]
- `chisq_comp.pdf` — Comparison of $\chi^2$ constraints (e.g., inner vs. outer radial regions).[^raw]
- `pericenters_splash.pdf` — Pericenter and splashback behavior of subhalos/galaxies.[^raw]
- `particle_prof.pdf` — Simulated dark matter particle density/slope profile.[^raw]
- `overdensity_1p0Mpc_z0_450-0_500.pdf` — Overdensity profile around $1.0\ \mathrm{Mpc}$ at $z \approx 0.45\text{--}0.50$.[^raw]
- `phase_colors1.pdf` — Phase-space distribution split by galaxy color.[^raw]
- `phase_ssm1.pdf` — Phase-space distribution illustrating single-stream and multi-stream regions.[^raw]
- `best_lin_comb.pdf` — Best linear combination fit to the profiles.[^raw]
- `simulationcallibration3_new.pdf` — Simulation calibration comparison.[^raw]

[^raw]: Adhikari, Susmita (2021). "Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock." 2021ApJ...923...37A.
