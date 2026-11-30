---
type: Source
title: "The Splashback Radius of Halos from Particle Dynamics. II. Dependence on Mass, Accretion Rate, Redshift, and Cosmology"
description: "Quantifies individual dark matter halo splashback radii and masses from particle apocenters across 12 N-body simulations, providing 5%-accurate fitting functions in accretion rate, peak height, and Omega_m."
tags: ["cosmology", "halo-structure", "splashback-radius", "n-body-simulations"]
aliases: ["2017ApJ...843..140D", "1703.09716"]
bibcode: "2017ApJ...843..140D"
arxiv: "1703.09716"
doi: "10.3847/1538-4357/aa79ab"
year: 2017
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...843..140D"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...843..140D"
    title: "The Splashback Radius of Halos from Particle Dynamics. II. Dependence on Mass, Accretion Rate, Redshift, and Cosmology"
    author: "human:diemer"
    last_modified: "2017-01-01T00:00:00Z"
---

# Diemer (2017): The Splashback Radius of Halos from Particle Dynamics. II. Dependence on Mass, Accretion Rate, Redshift, and Cosmology

## Summary
This paper investigates the splashback radius $R_{\rm sp}$—the apocentric radius of particles on their first orbit after infalling into a dark matter halo—and the enclosed splashback mass $M_{\rm sp}$ for individual halos using the `SPARTA` particle-dynamics algorithm introduced in Paper I.[^raw] Analyzing billions of particle orbits across a suite of 12 dissipationless $N$-body simulations spanning $WMAP$ (Bolshoi), $Planck$, and self-similar cosmologies, the study covers halo masses from dwarf galaxies ($M_{\rm 200m} > 1.7 \times 10^7\,h^{-1}M_\odot$) to massive clusters up to redshift $z = 8$.[^raw]

The authors demonstrate that $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ depend in a non-trivial way on mass accretion rate $\Gamma$, halo mass (parameterized via peak height $\nu$), and redshift (parameterized via $\Omega_{\rm m}$), confirming that $R_{\rm sp}$ is an independent physical halo boundary that cannot be trivially reconstructed from spherical overdensity definitions.[^raw] They provide fitting functions for $R_{\rm sp}/R_{\rm 200m}$, $M_{\rm sp}/M_{\rm 200m}$, and $\Gamma(\nu, z)$ accurate to 5% or better across the explored parameter space, and implement them in the public Python package [Colossus](../entities/colossus.md).[^raw] Finally, they connect the particle-apocenter distribution to density-profile-based definitions and show that existing spherical-collapse analytical models do not capture the observed mass dependence.[^raw]

## Key Claims & Measurements
- **Log-normal scatter:** At fixed accretion rate $\Gamma$, mass, and redshift, $R_{\rm sp}$ and $M_{\rm sp}$ are distributed roughly log-normally with high-value tails, exhibiting a 68% scatter of $0.02$ to $0.1$ dex that decreases with $\nu$ and increases with $\Gamma$.[^raw] When averaging over all $\Gamma$, the scatter is $\approx 0.07$ dex in $R_{\rm sp}$ and $0.04$ to $0.1$ dex in $M_{\rm sp}$.[^raw]
- **Parameter dependencies:** Both $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ decrease with $\Gamma$ and increase with $\Omega_{\rm m}$, while also exhibiting a significant dependence on peak height $\nu$.[^raw] No additional cosmological dependence beyond $\Omega_{\rm m}$ is found across the $WMAP$ and $Planck$ $\Lambda$CDM cosmologies, though self-similar simulations with different power-spectrum slopes ($n = -1.0$ vs. $n = -2.5$) do differ.[^raw]
- **Fitting function accuracy:** The calibrated fitting functions for median $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ (and for $\Gamma$ as a function of $\nu$ and $z$) are accurate to $\le 5\%$ for all $M_{\rm 200m} > 1.7 \times 10^7\,h^{-1}M_\odot$ up to $z = 8$ in both $WMAP$ and $Planck$ cosmologies.[^raw]
- **Connection to density-profile definitions:** The radius of steepest logarithmic density slope measured in stacked profiles (More et al. 2015) corresponds roughly to the 75th percentile of particle apocenters ($R_{\rm sp}^{75\%}$), whereas the 87th percentile ($R_{\rm sp}^{87\%}$) yields a $\Gamma$--$R_{\rm sp}$ relation roughly compatible with the 3D `SHELLFISH` density-shell measurements of Mansfield et al. (2017).[^raw]
- **Tension with cluster observations:** For a cluster sample with $\nu = 2.4$ at $z = 0.24$, the fitting function predicts $R_{\rm sp}^{75\%}/R_{\rm 200m} = 1.1$, which is 32% higher than the observed value $R_{\rm sp}/R_{\rm 200m} = 0.837 \pm 0.031$ reported by More et al. (2016) and Baxter et al. (2017).[^raw]
- **Pseudo-evolution baseline:** A static, non-evolving NFW profile has an apparent mass accretion rate of $\Gamma \approx 0.5$ due to pseudo-evolution of $R_{\rm 200m}$, regardless of redshift or halo mass.[^raw]
- **Resolution convergence:** Unlike 3D density-shell methods (`SHELLFISH`) that require $> 50{,}000$ particles per halo, `SPARTA` converges for halos resolved by as few as $1{,}000$ particles.[^raw]

## Key Equations & Formalism
- **Spherical overdensity mass–radius relation:**
  $$M_\Delta = \frac{4\pi}{3} \Delta \rho_{\rm ref} R_\Delta^3$$
  where $\Delta$ is the overdensity threshold and $\rho_{\rm ref}$ is either the mean matter density $\rho_{\rm m}$ or critical density $\rho_{\rm c}$ of the universe.[^raw]
- **Mass accretion rate over one dynamical time:**
  $$\Gamma(a_1) \equiv \frac{\Delta \log(M)}{\Delta \log(a)} = \frac{\log(M_1) - \log(M_0)}{\log(a_1) - \log(a_0)}$$
  where $M = M_{\rm 200m}$ and $a_1 \equiv a(t - t_{\rm dyn})$ spans one dynamical time $t_{\rm dyn} \equiv 2 R_{\rm 200m} / v_{\rm 200m}$ with $v_\Delta \equiv \sqrt{G M_\Delta / R_\Delta}$.[^raw]
- **Splashback overdensity:**
  $$\Delta_{\rm sp} \equiv \frac{3 M_{\rm sp}}{4\pi R_{\rm sp}^3 \rho_{\rm m}}$$
  which is a derived consequence of independently determined $R_{\rm sp}$ and $M_{\rm sp}$, rather than a fundamental defining constant.[^raw]
- **Peak height:**
  $$\nu \equiv \nu_{\rm 200m} = \frac{\delta_{\rm c}}{\sigma(M_{\rm 200m}, z)}$$
  where $\delta_{\rm c}$ is the spherical collapse threshold and $\sigma(M_{\rm 200m}, z)$ is the rms linear density fluctuation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho_{\rm m}$, $\rho_{\rm c}$ | Mean matter density and critical density of the universe | $M_\odot\,h^2\,\mathrm{Mpc}^{-3}$ (or physical) |
| $\Omega_{\rm m}$ | Fractional matter density, $\rho_{\rm m} / \rho_{\rm c}$ | dimensionless |
| $R_{\rm 200m}$, $M_{\rm 200m}$ | Radius and enclosed mass at overdensity $200\rho_{\rm m}$ | $h^{-1}\mathrm{kpc}$ / $h^{-1}\mathrm{Mpc}$, $h^{-1}M_\odot$ |
| $R_{\rm vir}$ | Virial radius with redshift-dependent overdensity | $h^{-1}\mathrm{kpc}$ / $h^{-1}\mathrm{Mpc}$ |
| $\nu$ | Peak height, $\delta_{\rm c} / \sigma(M_{\rm 200m}, z)$ | dimensionless |
| $r_{\rm s}$, $c_\Delta$ | NFW scale radius and concentration $R_\Delta / r_{\rm s}$ | $h^{-1}\mathrm{kpc}$, dimensionless |
| $R_{\rm sp}$, $M_{\rm sp}$ | Halo splashback radius and enclosed mass $M(<R_{\rm sp})$ | $h^{-1}\mathrm{kpc}$, $h^{-1}M_\odot$ |
| $R_{\rm sp}^{\rm mean}$, $R_{\rm sp}^{\rm med}$, $R_{\rm sp}^{75\%}$ | Mean, median, and 75th percentile of particle apocenters | $h^{-1}\mathrm{kpc}$ |
| $\Delta_{\rm sp}$ | Splashback overdensity with respect to $\rho_{\rm m}$ | dimensionless |
| $t_{\rm dyn}$ | Halo dynamical (crossing) time, $2 R_{\rm 200m} / v_{\rm 200m}$ | Gyr |
| $s$ | Instantaneous mass accretion rate, $d\log(M)/d\log(a)$ | dimensionless |
| $\Gamma_{\rm dyn}$ | Mass accretion rate over one $t_{\rm dyn}$, $\Delta\log(M)/\Delta\log(a)$ | dimensionless |

## Data, Mocks & Tools Used
- [CAMB](../entities/camb.md) — Boltzmann code used to compute initial matter power spectra for the $WMAP$ (Bolshoi) and $Planck$ $N$-body simulation suites.[^raw]
- [Colossus](../entities/colossus.md) — Public Python cosmology toolkit implementing the calibrated fitting functions for $R_{\rm sp}/R_{\rm 200m}$, $M_{\rm sp}/M_{\rm 200m}$, and $\Gamma(\nu, z)$.[^raw]
- [WMAP](../entities/wmap.md) — $WMAP7$/Bolshoi cosmology ($H_0=70$, $\Omega_{\rm m}=0.27$, $\sigma_8=0.82$) used for seven $1024^3$-particle boxes (`L2000` down to `L0031`).[^raw]
- [Planck](../entities/planck.md) — $Planck$-only best-fit cosmology ($H_0=67$, $\Omega_{\rm m}=0.32$, $\sigma_8=0.834$) used for three $1024^3$-particle boxes (`L0500-Planck`, `L0250-Planck`, `L0125-Planck`).[^raw]
- [SPARTA](../entities/sparta.md) — Particle-dynamics algorithm tracking individual particle apocenters across all simulation snapshots to measure $R_{\rm sp}$ and $M_{\rm sp}$.[^raw]

## Entities Mentioned
- [CAMB](../entities/camb.md) — Initial power-spectrum generator for the $\Lambda$CDM simulations.[^raw]
- [Colossus](../entities/colossus.md) — Software distribution hosting the paper's splashback fitting functions.[^raw]
- [Planck](../entities/planck.md) — Reference cosmology for testing $\Omega_{\rm m}$ and cosmological parameter dependence.[^raw]
- [WMAP](../entities/wmap.md) — Fiducial Bolshoi cosmology for the primary simulation suite.[^raw]

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Primary subject: particle-apocenter measurement of $R_{\rm sp}$ and $M_{\rm sp}$ and their scaling with $\Gamma$, $\nu$, $z$, and cosmology.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Benchmark halo profile used to illustrate pseudo-evolution ($\Gamma \approx 0.5$) and inner profile steepening relative to power-law collapse models.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Referenced via peak height $\nu$ and halo boundary definitions.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Highlighted in conclusions as a key topic to revisit with $R_{\rm sp}$-based halo catalogs.[^raw]
- [Halo Model](../concepts/halo-model.md) — Referenced in the introduction via halo occupation distributions and galaxy-halo connection models.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Noted in the introduction as an observational probe showing hints of the splashback feature in clusters.[^raw]

## Limitations & Caveats
- **Unexplained mass dependence in theory:** No existing semi-analytical spherical-collapse model (e.g., Adhikari et al. 2014; Shi 2016) predicts the observed $\nu$ dependence of $R_{\rm sp}/R_{\rm 200m}$, likely because they assume power-law or extreme-concentration profiles rather than realistic mass-dependent concentration–mass relations.[^raw]
- **Non-universality across power-spectrum slopes:** While $\Omega_{\rm m}$ captures the cosmology dependence between $WMAP$ and $Planck$, $R_{\rm sp}/R_{\rm 200m}$ varies significantly between self-similar simulations with $n = -1.0$ and $n = -2.5$, indicating sensitivity to $P(k)$ shape beyond $\Omega_{\rm m}$.[^raw]
- **Subhalo exclusions:** `SPARTA` could not determine $R_{\rm sp}$ for a small fraction of halos that had recently been subhalos.[^raw]
- **Observational systematics:** Comparing particle-apocenter $R_{\rm sp}$ to stacked cluster observations is complicated by cluster-finder selection effects, spherical-symmetry assumptions, and substructure biasing the steepest-slope radius.[^raw]
- **Dissipationless simulations:** All simulations are dark-matter-only; connecting particle apocenters directly to satellite galaxies requires hydrodynamical simulations.[^raw]

## Key Figures
- `viz_rsp_percentile87_lowres.pdf` — Projected density slice ($30 \times 30 \times 15\,h^{-3}\mathrm{Mpc}^3$) from `L0125` comparing conventional $R_{\rm vir}$ (orange) and $R_{\rm sp}^{87\%}$ (white) around a central $M_{\rm 200m} = 1.2 \times 10^{14}\,h^{-1}M_\odot$ halo.[^raw]
- `distribution_rsp.pdf` — Distribution of particle splashback radii in halos.[^raw]
- `gammarsp_stats.pdf` — Summary statistics of the $\Gamma$--$R_{\rm sp}$ relation.[^raw]
- `gammarsp_fits.pdf` — Fitting function comparisons for $\Gamma$--$R_{\rm sp}$ and $M_{\rm sp}$.[^raw]
- `gammarsp_redshift.pdf` — Redshift evolution of the $\Gamma$--$R_{\rm sp}$ relation.[^raw]
- `gammarsp_cosmo_mean.pdf` — Cosmology dependence of the mean $\Gamma$--$R_{\rm sp}$ relation.[^raw]
- `nu_gamma.pdf` — Relation between peak height $\nu$ and mass accretion rate $\Gamma$.[^raw]
- `nu_qsp_fits.pdf` — Fits for splashback quantities as a function of peak height $\nu$.[^raw]
- `model_adhikari_shi.pdf` — Comparison against the analytical models of Adhikari et al. (2014) and Shi (2016).[^raw]
- `model_mansfield.pdf` — Comparison against the `SHELLFISH` 3D splashback measurements of Mansfield et al. (2017).[^raw]
- `model_more15_gamma.pdf` — Comparison against the More et al. (2015) $\Gamma$--$R_{\rm sp}$ relation.[^raw]
- `model_more15_nu.pdf` — Comparison against the More et al. (2015) $\nu$--$R_{\rm sp}$ relation.[^raw]

[^raw]: Diemer, Benedikt (2017). "The Splashback Radius of Halos from Particle Dynamics. II. Dependence on Mass, Accretion Rate, Redshift, and Cosmology." 2017ApJ...843..140D.
