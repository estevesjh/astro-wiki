---
type: Source
title: "A dynamics-based density profile for dark haloes - II. Fitting function"
description: "Introduces a five-parameter truncated Einasto fitting function for the orbiting component and a smooth-transition power-law model for the infalling component of dark matter halo density profiles."
tags: ["halo-structure", "density-profiles", "simulations"]
aliases: ["2023MNRAS.519.3292D", "2205.03420"]
bibcode: "2023MNRAS.519.3292D"
arxiv: "2205.03420"
doi: "10.1093/mnras/stac3778"
year: 2023
first_author: "Diemer, Benedikt"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.519.3292D"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.519.3292D"
    title: "A dynamics-based density profile for dark haloes - II. Fitting function"
    author: "human:diemer"
    last_modified: "2023-01-01T00:00:00Z"
---

# Diemer (2023): A dynamics-based density profile for dark haloes - II. Fitting function

## Summary

Conventional dark matter halo density profiles such as the [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) and the Einasto profile break down beyond the virial radius, where newly accreting (infalling) matter overtakes the orbiting (one-halo) component.[^raw] While the earlier six-parameter Diemer & Kravtsov (2014; DK14) function improved fits in this transition region, its power-law steepening term suffers from parameter degeneracies and lacks a direct physical interpretation because the asymptotic behaviour of the orbiting component was unknown.[^raw] Drawing on profiles dynamically split into orbiting and infalling particles with [SPARTA](../entities/sparta.md), this paper introduces a physically motivated fitting function for each component.[^raw]

The orbiting component is modelled as a truncated Einasto profile whose logarithmic slope steepens exponentially with radius, governed by five parameters: the normalization $\rho_{\rm s}$, scale radius $r_{\rm s}$, truncation radius $r_{\rm t}$, and steepening exponents $\alpha$ and $\beta$.[^raw] The infalling component is modelled as a power law in overdensity that transitions smoothly (with fixed smoothness parameter $\zeta = 0.5$) to a constant maximum overdensity $\delta_{\rm max}$ at small radii.[^raw] Together, these formulae fit mean and median total halo profiles to roughly $\pm 5\%$ across an extensive parameter space in halo mass, redshift, cosmology, and accretion rate, and are implemented with numerical mass, surface density, and $\Delta\Sigma$ integrals in [Colossus](../entities/colossus.md).[^raw]

## Key Claims & Measurements

- **Total profile fit accuracy:** The combined orbiting plus infalling model fits mean and median total density profiles in simulations to roughly $\pm 5\%$ across a wide range of radius, halo mass, redshift, and cosmology.[^raw]
- **Accretion-rate-selected stacks:** When haloes are additionally selected by mass accretion rate $\Gamma$, the fit quality can degrade to $\pm 20\%$ near the transition between the orbiting and infalling terms.[^raw]
- **Three-parameter individual-halo model:** Fixing $\alpha = 0.18$ and $\beta = 3$ reduces the orbiting model to a three-parameter function that fits individual halo profiles better than the Einasto profile on average.[^raw]
- **Separate component fits:** The model accurately fits the dynamically separated orbiting and infalling terms individually, including down to densities well below the cosmic mean density $\rho_{\rm m}$.[^raw]
- **Projected observables:** Variations in the truncation radius $r_{\rm t}$ (e.g., $0.7 < r_{\rm t}/R_{\rm 200m} < 1.2$ for a $M_{\rm 200m} = 5 \times 10^{14}\,h^{-1}{\rm M}_\odot$, $c_{\rm 200m} = 5$ cluster at $z = 0$) produce visible differences in projected surface density $\Sigma(R)$ and excess surface mass density $\Delta\Sigma(R)$ across a wide radial range, distinguishing the truncated exponential profile from NFW and Einasto profiles.[^raw]
- **Phase-space interpretation:** Assuming dynamical equilibrium and isotropic velocities, the sharp real-space truncation of the orbiting profile corresponds to a steep drop in the phase-space distribution function $f(\varepsilon)$ near the binding energy of particles whose apocentres lie at the truncation radius, analogous to a softer version of the King (1966) binding-energy cut-off without producing a large constant-density core.[^raw]
- **Model B variant:** An augmented Model B enforces the exact condition $\gamma(r_{\rm s}) = -2$ at the scale radius, yielding nearly identical fits and best-fit parameters while alleviating rare degeneracies between $r_{\rm s}$ and $\alpha$.[^raw]

## Key Equations & Formalism

- **Generalized exponential orbiting profile and logarithmic slope:**
  $$\rho_{\rm orb}(r) = \rho_{\rm s} e^{S(r)}, \qquad \gamma(r) \equiv \frac{{\rm d}\ln \rho}{{\rm d}\ln r} = r \frac{{\rm d}S}{{\rm d}r} = -2\left(\frac{r}{r_{\rm s}}\right)^\alpha - \left(\frac{r}{r_{\rm t}}\right)^\beta$$
  where $\rho_{\rm s}$ is the density at the scale radius $r_{\rm s}$, $r_{\rm t}$ is the truncation radius, and $\alpha$ and $\beta$ control the steepening rates of the inner Einasto and outer truncation terms.[^raw]

- **Fiducial truncated exponential exponent (with $\rho_{\rm orb}(r_{\rm s}) = \rho_{\rm s}$):**
  $$S(r) = -\frac{2}{\alpha} \left[ \left(\frac{r}{r_{\rm s}}\right)^\alpha - 1 \right] -\frac{1}{\beta} \left[ \left(\frac{r}{r_{\rm t}}\right)^\beta - \left(\frac{r_{\rm s}}{r_{\rm t}}\right)^\beta \right]$$
  obtained by integrating $\gamma(r)/r$ with integration constant $C = 2/\alpha + (r_{\rm s}/r_{\rm t})^\beta / \beta$.[^raw]

- **Infalling profile with smooth central transition ($\zeta = 0.5$):**
  $$\rho_{\rm inf}(r) = \rho_{\rm m}(z) \left( \frac{\delta_1}{\sqrt{(\delta_1 / \delta_{\rm max})^{2} + (r / R)^{2s}}} + 1 \right)$$
  where $\rho_{\rm m}(z)$ is the mean matter density, $\delta_1$ is the overdensity normalization at pivot radius $R = R_{\rm 200m}$, $-s$ is the power-law slope, and $\delta_{\rm max}$ is the asymptotic central overdensity.[^raw]

- **DK14 benchmark profile:**
  $$\rho_{\rm DK14}(r) = \rho_{\rm Einasto}(r) \left[1 + \left( \frac{r}{r_{\rm t}} \right)^\beta \right]^{-\frac{\gamma}{\beta}}$$
  where $\beta$ sets the truncation sharpness and $-\gamma$ sets the asymptotic power-law slope of the steepening term.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho_{\rm orb}(r)$ | Orbiting (one-halo) dark matter density profile | $h^2\,{\rm M}_\odot\,{\rm kpc}^{-3}$ or normalized |
| $\rho_{\rm s}$ | Density normalization at scale radius $r_{\rm s}$ | $\rho_{\rm orb}(r_{\rm s}) = \rho_{\rm s}$ |
| $r_{\rm s}$ | Halo scale radius | $R_{\rm 200m}$ or physical/comoving length |
| $r_{\rm t}$ | Truncation radius of the orbiting component | $R_{\rm 200m}$ or physical/comoving length |
| $\alpha$ | Inner Einasto steepening parameter | dimensionless |
| $\beta$ | Outer truncation steepening parameter | dimensionless |
| $\gamma(r)$ | Logarithmic density slope ${\rm d}\ln\rho / {\rm d}\ln r$ | dimensionless |
| $R_{\rm 200m}$ | Radius enclosing $200$ times mean matter density $\rho_{\rm m}$ | pivot radius $R$ |
| $M_{\rm 200m}$ | Total mass enclosed within $R_{\rm 200m}$ | $h^{-1}\,{\rm M}_\odot$ |
| $\nu$ | Peak height $\delta_{\rm c} / \sigma(M_{\rm 200m})$ ($\delta_{\rm c} = 1.686$) | dimensionless |
| $\Gamma$ | Logarithmic mass accretion rate $\Delta\ln M_{\rm 200m} / \Delta\ln a$ | dimensionless (over one crossing time) |
| $\delta_1$ | Infalling overdensity normalization at pivot radius $R$ | dimensionless |
| $s$ | Power-law slope parameter of the infalling overdensity | dimensionless |
| $\delta_{\rm max}$ | Maximum central overdensity of the infalling term | dimensionless |
| $\zeta$ | Transition smoothness parameter of the infalling profile | dimensionless (fiducial $\zeta = 0.5$) |
| $f(\varepsilon)$ | Isotropic phase-space distribution function of binding energy $\varepsilon$ | phase-space density |

## Data, Mocks & Tools Used

- [SPARTA](../entities/sparta.md) — Used to extract dynamically split orbiting and infalling particle density profiles from simulations.[^raw]
- [Colossus](../entities/colossus.md) — Implements the new orbiting and infalling fitting functions along with numerical routines for $M(r)$, $\Sigma(R)$, and $\Delta\Sigma(R)$.[^raw]
- [Erebos](../entities/erebos.md) — Suite of $N$-body simulations used to test the fitting functions across mass, redshift, cosmology, and accretion rate.[^raw]

## Entities Mentioned

- [Colossus](../entities/colossus.md) — Public Python cosmology toolkit hosting the new profile implementation.[^raw]
- [SPARTA](../entities/sparta.md) — Particle-tracking code providing dynamically split orbiting and infalling profiles.[^raw]
- [Erebos](../entities/erebos.md) — $N$-body simulation suite providing the halo density profile dataset.[^raw]

## Concepts Covered

- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Classical double power-law profile compared against the new model in 3D, projection, and phase space.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Physical edge of the orbiting halo component traced by the truncation radius $r_{\rm t}$ and driven by the mass accretion rate.[^raw]
- [Halo Model](../concepts/halo-model.md) — Theoretical framework relying on analytic halo density profiles to model large-scale structure.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Projected lensing observable $\Delta\Sigma(R)$ sensitive to $r_{\rm t}$ across a wide radial range.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Halo concentration $c_{\rm 200m} = R_{\rm 200m}/r_{\rm s}$ and systematic shifts between NFW, Einasto, and truncated exponential scale radii.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Baryonic effects on halo profiles at roughly the $5\text{--}10\%$ level even at large radii, motivating the target fit accuracy.[^raw]

## Limitations & Caveats

- **Non-analytic integrals:** Enclosed mass $M(r)$, projected surface density $\Sigma(R)$, and lensing $\Delta\Sigma(R)$ cannot be computed analytically for the truncated exponential profile and require numerical integration (provided in [Colossus](../entities/colossus.md)).[^raw]
- **Shift in scale radius meaning:** In the fiducial model, the truncation term alters the logarithmic slope at $r_{\rm s}$ to $\gamma(r_{\rm s}) = -2 - (r_{\rm s}/r_{\rm t})^\beta$ instead of $-2$ (addressed by Model B at the cost of an extra term).[^raw]
- **Accretion-rate-selected transition residuals:** When haloes are binned by both mass and accretion rate $\Gamma$, fit residuals can reach $\pm 20\%$ near the orbiting-to-infalling transition.[^raw]
- **Non-monotonic $f(\varepsilon)$ for extreme $\beta$:** Under isotropic equilibrium assumptions, very sharp density truncations (e.g., $\beta = 10$) can produce a non-monotonic distribution function near the energy cut-off.[^raw]
- **Infalling parameter degeneracies:** Allowing the transition smoothness $\zeta$ to vary freely leads to poorly constrained parameters in some simulated profiles, requiring $\zeta = 0.5$ to be fixed.[^raw]

## Key Figures

- `parameters_sr_moda.pdf` — Effect of varying each free parameter ($r_{\rm s}$, $\alpha$, $r_{\rm t}$, $\beta$) on the orbiting density profile (top) and its logarithmic slope (bottom) relative to a fiducial profile ($r_{\rm s} = 0.2\,R$, $\alpha = 0.15$, $r_{\rm t} = R$, $\beta = 4$).[^raw]
- `parameters_sr_modb_comp_moda.pdf` — Comparison of parameter variations between Model B and the fiducial Model A.[^raw]
- `fits_summary_mn_profs_fits.pdf` — Summary of fit quality for mean halo density profiles.[^raw]
- `fits_summary_md_profs_fits.pdf` — Summary of fit quality for median halo density profiles.[^raw]
- `fits_paper_modelcomp1.pdf` — Model comparison figure for density profile fits.[^raw]
- `fits_paper_modelcomp2.pdf` — Second model comparison figure for density profile fits.[^raw]
- `fitq_comp.pdf` — Comparison of fit quality across models.[^raw]
- `fitind_ss10_014010.pdf` — Individual halo profile fit example (`ss10_014010`).[^raw]
- `fitind_ss25_007634.pdf` — Individual halo profile fit example (`ss25_007634`).[^raw]
- `fitind_wmap7_z0.0_001637.pdf` — Individual halo profile fit example (`wmap7_z0.0_001637`).[^raw]
- `fitind_wmap7_z0.0_003400.pdf` — Individual halo profile fit example (`wmap7_z0.0_003400`).[^raw]
- `fitind_wmap7_z0.0_027418.pdf` — Individual halo profile fit example (`wmap7_z0.0_027418`).[^raw]
- `fitind_wmap7_z0.0_035354.pdf` — Individual halo profile fit example (`wmap7_z0.0_035354`).[^raw]
- `fitind_wmap7_z0.0_039032.pdf` — Individual halo profile fit example (`wmap7_z0.0_039032`).[^raw]
- `fitind_wmap7_z4.0_000326.pdf` — Individual halo profile fit example at $z = 4.0$ (`wmap7_z4.0_000326`).[^raw]

[^raw]: Diemer, Benedikt (2023). "A dynamics-based density profile for dark haloes - II. Fitting function." 2023MNRAS.519.3292D.
