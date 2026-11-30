---
type: Source
title: "The MillenniumTNG Project: the hydrodynamical full physics simulation and a first look at its galaxy clusters"
description: "Introduces the flagship MTNG740 full-physics hydrodynamical simulation in a 740 Mpc box with 80.6 billion resolution elements and presents its verification against IllustrisTNG and a first analysis of its galaxy cluster scaling relations, radial profiles, lightcone Compton-y signal, and comparison with Planck and SDSS-8 redMaPPer clusters."
tags: ["simulations", "galaxy-clusters", "hydrodynamics"]
aliases: ["2023MNRAS.524.2539P", "2210.10060"]
bibcode: "2023MNRAS.524.2539P"
arxiv: "2210.10060"
doi: "10.1093/mnras/stac3620"
year: 2023
first_author: "Pakmor, Rüdiger"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.524.2539P"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.524.2539P"
    title: "The MillenniumTNG Project: the hydrodynamical full physics simulation and a first look at its galaxy clusters"
    author: "human:pakmor"
    last_modified: "2023-01-01T00:00:00Z"
---

# Pakmor (2023): The MillenniumTNG Project: the hydrodynamical full physics simulation and a first look at its galaxy clusters

## Summary

This paper introduces the flagship full-physics hydrodynamical simulation of the [MillenniumTNG](../entities/millenniumtng.md) project, designated MTNG740, which evolves a periodic cubic volume of $(740\,\mathrm{Mpc})^3$ ($500\,h^{-1}\mathrm{Mpc}$ side length) to $z=0$ using the moving-mesh code [AREPO](../entities/arepo.md).[^raw] The simulation follows $4320^3$ dark matter particles and initially $4320^3$ gas cells ($80.6$ billion resolution elements in total, with a baryonic mass resolution of $3.1\times 10^7\,\mathrm{M_\odot}$), increasing the simulated volume by nearly a factor of $15$ compared to TNG300 at a mass resolution $2.8$ times coarser.[^raw] MTNG740 adopts the [IllustrisTNG](../entities/illustristng.md) galaxy formation model and [Planck](../entities/planck.md) 2016 cosmology, with minor modifications including the removal of magnetic fields, individual metal species (replaced by a single total metallicity scalar field), and passive tracer particles to fit within a $180\,\mathrm{TB}$ memory footprint across $122,880$ cores on SuperMUC-NG.[^raw]

The authors verify that MTNG740 reproduces global galaxy properties consistent with TNG100, TNG300, and TNG300-2 as well as recent observational data, including the cosmic star formation rate density, galaxy stellar mass function, stellar-to-halo mass relation, central black hole masses, halo gas fractions, galaxy sizes, color bimodality, and baryonic impact on the total matter power spectrum.[^raw] Focusing on galaxy clusters, the study examines cluster scaling relations against [LoCuSS](../entities/locuss.md) observations and radial thermodynamic, metallicity, and stellar mass profiles against **X-COP** (`entities/x-cop`, candidate) clusters, finding broad agreement aside from an excess of non-cool-core inner profiles and a factor-of-two offset in richness normalization at fixed mass relative to weak-lensing mass estimates.[^raw]

To bridge simulations and observations directly in observable space, the paper analyses a deep backwards lightcone up to $z=5$ for the Sunyaev-Zel'dovich (SZ) Compton-$y$ signal and compares MTNG740 clusters with clusters jointly detected in the [Planck](../entities/planck.md) SZ catalogue and the [SDSS](../entities/sdss.md)-8 [redMaPPer](../entities/redmapper.md) richness catalogue.[^raw] While richness and integrated Compton-$y$ agree well in observable space, simultaneously matching cluster masses, richness, and Compton-$y$ requires assuming that [Planck](../entities/planck.md) SZ $M_{500}$ mass estimates are underestimated by $\sim 0.2\,\mathrm{dex}$ on average—an offset consistent with the empirical weak-lensing and richness-based mass correction applied in the [ACT](../entities/act.md) SZ catalogue.[^raw]

## Key Claims & Measurements

- **Simulation specifications:** MTNG740 evolves a $500\,h^{-1}\mathrm{Mpc}$ ($740\,\mathrm{Mpc}$, volume $4.0\times 10^8\,\mathrm{Mpc}^3$) periodic box with $N_\mathrm{ICs} = 2\times 4320^3$ resolution elements, dark matter particle mass $M_\mathrm{dm} = 1.7\times 10^8\,\mathrm{M_\odot}$, target baryonic mass $M_\mathrm{baryon} = 3.1\times 10^7\,\mathrm{M_\odot}$, minimum gas softening $\epsilon_\mathrm{gas,min} = 0.37\,\mathrm{kpc}$, and collisionless softening $\epsilon_\mathrm{dm,\star} = 3.7\,\mathrm{kpc}$.[^raw]
- **Computational footprint:** Executed on $122,880$ cores on SuperMUC-NG for $57$ days wallclock time, consuming $1.7\times 10^8$ core-hours, requiring $180\,\mathrm{TB}$ of memory, and producing $1.1\,\mathrm{PB}$ of output data.[^raw]
- **Cosmological parameters:** Adopts [Planck](../entities/planck.md) 2016 cosmology ($\Omega_0 = 0.3089$, $\Omega_\mathrm{b} = 0.0486$, $\Omega_\Lambda = 0.6911$, $\sigma_8 = 0.8159$, $n_s = 0.9667$, $h = 0.6774$) with initial conditions generated at $z=63$ using 2LPT in **GADGET-4** (`entities/gadget-4`, candidate) and fixed-and-paired variance suppression (one realization of the pair for MTNG740).[^raw]
- **Verification against IllustrisTNG:** MTNG740 matches TNG100 and TNG300 across TNG calibration diagnostics at $M_{200\mathrm{c}} > 10^{12.5}\,\mathrm{M_\odot}$ (except for hot gas fractions in all but the most massive clusters), agrees best with TNG100 in the stellar-mass–halo-mass relation due to the omission of magnetic fields, transitions from blue star-forming to red quenched galaxies at a slightly higher stellar mass than TNG, and reproduces the TNG100 baryonic impact on the total matter power spectrum.[^raw]
- **Cluster richness normalization vs. LoCuSS:** The richness normalization of observed [LoCuSS](../entities/locuss.md) clusters is about a factor of two higher than that of MTNG740 clusters at fixed mass, though observed weak-lensing mass estimates may carry systematic biases.[^raw]
- **Cluster core profiles vs. X-COP:** MTNG740 radial profiles of thermodynamic quantities, metallicity, and stellar mass broadly agree with **X-COP** (`entities/x-cop`, candidate) clusters, but the inner profiles reproduce non-cool-core clusters rather than cool-core clusters.[^raw]
- **Lightcone Compton-$y$ apertures:** On a deep lightcone up to $z=5$, the mean background Compton-$y$ is consistent with [Planck](../entities/planck.md) limits; for a cluster at $z=0.25$, neither spherical nor cylindrical snapshot apertures fully capture the lightcone signal, and at $5\,R_{500}$ the background contributes significantly so matched filtering is required.[^raw]
- **Planck + SDSS-8 redMaPPer cluster counts:** Across four $0.2\,\mathrm{dex}$ logarithmic mass bins from $10^{14.4}\,\mathrm{M_\odot}$ to $10^{15.2}\,\mathrm{M_\odot}$, object counts are $9$, $60$, $14$, and $2$ for Planck+redMaPPer versus $191$, $72$, $19$, and $3$ for MTNG740.[^raw]
- **SZ mass offset:** Simultaneously matching cluster masses, richness, and integrated Compton-$y$ between MTNG740 and Planck+redMaPPer requires assuming that [Planck](../entities/planck.md) SZ $M_{500}$ mass estimates are underestimated by $\sim 0.2\,\mathrm{dex}$ on average.[^raw]

## Key Equations & Formalism

- **Spherical overdensity halo definitions:** Halos are characterized by radii enclosing an average density equal to $\Delta$ times the critical density of the Universe $\rho_\mathrm{crit}(z)$ ($\Delta \in \{200, 500\}$, with the subscript $\mathrm{c}$ usually dropped for brevity):
  $$M_\Delta = \frac{4\pi}{3}\,\Delta\,\rho_\mathrm{crit}(z)\,R_\Delta^3$$
  defining $R_{500\mathrm{c}}$, $M_{500}$, $R_{200\mathrm{c}}$, and $M_{200}$.[^raw]
- **Cosmic star formation rate density:** Computed from the initial mass of all star particles formed across $100$ logarithmically spaced redshift bins in comoving volume $V$:
  $$\dot{\rho}_\star(z)\;\left[\mathrm{M_\odot\,yr^{-1}\,Mpc^{-3}}\right]$$
  which shows systematic resolution dependence across TNG100, TNG300, MTNG740, and TNG300-2.[^raw]
- **Integrated Compton-$y$ aperture comparison:** The cluster SZ signal is evaluated within $R_{500}$ ($Y_{500}$) and within the larger [Planck](../entities/planck.md) aperture ($Y_{5R_{500}}$) across spherical, cylindrical, and lightcone projections.[^raw]

*(Note: The middle sections of the provided source text containing additional scaling-relation and radial-profile equations were truncated in the input.)*

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}, M_{500\mathrm{c}}$ | Mass enclosed within $R_{500\mathrm{c}}$ | $\mathrm{M_\odot}$ |
| $R_{500}, R_{500\mathrm{c}}$ | Radius enclosing $500\,\rho_\mathrm{crit}(z)$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $M_{200}, M_{200\mathrm{c}}$ | Mass enclosed within $R_{200\mathrm{c}}$ | $\mathrm{M_\odot}$ |
| $R_{200}, R_{200\mathrm{c}}$ | Radius enclosing $200\,\rho_\mathrm{crit}(z)$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $\dot{\rho}_\star$ | Cosmic star formation rate density | $\mathrm{M_\odot\,yr^{-1}\,Mpc^{-3}}$ |
| $M_\mathrm{dm}$ | Dark matter particle mass | $\mathrm{M_\odot}$ |
| $M_\mathrm{baryon}$ | Target baryonic gas cell mass | $\mathrm{M_\odot}$ |
| $\epsilon_\mathrm{gas,min}$ | Minimum gravitational softening length for gas cells | $\mathrm{kpc}$ or $\mathrm{pc}$ |
| $\epsilon_\mathrm{dm,\star}$ | Gravitational softening length for dark matter and stars | $\mathrm{kpc}$ |
| $Y_{500}$ | Integrated Compton-$y$ parameter within $R_{500}$ | $\mathrm{arcmin^2}$ or $\mathrm{Mpc^2}$ |
| $Y_{5R_{500}}$ | Integrated Compton-$y$ parameter within $5\,R_{500}$ | $\mathrm{arcmin^2}$ or $\mathrm{Mpc^2}$ |
| $g - r$ | Rest-frame SDSS optical color | $\mathrm{mag}$ |

## Data, Mocks & Tools Used

- [MillenniumTNG](../entities/millenniumtng.md) — Flagship MTNG740 full-physics hydrodynamical simulation introduced and analyzed in this work.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh hydrodynamics and gravity code used to run MTNG740 with MPI-3 shared-memory and domain-decomposition optimizations and an exact Riemann solver.[^raw]
- [SUBFIND](../entities/subfind.md) — Friends-of-Friends (FoF) group finder and `SUBFIND-HBT` substructure finder run on the fly during the simulation.[^raw]
- **GADGET-4** (`entities/gadget-4`, candidate) — Used to generate 2LPT initial conditions at $z=63$ and as the source of the `SUBFIND-HBT` implementation.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Reference simulation suite (TNG100, TNG300, TNG300-2) and galaxy formation physics model used for MTNG740.[^raw]
- [Planck](../entities/planck.md) — Provides the fiducial 2016 cosmology, background Compton-$y$ limits, and the SZ cluster catalogue compared against MTNG740.[^raw]
- [SDSS](../entities/sdss.md) — SDSS-8 optical galaxy survey combined with [redMaPPer](../entities/redmapper.md) for observable-space cluster comparisons.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster richness catalogue on SDSS-8 used to compare richness and member galaxy color–magnitude distributions.[^raw]
- [LoCuSS](../entities/locuss.md) — Nearby galaxy cluster sample used for cluster scaling-relation comparisons.[^raw]
- **X-COP** (`entities/x-cop`, candidate) — X-ray cluster sample used to compare radial thermodynamic, metallicity, and stellar mass profiles.[^raw]

## Entities Mentioned

- [MillenniumTNG](../entities/millenniumtng.md) — Primary simulation project and MTNG740 box.
- [IllustrisTNG](../entities/illustristng.md) — Baseline galaxy formation model and TNG100/TNG300/TNG300-2 comparison runs.
- [Illustris](../entities/illustris.md) — Earlier cosmological hydrodynamical simulation.
- [EAGLE](../entities/eagle.md) — Cosmological hydrodynamical simulation.
- [Horizon-AGN](../entities/horizon-agn.md) — Cosmological hydrodynamical simulation.
- [SIMBA](../entities/simba.md) — Cosmological hydrodynamical simulation.
- [Magneticum](../entities/magneticum.md) — Large-volume, lower-resolution cosmological hydrodynamical simulation.
- [BAHAMAS](../entities/bahamas.md) — Large-volume, lower-resolution cosmological hydrodynamical simulation.
- [Millennium](../entities/millennium.md) — Seminal $500\,h^{-1}\mathrm{Mpc}$ dark-matter-only simulation inspiring the MTNG box size and name.
- [AREPO](../entities/arepo.md) — Simulation code.
- [SUBFIND](../entities/subfind.md) — Substructure finder.
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming/current large-scale galaxy survey motivating MTNG.
- [BOSS](../entities/boss.md) — Spectroscopic survey (eBOSS mentioned).
- [DESI](../entities/desi.md) — Upcoming large-scale spectroscopic survey.
- [Euclid](../entities/euclid.md) — Upcoming large-scale space survey.
- [Planck](../entities/planck.md) — Cosmology and SZ cluster catalogue.
- [SDSS](../entities/sdss.md) — Optical survey (SDSS-8).
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder/catalogue.
- [ACT](../entities/act.md) — SZ cluster catalogue whose empirical richness/weak-lensing mass correction matches the inferred $\sim 0.2\,\mathrm{dex}$ Planck offset.
- [LoCuSS](../entities/locuss.md) — Cluster sample for scaling relations.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Large-volume cluster samples and mass-observable calibration for cosmological surveys.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and galactic wind feedback, impact on the matter power spectrum, and cool-core vs. non-cool-core cluster cores.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Lightcone Compton-$y$ maps, $Y_{500}$ vs. $Y_{5R_{500}}$ apertures, and Planck SZ comparison.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness comparison with LoCuSS and SDSS-8 redMaPPer clusters.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Cluster richness scaling relation and factor-of-two normalization offset.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Galaxy stellar mass function verification against TNG and observations.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Color bimodality and transition from blue star-forming to red quenched galaxies.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Large-scale structure feature motivating the $740\,\mathrm{Mpc}$ box volume.
- [Assembly Bias](../concepts/assembly-bias.md) — Companion MTNG studies of galaxy assembly bias.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Companion MTNG studies of galaxy shapes and intrinsic alignments.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing mass estimates in LoCuSS and ACT calibration.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Inferred $\sim 0.2\,\mathrm{dex}$ underestimate of Planck SZ $M_{500}$ masses.

## Limitations & Caveats

- **Omitted physics for memory reduction:** Magnetic fields, individual metal species (replaced by total metallicity), and passive tracer particles were removed relative to IllustrisTNG to fit MTNG740 into $180\,\mathrm{TB}$ of memory, with the omission of magnetic fields slightly shifting the stellar-mass–halo-mass relation.[^raw]
- **Resolution vs. TNG300:** Mass resolution is $2.8$ times coarser than TNG300, shifting the blue-to-red galaxy quenching transition to slightly higher stellar mass and underproducing galaxies around and below the knee of the stellar mass function.[^raw]
- **Inner cluster profiles:** MTNG740 reproduces non-cool-core cluster profiles well but fails to produce cool-core clusters, suggesting the AGN feedback model may require refinement such as large-scale jets in the most massive systems.[^raw]
- **Volume and mass-calibration uncertainties:** The $740\,\mathrm{Mpc}$ box is still roughly four times smaller than the SDSS-8 volume between $z=0.2$ and $0.3$, and forward modelling of synthetic observables on full lightcones is left to future work.[^raw]
- **Single fixed-and-paired realization:** Computational cost permitted running only one realization of the fixed-and-paired pair for the full-physics MTNG740 box (unlike the matching dark-matter-only suite).[^raw]

## Key Figures

- `projectionSharp.pdf` — Thin $10\,\mathrm{Mpc}$ projections of gas, dark matter, and stellar light at $z=0$ from the full $740\,\mathrm{Mpc}$ box down to a $50\,\mathrm{kpc}$ spiral galaxy inset.[^raw]
- `calibration_tng_mtng.pdf` — Six-panel verification comparing MTNG740 with TNG100, TNG300, TNG300-2, and observations for cosmic SFRD, stellar mass function, stellar-to-halo mass relation, black hole mass, halo gas fraction, and galaxy sizes at $z=0$.[^raw]
- `galaxies_color_vs_stellar_mass.pdf` — Galaxy color distribution versus stellar mass showing color bimodality and quenching transition.[^raw]
- `PSbaryonimpact.pdf` — Baryonic impact on the total matter power spectrum in MTNG740 compared with TNG100.[^raw]
- `scaling_relations_snap237.pdf` — Galaxy cluster scaling relations in MTNG740 compared with observational constraints.[^raw]
- `cluster_profiles_electrondensity.pdf` — Radial electron density profiles of MTNG740 clusters compared with X-COP observations.[^raw]
- `cluster_profiles_entropy.pdf` — Radial entropy profiles of MTNG740 clusters compared with X-COP observations.[^raw]
- `cluster_profiles_metallicity.pdf` — Radial metallicity profiles of MTNG740 clusters compared with X-COP observations.[^raw]
- `cluster_profiles_pressure.pdf` — Radial pressure profiles of MTNG740 clusters compared with X-COP observations.[^raw]
- `cluster_profiles_stellarmass.pdf` — Radial stellar mass profiles of MTNG740 clusters compared with observations.[^raw]
- `lightconeMapY.pdf` — Compton-$y$ map from the deep backwards lightcone up to $z=5$.[^raw]
- `lightconeComparison.pdf` — Comparison of the Compton-$y$ signal of a $z=0.25$ galaxy cluster between spherical/cylindrical snapshot apertures and the deep lightcone.[^raw]
- `clusters_richness_vs_sz_data.pdf` — Comparison of MTNG740 clusters with Planck SZ and SDSS-8 redMaPPer clusters in richness versus Compton-$y$ observable space.[^raw]
- `clusters_galaxies_mtng_magr_color_with_data_contours_and_counts.pdf` — Rest-frame $r$-band absolute magnitude versus SDSS $g-r$ color distribution and luminosity-binned galaxy counts for clusters with $M > 10^{14.6}\,\mathrm{M_\odot}$ in MTNG740 and Planck+redMaPPer.[^raw]

[^raw]: Pakmor, Rüdiger (2023). "The MillenniumTNG Project: the hydrodynamical full physics simulation and a first look at its galaxy clusters." 2023MNRAS.524.2539P.
