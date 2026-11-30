---
type: Source
title: "FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning"
description: "Gaussian process emulators trained on 32-simulation Latin hypercubes calibrate the stellar and AGN feedback subgrid parameters of the FLAMINGO cosmological hydrodynamical simulations across three resolutions against the galaxy stellar mass function and cluster gas fractions while fitting for observational biases."
tags: ["simulations", "baryonic-feedback", "cluster-cosmology"]
aliases: ["2023MNRAS.526.6103K", "2306.05492"]
bibcode: "2023MNRAS.526.6103K"
arxiv: "2306.05492"
doi: "10.48550/arXiv.2306.05492"
year: 2023
first_author: "Kugel, Roi"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.526.6103K"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.526.6103K"
    title: "FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning"
    author: "human:kugel"
    last_modified: "2023-01-01T00:00:00Z"
---

# Kugel (2023): FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning

## Summary
This paper presents the machine-learning calibration strategy for the stellar and active galactic nuclei (AGN) feedback subgrid models of the FLAMINGO cosmological hydrodynamical simulation suite, run with the open-source SWIFT N-body and SPHENIX smoothed particle hydrodynamics (SPH) code.[^raw] Rather than tuning subgrid parameters by hand as in previous projects, the authors train Gaussian process emulators on Latin hypercubes of 32 smaller-volume simulations at each of three numerical resolutions spanning a factor of 64 in particle mass—low [m10] in $(400~\mathrm{cMpc})^3$, intermediate [m9] in $(200~\mathrm{cMpc})^3$, and high [m8] in $(100~\mathrm{cMpc})^3$—as well as an additional 32-run hypercube for a kinetic jet AGN feedback implementation at intermediate resolution.[^raw]

Using Markov Chain Monte Carlo (MCMC) sampling, the emulators are fit simultaneously to the observed low-redshift galaxy stellar mass function (SMF) from GAMA and a compilation of X-ray and weak-lensing group and cluster gas fractions ($f_{\mathrm{gas}}$), while explicitly modelling potential observational and simulation-originated biases including stellar mass bias, X-ray hydrostatic equilibrium mass bias ($b_{\mathrm{HSE}}$), cosmic variance, and Eddington bias.[^raw] The calibrated models recover the observed SMF and cluster gas fractions across all three resolutions within their respective resolved mass ranges, and the emulator framework is further used to define feedback variations calibrated to systematically shifted datasets (such as $f_{\mathrm{gas}} - 4\sigma$) rather than arbitrary subgrid parameter values.[^raw]

## Key Claims & Measurements
- The simulations adopt the DES Y3 '3x2pt + all' cosmology ($\Omega_{\mathrm{m}} = 0.306$, $\Omega_{\mathrm{b}} = 0.0486$, $\sigma_8 = 0.807$, $H_0 = 68.1$, $n_s = 0.967$) with a minimal neutrino mass of $0.06~\mathrm{eV}$.[^raw]
- The three FLAMINGO resolutions span a factor of 64 in particle mass, each calibrated using a 32-run Latin hypercube with $N = 2 \times 360^3$ particles: Low [m10] ($L = 400~\mathrm{cMpc}$, $m_{\mathrm{g}} = 8.56 \times 10^9~\mathrm{M}_\odot$, $m_{\mathrm{DM}} = 4.52 \times 10^{10}~\mathrm{M}_\odot$, $\epsilon_{\mathrm{com}} = 44.6~\mathrm{ckpc}$, $\epsilon_{\mathrm{prop}} = 11.40~\mathrm{pkpc}$), Intermediate [m9] ($L = 200~\mathrm{cMpc}$, $m_{\mathrm{g}} = 1.07 \times 10^9~\mathrm{M}_\odot$, $m_{\mathrm{DM}} = 5.65 \times 10^9~\mathrm{M}_\odot$, $\epsilon_{\mathrm{com}} = 22.3~\mathrm{ckpc}$, $\epsilon_{\mathrm{prop}} = 5.70~\mathrm{pkpc}$), and High [m8] ($L = 100~\mathrm{cMpc}$, $m_{\mathrm{g}} = 1.34 \times 10^8~\mathrm{M}_\odot$, $m_{\mathrm{DM}} = 7.06 \times 10^8~\mathrm{M}_\odot$, $\epsilon_{\mathrm{com}} = 11.2~\mathrm{ckpc}$, $\epsilon_{\mathrm{prop}} = 2.85~\mathrm{pkpc}$).[^raw]
- The fiducial intermediate-resolution FLAMINGO production volume is $(2.8~\mathrm{Gpc})^3$ (more than two orders of magnitude larger in volume than BAHAMAS), complemented by $(1~\mathrm{Gpc})^3$ feedback and cosmology variation runs.[^raw]
- High-resolution [m8] best-fitting (maximum likelihood) and posterior median subgrid parameters (priors: $f_{\mathrm{SN}} \in [0.2, 0.9]$, $\Delta v_{\mathrm{SN}} \in [80, 400]$, $\log_{10}\Delta T_{\mathrm{AGN}} \in [7.7, 8.9]$, $\beta_{\mathrm{BH}} \in [0.0, 0.9]$) are $f_{\mathrm{SN}} = 0.524$ ($0.56^{+0.15}_{-0.12}$), $\Delta v_{\mathrm{SN}} = 259$ ($169^{+87}_{-65}$), $\log_{10}\Delta T_{\mathrm{AGN}} = 8.07$ ($8.03^{+0.13}_{-0.14}$), and $\beta_{\mathrm{BH}} = 0.038$ ($0.23^{+0.20}_{-0.15}$).[^raw]
- Intermediate-resolution [m9] best-fitting and posterior median subgrid parameters (priors: $f_{\mathrm{SN}} \in [0, 0.5]$, $\Delta v_{\mathrm{SN}} \in [200, 800]$, $\log_{10}\Delta T_{\mathrm{AGN}} \in [7.5, 8.5]$, $\beta_{\mathrm{BH}} \in [0.1, 0.9]$) are $f_{\mathrm{SN}} = 0.238$ ($0.20^{+0.11}_{-0.09}$), $\Delta v_{\mathrm{SN}} = 562$ ($479^{+167}_{-197}$), $\log_{10}\Delta T_{\mathrm{AGN}} = 7.95$ ($7.84^{+0.18}_{-0.20}$), and $\beta_{\mathrm{BH}} = 0.514$ ($0.55^{+0.15}_{-0.16}$).[^raw]
- Low-resolution [m10] simulations omit stellar feedback and yield best-fitting and posterior median parameters (priors: $\log_{10}\Delta T_{\mathrm{AGN}} \in [7, 9.5]$, $\beta_{\mathrm{BH}} \in [0, 3]$) of $\log_{10}\Delta T_{\mathrm{AGN}} = 8.29$ ($8.26^{+0.15}_{-0.15}$) and $\beta_{\mathrm{BH}} = 0.373$ ($0.50^{+0.17}_{-0.16}$).[^raw]
- Jointly fitting observational biases at intermediate resolution yields a hydrostatic equilibrium mass bias of $b_{\mathrm{HSE}} = 0.743$ and negligible values for stellar mass bias and cosmic variance error.[^raw]
- Compared to thermal AGN feedback calibrated to the same data, kinetic jet AGN feedback models fit the knee of the SMF slightly better around $M_* \approx 10^{10.7}~\mathrm{M}_\odot$ and predict higher gas fractions in galaxy groups ($M_{500c} \sim 10^{13}~\mathrm{M}_\odot$).[^raw]

## Key Equations & Formalism
- ISM pressure-density temperature floor for gas with hydrogen number density $n_{\mathrm{H}} > 10^{-4}~\mathrm{cm}^{-3}$ and overdensity $> 100$:
  $$P / k_{\mathrm{B}} = 800~\mathrm{K}~\left(\frac{n_{\mathrm{H}}}{10^{-4}~\mathrm{cm}^{-3}}\right)^{4/3}$$
  where $k_{\mathrm{B}}$ is the Boltzmann constant.[^raw]
- Stochastic star formation rate per gas particle (reproducing the Kennicutt-Schmidt relation):
  $$\dot m_* = m_{\mathrm{g}} A (1~\mathrm{M}_\odot\,\mathrm{pc}^{-2})^{-n} \left(\frac{\gamma}{G} f_{\mathrm{g}} P\right)^{(n-1)/2}$$
  where $m_{\mathrm{g}}$ is the gas particle mass, $\gamma = 5/3$ is the adiabatic index, $G$ is the gravitational constant, $f_{\mathrm{g}} = 1$ is the assumed gas fraction, $A = 1.515 \times 10^{-4}~\mathrm{M}_\odot\,\mathrm{yr}^{-1}\,\mathrm{pc}^{-2}$, and $n = 1.4$.[^raw]
- Probabilistic kinetic stellar feedback kick probability per SPH neighbour:
  $$p_{\mathrm{kick}}(f_{\mathrm{SN}}, \Delta v_{\mathrm{SN}}, m_{\mathrm{ngb}}, t, \Delta t) = 2 \frac{f_{\mathrm{SN}} \Delta E_{\mathrm{SNII}}(t, \Delta t)}{m_{\mathrm{ngb}} \Delta v_{\mathrm{SN}}^2}$$
  where $f_{\mathrm{SN}}$ is the stellar feedback coupling efficiency, $\Delta v_{\mathrm{SN}}$ is the target kick velocity, $\Delta E_{\mathrm{SNII}}(t, \Delta t)$ is the core-collapse supernova energy released by a star particle of age $t$ over time step $\Delta t$, and $m_{\mathrm{ngb}}$ is the total gas mass in the star particle's SPH kernel.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m_{\mathrm{g}}$ | Initial baryonic (gas) particle mass | $\mathrm{M}_\odot$ |
| $m_{\mathrm{DM}}$ | Dark matter particle mass | $\mathrm{M}_\odot$ |
| $\epsilon_{\mathrm{com}}$ | Comoving gravitational softening length | $\mathrm{ckpc}$ |
| $\epsilon_{\mathrm{prop}}$ | Maximum physical gravitational softening length | $\mathrm{pkpc}$ |
| $R_{500c}$ | Radius enclosing mean density $500\rho_{\mathrm{crit}}$ | physical or comoving length |
| $M_{500c}$ | Total mass enclosed within $R_{500c}$ | $\mathrm{M}_\odot$ |
| $f_{\mathrm{gas}}$ | Group and cluster gas mass fraction | dimensionless |
| $f_{\mathrm{SN}}$ | Stellar feedback coupling efficiency | dimensionless |
| $\Delta v_{\mathrm{SN}}$ | Target stellar feedback kick velocity | velocity |
| $\Delta T_{\mathrm{AGN}}$ | AGN thermal feedback heating temperature | $\mathrm{K}$ (sampled as $\log_{10}\Delta T_{\mathrm{AGN}}$) |
| $\beta_{\mathrm{BH}}$ | Black hole subgrid parameter | dimensionless |
| $b_{\mathrm{HSE}}$ | Hydrostatic equilibrium X-ray mass bias | dimensionless |
| $\dot{m}_*$ | Gas particle star formation rate | $\mathrm{M}_\odot\,\mathrm{yr}^{-1}$ |

## Data, Mocks & Tools Used
- [FLAMINGO](../entities/flamingo.md) — cosmological hydrodynamical simulation suite calibrated in this work.[^raw]
- [GAMA](../entities/gama.md) — source of the low-redshift galaxy stellar mass function calibration dataset.[^raw]
- [DES Y3](../entities/des-y3.md) — source of the fiducial '3x2pt + all' cosmological parameters.[^raw]
- [SWIFT](../entities/swift.md) — open-source N-body gravity and SPHENIX SPH code (v0.9.0) used to run all simulations.[^raw]
- **swift-emulator** (`entities/swift-emulator`, candidate) — public Gaussian process emulation framework used to build and evaluate the emulators.[^raw]
- [monofonIC](../entities/monofonic.md) — initial conditions generator modified for massive neutrinos.[^raw]
- **CLOUDY** (`entities/cloudy`, candidate) — photo-ionization code used to compute the radiative cooling tables.[^raw]

## Entities Mentioned
- [FLAMINGO](../entities/flamingo.md) — target simulation suite calibrated across low, intermediate, and high resolutions.[^raw]
- [BAHAMAS](../entities/bahamas.md) — predecessor simulation suite whose resolution and calibration strategy FLAMINGO extends.[^raw]
- [OWLS](../entities/owls.md) — foundational subgrid physics project (including Cosmo-OWLS) on which FLAMINGO builds.[^raw]
- [EAGLE](../entities/eagle.md) — galaxy formation simulation suite sharing subgrid heritage and Type Ia supernova rate prescriptions.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — cosmological hydrodynamical simulation suite cited for comparison.[^raw]
- [Magneticum](../entities/magneticum.md) — cosmological hydrodynamical simulation suite cited for comparison.[^raw]
- [GAMA](../entities/gama.md) — spectroscopic galaxy survey providing the SMF calibration target.[^raw]
- [DES Y3](../entities/des-y3.md) — weak-lensing and clustering survey providing the fiducial cosmology.[^raw]
- [Planck](../entities/planck.md) — CMB experiment cited in the concordance $\Lambda$CDM context.[^raw]
- [BOSS](../entities/boss.md) — BAO survey cited in the concordance $\Lambda$CDM context.[^raw]
- [KiDS](../entities/kids.md) — weak-lensing survey cited regarding late-time $\sigma_8$ tensions.[^raw]
- [Euclid](../entities/euclid.md) — next-generation survey motivating per-cent-level baryonic effect modeling.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — next-generation survey motivating per-cent-level baryonic effect modeling.[^raw]
- [SIMBA](../entities/simba.md) — cosmological hydrodynamical simulation suite cited for comparison.[^raw]
- [Horizon-AGN](../entities/horizon-agn.md) — cosmological hydrodynamical simulation suite cited for comparison.[^raw]
- [MillenniumTNG](../entities/millenniumtng.md) — cosmological hydrodynamical simulation suite cited for comparison.[^raw]
- **CAMELS** (`entities/camels`, candidate) — $(25~\mathrm{Mpc})^3$ hydrodynamical simulation suite cited for prior ML calibration.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — calibrating stellar and AGN (thermal and kinetic jet) feedback subgrid models and bounding baryonic effects on large-scale structure.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — primary low-redshift calibration target used to constrain galaxy formation and clustering.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — observational bias parameter $b_{\mathrm{HSE}} = 0.743$ jointly fitted when calibrating against X-ray cluster gas fractions.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — scientific application requiring realistic cluster gas fractions and calibrated feedback variations.[^raw]
- [Halo Model](../concepts/halo-model.md) — analytic approach to baryonic effects contrasted with full hydrodynamical simulations.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — late-time $\sigma_8$ tension motivating accurate baryonic feedback modeling.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — concordance $\Lambda$CDM probe cited alongside CMB and weak lensing.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior sampling of subgrid parameters and observational biases via Gaussian process emulators.[^raw]

## Limitations & Caveats
- Calibration emulators are trained on smaller-volume $(100\text{--}400~\mathrm{cMpc})^3$ Latin hypercubes rather than the full $(2.8~\mathrm{Gpc})^3$ production box, and the fitted mass ranges are restricted by resolution and box-size limits.[^raw]
- Observational bias parameters are fitted only during the intermediate-resolution [m9] calibration and then held fixed at their best-fitting values for the low- and high-resolution calibrations.[^raw]
- Low-resolution [m10] simulations omit stellar feedback entirely and require relaxed star formation density and temperature thresholds ($n_{\mathrm{H}} > 10^{-3}~\mathrm{cm}^{-3}$, $T < 10^5~\mathrm{K}$) to form sufficient stars.[^raw]
- Intermediate-resolution [m9] thermal-feedback runs contained a bug preventing star formation in zero-metallicity gas below $n_{\mathrm{H}} = 10~\mathrm{cm}^{-3}$, reducing star formation in the lowest-mass galaxies below the fitted mass range (subsequently fixed in the jet runs).[^raw]
- Subgrid parameters exhibiting major degeneracies were excluded from the calibrated parameter space by construction, and observational gas fraction data are absent at group scales ($M_{500c} \sim 10^{13}~\mathrm{M}_\odot$) where thermal and jet AGN models diverge.[^raw]

## Key Figures
- `Data_compilation.pdf` — compilation of the observational GAMA SMF and X-ray/weak-lensing cluster gas fraction calibration data.[^raw]
- `Latin_hypercube.pdf` — subgrid parameter sampling across the 32-simulation Latin hypercube.[^raw]
- `Emulator_accuracy.pdf` — accuracy of the Gaussian process emulators relative to the observational constraints.[^raw]
- `Parameter_sweeps.pdf` — parameter sweeps showing the continuous response of the emulated observables to individual subgrid parameters.[^raw]
- `Posteriors.pdf` — MCMC posterior distributions for subgrid parameters and observational biases at intermediate resolution.[^raw]
- `Highres_posterior.pdf` — MCMC posterior distributions for the high-resolution [m8] subgrid parameters.[^raw]
- `lowres_posterior.pdf` — MCMC posterior distributions for the low-resolution [m10] subgrid parameters.[^raw]
- `Fiducial_models.pdf` — comparison of the best-fitting fiducial models across all three resolutions against the calibration data.[^raw]
- `AGN_variations.pdf` — comparison of shifted-data feedback variations and kinetic jet AGN models against the fiducial thermal AGN model.[^raw]
- `Diff_apertures.pdf` — comparison of simulated galaxy stellar mass function measurements across different apertures.[^raw]

[^raw]: Kugel, Roi (2023). "FLAMINGO: calibrating large cosmological hydrodynamical simulations with machine learning." 2023MNRAS.526.6103K.
