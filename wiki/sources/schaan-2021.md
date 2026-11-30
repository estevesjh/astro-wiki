---
type: Source
title: "Atacama Cosmology Telescope: Combined kinematic and thermal Sunyaev-Zel'dovich measurements from BOSS CMASS and LOWZ halos"
description: "Joint kSZ and tSZ stacking of ACT DR5 and Planck microwave maps on BOSS CMASS and LOWZ galaxies resolves extended baryon density and thermal pressure profiles around galaxy groups."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "baryonic-feedback"]
aliases: ["2021PhRvD.103f3513S", "2009.05557"]
bibcode: "2021PhRvD.103f3513S"
arxiv: "2009.05557"
doi: "10.48550/arXiv.2009.05557"
year: 2021
first_author: "Schaan, Emmanuel"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021PhRvD.103f3513S"
sources:
  - id: "raw"
    resource: "../../raw/2021PhRvD.103f3513S"
    title: "Atacama Cosmology Telescope: Combined kinematic and thermal Sunyaev-Zel'dovich measurements from BOSS CMASS and LOWZ halos"
    author: "human:schaan"
    last_modified: "2021-01-01T00:00:00Z"
---

# Schaan (2021): Atacama Cosmology Telescope: Combined kinematic and thermal Sunyaev-Zel'dovich measurements from BOSS CMASS and LOWZ halos

## Summary
This paper combines microwave temperature maps from [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR5 and [Planck](../entities/planck.md) with spectroscopic galaxy catalogs from [BOSS](../entities/boss.md) DR10 and DR12—specifically the CMASS ($\langle z\rangle = 0.55$, $\langle M_\text{vir} \rangle = 3\times 10^{13}\,M_\odot$) and LOWZ ($\langle z\rangle = 0.31$, $\langle M_\text{vir} \rangle = 5\times 10^{13}\,M_\odot$) samples—to measure the kinematic and thermal Sunyaev-Zel'dovich (kSZ and tSZ) effects around galaxy groups.[^raw] Using compensated aperture photometry (CAP) filters and the public `ThumbStack` stacking pipeline, the authors resolve both the free-electron number density profile (via kSZ) and the electron thermal pressure profile (via tSZ) out to several virial radii.[^raw]

To isolate the kSZ signal, each galaxy is weighted by an estimate of its line-of-sight peculiar velocity obtained via linear reconstruction from the 3D spectroscopic galaxy density field using the Zel'dovich approximation.[^raw] This velocity weighting suppresses tSZ, thermal dust emission, and other foregrounds uncorrelated with galaxy velocities.[^raw] For the tSZ signal, unweighted stacking is performed on single-frequency f90 and f150 maps as well as a component-separated Compton-$y$ internal linear combination (ILC) map with deprojected dust (CIB).[^raw]

Combining kSZ and tSZ measurements on the same halos enables a direct estimate of the electron temperature without requiring external X-ray clumping or temperature assumptions.[^raw] The results demonstrate that the ionized gas in group-mass halos is significantly more extended than the dark matter profile, providing empirical input for feedback models in hydrodynamical simulations and for calibrating baryonic effects in weak lensing surveys.[^raw]

## Key Claims & Measurements
- **CMASS kSZ detection:** Velocity-weighted stacking rejects the no-kSZ hypothesis at $6.5\,\sigma$—a factor of two improvement over the previous measurement—and shows that the gas density profile is more extended than the dark matter profile for any reasonable baryon abundance (formally $>90\,\sigma$ for the cosmic baryon abundance).[^raw]
- **CMASS tSZ detection:** Stacking on the CMASS sample rejects the no-tSZ hypothesis at $10\,\sigma$.[^raw]
- **CMASS electron temperature:** Combining tSZ and kSZ measurements yields an electron temperature estimate to $20\%$ precision in several aperture bins, comparable to the halo virial temperature.[^raw]
- **LOWZ kSZ detection:** Stacking on the LOWZ sample rejects a null kSZ signal at $2.9\,\sigma$, using a linear-theory velocity dispersion $v_\text{rms}^\text{true} = 320\text{ km/s}$ at $z = 0.31$ to convert to integrated optical depth $\tau_\text{CAP}$.[^raw]
- **LOWZ tSZ and tSZ+dust detections:** The fiducial ILC $y$ map with deprojected dust rejects the no-tSZ hypothesis at $13.9\,\sigma$, while the combined f90 and f150 tSZ+dust stacks reject the no-signal hypothesis at $16.4\,\sigma$.[^raw]
- **LOWZ electron temperature and dust evolution:** The LOWZ electron temperature estimate is consistent in order of magnitude with the expected virial temperature, while central dust emission is more visible in LOWZ than in CMASS in both f150 and f90 due to LOWZ's factor of $4.6$ smaller squared luminosity distance (despite intrinsic dust luminosity growth with redshift).[^raw]
- **Halo scaling between LOWZ and CMASS:** LOWZ host halos are $1.6$ times more massive than CMASS halos, yielding a $1.6^{5/3} \simeq 2$ times larger tSZ signal, while the LOWZ sample size is $1.5^2$ times smaller (giving $1.5$ times higher noise).[^raw]

## Key Equations & Formalism
- **kSZ temperature shift:**
  $$\frac{\delta T _{\rm kSZ} (\hat{\bm{n}})}{T_{\rm CMB}} = - \int \frac{d \chi}{1+z} n_e(\chi\hat{\bm{n}}, z) \sigma_T e^{-\tau(z)} \frac{\bm{v}_e \cdot \bm{\hat{n}} }{c}$$
  where $\chi$ is the comoving distance to redshift $z$, $n_e$ is the free-electron physical number density, $\sigma_T$ is the Thomson cross-section, $\tau(z)$ is the optical depth to Thomson scattering, $\bm{v}_e$ is the peculiar velocity, $c$ is the speed of light, and $\bm{\hat{n}}$ is the line-of-sight unit vector pointing away from the observer.[^raw]
- **Optical depth to Thomson scattering:**
  $$\tau(z) \equiv \int \frac{d \chi}{1+z} n_e(\chi\hat{\bm{n}}, z) \sigma_T$$
  which satisfies $e^{-\tau(z)} \approx 1$ to percent-level accuracy for $z = 0.4\text{--}0.7$, simplifying the galaxy-correlated kSZ signal to $\delta T_{\rm kSZ}/T_{\rm CMB} = -\tau_\text{gal}(v_{e,r}/c)$.[^raw]
- **tSZ temperature shift:**
  $$\frac{\delta T _{\rm tSZ} (\hat{\bm{n}})}{T_{\rm CMB}} = f_\text{tSZ}(\nu) y(\bm{\hat{n}})$$
  where $f_\text{tSZ}(\nu) = x \coth(x/2) - 4$ with $x = h\nu / k_B T_{\rm CMB}$ (giving $f_\text{tSZ}(\nu=150\text{ GHz}) T_{\rm CMB} = -2.59 \times 10^{6}\ \mu\text{K}$).[^raw]
- **Compton-$y$ parameter:**
  $$y(\hat{\bm{n}}) = \frac{k_B \sigma_T}{m_e c^2} \int \frac{d \chi}{1+z} n_e(\chi\hat{\bm{n}}, z) T_e(\chi\hat{\bm{n}})$$
  where $k_B$ is the Boltzmann constant, $m_e$ is the electron mass, and $T_e$ is the electron temperature.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\rm CMB}$ | Mean CMB thermodynamic temperature | $\mu\text{K}$ or $\text{K}$ |
| $\delta T_{\rm kSZ}$ | Kinematic Sunyaev-Zel'dovich temperature shift | $\mu\text{K}$ |
| $\delta T_{\rm tSZ}$ | Thermal Sunyaev-Zel'dovich temperature shift | $\mu\text{K}$ |
| $n_e$ | Free-electron physical number density | $\text{cm}^{-3}$ |
| $T_e$ | Electron temperature | $\text{K}$ or $\text{keV}$ |
| $\tau(z)$, $\tau_{\rm CAP}$ | Thomson optical depth (total and in CAP filter) | dimensionless |
| $\sigma_T$ | Thomson scattering cross-section | $\text{cm}^2$ |
| $\bm{v}_e$, $v_{e,r}$ | Free-electron bulk peculiar velocity and radial component | $\text{km/s}$ |
| $v_{\rm rms}^{\rm true}$ | Linear-theory true 1D rms peculiar velocity | $\text{km/s}$ |
| $y(\hat{\bm{n}})$ | Compton-$y$ parameter | dimensionless |
| $f_{\rm tSZ}(\nu)$ | tSZ spectral frequency dependence | dimensionless |
| $\chi$ | Comoving radial distance | $\text{Mpc}$ or $\text{Mpc}/h$ |
| $M_{\rm vir}$ | Host halo virial mass | $M_\odot$ |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR5 microwave temperature maps (f90 and f150 bands, with beam standard deviations $0.89'$ in f90 and $0.55'$ in f150) used for stacking.[^raw]
- [Planck](../entities/planck.md) — Combined with ACT DR5 maps and used in component-separated ILC Compton-$y$ maps (beam standard deviation $1.0'$).[^raw]
- [BOSS](../entities/boss.md) — DR10 and DR12 CMASS and LOWZ spectroscopic galaxy catalogs providing positions, redshifts, and reconstructed 3D velocity fields.[^raw]
- [SDSS](../entities/sdss.md) — SDSS-III survey program hosting BOSS.[^raw]
- **ThumbStack** (`entities/thumbstack`, candidate) — Publicly available stacking software developed for this analysis.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary high-resolution CMB experiment.[^raw]
- [Planck](../entities/planck.md) — Satellite CMB data combined with ACT DR5.[^raw]
- [BOSS](../entities/boss.md) — Source of CMASS and LOWZ spectroscopic galaxy catalogs.[^raw]
- [SDSS](../entities/sdss.md) — Parent survey (SDSS-III) for BOSS.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future weak lensing survey whose baryonic systematics can be calibrated with kSZ.[^raw]
- [Euclid](../entities/euclid.md) — Future weak lensing survey benefiting from kSZ baryon-profile calibration.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Future weak lensing survey benefiting from kSZ baryon-profile calibration.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB experiment to which `ThumbStack` is directly applicable.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Future CMB experiment to which `ThumbStack` is directly applicable.[^raw]

## Concepts Covered
- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinematic-sunyaev-zeldovich`, candidate) — Probes free-electron density profiles independent of temperature and clumping via velocity-weighted stacking.[^raw]
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — Probes integrated electron thermal pressure $n_e T_e$ via multifrequency spectral signatures.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Constrained by comparing extended gas density profiles against dark matter profiles in group-sized halos.[^raw]
- [Stacked Cluster Weak Lensing](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing measurements (including the "lensing is low" tension) can be calibrated directly using kSZ-measured baryon profiles.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing power spectrum on mildly non-linear scales dominated by group-sized halos requiring baryon calibration.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Cited as more complex for LOWZ than CMASS, motivating deferral of LOWZ physical interpretation.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Future kSZ velocity-field reconstructions can constrain dark energy, modified gravity, and neutrino masses.[^raw]

## Limitations & Caveats
- The physical interpretation of the LOWZ measurements is deferred to future work because the LOWZ catalog has a more complex halo occupation distribution than CMASS.[^raw]
- Thermal dust emission from galaxies contaminates the central tSZ signal (visible in both f150 and f90 for LOWZ) and must be modeled or deprojected in ILC $y$ maps.[^raw]
- Using kSZ measurements to calibrate cosmic shear requires additional modeling and extrapolation to encompass all halos contributing to the matter power spectrum on mildly non-linear scales.[^raw]
- Velocity reconstruction relies on linear theory and the Zel'dovich approximation from the spectroscopic galaxy density field, requiring a conversion factor ($v_\text{rms}^\text{true}$) to map stacked $\delta T_\text{kSZ}$ to $\tau_\text{CAP}$.[^raw]

## Key Figures
- `ap_filters.pdf` — Illustration of the compensated aperture photometry (CAP) filters used in the stacking analysis.[^raw]
- `beams.pdf` — Beam profiles for the microwave maps used in the analysis.[^raw]
- `compare_std_diskring_ksz_varweight_mocks0-800.pdf` — Comparison of kSZ CAP standard deviations across mocks.[^raw]
- `cor_corTopMocksBottomBootstrap_diskring_ksz_varweight_mocks0-800.pdf` — Correlation matrix of kSZ CAP filters comparing mocks and bootstrap estimates.[^raw]
- `cor_diskring_tsz_uniformweight_bootstrap.pdf` — Bootstrap correlation matrix for uniform-weighted tSZ CAP filters.[^raw]
- `cor_joint_diskring_ksz_varweight_cmass_kendrick_pactf150daynight20200228maskgal60r2_cmass_kendrick_pactf90daynight20200228maskgal60r2_bootstrap.pdf` — Joint f150 and f90 bootstrap correlation matrix for CMASS kSZ CAP filters.[^raw]
- `diskring_ksz_varweight_mmax_tsztoksz.pdf` — Comparison of kSZ and tSZ signals in CAP filters.[^raw]
- `electron_temperature_150_90_cmass_kendrick.pdf` — Simplified electron temperature measurement around CMASS galaxies from combined tSZ and kSZ.[^raw]
- `electron_temperature_150_90_lowz_kendrick.pdf` — Simplified electron temperature measurement around LOWZ galaxies compared to the virial temperature.[^raw]
- `fgnulltests_ksz_150_cmass_kendrick.pdf` — Foreground null tests for CMASS kSZ at 150 GHz.[^raw]
- `fgnulltests_ksz_150_lowz_kendrick.pdf` — Foreground null tests for LOWZ kSZ at 150 GHz.[^raw]
- `fgnulltests_tsz_150_cmass_kendrick.pdf` — Foreground null tests for CMASS tSZ at 150 GHz.[^raw]
- `fgnulltests_tsz_150_lowz_kendrick.pdf` — Foreground null tests for LOWZ tSZ at 150 GHz.[^raw]

[^raw]: Schaan, Emmanuel (2021). "Atacama Cosmology Telescope: Combined kinematic and thermal Sunyaev-Zel'dovich measurements from BOSS CMASS and LOWZ halos." 2021PhRvD.103f3513S.
