---
type: Source
title: "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary"
description: "Quantifies how spherical overdensity and splashback halo boundary definitions alter subhalo and flyby fractions across mass, redshift, and cosmology in N-body simulations."
tags: ["cosmology", "splashback-radius", "subhalos", "dark-matter-halos"]
aliases: ["2021ApJ...909..112D", "2007.10992"]
bibcode: "2021ApJ...909..112D"
arxiv: "2007.10992"
doi: "10.3847/1538-4357/abd947"
year: 2021
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021ApJ...909..112D"
sources:
  - id: "raw"
    resource: "../../raw/2021ApJ...909..112D"
    title: "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary"
    author: "human:diemer"
    last_modified: "2021-01-01T00:00:00Z"
---

# Diemer (2021): Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary

## Summary
The classification of dark matter halos as isolated hosts or subhalos underpins models of structure formation and the galaxy–halo connection, including halo occupation distributions, subhalo abundance matching, cluster richness mass proxies, and assembly bias studies.[^raw] Conventionally, subhalos are defined to lie within a spherical overdensity (SO) boundary such as $R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, or $R_{\rm 200m}$, even though infalling subhalos begin losing mass around $2\,R_{\rm vir}$ and a substantial population of former satellites ("flyby" or "backsplash" halos) orbits outside $R_{\rm vir}$.[^raw] Using the Erebos suite of $N$-body simulations alongside Rockstar, Consistent-Trees, SPARTA, and MORIA catalogs, this paper systematically quantifies how the subhalo fraction $f_{\rm sub}$ and flyby fraction $f_{\rm fb}$ depend on the chosen halo boundary definition.[^raw]

Switching from $R_{\rm vir}$ to $R_{\rm 500c}$ reduces the subhalo abundance by up to 60%, whereas adopting the physically motivated splashback radius $R_{\rm sp}$—which traces the first apocenter of orbiting particles—increases the subhalo fraction by 50% to 100% at low masses.[^raw] Conversely, larger halo boundaries monotonically reduce the flyby fraction, demonstrating that most flyby halos are misclassified satellites that are naturally recovered as subhalos under $R_{\rm sp}$.[^raw] The paper further shows that $f_{\rm sub}$ behaves as a universal function of peak height $\nu$ and the slope of the linear matter power spectrum, provides a fitting function accurate to 20% across mass, redshift, and cosmology, and highlights the impact of $R_{\rm sp}$ on classifying Local Group dwarf galaxies.[^raw]

## Key Claims & Measurements
- Subhalo fractions vary by factors of unity across different SO definitions: relative to $R_{\rm vir}$, using $R_{\rm 500c}$ yields up to 60% fewer subhalos, while using splashback radii $R_{\rm sp}$ yields 50%–100% more subhalos at the low-mass end.[^raw]
- Subhalo fractions are systematically lower when binned by current bound-only mass ($M_{\rm X,bnd}$) than when binned by peak mass ($M_{\rm X,peak}$) or maximum circular velocity ($V_{\rm max}$).[^raw]
- The flyby fraction $f_{\rm fb}$ decreases as the halo boundary radius increases, indicating that the vast majority of flyby halos are backsplash satellites that are reclassified as subhalos when using $R_{\rm sp}$.[^raw]
- The subhalo fraction can be expressed as a universal function of only peak height $\nu$ and the slope of the linear power spectrum, with a fitting formula for $R_{\rm 200m}$ and $R_{\rm sp}$ accurate to 20% across halo masses, redshifts, and cosmologies (WMAP7, Planck, and self-similar power-law universes with $n \in \{-1.0, -1.5, -2.0, -2.5\}$).[^raw]
- Results are evaluated at $z = 0.13$ rather than $z = 0$ to avoid increased scatter from SPARTA's correction for future particle splashbacks at the final simulation snapshots.[^raw]
- Convergence tests establish minimum particle thresholds of $N_{\rm min} = 500$ ($f_{\rm sub}$) and $N_{\rm min} = 200$ ($f_{\rm fb}$) for current bound mass or peak height in $\Lambda$CDM, increasing to $N_{\rm min} = 1000$ ($f_{\rm sub}$) and $N_{\rm min} = 350$ ($f_{\rm fb}$) when binning in $M_{\rm peak}$ or $V_{\rm max}$ (and $N_{\rm min} = 500$ for $f_{\rm fb}$ in self-similar runs).[^raw]
- Adopting $R_{\rm sp}$ significantly alters the satellite versus flyby classification of dwarf galaxies in the Local Group.[^raw]

## Key Equations & Formalism
- **Peak height definition**:
  $$\nu_{\rm X} = \frac{\delta_{\rm c}}{\sigma(M_{\rm X})}, \quad \delta_{\rm c}(z) = 1.686 \times \Omega_{\rm m}(z)^{0.0055}$$
  where $\delta_{\rm c}(z)$ is the spherical top-hat collapse threshold overdensity and $\sigma(M_{\rm X})$ is the rms linear density fluctuation on mass scale $M_{\rm X}$ (for radius definition $\rm X$).[^raw]
- **Binomial statistical uncertainty on binned fractions**:
  $$\sigma_{f} = \sqrt{\frac{f (1 - f)}{N_{\rm bin}}}$$
  where $f$ is the measured subhalo fraction ($f_{\rm sub}$) or flyby fraction ($f_{\rm fb}$) in a bin containing $N_{\rm bin}$ total halos.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm 500c}, R_{\rm 200c}, R_{\rm vir}, R_{\rm 200m}$ | Spherical overdensity halo radii | comoving or physical length; subscripts denote threshold relative to $\rho_{\rm c}$ or $\rho_{\rm m}$ |
| $R_{\rm X,bnd}, R_{\rm X,all}$ | Bound-only and all-particle SO radii for definition $\rm X$ | length |
| $R_{\rm sp}, R_{\rm sp,mn}, R_{\rm sp,90\%}$ | Splashback radius (general, mean, and 90th percentile of particle apocenters) | length |
| $M_{\rm X}, M_{\rm X,peak}$ | Halo mass inside $R_{\rm X}$ and peak mass along main progenitor branch | $h^{-1}\,M_\odot$ |
| $N_{\rm X}, N_{\rm min}$ | Number of simulation particles in $M_{\rm X}$ and minimum resolution cut | dimensionless |
| $V_{\rm max}$ | Maximum circular velocity of a halo | $\mathrm{km\,s^{-1}}$ |
| $\nu_{\rm X}$ | Peak height $\delta_{\rm c} / \sigma(M_{\rm X})$ | dimensionless |
| $\delta_{\rm c}(z)$ | Linear spherical collapse overdensity threshold | dimensionless |
| $f_{\rm sub}$ | Subhalo fraction | dimensionless |
| $f_{\rm fb}$ | Flyby (backsplash) halo fraction | dimensionless |
| $\sigma_{f}$ | Binomial uncertainty on $f_{\rm sub}$ or $f_{\rm fb}$ | dimensionless |
| $n$ | Spectral index of self-similar power-law initial power spectrum | dimensionless |

## Data, Mocks & Tools Used
- **Erebos** (`entities/erebos`, candidate) — Suite of 15 dissipationless $N$-body simulations spanning WMAP7 $\Lambda$CDM ($31.25$–$2000\,h^{-1}\mathrm{Mpc}$), [Planck](../entities/planck.md)-like $\Lambda$CDM ($125$–$500\,h^{-1}\mathrm{Mpc}$), and four self-similar Einstein–de Sitter power-law cosmologies ($100\,h^{-1}\mathrm{Mpc}$).[^raw]
- [WMAP](../entities/wmap.md) — Reference $\Lambda$CDM cosmology ($\Omega_{\rm m}=0.27$, $h=0.7$, $\sigma_8=0.82$, $n_{\rm s}=0.95$) for the primary seven-box simulation suite and `TestSim100`.[^raw]
- [Planck](../entities/planck.md) — Reference cosmology ($\Omega_{\rm m}=0.32$, $h=0.67$, $\sigma_8=0.834$, $n_{\rm s}=0.9624$) used to constrain the $f_{\rm sub}$ fitting function.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute initial linear matter power spectra for the $\Lambda$CDM simulations.[^raw]
- [2LPTic](../entities/2lptic.md) — Initial conditions generator for particle grids.[^raw]
- [Gadget-2](../entities/gadget-2.md) — $N$-body gravity solver used to run all simulations.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder producing bound-only SO radii, $M_{\rm X}$, and $V_{\rm max}$.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Merger tree builder paired with Rockstar catalogs.[^raw]
- [SPARTA](../entities/sparta.md) — Particle-tracking code used to measure all-particle SO radii and splashback radii ($R_{\rm sp,mn}$, $R_{\rm sp,90\%}$).[^raw]
- **MORIA** (`entities/moria`, candidate) — Catalog and merger-tree extension recombining SPARTA and Rockstar outputs.[^raw]
- [Colossus](../entities/colossus.md) — Python cosmology toolkit used in the analysis.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — WMAP7 $\Lambda$CDM cosmological parameters for the primary Erebos boxes and TestSim100.[^raw]
- [Planck](../entities/planck.md) — Planck-like $\Lambda$CDM cosmology simulations used to calibrate the fitting formula.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder used for base catalogs and bound-only SO properties.[^raw]
- [Colossus](../entities/colossus.md) — Cosmology Python package used in the analysis.[^raw]
- [CAMB](../entities/camb.md) — Code used to generate initial $\Lambda$CDM power spectra.[^raw]
- [Bolshoi](../entities/bolshoi.md) — Simulation whose WMAP7 cosmology was adopted for the Erebos WMAP7 suite.[^raw]
- **SUBFIND** (`entities/subfind.md`) — Referenced in the context of FOF-based subgroup membership definitions.[^raw]

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Core physical halo boundary defined by particle first apocenters; substantially increases $f_{\rm sub}$ and eliminates most flyby halos.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Host-only mass function sensitivity to host–subhalo classification.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Spurious assembly bias signals induced by misclassified flyby halos outside SO boundaries.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy–halo connection modeling reliant on host–subhalo classification.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Observational cluster mass estimation via satellite counts.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Used with the mass–concentration relation to convert $N_{\rm min}$ limits across SO mass definitions.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental process affecting satellite galaxies inside host halos.[^raw]

## Limitations & Caveats
- Unphysical numerical disruption of subhalos ("overmerging") in $N$-body simulations is not corrected (no orphan/ghost tracking is applied; deferred to Diemer & Behroozi 2021, in prep.).[^raw]
- Subhalo mass definition ambiguities (bound-only mass vs. peak mass vs. $V_{\rm max}$) are not resolved; results are instead reported across multiple definitions.[^raw]
- SPARTA's correction for future particle splashbacks introduces scatter in the final snapshots, requiring evaluation at $z = 0.13$ instead of $z = 0$.[^raw]
- Residual non-convergence remains in the flyby fraction $f_{\rm fb}$ in self-similar power-law simulations, and bins with fewer than 2000 halos are omitted from convergence plots due to Poisson noise.[^raw]
- The asymptotic behavior of $f_{\rm sub}$ at very low masses below the simulation resolution limit (e.g., down to a warm dark matter cutoff scale) remains untested.[^raw]

## Key Figures
- `subfrac_conv_wmap7_z01_200m_bnd_cat_M200m_bnd_cat.pdf` — Convergence of $f_{\rm sub}$ across WMAP7 simulations at $z = 0.13$ binned by current $M_{\rm 200m,bnd}$ using $R_{\rm 200m,bnd}$.[^raw]
- `flyby_conv_wmap7_z01_200m_bnd_cat_M200m_bnd_cat.pdf` — Convergence of $f_{\rm fb}$ across WMAP7 simulations at $z = 0.13$ binned by current $M_{\rm 200m,bnd}$ using $R_{\rm 200m,bnd}$.[^raw]
- `subfrac_conv_wmap7_z01_200m_bnd_cat_M200m_peak_cat.pdf` — Convergence of $f_{\rm sub}$ across WMAP7 simulations at $z = 0.13$ binned by $M_{\rm 200m,peak}$.[^raw]
- `flyby_conv_wmap7_z01_200m_bnd_cat_M200m_peak_cat.pdf` — Convergence of $f_{\rm fb}$ across WMAP7 simulations at $z = 0.13$ binned by $M_{\rm 200m,peak}$.[^raw]
- `flyby_conv_wmap7_z01_sp-apr-p90_M200m_bnd_cat.pdf` — Convergence of $f_{\rm fb}$ across WMAP7 simulations at $z = 0.13$ using $R_{\rm sp,90\%}$ binned by $M_{\rm 200m,bnd}$.[^raw]
- `subfrac_conv_ss10_sp-apr-p90_nu200m_bnd_cat.pdf` — Redshift convergence of $f_{\rm sub}$ in the $n = -1$ self-similar simulation using $R_{\rm sp,90\%}$ binned by $\nu_{\rm 200m,bnd}$.[^raw]
- `flyby_conv_ss10_sp-apr-p90_nu200m_bnd_cat.pdf` — Redshift convergence of $f_{\rm fb}$ in the $n = -1$ self-similar simulation using $R_{\rm sp,90\%}$ binned by $\nu_{\rm 200m,bnd}$.[^raw]
- `flyby_univ_200m_bnd_cat_nu200m_bnd_cat.pdf` — Universality of $f_{\rm fb}$ using $R_{\rm 200m,bnd}$ as a function of peak height $\nu_{\rm 200m,bnd}$.[^raw]
- `flyby_wmap7_t00inf_z01_M200m_bnd_cat.pdf` — Flyby fraction in WMAP7 at $z = 0.13$ as a function of $M_{\rm 200m,bnd}$ across radius definitions.[^raw]
- `flyby_wmap7_t00inf_z01_cut_def.pdf` — Flyby fraction in WMAP7 at $z = 0.13$ across mass/cut definitions.[^raw]
- `flyby_wmap7_t00inf_z01_vmax.pdf` — Flyby fraction in WMAP7 at $z = 0.13$ as a function of $V_{\rm max}$.[^raw]
- `flyby_wmap7_t00inf_z20_M200m_bnd_cat.pdf` — Flyby fraction in WMAP7 at $z \approx 2$ as a function of $M_{\rm 200m,bnd}$.[^raw]
- `flyby_wmap7_t00inf_z20_cut_def.pdf` — Flyby fraction in WMAP7 at $z \approx 2$ across mass/cut definitions.[^raw]
- `flyby_wmap7_t00inf_z20_vmax.pdf` — Flyby fraction in WMAP7 at $z \approx 2$ as a function of $V_{\rm max}$.[^raw]
- `localgroup_paper.pdf` — Impact of splashback vs. SO halo boundary definitions on satellite and flyby galaxies in the Local Group.[^raw]

[^raw]: Diemer, Benedikt (2021). "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary." 2021ApJ...909..112D.
