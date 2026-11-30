---
type: Source
title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
description: "Introduces the Virgo Consortium's FLAMINGO suite of large-volume cosmological hydrodynamical simulations calibrated via machine learning to the low-redshift galaxy stellar mass function and cluster gas fractions."
tags: ["cosmology", "hydrodynamical-simulations", "galaxy-clusters"]
aliases: ["2023MNRAS.526.4978S", "2306.04024"]
bibcode: "2023MNRAS.526.4978S"
arxiv: "2306.04024"
doi: "10.1093/mnras/stad2419"
year: 2023
first_author: "Schaye, Joop"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.526.4978S"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.526.4978S"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye"
    last_modified: "2023-01-01T00:00:00Z"
---

# Schaye (2023): The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys

## Summary
The FLAMINGO (Full-hydro Large-scale structure simulations with All-sky Mapping for the Interpretation of Next Generation Observations) project is a suite of large-volume cosmological hydrodynamical simulations from the Virgo Consortium designed for large-scale structure (LSS) and galaxy cluster cosmology.[^raw] Run with the open-source SWIFT gravity and hydrodynamics solver, the suite uses 3-fluid initial conditions for cold dark matter (CDM), baryons, and massive neutrinos (modeled with the $\delta f$ particle method to reduce shot noise), and produces on-the-fly full-sky lightcones and HEALPix maps for gravitational lensing, X-ray emission, the thermal and kinematic Sunyaev-Zel'dovich effects (SZE), and dispersion measures for up to eight observers.[^raw]

Rather than tuning subgrid parameters by trial and error, FLAMINGO calibrates its stellar and active galactic nuclei (AGN) feedback prescriptions separately at each of three mass resolutions using Gaussian process emulators (`swift-emulator`) against the observed $z=0$ galaxy stellar mass function (SMF), $z \approx 0.1$–$0.3$ cluster gas fractions, and the $z=0$ black hole mass–stellar mass relation, while accounting for observational biases and random stellar mass errors.[^raw] This observable-based calibration allows the suite to include 12 model variations in $(1~\mathrm{Gpc})^3$ volumes at intermediate resolution: 8 astrophysics variations at fixed fiducial DES Y3 cosmology (shifting the target cluster gas fractions, shifting the SMF, or switching from thermal to jet-like AGN feedback) and 4 cosmology variations at fixed calibration data (Planck cosmologies with $\sum m_\nu c^2 = 0.06~\mathrm{eV}$ and $0.24~\mathrm{eV}$, plus a low-$S_8$ model).[^raw]

Across its converged mass and scale ranges, the fiducial FLAMINGO simulations reproduce the calibration data, the cosmic star formation history, low-redshift cluster X-ray and SZE scaling relations, and the cross-correlation between thermal SZE and CMB lensing.[^raw] By comparing the hydrodynamical runs against matched dark-matter-only (DMO) simulations, the authors show that baryonic feedback suppresses both the halo mass function (HMF) and the matter power spectrum by up to $\approx 20$ per cent, with the degree of suppression tightly linked to the baryon fraction in galaxy clusters.[^raw]

## Key Claims & Measurements
- **Flagship simulation scales:** The two most demanding runs have box sizes of $2.8~\mathrm{Gpc}$ (intermediate `m9` resolution, baryonic particle mass $1 \times 10^9~M_\odot$) and $1.0~\mathrm{Gpc}$ (high `m8` resolution, baryonic particle mass $1 \times 10^8~M_\odot$); the $2.8~\mathrm{Gpc}$ run (`L2p8_m9`) follows $3 \times 10^{11}$ particles to $z=0$.[^raw]
- **Cluster sample statistics:** At $z=0$, `L2p8_m9` contains $4.1 \times 10^6$, $3.4 \times 10^5$, and $4.6 \times 10^3$ haloes with $M_{\mathrm{200m}} > 10^{13}$, $10^{14}$, and $10^{15}~M_\odot$, respectively (with the most massive halo at $M_{\mathrm{200m}} = 6.7 \times 10^{15}~M_\odot$), and $4.7 \times 10^4$ and $1.4 \times 10^3$ haloes with $M_{\mathrm{200m}} > 10^{14}~M_\odot$ at $z=1$ and $z=2$.[^raw]
- **Calibration convergence limits:** The fiducial models reproduce the $z=0$ SMF down to $\log_{10}(M_*/M_\odot) = 8.7$, $9.9$, and $11.2$ for the `m8`, `m9`, and `m10` resolutions, respectively (excluding $M_* > 10^{11.5}~M_\odot$ during calibration due to aperture and intracluster light sensitivity).[^raw]
- **Model variations:** At `m9` resolution in $(1~\mathrm{Gpc})^3$ boxes, 8 astrophysics variations shift cluster gas fractions by $+2\sigma$, $-2\sigma$, $-4\sigma$, and $-8\sigma$, shift stellar masses down by $0.14~\mathrm{dex}$, vary both simultaneously, or use jet-like AGN feedback (calibrated to fiducial and $-4\sigma$ gas fractions); 4 cosmology variations test Planck 2020 ($\sum m_\nu c^2 = 0.06$ and $0.24~\mathrm{eV}$) and a low-$S_8$ LSS cosmology.[^raw]
- **Halo mass function suppression:** Relative to DMO simulations at $z=0$, baryonic effects reduce the HMF by $\approx 20$ per cent at $M_{\mathrm{200m}} \sim 10^{13}~M_\odot$ and by $< 5$ per cent at $M_{\mathrm{200m}} \sim 10^{15}~M_\odot$ for fiducial gas fractions; observational uncertainty on cluster gas fractions translates into a $\sim 10$ per cent HMF uncertainty at $10^{14}~M_\odot$.[^raw]
- **Matter power spectrum suppression:** At $z=0$, baryonic redistribution suppresses the matter power spectrum for $1 \lesssim k \lesssim 10~h~\mathrm{Mpc}^{-1}$—exceeding $10$ per cent (and up to $\approx 20$ per cent) at $k \sim 10~h~\mathrm{Mpc}^{-1}$ and remaining $> 1$ per cent down to $k = 1~h~\mathrm{Mpc}^{-1}$—while boosting power at $k \gtrsim 10^2~h~\mathrm{Mpc}^{-1}$ due to stars.[^raw]
- **Baryon-fraction link:** All FLAMINGO runs follow the van Daalen et al. (2020) relation between the power spectrum suppression at $k = 1~h~\mathrm{Mpc}^{-1}$ and the mean baryon fraction in haloes of mass $M_{\mathrm{500c}} = 10^{14}~M_\odot$.[^raw]

## Key Equations & Formalism
- **Structure-growth clumpiness parameter ($S_8$):**
  $$S_8 \equiv \sigma_8 (\Omega_{\mathrm{m}})^{0.5}$$
  where $\sigma_8$ is the linear matter density fluctuation amplitude on $8~h^{-1}\mathrm{Mpc}$ scales and $\Omega_{\mathrm{m}}$ is the total matter density parameter (with Planck CMB giving $S_8 = 0.83 \pm 0.01$ and low-$z$ LSS probes giving $S_8 = 0.77 \pm 0.02$).[^raw]
- **Dark energy equation of state:**
  $$P = w \rho c^2$$
  where $P$ is pressure, $\rho$ is energy density, $c$ is the speed of light, and $w = -1$ for a cosmological constant in standard $\Lambda$CDM.[^raw]
- **Sum of neutrino masses:**
  $$\sum m_\nu c^2 = 0.06~\mathrm{eV}$$
  representing the fiducial minimum allowed summed neutrino mass (one massive and two massless species), contrasted with $\sum m_\nu c^2 = 0.24~\mathrm{eV}$ in massive-neutrino cosmology variations.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Matter clustering amplitude $\sigma_8 (\Omega_{\mathrm{m}})^{0.5}$ | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude at $8~h^{-1}\mathrm{Mpc}$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Total matter density parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km~s^{-1}~Mpc^{-1}}$ |
| $w$ | Dark energy equation-of-state parameter | dimensionless ($w=-1$ in $\Lambda$CDM) |
| $\sum m_\nu c^2$ | Sum of neutrino rest-mass energies | $\mathrm{eV}$ |
| $M_{\mathrm{200m}}$ | Halo mass within radius of $200\times$ mean matter density | $M_\odot$ |
| $M_{\mathrm{500c}}$ | Halo mass within radius of $500\times$ critical density | $M_\odot$ |
| $M_*$ | Galaxy stellar mass (50 kpc 3D aperture in sims) | $M_\odot$ |
| $k$ | Comoving wavenumber | $h~\mathrm{Mpc}^{-1}$ |
| $\ell$ | Angular multipole | dimensionless |
| $z$ | Redshift | dimensionless |

## Data, Mocks & Tools Used
- [FLAMINGO](../entities/flamingo.md) — Virgo Consortium cosmological hydrodynamical simulation suite (`L2p8_m9`, `L1_m8`, `L1_m9` variations, and matched DMO runs).[^raw]
- **SWIFT** (`entities/swift`, candidate) — Open-source coupled cosmology, gravity, hydrodynamics, and galaxy formation code used to run all simulations.[^raw]
- **swift-emulator** (`entities/swift-emulator`, candidate) — Gaussian process emulation framework used to calibrate subgrid feedback models to observational targets.[^raw]
- **SwiftSimIO** (`entities/swiftsimio`, candidate) — Open-source Python tools used for simulation data analysis.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the fiducial spatially flat $\Lambda$CDM cosmological parameters (3x2pt plus external constraints).[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the alternative Planck 2020 cosmology variations ($\sum m_\nu c^2 = 0.06$ and $0.24~\mathrm{eV}$).[^raw]

## Entities Mentioned
- [FLAMINGO](../entities/flamingo.md) — Primary simulation suite introduced in this paper.
- **SWIFT** (`entities/swift`, candidate) — Gravity and hydrodynamics solver.
- [DES Year 3](../entities/des-y3.md) — Fiducial cosmological parameter set.
- [Planck Collaboration / CMB](../entities/planck.md) — Alternative cosmology variations and CMB lensing/tSZ cross-correlation baseline.
- [BAHAMAS](../entities/bahamas.md) — Predecessor calibrated hydrodynamical simulation suite benchmarked against FLAMINGO.
- **EAGLE** (`entities/eagle`, candidate) — Predecessor galaxy formation simulation suite.
- [IllustrisTNG](../entities/illustristng.md) — Comparison cosmological hydrodynamical simulation suite.
- **MillenniumTNG** (`entities/millenniumtng`, candidate) — Comparison large-volume hydrodynamical simulation.
- [Magneticum](../entities/magneticum.md) — Comparison uncalibrated large-volume hydrodynamical simulation suite.
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — Comparison large-volume hydrodynamical simulation suite.
- **ANTILLES** (`entities/antilles`, candidate) — Comparison subgrid-variation simulation suite.

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Quantified baryonic suppression of $dn/dM$ at $z=0$ relative to DMO runs across $M_{\mathrm{200m}} \sim 10^{13}$–$10^{15}~M_\odot$.
- [S_8 Tension](../concepts/s8-tension.md) — Motivation for the low-$S_8$ cosmology variation and LSS vs. CMB comparisons.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Role of cluster abundance, scaling relations, and baryonic feedback uncertainties in cosmological inference.
- **Baryonic Effects on Matter Power Spectrum** (`concepts/baryonic-effects`, candidate) — Scale-dependent suppression ($1 \lesssim k \lesssim 10~h~\mathrm{Mpc}^{-1}$) and stellar boost ($k \gtrsim 10^2~h~\mathrm{Mpc}^{-1}$).
- **Cluster Gas Fraction** (`concepts/cluster-gas-fraction`, candidate) — Primary calibration target and main driver of HMF and power-spectrum suppression.
- **Galaxy Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) — Primary $z=0$ galaxy-halo connection calibration target.
- **Sunyaev-Zel'dovich Effect** (`concepts/sunyaev-zeldovich-effect`, candidate) — Cluster $Y$–$M$ scaling relation, lightcone HEALPix maps, and tSZ $\times$ CMB lensing cross-correlation.
- **Massive Neutrinos in Cosmological Simulations** (`concepts/massive-neutrinos`, candidate) — 3-fluid initial conditions and $\delta f$ particle method.

## Limitations & Caveats
- At very high stellar masses ($M_* \gtrsim 10^{12}~M_\odot$), the simulated SMF diverges from observations and between models because stellar mass depends sensitively on the 50 kpc 3D aperture and intracluster light (ICL) treatment; consequently, $M_* > 10^{11.5}~M_\odot$ was excluded from SMF calibration.[^raw]
- The passive galaxy fraction at $M_* \gtrsim 10^{12}~M_\odot$ is underpredicted (an increasing active fraction with mass is seen in the simulations, unlike observations), although jet-like AGN feedback models perform somewhat better than thermal feedback.[^raw]
- Owing to the relatively coarse resolution tailored for Gpc-scale volumes, galaxy sizes are generally overestimated, except in the high-resolution `m8` run at $M_* \gtrsim 10^{11}~M_\odot$.[^raw]
- Because cosmic variance is significant on large angular scales in the tSZ $\times$ CMB lensing cross-correlation, predictions vary appreciably across different observer lightcones.[^raw]

## Key Figures
- `3panel_scaling_relations_TL_WithoutRecentAGNHeating.pdf` — Three-panel comparison of cluster X-ray temperature–luminosity scaling relations without recent AGN heating.[^raw]
- `4diffpanel_scaling_relations_WithoutRecentAGNHeating.pdf` — Four-panel comparison of cluster scaling relation residuals without recent AGN heating.[^raw]
- `Attempt_at_shell_plot_cy.png` — Lightcone shell visualization of Compton-$y$ / SZE signal.[^raw]
- `HMF_M200crit_DMO_ratio.pdf` — Ratio of hydrodynamical to DMO halo mass functions as a function of $M_{\mathrm{200c}}$.[^raw]
- `HMF_M200mean_DMO_comp_boxsize.pdf` — Box-size convergence comparison of the DMO halo mass function in $M_{\mathrm{200m}}$.[^raw]
- `HMF_M200mean_DMO_ratio.pdf` — Ratio of hydrodynamical to DMO halo mass functions in $M_{\mathrm{200m}}$.[^raw]
- `HMF_M200mean_comp_feedback_gas_frac_adaptive.pdf` — Comparison of $M_{\mathrm{200m}}$ HMF ratios across cluster gas-fraction feedback variations.[^raw]
- `HMF_M200mean_comp_feedback_others_adaptive.pdf` — Comparison of $M_{\mathrm{200m}}$ HMF ratios across SMF and jet AGN feedback variations.[^raw]
- `HMF_M200mean_ratio_comp_boxsize_adaptive.pdf` — Box-size convergence of the $M_{\mathrm{200m}}$ HMF ratio.[^raw]
- `HMF_M200mean_ratio_comp_cosmo_adaptive.pdf` — Cosmology dependence of the $M_{\mathrm{200m}}$ HMF ratio.[^raw]
- `Power_spectrum_split_122.pdf` — Matter power spectrum decomposed by particle species (CDM, gas, stars, neutrinos).[^raw]
- `Response_cosmology_122.pdf` — Matter power spectrum baryonic response across cosmology variations.[^raw]
- `Response_feedback_gas_frac_122.pdf` — Matter power spectrum baryonic response across cluster gas-fraction variations.[^raw]
- `Response_feedback_others_122.pdf` — Matter power spectrum baryonic response across SMF and jet AGN feedback variations.[^raw]
- `Response_resolution_122.pdf` — Numerical resolution convergence of the matter power spectrum baryonic response.[^raw]

[^raw]: Schaye, Joop (2023). "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys." 2023MNRAS.526.4978S.
