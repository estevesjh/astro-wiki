---
type: Source
title: "The BAHAMAS project: calibrated hydrodynamical simulations for large-scale structure cosmology"
description: "Introduces the BAHAMAS suite of 400 Mpc/h cosmological hydrodynamical simulations with stellar and AGN feedback calibrated to reproduce the local galaxy stellar mass function and group/cluster hot gas fractions."
tags: ["cosmology", "hydrodynamical-simulations", "baryonic-feedback"]
aliases: ["2017MNRAS.465.2936M", "1603.02702"]
bibcode: "2017MNRAS.465.2936M"
arxiv: "1603.02702"
doi: "10.1093/mnras/stw2792"
year: 2017
first_author: "McCarthy, Ian G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.465.2936M"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.465.2936M"
    title: "The BAHAMAS project: calibrated hydrodynamical simulations for large-scale structure cosmology"
    author: "human:mccarthy"
    last_modified: "2017-01-01T00:00:00Z"
---

# McCarthy (2017): The BAHAMAS project: calibrated hydrodynamical simulations for large-scale structure cosmology

## Summary

The BAHAMAS (BAryons and HAloes of MAssive Systems) project constructs a suite of large-volume ($400~\mathrm{Mpc}/h$ on a side, $2\times 1024^3$ particles) cosmological smoothed particle hydrodynamics simulations designed to aid the cosmological interpretation of large-scale structure (LSS) probes such as cluster counts, cosmic shear, and the thermal Sunyaev-Zel'dovich (SZ) effect.[^raw] Because energetic feedback from star formation and active galactic nuclei (AGN) expels gas from haloes and induces a gravitational back-reaction on the dark matter distribution, subgrid feedback models must be explicitly calibrated so that the total baryon fraction and observable–mass mappings are realistic.[^raw]

Building on the OWLS and cosmo-OWLS projects using a modified TreePM-SPH `GADGET-3` code, BAHAMAS calibrates constant stellar and AGN feedback parameters to match three local observables: the $z=0$ galaxy stellar mass function over $\log_{10}[M_*/\mathrm{M}_\odot] = 10.0\text{--}12.0$, the hot gas mass fraction–halo mass relation of groups and clusters over $\log_{10}[M_{500}/\mathrm{M}_\odot] = 13.0\text{--}15.0$, and the amplitude of the $z=0$ black hole mass–stellar mass relation.[^raw] Specifically, the stellar wind velocity ($v_w$) is tuned for low-mass galaxies, the heated gas mass ($n_{\mathrm{heat}}$) for the knee of the stellar mass function, and the AGN heating temperature ($\Delta T_{\mathrm{heat}}$) for the intracluster gas fraction.[^raw]

Without calibrating on any additional observables, BAHAMAS reproduces a wide range of independent measurements across galaxies, groups, and clusters, including central and satellite stellar mass fractions, satellite dynamics, local stellar mass clustering, X-ray and SZ scaling relations, radial density and pressure profiles, and stacked SZ/weak-lensing signals for locally brightest galaxies.[^raw]

## Key Claims & Measurements

- **Simulation volume and mass resolution:** Production runs evolve $2\times 1024^3$ particles in $400~\mathrm{Mpc}/h$ periodic boxes from $z=127$ with a gravitational softening of $4~\mathrm{kpc}/h$ (physical below $z=3$, comoving above).[^raw] Dark matter and initial baryon particle masses are $\approx 3.85 \times 10^9~h^{-1}~\mathrm{M}_\odot$ and $\approx 7.66 \times 10^8~h^{-1}~\mathrm{M}_\odot$ for the WMAP 9-year cosmology ($\{\Omega_m, \Omega_b, \Omega_\Lambda, \sigma_8, n_s, h\} = \{0.2793, 0.0463, 0.7207, 0.821, 0.972, 0.700\}$), and $\approx 4.45 \times 10^9~h^{-1}~\mathrm{M}_\odot$ and $\approx 8.12 \times 10^8~h^{-1}~\mathrm{M}_\odot$ for the Planck 2013 cosmology ($\{0.3175, 0.0490, 0.6825, 0.834, 0.9624, 0.6711\}$).[^raw]
- **Calibration targets:** The subgrid model is calibrated to reproduce the present-day galaxy stellar mass function over $\log_{10}[M_*/\mathrm{M}_\odot] = 10.0\text{--}12.0$, the hot gas mass fractions of local groups and clusters over $\log_{10}[M_{500}/\mathrm{M}_\odot] = 13.0\text{--}15.0$, and the $z=0$ black hole mass–stellar mass relation ($\epsilon_r = 0.1$, $\epsilon_f = 0.15$).[^raw]
- **Stellar mass–halo mass scatter and hydrostatic bias:** Comparison with stacked mean SZ flux–stellar mass and SZ flux–halo mass relations for SDSS locally brightest galaxies indicates a realistic scatter in the stellar mass–halo mass relation ($0.24~\mathrm{dex}$ median) and a median hydrostatic mass bias of $\approx 20\%$.[^raw]
- **Satellite dynamics and stellar clustering:** The simulations recover satellite galaxy velocity dispersions from maxBCG, showing a negative velocity bias relative to dark matter, and reproduce the local SDSS stellar mass autocorrelation function on scales $> 1~\mathrm{Mpc}$.[^raw]
- **X-ray and SZ scalings and profiles:** Virtual X-ray observations match observed $L_X$–$M$ and $Y_X$–$M$ scalings, integrated SZ flux–halo mass relations, and radial density and pressure profiles (underestimating inner group pressure/temperature only slightly, by $\lesssim 0.15~\mathrm{dex}$).[^raw] Stacked mean X-ray luminosity relations match the slope of recent observations with a slight amplitude offset of $\approx 0.3~\mathrm{dex}$ not seen in individual systems.[^raw]
- **High-redshift and quasar evolution:** BAHAMAS reproduces the integrated cosmic stellar mass density and the $z \lesssim 1$ bolometric quasar luminosity function, though it overpredicts $M_* \sim 10^{10}~\mathrm{M}_\odot$ galaxies at $z \gtrsim 0.5$, overpredicts star formation rates at $z \lesssim 0.5$, and underpredicts the quasar luminosity function knee at $z \approx 1\text{--}2$.[^raw]

## Key Equations & Formalism

- **Effective ISM equation of state** for gas exceeding the star formation density threshold $n_H^* = 0.1~\mathrm{cm}^{-3}$:
  $$P \propto \rho^{4/3}$$
  where $P$ is gas pressure and $\rho$ is gas density.[^raw]
- **Constant-energy stellar feedback wind scaling** relating wind mass-loading factor $\eta_w$ and wind velocity $v_w$ (fiducial OWLS values $\eta_w = 2$, $v_w = 600~\mathrm{km/s}$):
  $$\eta_w v_w^2 = \mathrm{constant}$$
  where changing $v_w$ at fixed energy alters halo escape and gas re-accretion.[^raw]
- **AGN feedback coupling efficiency** controlling black hole self-regulation and mass normalization:
  $$\epsilon \equiv \epsilon_r \epsilon_f$$
  where $\epsilon_r = 0.1$ is the radiative efficiency and $\epsilon_f = 0.15$ is the fraction of radiated energy coupled to $n_{\mathrm{heat}}$ neighbouring gas particles heated by $\Delta T_{\mathrm{heat}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Spherical overdensity halo mass within $500\rho_{\mathrm{crit}}$ | $\mathrm{M}_\odot$ |
| $M_{200}$ | Spherical overdensity halo mass within $200\rho_{\mathrm{crit}}$ | $\mathrm{M}_\odot$ |
| $M_*$ | Galaxy stellar mass | $\mathrm{M}_\odot$ |
| $n_H^*$ | Star formation hydrogen number density threshold ($0.1~\mathrm{cm}^{-3}$) | $\mathrm{cm}^{-3}$ |
| $\eta_w$ | Stellar feedback wind mass-loading factor | dimensionless |
| $v_w$ | Stellar feedback wind velocity | $\mathrm{km/s}$ |
| $\Delta T_{\mathrm{heat}}$ | AGN feedback gas heating temperature increment | $\mathrm{K}$ |
| $n_{\mathrm{heat}}$ | Number of gas particles heated per AGN feedback event | dimensionless |
| $\epsilon_r$ | Black hole radiative efficiency ($0.1$) | dimensionless |
| $\epsilon_f$ | Fraction of AGN radiative energy coupled to gas ($0.15$) | dimensionless |
| $\alpha, \beta$ | Density-dependent Bondi accretion boost factor and power-law exponent ($\beta=2$) | dimensionless |
| $Y_X$ | X-ray analogue of integrated SZ Compton parameter | $\mathrm{M}_\odot\,\mathrm{keV}$ |

## Data, Mocks & Tools Used

- [BAHAMAS](../entities/bahamas.md) — $400~\mathrm{Mpc}/h$, $2\times 1024^3$ calibrated hydrodynamical simulation suite introduced in this paper.[^raw]
- [OWLS](../entities/owls.md) — Predecessor simulation suite (and cosmo-OWLS) providing the base subgrid physics modules and parameter exploration.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver (April 2014 version) used to compute transfer functions for initial conditions at $z=127$.[^raw]
- [WMAP](../entities/wmap.md) — 9-year cosmological parameters used for the primary production runs.[^raw]
- [Planck](../entities/planck.md) — 2013 cosmological parameters used for the secondary production runs and stacked SZ comparisons.[^raw]
- [SDSS](../entities/sdss.md) — Local stellar mass autocorrelation function and locally brightest galaxy (LBG) samples.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster sample used to compare satellite galaxy velocity dispersions.[^raw]

## Entities Mentioned

- [BAHAMAS](../entities/bahamas.md) — Primary simulation suite presented and calibrated.[^raw]
- [OWLS](../entities/owls.md) — Parent simulation project (including cosmo-OWLS) whose subgrid prescriptions are inherited.[^raw]
- [EAGLE](../entities/eagle.md) — Referenced as a contemporary simulation program employing explicit feedback calibration.[^raw]
- [CAMB](../entities/camb.md) — Transfer function code for initial condition generation.[^raw]
- [WMAP](../entities/wmap.md) — Source of the primary 9-year $\Lambda$CDM parameter set.[^raw]
- [Planck](../entities/planck.md) — Source of the 2013 $\Lambda$CDM parameter set and SZ/CMB tension context.[^raw]
- [SDSS](../entities/sdss.md) — Observational benchmark for stellar mass clustering and LBG stacking.[^raw]
- [maxBCG](../entities/maxbcg.md) — Observational benchmark for satellite galaxy velocity dispersion vs. halo mass.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Calibration of stellar and AGN feedback to capture gas expulsion and dark matter back-reaction.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for mitigating baryonic systematics in cluster counts, SZ, and lensing tests.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Comparison of X-ray hydrostatic and weak-lensing halo masses yields a median bias of $\approx 20\%$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Comparison of central and satellite stellar mass fractions against HOD-inferred decompositions.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Primary calibration target at $z=0$ over $\log_{10}[M_*/\mathrm{M}_\odot] = 10.0\text{--}12.0$ and tested at higher redshifts.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Included in integrated stellar mass fractions of groups and clusters.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Key LSS probe sensitive to baryonic back-reaction on the non-linear matter power spectrum.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — LSS probe noted in the motivation and future-application discussion.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — LSS probe noted as a target for future BAHAMAS predictions.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Motivation from reported tensions between Planck CMB and low-redshift LSS probes.[^raw]

## Limitations & Caveats

- **Resolution floor:** The large $400~\mathrm{Mpc}/h$ box size limits particle mass resolution, so the model does not resolve or attempt to match galaxies below $M_* < 10^{10}~\mathrm{M}_\odot$, and BH seeds are only injected into FoF haloes with $\ge 100$ DM particles ($\sim 5\times 10^{11}~\mathrm{M}_\odot$).[^raw]
- **Subgrid non-uniqueness:** Constant feedback parameters are not claimed to be a unique solution, and the stellar and hot gas calibrations are largely decoupled.[^raw]
- **High-redshift and low-$z$ SFR discrepancies:** The simulations overpredict $M_* \sim 10^{10}~\mathrm{M}_\odot$ galaxy abundances at $z \gtrsim 0.5$, overpredict star formation rates at $z \lesssim 0.5$, underpredict peak SFR at $z \approx 2\text{--}4$, and underpredict the knee of the bolometric quasar luminosity function at $z \approx 1\text{--}2$.[^raw]
- **Inner group profiles and stacked X-ray offset:** Pressure and temperature in the inner regions of galaxy groups are slightly underestimated ($\lesssim 0.15~\mathrm{dex}$), and stacked X-ray luminosities show an $\approx 0.3~\mathrm{dex}$ amplitude offset relative to Anderson et al. (2015) and Wang et al. (2016).[^raw]

## Key Figures

- `GSMF_tuned.eps` — Calibrated $z=0$ galaxy stellar mass function compared with observations.[^raw]
- `GSMF_tuned_evol.eps` — Evolution of the calibrated galaxy stellar mass function across redshift.[^raw]
- `GSMF_cosmoOWLS_Planck.eps` — Comparison of galaxy stellar mass functions for cosmo-OWLS and Planck cosmology runs.[^raw]
- `GSMF_aperture_new.eps` — Sensitivity of the galaxy stellar mass function to stellar mass aperture definitions.[^raw]
- `GSMF_vary_windspeed.eps` — Effect of varying stellar feedback wind velocity $v_w$ on the galaxy stellar mass function.[^raw]
- `GSMF_v300_vary_Theat.eps` — Effect of varying AGN heating temperature $\Delta T_{\mathrm{heat}}$ on the galaxy stellar mass function.[^raw]
- `GSMF_v300_vary_nheat.eps` — Effect of varying the number of AGN-heated particles $n_{\mathrm{heat}}$ on the galaxy stellar mass function.[^raw]
- `GSMF_v300_vary_acc.eps` — Effect of varying the Bondi accretion boost factor $\alpha$ on the galaxy stellar mass function.[^raw]
- `GSMF_v300_vary_bh.eps` — Effect of varying the minimum halo mass for black hole seeding on the galaxy stellar mass function.[^raw]
- `GSMF_v300_vary_eps.eps` — Effect of varying the AGN feedback efficiency $\epsilon_f$ on the galaxy stellar mass function.[^raw]
- `Lx_M500_tuned.eps` — X-ray luminosity–halo mass ($L_X$–$M_{500}$) scaling relation for calibrated runs.[^raw]
- `Lx_Tx_tuned.eps` — X-ray luminosity–temperature ($L_X$–$T_X$) scaling relation for calibrated runs.[^raw]
- `Lx_M500_stacked_tuned.eps` — Stacked mean X-ray luminosity–halo mass relation compared to LBG stacking observations.[^raw]
- `Lx_Mstar_stacked_tuned.eps` — Stacked mean X-ray luminosity–stellar mass relation compared to LBG stacking observations.[^raw]
- `MBH_Mstar_tuned.eps` — Calibrated $z=0$ black hole mass–stellar mass relation.[^raw]

[^raw]: McCarthy, Ian G. (2017). "The BAHAMAS project: calibrated hydrodynamical simulations for large-scale structure cosmology." 2017MNRAS.465.2936M.
