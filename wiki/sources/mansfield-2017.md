---
type: Source
title: "Splashback Shells of Cold Dark Matter Halos"
description: "Introduces the Shellfish algorithm to identify 3D splashback shells of individual simulated CDM halos from single snapshots, revealing their non-ellipsoidal shapes, peak-height dependence, and substructure bias in stacked density profiles."
tags: ["cosmology", "dark-matter-halos", "splashback-radius"]
aliases: ["2017ApJ...841...34M", "1612.01531"]
bibcode: "2017ApJ...841...34M"
arxiv: "1612.01531"
doi: "10.3847/1538-4357/aa7047"
year: 2017
first_author: "Mansfield, Philip"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...841...34M"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...841...34M"
    title: "Splashback Shells of Cold Dark Matter Halos"
    author: "human:mansfield"
    last_modified: "2017-01-01T00:00:00Z"
---

# Mansfield (2017): Splashback Shells of Cold Dark Matter Halos

## Summary
Standard spherical overdensity halo boundaries ($R_\Delta$) suffer from arbitrariness, non-additivity during mergers, and pseudo-evolution due to the time-varying reference density ($\rho_{\rm m}$ or $\rho_{\rm crit}$), and can misclassify backsplash subhalos as isolated halos.[^raw] A more physical boundary is the splashback shell—the 3D caustic surface formed by the first apocenters of infalling dark matter orbits—which separates collapsed, orbiting matter from first-infall material.[^raw]

To measure this surface without requiring dense time-series particle tracking, the authors develop an algorithm implemented in the public code **Shellfish** (SHELL Finding In Spheroidal Halos) that identifies individual 3D splashback shells from a single simulation snapshot.[^raw] The algorithm samples the density field along tens of thousands of 1D lines of sight using spherical particle kernels, locates steepest-slope points via Savitzky-Golay smoothing, prunes points contaminated by neighboring halos or filaments using filtering splines, and fits a flexible Penna-Dines surface to the remaining caustic points.[^raw]

Applying **Shellfish** to a suite of $1024^3$-particle $N$-body simulations spanning box sizes from $62.5\,h^{-1}\,\mathrm{Mpc}$ to $500\,h^{-1}\,\mathrm{Mpc}$, the paper provides the first measurements of individual splashback shell radii ($R_{\rm sp}$), enclosed masses ($M_{\rm sp}$), overdensities ($\Delta_{\rm sp}$), and 3D shapes.[^raw] It demonstrates that $R_{\rm sp}/R_{\rm 200m}$ decreases with both mass accretion rate ($\Gamma_{\rm DK14}$) and peak height ($\nu_{\rm 200m}$), that splashback shells are generally non-ellipsoidal ovals aligned with the inner halo major axis, and that previous stacked-mean density profile estimates of $R_{\rm sp}$ at high accretion rates are biased low by $20\%\text{--}30\%$ due to massive subhalos.[^raw]

## Key Claims & Measurements
- **Algorithm accuracy and convergence:** Above a particle resolution limit of $N_{\rm 200m} = 5\times 10^4$ and for mass accretion rates $\Gamma_{\rm DK14} > 0.5$, **Shellfish** measures splashback shell properties with $< 5\%$ systematic error and percent-level stochastic error.[^raw]
- **Substructure bias in stacked profiles:** Splashback radii measured by **Shellfish** are $20\%\text{--}30\%$ larger than earlier estimates from stacked mean density profiles for rapidly accreting halos ($\Gamma_{\rm DK14} \gtrsim 3$), because massive subhalos in a subset of halos bias the stacked mean slope inward.[^raw]
- **Angular median profile mitigation:** Computing the median density across solid-angle segments in each radial shell ("angular median profile") suppresses subhalo contamination, sharpens the splashback steepening feature, and yields stacked $R_{\rm sp}$ values in good agreement with **Shellfish** for $\Gamma_{\rm DK14} \gtrsim 0.5$.[^raw]
- **Dependence on accretion rate and peak height:** $R_{\rm sp}/R_{\rm 200m}$ decreases with increasing $\Gamma_{\rm DK14}$ and independently decreases with increasing peak height $\nu_{\rm 200m}$ at fixed $\Gamma_{\rm DK14}$ and $z$, with significant halo-to-halo scatter exceeding $10\%$ around the median relation.[^raw]
- **Splashback shell overdensities:** Median splashback overdensities $\Delta_{\rm sp}$ span roughly $70$ to $200$ with strong dependencies on $\nu_{\rm 200m}$, $\Gamma_{\rm DK14}$, and redshift, demonstrating that no single fixed overdensity threshold $\Delta$ corresponds to the splashback shell.[^raw]
- **Non-ellipsoidal 3D shapes and alignment:** Splashback shells exhibit higher surface areas ($A_{\rm sp}$) at fixed ellipticity ($E_{\rm sp}$) than ellipsoids, indicating non-ellipsoidal oval geometries; $A_{\rm sp}$ and $E_{\rm sp}$ show no significant correlation with $M_{\rm 200m}$, $\Gamma_{\rm DK14}$, $R_{\rm sp}$, or redshift, whereas the shell major axes preferentially align with the inner dark matter major axes.[^raw]

## Key Equations & Formalism
- **Spherical overdensity mass definition:**
  $$M(< R_{\Delta})= \Delta\rho_{\rm ref}\ \frac{4}{3}\pi R_\Delta^3$$
  where $\Delta \equiv \rho(<r)/\rho_{\rm ref}$ is the density contrast relative to a reference density $\rho_{\rm ref}$ (either $\rho_{\rm m}$ or $\rho_{\rm crit}$).[^raw]
- **Halo mass accretion rate ($\Gamma_{\rm DK14}$):**
  $$\Gamma_{\rm DK14} \equiv \frac{\ln{M_{\rm 200m}(z_{i+1})} - \ln{M_{\rm 200m}(z_i)}}{\ln{a(z_{i+1})} - \ln{a(z_i)}}$$
  where $z_i \in \{0, 0.5, 1, 2, 4\}$ are redshift intervals separated by roughly a dynamical time and $a(z_i)$ is the scale factor.[^raw]
- **Line-of-sight density estimator:**
  $$\rho_l(r) = \sum_{i=0}^{i<N}\mathbb{I}_{{\rm intr},il}\rho_i H(r - r_{\rm in})H(r_{\rm out} - r)$$
  where $i$ indexes particles modeled as constant-density tophat spheres of radius $R_{\rm kernel}$ and density $\rho_i$, $\mathbb{I}_{{\rm intr},il}$ indicates intersection with line of sight $l$, $H$ is the Heaviside step function, and $r_{\rm in}, r_{\rm out}$ are the entrance and exit intersection radii.[^raw]
- **Splashback shell overdensity:**
  $$\Delta_{\rm sp} \equiv 200 \tilde{M}_{\rm sp}/\tilde{R}_{\rm 200m}$$
  where $\tilde{M}_{\rm sp}$ and $\tilde{R}_{\rm 200m}$ denote the normalized splashback mass and radius ratios modeled as functions of $\Gamma_{\rm DK14}$, $\nu_{\rm 200m}$, and $\Omega_{\rm m}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm sp}$ | Splashback radius of an individual halo shell | $h^{-1}\,\mathrm{Mpc}$ or $R_{\rm 200m}$ |
| $M_{\rm sp}$ | Mass enclosed within the splashback shell | $h^{-1}\,M_\odot$ |
| $\Delta_{\rm sp}$ | Overdensity enclosed by the splashback shell | dimensionless |
| $\Gamma_{\rm DK14}$ | Halo mass accretion rate over dynamical time intervals | dimensionless |
| $\nu_{\rm 200m}$ | Halo peak height | dimensionless |
| $R_\Delta$ | Spherical overdensity radius enclosing contrast $\Delta$ | $h^{-1}\,\mathrm{Mpc}$ |
| $M_\Delta$ | Enclosed spherical overdensity mass within $R_\Delta$ | $h^{-1}\,M_\odot$ |
| $\rho_{\rm m}$ | Mean matter density of the universe | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\rho_{\rm crit}$ | Critical density of the universe | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $N_{\rm 200m}$ | Number of simulation particles within $R_{\rm 200m}$ | dimensionless |
| $R_{\rm kernel}$ | Tophat spherical kernel radius for particle density interpolation | $R_{\rm 200m}$ |
| $A_{\rm sp}$ | Splashback shell asphericity parameter | dimensionless |
| $E_{\rm sp}$ | Splashback shell ellipticity parameter | dimensionless |
| $\theta_\Delta$ | Angle between splashback shell major axis and inner dark matter major axis | radians / degrees |

## Data, Mocks & Tools Used
- **Cosmological $N$-body suite (L0500, L0250, L0125, L0063):** Four $1024^3$-particle simulations with box sizes $L \in \{500, 250, 125, 62.5\}\,h^{-1}\,\mathrm{Mpc}$, particle masses $m_{\rm p}$ from $8.7\times 10^9$ down to $1.7\times 10^7\,h^{-1}\,M_\odot$, and a [Bolshoi](../entities/bolshoi.md)-like flat $\Lambda$CDM cosmology ($\Omega_{\rm m}=0.3$, $\Omega_{\rm b}=0.0469$, $H_0=70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\sigma_8=0.82$, $n_{\rm s}=0.95$).[^raw]
- [Gadget-2](../entities/gadget-2.md) — $N$-body gravitational evolution code used to run the simulation suite from $z=49$ with timestep parameter $\eta = 0.025$.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder used to generate halo catalogs and central dark matter major axes.[^raw]
- [consistent-trees](../entities/consistent-trees.md) — Merger tree code used to construct main progenitor lines for computing $\Gamma_{\rm DK14}$.[^raw]
- **Shellfish** (`entities/shellfish`, candidate) — Publicly released code implementing the single-snapshot 3D splashback shell-finding algorithm.[^raw]

## Entities Mentioned
- **Shellfish** (`entities/shellfish`, candidate) — Primary 3D splashback shell-finding code introduced and validated in this paper.
- [Sparta](../entities/sparta.md) — Particle-apocenter tracking algorithm requiring $\sim 100$ snapshots, cited for comparison.
- [Rockstar](../entities/rockstar.md) — Halo finder providing halo centers, $M_{\rm 200m}$, and inner dark matter major axes.
- [consistent-trees](../entities/consistent-trees.md) — Merger tree builder used for mass accretion history measurements.
- [Gadget-2](../entities/gadget-2.md) — $N$-body simulation code used for the L0500–L0063 suite.
- [Bolshoi](../entities/bolshoi.md) — Simulation suite whose cosmological parameters match the simulations analyzed here.

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Central physical halo boundary studied via individual 3D caustics rather than stacked spherical profiles.
- [Assembly Bias](../concepts/assembly-bias.md) — Discussed as potentially affected by misclassifying backsplash subhalos as isolated halos under $R_\Delta$ boundaries.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Referenced indirectly through peak height $\nu_{\rm 200m}$ and mass-dependent halo populations.
- [Halo Model](../concepts/halo-model.md) — Context for spherical overdensity definitions ($R_\Delta$, $M_\Delta$) and halo boundary conventions.

## Limitations & Caveats
- **Low accretion rate bias:** For halos with $\Gamma_{\rm DK14} \lesssim 0.5$, **Shellfish** underestimates splashback shell radii by $\gtrsim 10\%$; the authors recommend excluding $\Gamma_{\rm DK14} < 0.5$ halos (which removes $20\%$ of Milky Way-sized halos at $z=0$ and a negligible fraction at higher masses or redshifts).[^raw]
- **Resolution and environment requirements:** Reliable shell identification requires $N_{\rm 200m} \ge 5\times 10^4$ particles and halos not embedded in extremely dense environments.[^raw]
- **Tessellation estimator convergence:** Phase-space tessellation estimators (tetrahedral, trilinear, tricubic) implemented in **Shellfish** converge too slowly for halos with $N_{\rm 200m} \lesssim 10^7$ and are not used in the main analysis.[^raw]
- **Caveats on $\tilde{M}_{\rm sp}$ and $\Delta_{\rm sp}$ fits:** The simple power-law model for $\tilde{M}_{\rm sp}$ has known residuals and skewness at low redshift and high $\Gamma_{\rm DK14}$ driven by massive subhalos located between $R_{\rm 200m}$ and $R_{\rm sp}$.[^raw]

## Key Figures
- `los_prof.pdf` — Line-of-sight density profile before and after Savitzky-Golay smoothing, marking the steepest-slope location.[^raw]
- `filtered_points.pdf` — Steepest-slope points for 256 lines of sight in a viewing plane, showing the filtering spline and accepted versus rejected points.[^raw]
- `g_delta_z00.pdf` — Comparison of fitted and **Shellfish**-measured $\Delta_{\rm sp}$ distributions at $z=0$.[^raw]
- `g_delta_z10.pdf` — Comparison of fitted and **Shellfish**-measured $\Delta_{\rm sp}$ distributions at $z=1$.[^raw]
- `align.pdf` — Angular correlation function $\xi(\theta_\Delta)$ between splashback shell major axes and central dark matter major axes.[^raw]
- Additional figures present in the raw archive: `catastrophic.pdf`, `comp_all_z.pdf`, `comp_z05.pdf`, `g_m_z00.pdf`, `g_m_z10.pdf`, `g_r_z00.pdf`, `g_r_z05.pdf`, `g_r_z10.pdf`, `g_r_z20.pdf`, and `intr_algo.pdf`.[^raw]

[^raw]: Mansfield, Philip (2017). "Splashback Shells of Cold Dark Matter Halos." 2017ApJ...841...34M.
