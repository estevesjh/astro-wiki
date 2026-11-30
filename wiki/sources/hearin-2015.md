---
type: Source
title: "Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias"
description: "Demonstrates using Bolshoi-based mock galaxy catalogs that 2-halo galactic conformity on scales of 1-5 Mpc cannot be reproduced by standard HOD or satellite-only quenching models and instead requires central galaxy assembly bias."
tags: ["galaxy-evolution", "assembly-bias", "galactic-conformity"]
aliases: ["2015MNRAS.452.1958H", "1404.6524"]
bibcode: "2015MNRAS.452.1958H"
arxiv: "1404.6524"
doi: "10.1093/mnras/stv1358"
year: 2015
first_author: "Hearin, Andrew P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.452.1958H"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.452.1958H"
    title: "Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias"
    author: "human:hearin"
    last_modified: "2015-01-01T00:00:00Z"
---

# Hearin (2015): Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias

## Summary
This paper investigates the physical origin and halo-occupation implications of 2-halo galactic conformity—the observed correlation between the specific star formation rates (sSFRs) of isolated primary galaxies and their neighbors out to scales of $r \sim 1\text{--}5\ \mathrm{Mpc}$, well beyond the host halo virial radius.[^raw] Because virtually all standard halo occupation distribution (HOD) and conditional luminosity function (CLF) models assume that dark matter halo mass $M_{\mathrm{vir}}$ alone governs galaxy occupation and quenching statistics, a genuine 2-halo conformity signal directly challenges this $M_{\mathrm{vir}}$-only ansatz.[^raw]

Using mock galaxy catalogs built on the $N$-body Bolshoi simulation with subhalo abundance matching (SHAM) for stellar masses ($M_* > 10^{9.8}\ M_\odot$) and three distinct SFR-assignment prescriptions—a standard HOD quenching model, the delayed-then-rapid satellite quenching model, and the age matching model—the authors test whether observational selection effects (such as satellite contamination of isolated primaries) or post-infall satellite processes can produce 2-halo conformity.[^raw] They find that neither standard HOD models nor satellite-only quenching models (including ejected/backsplash satellites) generate a non-zero 2-halo conformity signal on $1\ h^{-1}\mathrm{Mpc} \lesssim R \lesssim 5\ h^{-1}\mathrm{Mpc}$ scales.[^raw]

In contrast, the age matching model naturally produces a strong 2-halo conformity signal, and shuffling experiments at fixed halo mass ($0.1$ dex bins in $\log_{10} M_{\mathrm{vir}}$) show that scrambling central galaxy SFRs completely erases the signal while scrambling satellite SFRs leaves it intact.[^raw] The authors conclude that 2-halo conformity is a smoking gun of central galaxy assembly bias and implies that contemporary satellite-quenching models have systematically overestimated the role of post-infall physical processes relative to large-scale pre-infall environment.[^raw]

## Key Claims & Measurements
- Observed 2-halo conformity on scales $r \sim 1\text{--}5\ \mathrm{Mpc}$ (and out to at least $4\ \mathrm{Mpc}$ for $M_* \sim 10^{10}\ M_\odot$ isolated primaries in SDSS) cannot be reproduced by standard $M_{\mathrm{vir}}$-only HOD models, regardless of fiducial parameter choices.[^raw]
- Satellite contamination of isolated-primary samples (selected with no neighbor $> M_*/2$ within $500\ \mathrm{kpc}$ projected and $500\ \mathrm{km/s}$ in velocity) and ejected/backsplash satellites in the delayed-then-rapid quenching model produce virtually zero 2-halo conformity on scales $1\ h^{-1}\mathrm{Mpc} \lesssim R \lesssim 5\ h^{-1}\mathrm{Mpc}$ for primaries with $10^{10}\ M_\odot < M_* < 10^{10.5}\ M_\odot$.[^raw]
- Traditional two-point correlation functions and HODs of the delayed-then-rapid model and the age matching model closely agree, demonstrating that 2-halo conformity contains constraining power on galaxy evolution that two-point clustering misses.[^raw]
- In the age matching mock, randomly shuffling central galaxy SFR designations within $0.1$ dex bins of $M_{\mathrm{vir}}$ completely erases the 2-halo conformity signal, whereas shuffling satellite SFR designations at fixed $M_{\mathrm{vir}}$ leaves the signal nearly as strong as the unscrambled mock.[^raw]
- Mock catalogs are constructed from the Bolshoi simulation ($2048^3$ particles in a $250\ h^{-1}\mathrm{Mpc}$ box, $m_{\mathrm{p}} \approx 1.9 \times 10^8\ h^{-1} M_\odot$, $\epsilon \approx 1\ h^{-1}\mathrm{kpc}$) under flat $\Lambda$CDM ($\Omega_{\mathrm{m}} = 0.27$, $\Omega_\Lambda = 0.73$, $\Omega_{\mathrm{b}} = 0.042$, $n_s = 0.95$, $\sigma_8 = 0.82$, $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]
- SHAM assigns stellar masses down to $M_* > 10^{9.8}\ M_\odot$ using $V_{\mathrm{peak}}$ (or $M_{\mathrm{peak}}$ in the Wetzel mock) with $0.15\ \mathrm{dex}$ scatter, and galaxies are classified as quenched when $\mathrm{sSFR} < 10^{-11}\ \mathrm{yr}^{-1}$.[^raw]

## Key Equations & Formalism
- Virial mass–radius relation for ROCKSTAR host halos:
  $$M_{\mathrm{vir}} = \frac{4}{3}\pi R_{\mathrm{vir}}^3 \Delta_{\mathrm{vir}} \Omega_{\mathrm{m}} \rho_{\mathrm{crit}}$$
  where $\Delta_{\mathrm{vir}} \approx 360$ is the virial overdensity relative to the mean matter density and $\rho_{\mathrm{crit}} = 3 H_0^2 / (8\pi G)$ is the critical density.[^raw]
- Standard HOD mean galaxy occupation decomposition:
  $$\langle N_{\mathrm{gal}} | M_{\mathrm{vir}} \rangle = \langle N_{\mathrm{cen}} | M_{\mathrm{vir}} \rangle + \langle N_{\mathrm{sat}} | M_{\mathrm{vir}} \rangle$$
  separating central galaxies in distinct host halos from satellite galaxies in subhalos.[^raw]
- Log-linear quenched fraction parameterizations in the standard HOD quenching mock for satellites and centrals:
  $$f_{\mathrm{sat}}^{\mathrm{q}} = A_{\mathrm{sat}} + \left[\log_{10}(M_{\mathrm{vir}}) - 11\right] B_{\mathrm{sat}}$$
  $$f_{\mathrm{cen}}^{\mathrm{q}} = A_{\mathrm{cen}} + \left[\log_{10}(M_{\mathrm{vir}}) - 11\right] B_{\mathrm{cen}}$$
  where $A_{\mathrm{x}}$ and $B_{\mathrm{x}}$ are stellar-mass-threshold-dependent parameters and both fractions are bounded between $0$ and $1$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\mathrm{vir}}$ | Dark matter halo virial mass | $M_\odot$ or $h^{-1} M_\odot$ ($\Delta_{\mathrm{vir}} \approx 360$) |
| $R_{\mathrm{vir}}$ | Dark matter halo virial radius | $\mathrm{Mpc}$ or $h^{-1}\mathrm{Mpc}$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ (quenched $< 10^{-11}\ \mathrm{yr}^{-1}$) |
| $V_{\mathrm{peak}}$ | Peak maximum circular velocity over halo history | $\mathrm{km\,s^{-1}}$ |
| $M_{\mathrm{peak}}$ | Peak virial mass over halo history | $M_\odot$ or $h^{-1} M_\odot$ |
| $P(N_{\mathrm{gal}} \mid M_{\mathrm{vir}})$ | Halo occupation distribution | dimensionless probability |
| $f_{\mathrm{cen}}^{\mathrm{q}}, f_{\mathrm{sat}}^{\mathrm{q}}$ | Quenched fractions of centrals and satellites | dimensionless, $\in [0, 1]$ |
| $R$ | Projected separation around isolated primary | $h^{-1}\mathrm{Mpc}$ |
| $t_{\mathrm{acc}}$ | Subhalo accretion time onto host halo | $\mathrm{Gyr}$ |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — Observational galaxy and group catalogs (including **NYU-VAGC** (`entities/nyu-vagc`, candidate)) providing the 1-halo and 2-halo conformity measurements used as the empirical benchmark.[^raw]
- [Bolshoi Simulation](../entities/bolshoi.md) — Collisionless $N$-body simulation ($2048^3$ particles, $250\ h^{-1}\mathrm{Mpc}$ box) underlying all mock galaxy catalogs.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — 6D phase-space plus time (sub)halo finder and merger trees used to identify host halos and subhalos in Bolshoi.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Source of DR7/NYU-VAGC isolated-primary conformity and group-catalog measurements.
- [Bolshoi Simulation](../entities/bolshoi.md) — Dark matter $N$-body simulation from the MultiDark database.
- [ROCKSTAR](../entities/rockstar.md) — Halo and subhalo cataloger used on Bolshoi snapshots.
- **NYU-VAGC** (`entities/nyu-vagc`, candidate) — Value-added SDSS galaxy catalog used for volume-limited isolated-primary selection.

## Concepts Covered
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Central focus of the paper, distinguishing halo assembly bias from central and satellite galaxy assembly bias.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Standard $M_{\mathrm{vir}}$-only formalism tested and shown unable to produce 2-halo conformity.
- [Halo Model](../concepts/halo-model.md) — Framework distinguishing 1-halo (intra-halo) from 2-halo (inter-halo) conformity.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Physical and empirical modeling of central and satellite quenching ($\mathrm{sSFR} < 10^{-11}\ \mathrm{yr}^{-1}$).
- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Correlations between central/primary and neighbor sSFRs on 1-halo and 2-halo ($1\text{--}5\ \mathrm{Mpc}$) scales.
- **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) — Mapping $V_{\mathrm{peak}}$ or $M_{\mathrm{peak}}$ to $M_*$ with $0.15\ \mathrm{dex}$ scatter.
- **Age Matching** (`concepts/age-matching`, candidate) — Empirical galaxy-halo co-evolution model that naturally generates 2-halo conformity via central galaxy assembly bias.

## Limitations & Caveats
- The exploration of satellite-based quenching models is not exhaustive, so a secondary contribution from satellite SFRs to 2-halo conformity cannot be strictly ruled out, though centrals dominate galaxy abundance at the stellar masses studied.[^raw]
- Age matching is used strictly as an illustrative model that produces strong 2-halo conformity rather than a claim that it is the unique or exact physical mechanism.[^raw]
- The 2-halo conformity signal around isolated primaries is not readily computable within the analytical halo model framework, necessitating mock-catalog forward modeling.[^raw]
- Any isolated-primary selection criterion suffers from some degree of satellite contamination, requiring explicit mock testing to separate selection artifacts from true central assembly bias.[^raw]

## Key Figures
- `standard_HOD.eps` — Standard HOD quenching model 2-halo conformity / occupation illustration.[^raw]
- `two_halo_wetzel_0327.eps` — 2-halo conformity prediction from the delayed-then-rapid satellite quenching model.[^raw]
- `age_matching.eps` — 2-halo conformity signal in the age matching mock, including central- and satellite-shuffled tests.[^raw]
- `central_assembias_only.eps` — Isolation of central galaxy assembly bias contribution to 2-halo conformity.[^raw]
- `satellite_assembias_only.eps` — Isolation of satellite galaxy assembly bias contribution to 2-halo conformity.[^raw]
- `all_HOD_comparison.eps` — Comparison of total HODs across the mock galaxy catalogs.[^raw]
- `blue_HOD_comparison.eps` — Comparison of star-forming (blue) galaxy HODs across models.[^raw]
- `red_HOD_comparison.eps` — Comparison of quenched (red) galaxy HODs across models.[^raw]
- `all_2PCF_comparison.eps` — Comparison of two-point correlation functions for all galaxies across models.[^raw]
- `blue_2PCF_comparison.eps` — Comparison of star-forming (blue) galaxy two-point correlation functions across models.[^raw]
- `red_2PCF_comparison.eps` — Comparison of quenched (red) galaxy two-point correlation functions across models.[^raw]
- `HOD_twohalo_mstar_dependence.eps` — Stellar-mass dependence of the 2-halo conformity signal in the HOD framework.[^raw]

[^raw]: Hearin, Andrew P. (2015). "Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias." 2015MNRAS.452.1958H.
