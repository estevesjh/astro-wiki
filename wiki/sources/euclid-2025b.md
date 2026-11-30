---
type: Source
title: "Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations"
description: "Quantifies how line-of-sight projections and NFW profile deviations affect the scatter, skewness, and multi-wavelength observable covariance of Euclid-like galaxy clusters in Magneticum hydrodynamic simulations."
tags: ["cluster-cosmology", "projection-effects", "hydrodynamic-simulations", "author-selection"]
author_selection: true
aliases: ["2025A&A...695A.282E", "2412.00191"]
bibcode: "2025A&A...695A.282E"
arxiv: "2412.00191"
doi: "10.1051/0004-6361/202451347"
year: 2025
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...695A.282E"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...695A.282E"
    title: "Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations"
    author: "human:euclid"
    last_modified: "2025-01-01T00:00:00Z"
---

# Euclid Collaboration (2025): Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations

## Summary
This paper investigates the impact of line-of-sight (LoS) projections on the scatter, skewness, and covariance matrix of multi-wavelength galaxy cluster observables using the [Magneticum](../entities/magneticum.md) hydrodynamic simulation (`Box2b/hr`) for halos with $M_{\rm 200c} > 10^{14}\,{\rm M}_\odot$ at two redshift slices ($z = 0.24$ and $z = 0.9$).[^raw] The authors compute Euclid-like optical and weak-lensing properties (richness, stellar mass, lensing mass, and lensing concentration) alongside multi-wavelength observables (X-ray luminosity, integrated Compton-$y$ parameter, gas mass, and temperature), comparing measurements within 3D spheres and 2D projected cylinders of radius $r_{\rm 200c}$ (and $r_{\rm 500c}$ for X-ray/gas quantities).[^raw] Even on cylinder depths of tens of ${\rm Mpc}$—smaller than typical Euclid photometric redshift uncertainties—LoS interlopers remain significant and substantially alter both individual observable scatter and inter-property correlations.[^raw]

Across both redshift slices, weak-lensing mass and concentration, integrated Compton-$y$ parameter, and gas mass are most strongly affected by LoS projections, whereas gas temperature and X-ray luminosity are least affected.[^raw] Crucially, LoS contamination can induce strong positive correlations between projected observables that mask intrinsic physical anti-correlations—for example, flipping the correlation between gas mass and stellar mass from negative in 3D ($\rho = -0.24$) to strongly positive in 2D projection ($\rho = 0.57$).[^raw] Meanwhile, projected weak-lensing concentration is primarily degraded by deviations of the reduced shear profile outskirts from an ideal NFW profile, which increases both log-residual scatter and skewness.[^raw]

## Key Claims & Measurements
- **Sample and cylinder geometry:** Halos are selected from [Magneticum](../entities/magneticum.md) `Box2b/hr` with $M_{\rm 200c} > 10^{14}\,{\rm M}_\odot$ at $z = 0.24$ and $z = 0.9$; at $z = 0.9$, projected quantities use a cylinder depth of $35\,{\rm Mpc}$ to preserve the relative ratio to photo-$z$ uncertainty scaling as $1+z$, while the $\Delta\Sigma_{\rm gt}$ integration cylinder is kept constant in comoving units and the lensing fit radial range is rescaled by $H^{-2/3}(z)$ to $[234, 2300]\,{\rm kpc}$.[^raw]
- **Most vs. least projection-sensitive observables:** Lensing mass, lensing concentration, integrated Compton-$y$ parameter, and gas mass are the observables most affected by projection effects, while temperature and X-ray luminosity are the least affected.[^raw]
- **Spurious gas–stellar mass correlation:** LoS projection effects enhance the correlation between gas mass and stellar mass from an intrinsic 3D value of $\rho = -0.24$ to $\rho = 0.57$ in 2D projection.[^raw]
- **Lensing mass correlations in 2D ($z = 0.24$):** At fixed halo mass, 2D lensing mass correlates strongly with total projected stellar mass ($\rho = 0.69$) and projected gas mass ($\rho = 0.59$) due to shared LoS contamination, and shows a mild positive correlation with projected X-ray luminosity ($\rho = 0.20$).[^raw]
- **3D richness–gas correlation ($z = 0.24$):** In 3D (non-projected), richness and gas mass exhibit a positive correlation of $\rho = 0.23$.[^raw]
- **Concentration–gas anti-correlation and overdensity mixing:** Concentration residuals anti-correlate with gas mass residuals ($\rho = -0.26$ in 2D within $r_{\rm 200c}$; $\rho = -0.34$ in 3D).[^raw] When gas mass, X-ray luminosity, and temperature are evaluated within $r_{\rm 500c}$ against $\Delta_{\rm c} = 200$ concentration, the 2D gas–concentration anti-correlation weakens to $\rho = -0.14$, potentially due to mixing overdensities introducing sparsity correlations.[^raw]
- **Lensing concentration NFW-deviation impact:** Deviations of the reduced shear profile outskirts from an ideal NFW profile drive the increase in lensing concentration ($c_{\rm NFW}$ to $c^{\rm 2D}_{\rm NFW}$) log-residual skewness from $0.6$ to $2.5$ and log-residual scatter from $0.33$ up to $0.46$.[^raw]
- **Intrinsic 3D NFW mass scatter:** The 3D NFW mass ($M_{\rm NFW}$) exhibits an extremely small intrinsic log-scatter of $\sigma_{\ln}(M_{\rm NFW}) \approx 0.01$ at both $z = 0.24$ and $z = 0.9$.[^raw]

## Key Equations & Formalism
- **Cluster halo mass selection:**
  $$M_{\rm 200c} > 10^{14}\,{\rm M}_\odot$$
  defining the Euclid-like cluster mass threshold in Magneticum `Box2b/hr`.[^raw]
- **Intrinsic 3D NFW mass scatter:**
  $$\sigma_{\ln}(M_{\rm NFW}) \approx 0.01$$
  measured for 3D NFW mass fits at both $z = 0.24$ and $z = 0.9$, rendering its residual correlation coefficients negligible in the covariance analysis.[^raw]
- **Redshift scaling of the weak-lensing radial fit range:**
  $$R_{\rm fit}(z) \propto H^{-2/3}(z)$$
  yielding a radial fit interval of $[234, 2300]\,{\rm kpc}$ at $z = 0.9$ (with the 3D NFW minimum radius rescaled to $40\,{\rm kpc}$ and maximum radius set to $r_{\rm 200c}$).[^raw]

*(Note: Middle sections of the manuscript containing additional derivations were truncated in the provided source excerpt.)*

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm 200c}$ | Spherical overdensity halo mass within $\Delta_{\rm c} = 200$ | ${\rm M}_\odot$ |
| $r_{\rm 200c}$ | Radius enclosing mean overdensity $200\rho_{\rm c}(z)$ | ${\rm kpc}$ or ${\rm Mpc}$ |
| $r_{\rm 500c}$ | Radius enclosing mean overdensity $500\rho_{\rm c}(z)$ | ${\rm kpc}$ or ${\rm Mpc}$ |
| $\Delta_{\rm c}$ | Critical overdensity threshold ($200$ or $500$) | dimensionless |
| $M_{\rm NFW}$ | 3D NFW halo mass | ${\rm M}_\odot$ |
| $c_{\rm NFW}$ | 3D NFW halo concentration | dimensionless |
| $c^{\rm 2D}_{\rm NFW}$ | 2D weak-lensing NFW concentration | dimensionless |
| $\Delta\Sigma_{\rm gt}$ | Tangential excess surface mass density (reduced shear proxy) | surface mass density |
| $L_{\rm X,ce500c}^{\rm 2D}$ | Core-excised projected X-ray luminosity within $r_{\rm 500c}$ | luminosity |
| $\rho$ | Correlation coefficient between observable log-residuals at fixed mass | dimensionless |
| $\sigma_{\ln}$ | Scatter of log-residuals at fixed halo mass | dimensionless |
| $H(z)$ | Hubble parameter at redshift $z$ | ${\rm km\,s^{-1}\,Mpc^{-1}}$ |
| $z$ | Cluster redshift ($z = 0.24$ and $z = 0.9$) | dimensionless |

## Data, Mocks & Tools Used
- [Magneticum](../entities/magneticum.md) — `Box2b/hr` hydrodynamic simulation providing the $M_{\rm 200c} > 10^{14}\,{\rm M}_\odot$ cluster sample at $z = 0.24$ and $z = 0.9$.[^raw]
- **Gadget3** (`entities/gadget3`, candidate) — hydrodynamic simulation code (with space-filling curve improvement) used to run Magneticum Pathfinder.[^raw]
- [Colossus](../entities/colossus.md) — Python package used to compute $\Sigma$ and $\Delta\Sigma$ for NFW profiles.[^raw]

## Entities Mentioned
- [Magneticum](../entities/magneticum.md) — primary cosmological hydrodynamic simulation suite (`Box2b/hr`) analyzed in this study.
- [Euclid](../entities/euclid.md) — target survey motivating the mass threshold, photo-$z$ cylinder depths, and optical/weak-lensing observable definitions.
- **Gadget3** (`entities/gadget3`, candidate) — simulation code underlying the Magneticum runs.
- [Colossus](../entities/colossus.md) — cosmology/halo-profile library used for NFW $\Sigma$ and $\Delta\Sigma$ calculations.

## Concepts Covered
- [Projection Effects](../concepts/projection-effects.md) — central focus: quantifying how LoS interlopers within tens of ${\rm Mpc}$ bias scatter, skewness, and off-diagonal covariance elements.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint covariance of optical (richness, stellar mass), weak-lensing ($M_{\rm NFW}$, $c_{\rm NFW}$), X-ray ($L_{\rm X}$, $T$, $M_{\rm gas}$), and SZ (Compton-$y$) observables.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — projected reduced shear / $\Delta\Sigma_{\rm gt}$ profile fitting to extract 2D lensing mass and concentration.
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness observable evaluated in 3D vs. 2D projection and correlated with gas and lensing properties.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — fixed-mass log-residual scatter and off-diagonal correlations across scaling relations.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological interpretation of multi-wavelength cluster observables for Euclid.
- [Halo Model](../concepts/halo-model.md) — NFW density profile modeling and deviations in reduced-shear outskirts.

## Limitations & Caveats
- **Single simulation suite and baryon physics:** Results are derived from a single hydrodynamic simulation suite (`Magneticum` `Box2b/hr`); scatter and correlation coefficients can vary with cosmology, feedback schemes, and simulation implementations.[^raw]
- **No observational shape/profile noise:** Weak-lensing mass and concentration fits do not include observational uncertainty or profile noise from a finite number of background galaxies, though the redshift decrease of background counts motivates radial bin weighting.[^raw]
- **Power-law and fitting approximations:** Mass–observable relations are not exact power laws; the authors note that non-parametric methods (e.g., running medians) or simultaneous multivariate likelihood fitting of scatter and correlation coefficients could improve future estimates.[^raw]

## Key Figures
- `3d_vs_2d.pdf` — comparison of 3D spherical and 2D projected cluster observable measurements.[^raw]
- `M2D_M_pdf.pdf` — distribution of 2D lensing mass relative to halo mass.[^raw]
- `Mc_residuals_radii.pdf` — mass and concentration residuals as a function of radial range.[^raw]
- `Mcs.pdf` — mass–concentration relation and fit comparison.[^raw]
- `Xray_scatter_3D_vs_2D.pdf` — comparison of X-ray observable scatter in 3D versus 2D projection.[^raw]
- `c_Mratio.pdf` — concentration versus mass ratio diagnostic.[^raw]
- `c_ratio_vs_beta_corr.pdf` — concentration ratio versus profile/correlation parameter.[^raw]
- `check_fit_slope1.pdf` — diagnostic check of scaling-relation fit slopes.[^raw]
- `covarma-2D.pdf` — 2D projected multi-wavelength observable residual correlation/covariance matrix (within $r_{\rm 200c}$).[^raw]
- `covarma-2D-500c.pdf` — 2D projected correlation matrix using $r_{\rm 500c}$ apertures for X-ray luminosity, gas mass, and temperature.[^raw]
- `covarma-3D.pdf` — 3D non-projected observable residual correlation/covariance matrix (within $r_{\rm 200c}$).[^raw]
- `covarma-3D-500c.pdf` — 3D non-projected correlation matrix using $r_{\rm 500c}$ apertures.[^raw]
- `covarma_500_vs_200.pdf` — comparison of observable covariance matrices between $\Delta_{\rm c} = 500$ and $\Delta_{\rm c} = 200$.[^raw]
- `fit_colossus.pdf` — NFW $\Sigma$ and $\Delta\Sigma$ profile fits computed with `colossus`.[^raw]
- `gamma_beta_for_ps_mhalo.pdf` — tangential shear / profile slope diagnostics for halo mass estimation.[^raw]

[^raw]: Euclid Collaboration (2025). "Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations." 2025A&A...695A.282E.
