---
type: Source
title: "The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters"
description: "Cross-calibration of eROSITA and XMM-Newton X-ray temperatures, luminosities, and optical-X-ray scaling relations using 114 DES Y3 redMaPPer galaxy clusters."
tags: ["clusters", "xray-cross-calibration", "scaling-relations"]
aliases: ["2026MNRAS.tmp.1824P", "2610.16741"]
bibcode: "2026MNRAS.tmp.1824P"
arxiv: "2610.16741"
doi: "10.1093/mnras/stag1968"
year: 2026
first_author: "Pilling, J. E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.tmp.1824P"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.tmp.1824P"
    title: "The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters"
    author: "human:pilling"
    last_modified: "2026-01-01T00:00:00Z"
---

# Pilling (2026): The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters

## Summary
This paper presents a cross-calibration between the [eROSITA](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md) X-ray observatories using galaxy clusters selected by [redMaPPer](../entities/redmapper.md) in the first three years of the Dark Energy Survey ([DES Year 3](../entities/des-y3.md)). Extending the **XGA** (`entities/xga`, candidate) Python package—together with **DAXA** (`entities/daxa`, candidate) for archival data retrieval and [eSASS](../entities/esass.md) processing—to support [eROSITA](../entities/erosita.md) observations, the authors apply a unified methodology to measure X-ray temperatures ($T_{\rm X}$) and luminosities ($L_{\rm X, soft}$ and $L_{\rm X, bol}$) from both telescopes.[^raw]

The [eROSITA](../entities/erosita.md) pipeline is first validated against a deep ($\sim$80,000 s) pointed CAL-PV observation of A3158 (observation ID 700177 at $z = 0.059$), recovering radial temperature, gas density, and hydrostatic mass profiles consistent with [XMM-Newton](../entities/xmm-newton.md) and previous work, and against survey-mode samples from **eeHIFLUGCS** (`entities/eehiflugcs`, candidate) (119 clusters with core-excluded $T_{\rm X}^{\rm CE}$) and the **eRASS1** (`entities/erass1`, candidate) cluster catalogue. Applying **XGA** (`entities/xga`, candidate) to 114 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters detected in both [XMM Cluster Survey (XCS)](../entities/xcs.md) and **eRASS1** (`entities/erass1`, candidate) (the DES-XCS-eRO sample), the study quantifies systematic instrument offsets in $L_{\rm X, soft}$, $L_{\rm X, bol}$, and $T_{\rm X}$, and compares the resulting $L_{\rm X, soft}$–$\lambda_{\rm RM}$ and $T_{\rm X}$–$\lambda_{\rm RM}$ scaling relations.[^raw]

The authors find that [XMM-Newton](../entities/xmm-newton.md) yields systematically higher global temperatures ($28 \pm 7\%$ higher on average) and luminosities ($19 \pm 6\%$ higher in $L_{\rm X, soft}$ and $34 \pm 7\%$ higher in $L_{\rm X, bol}$ for a fixed-slope power-law fit) than [eROSITA](../entities/erosita.md). While the $L_{\rm X, soft}$–$\lambda_{\rm RM}$ scaling relation shows minimal difference between observatories, $T_{\rm X}$–$\lambda_{\rm RM}$ exhibits a clear normalisation offset (most pronounced at high richness) with slopes consistent within $1\sigma$, providing an empirical bridge for combining [eROSITA](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md) follow-up in optical and Sunyaev–Zel'dovich cluster cosmology.[^raw]

## Key Claims & Measurements
- **Sample sizes:** Matching the volume-limited [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) catalogue (21,092 clusters, $0.1 < z < 0.93$, $20 < \lambda < 222$) to [XCS](../entities/xcs.md) ($\simeq 325$ matches) and **eRASS1** (`entities/erass1`, candidate) ($\sim 1,700$ matches) yields 114 overlapping DES-XCS-eRO clusters; for validation, 119 **eeHIFLUGCS** (`entities/eehiflugcs`, candidate) clusters with [eROSITA](../entities/erosita.md) $T_{\rm X}^{\rm CE}$ in $[0.2\text{--}0.5]\,R_{500}$ are also analysed.[^raw]
- **Yield of X-ray measurements in DES-XCS-eRO:** **XGA** (`entities/xga`, candidate) measures $L_{\rm X, soft}$ (0.5–2.0 keV) for 76 clusters with [eROSITA](../entities/erosita.md) and 105 with [XMM-Newton](../entities/xmm-newton.md), and $T_{\rm X}$ within $R_{500}$ for 47 ([eROSITA](../entities/erosita.md)) and 103 ([XMM-Newton](../entities/xmm-newton.md)) clusters before applying a 150-count minimum cut on [eROSITA](../entities/erosita.md) for temperature cross-calibration.[^raw]
- **Temperature cross-calibration:** Across the DES-XCS-eRO sample, [XMM-Newton](../entities/xmm-newton.md) measures global $T_{\rm X}$ values $28 \pm 7\%$ higher than [eROSITA](../entities/erosita.md) on average, with no detected $T_{\rm X}$-dependence in the offset.[^raw]
- **Luminosity cross-calibration (fixed slope):** [XMM-Newton](../entities/xmm-newton.md) measures $19 \pm 6\%$ higher $L_{\rm X, soft}$ (0.5–2.0 keV) and $34 \pm 7\%$ higher $L_{\rm X, bol}$ (0.1–10.0 keV) than [eROSITA](../entities/erosita.md).[^raw]
- **Luminosity cross-calibration (free slope):** Allowing the power-law slope to vary reveals luminosity-dependent offsets: [XMM-Newton](../entities/xmm-newton.md) is $18 \pm 5\%$ higher at $L_{\rm X, soft} = 2 \times 10^{44}\ \mathrm{erg\ s^{-1}}$ and consistent with [eROSITA](../entities/erosita.md) at $8 \times 10^{44}\ \mathrm{erg\ s^{-1}}$, while $L_{\rm X, bol}$ offsets decrease from $50 \pm 10\%$ at $2 \times 10^{44}\ \mathrm{erg\ s^{-1}}$ to $26 \pm 8\%$ at $8 \times 10^{44}\ \mathrm{erg\ s^{-1}}$.[^raw]
- **Energy-band test:** Restricting spectral fits to the soft band (0.4–5.0 keV) yields 37 successful $T_{\rm X}$ measurements with a $30 \pm 10\%$ offset at an [eROSITA](../entities/erosita.md) $T_{\rm X}$ of 3 keV and a slope of $1.0 \pm 0.2$, consistent with the full 0.3–7.9 keV band; the hard band (1.5–7.0 keV) yields only 11 successful measurements due to [eROSITA](../entities/erosita.md)'s declining effective area above $\sim 2$ keV.[^raw]
- **Optical–X-ray scaling relations:** $L_{\rm X, soft}$–$\lambda_{\rm RM}$ shows minimal difference between [eROSITA](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md), whereas $T_{\rm X}$–$\lambda_{\rm RM}$ displays a significant normalisation offset (particularly at high richness) with slopes consistent within $1\sigma$; the intrinsic/total scatter on $L_{\rm X, soft}$–$\lambda_{\rm RM}$ is at least a factor of 2 larger than on $T_{\rm X}$–$\lambda_{\rm RM}$.[^raw]
- **ACT DR6 overlap:** Out of 10,040 clusters in [ACT](../entities/act.md) DR6, 1,904 match **eRASS1** (`entities/erass1`, candidate) and 712 match an extended [XCS](../entities/xcs.md) source, with 251 clusters in common.[^raw]

## Key Equations & Formalism
- **redMaPPer richness aperture radius:**
  $$R_\lambda = 1.0\,h^{-1}\,\mathrm{Mpc}\,\left(\frac{\lambda}{100}\right)^{0.2}$$
  where $\lambda$ (denoted $\lambda_{\rm RM}$) is the probabilistic cluster richness summed over member galaxies within $R_\lambda$.[^raw]
- **Spectral temperature quality criterion:**
  $$\frac{\Delta T_{\rm X}}{T_{\rm X}} < 0.8$$
  where $\Delta T_{\rm X}$ is the measurement uncertainty on the global X-ray temperature $T_{\rm X}$ measured within $R_{500}$, used to filter reliable fits in the energy-band cross-calibration tests.[^raw]
- **Baseline flat $\Lambda$CDM cosmology:**
  $$\Omega_M = 0.3, \quad \Omega_\Lambda = 0.7, \quad H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$$
  assumed throughout all **XGA** (`entities/xga`, candidate) profile and scaling-relation analyses.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$, $\lambda_{\rm RM}$ | redMaPPer optical cluster richness | dimensionless |
| $R_\lambda$ | redMaPPer cluster scale radius | $h^{-1}\,\mathrm{Mpc}$ |
| $R_{500}$ | Radius enclosing $500\times$ critical density of the Universe at cluster redshift | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $T_{\rm X}$ | Global spectroscopic X-ray temperature within $R_{500}$ | $\mathrm{keV}$ |
| $T_{\rm X}^{\rm CE}$ | Core-excluded annular X-ray temperature in $[0.2\text{--}0.5]\,R_{500}$ | $\mathrm{keV}$ |
| $L_{\rm X, soft}$ | Soft-band X-ray luminosity (0.5–2.0 keV) | $\mathrm{erg\ s^{-1}}$ |
| $L_{\rm X, bol}$ | Bolometric-band X-ray luminosity (0.1–10.0 keV) | $\mathrm{erg\ s^{-1}}$ |
| $z$ | Cluster redshift | dimensionless |
| $\texttt{EXT}$ | eRASS1 source extent (beta-model core size) | $\mathrm{arcsec}$ |
| $\mathcal{L}_{\rm ext}$ | eRASS1 source extent likelihood | dimensionless |

## Data, Mocks & Tools Used
- [eROSITA](../entities/erosita.md) / **eRASS1** (`entities/erass1`, candidate) — All-sky survey data (western galactic hemisphere, $20,626.5\ \mathrm{deg}^2$) and CAL-PV pointed observation of A3158 (obsID 700177).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) / [XMM Cluster Survey (XCS)](../entities/xcs.md) — Archival pointed and serendipitous observations processed with the XCS pipeline and **XMM-Newton SAS** (`entities/xmm-sas`, candidate) v22.1.0, using XAPA/`WAVDETECT` for source masking.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — Volume-limited [redMaPPer](../entities/redmapper.md) cluster catalogue (21,092 clusters) observed with [DECam](../entities/decam.md).[^raw]
- **XGA** (`entities/xga`, candidate) — Open-source Python package extended to support [eROSITA](../entities/erosita.md) alongside [XMM-Newton](../entities/xmm-newton.md) for uniform spectral, luminosity, and hydrostatic profile extraction.[^raw]
- **DAXA** (`entities/daxa`, candidate) — Archival X-ray data acquisition and preprocessing wrapper calling [eSASS](../entities/esass.md) (`FLAREGTI`, `EVTOOL`).[^raw]
- **eeHIFLUGCS** (`entities/eehiflugcs`, candidate) — Flux-limited ($F_{\rm X}[0.1\text{--}2.4\ \mathrm{keV}] \ge 5 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$) cluster sample drawn from [MCXC](../entities/mcxc.md) used to validate survey-mode $T_{\rm X}^{\rm CE}$ measurements.[^raw]

## Entities Mentioned
- [eROSITA](../entities/erosita.md) — Primary X-ray survey and CAL-PV telescope calibrated against XMM-Newton.
- [XMM-Newton](../entities/xmm-newton.md) — Reference X-ray observatory used for cross-calibration.
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — Source of processed XMM-Newton cluster observations and source masks.
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical survey providing the [DES Year 3](../entities/des-y3.md) cluster sample and earlier [DES Year 1](../entities/des-y1.md) cosmology context.
- [DECam](../entities/decam.md) — 570-megapixel camera used for DES imaging.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder defining $\lambda_{\rm RM}$ and cluster centres.
- [eSASS](../entities/esass.md) — Official eROSITA data reduction software invoked via **DAXA** (`entities/daxa`, candidate).
- [MCXC](../entities/mcxc.md) — Parent meta-catalogue for the **eeHIFLUGCS** (`entities/eehiflugcs`, candidate) validation sample.
- [Chandra](../entities/chandra.md) — X-ray observatory referenced in prior cross-calibration and scaling-relation studies.
- [Planck](../entities/planck.md) — CMB experiment referenced in context of [DES Year 1](../entities/des-y1.md) cluster cosmology tension.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ survey whose DR6 cluster catalogue overlaps with eRASS1 and XCS.
- [Euclid](../entities/euclid.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Forthcoming optical surveys requiring well-calibrated cluster scaling relations.
- **NuSTAR** (`entities/nustar`, candidate), [Swift](../entities/swift.md), and **XRISM** (`entities/xrism`, candidate) — X-ray missions supported by **DAXA** (`entities/daxa`, candidate) or cited for cross-calibration.

## Concepts Covered
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-calibrating [eROSITA](../entities/erosita.md) and [XMM-Newton](../entities/xmm-newton.md) $T_{\rm X}$ and $L_{\rm X}$ measurements on a matched optical sample.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Empirical $L_{\rm X, soft}$–$\lambda_{\rm RM}$ and $T_{\rm X}$–$\lambda_{\rm RM}$ scaling relations and their instrument-dependent normalisations.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda_{\rm RM}$ and scale radius $R_\lambda$ from [redMaPPer](../entities/redmapper.md).
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Role of X-ray follow-up and scatter characterisation in cluster abundance cosmology.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Hydrostatic mass profile recovery for A3158 and spectroscopic $T_{\rm X}$ biases from multi-temperature ICM structure.
- [Miscentering](../concepts/miscentering.md) — Use of X-ray centroids to characterise optical cluster miscentering.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Stacked weak-lensing mass calibration context for DES cluster cosmology.
- [S8 Tension](../concepts/s8-tension.md) — $\Omega_M$–$\sigma_8$ tension between [DES Year 1](../entities/des-y1.md) clusters, $3\times 2$pt, and [Planck](../entities/planck.md).
- [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Percolation](../concepts/percolation.md) — Low-richness ($\lambda < 30$) selection/lensing systematics and redMaPPer percolation definition.
- [Halo Mass Function](../concepts/halo-mass-function.md) and [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cosmological sensitivity of halo abundance and iterative red-sequence photo-$z$ estimation.

## Limitations & Caveats
- **Core inclusion & multi-temperature ICM:** Due to limited photon counts in **eRASS1** (`entities/erass1`, candidate), global $T_{\rm X}$ fits do not exclude the cluster core and assume a single-temperature ICM; because [eROSITA](../entities/erosita.md)'s effective area drops sharply above $\sim 2$ keV relative to [XMM-Newton](../entities/xmm-newton.md), cooler gas components bias [eROSITA](../entities/erosita.md) single-temperature fits low, though simulated two-temperature tests in prior work suggest this accounts for $\lesssim 20\%$ rather than the full $28 \pm 7\%$ offset.[^raw]
- **Unconstrained hard-band calibration:** Only 11 clusters pass the $\Delta T_{\rm X} / T_{\rm X} < 0.8$ quality cut in the 1.5–7.0 keV hard band due to [eROSITA](../entities/erosita.md)'s low high-energy sensitivity, preventing firm conclusions on effective-area calibration errors at hard X-ray energies with eRASS1 depth alone.[^raw]
- **Selection & masking heterogeneity:** [XMM-Newton](../entities/xmm-newton.md) follow-up observations suffer from complex pointed selection functions, and when [XMM-Newton](../entities/xmm-newton.md) masks are unavailable, **eRASS1** (`entities/erass1`, candidate) masking relies on $\texttt{EXT}$-based circular apertures ($6 \times \texttt{EXT}$ for extended sources, $30\arcsec$ for point sources) rather than `WAVDETECT` regions.[^raw]

## Key Figures
- `A3158_erass_fontsize.png` — 0.5–2.0 keV [eROSITA](../entities/erosita.md) CAL-PV image (obsID 700177, $0.515^\circ$ radius FoV) of A3158 ($z = 0.059$) with white centre crosshairs and red ellipses marking manually excluded contaminating sources.[^raw]
- `A3158_erass_app_fontsize.png` — Appendix figure of the A3158 [eROSITA](../entities/erosita.md) CAL-PV observation.[^raw]
- `A3158_xmm_fontsize_app.png` — Appendix figure of the A3158 [XMM-Newton](../entities/xmm-newton.md) observation.[^raw]
- `A3158-aspl_xmm_analysis_annuli_xmm_aspl.png` — [XMM-Newton](../entities/xmm-newton.md) annular spectral extraction regions for A3158.[^raw]
- `ABELL-A3158_erosita_analysis_annuli.png` — [eROSITA](../entities/erosita.md) annular spectral extraction regions for A3158.[^raw]
- `A3158_projtemp.png` — Projected radial temperature profile of A3158.[^raw]
- `3d_temp_w_models.pdf` — 3D radial temperature profile of A3158 with fitted models.[^raw]
- `W22_temp_newsplodge.png` — Comparison of A3158 temperature profile with Whelan et al. (2022) using updated contaminating-source masking.[^raw]
- `W22_temp_nosplodge.png` — Comparison of A3158 temperature profile with Whelan et al. (2022) without the additional mask.[^raw]
- `Redshift_comp_logy.png` — Redshift comparison on a logarithmic $y$-axis.[^raw]
- `b24_ero_temp_b1.pdf` — Validation comparison of **XGA** (`entities/xga`, candidate) [eROSITA](../entities/erosita.md) $T_{\rm X}$ against the Bulbul et al. (2024) **eRASS1** (`entities/erass1`, candidate) catalogue.[^raw]
- `b24_lums_0110_both.pdf` — Validation comparison of 0.1–10.0 keV luminosities ($L_{\rm X, bol}$) against Bulbul et al. (2024).[^raw]
- `b24_lums_052_b1.pdf` — Validation comparison of 0.5–2.0 keV luminosities ($L_{\rm X, soft}$) against Bulbul et al. (2024).[^raw]
- `b24_lums_052_both.pdf` — Combined 0.5–2.0 keV luminosity ($L_{\rm X, soft}$) comparison against Bulbul et al. (2024).[^raw]
- `b24_tel_comp_temp_both.pdf` — Multi-telescope temperature comparison plot.[^raw]

[^raw]: Pilling, J. E. (2026). "The XMM Cluster Survey: Cross-Calibration of eROSITA and XMM using Dark Energy Survey Y3 Galaxy Clusters." 2026MNRAS.tmp.1824P.
