---
type: Source
title: "A Universal Model for Halo Concentrations"
description: "Presents a universal seven-parameter model for dark matter halo concentrations as a function of peak height and local matter power spectrum slope across Lambda-CDM and self-similar cosmologies."
tags: ["cosmology", "halo-structure", "dark-matter"]
aliases: ["2015ApJ...799..108D", "1407.4730"]
bibcode: "2015ApJ...799..108D"
arxiv: "1407.4730"
doi: "10.1088/0004-637X/799/1/108"
year: 2015
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015ApJ...799..108D"
sources:
  - id: "raw"
    resource: "../../raw/2015ApJ...799..108D"
    title: "A Universal Model for Halo Concentrations"
    author: "human:diemer"
    last_modified: "2015-01-01T00:00:00Z"
---

# Diemer (2015): A Universal Model for Halo Concentrations

## Summary
Diemer & Kravtsov (2015) investigate the universality of the dark matter halo concentration--peak height relation across a suite of dissipationless $\Lambda$CDM and self-similar ($\Omega_{\rm m} = 1$, power-law $P(k) \propto k^n$) $N$-body simulations.[^raw] They demonstrate that deviations from universality in the $c(\nu)$ relation are minimized when halo masses and radii are defined relative to the critical density of the universe, $\rho_{\rm c}(z)$, rather than the mean matter density or a varying virial overdensity.[^raw]

The authors show that the residual redshift and cosmology dependence of $c(\nu)$ is governed by the local slope of the linear matter power spectrum, $n$, which affects both the normalization and the shape of the relation.[^raw] In particular, halo concentrations do not exhibit a fixed minimum floor; instead, the minimum concentration decreases at higher redshift because halos at fixed peak height $\nu$ probe steeper power spectrum slopes $n$.[^raw] By parameterizing concentration solely in terms of $\nu$ and $n$ with a seven-parameter function, the model reproduces $\Lambda$CDM simulation results up to $z = 6$, scale-free cosmologies, and Earth-mass micro-halos at $z \approx 30$.[^raw]

## Key Claims & Measurements
- A universal seven-parameter model depending only on peak height $\nu$ and the local power spectrum slope $n$ reproduces $\Lambda$CDM halo concentrations to $\lesssim 5\%$ accuracy up to $z = 6$ and scale-free $\Omega_{\rm m} = 1$ models to $\lesssim 15\%$.[^raw]
- The model extrapolates over $16$ orders of magnitude in halo mass, reproducing the low concentration values of Earth-mass halos at $z \approx 30$ and agreeing with cluster lensing concentration measurements.[^raw]
- There is no universal floor in halo concentration; at fixed $\nu$, halos at higher $z$ experience steeper power spectrum slopes $n$ and consequently lower minimum concentrations.[^raw]
- Deviations from universality in $c(\nu)$ are smallest when halo mass is defined with respect to the critical density ($\rho_{\rm c}$) rather than mean density ($\rho_{\rm m}$) or $\Delta_{\rm vir}(z)$.[^raw]
- Peak curvature $x \equiv -\nabla^2 \delta / \sigma_2$ varies with redshift at fixed $\nu$ at high $\nu$, but its redshift differences vanish around $\nu \approx 1$ where the largest non-universality in $c(\nu)$ occurs, ruling it out as the sole secondary parameter.[^raw]
- Converting $c_{\rm 200c}$ predictions to other mass definitions ($c_{\rm 500c}$, $c_{\rm vir}$, $c_{\rm 200m}$) assuming NFW profiles generally agrees with simulations to $\sim 10\%$, but degrades by up to $\sim 15\text{--}20\%$ at high $\nu$ and low $z$ (e.g., $c_{\rm vir}$ overestimated by $\sim 5\%$ at $\nu \lesssim 2$ and $\sim 15\%$ at highest $\nu$; $c_{\rm 200m}$ errors up to $\sim 20\%$ at high mass and low $z$).[^raw]
- Pseudo-evolution of the outer halo radius in a decreasing reference density explains low-redshift evolution of $c$ in the slow-accretion regime, whereas the $c_{\rm vir} \propto a$ scaling applies only to $c_{\rm vir}$ after the formation redshift and fails for other definitions or high-$z$ extrapolations.[^raw]

## Key Equations & Formalism
- Spherical overdensity mass with respect to mean matter density $\rho_{\rm m}(z)$ or critical density $\rho_{\rm c}(z)$:
  $$M_{\Delta \rm m} = M(<R_{\Delta \rm m}) = \frac{4 \pi}{3} \Delta \rho_{\rm m}(z) R^3_{\Delta {\rm m}}, \qquad M_{\Delta \rm c} = M(<R_{\Delta \rm c}) = \frac{4 \pi}{3} \Delta \rho_{\rm c}(z) R^3_{\Delta {\rm c}}$$
  where $\Delta$ is the overdensity contrast and $R_\Delta$ is the corresponding spherical overdensity radius.[^raw]
- Halo concentration definition:
  $$c_{\Delta} \equiv \frac{R_{\Delta}}{r_{\rm s}}$$
  where $r_{\rm s}$ is the scale radius where the logarithmic density profile slope equals $-2$.[^raw]
- Peak height definition:
  $$\nu \equiv \frac{\delta_{\rm c}}{\sigma(M, z)} = \frac{\delta_{\rm c}}{\sigma(M, z = 0) \times D_+(z)}$$
  where $\delta_{\rm c} = 1.686$ is the spherical top-hat collapse threshold and $D_+(z)$ is the linear growth factor normalized to $D_+(0) = 1$.[^raw]
- RMS linear density fluctuation in a sphere of radius $R$:
  $$\sigma^2(R, z) = \frac{1}{2 \pi^2} \int_0^\infty k^2 P(k, z) |\tilde{W}(kR)|^2 \, dk$$
  where $M = (4\pi/3)\rho_{\rm m}(z=0) R^3$, $\tilde{W}(kR)$ is the Fourier transform of the spherical top-hat window, and $P(k,z) = D_+^2(z) P(k,0)$ is the linear matter power spectrum.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $c_\Delta$ | Halo concentration, $R_\Delta / r_{\rm s}$ | dimensionless |
| $r_{\rm s}$ | Halo scale radius where $d\ln\rho/d\ln r = -2$ | $h^{-1}\mathrm{kpc}$ or $h^{-1}\mathrm{Mpc}$ |
| $R_\Delta$ | Spherical overdensity radius enclosing mean density $\Delta \rho_{\rm ref}$ | $h^{-1}\mathrm{Mpc}$ |
| $M_{\Delta {\rm c}}, M_{\Delta {\rm m}}, M_{\rm vir}$ | Spherical overdensity mass relative to $\rho_{\rm c}$, $\rho_{\rm m}$, or $\Delta_{\rm vir}(z)$ | $h^{-1} M_\odot$ |
| $\rho_{\rm c}(z), \rho_{\rm m}(z)$ | Critical and mean matter densities of the universe | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\nu$ | Peak height, $\delta_{\rm c} / \sigma(M, z)$ | dimensionless |
| $\delta_{\rm c}$ | Critical linear overdensity for spherical collapse | $1.686$ (dimensionless) |
| $\sigma(M, z)$ | RMS linear density fluctuation on mass scale $M$ | dimensionless |
| $D_+(z)$ | Linear growth factor | normalized to $D_+(0) = 1$ |
| $n$ | Local slope of the linear matter power spectrum $P(k)$ | dimensionless |
| $M^*$ | Characteristic non-linear mass where $\nu(M^*) = 1$ | $h^{-1} M_\odot$ |
| $x$ | Peak curvature parameter, $-\nabla^2\delta / \sigma_2$ | dimensionless |

## Data, Mocks & Tools Used
- Suite of 16 $N$-body simulations ($N^3 = 1024^3$ particles, box sizes $L = 31.25$ to $2000\,h^{-1}\mathrm{Mpc}$, particle masses $2.1 \times 10^6$ to $5.6 \times 10^{11}\,h^{-1}M_\odot$) across fiducial [WMAP](../entities/wmap.md) (Bolshoi), [Planck Collaboration / CMB](../entities/planck.md), varied-parameter ($\sigma_8 = 0.9$, $\Omega_{\rm m} = 0.4$), and four self-similar power-law ($n = -1.0, -1.5, -2.0, -2.5$) cosmologies.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used to compute initial linear matter power spectra for the Bolshoi and Planck simulations.[^raw]
- [2LPTic](../entities/2lptic.md) — second-order Lagrangian perturbation theory code used to generate initial conditions at $z_{\rm initial} = 49$ (and $z_{\rm initial} = 99, 119$ for shallow power-law runs).[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body simulation code used to evolve all 16 cosmological and self-similar volumes.[^raw]
- [Rockstar](../entities/rockstar.md) — phase-space halo finder used to extract isolated halos and subhalos across 100 snapshots per simulation.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — merger tree code used to establish subhalo relations and isolated host halo samples.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — cosmological parameter set ($\Omega_{\rm m} = 0.32$, $\sigma_8 = 0.834$, $H_0 = 67$) simulated in `L0500-Planck`, `L0250-Planck`, and `L0125-Planck`
- [WMAP](../entities/wmap.md) — WMAP7/Bolshoi fiducial cosmology ($\Omega_{\rm m} = 0.27$, $\sigma_8 = 0.82$, $H_0 = 70$) used for `L0031`--`L2000`
- [CAMB](../entities/camb.md) — linear matter power spectrum generator
- [Rockstar](../entities/rockstar.md) — phase-space halo and subhalo finder

## Concepts Covered
- [Navarro-Frenk-White (NFW) density profile](../concepts/nfw-profile.md) — primary density profile parameterization defining $c_\Delta = R_\Delta / r_{\rm s}$ and used to convert $c_{\rm 200c}$ to other overdensity definitions
- [Halo model](../concepts/halo-model.md) — halo structural characterization, scale radii, and subhalo contributions to host density profiles
- [Baryonic feedback](../concepts/baryonic-feedback.md) — noted as an external physical uncertainty that modifies realistic halo concentrations relative to dissipationless $N$-body baselines
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — high-mass cluster concentration predictions compared against cluster weak-lensing measurements

## Limitations & Caveats
- All simulations are dissipationless dark-matter-only $N$-body runs; baryonic physics effects on halo concentrations are not modeled and remain uncertain.[^raw]
- Scale radii require stringent resolution cuts ($\ge 1000$ particles inside $R_{\rm 200c}$, $\ge 200$ particles within $r_{\rm s}$, and $r_{\rm s} > 6\epsilon$), evaluated using the average $r_{\rm s}(M, z)$ rather than per-halo to avoid biasing concentrations low.[^raw]
- Weak dependence of the spherical collapse threshold $\delta_{\rm c}$ on cosmology and redshift is neglected ($\delta_{\rm c} = 1.686$ fixed).[^raw]
- Subtle few-percent shifts in $c_{\rm 200c}(\nu)$ between cosmologies due to fixed physical overdensities mapping to slightly different $\Delta \rho_{\rm c}(z)$ values are ignored.[^raw]
- A posteriori conversion of the $c_{\rm 200c}$ model to $c_{\rm 500c}$, $c_{\rm vir}$, or $c_{\rm 200m}$ using NFW profiles introduces up to $\sim 15\text{--}20\%$ biases at high $\nu$ and low $z$ due to outer profile steepness and scatter in the concentration distribution.[^raw]

## Key Figures
- `Figure_Evolution_Mdefs.pdf` — redshift evolution of $c_{\rm vir}$, $c_{\rm 180m}$, and $c_{\rm 180c}$ for a halo of $M_{\rm vir}(z=0) = 10^{12}\,h^{-1}M_\odot$, illustrating that $c \propto a$ reproduces pseudo-evolution only for $c_{\rm vir}$ after formation.[^raw]
- `Figure_Curvature.pdf` — mean peak curvature $\langle x \rangle$ as a function of $\nu$ and redshift in the Bolshoi cosmology, showing that curvature differences vanish near $\nu \approx 1$ where $c(\nu)$ non-universality is largest.[^raw]
- `Figure_Cosmo_planck_fit.pdf`, `Figure_Cosmo_s01_fit.pdf`, `Figure_Cosmo_s02_fit.pdf` — model fits across Planck and varied-parameter ($\sigma_8$, $\Omega_{\rm m}$) cosmologies.[^raw]
- `Figure_Distribution_high.pdf`, `Figure_Distribution_intermediate.pdf`, `Figure_Distribution_low.pdf` — concentration distributions across high, intermediate, and low mass/peak-height regimes.[^raw]
- `Figure_HighZ.pdf` — high-redshift concentration predictions and extrapolation.[^raw]
- `Figure_ModelComparison_PL_bullock.pdf`, `Figure_ModelComparison_PL_eke.pdf`, `Figure_ModelComparison_PL_prada.pdf`, `Figure_ModelComparison_PL_zhao.pdf`, `Figure_ModelComparison_bhattacharya.pdf`, `Figure_ModelComparison_bullock.pdf` — comparisons against literature concentration models in $\Lambda$CDM and power-law cosmologies.[^raw]

[^raw]: Diemer, Benedikt (2015). "A Universal Model for Halo Concentrations." 2015ApJ...799..108D.
