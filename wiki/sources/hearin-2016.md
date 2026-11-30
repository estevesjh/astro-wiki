---
type: Source
title: "On the physical origin of galactic conformity"
description: "Demonstrates using the Bolshoi N-body simulation that dark matter halo mass accretion rates are correlated out to 10 Mpc due to shared large-scale tidal environments, providing a physical origin for 2-halo galactic conformity and predicting its rapid decline by z >= 1."
tags: ["galaxy-evolution", "assembly-bias", "galactic-conformity"]
aliases: ["2016MNRAS.461.2135H", "1504.05578"]
bibcode: "2016MNRAS.461.2135H"
arxiv: "1504.05578"
doi: "10.48550/arXiv.1504.05578"
year: 2016
first_author: "Hearin, Andrew P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.461.2135H"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.461.2135H"
    title: "On the physical origin of galactic conformity"
    author: "human:hearin"
    last_modified: "2016-01-01T00:00:00Z"
---

# Hearin (2016): On the physical origin of galactic conformity

## Summary

Observations in [SDSS](../entities/sdss.md) have revealed "2-halo galactic conformity," in which the specific star formation rates (SSFRs) of central galaxies correlate with those of neighboring galaxies out to projected separations of $\approx 4\,\mathrm{Mpc}$, well beyond the virial radius of any individual halo.[^raw] Using host halos in the [Bolshoi](../entities/bolshoi.md) dark matter N-body simulation, this paper investigates whether correlations in dark matter halo mass accretion rates ($\mathrm{MAR}$) can explain this large-scale conformity signal.[^raw]

The authors show that pairs of host halos exhibit correlated mass accretion rates—termed *halo accretion conformity*—out to separations of $\sim 10\,\mathrm{Mpc}$, exceeding thirty times the virial radius of either halo.[^raw] Because direct tidal interactions between such distant pairs are negligible, the correlation arises instead because neighboring halos evolve within the same large-scale tidal environment, quantified via the minimum Hill radius $R_{\mathrm{hill-min}}$ imposed by surrounding more-massive tertiary halos.[^raw] In over-dense environments, nearby tertiaries produce strong tidal fields ($R_{\mathrm{hill-min}} \lesssim 3 R_{\mathrm{vir}}$) that stifle accretion onto both primary and secondary halos, whereas halos in under-dense, void-like environments remain relatively isolated and accrete more rapidly.[^raw]

Because lower-mass halos ($M_{\mathrm{vir}} < M_{\mathrm{coll}}$) are more susceptible to external tidal forces than massive halos, halo accretion conformity weakens with increasing halo mass, reproducing the qualitative mass and scale dependence seen in [SDSS](../entities/sdss.md) central-galaxy conformity.[^raw] Assuming central galaxy SFR is coupled to host halo $\mathrm{MAR}$, the authors demonstrate that halo accretion conformity and [Assembly Bias](../concepts/assembly-bias.md) are alternative statistical quantifications of the same underlying tidal physics, and predict that 2-halo (and potentially 1-halo) galactic conformity should weaken rapidly with redshift and drop to undetectable levels by $z \gtrsim 1$.[^raw]

## Key Claims & Measurements

- **Large-scale halo accretion conformity:** Host halo mass accretion rates are correlated out to separations of $R \sim 10\,\mathrm{Mpc}$ (more than $30\,R_{\mathrm{vir}}$), with fast-accreting primary halos surrounded by fast-accreting secondaries and slow-accreting primaries surrounded by slow-accreting secondaries.[^raw]
- **Tidal suppression threshold:** For $z=0$ secondary halos with $M_{\mathrm{vir}} \approx 10^{11}\,M_\odot$, $\mathrm{MAR}$ depends only weakly on environment for $R_{\mathrm{hill-min}} \gtrsim 3\,R_{\mathrm{vir}}$, but drops precipitously for $R_{\mathrm{hill-min}} \lesssim 3\,R_{\mathrm{vir}}$; on average, halos with $R_{\mathrm{hill-min}} \lesssim R_{\mathrm{vir}}$ have accreted no mass over the past dynamical time ($\tau_{\mathrm{dyn}} \approx 2\,\mathrm{Gyr}$ at $z=0$).[^raw]
- **Mass dependence and collapse scale:** The tidal suppression of $\mathrm{MAR}$ is strong below the $z=0$ collapse mass $M_{\mathrm{coll}} \approx 10^{12.6}\,M_\odot$ and weak for $M_{\mathrm{vir}} > M_{\mathrm{coll}}$; consequently, conformity is strongest for $10^{12}\,M_\odot$ primaries with $10^{11}\,M_\odot$ secondaries and roughly half as strong for $10^{13}\,M_\odot$ primaries (virial radius $\sim 0.6\,\mathrm{Mpc}$).[^raw]
- **Equivalence to assembly bias:** Early-forming, slow-accreting halos cluster more strongly in denser environments with stronger tidal fields, meaning galactic conformity and [Assembly Bias](../concepts/assembly-bias.md) are alternative statistical manifestations of the same large-scale tidal physics.[^raw]
- **Timescale sensitivity:** Halo accretion conformity weakens when $\mathrm{MAR}$ is averaged over timescales $\tau \lesssim 1\,\mathrm{Gyr}$ and essentially vanishes when using an instantaneous snapshot-to-snapshot accretion rate.[^raw]
- **Redshift evolution predictions:** Because $M_{\mathrm{coll}}(z)$ decreases with redshift, fixed-mass halos become less sensitive to external tides at earlier times; a conformity strength observed at $4\,\mathrm{Mpc}$ at $z=0$ is matched at $\sim 2.2\,\mathrm{Mpc}$ (comoving) at $z=0.5$ for $10^{12}\,M_\odot$ primaries with $10^{11}\,M_\odot$ secondaries, and both 2-halo and 1-halo conformity are predicted to become undetectable by $z \gtrsim 1$.[^raw]

## Key Equations & Formalism

- **Halo mass accretion rate** over one dynamical time $\tau_{\mathrm{dyn}} = (G\Delta_{\mathrm{vir}}\rho_{\mathrm{crit}})^{-1/2}$:
  $$\mathrm{MAR} \equiv \frac{M_{\mathrm{vir}}(t_1 - \tau_{\mathrm{dyn}}(t_1)) - M_{\mathrm{vir}}(t_1)}{\tau_{\mathrm{dyn}}(t_1)}$$
  where $M_{\mathrm{vir}}(t_1 - \tau_{\mathrm{dyn}}(t_1))$ is the main progenitor virial mass identified by [ROCKSTAR](../entities/rockstar.md) and $\Delta_{\mathrm{vir}}$ is the virial overdensity.[^raw]
- **Hill radius** of a secondary halo of mass $M_{\mathrm{sec}}$ and virial radius $R_{\mathrm{sec}}$ at physical separation $D$ from a primary halo of mass $M_{\mathrm{prim}} > M_{\mathrm{sec}}$ and virial radius $R_{\mathrm{prim}}$:
  $$R_{\mathrm{hill}} = D \left(\frac{M_{\mathrm{sec}}}{3 M_{\mathrm{prim}}}\right)^{1/3} = R_{\mathrm{sec}} \left(\frac{D}{\sqrt[3]{3}\,R_{\mathrm{prim}}}\right)$$
  bounding the region within which newly infalling particles have stable circular orbits around the secondary.[^raw]
- **Minimum Hill radius** quantifying the local large-scale tidal field strength from all more-massive neighbors:
  $$R_{\mathrm{hill-min}} \equiv \min\{R_{\mathrm{hill}}\}_{M > M_{\mathrm{sec}}}$$
  where $R_{\mathrm{hill-min}} \lesssim 3\,R_{\mathrm{vir}}$ marks strong tidal suppression of accretion.[^raw]
- **Redshift- and scale-dependent conformity strength** (upper-to-lower quartile ratio $S_g(R, z)$ for $M_{\mathrm{prim}} \approx 10^{12}\,M_\odot$ and $M_{\mathrm{sec}} \approx 10^{11}\,M_\odot$):
  $$S_g(R, z) \approx 1 + A(z)(R + 1.65)^{B(z)}$$
  where $A(z) = 15.8 - 6.5z$, $B(z) = -2.8 - 0.67z$, and $R$ is the comoving separation between primary and secondary.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{MAR}$ | Halo mass accretion rate over one dynamical time | $M_\odot\,\mathrm{yr}^{-1}$ (or $M_\odot\,\mathrm{Gyr}^{-1}$) |
| $M_{\mathrm{vir}}$ | Halo virial mass | $M_\odot$ |
| $R_{\mathrm{vir}}$ | Halo virial radius | $\mathrm{Mpc}$ (or $h^{-1}\,\mathrm{kpc}$) |
| $\tau_{\mathrm{dyn}}$ | Halo dynamical time, $(G\Delta_{\mathrm{vir}}\rho_{\mathrm{crit}})^{-1/2}$ | $\mathrm{Gyr}$ ($\approx 2\,\mathrm{Gyr}$ at $z=0$) |
| $\Delta_{\mathrm{vir}}$ | Virial overdensity relative to critical density | dimensionless |
| $D$ | Three-dimensional separation between primary and secondary halos | $\mathrm{Mpc}$ |
| $M_{\mathrm{prim}}, M_{\mathrm{sec}}$ | Virial masses of the primary and secondary halos ($M_{\mathrm{prim}} > M_{\mathrm{sec}}$) | $M_\odot$ |
| $R_{\mathrm{hill}}$ | Hill radius of the secondary halo due to a more massive neighbor | $\mathrm{Mpc}$ |
| $R_{\mathrm{hill-min}}$ | Minimum Hill radius over all neighbors with $M > M_{\mathrm{sec}}$ | $\mathrm{Mpc}$ |
| $M_{\mathrm{coll}}$ | Halo model collapse mass ($\approx 10^{12.6}\,M_\odot$ at $z=0$) | $M_\odot$ |
| $R_p$ | Projected separation between galaxies | $\mathrm{Mpc}$ |
| $S_g(R, z)$ | Galactic conformity strength (upper-to-lower quartile ratio) | dimensionless |

## Data, Mocks & Tools Used

- [Bolshoi](../entities/bolshoi.md) — Dark matter N-body simulation ($2048^3$ particles in a $250\,h^{-1}\,\mathrm{Mpc}$ box; mass resolution $1.36 \times 10^8\,h^{-1}\,M_\odot$, force resolution $1\,h^{-1}\,\mathrm{kpc}$) adopting a flat $\Lambda$CDM cosmology ($\Omega_M = 0.27$, $\Omega_\Lambda = 0.73$, $h = 0.7$, $\sigma_8 = 0.82$, $n_s = 0.95$) similar to [WMAP](../entities/wmap.md) (WMAP9).[^raw]
- [ART (Adaptive Refinement Tree)](../entities/art.md) — N-body code used to run the [Bolshoi](../entities/bolshoi.md) simulation.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Phase-space halo finder used to identify host halos and virial masses.[^raw]
- [Consistent Trees](../entities/consistent-trees.md) — Merger tree algorithm used to link host halos to their main progenitors across snapshots.[^raw]

## Entities Mentioned

- [Bolshoi](../entities/bolshoi.md) — Primary N-body simulation used to measure halo accretion conformity.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Halo finder used for host halo catalogs.[^raw]
- [Consistent Trees](../entities/consistent-trees.md) — Merger tree builder used to compute $\mathrm{MAR}$.[^raw]
- [SDSS](../entities/sdss.md) — Source of low-redshift 2-halo galactic conformity observations out to $R_p \approx 4\,\mathrm{Mpc}$.[^raw]
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation noted as under-predicting the observed [SDSS](../entities/sdss.md) 2-halo conformity signal.[^raw]
- [DEEP2](../entities/deep2.md) — Spectroscopic survey cited as able to test high-redshift ($z \sim 0.5$) conformity predictions.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmology noted as closely matching the [Bolshoi](../entities/bolshoi.md) cosmological parameters.[^raw]
- [ART (Adaptive Refinement Tree)](../entities/art.md) — Simulation code used for [Bolshoi](../entities/bolshoi.md).[^raw]
- [PRIMUS](../entities/primus.md) — Redshift survey cited for testing conformity out to $z \sim 0.5$.[^raw]
- **VIPERS** (`entities/vipers`, candidate) — Redshift survey cited for testing conformity out to $z \sim 0.5$.[^raw]

## Concepts Covered

- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Correlation of SSFRs and halo mass accretion rates between neighboring central galaxies/host halos out to $\sim 4\text{--}10\,\mathrm{Mpc}$ (2-halo conformity) as well as within single halos (1-halo conformity).[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Dependence of halo clustering on assembly history ($\mathrm{MAR}$, $z_{\mathrm{form}}$) at fixed mass, shown to be the same underlying tidal phenomenon as halo accretion conformity.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Suppression of star formation linked to tidal suppression of halo dark matter and baryonic gas accretion.[^raw]
- [Halo Model](../concepts/halo-model.md) — Framework distinguishing 1-halo and 2-halo regimes and defining the collapse mass scale $M_{\mathrm{coll}}(z)$.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Observational effect expected to add noise to $R_{\mathrm{hill-min}}$ estimates and reduce the amplitude of 2+1D projected conformity measurements relative to 3D shells.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Provides the characteristic collapse mass $M_{\mathrm{coll}}(z)$ governing environmental sensitivity.[^raw]

## Limitations & Caveats

- **3D spherical shells vs. redshift space:** Conformity is measured in 3D spherical shells around primary halos rather than $2+1$-dimensional cylinders in redshift space; [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) will generically dilute the observed signal, making Eq. 4 ($S_g(R,z)$) an upper bound.[^raw]
- **Dark-matter-only proxy:** The analysis relies exclusively on dark matter host halos in [Bolshoi](../entities/bolshoi.md) (neglecting subhalos) and assumes a tight coupling between halo $\mathrm{MAR}$ and central galaxy SSFR without explicitly modeling baryonic feedback or gas thermalization/reinfall.[^raw]
- **Resolution floor:** [Bolshoi](../entities/bolshoi.md) only resolves halos down to $\sim 10^{10}\,M_\odot$, leaving the expectation that conformity continues to strengthen toward even lower halo masses untested.[^raw]
- **High-mass virial splashback contamination:** For $M_{\mathrm{prim}} \sim 10^{13}\,M_\odot$ ($R_{\mathrm{vir}} \sim 0.6\,\mathrm{Mpc}$), galaxies passing in and out of the virial radius can affect quenched fractions at several $R_{\mathrm{vir}}$, making it difficult to isolate pure 2-halo conformity at $z \sim 0.5$ around $\sim 1\,\mathrm{Mpc}$.[^raw]

## Key Figures

- `cartoon1.pdf` — Diagram illustrating the Hill radius $R_{\mathrm{hill}}$ of a secondary halo in the tidal field of a primary halo.[^raw]
- `MAR_vs_hillradius_m11.pdf` — Mean present-day $\mathrm{MAR}$ of $10^{11}\,M_\odot$ secondary halos as a function of $R_{\mathrm{hill-min}}/R_{\mathrm{vir}}$, showing sharp suppression for $R_{\mathrm{hill-min}} \lesssim 3\,R_{\mathrm{vir}}$.[^raw]
- `cartoon2.pdf` and `cartoon3.pdf` — Schematic comparison of primary-secondary halo pairs in under-dense (void-like) versus over-dense (crowded) environments populated by tertiary halos.[^raw]
- `mar_vs_dist_Mprim12_Msec11.pdf`, `mar_vs_dist_Mprim12_Msec12.pdf`, `mar_vs_dist_Mprim13_Msec11.pdf`, `mar_vs_dist_Mprim13_Msec12.pdf` — Mean secondary $\mathrm{MAR}$ versus 3D separation at $z=0$ across four $(M_{\mathrm{prim}}, M_{\mathrm{sec}})$ mass-bin combinations, split by fastest- and slowest-accreting primary quartiles.[^raw]
- `mar_ratio_vs_dist.pdf` — Halo accretion conformity strength (ratio of secondary $\mathrm{MAR}$ around fastest- to slowest-accreting primaries) versus separation at $z=0$ across mass bins.[^raw]
- `mar_vs_dist_Mprim12_Msec11_z0.pdf`, `mar_vs_dist_Mprim12_Msec11_z05.pdf`, `mar_vs_dist_Mprim12_Msec11_z1.pdf`, `mar_vs_dist_Mprim12_Msec11_z2.pdf`, `mar_ratio_vs_dist_Mprim12_Msec11_zdep.pdf` — Redshift evolution ($z = 0, 0.5, 1, 2$) of halo accretion conformity and conformity strength for $10^{12}\,M_\odot$ primaries and $10^{11}\,M_\odot$ secondaries.[^raw]
- `fracsame_tertiary.pdf` — Diagnostic figure testing whether the same tertiary halo sets $R_{\mathrm{hill-min}}$ for primary and secondary pairs (`fig:sharedtertiary`).[^raw]

[^raw]: Hearin, Andrew P. (2016). "On the physical origin of galactic conformity." 2016MNRAS.461.2135H.
