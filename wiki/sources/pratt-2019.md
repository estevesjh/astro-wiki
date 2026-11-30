---
type: Source
title: "The Galaxy Cluster Mass Scale and Its Impact on Cosmological Constraints from the Cluster Population"
description: "Comprehensive review of galaxy cluster mass estimation methods, theoretical insights from cosmological simulations, systematic biases, and their propagation into cosmological constraints."
tags: ["cluster-cosmology", "mass-calibration", "hydrostatic-mass-bias"]
aliases: ["2019SSRv..215...25P", "1902.10837"]
bibcode: "2019SSRv..215...25P"
arxiv: "1902.10837"
doi: "10.48550/arXiv.1902.10837"
year: 2019
first_author: "Pratt, G. W."
journal: "SSRv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019SSRv..215...25P"
sources:
  - id: "raw"
    resource: "../../raw/2019SSRv..215...25P"
    title: "The Galaxy Cluster Mass Scale and Its Impact on Cosmological Constraints from the Cluster Population"
    author: "human:pratt"
    last_modified: "2019-01-01T00:00:00Z"
---

# Pratt (2019): The Galaxy Cluster Mass Scale and Its Impact on Cosmological Constraints from the Cluster Population

## Summary
Galaxy clusters are the highest-density peaks of the cosmic matter distribution, composed of roughly 85% dark matter, 12% ionised intracluster medium (ICM) gas, and $\sim 3\%$ stars, making their mass and redshift distribution a sensitive probe of structure formation and cosmology.[^raw] While X-ray follow-up of [ROSAT](../entities/rosat.md) catalogues and Sunyaev-Zeldovich (SZ) number count studies consistently found $\Omega_{\rm m} \sim 0.3$ and $\sigma_8 \sim 0.7-0.8$, comparisons against the high-precision [Planck Collaboration / CMB](../entities/planck.md) Cosmic Microwave Background (CMB) baseline $\Lambda$CDM model revealed an up to $\sim 2\sigma$ discrepancy in $\sigma_8$, motivating a rigorous reassessment of the true cluster mass scale.[^raw]

This review synthesises theoretical predictions from N-body and hydrodynamic cosmological simulations alongside observational mass-estimation techniques—galaxy kinematics, X-ray and SZ ICM modelling, and gravitational lensing.[^raw] Simulations establish baseline dark matter halo profiles (NFW, Einasto, and non-parametric halo sparsity), triaxiality, baryonic adiabatic contraction, AGN feedback, and departures from hydrostatic equilibrium (HE) driven by non-thermal pressure support, bulk motions, and gas clumping.[^raw] Because survey samples cannot obtain individual masses for every cluster, cosmological inference relies on calibrating observable-mass scaling relations $P(\mathcal{O}|M,z)$ and accounting for sample selection functions.[^raw]

Looking ahead, the review highlights how next-generation optical/weak-lensing surveys ([Euclid Mission](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Dark Energy Survey (DES)](../entities/des.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [Kilo-Degree Survey (KiDS)](../entities/kids.md)), X-ray observatories ([SRG/eROSITA (eRASS1)](../entities/erosita.md), **XRISM** (`entities/xrism`, candidate), **Athena** (`entities/athena`, candidate)), and CMB/SZ experiments ([Atacama Cosmology Telescope (ACT)](../entities/act.md), [SPT-3G](../entities/spt-3g.md), [Simons Observatory](../entities/simons-observatory.md), [CMB-S4](../entities/cmb-s4.md)) will dramatically expand cluster sample sizes and enable direct measurements of ICM gas motions to tighten control over systematic mass biases.[^raw]

## Key Claims & Measurements
- Cluster matter composition reflects the cosmic mean, comprising 85% dark matter, 12% ionised hot ICM gas, and $\sim 3\%$ stars.[^raw]
- Early X-ray and SZ cluster number count studies consistently indicated $\Omega_{\rm m} \sim 0.3$ and $\sigma_8 \sim 0.7-0.8$, exhibiting an up to $\sim 2\sigma$ tension in $\sigma_8$ relative to the baseline [Planck Collaboration / CMB](../entities/planck.md) $\Lambda$CDM cosmology, with cluster mass-scale uncertainties representing the simplest explanation.[^raw]
- The Diemer & Kravtsov (2015) seven-parameter double power-law concentration-mass ($c-M$) model reproduces $\Lambda$CDM halo concentrations to $5\%$ accuracy, while an Einasto profile with shape parameter $\alpha \sim 0.18$ corresponds to the standard NFW profile.[^raw]
- Hydrodynamic simulations consistently predict that isotropic random gas motions (turbulence) dominate non-thermal pressure corrections to hydrostatic masses, contributing $10-30\%$ at $R_{500}$ depending on cluster mass accretion history, whereas bulk motions and acceleration matter primarily in merging systems.[^raw]
- Ground-based imaging from the CFHT CIFS survey will cover $\sim 5000\text{ deg}^2$ in $r$-band ($24.1\text{ mag}$) and $\sim 10000\text{ deg}^2$ in $u$-band ($23.6\text{ mag}$, $10\sigma$ within $2''$ diameter) to support [Euclid Mission](../entities/euclid.md) photometric redshifts.[^raw]
- [SPT-3G](../entities/spt-3g.md) is predicted to detect $\sim 5000$ clusters at signal-to-noise $\ge 4.5$, while [Simons Observatory](../entities/simons-observatory.md) and [CMB-S4](../entities/cmb-s4.md) are projected to find $\sim 10^4$ and $\sim 10^5$ clusters via the thermal SZ effect, respectively.[^raw]
- Mock **XRISM** (`entities/xrism`, candidate) / **Hitomi** (`entities/hitomi`, candidate) SXS observations indicate that characterizing ICM gas velocity dispersion out to $r \approx R_{2500}$ requires $\sim 500\text{ ksec}$ of exposure, with spectral-weighted velocity measurements lying $\sim 30-50\text{ km s}^{-1}$ below the projected mass-weighted velocity dispersion due to higher weighting of dense inner regions.[^raw]

## Key Equations & Formalism
- Spherical overdensity mass definitions relative to critical density $\rho_{\rm c}(z)$ and mean matter density $\rho_{\rm m}(z) = \Omega_{\rm m}(z)\rho_{\rm c}(z)$:
  $$M_{\Delta \rm c}=\frac{4\pi}{3}\, \Delta \rho_{\rm c}\,(z)\, R_{\Delta \rm c}^3, \qquad M_{\Delta \rm m}=\frac{4\pi}{3}\, \Delta \rho_{\rm m}\,(z)\, R_{\Delta \rm m}^3$$
  where $\Delta$ is the overdensity contrast (commonly $2500$, $500$, or $200$) and $R_{\Delta}$ is the corresponding enclosed spherical radius.[^raw]
- Navarro-Frenk-White (NFW) density profile and enclosed spherical mass:
  $$\rho_{\rm NFW}(R)=\frac{\rho_s}{(R/R_s)(1+R/R_s)^2}, \qquad M_{\rm NFW}(<R_\Delta)=\frac{4\pi \rho_s R_\Delta^3}{c_\Delta^3}\left[\ln(1+c_\Delta)-\frac{c_\Delta}{1+c_\Delta}\right]$$
  where $\rho_s$ is the central density parameter, $R_s$ is the scale radius, and $c_\Delta = R_\Delta/R_s$ is the halo concentration.[^raw]
- Einasto dark matter density profile:
  $$\rho_{\rm Einasto}=\rho_{-2} \exp\left(-\frac{2}{\alpha}\left[\left(\frac{R}{R_{-2}}\right)^\alpha-1\right]\right)$$
  where $\alpha$ controls profile curvature and $\rho_{-2}$, $R_{-2}$ are the density and radius where the logarithmic slope equals $-2$.[^raw]
- Non-parametric halo sparsity between two overdensities $\Delta_1$ and $\Delta_2$:
  $$s_{\Delta_1\, \Delta_2} = M_{\Delta_1} / M_{\Delta_2}$$
  which exhibits smaller ensemble scatter at fixed redshift than $c_\Delta$ without assuming a parametric profile.[^raw]
- Hydrostatic equilibrium (HE) equation and generalized total enclosed mass decomposition from the Euler equation:
  $$\frac{1}{\rho} \frac{d P_{\rm th}}{d r} = -\frac{GM(<R)}{R^2}, \qquad M(<R) = M_{\rm therm} + M_{\rm rand} + M_{\rm rot} + M_{\rm cross}+ M_{\rm stream} +M_{\rm accel}$$
  where $P_{\rm th}$ is thermal gas pressure, $\rho$ is gas density, and the total mass sums thermal ($M_{\rm therm}$), random turbulent ($M_{\rm rand}$), rotational ($M_{\rm rot}$), cross ($M_{\rm cross}$), stream ($M_{\rm stream}$), and acceleration ($M_{\rm accel}$) terms.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\Delta\rm c}, M_{\Delta\rm m}$ | Spherical overdensity mass within $R_\Delta$ | $M_\odot$, relative to $\rho_{\rm c}(z)$ or $\rho_{\rm m}(z)$ |
| $R_\Delta$ | Overdensity radius ($\Delta = 2500, 500, 200$) | Mpc |
| $\rho_{\rm c}(z), \rho_{\rm m}(z)$ | Critical and mean matter densities at redshift $z$ | $\mathrm{g\,cm^{-3}}$ or $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $c_\Delta$ | Halo concentration ($R_\Delta / R_s$ or $R_\Delta / R_{-2}$) | dimensionless |
| $\alpha$ | Einasto profile shape/curvature parameter | dimensionless ($\sim 0.18$ for NFW) |
| $s_{\Delta_1\,\Delta_2}$ | Halo sparsity ($M_{\Delta_1}/M_{\Delta_2}$) | dimensionless |
| $P_{\rm th}, P_{\rm tot}$ | Thermal and total ICM pressure | $\mathrm{keV\,cm^{-3}}$ or $\mathrm{erg\,cm^{-3}}$ |
| $\sigma_v$ | Isotropic ICM turbulent velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $b_M$ | Hydrostatic mass bias $(M_{\rm HSE}-M_{\rm true})/M_{\rm true}$ | dimensionless |
| $C$ | Gas clumping factor $(\langle \rho^2\rangle/\langle \rho\rangle^2)^{1/2}$ | dimensionless |
| $\mathcal{O}$ | Survey cluster observable (X-ray, SZ, or richness) | observable-dependent |
| $\Omega_{\rm m}, \sigma_8$ | Mean matter density and matter fluctuation amplitude | dimensionless |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) — Historical X-ray cluster catalogues used for early number-count and baryon-fraction cosmology.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Baseline CMB $\Lambda$CDM cosmological reference and SZ cluster survey comparison.[^raw]
- [GADGET-3](../entities/gadget-3.md) — SPH hydrodynamic simulation code used to evaluate radial hydrostatic mass bias profiles.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Optical weak-lensing and photometric survey data supporting [Euclid Mission](../entities/euclid.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^raw]
- **Hitomi** (`entities/hitomi`, candidate) — X-ray micro-calorimeter observations of Perseus gas motions and mock SXS spectra templates for **XRISM** (`entities/xrism`, candidate).[^raw]

## Entities Mentioned
- [ROSAT](../entities/rosat.md) — X-ray all-sky survey providing foundational cluster samples.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB and SZ cluster survey benchmark.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical survey for weak lensing and cluster cosmology.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Deep optical weak-lensing survey (HSC-SSP).[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Optical weak-lensing survey.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space-based weak-lensing and cluster survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming deep wide-field optical survey for weak lensing and cluster counts.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Ground-based CMB/SZ experiment (including Advanced ACTpol).[^raw]
- [SPT-3G](../entities/spt-3g.md) — Third-generation South Pole Telescope SZ camera.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming Atacama CMB/SZ observatory.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Next-generation Stage-4 ground-based CMB/SZ experiment.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Wide-field X-ray cluster survey.[^raw]
- **XRISM** (`entities/xrism`, candidate) — X-ray micro-calorimeter mission (Resolve) for ICM velocity measurements.[^raw]
- **Athena** (`entities/athena`, candidate) — ESA L-class X-ray observatory (X-IFU and WFI).[^raw]
- **Hitomi** (`entities/hitomi`, candidate) — Predecessor X-ray micro-calorimeter satellite.[^raw]
- [GADGET-3](../entities/gadget-3.md) — Smoothed particle hydrodynamics simulation code.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_{\rm m}$, $\sigma_8$, and neutrino masses from cluster abundance and mass calibration.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical dark matter halo abundance $dn/dM$ against which cluster counts are compared.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Universal two-parameter dark matter density profile and $c-M$ relation.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Underestimation of true cluster mass from non-thermal pressure support, bulk motions, and clumping.[^raw]
- [S8 / sigma_8 Tension](../concepts/s8-tension.md) — Up to $\sim 2\sigma$ discrepancy in $\sigma_8$ between cluster counts and *Planck* CMB.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Radiative cooling, star formation, adiabatic contraction, and AGN redistribution of core gas.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray, SZ, optical kinematics, and weak lensing to control method-specific systematics.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Complementary cosmological probe from upcoming [Euclid Mission](../entities/euclid.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) lensing surveys.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift calibration as a dominant systematic in future lensing mass measurements.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight integration effects in SZ and spectral-weighted X-ray velocity measurements.[^raw]

## Limitations & Caveats
- All individual mass-estimation methods carry distinct systematic uncertainties: lack of dynamical equilibrium and halo triaxiality in optical kinematics; hydrostatic bias and gas clumping in X-ray/SZ; and background galaxy purity, shape measurement, photometric redshift errors, and triaxiality in weak lensing.[^raw]
- In future deep weak-lensing surveys ([Euclid Mission](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)), systematic biases in galaxy shape measurement and [Photometric Redshifts](../concepts/photometric-redshifts.md) will dominate over statistical errors.[^raw]
- Direct X-ray measurements of ICM turbulence with **XRISM** (`entities/xrism`, candidate) out to $r \approx R_{2500}$ require long ($\sim 500\text{ ksec}$) exposures and are biased low by $\sim 30-50\text{ km s}^{-1}$ relative to projected mass-weighted velocities due to emissivity weighting.[^raw]
- Cosmological inference from survey cluster samples requires joint calibration of the observable-mass scaling relation $P(\mathcal{O}|M,z)$, its intrinsic scatter, and the sample selection function.[^raw]

## Key Figures
- `fig10a.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig10b.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig11a.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig11b.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig12a.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig12b.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig13a.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig13b.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig14.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig15a.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig15b.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig16a.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig16b.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig17.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]
- `fig18.pdf` — Extracted figure from the middle review sections (caption truncated in provided text).[^raw]

[^raw]: Pratt, G. W. (2019). "The Galaxy Cluster Mass Scale and Its Impact on Cosmological Constraints from the Cluster Population." 2019SSRv..215...25P.
