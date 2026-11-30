---
type: Source
title: "The splashback boundary of haloes in hydrodynamic simulations"
description: "Investigates the splashback radius R_sp across dark matter, gas, and galaxy density profiles in the IllustrisTNG (TNG300) hydrodynamic and dark-matter-only simulations as a function of mass, accretion rate, and redshift."
tags: ["simulations", "splashback-radius", "baryonic-physics"]
aliases: ["2021MNRAS.504.4649O", "2012.00025"]
bibcode: "2021MNRAS.504.4649O"
arxiv: "2012.00025"
doi: "10.48550/arXiv.2012.00025"
year: 2021
first_author: "O'Neil, Stephanie"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.504.4649O"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.504.4649O"
    title: "The splashback boundary of haloes in hydrodynamic simulations"
    author: "human:o-neil"
    last_modified: "2021-01-01T00:00:00Z"
---

# O'Neil (2021): The splashback boundary of haloes in hydrodynamic simulations

## Summary
This paper investigates the [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp}$)—a physically motivated halo boundary separating infalling and collapsed matter—in the TNG300 volume of the [IllustrisTNG](../entities/illustristng.md) magnetohydrodynamic simulations and its dark-matter-only counterpart (TNG300-DM).[^raw] Using the point of steepest slope in spherically averaged radial density profiles as an observable proxy for $R_{\rm sp}$, the authors study haloes with $10^{13}\,\mathrm{M}_{\odot} < M_{\rm200m} < 10^{15}\,\mathrm{M}_{\odot}$ over $0 \le z \le 1$, excluding haloes within $10\,R_{\rm200m}$ of a more massive object.[^raw] To avoid systematic biases from fitting the density profile directly, they explicitly fit the derivative of the density profile with eight free parameters, finding that this yields $R_{\rm sp}$ values $\sim 5\%$ larger than other fitting methods while maintaining low $\chi^2$ across mass, accretion rate, and redshift.[^raw]

The authors measure $R_{\rm sp}$ separately for dark matter, total mass, gas, and satellite galaxies, and examine its dependence on halo mass $M_{\rm200m}$, mass accretion rate $\Gamma$ (measured over one dynamical time using SubLink merger trees), and redshift $z$.[^raw] Across all components, $R_{\rm sp}/R_{\rm200m}$ decreases with increasing halo mass, accretion rate, and redshift.[^raw] Gas profiles consistently exhibit a steepest-slope radius $\sim 10$–$20\%$ smaller than dark matter profiles (with larger offsets at higher masses), reflecting collisional shock physics rather than collisionless orbital dynamics.[^raw] Galaxy number density profiles agree closely with dark matter for $M_{\rm200m} > 10^{13.5}\,\mathrm{M}_{\odot}$, but yield a $\sim 12\%$ smaller $R_{\rm sp}$ for $10^{13}\,\mathrm{M}_{\odot} < M_{\rm200m} < 10^{13.5}\,\mathrm{M}_{\odot}$, likely due to dynamical friction.[^raw] Comparing TNG300-1 with TNG300-1-DM shows differences below $5\%$, demonstrating that baryonic physics has minimal impact on $R_{\rm sp}$ in dark matter and total mass profiles and that dark-matter-only predictions remain reliable in physical contexts.[^raw]

## Key Claims & Measurements
- **Derivative-optimised fitting bias:** Explicitly fitting the derivative of the stacked density profile with eight free parameters yields $R_{\rm sp}$ values $\sim 5\%$ larger than methods that fit the density profile first and then differentiate.[^raw]
- **Sample size:** In TNG300-1 (TNG300-1-DM), the isolated halo sample ($M_{\rm200m} > 10^{13}\,\mathrm{M}_{\odot}$, excluding haloes within $10\,R_{\rm200m}$ of a larger halo) comprises 1,401 (1,529) haloes at $z=0.0$, peaking at 1,578 (1,725) at $z=0.4$, and 1,393 (1,547) at $z=1.0$.[^raw]
- **Mass and redshift trends:** Stacking haloes in four logarithmically spaced mass bins across $10^{13}$–$10^{15}\,\mathrm{M}_{\odot}$ shows that $R_{\rm sp}/R_{\rm200m}$ decreases with increasing $M_{\rm200m}$ and decreases with increasing redshift $z$ ($0 \le z \le 1$) at fixed $M_{\rm200m}$.[^raw]
- **Gas vs. dark matter:** The radius of steepest slope in gas density profiles is $\sim 10$–$20\%$ smaller than in dark matter profiles, with the fractional offset increasing for more massive haloes.[^raw]
- **Galaxies vs. dark matter:** $R_{\rm sp}$ from galaxy number density profiles agrees with dark matter for $M_{\rm200m} > 10^{13.5}\,\mathrm{M}_{\odot}$, but is $\sim 12\%$ lower than dark matter for $10^{13}\,\mathrm{M}_{\odot} < M_{\rm200m} < 10^{13.5}\,\mathrm{M}_{\odot}$.[^raw]
- **Accretion rate dependence:** Stacking haloes in eight accretion-rate bins across $0 \le \Gamma \le 5$ shows $R_{\rm sp}/R_{\rm200m}$ decreases with $\Gamma$; at low accretion rates ($\Gamma < 1$), a secondary smaller caustic appears interior to $R_{\rm sp}$.[^raw]
- **Modified More et al. (2015) fit:** Fitting $R_{\rm sp}/R_{\rm200m}$ simultaneously across $\Gamma$ and $z$ for TNG300-1 dark matter profiles yields $A = 0.80$, $B = 0.26$, $C = 1.14$, and $D = 1.25$.[^raw]
- **Baryonic impact:** Comparing dark matter and total mass profiles in TNG300-1 against dark matter in TNG300-1-DM gives differences of $< 5\%$ across all mass, accretion-rate, and redshift bins.[^raw]

## Key Equations & Formalism
- **Critical density of the universe:**
  $$\rho_{\rm c} = \frac{3H^2(t)}{8\pi G}$$
  where $H(t)$ is the time-dependent Hubble factor and $G$ is the gravitational constant; the mean matter density is $\rho_{\rm m} = \Omega_{\rm m}\rho_{\rm c}$.[^raw]
- **Spherical overdensity radius ($R_{\rm200m}$):**
  $$R_{\rm200m} = \left(\frac{3M_{\rm200m}}{4\pi200\rho_{\rm m}}\right)^{1/3}$$
  where $M_{\rm200m}$ is the mass enclosed within a sphere of mean density $200\rho_{\rm m}$.[^raw]
- **Halo mass accretion rate:**
  $$\Gamma = \frac{\Delta\log_{10} M}{\Delta\log_{10} a}$$
  where $M = M_{\rm200m}$ and $a$ is the cosmological scale factor, evaluated across one dynamical time.[^raw]
- **Halo dynamical time:**
  $$t_{\rm dyn}(z) = 2^{3/2}t_{\rm H}(z)\left(\frac{\rho_{\Delta}(z)}{\rho_{\rm c}(z)}\right)^{-1/2} = \frac{t_{\rm H}}{5\sqrt{\Omega_{\rm m}}}$$
  where $t_{\rm H}$ is the Hubble time and $\rho_{\Delta}/\rho_{\rm c} = 200\Omega_{\rm m}$ for $M_{\rm200m}$.[^raw]
- **Modified More et al. (2015) splashback–accretion relation:**
  $$\frac{R_{\rm sp}}{R_{\rm200m}} = A[1+B\Omega_{\rm m}(z)]\left(1+Ce^{-\Gamma/D}\right)$$
  fitted across all redshifts simultaneously with $A=0.80$, $B=0.26$, $C=1.14$, and $D=1.25$ for TNG300-1 dark matter profiles.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm sp}$ | Splashback radius (steepest slope of density profile) | length (kpc / Mpc) or $R_{\rm200m}$ |
| $R_{\rm200m}$ | Spherical overdensity radius enclosing $200\rho_{\rm m}$ | length (kpc / Mpc) |
| $M_{\rm200m}$ | Halo mass enclosed within $R_{\rm200m}$ | $\mathrm{M}_{\odot}$ |
| $\rho_{\rm c}$ | Critical density of the universe | mass density |
| $\rho_{\rm m}$ | Mean matter density of the universe ($\Omega_{\rm m}\rho_{\rm c}$) | mass density |
| $\Gamma$ | Halo mass accretion rate over one dynamical time | dimensionless |
| $t_{\rm dyn}$ | Halo dynamical time ($t_{\rm H} / (5\sqrt{\Omega_{\rm m}})$) | time |
| $t_{\rm H}$ | Hubble time | time |
| $a$ | Cosmological scale factor | dimensionless |
| $z$ | Redshift | dimensionless |
| $\Omega_{\rm m}$ | Cosmic matter density parameter | dimensionless |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — TNG300-1 (plus TNG300-2, TNG300-3 for convergence) magnetohydrodynamic simulations and TNG300-1-DM dark-matter-only run in a $302\,\mathrm{Mpc}$ periodic box.[^raw]
- [AREPO](../entities/arepo.md) — Moving-mesh cosmological magnetohydrodynamics code used to run IllustrisTNG.[^raw]
- [Subfind](../entities/subfind.md) — Halo and subhalo finder used alongside Friends-of-Friends ($b=0.2$) to identify main haloes, centres, and satellite galaxies ($M_{\rm200m} > 10^9\,\mathrm{M}_{\odot}$ with non-zero stellar mass).[^raw]
- **SubLink** (`entities/sublink`, candidate) — Merger tree algorithm used to trace main progenitors over one dynamical time to compute $\Gamma$.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted cosmological parameters ($\Omega_{\rm m} = 0.3089$, $\Omega_{\rm b} = 0.0486$, $\Omega_{\Lambda} = 0.6911$, $\sigma_8 = 0.8159$, $n_s = 0.9667$, $h = 0.6774$).[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite analysed (TNG300-1, TNG300-2, TNG300-3, TNG300-1-DM).
- [Subfind](../entities/subfind.md) — Structure finder defining main haloes, most-bound centres, and subhaloes.
- [Planck](../entities/planck.md) — Reference cosmology for the TNG300 runs.
- [SDSS](../entities/sdss.md) — Cited as an example of existing optical surveys used for splashback studies.
- [eROSITA](../entities/erosita.md) — Highlighted as a future X-ray mission for observing splashback-like features in gas.
- [Roman](../entities/roman.md) — Highlighted as a future mission for optical/IR splashback observations.
- [JWST](../entities/jwst.md) — Highlighted as a future facility for splashback observations.

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Central physical halo boundary studied via the steepest slope of stacked density profiles.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova winds and AGN feedback schemes in IllustrisTNG and their negligible ($< 5\%$) net impact on dark-matter $R_{\rm sp}$.
- [Halo Model](../concepts/halo-model.md) — Spherical overdensity definitions ($R_{\rm200m}$, $M_{\rm200m}$), pseudoevolution, and outer-profile transitions.
- [NFW Profile](../concepts/nfw-profile.md) — Classical inner halo density profile contrasted with outer-profile steepening models.

## Limitations & Caveats
- The steepest-slope method is not robust for individual haloes in TNG300, requiring stacking in bins of mass or accretion rate.[^raw]
- The steepest slope of the spherically averaged density profile is an observable proxy rather than the exact trajectory-based first-apocentre definition of $R_{\rm sp}$, and the choice of profile-fitting method introduces a $\sim 5\%$ systematic shift.[^raw]
- Haloes within $10\,R_{\rm200m}$ of a more massive halo are excluded to avoid environmental interference, which preferentially removes haloes in dense environments and low-accretion-rate systems.[^raw]
- Even with a modified More et al. (2015) functional form, the fitted curve shapes and redshift spacings still show discrepancies relative to the simulation measurements given profile noise.[^raw]
- Observational selection effects, projection, membership determination, and magnitude limits on satellite galaxies are not modelled and are left for future work.[^raw]

## Key Figures
- `Fit_Comparison_Profile.pdf` — Comparison of density profile fitting methods and the resulting steepest-slope $R_{\rm sp}$ estimates.[^raw]
- `Avg_Fractional_Fit_Comparison_Rsp.pdf` — Average fractional difference in $R_{\rm sp}$ across fitting methods, showing the $\sim 5\%$ higher $R_{\rm sp}$ from derivative-optimised fits.[^raw]
- `Compare_Fit_Chi2_ranged_mass.pdf` — Reduced $\chi^2$ comparison across fitting methods as a function of halo mass.[^raw]
- `Compare_Fit_Chi2_ranged_accretion.pdf` — Reduced $\chi^2$ comparison across fitting methods as a function of accretion rate.[^raw]
- `Density_Examples_stacked.pdf` — Stacked radial density profiles for dark matter, gas, and galaxies.[^raw]
- `Rsp_Mass_Evolution.pdf` — $R_{\rm sp}/R_{\rm200m}$ as a function of halo mass $M_{\rm200m}$ for dark matter, gas, and galaxy profiles.[^raw]
- `Rsp_Redshift_Components.pdf` — Redshift evolution ($0 \le z \le 1$) of $R_{\rm sp}$ across dark matter, gas, and galaxy components.[^raw]
- `Caustic_Comparison_2500.pdf` — Illustration of the secondary inner caustic appearing at low accretion rates ($\Gamma < 1$).[^raw]
- `Rsp_Gamma_Components.pdf` — $R_{\rm sp}/R_{\rm200m}$ versus accretion rate $\Gamma$ for dark matter, gas, and galaxy profiles.[^raw]
- `Rsp_Gamma_Fit_Hydro.pdf` — Modified More et al. (2015) fit to $R_{\rm sp}/R_{\rm200m}(\Gamma, z)$ for TNG300-1 dark matter profiles.[^raw]
- `Rsp_Mass_Evolution_DMcomp.pdf` — Comparison of $R_{\rm sp}/R_{\rm200m}$ versus mass between TNG300-1 (dark matter and total mass) and TNG300-1-DM.[^raw]
- `Rsp_Redshift_Sims.pdf` — Redshift evolution comparison of $R_{\rm sp}$ between TNG300-1 and TNG300-1-DM.[^raw]
- `Rsp_Gamma_Sims.pdf` — Accretion-rate dependence of $R_{\rm sp}/R_{\rm200m}$ comparing TNG300-1-DM with TNG300-1 dark matter and total mass, alongside More et al. (2015) and Diemer (2020) models.[^raw]
- `RedEvo_fractional_convergence.pdf` — Resolution convergence test of redshift evolution across TNG300-1, TNG300-2, and TNG300-3.[^raw]
- `Rsp_Gamma_fractional_convergence.pdf` — Resolution convergence test of $R_{\rm sp}(\Gamma)$ across TNG300-1, TNG300-2, and TNG300-3.[^raw]

[^raw]: O'Neil, Stephanie (2021). "The splashback boundary of haloes in hydrodynamic simulations." 2021MNRAS.504.4649O.
