---
type: Source
title: "Backlighting extended gas halos around luminous red galaxies: Kinematic Sunyaev-Zel'dovich effect from DESI Y1 and ACT data"
description: "Velocity-stacked kSZ measurement at S/N = 9.8 using >800,000 DESI Y1 spectroscopic LRGs and ACT DR6 CMB maps, probing extended baryonic gas profiles, feedback models, and future survey forecasts."
tags: ["ksz", "baryonic-feedback", "galaxy-halos"]
aliases: ["2025PhRvD.112j3512R", "2503.19870"]
bibcode: "2025PhRvD.112j3512R"
arxiv: "2503.19870"
doi: "10.1103/lqbj-wcqj"
year: 2025
first_author: "Ried Guachalla, Bernardita"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.112j3512R"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.112j3512R"
    title: "Backlighting extended gas halos around luminous red galaxies: Kinematic Sunyaev-Zel'dovich effect from DESI Y1 and ACT data"
    author: "human:ried-guachalla"
    last_modified: "2025-01-01T00:00:00Z"
---

# Ried Guachalla (2025): Backlighting extended gas halos around luminous red galaxies: Kinematic Sunyaev-Zel'dovich effect from DESI Y1 and ACT data

## Summary
This work measures the kinematic Sunyaev-Zel'dovich (kSZ) effect around more than 800,000 spectroscopically confirmed luminous red galaxies (LRGs) from the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) Year 1 (Y1) data release cross-matched with [Atacama Cosmology Telescope (ACT)](../entities/act.md) Data Release 6 (DR6) cosmic microwave background (CMB) temperature maps over $\geq 4{,}000\ \mathrm{deg}^2$.[^raw] By stacking CMB cutouts at galaxy positions within compensated aperture photometry filters and weighting by line-of-sight peculiar velocities reconstructed from the galaxy number density field, the authors achieve a stacked kSZ detection of $S/N = 9.8$ (reported as $S/N \approx 10$ in the abstract).[^raw]

The measurement probes the spatial distribution of ionized gas around halos—accounting for the "missing" baryons outside galaxies—and tests [Baryonic Feedback](../concepts/baryonic-feedback.md) prescriptions in hydrodynamical simulations.[^raw] Splitting the DESI LRG sample by galaxy properties reveals no significant evolution with redshift, but clear dependence on stellar mass and absolute magnitude in the $g$, $r$, and $z$ bands, with higher kSZ amplitude for more massive/luminous galaxies.[^raw] In addition to LRGs, the paper presents the first kSZ measurements around the DESI Y1 Bright Galaxy Sample (BGS) and Emission-Line Galaxies (ELG), and forecasts $S/N \sim 20$ for DESI Y3 and $S/N \sim 48$ ($\sim 50$) for [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) `redMaGiC` galaxies.[^raw]

## Key Claims & Measurements
- **Fiducial spectroscopic LRG kSZ detection:** Stacking >800,000 DESI Y1 LRGs on ACT DR6 over $\geq 4{,}000\ \mathrm{deg}^2$ yields $S/N = 9.8$ ($S/N \approx 10$).[^raw]
- **Extended gas beyond dark matter:** Fitting a free multiplicative amplitude to test profile shape alone disfavors the dark matter profile at $99.5\%$ confidence ($\mathrm{PTE} = 0.005$), indicating that gas extends beyond the dark matter halo.[^raw]
- **Tentative preference for stronger feedback:** With a free multiplicative amplitude, the data show a tentative preference for stronger-feedback models that push gas further out ([Illustris](../entities/illustris.md) $z=0.5$, $\mathrm{PTE} = 0.37$) over weaker-feedback models ([IllustrisTNG](../entities/illustristng.md) $z=0.8$, $\mathrm{PTE} = 0.045$ in the abstract / $\mathrm{PTE} = 0.046$, disfavored at $96.4\%$ confidence, in the conclusion).[^raw]
- **Dependence on galaxy properties:** No significant trend is observed with redshift, whereas the kSZ amplitude increases clearly with stellar mass and absolute magnitude in the $g$, $r$, and $z$ bands.[^raw]
- **Spectroscopic vs. photometric consistency:** The DESI Y1 spectroscopic LRG kSZ profile is consistent with the photometric DESI Legacy Survey DR9 LRG measurement at comparable statistical power, supporting future photometric kSZ analyses when accounting for the velocity-reconstruction correlation ratio $r_{\rm spec}/r_{\rm photo} = 0.65/0.30$.[^raw]
- **BGS and ELG detections:** First kSZ measurements for DESI Y1 BGS (amplitude comparable to LRGs due to a selection effect) and ELG (much more extended gas profile attributed to a large satellite fraction).[^raw]
- **Future $S/N$ forecasts:** Scaling as $S/N \propto M_h \cdot r \cdot \sqrt{N}$ predicts $S/N^{\rm DESI\ Y3} \approx 20$ for $\approx 3.2 \times 10^6$ DESI Y3 LRGs overlapping ACT DR6, and $S/N \sim 48$ ($\sim 50$) for $3.3 \times 10^7$ LSST [redMaGiC](../entities/redmagic.md) galaxies and clusters (mean halo mass $3.1 \times 10^{13}\ M_\odot/h$, photometric error $\sigma(z)/(1+z) \lesssim 0.02$).[^raw]

## Key Equations & Formalism
- **kSZ temperature anisotropy:** The fractional CMB temperature shift along line-of-sight $\hat{\mathbf{n}}$ from Thomson scattering off free electrons with number density $n_{\rm e}$ and peculiar velocity $\mathbf{v}_{\rm e}$:
  $$\frac{\delta T_{\rm kSZ}(\hat{\mathbf{n}})}{T_{\rm CMB}} = - \int \frac{d\chi}{1+z} \, n_{\rm e}(\chi \hat{\mathbf{n}}, z) \, \sigma_{\rm T} \, e^{-\tau} \left(\frac{\mathbf{v}_{\rm e} \cdot \hat{\mathbf{n}}}{c} \right)$$
  where $\chi$ is comoving distance, $z$ is redshift, $\sigma_{\rm T}$ is the Thomson cross-section, $c$ is the speed of light, and $\tau$ is the optical depth.[^raw]
- **Mean integrated optical depth:**
  $$\tau = \int \frac{d\chi}{1+z} \, n_e(\chi \hat{\mathbf{n}}) \, \sigma_T$$
  which satisfies $\tau \ll 1$ for gaseous halos around galaxies.[^raw]
- **Optically thin kSZ estimator ($\tau \ll 1$, $e^{-\tau} \approx 1$):**
  $$\frac{\delta T_{\rm kSZ}(\hat{\mathbf{n}})}{T_{\rm CMB}} = - \tau \left( \frac{v_{\rm e}^{\rm LOS}}{c} \right)$$
  where $v_{\rm e}^{\rm LOS} = \mathbf{v}_{\rm e} \cdot \hat{\mathbf{n}}$ is the line-of-sight electron bulk velocity.[^raw]
- **Stacked kSZ signal-to-noise scaling:**
  $$S/N \propto M_h \cdot r \cdot \sqrt{N}$$
  where $M_h$ is the host halo mass in $M_\odot/h$, $r$ is the velocity reconstruction correlation coefficient, and $N$ is the number of galaxies (with equivalent photometric sample size $N_{\rm photo} = N_{\rm spec} \cdot (r_{\rm spec}/r_{\rm photo})^2$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta T_{\rm kSZ}(\hat{\mathbf{n}})$ | kSZ CMB temperature fluctuation along direction $\hat{\mathbf{n}}$ | $\mu\mathrm{K}$ (or dimensionless ratio $\delta T_{\rm kSZ}/T_{\rm CMB}$) |
| $T_{\rm CMB}$ | Mean CMB temperature | $\mathrm{K}$ |
| $\chi$ | Comoving distance | $\mathrm{Mpc}$ (or $\mathrm{Mpc}/h$) |
| $z$ | Redshift | dimensionless |
| $n_{\rm e}$ | Free electron number density | $\mathrm{cm}^{-3}$ (or $\mathrm{Mpc}^{-3}$) |
| $\sigma_{\rm T}$ | Thomson scattering cross-section | $\mathrm{cm}^2$ |
| $\tau$ | Mean integrated optical depth along the line of sight | dimensionless |
| $\mathbf{v}_{\rm e}$, $v_{\rm e}^{\rm LOS}$ | Electron bulk peculiar velocity and its line-of-sight component | $\mathrm{km\ s}^{-1}$ |
| $c$ | Speed of light | $\mathrm{km\ s}^{-1}$ |
| $M_h$ | Host halo mass | $M_\odot/h$ |
| $r$ | Velocity reconstruction correlation coefficient ($r_{\rm spec}/r_{\rm photo} = 0.65/0.30$) | dimensionless |
| $N$ | Number of galaxies in the stacked sample | dimensionless |
| $S/N$ | Signal-to-noise ratio of the stacked kSZ measurement | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Y1 spectroscopic LRG (>800,000 galaxies), BGS, and ELG catalogs, plus DESI Legacy Imaging Survey photometric stellar mass and $g, r, z$ absolute magnitude estimates.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT DR6 CMB temperature maps over $\geq 4{,}000\ \mathrm{deg}^2$.[^raw]
- [Illustris](../entities/illustris.md) & [IllustrisTNG simulations](../entities/illustristng.md) — Hydrodynamical simulation gas profiles ($z=0.5$ and $z=0.8$) compared against the measured kSZ profiles.[^raw]
- **AbacusHOD** (`entities/abacushod`, candidate) — Used in the DESI One-Percent Survey to estimate the mean halo mass of the LRG sample.[^raw]
- **cosmoDC2** (`entities/cosmodc2`, candidate) — Simulated LSST Data Challenge 2 extragalactic catalog used with [redMaGiC](../entities/redmagic.md) to forecast LSST kSZ $S/N$.[^raw]

## Entities Mentioned
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Primary spectroscopic galaxy survey (Y1 LRG, BGS, ELG; Y3/Y5 forecasts).
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary CMB dataset (DR6 temperature maps).
- [Planck Collaboration / CMB](../entities/planck.md) — Prior Stage-3 CMB satellite experiment.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Stage-3 CMB experiment.
- [Dark Energy Survey (DES)](../entities/des.md) — Optical galaxy survey used in prior secondary-anisotropy cross-correlations.
- [BOSS / eBOSS](../entities/boss.md) — Prior spectroscopic galaxy survey (CMASS sample compared in $S/N$ scaling).
- [IllustrisTNG simulations](../entities/illustristng.md) — Hydrodynamical simulation benchmark ($z=0.8$).
- [Illustris simulations](../entities/illustris.md) — Stronger-feedback hydrodynamical simulation benchmark ($z=0.5$).
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB experiment expected to improve kSZ $S/N$.
- [CMB-S4](../entities/cmb-s4.md) — Future Stage-4 CMB experiment.
- **CCAT (Cerro Chajnantor Atacama Telescope)** (`entities/ccat`, candidate) — Upcoming submillimeter/CMB experiment.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming wide-field optical survey for photometric kSZ forecasts.
- [Euclid Mission](../entities/euclid.md) — Space-based galaxy survey for future kSZ studies.
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Space-based galaxy survey for future kSZ studies.
- [redMaGiC](../entities/redmagic.md) — Luminous red galaxy selection algorithm used in LSST cosmoDC2 forecast.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder underlying `redMaGiC`.
- [MillenniumTNG](../entities/millenniumtng.md) — Larger-volume hydrodynamical simulation proposed to avoid amplitude fitting.

## Concepts Covered
- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinematic-sunyaev-zeldovich-effect`, candidate) — Core observable measuring free-electron momentum along the line of sight.
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich-effect`, candidate) — Thermal SZ contamination mitigated by masking galaxy clusters in the DESI LRG sample.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Feedback processes pushing gas beyond the dark matter halo and impacting weak lensing.
- **Velocity Reconstruction** (`concepts/velocity-reconstruction`, candidate) — Line-of-sight peculiar velocity estimation from the 3D galaxy density field for stacking weights.
- **Circumgalactic Medium (CGM) / Extended Gas Halos** (`concepts/circumgalactic-medium`, candidate) — Extended ionized gas / WHIM hosting missing baryons around LRGs.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing observable affected by small-scale baryonic feedback uncertainties.
- [S8 Tension](../concepts/s8-tension.md) — Cosmological tension potentially informed by kSZ constraints on baryonic feedback.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Photo-$z$ errors ($\sigma(z)/(1+z) \lesssim 0.02$) and their impact on velocity reconstruction correlation $r_{\rm photo}$.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Used via AbacusHOD to estimate LRG host halo masses and interpret ELG satellite fractions.

## Limitations & Caveats
- **Finite simulation volume & abundance matching:** Hydrodynamical simulations may lack the correct cosmological halo abundance at high masses due to finite box volume, so simple abundance matching can fail to reproduce the true host halo mass distribution.[^raw]
- **Amplitude-fitting vs. fixed-amplitude comparison:** Matching simulated profiles at the largest measured aperture relies on the noisiest data bin; freeing the multiplicative amplitude avoids this but discards overall amplitude information and tests only profile shape, yielding limited statistical significance between Illustris ($\mathrm{PTE} = 0.37$) and IllustrisTNG ($\mathrm{PTE} = 0.045$–$0.046$).[^raw]
- **tSZ cluster contamination:** Galaxy clusters are explicitly masked in the DESI LRG analysis to avoid thermal SZ contamination, whereas cluster-including samples such as LSST `redMaGiC` have a higher mean halo mass ($3.1 \times 10^{13}\ M_\odot/h$).[^raw]
- **Footprint overlap for DESI Y5:** DESI Year 5 LRGs will primarily populate the northern hemisphere and therefore will not overlap significantly with the ACT footprint.[^raw]

## Key Figures
- `footprint.png` — Survey footprint overlap between DESI Y1 and ACT DR6.[^raw]
- `fiducial_result.pdf` — Fiducial velocity-stacked kSZ profile for DESI Y1 LRGs on ACT DR6.[^raw]
- `2D_DESI_LRGs_renorm_Y1.pdf` — 2D stacked kSZ temperature map around DESI Y1 LRGs.[^raw]
- `cor_diskring_ksz_uniformweight_bootstrap.pdf` — Bootstrap correlation matrix across compensated aperture photometry filter radii.[^raw]
- `distribution_vel_log.pdf` — Distribution of reconstructed line-of-sight velocities.[^raw]
- `bin_distribution_z_both.pdf` — Redshift distribution of the galaxy sample bins.[^raw]
- `bin_distribution_stellar_mass.pdf` — Stellar mass distribution across analysis bins.[^raw]
- `abs_mag.pdf` — Absolute magnitude distributions of the LRG sample.[^raw]
- `Abs_mag_kSZ.pdf` — kSZ signal binned by absolute magnitude.[^raw]
- `amplitude_redshift.pdf` — Fitted kSZ profile amplitude as a function of redshift.[^raw]
- `amplitude_masses.pdf` — Fitted kSZ profile amplitude as a function of stellar mass.[^raw]
- `amplitude_magnitudes.pdf` — Fitted kSZ profile amplitude as a function of absolute magnitude in $g$, $r$, and $z$ bands.[^raw]
- `DESI_vs_CMASS.pdf` — Comparison between DESI Y1 LRG and BOSS CMASS kSZ measurements.[^raw]
- `kSZ_per_bin_LRG.pdf` — Stacked kSZ profiles per LRG sub-bin.[^raw]
- `SNR_forecast.pdf` — Measured and forecasted kSZ $S/N$ vs. effective spectroscopic sample size for CMASS, DESI Y1, DESI LS DR9, DESI Y3, and LSST `redMaGiC`.[^raw]

[^raw]: Ried Guachalla, Bernardita (2025). "Backlighting extended gas halos around luminous red galaxies: Kinematic Sunyaev-Zel'dovich effect from DESI Y1 and ACT data." 2025PhRvD.112j3512R.
