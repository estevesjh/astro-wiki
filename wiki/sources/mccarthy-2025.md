---
type: Source
title: "FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure"
description: "Uses FLAMINGO hydrodynamical lightcones calibrated to KiDS and DES galaxy-galaxy lensing of BOSS galaxies to show that Planck+ACT kSZ profiles require stronger baryonic feedback than X-ray group gas fractions imply, partially easing the S8 tension on small scales but not large-scale tSZ offsets."
tags: ["cosmology", "baryonic-feedback", "ksz-effect", "galaxy-galaxy-lensing"]
aliases: ["2025MNRAS.540..143M", "2410.19905"]
bibcode: "2025MNRAS.540..143M"
arxiv: "2410.19905"
doi: "10.1093/mnras/staf731"
year: 2025
first_author: "McCarthy, Ian G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025MNRAS.540..143M"
sources:
  - id: "raw"
    resource: "../../raw/2025MNRAS.540..143M"
    title: "FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure"
    author: "human:mccarthy"
    last_modified: "2025-01-01T00:00:00Z"
---

# McCarthy (2025): FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure

## Summary

This paper uses full-sky lightcone-based [HEALPix](../entities/healpix.md) maps and galaxy/halo catalogs from the [FLAMINGO](../entities/flamingo.md) suite of cosmological hydrodynamical simulations to test [Baryonic Feedback](../concepts/baryonic-feedback.md) models against [Planck](../entities/planck.md) + [Atacama Cosmology Telescope (ACT)](../entities/act.md) stacked kinetic Sunyaev-Zel'dovich (kSZ) measurements of [SDSS](../entities/sdss.md) [BOSS](../entities/boss.md) CMASS and LOWZ galaxies (Schaan et al. 2021).[^raw] Because the kSZ signal amplitude scales approximately linearly with total halo mass, interpreting the stacked kSZ profiles requires an accurate halo mass scale for the target galaxy samples.[^raw] To break this mass degeneracy in a self-consistent hydrodynamical setting, the authors select simulated galaxies by matching the high-precision stacked galaxy-galaxy lensing profiles of BOSS LOWZ and CMASS measured by Amon et al. (2023) using [KiDS](../entities/kids.md) (KiDS-1000) and [DES Y3](../entities/des-y3.md) data.[^raw]

Using the lensing-selected mock BOSS populations, the authors perform like-with-like comparisons to the observed kSZ profiles across variations in feedback efficiency, AGN feedback prescription (thermal vs. kinetic jet), and cosmology (`D3A`, `Planck`, and `LS8`), while explicitly quantifying the contribution of satellite galaxies to both the lensing and kSZ signals.[^raw] They find that the fiducial [FLAMINGO](../entities/flamingo.md) feedback model—calibrated to low-redshift X-ray group and cluster gas fractions—is ruled out at the $5\sigma$ level by both the BOSS LOWZ and CMASS kSZ measurements, which instead prefer the strongest feedback variant (`fgas-$8\sigma$`).[^raw] Stronger feedback helps reduce the [S8 Tension](../concepts/s8-tension.md) on small scales as probed by [Cosmic Shear](../concepts/cosmic-shear.md) in a *Planck*-like cosmology, but cannot resolve large-scale offsets in the thermal SZ (tSZ) power spectrum or tSZ–weak lensing cross-spectrum, which are dominated by higher-mass haloes.[^raw]

## Key Claims & Measurements

- **Lensing-derived BOSS halo masses:** Fitting a minimum stellar-mass selection to the KiDS-1000 + DES Y3 galaxy-galaxy lensing profiles yields mean halo masses of $\log_{10}[M_{500\mathrm{c}}/\mathrm{M}_\odot] = 13.53 \pm 0.02$ for CMASS and $\log_{10}[M_{500\mathrm{c}}/\mathrm{M}_\odot] = 13.34 \pm 0.04$ for LOWZ ($2\sigma$ uncertainties, better than $10\%$ precision).[^raw]
- **Rejection of X-ray-calibrated fiducial feedback:** Using the lensing-constrained galaxy selection, the fiducial [FLAMINGO](../entities/flamingo.md) feedback model calibrated on low-$z$ X-ray group/cluster gas fractions is ruled out at the $5\sigma$ level by both the BOSS LOWZ and CMASS kSZ measurements.[^raw]
- **Preference for strong feedback (`fgas-$8\sigma$`):** The strongest feedback variant in the [FLAMINGO](../entities/flamingo.md) suite, `fgas-$8\sigma$`, provides a good match to the [Planck](../entities/planck.md) + [Atacama Cosmology Telescope (ACT)](../entities/act.md) kSZ profiles, at the expense of disagreeing with local X-ray group gas-fraction measurements.[^raw]
- **Invariance to AGN implementation and cosmology:** Kinetic jet AGN feedback models (`Jet_fgas_±Nσ`) produce kSZ results similar to the fiducial isotropic thermal AGN feedback when calibrated to the same gas fractions, showing that halo baryon retention—not the detailed subgrid mode—drives the kSZ signal; kSZ predictions are also largely insensitive to reasonable cosmological parameter variations (`D3A`, `Planck`, `LS8`).[^raw]
- **Satellite galaxy boost:** Including satellite galaxies in the mock BOSS selection boosts the stacked galaxy-galaxy lensing profile by up to $\approx 30\%$ and the stacked kSZ profile by up to $\approx 20\%$, with the boost increasing toward lower stellar masses.[^raw]
- **Implications for $S_8$ and tSZ clustering:** Stronger baryonic feedback lowers small-scale matter power and further reduces the mild tension between *Planck*-like cosmologies (`D3A` with $S_8 = 0.815$, `Planck` with $S_8 = 0.833$) and DES Y3 cosmic shear; however, it only marginally improves small-scale agreement and cannot resolve large-scale offsets in the tSZ power spectrum and tSZ–shear cross-spectrum (especially in the `LS8` cosmology with $S_8 = 0.766$).[^raw]
- **Scale difference between X-ray and kSZ:** Lensing-based halo masses show that the BOSS kSZ measurements typically probe gas out to several virial radii, whereas X-ray group/cluster gas-fraction measurements are confined to smaller radii and lower redshifts ($z \lesssim 0.3$).[^raw]

## Key Equations & Formalism

- **Clustering amplitude parameter $S_8$:**
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\mathrm{m}}}{0.3}}$$
  where $\Omega_{\mathrm{m}}$ is the present-day matter density parameter and $\sigma_8$ is the linearly evolved rms variance of the matter density field filtered on an $8\ \mathrm{Mpc}/h$ scale.[^raw]
- **Derived BOSS mean halo mass constraints (from galaxy-galaxy lensing fits):**
  $$\log_{10}\left(\frac{M_{500\mathrm{c}}}{\mathrm{M}_\odot}\right) = 13.53 \pm 0.02\ (\mathrm{CMASS}), \qquad \log_{10}\left(\frac{M_{500\mathrm{c}}}{\mathrm{M}_\odot}\right) = 13.34 \pm 0.04\ (\mathrm{LOWZ}) \quad (2\sigma)$$
  where $M_{500\mathrm{c}}$ is the halo mass within the radius enclosing 500 times the critical density.[^raw]
- **Lightcone HEALPix map pixelization:**
  $$N_{\mathrm{pix}} = 12 N_{\mathrm{side}}^2 = 12 \times 16384^2$$
  where $N_{\mathrm{side}} = 16384$ yields a maximum pixel radius of $13.46\ \mathrm{arcsec}$ in concentric comoving shells of thickness $\Delta z = 0.05$ over $0 \le z \le 3$ (downsampled for ACT beam smoothing because `Healpy` `sphtfunc.smoothing` supports $N_{\mathrm{side}} \le 8192$).[^raw]

*(Note: Full kSZ and galaxy-galaxy lensing estimator equations from the middle sections of the paper were not included in the provided text excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Weak-lensing clustering amplitude, $\sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3}$ | dimensionless |
| $\sigma_8$ | Linearly evolved rms matter density fluctuation in $8\ \mathrm{Mpc}/h$ spheres | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day cosmic matter density parameter | dimensionless |
| $M_{500\mathrm{c}}$ | Halo mass enclosed within overdensity $500\rho_{\mathrm{c}}$ | $\mathrm{M}_\odot$ |
| $m_{\mathrm{gas}}$ | Simulation gas particle mass | $\mathrm{M}_\odot$ ($1.09\times 10^9$ fiducial; $1.34\times 10^8$ in `L1_m8`) |
| $N_{\mathrm{side}}$ | HEALPix angular resolution parameter ($N_{\mathrm{pix}} = 12 N_{\mathrm{side}}^2$) | dimensionless |
| $z$ | Redshift | dimensionless |
| $\Delta z$ | Comoving lightcone shell thickness ($0.05$ for $z=0$–$3$) | dimensionless |
| $L_{\mathrm{box}}$ | Hydrodynamical simulation box side length | $\mathrm{Gpc}$ or $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used

- [FLAMINGO](../entities/flamingo.md) — Suite of $(1\ \mathrm{Gpc})^3$ cosmological hydrodynamical simulations (`D3A`, `Planck`, `LS8` cosmologies; `fgas_±Nσ` and `Jet_fgas_±Nσ` feedback variants; `L1_m8` high-resolution run; plus new `no cooling` and `LS8_fgas-$8\sigma$` runs) and full-sky lightcone HEALPix maps.[^raw]
- [SWIFT](../entities/swift.md) — Cosmological smoothed particle hydrodynamics (SPHENIX SPH scheme) and gravity code used to run FLAMINGO.[^raw]
- [monofonIC](../entities/monofonic.md) — Initial conditions generator for FLAMINGO (with $\delta f$ neutrino implementation).[^raw]
- [HEALPix](../entities/healpix.md) — Full-sky spherical pixelization (`Healpy`) used for on-the-fly lightcone maps.[^raw]
- [Planck](../entities/planck.md) and [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Combined CMB temperature maps used by Schaan et al. (2021) for stacked kSZ measurements.[^raw]
- [BOSS](../entities/boss.md) ([SDSS](../entities/sdss.md)) — Spectroscopic CMASS and LOWZ galaxy samples for stacked kSZ and lensing measurements.[^raw]
- [KiDS](../entities/kids.md) (KiDS-1000) and [DES Y3](../entities/des-y3.md) — Galaxy-galaxy lensing measurements of BOSS CMASS and LOWZ galaxies from Amon et al. (2023) used to calibrate simulated galaxy selection.[^raw]

## Entities Mentioned

- [FLAMINGO](../entities/flamingo.md) — Primary simulation suite analyzed in this work.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Precursor X-ray-calibrated hydrodynamical simulation suite.[^raw]
- **FABLE** (`entities/fable`, candidate) — X-ray-calibrated cosmological hydrodynamical simulation suite.[^raw]
- [Illustris](../entities/illustris.md) and [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulations compared in external DESI Legacy kSZ studies (Hadzhiyska et al. 2024b).[^raw]
- [Planck](../entities/planck.md) — Primary CMB cosmology (`Planck` 2018) and multi-frequency maps for SZ stacking.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — High-resolution CMB experiment combined with *Planck* for kSZ stacking.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — High-resolution CMB experiment referenced alongside ACT for SZ studies.[^raw]
- [SDSS](../entities/sdss.md) and [BOSS](../entities/boss.md) — Source of the CMASS and LOWZ spectroscopic galaxy samples.[^raw]
- [KiDS](../entities/kids.md) and [DES Y3](../entities/des-y3.md) ([DES](../entities/des.md)) — Weak-lensing surveys providing galaxy-galaxy lensing profiles of BOSS galaxies and cosmic shear constraints.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey providing new constraints on hot gas in groups and clusters.[^raw]
- [DESI](../entities/desi.md) — Next-generation spectroscopic survey for future mass- and redshift-binned kSZ stacking.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback ejecting gas from massive haloes and suppressing small-scale matter clustering.[^raw]
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinetic-sz-effect`, candidate) — Velocity-weighted CMB temperature signal proportional to line-of-sight gas momentum and gas mass.[^raw]
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sz-effect`, candidate) — Signal tracing integrated thermal energy density of hot gas, including tSZ power spectrum and tSZ–shear cross-spectrum.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing profiles used to constrain the mean halo mass of BOSS CMASS and LOWZ samples.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Total matter clustering probe sensitive to small-scale baryonic suppression.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Discrepancy between low-redshift LSS $S_8$ measurements and primary CMB predictions.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Assumption of hydrostatic equilibrium in X-ray total mass estimates for gas-fraction calibration.[^raw]
- [Halo Model](../concepts/halo-model.md) — Formalism used in prior kSZ and baryonification studies.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — External cosmological probe combined with primary CMB and DES Y3.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — External LSS probe included in the `D3A` cosmological parameter set.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Large-scale structure probe included in `D3A` and prior feedback comparisons.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Discussed in the context of velocity-reconstruction biases in DESI Legacy kSZ analyses.[^raw]

## Limitations & Caveats

- **Conflict with X-ray group gas fractions:** While `fgas-$8\sigma$` matches the BOSS kSZ profiles, it is inconsistent with local X-ray-selected group and cluster gas-fraction measurements; possible explanations include halo-mass or redshift dependence of feedback, scale dependence (kSZ probes several virial radii vs. inner X-ray radii), or unaccounted-for selection effects/systematics in X-ray or kSZ data.[^raw]
- **Large-scale tSZ tension remains unresolved:** Increasing feedback to match kSZ data does not resolve large-scale offsets in the tSZ power spectrum or tSZ–cosmic shear cross-spectrum, which are dominated by more massive haloes and require further scrutiny of component separation (CIB/radio contamination) and relativistic SZ effects.[^raw]
- **Lightcone downsampling:** Because `Healpy` `sphtfunc.smoothing` is limited to $N_{\mathrm{side}} \le 8192$, the native $N_{\mathrm{side}} = 16384$ lightcone maps must be downsampled prior to ACT beam smoothing.[^raw]
- **Satellite contamination at lower masses:** Satellite galaxies boost stacked lensing ($\approx 30\%$) and kSZ ($\approx 20\%$) profiles for BOSS, and this contamination increases toward lower stellar masses, requiring explicit modelling in future surveys.[^raw]

## Key Figures

- `Pk_sup.pdf` — Matter power spectrum suppression relative to gravity-only/no-feedback baselines across feedback models relevant for cosmic shear.[^raw]
- `Pk_sup_sims.pdf` — Comparison of matter power spectrum suppression across different simulation variants.[^raw]
- `gg_lensing_CMASS_C1_fgas.pdf` — Galaxy-galaxy lensing profile comparison for BOSS CMASS (bin C1) across `fgas` feedback variations.[^raw]
- `gg_lensing_CMASS_C1_other_var.pdf` — Galaxy-galaxy lensing profile comparison for BOSS CMASS (bin C1) across non-`fgas` model variations (e.g., jet AGN, cosmology).[^raw]
- `gg_lensing_CMASS_C1_sSFR_cut.pdf` — Galaxy-galaxy lensing test for BOSS CMASS (bin C1) using combined stellar mass and specific star formation rate selection.[^raw]
- `gg_lensing_CMASS_C2_fgas.pdf` — Galaxy-galaxy lensing profile comparison for BOSS CMASS (bin C2) across `fgas` feedback variations.[^raw]
- `gg_lensing_CMASS_C2_other_var.pdf` — Galaxy-galaxy lensing profile comparison for BOSS CMASS (bin C2) across other model variations.[^raw]
- `gg_lensing_CMASS_C2_sSFR_cut.pdf` — Galaxy-galaxy lensing test for BOSS CMASS (bin C2) with stellar mass + sSFR selection.[^raw]
- `gg_lensing_CMASS_C2_sats_ratio.pdf` — Fractional impact of satellite galaxies on the BOSS CMASS (bin C2) galaxy-galaxy lensing profile.[^raw]
- `gg_lensing_LOWZ_L1_fgas.pdf` — Galaxy-galaxy lensing profile comparison for BOSS LOWZ (bin L1) across `fgas` feedback variations.[^raw]
- `gg_lensing_LOWZ_L1_other_var.pdf` — Galaxy-galaxy lensing profile comparison for BOSS LOWZ (bin L1) across other model variations.[^raw]
- `gg_lensing_LOWZ_L1_sSFR_cut.pdf` — Galaxy-galaxy lensing test for BOSS LOWZ (bin L1) with stellar mass + sSFR selection.[^raw]
- `gg_lensing_LOWZ_L1_sats_ratio.pdf` — Fractional impact of satellite galaxies on the BOSS LOWZ (bin L1) galaxy-galaxy lensing profile.[^raw]
- `gg_lensing_LOWZ_L2_fgas.pdf` — Galaxy-galaxy lensing profile comparison for BOSS LOWZ (bin L2) across `fgas` feedback variations.[^raw]
- `gg_lensing_LOWZ_L2_other_var.pdf` — Galaxy-galaxy lensing profile comparison for BOSS LOWZ (bin L2) across other model variations.[^raw]

[^raw]: McCarthy, Ian G. (2025). "FLAMINGO: combining kinetic SZ effect and galaxy─galaxy lensing measurements to gauge the impact of feedback on large-scale structure." 2025MNRAS.540..143M.
