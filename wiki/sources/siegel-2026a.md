---
type: Source
title: "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters"
description: "Joint analysis of DESI+ACT and SDSS+ACT kSZ profiles, eROSITA eRASS1 X-ray gas fractions, and DES/KiDS/HSC galaxy-galaxy lensing mass calibrations reveals stronger baryon feedback and gas expulsion beyond several R_500 than predicted by fiducial FLAMINGO simulations."
tags: ["cluster-cosmology", "baryonic-feedback", "multiwavelength-calibration"]
aliases: ["2026ApJ..1003..151S", "2509.10455"]
bibcode: "2026ApJ..1003..151S"
arxiv: "2509.10455"
doi: "10.48550/arXiv.2509.10455"
year: 2026
first_author: "Siegel, Jared C."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026ApJ..1003..151S"
sources:
  - id: "raw"
    resource: "../../raw/2026ApJ..1003..151S"
    title: "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters"
    author: "human:siegel"
    last_modified: "2026-01-01T00:00:00Z"
---

# Siegel (2026): Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters

## Summary

This paper presents the first joint analysis of kinetic Sunyaev-Zel'dovich (kSZ) effect profiles, X-ray gas mass fractions, and galaxy-galaxy lensing (GGL) measurements to constrain baryon feedback and gas expulsion in galaxy groups and clusters across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$.[^raw] By combining overlapping weak lensing data from DES, KiDS, and HSC to measure the mean halo masses and satellite fractions of the kSZ and X-ray samples, the authors break key degeneracies between halo mass, satellite fraction, and feedback strength, enabling a like-with-like comparison against the $1\,\mathrm{Gpc}^3$ FLAMINGO hydrodynamical simulation suite.[^raw]

All kSZ and eROSITA X-ray observations are found to be inconsistent with the fiducial FLAMINGO simulation, which was calibrated to pre-eROSITA X-ray gas fractions without full selection-effect corrections.[^raw] Specifically, eROSITA eRASS1 gas fractions are $2\times$ lower than the fiducial FLAMINGO predictions, and the combined kSZ profiles are $>8\sigma$ discrepant.[^raw] In contrast, the strongest-feedback FLAMINGO variant—which achieves enhanced gas depletion beyond several $R_{500}$ via more powerful, less frequent AGN outbursts—provides a good description of the observed gas expulsion and implies a stronger suppression of the matter power spectrum ($\sim 10\%$ at $k = 1\,h\,\mathrm{Mpc}^{-1}$) than most state-of-the-art simulations predict ($\sim 2\%$).[^raw]

## Key Claims & Measurements

- **Fiducial FLAMINGO discrepancy:** eROSITA eRASS1 X-ray gas fractions are $2\times$ lower than the fiducial $1\,\mathrm{Gpc}^3$ FLAMINGO simulation, and the combined SDSS+ACT and DESI+ACT kSZ measurements are $>8\sigma$ discrepant with the fiducial simulation.[^raw]
- **Support for extreme gas expulsion:** The strongest-feedback FLAMINGO variant (calibrated to gas fractions shifted down by $8\sigma$ via more powerful, less frequent AGN outbursts) matches the observed extent and amplitude of gas expulsion across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$.[^raw]
- **DESI+ACT kSZ & GGL calibration (Table 1):** With satellites included and one-sided selection, GGL-calibrated halo masses $\log_{10}(M_{500}/M_\odot)$ and kSZ goodness-of-fit ($\chi^2_\nu$, fiducial vs. strongest feedback) are: BGS $13.31 \pm 0.01$ ($\chi^2_\nu = 2.14$ vs. $1.08$); LRG M1 $12.92 \pm 0.01$ ($\chi^2_\nu = 0.79$ vs. $0.39$); LRG M2 $13.15 \pm 0.01$ ($\chi^2_\nu = 4.68$ vs. $1.48$); LRG M3 $13.41 \pm 0.01$ ($\chi^2_\nu = 15.21$ vs. $4.56$); and LRG M4 $13.81 \pm 0.009$ ($\chi^2_\nu = 22.01$ vs. $6.77$).[^raw]
- **SDSS BOSS+ACT kSZ & GGL calibration (Table 2):** With $n(z)$ marginalized, satellites included, and one-sided selection, GGL-calibrated halo masses $\log_{10}(M_{500}/M_\odot)$ and kSZ $\chi^2_\nu$ (fiducial vs. strongest feedback) are: LOWZ $13.50 \pm 0.01$ ($\chi^2_\nu = 5.54~[5.03\sigma]$ vs. $1.11~[0.92\sigma]$) and CMASS $13.29 \pm 0.03$ ($\chi^2_\nu = 4.89~[4.58\sigma]$ vs. $1.03~[0.83\sigma]$).[^raw]
- **eROSITA eRASS1 GGL mass validation (Table 3):** DES Y3 fiducial and blue-shear GGL masses agree with eRASS1 weak-lensing-calibrated masses across both $0.1 < z < 0.2$ and previously uncalibrated $0.05 < z < 0.1$ bins—for example, in the $0.1 < z < 0.2$ Primary catalog, $\log_{10}\langle M_{500}/M_\odot \rangle = 13.804 \pm 0.009$ (eRASS1) vs. $13.84 \pm 0.07$ (fiducial GGL, one-sided) for the $13.5\text{--}14.0$ bin, and $14.237 \pm 0.004$ vs. $14.19 \pm 0.04$ for the $14.0\text{--}14.5$ bin.[^raw]
- **Matter power suppression implication:** Joint kSZ, X-ray, and GGL constraints point toward stronger suppression of the matter power spectrum ($\sim 10\%$ at $k = 1\,h\,\mathrm{Mpc}^{-1}$) than the $\sim 2\%$ suppression inferred in earlier simulation calibrations.[^raw]

## Key Equations & Formalism

- **Kinetic Sunyaev-Zel'dovich temperature fluctuation:**
  $$\frac{ \Delta T_\mathrm{kSZ} ({\bm \theta}) }{ T_\mathrm{CMB} } = - \sigma_\mathrm{T} \int n_e ({\bm \theta},z) \frac{ v_{e, \mathrm{r}} ({ \bm \theta}, z) }{ c } e^{-\tau({\bm \theta},z)} \frac{d \chi}{1+z}$$
  where $\sigma_\mathrm{T}$ is the Thomson scattering cross-section, $n_e({\bm \theta},z)$ is the electron number density, $v_{e,\mathrm{r}}({\bm \theta},z)$ is the line-of-sight electron peculiar velocity, $\tau({\bm \theta},z)$ is the Thomson optical depth, and $\chi$ is the comoving radial distance.[^raw]

- **Compensated aperture photometry (CAP) filter:**
  $$\mathcal{T}(\theta_d) = \int d^2\theta\, \Delta T_\mathrm{kSZ}(\theta)\, W_{\theta_d}(\theta), \quad W_{\theta_d}(\theta) = \begin{cases} 1 & \text{if } \theta < \theta_d \\ -1 & \text{if } \theta_d \leq \theta \leq \sqrt{2}\theta_d \\ 0 & \text{if } \theta > \sqrt{2}\theta_d \end{cases}$$
  which sums the CMB temperature fluctuation within angular radius $\theta_d$ and subtracts the surrounding annulus between $\theta_d$ and $\sqrt{2}\theta_d$.[^raw]

- **Velocity- and inverse-variance-weighted stacked kSZ estimator:**
  $$\hat{T}_\mathrm{kSZ}(\theta_d) = - \frac{1}{r_{v, \mathrm{bias}}} \frac{ v^\mathrm{rms}_\mathrm{rec} }{c} \frac{ \sum_i \mathcal{T}_i(\theta_d) \left( \frac{v_{i, \mathrm{rec}}}{c}\right) \sigma^{-2}_i }{ \sum_i \left( \frac{v_{i, \mathrm{rec}}}{c}\right)^2 \sigma^{-2}_i }$$
  where $v_{i,\mathrm{rec}}$ is the reconstructed line-of-sight peculiar velocity of galaxy $i$, $v^\mathrm{rms}_\mathrm{rec}$ is its root-mean-square dispersion, $\sigma_i^2$ is the variance in $\mathcal{T}_i(\theta_d)$, and $r_{v,\mathrm{bias}} = \langle v_\mathrm{true} v_\mathrm{rec} \rangle / (v_\mathrm{true}^\mathrm{rms} v_\mathrm{rec}^\mathrm{rms})$ corrects for velocity reconstruction bias.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Halo mass within radius enclosing $500\times$ critical density | $M_\odot$ |
| $R_{500}$ | Halo radius enclosing $500\times$ critical density | $\mathrm{Mpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $\Delta T_\mathrm{kSZ}$ | CMB temperature fluctuation from the kSZ effect | $\mu\mathrm{K}$ |
| $T_\mathrm{CMB}$ | Mean CMB temperature | $\mathrm{K}$ |
| $\sigma_\mathrm{T}$ | Thomson scattering cross-section | $\mathrm{cm}^2$ |
| $n_e$ | Free electron number density | $\mathrm{cm}^{-3}$ |
| $v_{e,\mathrm{r}}$ | Line-of-sight electron peculiar velocity | $\mathrm{km\,s^{-1}}$ |
| $\tau$ | Thomson scattering optical depth | dimensionless |
| $\theta_d$ | Compensated aperture photometry filter radius | $\mathrm{arcmin}$ |
| $\mathcal{T}(\theta_d)$ | CAP-filtered kSZ temperature fluctuation | $\mu\mathrm{K}\,\mathrm{arcmin}^2$ |
| $r_{v,\mathrm{bias}}$ | Peculiar velocity reconstruction correlation bias | dimensionless |
| $\chi^2_\nu$ | Reduced chi-squared goodness-of-fit statistic | dimensionless |

## Data, Mocks & Tools Used

- [DESI](../entities/desi.md) — DR1 spectroscopic BGS ($96{,}000$ galaxies, $0.1 < z < 0.4$) and LRG ($0.4 < z < 1.1$, four stellar mass bins) samples, plus Legacy Imaging Survey photometric LRGs in the appendix.[^raw]
- [SDSS](../entities/sdss.md) / [BOSS](../entities/boss.md) — DR10 LOWZ ($\sim 140{,}000$ galaxies, $0.15 < z < 0.4$) and CMASS ($\sim 350{,}000$ galaxies, $0.4 < z < 0.8$) spectroscopic samples.[^raw]
- [ACT](../entities/act.md) & [Planck](../entities/planck.md) — ACT DR5 ($150\,\mathrm{GHz}$, $1.3'$ beam) + Planck maps for BOSS kSZ, and ACT DR6 ($90, 150, 220\,\mathrm{GHz}$) + Planck hILC map ($1.6'$ FWHM beam) for DESI kSZ.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — eRASS1 catalog ($>12{,}000$ groups and clusters; $5{,}249$-cluster cosmology sample) with **MBProj2D** forward-modeled gas density profiles and **eROMaPPer** (`entities/erompper`, candidate) optical confirmation.[^raw]
- [DES](../entities/des.md) ([DES Y3](../entities/des-y3.md)), [KiDS](../entities/kids.md), & [HSC](../entities/hsc.md) — Weak lensing shape catalogs (including DES Y3 fiducial and blue shear) used for GGL mean halo mass calibration.[^raw]
- [FLAMINGO](../entities/flamingo.md) — $1\,\mathrm{Gpc}^3$ intermediate-resolution hydrodynamical simulation suite ($m_\mathrm{gas} = 1.09 \times 10^9\,M_\odot$, $2 \times 1800^3$ gas/DM particles, $1000^3$ neutrino particles) across fiducial and $N\sigma$ ($N \in [2,4,8]$) feedback variants.[^raw]

## Entities Mentioned

- [DESI](../entities/desi.md) — Spectroscopic BGS and LRG tracers and Legacy Imaging photometric LRGs for kSZ stacks.
- [SDSS](../entities/sdss.md) — Parent survey of the BOSS LOWZ and CMASS galaxy samples.
- [BOSS](../entities/boss.md) — DR10 LOWZ and CMASS spectroscopic kSZ samples.
- [ACT](../entities/act.md) — DR5 and DR6 high-resolution CMB temperature maps for kSZ measurements.
- [Planck](../entities/planck.md) — Combined with ACT in hILC and DR5 CMB temperature maps.
- [SRG/eROSITA](../entities/erosita.md) — eRASS1 X-ray group and cluster gas mass fractions and catalog.
- **eROMaPPer** (`entities/erompper`, candidate) — Optical cluster confirmation and photometric redshift algorithm for eRASS1.
- [DES](../entities/des.md) / [DES Y3](../entities/des-y3.md) — Weak lensing shear catalogs (fiducial and blue shear) for GGL halo mass calibration and cosmology baseline for FLAMINGO.
- [KiDS](../entities/kids.md) — Overlapping weak lensing data for GGL mass calibration.
- [HSC](../entities/hsc.md) — Overlapping weak lensing data for GGL mass calibration.
- [FLAMINGO](../entities/flamingo.md) — $1\,\mathrm{Gpc}^3$ cosmological hydrodynamical simulation suite with varied AGN feedback strength.

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN-driven gas expulsion beyond several $R_{500}$ and its impact on matter power spectrum suppression.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Implications of extreme gas expulsion for small-scale matter power suppression ($k > 0.1\,h\,\mathrm{Mpc}^{-1}$).
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing profiles used to calibrate mean halo masses $M_{500}$ and satellite fractions.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Jointly combining kSZ, X-ray gas fractions, and weak lensing shear to break mass-feedback degeneracies.
- [Halo Model](../concepts/halo-model.md) — Interpreting 1-halo and 2-halo gas and matter profiles around centrals and satellites.
- [Miscentering](../concepts/miscentering.md) — Accounted for in eRASS1 weak-lensing mass calibration.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used in eROMaPPer ($\delta z / (1+z) \lesssim 0.005$) and the DESI photometric LRG kSZ appendix analysis.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Context for $\sim 10\%$ matter power suppression inferred from weak lensing observations.
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) — Velocity-weighted CMB temperature stacking probing ionized gas density out to large radii.

## Limitations & Caveats

- **High-mass spectroscopic vs. photometric LRG tension:** The two highest stellar-mass spectroscopic DESI LRG bins (M3 and M4) appear to require even stronger feedback than the strongest ($8\sigma$) FLAMINGO variant, whereas photometric DESI LRG measurements do not show this excess; consequently, M3 and M4 are omitted from the primary conclusions pending further study of observational uncertainties and simulation matching systematics.[^raw]
- **Velocity reconstruction bias uncertainty:** Stacked kSZ amplitudes depend inversely on $r_{v,\mathrm{bias}}$ ($0.64$ with $3\%$ uncertainty for BGS; $0.65$ with $2\%$ uncertainty for DESI LRGs; $0.7$ for BOSS).[^raw]
- **tSZ contamination mitigation:** Both BOSS and DESI kSZ stacks require masking or excluding the most massive halos ($M_\mathrm{virial} > 10^{14}\,M_\odot$ or temperature outliers) to avoid thermal Sunyaev-Zel'dovich contamination.[^raw]
- **Satellite fraction and selection modeling:** Inferred halo masses and GGL $\chi^2_\nu$ depend sensitively on whether satellites are included and whether one-sided or log-normal mass selection is assumed.[^raw]

## Key Figures

- `ksz_dependence.pdf` — Simulated FLAMINGO kSZ profiles across redshift, halo mass, and feedback strength, illustrating the degeneracy between feedback strength and mean redshift/mass in normalized profile shapes.[^raw]
- `desi_ksz_summary.pdf` — Summary of DESI+ACT kSZ profile comparisons against FLAMINGO feedback variants.[^raw]
- `desi_ksz_summary_lrg.pdf` — DESI+ACT LRG kSZ profiles across stellar mass bins compared with FLAMINGO simulations.[^raw]
- `desi_ggl_summary.pdf` — DESI galaxy-galaxy lensing measurements and FLAMINGO calibration fits.[^raw]
- `ggl_comparison.pdf` — Comparison of GGL profiles across weak lensing surveys and simulation selections.[^raw]
- `nofz.pdf` — Redshift distributions $n(z)$ of the galaxy samples used in the GGL and kSZ analyses.[^raw]
- `summary_halomass_and_z.pdf` — Overview of the mean halo masses $M_{500}$ and redshift coverage spanned by the kSZ, X-ray, and GGL samples.[^raw]
- `wl_calibrated_xray.pdf` — eROSITA X-ray gas mass fractions with weak-lensing-calibrated halo masses compared to FLAMINGO.[^raw]
- `xray_wl_calibration.pdf` — Validation of eROSITA eRASS1 cluster masses against DES Y3 galaxy-galaxy lensing measurements.[^raw]

[^raw]: Siegel, Jared C. (2026). "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters." 2026ApJ..1003..151S.
