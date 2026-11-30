---
type: Source
title: "Lensing Constraints on the Mass Profile Shape and the Splashback Radius of Galaxy Clusters"
description: "Forward-modeling of radially scaled weak- and strong-lensing profiles for 16 X-ray-selected CLASH clusters yields c_200c = 3.66 ± 0.11 and a 68% confidence lower limit on the splashback radius of R_sp / r_200m > 0.89."
tags: ["cluster-cosmology", "splashback-radius", "gravitational-lensing"]
aliases: ["2017ApJ...836..231U", "1611.09366"]
bibcode: "2017ApJ...836..231U"
arxiv: "1611.09366"
doi: "10.48550/arXiv.1611.09366"
year: 2017
first_author: "Umetsu, Keiichi"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...836..231U"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...836..231U"
    title: "Lensing Constraints on the Mass Profile Shape and the Splashback Radius of Galaxy Clusters"
    author: "human:umetsu"
    last_modified: "2017-01-01T00:00:00Z"
---

# Umetsu (2017): Lensing Constraints on the Mass Profile Shape and the Splashback Radius of Galaxy Clusters

## Summary
Stacking cluster gravitational lensing profiles in fixed physical length units smears out sharp radial features—such as the steep density drop at the splashback radius $R_\mathrm{sp}$—when a sample spans a wide range of halo masses.[^raw] To preserve local profile features, the authors develop a method to rescale and forward-model individual cluster surface mass density profiles $\Sigma(R)$ by spherical overdensity radii ($r_{\Delta\mathrm{c}}$ or $r_{\Delta\mathrm{m}}$) rather than physical length units, and apply it to 16 X-ray-selected high-mass clusters ($T_X > 5\,\mathrm{keV}$, $0.19 \lesssim z_\mathrm{l} \lesssim 0.69$) from the CLASH survey using the combined strong-lensing, weak-lensing shear, and weak-lensing magnification reconstructions of Umetsu et al. (2016; U16).[^raw]

Across all tested scaling overdensities, the projected ensemble mass profile is well described by a Navarro–Frenk–White (NFW) or Einasto profile out to $R \sim 1.2\,r_\mathrm{200m} \sim 2.5\,\mathrm{Mpc}\,h^{-1}$, beyond which the data flatten due to the 2-halo contribution.[^raw] Rescaling by $r_\mathrm{200c}$ tightens the NFW concentration constraint to $c_\mathrm{200c} = 3.66 \pm 0.11$ at $M_\mathrm{200c} \simeq 1.0 \times 10^{15}\,M_\odot\,h^{-1}$, while scaling by $r_\mathrm{200m}$ maximizes the prominence of the outer steepening feature in agreement with numerical simulations.[^raw] Assuming the Diemer & Kravtsov (2014; DK14) profile and simulation-calibrated priors, the data do not yield a statistically significant detection of the splashback feature at current CLASH sensitivity, but place a 68% confidence lower limit of $R_\mathrm{sp}/r_\mathrm{200m} > 0.89$ ($R_\mathrm{sp} > 1.83\,\mathrm{Mpc}\,h^{-1}$), consistent with $\Lambda$CDM predictions.[^raw]

## Key Claims & Measurements
- **Sample properties:** 16 X-ray-selected CLASH clusters at $0.19 \lesssim z_\mathrm{l} \lesssim 0.69$ (effective redshift $z_\mathrm{l}^\mathrm{eff} = 0.337$, median $\overline{z}_\mathrm{l} = 0.352$) spanning $5 \lesssim M_\mathrm{vir}/(10^{14}\,M_\odot\,h^{-1}) \lesssim 30$, with an expected relaxed fraction of $\sim 70\%$ and minimal orientation bias.[^raw]
- **Baseline U16 stacked NFW parameters:** Conventional stacking in U16 yields $M_\mathrm{200c} = (10.11 \pm 0.73) \times 10^{14}\,M_\odot\,h^{-1}$ and $c_\mathrm{200c} = 3.76 \pm 0.28$, with $M_\mathrm{vir} = (11.99 \pm 0.93) \times 10^{14}\,M_\odot\,h^{-1}$ and $M_\mathrm{200m} = (13.03 \pm 1.04) \times 10^{14}\,M_\odot\,h^{-1}$.[^raw]
- **Improved NFW concentration:** Forward-modeling radially scaled profiles constrains $c_\mathrm{200c} = 3.66 \pm 0.11$ at $M_\mathrm{200c} \simeq 1.0 \times 10^{15}\,M_\odot\,h^{-1}$, improving precision over U16 and matching the CLASH simulation expectation of $3.87 \pm 0.61$ (accounting for selection and projection effects).[^raw]
- **Outer profile range:** Regardless of scaling overdensity, the projected ensemble profile follows an NFW or Einasto form out to $R \sim 1.2\,r_\mathrm{200m} \sim 2.5\,\mathrm{Mpc}\,h^{-1}$, flattening at larger radii.[^raw]
- **Einasto shape parameter tension:** The scaled fits prefer an Einasto shape parameter $\alpha \approx 0.2$, which is in $3.5\sigma$ tension with $\alpha = 0.29$ predicted at peak height $\nu_\mathrm{200c} = 3.76$ by DM-only simulations, though only moderately in tension with nonradiative hydrodynamical simulations ($\alpha = 0.21 \pm 0.07$).[^raw]
- **Splashback radius constraint:** Fitting the DK14 profile with simulation-calibrated priors yields $R_\mathrm{sp}/r_\mathrm{200m} = 1.23^{+2.33}_{-0.34}$, corresponding to a 68% confidence (16th percentile) lower limit of $R_\mathrm{sp}/r_\mathrm{200m} > 0.89$ ($R_\mathrm{sp} > 1.83\,\mathrm{Mpc}\,h^{-1}$) and an upper limit on the mass accretion rate of $\Gamma \lesssim 4.0$.[^raw]
- **Optimal scaling radius:** The outer gradient steepening is most pronounced when profiles are scaled by $r_\mathrm{200m}$ and is smeared out when scaled to higher overdensities, confirming simulation predictions.[^raw]
- **2D vs. 3D splashback relation:** In simulations, $R_\mathrm{sp}^\mathrm{2D}/R_\mathrm{sp} \approx 0.8$ at high accretion rates ($\Gamma \geq 3$), while at lower $\Gamma$ the 2-halo term introduces large scatter in $R_\mathrm{sp}^\mathrm{2D}$, making 3D forward-modeling essential.[^raw]

## Key Equations & Formalism
- **Spherical overdensity mass–radius relation:**
  $$M_{\Delta\mathrm{c}} = \frac{4\pi}{3}\Delta_\mathrm{c}\rho_\mathrm{c}(z)r_{\Delta\mathrm{c}}^3, \qquad M_{\Delta\mathrm{m}} = \frac{4\pi}{3}\Delta_\mathrm{m}\rho_\mathrm{m}(z)r_{\Delta\mathrm{m}}^3$$
  where $\rho_\mathrm{c}(z)$ and $\rho_\mathrm{m}(z)$ are the critical and mean matter densities at redshift $z$, and $\Delta_\mathrm{c}$ ($\Delta_\mathrm{m}$) is the overdensity with respect to $\rho_\mathrm{c}$ ($\rho_\mathrm{m}$).[^raw]
- **NFW density profile:**
  $$\rho(r) \propto \left(\frac{r}{r_\mathrm{s}}\right)^{-1}\left(1+\frac{r}{r_\mathrm{s}}\right)^{-2}$$
  where $r_\mathrm{s}$ is the scale radius at which $d\ln\rho/d\ln r = -2$, defining halo concentration $c_\Delta \equiv r_\Delta/r_\mathrm{s}$.[^raw]
- **Total covariance matrix for surface mass density $\Sigma(R)$:**
  $$C = C^\mathrm{stat} + C^\mathrm{sys} + C^\mathrm{lss} + C^\mathrm{int}$$
  combining statistical errors ($C^\mathrm{stat}$), systematic mass-sheet uncertainties ($C^\mathrm{sys}$), uncorrelated large-scale structure cosmic noise ($C^\mathrm{lss}$), and intrinsic variations from concentration scatter, asphericity, and correlated halos ($C^\mathrm{int}$).[^raw]
- **Splashback radius vs. mass accretion rate (More et al. 2015):**
  $$\frac{R_\mathrm{sp}}{r_\mathrm{200m}} = 0.58\left[1+0.63\Omega_\mathrm{m}(z)\right] \left(1+1.08 \exp\left[-\frac{\Gamma}{2.26}\right]\right)$$
  where $\Gamma \equiv d\ln M_\mathrm{vir}/d\ln a$ is the halo mass accretion rate.[^raw]
- **Splashback radius vs. peak height (More et al. 2015):**
  $$\frac{R_\mathrm{sp}}{r_\mathrm{200m}} = 0.81\left(1+0.97\exp\left[-\frac{\nu_\mathrm{200m}}{2.44}\right]\right)$$
  where $\nu_\mathrm{200m}$ is the halo peak height defined at overdensity $200\rho_\mathrm{m}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r$ | Three-dimensional clustercentric radius | $\mathrm{Mpc}\,h^{-1}$ |
| $R$ | Projected clustercentric distance | $\mathrm{Mpc}\,h^{-1}$ |
| $\Sigma(R)$ | Projected surface mass density profile | $M_\odot\,h\,\mathrm{Mpc}^{-2}$ |
| $r_\mathrm{s}$ | NFW characteristic scale radius where $d\ln\rho/d\ln r = -2$ | $\mathrm{Mpc}\,h^{-1}$ |
| $M_{\Delta\mathrm{c}},\, M_{\Delta\mathrm{m}}$ | Spherical overdensity mass within $r_{\Delta\mathrm{c}}$ or $r_{\Delta\mathrm{m}}$ | $M_\odot\,h^{-1}$ ($h=0.7$) |
| $c_\Delta$ | Halo concentration parameter $r_\Delta / r_\mathrm{s}$ | dimensionless |
| $R_\mathrm{sp}$ | Three-dimensional splashback radius (steepest slope of $\rho(r)$) | $\mathrm{Mpc}\,h^{-1}$ |
| $R_\mathrm{sp}^\mathrm{2D}$ | Projected splashback radius (steepest slope of $\Sigma(R)$) | $\mathrm{Mpc}\,h^{-1}$ |
| $\alpha$ | Einasto profile shape parameter | dimensionless |
| $\Gamma$ | Halo mass accretion rate $d\ln M_\mathrm{vir}/d\ln a$ | dimensionless |
| $\nu_{\Delta}$ | Halo peak height at overdensity $\Delta$ | dimensionless |
| $z_\mathrm{l}$ | Cluster lens redshift ($z_\mathrm{l}^\mathrm{eff} = 0.337$) | dimensionless |

## Data, Mocks & Tools Used
- [CLASH](../entities/clash.md) — 16 X-ray-selected high-mass clusters ($T_X > 5\,\mathrm{keV}$) providing the primary lensing sample.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — 16-band imaging used for core strong-lensing and weak-shear enclosed mass constraints ($10''$–$40''$).[^raw]
- [Subaru Telescope](../entities/subaru.md) — Wide-field Suprime-Cam multicolor imaging ($0.9'$–$16'$) for weak-lensing shear and magnification profiles.[^raw]
- **ESO/WFI** (`entities/eso-wfi`, candidate) — Wide-field imaging ($0.9'$–$14'$) used for RX J2248.7$-$4431.[^raw]
- **CLUMI** (`entities/clumi`, candidate) — Cluster lensing mass inversion code used in U16 to reconstruct binned $\Sigma(R)$ profiles.[^raw]

## Entities Mentioned
- [CLASH](../entities/clash.md) — Cluster Lensing And Supernova survey with Hubble; source of the 16-cluster X-ray-selected sample.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space observatory providing 16-band core lensing observations.
- [Subaru Telescope](../entities/subaru.md) — Ground-based telescope providing Suprime-Cam wide-field weak-lensing data.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Ongoing Subaru survey noted for future large-sample splashback tests.
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing wide-field lensing survey noted for future splashback measurements.
- [WFIRST](../entities/wfirst.md) — Planned space mission noted for future cluster lensing splashback tests.
- [Euclid](../entities/euclid.md) — Planned space mission noted for future cluster lensing splashback tests.

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Primary focus: lower limit on $R_\mathrm{sp}/r_\mathrm{200m} > 0.89$ and optimization via $r_\mathrm{200m}$ radial scaling.
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Baseline 1-halo profile fit yielding $c_\mathrm{200c} = 3.66 \pm 0.11$.
- [Halo Model](../concepts/halo-model.md) — 1-halo (Einasto/NFW) plus 2-halo outer flattening modeled via the DK14 profile.
- [Projection Effects](../concepts/projection-effects.md) — 2D projection smoothing of the 3D splashback steepening and bias in $R_\mathrm{sp}^\mathrm{2D}$ at low $\Gamma$.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Comparison of measured Einasto $\alpha \approx 0.2$ against nonradiative hydrodynamical vs. DM-only simulations.
- [Brightest Cluster Galaxy (BCG)](../concepts/brightest-cluster-galaxy.md) — Adopted as the cluster center for radial profile binning.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Testing collisionless $\Lambda$CDM halo structure and concentration–mass predictions with cluster lensing.

## Limitations & Caveats
- At current CLASH sensitivity (16 clusters), the data do not provide a statistically significant detection of the splashback feature, yielding only a 68% confidence lower limit ($R_\mathrm{sp}/r_\mathrm{200m} > 0.89$).[^raw]
- The X-ray-selected CLASH subsample has a high fraction of relaxed clusters ($\sim 70\%$) and therefore likely a lower average mass accretion rate $\Gamma$, which can bias $R_\mathrm{sp}/r_\mathrm{200m}$ toward higher values relative to an unselected population.[^raw]
- The mass accretion rate $\Gamma$ of the CLASH sample cannot be directly measured observationally, preventing a direct independent test of the $R_\mathrm{sp}(\Gamma)$ relation.[^raw]
- Direct inference of $R_\mathrm{sp}^\mathrm{2D}$ from projected profiles suffers from severe scatter and bias from the 2-halo term at low $\Gamma$, requiring 3D forward-modeling with simulation-calibrated priors.[^raw]

## Key Figures
- `f1a.pdf`, `f1b.pdf`, `f1c.pdf`, `f1d.pdf`, `f2a.pdf`, `f2b.pdf`, `f3a.pdf`, `f3b.pdf`, `f4.pdf`, `f5a1.pdf`, `f5a2.pdf`, `f5b1.pdf`, `f5b2.pdf`, `f6a.pdf`, `f6b.pdf` — Extracted figure files in the raw directory (text excerpt includes references to `fig:Rsp_Gamma` comparing $R_\mathrm{sp}/r_\mathrm{200m}$ against $\Gamma$ and $\nu_\mathrm{200m}$, and `fig:Gamma3d` illustrating 2D vs. 3D steepest-slope radii; full captions for individual panels lie in the truncated middle sections).[^raw]

[^raw]: Umetsu, Keiichi (2017). "Lensing Constraints on the Mass Profile Shape and the Splashback Radius of Galaxy Clusters." 2017ApJ...836..231U.
