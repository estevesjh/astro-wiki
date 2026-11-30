---
type: Source
title: "The Pseudo-evolution of Halo Mass"
description: "Quantifies how spherical overdensity halo mass definitions induce spurious mass growth (pseudo-evolution) from an evolving reference density between z = 1 and z = 0, and traces its impact on the halo mass function, concentration-mass relation, and galaxy/cluster scaling relations."
tags: ["cosmology", "halo-mass-function", "nfw-profile"]
aliases: ["2013ApJ...766...25D", "1207.0816"]
bibcode: "2013ApJ...766...25D"
arxiv: "1207.0816"
doi: "10.1088/0004-637X/766/1/25"
year: 2013
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...766...25D"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...766...25D"
    title: "The Pseudo-evolution of Halo Mass"
    author: "human:diemer"
    last_modified: "2013-01-01T00:00:00Z"
---

# Diemer (2013): The Pseudo-evolution of Halo Mass

## Summary

Dark matter halos lack sharp physical boundaries and are standardly defined as spherical overdensity (SO) regions enclosing an overdensity $\Delta(z)$ relative to a cosmological reference density $\rho_{\rm ref}(z)$—typically the critical density $\rho_c(z)$ or the mean matter density $\bar{\rho}(z)$.[^raw] Because $\rho_{\rm ref}(z)$ decreases with cosmic time, the SO boundary $R_\Delta(z)$ and enclosed mass $M_\Delta(z)$ grow even when a halo's physical density profile $\rho(r)$ remains completely static.[^raw] This paper separates total SO mass evolution into physical accretion ($\Delta M_{\rm phys}$) and definition-driven *pseudo-evolution* ($\Delta M_{\rm pseudo}$), developing both a static NFW analytical model and forward/backward estimators for simulation snapshots.[^raw]

Using halos from the Bolshoi N-body simulation between $z = 1$ and $z = 0$, the authors show that pseudo-evolution accounts for nearly all apparent mass growth in the majority of galaxy-sized halos ($M_{200\bar{\rho}} \lesssim 10^{12}\,h^{-1}\,M_\odot$) and remains a substantial fraction of mass growth even in cluster-scale halos.[^raw] The static NFW model reproduces the average pseudo-evolution in Bolshoi to within a few percent, though individual halos exhibit significant scatter.[^raw]

These results alter the physical interpretation of several foundational cosmological relations.[^raw] The authors show that the near non-evolution of the low-mass halo mass function since $z = 1$ arises from a fortuitous cancellation between pseudo-evolution shifting the mass function to higher masses and the absorption of small halos into larger hosts, while the low-mass evolution of the concentration–mass ($c\text{--}M$) relation is almost entirely driven by pseudo-evolution of $R_\Delta$.[^raw] They further discuss how pseudo-evolution affects the inferred redshift evolution of the stellar mass–halo mass relation (SHMR) and self-similar cluster scaling relations such as $M\text{--}T$.[^raw]

## Key Claims & Measurements

- **Dominance at galaxy scales:** For the majority of low-mass halos with $M_{200\bar{\rho}} \lesssim 10^{12}\,h^{-1}\,M_\odot$, pseudo-evolution accounts for almost all SO mass growth between $z = 1$ and $z = 0$, while physical growth in their density profiles averages about $10\%$.[^raw]
- **Static Bolshoi benchmark:** A static Bolshoi halo with $M_{200\bar{\rho}}(z=0) = 2 \times 10^{12}\,h^{-1}\,M_\odot$ undergoes pseudo-evolution from $9.6 \times 10^{11}\,h^{-1}\,M_\odot$ at $z = 1$ to $2 \times 10^{12}\,h^{-1}\,M_\odot$ at $z = 0$ without any physical change in its mass distribution.[^raw]
- **Fractional pseudo-evolution in static NFW halos:** Across $\Delta_m = 200$, $\Delta_c = 500$, and $\Delta_{\rm vir}$ ($\Delta_{\rm vir} \approx 358$ at $z = 0$ and $\approx 180$ at $z > 2$ relative to $\bar{\rho}$), the static NFW model yields a fractional mass change from pseudo-evolution as large as $\sim 0.5$ by $z = 1$, with larger fractional growth in more massive, lower-concentration halos.[^raw]
- **Accuracy of the static NFW model:** The static NFW analytical model reproduces the average pseudo-evolution observed in the Bolshoi simulation to a few percent accuracy, albeit with significant halo-to-halo scatter.[^raw]
- **Cluster-scale contribution:** Even among cluster-sized halos, up to a quarter of the population experiences no appreciable physical accretion between $z = 1$ and $z = 0$, and for $M_{500c}$ pseudo-evolution accounts for roughly one-third of the total mass evolution since $z = 1$.[^raw]
- **Halo mass function & $c\text{--}M$ relation:** Pseudo-evolution shifts $dN/d\ln M$ toward higher masses—canceling the loss of small halos absorbed into larger hosts at $z \le 1$—and accounts for almost all evolution of the low-mass end of the $c\text{--}M$ relation since $z = 1$.[^raw]

## Key Equations & Formalism

- **Spherical overdensity (SO) halo mass definition:**
  $$M_{\Delta}(z) = \frac{4}{3}\pi R_{\Delta}^3(z)\,\Delta(z)\,\rho_{\rm ref}(z)$$
  where $R_\Delta(z)$ is the physical halo radius enclosing mean overdensity $\Delta(z)$ relative to the reference density $\rho_{\rm ref}(z)$ ($\rho_c$ or $\bar{\rho}$).[^raw]

- **Static NFW mass and concentration evolution:**
  $$M_{\Delta}(z) = M_{\Delta}(z_i)\,\frac{\mu[c_{\Delta}(z)]}{\mu[c_{\Delta}(z_i)]}, \qquad \frac{c_{\Delta}(z)^3}{\mu[c_\Delta(z)]} = \frac{c_{\Delta}(z_i)^3}{\mu[c_\Delta(z_i)]}\left[\frac{\Delta(z_i)\,\rho_{\rm ref}(z_i)}{\Delta(z)\,\rho_{\rm ref}(z)}\right]$$
  where $\mu[x] = \ln(1+x) - x/(1+x)$, $c_\Delta = R_\Delta/r_s$, and $z_i$ is the reference epoch at which the physical NFW profile $\rho(r)$ is fixed.[^raw]

- **Differential decomposition into pseudo-evolution and physical accretion:**
  $$\frac{dM_\Delta}{dz} = 4\pi R_\Delta^2\,\rho(R_\Delta,z)\,\frac{dR_\Delta}{dz} + \int_{0}^{R_\Delta(z)} 4\pi r^2\,\frac{d\rho(r)}{dz}\,dr$$
  where the first term gives the instantaneous pseudo-evolution from the moving boundary $R_\Delta(z)$ and the second term gives true physical accretion $\Delta M_{\rm phys}$.[^raw]

- **Self-similar cluster temperature–mass scaling:**
  $$T \propto \left[ E(z)\,M_{\Delta} \right]^{2/3}, \qquad E(z) = \sqrt{\Omega_{\Lambda} + \Omega_m (1+z)^3}$$
  where $E(z)$ accounts for the evolution of $\rho_c(z) \propto E^2(z)$ in $R_\Delta$, but not for the pseudo-evolution of $M_\Delta$ itself.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\Delta(z)$ | Spherical overdensity halo mass at redshift $z$ | $h^{-1}\,M_\odot$ |
| $R_\Delta(z)$ | Physical spherical overdensity halo radius | physical length |
| $\Delta(z)$ | Overdensity threshold ($\Delta_c$, $\Delta_m$, or $\Delta_{\rm vir}$) | dimensionless |
| $\rho_{\rm ref}(z)$ | Reference density ($\rho_c$ or $\bar{\rho}$) | physical mass density |
| $\rho_c(z)$ | Critical density of the universe | physical mass density |
| $\bar{\rho}(z)$ | Mean matter density of the universe ($\propto (1+z)^3$) | physical mass density |
| $r_s$ | NFW scale radius | physical length |
| $\rho_s$ | NFW characteristic scale density | physical mass density |
| $c_\Delta$ | Halo concentration ($R_\Delta / r_s$) | dimensionless |
| $\Delta M_{\rm pseudo}$ | Cumulative mass change from pseudo-evolution | $h^{-1}\,M_\odot$ |
| $\Delta M_{\rm phys}$ | Cumulative mass change from physical accretion | $h^{-1}\,M_\odot$ |
| $E(z)$ | Dimensionless Hubble expansion rate $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used

- [Bolshoi Simulation](../entities/bolshoi.md) — Primary cosmological N-body simulation used to measure halo density profiles, infall velocities, and SO mass accretion histories between $z = 1$ and $z = 0$.[^raw]
- [MultiDark Simulation](../entities/multidark.md) — Simulation and MultiDark database acknowledgments for large-volume N-body data access.[^raw]

## Entities Mentioned

- [Bolshoi Simulation](../entities/bolshoi.md) — Cosmological N-body simulation providing halo profiles and mass evolution histories.[^raw]
- [MultiDark Simulation](../entities/multidark.md) — N-body simulation and database acknowledged for providing simulation data.[^raw]
- **Via Lactea** (`entities/via-lactea`, candidate) — Milky Way-sized N-body halo cited as prior evidence of negligible physical growth after $z = 1$.[^raw]

## Concepts Covered

- **Pseudo-evolution of Halo Mass** (`concepts/pseudo-evolution`, candidate) — Spurious evolution of SO halo mass driven by redshift evolution of the reference density $\rho_{\rm ref}(z)$ rather than physical accretion.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Shown to experience a shift toward higher masses from pseudo-evolution that cancels low-mass halo absorption into larger hosts since $z = 1$.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Used as the baseline analytical density profile for predicting static-halo pseudo-evolution.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Low-mass evolution since $z = 1$ shown to be almost entirely accounted for by pseudo-evolution of $R_\Delta$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Discussed in connection with $\Delta_m = 200$ mass definitions and galaxy–halo scaling relations.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Discussed in the context of self-similar cluster scaling relations ($M\text{--}T$) and $M_{500c}$ mass calibration.[^raw]
- [Galaxy Stellar Mass Function / SHMR](../concepts/stellar-mass-function.md) — Implications of pseudo-evolution for interpreting the redshift evolution of the stellar mass–halo mass relation.[^raw]

## Limitations & Caveats

- **Snapshot spacing:** Exact separation of $\Delta M_{\rm pseudo}$ and $\Delta M_{\rm phys}$ requires knowing $\rho(r, z_c)$ at the exact boundary-crossing epoch $z_c$; sparsely spaced simulation snapshots require forward or backward estimators that systematically under- or overestimate pseudo-evolution when profiles evolve.[^raw]
- **Halo-to-halo scatter:** While the static NFW model predicts average pseudo-evolution to a few percent accuracy, individual halos exhibit substantial scatter in physical profile evolution.[^raw]
- **FoF halo definitions:** The quantitative analysis is restricted to SO halo definitions; Friends-of-Friends (FoF) halos use a fixed comoving linking length whose physical extent grows as $(1+z)^{-1}$, which also induces pseudo-evolution in diffuse accretion that is left for future work.[^raw]
- **Cluster observables:** Different baryonic cluster observables depend differently on the halo boundary, making it non-trivial to define a single practical, pseudo-evolution-free mass proxy for both simulations and observations.[^raw]

## Key Figures

- `figure_static.eps` — Visualization of the static halo model for a Bolshoi halo of $M_{200\bar{\rho}}(z=0) = 2 \times 10^{12}\,h^{-1}\,M_\odot$, showing how $\bar{\rho} \propto (1+z)^3$ drives pseudo-evolution from $9.6 \times 10^{11}\,h^{-1}\,M_\odot$ at $z=1$ to $2 \times 10^{12}\,h^{-1}\,M_\odot$ at $z=0$.[^raw]
- `figure_analytic.eps` — Static NFW model predictions for fractional pseudo-evolution of $M_{200\bar{\rho}}$, $M_{500c}$, and $M_{\rm vir}$ as a function of $E(z)$ across halo masses.[^raw]
- `figure_fe_be.eps` — Diagram contrasting true pseudo-evolution against forward-evolution and backward-evolution estimators for physically accreting and mass-losing halos.[^raw]
- `figure_cM.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_evo_M.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_evo_rho.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_mah200b_backward.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_mah200b_forward_overz1.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_mah500c_backward.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_mah500c_forward_overz1.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_mfe_tinker.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_pefrac_M200m.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).
- `figure_pefrac_M500c.eps` — Extracted figure from raw directory (caption not included in provided text excerpt).

[^raw]: Diemer, Benedikt (2013). "The Pseudo-evolution of Halo Mass." 2013ApJ...766...25D.
