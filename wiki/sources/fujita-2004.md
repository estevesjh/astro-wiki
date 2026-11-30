---
type: Source
title: "Pre-Processing of Galaxies before Entering a Cluster"
description: "Analytical hierarchical clustering models show that galaxy star formation is likely pre-processed in subclusters via strangulation or thermal evaporation before entering a main cluster."
tags: ["galaxy-evolution", "cluster-galaxies", "ram-pressure-stripping"]
aliases: ["2004PASJ...56...29F", "astro-ph/0311193"]
bibcode: "2004PASJ...56...29F"
arxiv: "astro-ph/0311193"
doi: "10.48550/arXiv.astro-ph/0311193"
year: 2004
first_author: "Fujita, Yutaka"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004PASJ...56...29F"
sources:
  - id: "raw"
    resource: "../../raw/2004PASJ...56...29F"
    title: "Pre-Processing of Galaxies before Entering a Cluster"
    author: "human:fujita"
    last_modified: "2004-01-01T00:00:00Z"
---

# Fujita (2004): Pre-Processing of Galaxies before Entering a Cluster

## Summary
This paper investigates the physical mechanisms driving the star-formation decline and morphological transformation of massive disk galaxies in galaxy clusters using analytical models grounded in hierarchical clustering.[^raw] Extending the Press--Schechter formalism to incorporate spatial correlations among initial density fluctuations (SPS), the model distinguishes between the evolution of a main cluster at the center and surrounding subclusters that later merge into it as subhalos.[^raw]

For non-heated intracluster medium (ICM) distributions that trace the dark matter profile, ram-pressure stripping of cold disk gas remains effective in cluster progenitors at high redshift and in lower-mass subclusters because the typical virial density of halos increases with redshift.[^raw] If field galaxies fall directly into a main cluster, ram-pressure stripping begins before the gradual exhaustion of cold disk gas following warm halo gas removal ("strangulation") can finish, limiting the star-formation decline timescale to $\lesssim 1\;\mathrm{Gyr}$ in tension with observations.[^raw]

To resolve this discrepancy, the paper proposes that galaxies undergo "pre-processing" in subclusters prior to main-cluster infall, where non-gravitational preheating of the ICM and tidal forces can suppress ram-pressure stripping and allow strangulation or thermal evaporation of cold gas by the surrounding hot ICM to operate gradually.[^raw] Additionally, dynamical friction timescales indicate that both major and minor galaxy mergers at cluster centers largely ceased at $z \gtrsim 1\text{--}2$, ruling out mergers as the primary driver of spiral-to-S0 morphological transformation at $z \lesssim 1$.[^raw]

## Key Claims & Measurements
- When the ICM spatial distribution follows that of dark matter, ram-pressure stripping is more effective in cluster progenitors at higher redshift despite their smaller masses because the average halo virial density $\rho_{\rm vir}(z) = \rho_{\rm crit}(z)\Delta_{\rm c}(z)$ increases with redshift (e.g., $\propto (1+z)^3$ in an Einstein--de Sitter universe).[^raw]
- Direct infall of field galaxies into a main cluster truncates strangulation via ram-pressure stripping within $\lesssim 1\;\mathrm{Gyr}$, conflicting with observations showing a slower decline in star-formation rates and suppressed star formation at $\sim 1\text{--}10$ virial radii.[^raw]
- Pre-processing in subclusters via strangulation and/or thermal evaporation of cold disk gas by the hot ICM can explain passive spiral galaxies observed well outside cluster cores if ICM preheating ($3T_{\rm p}/2 = 0.8\;\mathrm{keV}$) flattens the gas profile and tidal acceleration inhibits ram-pressure stripping.[^raw]
- Major mergers at the centers of main clusters are rare below $z \lesssim 1.3$, though they can occur down to $z \sim 0.6$ in subclusters; minor mergers largely finished at $z \gtrsim 2$ in both main clusters and subclusters.[^raw]
- Galaxy mergers are not the primary mechanism for the observed morphological transformation from spiral to S0 galaxies at $z \lesssim 1$, which instead requires a longer timescale ($\sim 1\text{--}3\;\mathrm{Gyr}$) consistent with post-strangulation disk instability or tidal interactions.[^raw]
- Massive disk galaxies ($r_{\rm gal} = 10\;\mathrm{kpc}$, $v_{\rm rot} = 220\;\mathrm{km\,s^{-1}}$, stellar gas ejection rate $S = 6\;M_\odot\;\mathrm{yr^{-1}}$) that survive passage through a cluster core can re-accumulate cold gas and resume star formation once ram pressure drops below $\sim 2.0 \times 10^{-11}\;\mathrm{dyn\,cm^{-2}}$ at $v_{\rm rel} = 500\;\mathrm{km\,s^{-1}}$.[^raw]

## Key Equations & Formalism
- Conditional probability of finding a progenitor region of mass $M_1$ ($\delta_1 \geq \delta_{\rm c1}$) at distance $r$ from the center of a halo of mass $M_2$ ($\delta_2 = \delta_{\rm c2}$) in the spatial Press--Schechter (SPS) model:
  $$P(r,M_1,M_2) = \frac{1}{\sqrt{2\pi [1-\epsilon^2(r)]}} \int^{\infty}_{\nu_{\rm 1c}} \exp{\left\{\frac{-[\nu_1-\epsilon(r)\nu_{\rm 2c}]^2}{2[1-\epsilon^2(r)]}\right\}}d\nu_1$$
  where $\nu_{\rm 1c} = \delta_{\rm c1}/\sigma_1$, $\nu_{\rm 2c} = \delta_{\rm c2}/\sigma_2$, and $\epsilon(r) = \sigma_{\rm c}^2(r)/(\sigma_1\sigma_2)$ encodes the two-point correlation function.[^raw]
- Typical mass of progenitor subhalos at redshift $z$ that merge into a halo of mass $M_0$ at $z_0 < z$:
  $$\bar{M}_{\rm SPS}(z|M_0,z_0) = \frac{\int_{M_{\rm min}}^{M_0} M P_{\rm SPS}(M,z|M_0,z_0)d M}{\int_{M_{\rm min}}^{M_0} P_{\rm SPS}(M,z|M_0,z_0)d M}$$
  where $M_{\rm min} = 10^8\;M_\odot$ is the dwarf-galaxy cutoff mass and $P_{\rm SPS}$ is the conditional mass distribution averaged over $R_{\rm in} < r < R_{\rm out}$.[^raw]
- Dark matter density profile and non-heated ICM density profile:
  $$\rho_{\rm m}(r) = \rho_{\rm mv}(r/r_{\rm vir})^{-a}, \qquad \rho_{\rm ICM}(r) = \rho_{\rm ICM, vir} \frac{[1+(r/r_{\rm c})^2]^{-a/2}}{[1+(r_{\rm vir}/r_{\rm c})^2]^{-a/2}}$$
  with power-law slope $a = 2.4$ and core radius $r_{\rm c}/r_{\rm vir} = 0.1$.[^raw]
- ICM mass fraction for gas preheated to adiabat $K_0 = P/\rho_{\rm g}^{5/3}$ prior to cluster accretion:
  $$f_{\rm ICM} = \min \left\{0.040\left(\frac{M_{\rm vir}}{10^{14}\: M_{\odot}}\right) \left(\frac{K_0}{K_{34}}\right)^{-3/2} \left[\frac{t(z)}{10^9\rm\: yr}\right], \:f_{\rm b}\right\}$$
  where $K_{34} = 10^{34}\;\mathrm{erg\,g^{-5/3}\,cm^2}$ and $f_{\rm b} = 0.25 (h/0.5)^{-3/2}$ is the universal baryon fraction.[^raw]
- Condition for cold gas re-accumulation from stellar mass loss after passing the cluster core:
  $$\rho_{\rm ICM}v_{\rm rel}^2 < \frac{16}{v_{\rm rel}} \frac{S}{\pi r_{\rm gal}^2}v_{\rm rot}^2 = 2.0\times 10^{-11} {\rm dyn\; cm^{-2}} \left(\frac{v_{\rm rel}}{500\rm\; km\; s^{-1}}\right)^{-1} \left(\frac{S}{6\; M_\odot\rm \;yr^{-1}}\right) \left(\frac{r_{\rm gal}}{10\rm\; kpc}\right)^{-2} \left(\frac{v_{\rm rot}}{220\rm\; km\; s^{-1}}\right)^{2}$$
  where $S$ is the stellar gas ejection rate, $r_{\rm gal}$ is the galactic disk radius, $v_{\rm rot}$ is the rotation velocity, and $v_{\rm rel}$ is the relative velocity through the ICM.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm vir}$ | Cluster virial mass | $M_\odot$ |
| $r_{\rm vir}$ | Cluster virial radius | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $\Delta_{\rm c}(z)$ | Ratio of mean cluster density to critical density $\rho_{\rm crit}(z)$ | dimensionless |
| $\delta_{\rm c}(z)$ | Critical linear overdensity for spherical collapse | dimensionless |
| $\sigma(M)$ | RMS linear density fluctuation on mass scale $M$ | dimensionless |
| $\bar{M}_{\rm SPS}(z\|M_0,z_0)$ | Typical progenitor subhalo mass at $z$ in the SPS model | $M_\odot$ |
| $\rho_{\rm ICM}(r)$ | Intracluster medium mass density profile | $\mathrm{g\,cm^{-3}}$ |
| $K_0$ | Preheated ICM adiabat ($P/\rho_{\rm g}^{5/3}$) | $\mathrm{erg\,g^{-5/3}\,cm^{2}}$ (scaled by $K_{34}$) |
| $f_{\rm ICM}$ | ICM gas mass fraction within $r_{\rm vir}$ | dimensionless (capped at $f_{\rm b}$) |
| $T_{\rm vir}$ | Cluster virial temperature | $\mathrm{keV}$ or $\mathrm{K}$ |
| $v_{\rm rel}$ | Relative velocity of a galaxy through the ICM | $\mathrm{km\,s^{-1}}$ |
| $v_{\rm rot}$ | Disk galaxy rotation velocity | $\mathrm{km\,s^{-1}}$ |
| $S$ | Gas ejection rate from stars in a disk galaxy | $M_\odot\,\mathrm{yr^{-1}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited galaxy catalog showing passive spiral galaxies at $\sim 1\text{--}10$ virial radii from cluster centers.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam observations of Abell 851 cited as evidence for galaxy color transitions in subclumps well outside the main cluster.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational benchmark for the spatial distribution of passive spiral galaxies.
- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam imaging of Abell 851 subclumps.
- **Abell 851** (`entities/abell-851`, candidate) — High-redshift cluster exhibiting color evolution in surrounding subclumps.

## Concepts Covered
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Cold disk gas removal in main clusters, high-redshift progenitors, and subclusters, plus post-core-passage gas re-accumulation.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Star-formation truncation via strangulation, thermal evaporation of cold gas, and pre-processing in subclusters.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Evolution of spiral and S0 fractions in clusters and outer subclumps relative to major/minor merger rates.
- [NFW Profile](../concepts/nfw-profile.md) — Approximated by a $\rho_{\rm m} \propto r^{-2.4}$ power law in the outer cluster regions to avoid specifying concentration parameters.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Non-gravitational ICM preheating ($K_0$) lowering gas fractions and flattening density profiles in subclusters.

## Limitations & Caveats
- The analytical framework approximates dark matter halos with a single power-law profile ($r^{-2.4}$) rather than a full NFW profile to avoid modeling concentration-mass-redshift dependencies, and adopts the isothermal ($r^{-2}$) hydrostatic solution as an approximation for adiabatic preheated gas.[^raw]
- The model ignores the self-gravity of the ICM and relies on idealized spherical symmetry rather than full cosmological hydrodynamics.[^raw]
- Tracking long-term galaxy orbits and star-formation resumption after core passage is beyond the scope of the analytical treatment because gravitational scattering by other galaxies and the evolving cluster potential require numerical simulations.[^raw]
- Warm halo gas assumed by strangulation models has not been directly detected in nearby spiral galaxies, motivating thermal evaporation as an alternative pre-processing channel.[^raw]

## Key Figures
- `f1.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f2a.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f2b.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f2c.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f3a.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f3b.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f3c.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f4.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f5a.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f5b.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f5c.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f6a.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f6b.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f6c.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]
- `f7a.eps` — Extracted figure file in raw directory (details not included in the provided text excerpt).[^raw]

[^raw]: Fujita, Yutaka (2004). "Pre-Processing of Galaxies before Entering a Cluster." 2004PASJ...56...29F.
