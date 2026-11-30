---
type: Source
title: "Cluster-galaxy weak lensing"
description: "A pedagogical review of gravitational lensing theory and cluster-galaxy weak-lensing observations, covering mass profiles, the concentration-mass relation, splashback radius, and cluster mass calibration for cosmology."
tags: ["weak-lensing", "cluster-cosmology", "mass-calibration"]
aliases: ["2020A&ARv..28....7U", "2007.00506"]
bibcode: "2020A&ARv..28....7U"
arxiv: "2007.00506"
doi: "10.48550/arXiv.2007.00506"
year: 2020
first_author: "Umetsu, Keiichi"
journal: "A&ARv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020A&ARv..28....7U"
sources:
  - id: "raw"
    resource: "../../raw/2020A&ARv..28....7U"
    title: "Cluster-galaxy weak lensing"
    author: "human:umetsu"
    last_modified: "2020-01-01T00:00:00Z"
---

# Umetsu (2020): Cluster-galaxy weak lensing

## Summary
This review provides a self-contained pedagogical treatment of cluster-galaxy weak gravitational lensing, bridging first-principles lensing theory with observational and theoretical advances in cluster astrophysics and cosmology.[^raw] The first part derives gravitational light bending in asymptotically flat and perturbed FLRW spacetimes, establishing the lens equation, cosmological ray-tracing formalism, weak shear distortions, and magnification bias.[^raw]

The second part synthesizes recent cluster weak-lensing measurements, focusing on cluster mass density profiles, the concentration-mass ($c$--$M$) relation and its intrinsic scatter, splashback features in cluster outskirts, and weak-lensing mass calibration for cluster cosmology.[^raw] Particular attention is given to the tension between [Planck](../entities/planck.md) cluster counts and primary CMB cosmology, showing how weak-lensing calibrations of the hydrostatic mass bias ($1-b$) constrain systematic uncertainties and test the $\Lambda$CDM paradigm.[^raw]

## Key Claims & Measurements
- Galaxy clusters have typical masses of $M \sim 10^{14\text{--}15}\,M_\odot\,h^{-1}$, and weak shear lensing by clusters produces coherent elliptical distortions of up to a few 10 percent in background galaxy images.[^raw]
- General relativity predicts a light deflection angle $|\hat{\alpha}| \simeq 4GM/(rc^2) = 1.75'' (M/M_\odot)(r/R_\odot)^{-1}$, twice the Newtonian value, verified to within $\sim 0.1\%$.[^raw]
- In the fiducial concordance $\Lambda$CDM cosmology ($\Omega_{\mathrm{m}}=0.3$, $\Omega_{\Lambda}=0.7$, $h=0.7$), the present-day critical density is $\rho_{\mathrm{c},0} \approx 1.88\times 10^{-29}\,h^2\text{ g cm}^{-3} \approx 2.78\times 10^{11}\,h^2\,M_\odot\text{ Mpc}^{-3}$.[^raw]
- Reconciling [Planck](../entities/planck.md) PSZ2 cluster counts with [Planck](../entities/planck.md) primary CMB parameters in base $\Lambda$CDM requires a hydrostatic mass bias of $1-b = 0.58 \pm 0.04$ ($b = (42\pm 4)\%$) at $\Delta_{\mathrm{c}}=500$, a $\sim 2\sigma$ tension with the fiducial $1-b = 0.8$ ($b \sim 10\text{--}20\%$).[^raw]
- Earlier weak-lensing mass calibrations of [Planck](../entities/planck.md) clusters yielded $1-b_{\mathrm{WL}} \equiv \langle M_{\mathrm{SZE}}/M_{\mathrm{WL}}\rangle \sim 0.6\text{--}0.8$ ($\pm 0.1$ typical uncertainty), whereas LoCuSS found $1-b_{\mathrm{WL}} = 0.95 \pm 0.04$ at $0.15 < z < 0.3$; some earlier analyses omitted Eddington-bias corrections.[^raw]
- Using $\sim 140\text{ deg}^2$ of full-depth, full-color [HSC](../entities/hsc.md)-SSP data for five [Planck](../entities/planck.md) clusters with Eddington-bias correction, Medezinski et al. (2018) measured $1-b_{\mathrm{WL}} = 0.80 \pm 0.14$ ($b_{\mathrm{WL}} = (20\pm 14)\%$) at mean mass $M_{\mathrm{WL}} = (4.15 \pm 0.61)\times 10^{14}\,M_\odot$.[^raw]
- Upon completion of the $\sim 1000\text{ deg}^2$ [HSC](../entities/hsc.md)-Wide survey ($\sim 40$ [Planck](../entities/planck.md) clusters), statistical mass-calibration uncertainty is projected to drop from $\sim 10\%$ to $\sim 4\%$, below the current $\lesssim 10\%$ systematic uncertainty floor.[^raw]

## Key Equations & Formalism
- Weak-field perturbed spacetime metric in an isolated, stationary mass distribution:
  $$ds^2 = -(1+2\Phi_{\mathrm{N}}/c^2)c^2 dt^2 + (1-2\Phi_{\mathrm{N}}/c^2)\left[(dx^1)^2+(dx^2)^2+(dx^3)^2\right]$$
  where $\Phi_{\mathrm{N}}$ is the Newtonian gravitational potential ($|\Phi_{\mathrm{N}}/c^2|\ll 1$) and $(x^\mu)=(ct,x^1,x^2,x^3)$.[^raw]
- Born-approximation bending angle in the small-angle scattering limit ($|\hat{\alpha}|\ll 1$):
  $$\hat{\alpha} \simeq -\frac{2}{c^2}\int_{-\infty}^{+\infty}\frac{\partial\Phi_{\mathrm{N}}(x^{||},x^\perp)}{\partial x^\perp}\,dx^{||}$$
  where $x^{||}$ and $x^\perp$ are coordinates parallel and perpendicular to the unperturbed photon path.[^raw]
- Lens (ray-tracing) equation relating source and image angular positions:
  $$\boldsymbol{\beta} = \boldsymbol{\theta} + \frac{D_{ls}}{D_s}\hat{\boldsymbol{\alpha}} \equiv \boldsymbol{\theta} + \boldsymbol{\alpha}(\boldsymbol{\theta})$$
  where $\boldsymbol{\beta}$ is the unlensed source position, $\boldsymbol{\theta}$ is the image position, $\boldsymbol{\alpha}(\boldsymbol{\theta})$ is the reduced bending angle, and $D_s, D_{ls}$ are observer-source and lens-source angular diameter distances.[^raw]
- Hydrostatic / SZE mass bias parameter at overdensity $\Delta_{\mathrm{c}}=500$:
  $$1-b = \left\langle\frac{M_{\mathrm{SZE}}}{M_{\mathrm{true}}}\right\rangle$$
  where $M_{\mathrm{SZE}}$ is the SZE mass proxy and $M_{\mathrm{true}}$ is the true cluster mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{m}}, \Omega_{\mathrm{r}}, \Omega_{\Lambda}$ | Present-day density parameters for matter, radiation, and $\Lambda$ | dimensionless, critical units |
| $H_0$ | Present-day Hubble constant | $100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$ ($h=0.7$) |
| $\rho_{\mathrm{c}}(z), \overline{\rho}(z)$ | Critical density and mean matter density at redshift $z$ | $\text{g cm}^{-3}$ or $M_\odot\text{ Mpc}^{-3}$ |
| $M_{\Delta_{\mathrm{c}}}, M_{\Delta_{\mathrm{m}}}$ | Spherical overdensity mass within $r_{\Delta_{\mathrm{c}}}$ or $r_{\Delta_{\mathrm{m}}}$ | $M_\odot$ or $M_\odot\,h^{-1}$ |
| $r, R$ | 3D radial distance and projected radial distance | physical units (Mpc) |
| $\Phi_{\mathrm{N}}$ | Newtonian gravitational potential | weak-field ($|\Phi_{\mathrm{N}}/c^2|\ll 1$) |
| $\hat{\alpha}, \alpha(\theta)$ | Bending angle and reduced deflection field | rad or arcsec |
| $\beta, \theta$ | Unlensed source and observed image angular positions | rad or arcsec |
| $D_l, D_s, D_{ls}$ | Observer-lens, observer-source, and lens-source angular diameter distances | Mpc |
| $f_K(\chi)$ | Comoving angular diameter distance for spatial curvature $K$ | Mpc |
| $1-b$ | SZE-to-true mass bias $\langle M_{\mathrm{SZE}}/M_{\mathrm{true}}\rangle$ | dimensionless ($\Delta_{\mathrm{c}}=500$) |
| $1-b_{\mathrm{WL}}$ | Weak-lensing calibrated mass bias $\langle M_{\mathrm{SZE}}/M_{\mathrm{WL}}\rangle$ | dimensionless |

## Data, Mocks & Tools Used
- [Planck](../entities/planck.md) — PSZ2 cluster cosmology sample and primary CMB constraints compared via hydrostatic mass bias.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observations used by Planck to calibrate the SZE mass-scaling relation under hydrostatic equilibrium.[^raw]
- [HSC](../entities/hsc.md) / [Subaru](../entities/subaru.md) — HSC-SSP Wide weak-lensing survey used to calibrate Planck and ACTpol cluster masses.[^raw]
- [ACT](../entities/act.md) — ACTpol cluster sample calibrated with HSC weak-lensing masses.[^raw]
- [DES](../entities/des.md), [Rubin/LSST](../entities/rubin-lsst.md), [WFIRST](../entities/wfirst.md), [Euclid](../entities/euclid.md) — Ongoing and planned wide-field weak-lensing surveys highlighted for future cluster mass-profile and cosmology tests.[^raw]

## Entities Mentioned
- [Planck](../entities/planck.md) — Cluster catalog (PSZ2) and primary CMB cosmological constraints.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray calibration of the Planck SZE mass proxy.[^raw]
- [HSC](../entities/hsc.md) — Subaru Hyper Suprime-Cam Strategic Program weak-lensing survey.[^raw]
- [Subaru](../entities/subaru.md) — Telescope hosting HSC-SSP.[^raw]
- [ACT](../entities/act.md) — Atacama Cosmology Telescope Polarimeter (ACTpol) cluster sample.[^raw]
- [DES](../entities/des.md) — Dark Energy Survey weak-lensing cluster studies.[^raw]
- [Rubin/LSST](../entities/rubin-lsst.md) — Planned wide-field weak-lensing survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Planned space-based weak-lensing mission.[^raw]
- [Euclid](../entities/euclid.md) — Planned space-based weak-lensing mission.[^raw]

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Core review topic: cluster-galaxy weak shear lensing, projected mass profiles, and mass modeling.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological constraints from cluster counts and weak-lensing mass calibration.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Parameterization of $1-b = \langle M_{\mathrm{SZE}}/M_{\mathrm{true}}\rangle$ and weak-lensing calibration $1-b_{\mathrm{WL}}$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint SZE, X-ray, and weak-lensing mass calibration.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Splashback features in cluster outskirts as physical halo boundaries.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Massive cluster halos as rare peaks in primordial density perturbations.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — Discrepancy in $(\Omega_{\mathrm{m}}, \sigma_8)$ between Planck cluster counts and primary CMB.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Photo-$z$ bias as a key weak-lensing systematic.[^raw]

## Limitations & Caveats
- Unbiased weak-lensing mass calibration requires strict control of shear calibration bias, photo-$z$ bias, residual cluster member contamination, mass modeling bias, and Eddington bias.[^raw]
- Current weak-lensing samples overlapping the [Planck](../entities/planck.md) cosmology catalog remain small (e.g., five clusters in Medezinski et al. 2018), leaving $1-b$ uncertainties at $\sim 10\%$ and unable to definitively resolve the $\sim 2\sigma$ cluster-count versus primary-CMB tension.[^raw]
- Reducing statistical errors to $\sim 4\%$ with $\sim 40$ [Planck](../entities/planck.md) clusters in [HSC](../entities/hsc.md)-Wide will fall below the current $\lesssim 10\%$ systematic uncertainty floor, demanding tighter control of weak-lensing systematics.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Umetsu, Keiichi (2020). "Cluster-galaxy weak lensing." 2020A&ARv..28....7U.
