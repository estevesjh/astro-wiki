---
type: Source
title: "Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies"
description: "Detects the stacked kinematic Sunyaev-Zel'dovich (kSZ) signal at 13σ using ACT DR6 temperature maps and DESI DR10/DR9 photometric luminous red galaxies, finding gas profiles more extended than dark matter and favoring strong baryonic feedback over IllustrisTNG."
tags: ["cosmology", "baryonic-feedback", "ksz-effect"]
aliases: ["2025PhRvD.112h3509H", "2407.07152"]
bibcode: "2025PhRvD.112h3509H"
arxiv: "2407.07152"
doi: "10.48550/arXiv.2407.07152"
year: 2025
first_author: "Hadzhiyska, B."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.112h3509H"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.112h3509H"
    title: "Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies"
    author: "human:hadzhiyska"
    last_modified: "2025-01-01T00:00:00Z"
---

# Hadzhiyska (2025): Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies

## Summary
This paper presents the highest signal-to-noise stacked kinematic Sunyaev-Zel'dovich (kSZ) measurement to date, detecting the signal at $13\sigma$ by combining harmonic-space Internal Linear Combination (hILC) cosmic microwave background (CMB) temperature maps from Data Release 6 (DR6) of the [Atacama Cosmology Telescope (ACT)](../entities/act.md) with photometric Luminous Red Galaxies (LRGs) from the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) Legacy Imaging Survey.[^raw] This is the first analysis to reconstruct galaxy peculiar velocities for stacked kSZ measurements using photometric redshifts rather than spectroscopic redshifts, enabling much larger galaxy samples across four tomographic bins spanning $0.4 \le z \le 1.024$.[^raw]

Across both the Main LRG and higher-density Extended LRG samples in Data Release 10 (DR10) and Data Release 9 (DR9), the measured kSZ profiles show strong evidence that baryonic gas is significantly more extended than the underlying dark matter distribution.[^raw] At $z \lesssim 1$, the inferred level of [Baryonic Feedback](../concepts/baryonic-feedback.md) disfavors low-feedback hydrodynamical models such as [IllustrisTNG](../entities/illustristng.md) in favor of higher-feedback models such as [Illustris](../entities/illustris.md), offering a potential pathway to alleviate the [S8 Tension](../concepts/s8-tension.md) and the "Lensing is low" discrepancy as well as addressing the "missing baryon" problem.[^raw]

## Key Claims & Measurements
- **13σ kSZ Detection:** Stacking ACT DR6 hILC temperature maps on DESI photometric LRGs yields a $13\sigma$ detection of the kSZ effect, the highest signal-to-noise stacked kSZ measurement to date.[^raw]
- **Baryonic Feedback Preference:** At $z \lesssim 1$, the measured gas distribution is more spread out than the dark matter and disfavors low-feedback models like [IllustrisTNG](../entities/illustristng.md) compared with high-feedback models like [Illustris](../entities/illustris.md).[^raw]
- **DR10 Fiducial Extended LRG Sample:** Across $5,931,939$ galaxies ($z_{\rm mean} = 0.75$) with outlier and photo-$z$ corrections applied, the stacked measurement achieves $\chi^2_{\rm null} = 151.2$, ${\rm SNR}_{\rm DM} = 36.9$, and ${\rm SNR}_{\rm null} = 11.6$ across four tomographic bins: $[0.4, 0.54]$ ($z_{\rm mean}=0.47$, $856,537$ galaxies, ${\rm SNR}_{\rm null}=5.0$), $[0.54, 0.713]$ ($z_{\rm mean}=0.63$, $1,422,411$ galaxies, ${\rm SNR}_{\rm null}=6.0$), $[0.713, 0.86]$ ($z_{\rm mean}=0.79$, $1,951,646$ galaxies, ${\rm SNR}_{\rm null}=8.2$), and $[0.86, 1.024]$ ($z_{\rm mean}=0.92$, $1,690,171$ galaxies, ${\rm SNR}_{\rm null}=4.6$).[^raw]
- **DR10 Fiducial Main LRG Sample:** Across $2,438,749$ galaxies ($z_{\rm mean} = 0.73$), the fiducial measurement achieves $\chi^2_{\rm null} = 126.2$, ${\rm SNR}_{\rm DM} = 33.8$, and ${\rm SNR}_{\rm null} = 10.5$, with bin-by-bin ${\rm SNR}_{\rm null}$ values of $4.3$, $7.1$, $7.3$, and $3.2$.[^raw]
- **DR10 Photo-$z$ Correction Only:** Without outlier removal, Extended all ($6,014,557$ galaxies) yields $\chi^2_{\rm null} = 164.8$, ${\rm SNR}_{\rm DM} = 38.4$, and ${\rm SNR}_{\rm null} = 12.1$, while Main all ($2,465,593$ galaxies) yields $\chi^2_{\rm null} = 145.4$, ${\rm SNR}_{\rm DM} = 36.0$, and ${\rm SNR}_{\rm null} = 11.2$.[^raw]
- **DR9 Comparison:** Using DR9 LRGs (fiducial), Extended all ($6,697,792$ galaxies, $z_{\rm mean}=0.75$) yields $\chi^2_{\rm null} = 98.7$, ${\rm SNR}_{\rm DM} = 29.3$, and ${\rm SNR}_{\rm null} = 9.1$, and Main all ($2,840,853$ galaxies, $z_{\rm mean}=0.74$) yields $\chi^2_{\rm null} = 98.2$, ${\rm SNR}_{\rm DM} = 30.0$, and ${\rm SNR}_{\rm null} = 9.4$; DR10 outperforms DR9 especially in the higher-redshift bins due to $i$-band photometric redshift constraints ($\texttt{Z\_PHOT\_MEDIAN\_I}$).[^raw]

## Key Equations & Formalism
*(Note: Detailed kSZ estimator and CAP filter equations lie in the truncated middle sections of the raw text; only relations explicitly present in the available excerpt are listed below.)*

- **Clumpiness Parameter ($S_8$):**
  $$S_8 \equiv \sigma_8 \left(\frac{\Omega_m}{0.3}\right)^{1/2}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8\,h^{-1}\,\mathrm{Mpc}$ scales and $\Omega_m$ is the matter density parameter.[^raw]
- **Photometric Redshift Error Cut:**
  $$\sigma_{z,{\rm max}} = 0.05 (1+z)$$
  applied alongside calibrated photo-$z$ samples with mean error $\sigma_z/(1+z) \lesssim 0.02$, removing $\sim 3\%$ of galaxies with anomalously large redshift uncertainties.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Weak lensing clumpiness parameter, $\sigma_8(\Omega_m/0.3)^{1/2}$ | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $z$ | Galaxy redshift | dimensionless |
| $z_{\rm mean}$ | Mean redshift of a tomographic LRG bin | dimensionless |
| $\sigma_z$ | Estimated photometric redshift uncertainty | dimensionless |
| $\sigma_{z,{\rm max}}$ | Maximum allowed photo-$z$ uncertainty cut, $0.05(1+z)$ | dimensionless |
| $\chi^2_{\rm null}$ | Chi-squared statistic against the null (zero kSZ) hypothesis | dimensionless |
| ${\rm SNR}_{\rm DM}$ | Signal-to-noise ratio relative to a dark-matter-tracing gas model | dimensionless |
| ${\rm SNR}_{\rm null}$ | Detection signal-to-noise ratio relative to the null hypothesis | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6 night-time observations (2017–2021) at f090 (77–112 GHz), f150 (124–172 GHz), and f220 (182–277 GHz) with $\sim 1.5\text{ arcmin}$ resolution, combined into hILC maps.[^raw]
- [Planck](../entities/planck.md) — $\sim 5\text{ arcmin}$ CMB data incorporated on large scales in the ACT DR6 hILC map.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DR9 and DR10 photometric Main and Extended LRG catalogs with photo-$z$ calibrated against DESI spectroscopic redshifts.[^raw]
- [DECaLS](../entities/decals.md) — Parent optical/mid-infrared imaging component of the DESI Legacy Imaging Survey.[^raw]
- **MzLS (Mayall z-band Legacy Survey)** (`entities/mzls`, candidate) — Parent imaging survey for the DESI Legacy Imaging Survey.[^raw]
- **BASS (Beijing-Arizona Sky Survey)** (`entities/bass`, candidate) — Parent imaging survey for the DESI Legacy Imaging Survey.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Low-feedback hydrodynamical simulation compared against the measured kSZ profiles.[^raw]
- [Illustris](../entities/illustris.md) — High-feedback hydrodynamical simulation compared against the measured kSZ profiles.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB temperature map source (DR6 hILC)[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — LRG photometric sample and spectroscopic photo-$z$ calibration[^raw]
- [DECaLS](../entities/decals.md) — Component of the DESI Legacy Imaging Survey[^raw]
- [Planck](../entities/planck.md) — Large-scale CMB component in the hILC map[^raw]
- [IllustrisTNG](../entities/illustristng.md) — State-of-the-art low-feedback hydrodynamical simulation reference[^raw]
- [Illustris](../entities/illustris.md) — Original high-feedback hydrodynamical simulation reference[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation weak lensing survey motivated in the introduction[^raw]
- [Euclid](../entities/euclid.md) — Next-generation weak lensing survey motivated in the introduction[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Next-generation weak lensing survey motivated in the introduction[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Central physical mechanism probed via gas expulsion in galaxy groups and clusters[^raw]
- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — Primary observable tracing line-of-sight electron density weighted by peculiar velocity[^raw]
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/tsz-effect`, candidate) — Complementary SZ probe of integrated electron pressure[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used for the first time in velocity reconstruction for stacked kSZ measurements[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Weak lensing vs. CMB discrepancy potentially alleviated by stronger baryonic feedback[^raw]
- [Halo Model](../concepts/halo-model.md) — Referenced via two-halo correlated structure in CAP filter profile interpretation[^raw]

## Limitations & Caveats
- **Photometric Redshift Errors & Outliers:** Galaxies with large photo-$z$ uncertainties dilute the reconstructed density and velocity field; imposing $\sigma_{z,{\rm max}} = 0.05(1+z)$ removes $\sim 3\%$ of objects, though residual photo-$z$ tails remain largest in the third tomographic bin ($0.713 < z < 0.86$).[^raw]
- **Asymmetric Velocity Reconstruction in Bin 3:** The third photometric bin exhibits a slightly asymmetric reconstructed velocity distribution prior to fiducial cleaning, likely due to masking or photo-$z$ miscalibration, and shows the largest redshift distribution tails.[^raw]
- **Large-Scale Primary CMB Noise:** When using compensated aperture photometry (CAP) filters, noise on large angular scales is highly correlated and dominated by primary CMB variance, while correlated two-halo structure causes profiles to continue rising mildly with radius.[^raw]
- **DR9 vs. DR10 $i$-Band Coverage:** Not all DR9 galaxies have $i$-band measurements in DR10, reducing sample counts in the lowest two bins relative to DR9 even though DR10 photo-$z$ accuracy improves higher-redshift kSZ detections.[^raw]

## Key Figures
- `StackedMaps_ksz_uniformweight.png` — Stacked kSZ temperature map with uniform weighting.[^raw]
- `main_dr10.pdf` — Fiducial stacked kSZ profiles for the DR10 Main LRG sample.[^raw]
- `extended_dr10.pdf` — Fiducial stacked kSZ profiles for the DR10 Extended LRG sample.[^raw]
- `main_dr10_corr.pdf` — DR10 Main LRG stacked kSZ profiles with outlier correction only.[^raw]
- `extended_dr10_corr.pdf` — DR10 Extended LRG stacked kSZ profiles with outlier correction only.[^raw]
- `main_dr10_sigz.pdf` — DR10 Main LRG stacked kSZ profiles with photo-$z$ error correction only.[^raw]
- `extended_dr10_sigz.pdf` — DR10 Extended LRG stacked kSZ profiles with photo-$z$ error correction only.[^raw]
- `main_dr10_corr_sigz.pdf` — DR10 Main LRG comparison of fiducial cleaned vs. uncorrected kSZ profiles.[^raw]
- `extended_dr10_corr_sigz.pdf` — DR10 Extended LRG comparison of fiducial cleaned vs. uncorrected kSZ profiles.[^raw]
- `kSZ_CMASS.pdf` — Comparison with CMASS kSZ measurements.[^raw]
- `kSZ_corr.png` — Correlation structure of the kSZ profile measurements.[^raw]
- `kSZ_mass.pdf` — Mass dependence or halo mass comparison of the kSZ signal.[^raw]
- `kSZ_null.pdf` — Null-test diagnostics for the stacked kSZ measurement.[^raw]
- `kSZ_sim.pdf` — Comparison of measured kSZ profiles against hydrodynamical simulations.[^raw]
- `power_ratio.png` — Ratio of matter power spectra illustrating baryonic feedback suppression.[^raw]

[^raw]: Hadzhiyska, B. (2025). "Evidence for large baryonic feedback at low and intermediate redshifts from kinematic Sunyaev-Zel'dovich observations with ACT and DESI photometric galaxies." 2025PhRvD.112h3509H.
