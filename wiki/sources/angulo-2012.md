---
type: Source
title: "Scaling relations for galaxy clusters in the Millennium-XXL simulation"
description: "Introduces the 303-billion-particle Millennium-XXL N-body simulation and demonstrates that correlated scatter, line-of-sight projection, miscentering, and Malmquist bias explain apparent discrepancies in Planck-stacked cluster scaling relations."
tags: ["cosmology", "simulations", "cluster-scaling-relations"]
aliases: ["2012MNRAS.426.2046A", "1203.3216"]
bibcode: "2012MNRAS.426.2046A"
arxiv: "1203.3216"
doi: "10.48550/arXiv.1203.3216"
year: 2012
first_author: "Angulo, R. E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012MNRAS.426.2046A"
sources:
  - id: "raw"
    resource: "../../raw/2012MNRAS.426.2046A"
    title: "Scaling relations for galaxy clusters in the Millennium-XXL simulation"
    author: "human:angulo"
    last_modified: "2012-01-01T00:00:00Z"
---

# Angulo (2012): Scaling relations for galaxy clusters in the Millennium-XXL simulation

## Summary
This paper presents the Millennium-XXL (MXXL) simulation, a large-volume, high-resolution cosmological $N$-body simulation following $6720^3 = 303{,}464{,}448{,}000$ dark matter particles in a cubic box of $4.11\,{\rm Gpc}$ ($3\,h^{-1}{\rm Gpc}$) on a side within a $\Lambda$CDM cosmology.[^raw] Its volume is equivalent to the full sky up to $z = 0.72$ (or an octant up to $z = 1.4$), while retaining sufficient mass and force resolution ($m_p = 8.456 \times 10^9\,{\rm M}_\odot$, $\epsilon = 13.7\,{\rm kpc}$) to resolve haloes hosting galaxies down to stellar masses of $\sim 1.5 \times 10^{10}\,{\rm M}_\odot$ and to sample the internal structure of massive clusters with $> 100{,}000$ particles.[^raw]

Using sky maps constructed from MXXL, the authors identify galaxy cluster samples via surrogates for four observables: optical richness ($N_{\rm opt}$), X-ray luminosity ($L_{\rm X}$), integrated thermal Sunyaev-Zeldovich (tSZ) flux ($Y_{\rm SZ}$), and weak gravitational lensing mass ($M_{\rm lens}$).[^raw] They show that scatter in these mass-observable relations is substantially correlated due to shared sensitivities to cluster internal structure, orientation, surrounding environment, and line-of-sight projection of uncorrelated structure.[^raw]

Applying these mock catalogues to the apparent tension highlighted by the [Planck Collaboration](../entities/planck.md) between the mean tSZ and X-ray signals of optically selected ([maxBCG](../entities/maxbcg.md)) and X-ray-selected ([MCXC](../entities/mcxc.md)) clusters, the authors demonstrate that the discrepancy can be explained without invoking bimodal gas physics or non-standard baryonic processes.[^raw] Instead, it arises from Malmquist bias propagating through correlated scatter in $L_{\rm X}$ and $Y_{\rm SZ}$ at fixed true mass, compounded by applying upward miscentering and contamination corrections to stacked weak-lensing masses without applying corresponding corrections to $N_{\rm opt}$ or $Y_{\rm SZ}$.[^raw]

## Key Claims & Measurements
- MXXL simulates $6720^3 = 303{,}464{,}448{,}000$ dark matter particles in a $(4.11\,{\rm Gpc})^3$ volume, exceeding the original Millennium Simulation volume by more than a factor of $200$ and MultiDark by nearly a factor of $30$, while matching the full observable Universe out to $z = 0.72$.[^raw]
- Particle mass is $m_p = 8.456 \times 10^9\,{\rm M}_\odot$ and the Plummer-equivalent gravitational softening is $\epsilon = 13.7\,{\rm kpc}$, giving a spatial dynamic range of $300{,}000$ per dimension ($> 2 \times 10^{16}$ formal resolution elements).[^raw]
- MXXL adopts $\Omega_{\rm m} = \Omega_{\rm dm} + \Omega_{\rm b} = 0.25$, $\Omega_{\rm b} = 0.045$, $\Omega_\Lambda = 0.75$, $\sigma_8 = 0.9$, and $H_0 = 73\,{\rm km\,s^{-1}\,Mpc^{-1}}$, with initial conditions generated at $z_{\rm start} = 63$ using 2LPT and a hierarchical real-space white-noise field on a $9216^3$ grid.[^raw]
- The simulation ran on $12{,}288$ cores ($1536$ compute nodes, $28.5\,{\rm TB}$ RAM) on JuRoPa in $9.3$ wall-clock days ($2.86$ million CPU hours), executing $\sim 87$ trillion force calculations and producing $\sim 100\,{\rm TB}$ of stored data products using a lean version of GADGET-3 ($72\,{\rm bytes}$ per particle plus $26\,{\rm bytes}$ peak for on-the-fly FOF and [SUBFIND](../entities/subfind.md)).[^raw]
- Observable-observable relations such as $Y_{\rm SZ}$–$L_{\rm X}$ and $M_{\rm lens}$–$N_{\rm opt}$ are far less sensitive to selection and projection biases than mass-observable relations because clusters scatter roughly parallel to the mean observable-observable relation.[^raw]
- In [MCXC](../entities/mcxc.md)–[maxBCG](../entities/maxbcg.md) comparisons, Malmquist bias in flux-limited X-ray samples shifts both $L_{\rm X}$ and $Y_{\rm SZ}$ upward at fixed $N_{\rm opt}$ nearly parallel to the mean $Y_{\rm SZ}$–$L_{\rm X}$ relation; an additional scatter component affecting only $L_{\rm X}$ (such as cool cores) plus correlated scatter reproduces the data without a gas-devoid cluster subpopulation.[^raw]
- Calibrating [maxBCG](../entities/maxbcg.md) clusters via $N_{\rm opt} \rightarrow M_{500} \rightarrow Y_{\rm SZ}$ using miscentering-corrected weak-lensing masses yields biased $Y_{\rm SZ}$ predictions unless $N_{\rm opt}$ and $Y_{\rm SZ}$ are corrected consistently for miscentering and line-of-sight contamination; using raw uncorrected lensing masses or the $N_{\rm opt} \rightarrow L_{\rm X} \rightarrow Y_{\rm SZ}$ route removes most of the apparent discrepancy.[^raw]

## Key Equations & Formalism
- Cosmological density parameters in the MXXL $\Lambda$CDM run (noting that explicit proxy equations from Section 2.2 were truncated in the provided text extract):
  $$\Omega_{\rm m} = \Omega_{\rm dm} + \Omega_{\rm b} = 0.25, \qquad \Omega_\Lambda = 0.75$$
  where $\Omega_{\rm m}$, $\Omega_{\rm dm}$, $\Omega_{\rm b}$, and $\Omega_\Lambda$ are the total matter, dark matter, baryon, and cosmological constant densities in units of the critical density.[^raw]
- Alternative calibration routes compared for predicting stacked tSZ signals of optically selected [maxBCG](../entities/maxbcg.md) clusters:
  $$N_{\rm opt} \rightarrow L_{\rm X} \rightarrow Y_{\rm SZ} \qquad \text{vs.} \qquad N_{\rm opt} \rightarrow M_{500} \rightarrow Y_{\rm SZ}$$
  where $N_{\rm opt}$ is optical richness, $L_{\rm X}$ is X-ray luminosity, $M_{500}$ is the spherical-overdensity mass, and $Y_{\rm SZ}$ is the integrated tSZ flux; the second route introduces bias when $M_{\rm lens}$ is corrected for miscentering and projection without matching corrections to $N_{\rm opt}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Halo mass within $200$ times the critical density | $\mathrm{M}_\odot$ or $h^{-1}\mathrm{M}_\odot$ |
| $M_{500}$ | Halo mass within $500$ times the critical density | $\mathrm{M}_\odot$ or $h^{-1}\mathrm{M}_\odot$ |
| $N_{\rm opt}$ | Optical cluster richness proxy | dimensionless |
| $L_{\rm X}$ | Cluster X-ray luminosity proxy | observational/proxy units |
| $Y_{\rm SZ}$ | Integrated thermal Sunyaev-Zeldovich flux | observational/proxy units |
| $M_{\rm lens}$ | Weak gravitational lensing mass estimate | $\mathrm{M}_\odot$ or $h^{-1}\mathrm{M}_\odot$ |
| $m_p$ | Dark matter particle mass ($8.456 \times 10^9$) | $\mathrm{M}_\odot$ |
| $\epsilon$ | Plummer-equivalent gravitational softening length ($13.7$) | $\mathrm{kpc}$ |
| $\Omega_{\rm m}, \Omega_{\rm b}, \Omega_\Lambda$ | Matter, baryon, and dark energy density parameters ($0.25, 0.045, 0.75$) | dimensionless |
| $\sigma_8$ | RMS linear density fluctuation in $10.96\,\mathrm{Mpc}$ spheres at $z=0$ ($0.9$) | dimensionless |
| $H_0$ | Present-day Hubble constant ($73$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $z_{\rm start}$ | Simulation starting redshift ($63$) | dimensionless |

## Data, Mocks & Tools Used
- [Millennium-XXL (MXXL)](../entities/millennium.md) — $6720^3$-particle, $4.11\,{\rm Gpc}$ dark matter $N$-body simulation used to construct mock cluster sky maps and observable proxies.[^raw]
- [GADGET-3](../entities/gadget-3.md) — lean Tree-PM simulation code with on-the-fly FOF group finding and [SUBFIND](../entities/subfind.md) substructure identification.[^raw]
- [SUBFIND](../entities/subfind.md) — gravitationally bound subhalo finder executed in-line during the MXXL run.[^raw]
- [maxBCG](../entities/maxbcg.md) — optically selected cluster catalogue stacked in [Planck Collaboration](../entities/planck.md) and [RASS](../entities/rass.md) data for comparison with MXXL.[^raw]
- [MCXC](../entities/mcxc.md) — X-ray-selected cluster catalogue (and its overlap with [maxBCG](../entities/maxbcg.md)) used to test Malmquist bias in the $Y_{\rm SZ}$–$L_{\rm X}$ plane.[^raw]
- [Planck Collaboration](../entities/planck.md) and [RASS](../entities/rass.md) — stacked tSZ and X-ray measurements compared against MXXL volume-limited and flux-limited mock catalogues.[^raw]

## Entities Mentioned
- [Millennium-XXL (MXXL)](../entities/millennium.md) — primary simulation presented, alongside comparisons to Millennium (MS) and Millennium-II (MS-II).[^raw]
- [Planck Collaboration](../entities/planck.md) — source of the stacked tSZ–richness and tSZ–$L_{\rm X}$ measurements and the apparent optical/X-ray scaling discrepancy.[^raw]
- [maxBCG](../entities/maxbcg.md) — volume-limited optical cluster sample used in the stacked scaling-relation tests.[^raw]
- [MCXC](../entities/mcxc.md) — X-ray cluster catalogue whose overlap with [maxBCG](../entities/maxbcg.md) probes flux-limited selection.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey X-ray data stacked on [maxBCG](../entities/maxbcg.md) clusters.[^raw]
- [BOSS](../entities/boss.md) — spectroscopic survey whose expected volume is compared to MXXL ($\sim 7\times$ smaller than MXXL).[^raw]
- [SUBFIND](../entities/subfind.md) — subhalo finder run on-the-fly within MXXL.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — impact of correlated observable scatter and selection biases on cosmological inference from cluster counts and extreme high-$z$ clusters.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — scaling and correlated scatter among $N_{\rm opt}$, $L_{\rm X}$, $Y_{\rm SZ}$, $M_{\rm lens}$, and true halo mass $M_{200}$/$M_{500}$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness proxy $N_{\rm opt}$ and its susceptibility to projection and miscentering.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — selection biases induced by cluster identification and flux-limited (Malmquist) vs. volume-limited sampling.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight superposition of uncorrelated structure and surrounding LSS driving correlated scatter across observables.[^raw]
- [Miscentering](../concepts/miscentering.md) — mismatch caused by correcting stacked $M_{\rm lens}$ for miscentering without applying consistent corrections to $N_{\rm opt}$ and $Y_{\rm SZ}$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — cross-calibration across optical richness, weak lensing, X-ray luminosity, and tSZ flux.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — differential FOF and subhalo mass functions across MXXL, MS, and MS-II spanning $\sim 8$ decades in mass.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — weak lensing mass proxy $M_{\rm lens}$ and its correlated scatter with $N_{\rm opt}$.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — listed as a cosmological probe suited to MXXL's volume.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — listed as a growth-history probe suited to MXXL.[^raw]

## Limitations & Caveats
- MXXL is a dark-matter-only simulation ($\Omega_{\rm b} = 0.045$ is included in $\Omega_{\rm m}$, but baryons are not explicitly simulated); observable proxies for gas and galaxies are schematic rather than full hydrodynamical or semi-analytic treatments.[^raw]
- The authors caution that their resolution of the Planck–[maxBCG](../entities/maxbcg.md) discrepancy is provisional because selection and scatter effects depend sensitively on the exact operational definitions and matched-filter algorithms used in real surveys.[^raw]
- MXXL uses a cosmology ($\Omega_{\rm m} = 0.25$, $\sigma_8 = 0.9$) discrepant at the $\sim 3\sigma$ level with WMAP7-era CMB/LSS constraints, requiring cosmology-rescaling techniques to map predictions to lower-$\sigma_8$ universes.[^raw]

## Key Figures
- `mxxl.eps` — Projected dark matter density in a $27 \times 2050\,{\rm Mpc}$ slab of MXXL at $z = 0.25$, with $5.5\,{\rm Mpc}$-radius insets centered on the most extreme clusters selected by $L_{\rm X}$, $N_{\rm opt}$, lensing, and $Y_{\rm SZ}$.[^raw]
- `fof_mf.eps` — Differential Friends-of-Friends halo mass function for MXXL, MS, and MS-II (plus self-bound subhalo fit) and ratios to an analytic fitting formula.[^raw]
- `clusters.eps` — Projected dark matter density ($6 \times 3.7\,h^{-1}{\rm Mpc}$ wide, $20\,h^{-1}{\rm Mpc}$ deep) for the 15 most massive MXXL haloes by $M_{200}$ at $z = 0.25$.[^raw]
- `pk.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot1a.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot1b.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot1c.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot1d.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot2a.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot2b.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot2c.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot3.eps` — Present in raw directory (caption truncated in provided text extract).[^raw]
- `plot4.eps` — Average $Y_{\rm SZ}$ versus average $L_{\rm X}$ for clusters stacked by $N_{\rm opt}$ in MXXL volume-limited and X-ray flux-limited samples compared with [Planck Collaboration](../entities/planck.md) stacks of [maxBCG](../entities/maxbcg.md) and [MCXC](../entities/mcxc.md) clusters.[^raw]
- `plot_correlations.eps` — Correlated scatter between cluster observables at fixed $M_{200}$ (including $N_{\rm opt}$–$M_{200}$ and $M_{\rm lens}$–$M_{200}$).[^raw]
- `plot_nbin_correl.eps` — Correlated scatter among cluster observables across optical richness bins.[^raw]

[^raw]: Angulo, R. E. (2012). "Scaling relations for galaxy clusters in the Millennium-XXL simulation." 2012MNRAS.426.2046A.
