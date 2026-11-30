---
type: Source
title: "Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations"
description: "Measures X-ray-to-optical center offsets in eFEDS and eRASS1 clusters using eROSITA and redMaPPer, compares them to Magneticum and IllustrisTNG hydrodynamical simulations, and calibrates a mass-independent relation between observed offsets and dark-matter halo X_off for cosmological selection modeling."
tags: ["cluster-cosmology", "miscentering", "x-ray-clusters"]
aliases: ["2023A&A...671A..57S", "2212.10107"]
bibcode: "2023A&A...671A..57S"
arxiv: "2212.10107"
doi: "10.1051/0004-6361/202245138"
year: 2023
first_author: "Seppi, R."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023A&A...671A..57S"
sources:
  - id: "raw"
    resource: "../../raw/2023A&A...671A..57S"
    title: "Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations"
    author: "human:seppi"
    last_modified: "2023-01-01T00:00:00Z"
---

# Seppi (2023): Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations

## Summary

Seppi et al. (2023) investigate the spatial offset $\Delta_{\rm X-O}$ between X-ray and optical centers in galaxy clusters as a tracer of cluster dynamical state, baryonic physics, and survey selection effects.[^raw] Using X-ray detections from [eROSITA](../entities/erosita.md) processed with [eSASS](../entities/esass.md) in the **eFEDS** (`entities/efeds`, candidate) mini-survey and the first all-sky survey **eRASS1** (`entities/erass1`, candidate), together with optical follow-up from [redMaPPer](../entities/redmapper.md) run in scanning mode with X-ray priors, the authors measure $\Delta_{\rm X-O}$ and compare two optical center definitions: the redMaPPer centering-algorithm position and the member galaxy with the highest membership probability.[^raw]

To control for mass and redshift evolution, the analysis focuses on a well-characterized subsample of 87 massive eFEDS clusters at $0.15 < z < 0.4$ and $1 \times 10^{14} < M_{\rm 500c} < 8 \times 10^{14}\,M_\odot$ with [HSC](../entities/hsc.md) weak-lensing mass estimates.[^raw] The observed offset distribution is compared against predictions from the [Magneticum](../entities/magneticum.md) (`Box2/hr`) and [IllustrisTNG](../entities/illustristng.md) (`TNG-300-1`) hydrodynamical simulations, as well as the N-body dark-matter halo offset parameter $X_{\rm off}$ model of Seppi et al. (2021).[^raw]

While the median offsets agree across observations, hydrodynamical simulations, and dark-matter-only predictions, baryonic processes alter the tails of the distribution by reducing offsets in relaxed systems (via gas cooling and dragging) and increasing offsets in disturbed systems (primarily via mergers and secondarily via AGN feedback).[^raw] The authors calibrate a mass-independent power-law relation between $\Delta_{\rm X-O} / R_{\rm 500c}$ and $X_{\rm off}$ using Magneticum and TNG as a bridge, enabling future cluster-count cosmology analyses to marginalize over dynamical-state selection effects directly within the [Halo Mass Function](../concepts/halo-mass-function.md).[^raw]

## Key Claims & Measurements

- **eFEDS vs. eRASS1 full-sample offsets:** On average, eFEDS clusters exhibit smaller $\Delta_{\rm X-O}$ offsets than eRASS1 clusters because the shallower eRASS1 exposure ($\sim 250$ s average, compared to $\sim 1.2$ ks vignetted in eFEDS) misses lower-mass clusters with smaller offsets and preferentially detects more massive, disturbed structures.[^raw]
- **eFEDS morphological correlation:** Among morphological parameters measured in eFEDS, $\Delta_{\rm X-O}$ correlates most strongly with photon asymmetry.[^raw]
- **eFEDS controlled subsample average offset:** For the 87-cluster eFEDS subsample ($0.15 < z < 0.4$, $1 \times 10^{14} < M_{\rm 500c} < 8 \times 10^{14}\,M_\odot$), the measured average X-ray-to-optical offset is $\Delta_{\rm X-O} = 76.3_{-27.1}^{+30.1}$ kpc.[^raw]
- **Relaxed fraction in eFEDS:** Adopting the criterion $\Delta_{\rm X-O} < 0.05\,R_{\rm 500c}$ yields a relaxed cluster fraction of $31\%$ in the 87-cluster eFEDS subsample, indicating no overall selection preference for relaxed clusters in this extended-source sample.[^raw]
- **Optical center definition:** Defining the optical center via the redMaPPer centering algorithm provides a better match to hydrodynamical simulations than selecting the single galaxy with the largest membership probability.[^raw]
- **Baryonic impact on offset distribution tails:** Relative to the dark-matter-only $X_{\rm off}$ model, both eROSITA observations and the Magneticum and TNG hydrodynamical simulations show smaller offsets in the low-offset tail (cooling and dragging in relaxed systems) and larger offsets in the high-offset tail (mergers and AGN feedback in disturbed systems).[^raw]
- **Mass-independent $\Delta_{\rm X-O}$--$X_{\rm off}$ bridge:** Normalizing $\Delta_{\rm X-O}$ by $R_{\rm 500c}$ and $X_{\rm off}$ by $R_{\rm vir}$ yields a power-law relation that is independent of cluster mass and accurately recovers the true $X_{\rm off}$ distribution in both Magneticum and TNG.[^raw]

## Key Equations & Formalism

- **Relaxed cluster classification threshold:**
  $$\Delta_{\rm X-O} < 0.05\,R_{\rm 500c}$$
  where $\Delta_{\rm X-O}$ is the projected physical offset between the X-ray and optical centers and $R_{\rm 500c}$ is the cluster radius enclosing a mean density of 500 times the critical density.[^raw]
- **Dynamical-state-dependent halo mass function parameterization:**
  $$g(\sigma(M), X_{\rm off})$$
  where $\sigma(M)$ is the rms variance of the linear density field on mass scale $M$ and $X_{\rm off}$ is the normalized displacement between the peak of the dark matter halo mass profile and its center of mass (in units of $R_{\rm vir}$), calibrated in Seppi et al. (2021) to allow marginalization over dynamical-state selection effects in cluster counts.[^raw]
- **Power-law proxy relation between observed offset and halo $X_{\rm off}$:**
  A power-law scaling between $\Delta_{\rm X-O}/R_{\rm 500c}$ and $X_{\rm off}$ is calibrated on Magneticum and TNG hydrodynamical simulations and their parent dark-matter-only runs, providing a mass-independent mapping from observed X-ray-to-optical offsets to $X_{\rm off}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta_{\rm X-O}$ | Spatial offset between X-ray and optical cluster centers | kpc (or normalized by $R_{\rm 500c}$) |
| $X_{\rm off}$ | Displacement between dark matter halo density peak and center of mass | dimensionless (normalized by $R_{\rm vir}$) |
| $M_{\rm 500c}$ | Cluster mass within $R_{\rm 500c}$ | $M_\odot$ |
| $R_{\rm 500c}$ | Cluster radius enclosing mean density $500\,\rho_c(z)$ | kpc or Mpc |
| $R_{\rm vir}$ | Dark matter halo virial radius | Mpc or kpc |
| $z$ | Cluster redshift | dimensionless |
| $\lambda$ | Cluster optical richness from redMaPPer | dimensionless |
| $\mathcal{L}_{\rm det}$ | eSASS X-ray source detection likelihood (`DET_LIKE`) | dimensionless |
| $\mathcal{L}_{\rm ext}$ | eSASS X-ray source extent likelihood (`EXT_LIKE`) | dimensionless |
| $\Omega_{\rm M}$ | Total matter density parameter | dimensionless |
| $\Omega_{\rm B}$ | Baryonic matter density parameter | dimensionless |
| $\sigma_8$ | Normalization of the linear matter power spectrum | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [eROSITA](../entities/erosita.md) — Soft X-ray ($0.2$--$2.3$ keV, PSF HEW $\sim 15''$) cluster observations from **eFEDS** (`entities/efeds`, candidate) ($\sim 140\,\mathrm{deg}^2$, 542 clusters with $\mathcal{L}_{\rm det} > 5$ and $\mathcal{L}_{\rm ext} > 6$) and **eRASS1** (`entities/erass1`, candidate) (German half `eROSITA_DE`).[^raw]
- [eSASS](../entities/esass.md) — X-ray data reduction and source detection (`erbox`, `erbackmap`, and PSF-fitting `ermldet` with $\beta$-model core radius).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster confirmation, richness $\lambda$, redshift, membership probabilities, and centering in scanning mode using X-ray positional priors.[^raw]
- [MCMF](../entities/mcmf.md) — Optical confirmation and redshift measurement for the eFEDS cluster catalog.[^raw]
- [HSC](../entities/hsc.md) — Weak-lensing halo masses ($M_{\rm 500c}$) for 434 eFEDS clusters (Chiu et al. 2022) and $g, r, z$ optical imaging.[^raw]
- [DECaLS](../entities/decals.md), [DES](../entities/des.md), [KiDS](../entities/kids.md), [SDSS](../entities/sdss.md), [2MASS](../entities/2mass.md), [GAMA](../entities/gama.md) — Optical/near-IR imaging and spectroscopic surveys providing photometry and redshifts across the eFEDS and eRASS1 footprints.[^raw]
- [Magneticum](../entities/magneticum.md) — `Box2/hr` cosmological hydrodynamical simulation ($352\;\mathrm{Mpc}/h$, $2 \times 1584^3$ particles, $M_{\rm DM} = 6.9 \times 10^8\;M_\odot/h$, run with [P-GADGET3](../entities/p-gadget3.md)) and parent dark-matter-only run.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — `TNG-300-1` cosmological hydrodynamical simulation ($205\;\mathrm{Mpc}/h$, $2500^3$ particles, $M_{\rm DM} = 5.9 \times 10^7\;M_\odot/h$) and parent dark-matter-only run.[^raw]

## Entities Mentioned

- [eROSITA](../entities/erosita.md) — X-ray telescope aboard **Spectrum-Roentgen-Gamma (SRG)** (`entities/srg`, candidate).[^raw]
- **eFEDS** (`entities/efeds`, candidate) — Calibration and Performance Verification mini-survey ($\sim 140\,\mathrm{deg}^2$).[^raw]
- **eRASS1** (`entities/erass1`, candidate) — First eROSITA all-sky survey ($\sim 250$ s mean exposure).[^raw]
- [eSASS](../entities/esass.md) — eROSITA Standard Analysis Software System.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder and centering algorithm.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter optical confirmation tool.[^raw]
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam Subaru Strategic Program.[^raw]
- [DES](../entities/des.md) — Dark Energy Survey.[^raw]
- [DECaLS](../entities/decals.md) — Dark Energy Camera Legacy Survey.[^raw]
- [KiDS](../entities/kids.md) — Kilo-Degree Survey.[^raw]
- [SDSS](../entities/sdss.md) — Sloan Digital Sky Survey.[^raw]
- [2MASS](../entities/2mass.md) — Two Micron All Sky Survey / 2MRS.[^raw]
- [GAMA](../entities/gama.md) — Galaxy And Mass Assembly survey.[^raw]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical simulation suite (`Box2/hr`).[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation suite (`TNG-300-1`).[^raw]

## Concepts Covered

- [Miscentering](../concepts/miscentering.md) — Spatial offset $\Delta_{\rm X-O}$ between X-ray and optical cluster centers and optical central-galaxy misidentification.[^raw]
- **Cool Core Bias** (`concepts/cool-core-bias`, candidate) — Preferential X-ray detection or point-source misclassification of relaxed cool-core clusters.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Marginalizing over dynamical-state selection effects in cluster abundance studies.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Incorporating $X_{\rm off}$ via $g(\sigma(M), X_{\rm off})$ in cosmological cluster counts.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Cooling, star formation, and AGN feedback modifying cluster core offsets relative to dark-matter-only halos.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ and redMaPPer membership probabilities.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — HSC weak-lensing mass calibration for eFEDS clusters and sensitivity of lensing profiles to miscentering.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint X-ray and optical characterization of cluster centers and mass-luminosity scaling.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Dynamical-state and centering biases in cluster selection.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central galaxy vs. BCG identification and miscentering fractions.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — eROSITA PSF ($\sim 15''$ HEW) in `ermldet` extent fitting and point-source confusion.[^raw]

## Limitations & Caveats

- **Small area and shallow depth:** The relatively small footprint of eFEDS ($\sim 140\,\mathrm{deg}^2$) and shallow exposure of eRASS1 ($\sim 250$ s average) prevent an accurate characterization of the high-redshift cluster population and limit cross-correlation studies of $\Delta_{\rm X-O}$ with mass and redshift.[^raw]
- **Sample heterogeneity in full catalogs:** Full eFEDS and eRASS1 samples mix clusters across wide mass, redshift, and evolutionary ranges, requiring a restricted weak-lensing-calibrated subsample ($0.15 < z < 0.4$, $1 \times 10^{14} < M_{\rm 500c} < 8 \times 10^{14}\,M_\odot$) for clean comparison with simulations.[^raw]
- **Simulation baryonic subgrid differences:** Magneticum (`Box2/hr`) and IllustrisTNG (`TNG-300-1`) differ in cosmology, mass resolution, box size, and baryonic feedback implementations, which affects the detailed distribution of gas and stellar centers.[^raw]

## Key Figures

- `Offset_full_sample_CDF_zmin0p00_zmax3p00ALL.png` — Cumulative distribution function (CDF) of $\Delta_{\rm X-O}$ across the full eFEDS and eRASS1 samples.[^raw]
- `Offset_1e+14_CDF_zmin015_zmax040ALL.png` — CDF of $\Delta_{\rm X-O}$ for the controlled 87-cluster eFEDS subsample ($0.15 < z < 0.4$, $M_{\rm 500c} > 10^{14}\,M_\odot$) compared with Magneticum, TNG-300, and the N-body $X_{\rm off}$ model.[^raw]
- `CDF_eFEDS_CC_NCC_APHOT.png` — Offset CDF split by eFEDS morphological properties (cool-core vs. non-cool-core / photon asymmetry).[^raw]
- `Offset_average_vs_Xoff_dark_Box2_z025_linear.png` — Calibration of the $\Delta_{\rm X-O}$--$X_{\rm off}$ relation in Magneticum Box2/hr at $z = 0.25$.[^raw]
- `Offset_average_vs_Xoff_dark_TNG300_z030_linear.png` — Calibration of the $\Delta_{\rm X-O}$--$X_{\rm off}$ relation in TNG-300-1 at $z = 0.30$.[^raw]
- `Bestfit_pars_Offset_Xoff_z030_linear.png` — Best-fit parameter contours for the $\Delta_{\rm X-O}$--$X_{\rm off}$ power-law relation.[^raw]
- `Cluster6_gas_z.png`, `Cluster6_stars_z.png`, `Cluster6_tot_z.png` — Hot gas, stellar, and total matter density maps ($4 \times R_{\rm 500c}$) for a relaxed Magneticum Box2/hr cluster at $z = 0.25$.[^raw]
- `Cluster2_gas_x.png`, `Cluster2_stars_x.png`, `Cluster2_tot_x.png` — Hot gas, stellar, and total matter density maps for a transitional Magneticum Box2/hr cluster at $z = 0.25$.[^raw]
- `Cluster9_gas_z.png`, `Cluster9_stars_z.png`, `Cluster9_tot_z.png` — Hot gas, stellar, and total matter density maps for a merging Magneticum Box2/hr cluster at $z = 0.25$.[^raw]

[^raw]: Seppi, R. (2023). "Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations." 2023A&A...671A..57S.
