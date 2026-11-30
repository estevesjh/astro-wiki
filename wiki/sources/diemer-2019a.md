---
type: Source
title: "An Accurate Physical Model for Halo Concentrations"
description: "Derives a semianalytical model for the halo concentration-mass relation combining analytical pseudo-evolution at low masses with peak height, effective power-spectrum slope, and the effective linear growth exponent."
tags: ["cosmology", "halo-structure", "n-body-simulations"]
aliases: ["2019ApJ...871..168D", "1809.07326"]
bibcode: "2019ApJ...871..168D"
arxiv: "1809.07326"
doi: "10.48550/arXiv.1809.07326"
year: 2019
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...871..168D"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...871..168D"
    title: "An Accurate Physical Model for Halo Concentrations"
    author: "human:diemer"
    last_modified: "2019-01-01T00:00:00Z"
---

# Diemer (2019): An Accurate Physical Model for Halo Concentrations

## Summary
Diemer & Joyce (2019) construct a six-parameter semianalytical model for the mean and median halo concentration–mass ($c$–$M$) relation across both $\Lambda$CDM and scale-free Einstein–de Sitter (EdS) cosmologies.[^raw] Building on the Diemer & Kravtsov (2015) framework, which expressed concentration as a function of peak height $\nu$ and effective power-spectrum slope $n_{\rm eff}$, this work introduces an analytical derivation for the low-mass regime ($\nu \lesssim 1.4$) under the assumption of pure pseudo-evolution—where halo density profiles remain static in physical coordinates while the spherical overdensity boundary evolves.[^raw]

To reconcile discrepancies between scale-free and $\Lambda$CDM simulations at fixed $\nu$ and $n_{\rm eff}$, the authors redefine $n_{\rm eff}$ using the logarithmic slope of $\sigma(R)$ rather than $P(k)$ and introduce a third physical variable: the effective exponent of linear growth, $\alpha_{\rm eff}$, which parameterizes deviations from an EdS expansion history.[^raw] Calibrated against 14 dissipationless $N$-body simulations spanning *WMAP7* (*Bolshoi*), *Planck*, and self-similar power-law cosmologies, the model reproduces simulated $c_{200\rm c}$ concentrations to 5% or better with very few exceptions and is publicly implemented in the Python toolkit `Colossus`, alongside updated parameters for the Diemer & Kravtsov (2015) model.[^raw]

## Key Claims & Measurements
- Pure pseudo-evolution quantitatively explains the evolution of the $c(\nu)$ relation at low peak heights ($\nu \lesssim 1.4$) in both $\Lambda$CDM and scale-free EdS cosmologies.[^raw]
- The six-parameter semianalytical model fits simulated $c_{200\rm c}$ data to 5% accuracy or better across virtually all tested $\Lambda$CDM (*WMAP7* and *Planck*) and scale-free ($n = -1.0, -1.5, -2.0, -2.5$) cosmologies, masses, and redshifts, using one fewer free parameter than Diemer & Kravtsov (2015).[^raw]
- Redefining $n_{\rm eff}$ via the slope of $\sigma(M)$ rather than $P(k)$ improves the scale-free fit accuracy by about 5% while leaving the $\Lambda$CDM fit nearly unchanged.[^raw]
- The new model agrees with the updated Diemer & Kravtsov (2015) model to about 5% for $\Lambda$CDM cosmologies at $z < 6$, but diverges significantly for scale-free cosmologies and at very high redshift.[^raw]
- When compared against the *MultiDark* simulation suite, the model agrees to about 15% accuracy, with the difference attributed to numerical time-stepping schemes in the underlying $N$-body simulations.[^raw]
- Converting predicted $c_{200\rm c}$ to $c_{\rm vir}$ and $c_{200\rm m}$ via a fixed NFW profile maintains 5% accuracy up to $\nu \lesssim 2.5$, while overestimating low-redshift concentrations at higher $\nu$ by up to 15% (and up to 15% at $\nu = 4$ for $c_{500\rm c}$).[^raw]
- A small numerical error in Diemer & Kravtsov (2015) underestimated *WMAP7* concentrations at $z > 0$ by up to 5%; recalibrated Diemer & Kravtsov (2015) parameters are provided in Table 2 ($\kappa = 1.00$, $\phi_0 = 6.58$, $\phi_1 = 1.27$, $\eta_0 = 7.28$, $\eta_1 = 1.56$, $-\alpha = -1.08$, $\beta = 1.77$ for the median).[^raw]
- Halo selection requires at least $1000$ particles inside $R_{200\rm c}$, $200$ particles inside $r_{\rm s}$, and $r_{\rm s} \ge 6\epsilon$, with no cuts on dynamical relaxation; bin uncertainties combine statistical errors with a 2% systematic floor, $\sigma_{\rm bin} = \sqrt{\sigma_{\rm stat}^2 + (0.02 c_{\rm bin})^2}$.[^raw]

## Key Equations & Formalism
- Spherical overdensity (SO) halo radius definition:
  $$R_{\Delta} = \left(\frac{3 M_{\Delta}}{4\pi \Delta \rho_{\rm ref}(z)}\right)^{1/3}$$
  where $\rho_{\rm ref}(z)$ is either the critical or mean density of the universe and $\Delta$ is the dimensionless overdensity threshold.[^raw]
- Peak height $\nu_{\Delta}$:
  $$\nu_{\Delta} \equiv \frac{\delta_{\rm c}}{\sigma(M_{\Delta}, z)} = \frac{\delta_{\rm c}}{\sigma(M_{\Delta}, z = 0) \times D(z)}$$
  where $\delta_{\rm c} = 1.686$ is the critical overdensity for top-hat collapse in an EdS universe, $D(z)$ is the linear growth factor normalized to $D(0)=1$, and $\sigma(M_{\Delta})$ is the rms linear density fluctuation on the Lagrangian scale $M_{\rm L} = M_{\Delta} = (4\pi/3)\rho_{\rm m}(z=0) R_{\rm L}^3$.[^raw]
- Generalized scale-free pseudo-evolution concentration–mass relation for cosmologies with constant growth exponent $\alpha$ ($D(z) = (1+z)^{-\alpha}$):
  $$\frac{c}{\left[g(c)\right]^{\frac{1}{3-\gamma}}} = \frac{A(n,\alpha)}{\nu^{1/\alpha}}$$
  where $\gamma = 3(3+n)/(3+n+2\alpha)$ is the stable-clustering correlation-function exponent (reducing to $\gamma = 3(3+n)/(5+n)$ for $\alpha = 1$).[^raw]
- Full-mass extension ansatz for generalized scale-free cosmologies:
  $$\frac{c}{\left[g(c)\right]^{\frac{1}{3-\gamma}}} = \frac{A(n,\alpha)}{\nu^{1/\alpha}} \left[ 1 + \frac{\nu^{2}}{B(n,\alpha)} \right]$$
  which motivates the six-parameter semianalytical model over the full mass range.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $c$ | Halo concentration ($R / r_{\rm s}$) | dimensionless |
| $r_{\rm s}$ | Halo scale radius where $\mathrm{d}\ln\rho/\mathrm{d}\ln r = -2$ | $h^{-1}\,\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $R_{\Delta}, M_{\Delta}$ | Spherical overdensity radius and enclosed mass | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $\nu_{\Delta}$ | Peak height $\delta_{\rm c} / \sigma(M_{\Delta}, z)$ | dimensionless |
| $\delta_{\rm c}$ | Critical overdensity for spherical top-hat collapse | $1.686$ (dimensionless) |
| $D(z)$ | Linear growth factor | dimensionless, $D(0) = 1$ |
| $\sigma(M, z)$ | Linear rms density variance in Lagrangian spheres | dimensionless |
| $n_{\rm eff}$ | Effective slope of the linear power spectrum / $\sigma(R)$ | dimensionless |
| $\alpha_{\rm eff}$ | Effective exponent of linear growth | dimensionless |
| $\rho_{\rm ref}(z)$ | Reference background density (critical or mean) | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\epsilon$ | Force softening length | $h^{-1}\,\mathrm{kpc}$ (physical) |
| $\sigma_{\rm bin}$ | Total uncertainty on binned concentration | dimensionless |

## Data, Mocks & Tools Used
- [WMAP](../entities/wmap.md) — Seven *WMAP7*-cosmology (*Bolshoi*) $N$-body boxes (`L2000` down to `L0031`, $1024^3$ particles each, $\Omega_{\rm m}=0.27$, $\sigma_8=0.82$, $h=0.7$).[^raw]
- [Planck](../entities/planck.md) — Three *Planck*-cosmology $N$-body boxes (`L0500-Planck`, `L0250-Planck`, `L0125-Planck`, $1024^3$ particles each, $\Omega_{\rm m}=0.32$, $\sigma_8=0.834$, $h=0.67$).[^raw]
- **Self-Similar Scale-Free Simulations** (`entities/self-similar-sims`, candidate) — Four $100\,h^{-1}\,\mathrm{Mpc}$, $1024^3$-particle EdS boxes with power-law slopes $n = -1.0, -1.5, -2.0, -2.5$.[^raw]
- [CAMB](../entities/camb.md) — Used to generate linear power spectra for simulation initial conditions.[^raw]
- [2LPTic](../entities/2lptic.md) — Used to generate second-order Lagrangian perturbation theory initial conditions.[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body code used to evolve all 14 simulations.[^raw]
- [Rockstar](../entities/rockstar.md) — 6D phase-space halo finder used to identify halos and fit NFW concentrations.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Used to construct merger trees alongside Rockstar.[^raw]
- [Colossus](../entities/colossus.md) — Public Python toolkit implementing the new concentration–mass model and the updated Diemer & Kravtsov (2015) parameters.[^raw]

## Entities Mentioned
- [Colossus](../entities/colossus.md) — Public Python cosmology toolkit hosting the model implementation.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used for initial-condition power spectra.[^raw]
- [Rockstar](../entities/rockstar.md) — Halo finder providing NFW profile fits.[^raw]
- [WMAP](../entities/wmap.md) — Reference cosmology for the seven *Bolshoi*-like boxes.[^raw]
- [Planck](../entities/planck.md) — Reference cosmology for the three *Planck* boxes.[^raw]
- [MultiDark](../entities/multidark.md) — External $N$-body simulation suite compared against the model (15% agreement).[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Two-parameter halo density profile used by Rockstar to define $c = R/r_{\rm s}$.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Primary physical relation modeled across mass, redshift, and cosmology.[^raw]
- **Pseudo-Evolution** (`concepts/pseudo-evolution`, candidate) — Apparent halo growth driven by evolving spherical overdensity reference density around a static physical profile, governing $c(\nu)$ at $\nu \lesssim 1.4$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Referenced as mediating the merger-rate and dynamical-friction dependence on $n_{\rm eff}$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary observational context motivating accurate halo density structure models.[^raw]

## Limitations & Caveats
- The physical origin of the high-mass upturn in $c(\nu)$ (driven by unrelaxed halos) and the exact physical mechanism by which $\alpha_{\rm eff}$ affects concentration remain poorly understood.[^raw]
- Fitting the six-parameter model directly to mass definitions other than $c_{200\rm c}$ degrades accuracy (to 10% in $\Lambda$CDM and 20% in scale-free cosmologies for $c_{200\rm m}$); conversion from $c_{200\rm c}$ via a fixed NFW profile is required and overestimates $c$ by up to 15% at high $\nu$ ($\nu > 2.5$ for $c_{\rm vir}/c_{200\rm m}$, $\nu > 2$ for $c_{500\rm c}$).[^raw]
- A 15% systematic offset exists relative to the *MultiDark* suite, likely caused by differences in $N$-body time-stepping schemes, and relative numerical convergence between suites remains undetermined.[^raw]
- No relaxation cuts are applied to the halo sample; aggressively removing unrelaxed halos removes the high-$\nu$ upturn but biases the sample toward older, higher-concentration systems.[^raw]
- Concentration measurements depend on the profile-fitting method (e.g., NFW vs. Einasto vs. circular-velocity ratios), which can differ systematically by up to $\sim 10\%$.[^raw]

## Key Figures
- `cM_M200c_c200c_bolshoi_fit.pdf` — Fit of the $c_{200\rm c}(M_{200\rm c})$ relation to the *WMAP7* (*Bolshoi*) simulations.[^raw]
- `cM_M200c_c200c_planck_fit.pdf` — Fit of the $c_{200\rm c}(M_{200\rm c})$ relation to the *Planck* simulations.[^raw]
- `cM_M200c_c200c_selfsim_fit.pdf` — Fit of the $c_{200\rm c}(M_{200\rm c})$ relation to the scale-free self-similar simulations.[^raw]
- `cM_nu200c_c200c_bolshoi_fit.pdf` — Fit of $c_{200\rm c}(\nu_{200\rm c})$ to the *WMAP7* (*Bolshoi*) simulations.[^raw]
- `cM_nu200c_c200c_planck_fit.pdf` — Fit of $c_{200\rm c}(\nu_{200\rm c})$ to the *Planck* simulations.[^raw]
- `cM_nu200c_c200c_selfsim_fit.pdf` — Fit of $c_{200\rm c}(\nu_{200\rm c})$ to the scale-free simulations.[^raw]
- `cM_M200c_c200c_mdbl.pdf` — Comparison of the model against the *MultiDark* BigMDPL/MDPL-family simulation (`mdbl`).[^raw]
- `cM_M200c_c200c_mdpl.pdf` — Comparison of the model against the *MultiDark* Planck (`mdpl`) simulation.[^raw]
- `fit_step_1.pdf`, `fit_step_2.pdf`, `fit_step_3.pdf` — Diagnostic plots illustrating the stepwise calibration of the model.[^raw]
- `model_comp_child18.pdf` — Comparison of the model predictions against Child et al. (2018).[^raw]
- `dk15_update_scalefree_200c.pdf`, `dk15_update_bolshoi_200c.pdf`, `dk15_update_planck_200c.pdf` — Relative residuals of the recalibrated Diemer & Kravtsov (2015) model against the scale-free, *WMAP7*, and *Planck* simulation data.[^raw]

[^raw]: Diemer, Benedikt (2019). "An Accurate Physical Model for Halo Concentrations." 2019ApJ...871..168D.
