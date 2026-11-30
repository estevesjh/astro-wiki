---
type: Source
title: "Cosmological shocks around galaxy clusters: a coherent investigation with DES, SPT, and ACT"
description: "Joint analysis of ~10^5 galaxy clusters across DES Y3, SPT-SZ, and ACT DR4-6 detects a 6-sigma tSZ pressure deficit at R/R_200m ~ 1.1 consistent with shock-induced electron-ion non-equilibrium and the splashback radius."
tags: ["cluster-astrophysics", "thermal-sz", "cosmological-shocks"]
aliases: ["2024MNRAS.527.9378A", "2310.00059"]
bibcode: "2024MNRAS.527.9378A"
arxiv: "2310.00059"
doi: "10.1093/mnras/stad3726"
year: 2024
first_author: "Anbajagane, D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.527.9378A"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.527.9378A"
    title: "Cosmological shocks around galaxy clusters: a coherent investigation with DES, SPT, and ACT"
    author: "human:anbajagane"
    last_modified: "2024-01-01T00:00:00Z"
---

# Anbajagane (2024): Cosmological shocks around galaxy clusters: a coherent investigation with DES, SPT, and ACT

## Summary
This work searches for signatures of cosmological shocks in the outskirts of galaxy cluster gas pressure profiles using cluster catalogs from the Dark Energy Survey (DES) Year 3, the South Pole Telescope (SPT) SZ survey, and the Atacama Cosmology Telescope (ACT) Data Releases 4, 5, and 6, together with thermal Sunyaev–Zel'dovich (tSZ) Compton-$y$ maps from SPT and ACT.[^raw] The combined sample spans roughly $10^5$ clusters over $10^{13.7} < M_{\rm 200m}/M_\odot < 10^{15.5}$ and $0.1 < z < 2$, across $\approx 15{,}000\,\deg^2$ of sky.[^raw] Expanding on earlier SPT-only work, the inclusion of DES Y3 and the ACT DR6 map enables cross-survey validation between SZ-selected and optically selected clusters, probes lower-mass systems ($M_{\rm 200m} < 10^{14.5}\,M_\odot$), and tests anisotropic profile structure.[^raw]

In stacked tSZ profiles around both ACT and SPT clusters, the authors detect a pressure deficit at $R/R_{\rm 200m} \approx 1.1$ at $6\sigma$ significance, qualitatively consistent with shock-induced thermal non-equilibrium between electrons and ions in low-density cluster outskirts.[^raw] Measurements from SPT and ACT maps agree across all radial scales, including within the deficit feature, whereas the feature is not as clearly determined around DES clusters.[^raw] For high-mass systems, optically selected and SZ-selected cluster pressure profiles are consistent, while lower-mass optically selected clusters show small-scale suppression by factors of 2–5 relative to theoretical predictions.[^raw]

Using oriented stacking defined by the large-scale structure (LSS) density field, the brightest cluster galaxy (BCG) shape, or a 2D Gaussian fit to the SZ image, the study finds that the one-halo and two-halo normalizations vary with orientation relative to the major axis.[^raw] Furthermore, the shock radius $R_{\rm shock}$ inferred from the pressure deficit is statistically consistent with galaxy-number-density measurements of the splashback radius $R_{\rm sp}$, reinforcing the connection between dynamical and thermodynamic boundaries near $R \approx R_{\rm 200m}$.[^raw]

## Key Claims & Measurements
- The combined DES Y3, SPT-SZ, and ACT cluster sample contains $\sim 10^5$ clusters spanning $10^{13.7} < M_{\rm 200m}/M_\odot < 10^{15.5}$ and $0.1 < z < 2$, over a total tSZ map sky coverage of $\approx 15{,}000\,\deg^2$.[^raw]
- A pressure deficit is detected at $R/R_{\rm 200m} \approx 1.1$ in stacked tSZ profiles around both ACT and SPT clusters at $6\sigma$ significance.[^raw]
- Measurements using SPT and ACT tSZ maps are consistent across all radial scales, including in the pressure deficit feature.[^raw]
- At higher cluster masses, tSZ profiles of optically selected (DES) and SZ-selected (SPT/ACT) clusters agree, whereas lower-mass optically selected clusters are suppressed on small scales by factors of $2\text{--}5$ compared to model predictions.[^raw]
- Oriented stacking using LSS orientations shows that the two-halo term amplitude increases toward the major axis while the logarithmic-derivative depth is steeper along the minor axis.[^raw]
- The pressure deficit radius $R_{\rm shock}$ is statistically consistent with the splashback radius $R_{\rm sp}$ measured from DES $\times$ ACT galaxy number density profiles, with $R_{\rm sp}/R_{\rm shock} = 1.17 \pm 0.20$.[^raw]
- Relativistic SZ (rSZ) corrections for $T_e \gtrsim 5\,\text{keV}$ are $\lesssim 5\%$, and non-thermal SZ (ntSZ) contributions from cosmic-ray electrons are $\lesssim 1\%$ within $R_{\rm 200c}$; the shock features are unaffected even by $10\%$ ntSZ contamination.[^raw]

## Key Equations & Formalism
- Spherical overdensity halo mass and radius definition:
  $$M_{\Delta} = \rho_{\Delta}\frac{4\pi}{3} R_{\Delta}^3$$
  where $\rho_{\Delta} = 200\rho_m(z)$ for $M_{\rm 200m}$ ($R_{\rm 200m}$), $\rho_{\Delta} = 500\rho_c(z)$ for $M_{\rm 500c}$, and $\rho_{\Delta} = 200\rho_c(z)$ for $M_{\rm 200c}$, with $\rho_m(z)$ and $\rho_c(z)$ denoting the mean matter and critical densities at redshift $z$.[^raw]
- Dimensionless thermal Sunyaev–Zel'dovich Compton-$y$ parameter:
  $$y \equiv \frac{k_B\sigma_T}{m_e c^2}\int n_e T_e\,dl$$
  where $k_B$ is the Boltzmann constant, $\sigma_T$ is the Thomson cross-section, $m_e c^2$ is the electron rest energy, $n_e$ and $T_e$ are the electron number density and temperature, and $l$ is the physical line-of-sight distance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm 200m}$ | Spherical overdensity mass within $200\rho_m(z)$ | $M_\odot$ |
| $R_{\rm 200m}$ | Spherical overdensity radius enclosing $200\rho_m(z)$ | Mpc (physical/comoving per profile) |
| $M_{\rm 500c}$ | Spherical overdensity mass within $500\rho_c(z)$ | $M_\odot$ |
| $M_{\rm 200c}$ | Spherical overdensity mass within $200\rho_c(z)$ | $M_\odot$ |
| $y$ | Thermal Sunyaev–Zel'dovich Compton-$y$ parameter | dimensionless |
| $n_e$ | Electron number density | $\text{cm}^{-3}$ |
| $T_e$ | Electron temperature | $\text{keV}$ or $\text{K}$ |
| $\lambda$ | Cluster optical richness from redMaPPer | dimensionless |
| $R_{\rm shock}$ | Radial location of the tSZ pressure deficit / shock | $R_{\rm 200m}$-normalized |
| $R_{\rm sp}$ | Splashback radius of the cluster | $R_{\rm 200m}$-normalized |
| $\rho_m(z)$ | Mean matter density of the Universe at redshift $z$ | $M_\odot\,\text{Mpc}^{-3}$ |
| $\rho_c(z)$ | Critical density of the Universe at redshift $z$ | $M_\odot\,\text{Mpc}^{-3}$ |
| $M$ | Shock Mach number | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — provides the $5000\,\deg^2$ optical cluster catalog, [Metacalibration](../entities/metacalibration.md) BCG shape measurements, and the Maglim lens galaxy catalog for LSS orientations.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder providing cluster richness $\lambda$ (`LAMBDA_CHISQ`) and uncertainty $\Delta\lambda$ (`LAMBDA_CHISQ_E`) for DES Y3 clusters.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — provides the $2500\,\deg^2$ multi-frequency (95, 150, 220 GHz) tSZ map and SZ-selected cluster catalog.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — provides DR4/DR5/DR6 tSZ maps and the DR5 SZ-selected cluster catalog.[^raw]
- [Planck Collaboration](../entities/planck.md) — *Planck* data are used in constructing the ACT and SPT tSZ maps, though the $10\arcmin$ *Planck* SZ map itself is excluded from profile fitting.[^raw]
- [COLOSSUS](../entities/colossus.md) — used to convert $M_{\rm 500c}$ to $M_{\rm 200c}$ and $M_{\rm 200m}$ via the Diemer (2019) concentration–mass relation.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — wide-field optical survey providing the Y3 cluster and galaxy catalogs.
- [DES Year 3](../entities/des-y3.md) — specific DES data release analyzed in this study.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — millimeter-wave SZ survey providing cluster catalog and $y$-map.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — millimeter-wave SZ survey (DR4, DR5, DR6) providing cluster catalog and $y$-maps.
- [Planck Collaboration](../entities/planck.md) — CMB/SZ mission whose data enter ACT/SPT map construction and whose cluster catalog overlaps by $45\%$ with ACT/SPT footprints.
- [redMaPPer](../entities/redmapper.md) — red-sequence optical cluster-finding algorithm used on DES Y3.
- [Metacalibration](../entities/metacalibration.md) — weak-lensing shear/shape measurement pipeline used for DES Y3 BCG orientations.
- [COLOSSUS](../entities/colossus.md) — cosmology Python toolkit used for halo mass conversions.
- [SPT-3G](../entities/spt-3g.md) — ongoing higher-sensitivity SZ survey discussed for future shock studies.
- [Simons Observatory](../entities/simons-observatory.md) — upcoming CMB/SZ experiment discussed for future outskirts measurements.
- [CMB-S4](../entities/cmb-s4.md) — next-generation CMB experiment discussed for future cluster shock constraints.
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — optical survey noted for future richness-selected cluster comparisons.
- [DESI](../entities/desi.md) — legacy imaging survey noted for optical cluster samples.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — optical survey noted for higher-redshift weak-lensing-selected cluster samples.
- [SRG/eROSITA](../entities/erosita.md) — all-sky X-ray survey noted for future X-ray/SZ cross-correlations.

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — compared directly with the tSZ shock pressure deficit radius ($R_{\rm sp}/R_{\rm shock} = 1.17 \pm 0.20$).
- [Halo Model](../concepts/halo-model.md) — one-halo and two-halo decomposition used to model and interpret stacked tSZ pressure profiles.
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness $\lambda$ used to select DES Y3 clusters and weight profiles by $\lambda/\Delta\lambda$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Costanzi et al. (2021) richness–mass calibration applied to DES Y3 clusters and extrapolated below $\lambda = 20$.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint comparison of optical (DES) and SZ (SPT, ACT) cluster catalogs and tSZ maps.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — discussed in interpreting the factor of 2–5 small-scale tSZ suppression in lower-mass optically selected clusters.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback context for cluster outskirts gas physics and simulations.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — astrophysical process bounded by the thermodynamic shock interface in cluster outskirts.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — environmental quenching linked to shock boundaries and ram-pressure stripping.

## Limitations & Caveats
- Applying the Costanzi et al. (2021) richness–mass relation (calibrated at $\lambda \ge 20$) down to DES clusters with $\lambda \approx 10$ requires extrapolation and may bias inferred masses for low-richness systems.[^raw]
- Relativistic SZ ($\lesssim 5\%$ for $T_e \gtrsim 5\,\text{keV}$) and non-thermal SZ ($\lesssim 1\%$ within $R_{\rm 200c}$, unconstrained at larger radii) are not explicitly modeled, though the detected shock features remain robust even to $10\%$ ntSZ contamination.[^raw]
- *Planck* SZ maps are excluded because their $10\arcmin$ angular resolution is an order of magnitude coarser than ACT and SPT ($1\arcmin$), limiting shock detection.[^raw]
- Outer accretion shocks have irregular radial locations and geometries, yielding low signal-to-noise without relaxation-based cluster selection.[^raw]
- Directly confirming electron–ion thermal non-equilibrium requires separate electron density and temperature profiles, which X-ray observations cannot currently obtain in the outskirts of large statistical cluster samples.[^raw]

## Key Figures
- `M200m_vs_Redshift.pdf` — mass ($M_{\rm 200m}$) and redshift distributions of the DES, SPT, and ACT cluster samples.[^raw]
- `Detection_of_shock.pdf` — detection of the tSZ pressure deficit feature around galaxy clusters.[^raw]
- `ACTxSPT_profiles.pdf` — comparison of stacked tSZ pressure profiles measured using ACT and SPT maps.[^raw]
- `ACTxSPT_corner.pdf` — parameter constraint contours from ACT and SPT profile modeling.[^raw]
- `ACTSPT_MapCheck.pdf` — consistency check between ACT and SPT tSZ maps.[^raw]
- `CorrMatrix_ACT.pdf` — radial bin correlation matrix for ACT tSZ profile measurements.[^raw]
- `DESxACT_MassRedMatched.pdf` — comparison of DES and ACT tSZ profiles for mass- and redshift-matched samples.[^raw]
- `MassDependenceColors.pdf` — mass dependence of the stacked tSZ pressure profiles.[^raw]
- `SNRDependenceColors.pdf` — signal-to-noise dependence of the stacked tSZ pressure profiles.[^raw]
- `AnisDiagram.pdf` — schematic diagram of the anisotropic oriented-stacking geometry.[^raw]
- `OrientationChoiceComparison.pdf` — comparison of anisotropic tSZ profiles and log-derivatives across LSS, BCG, and SZ-image orientation definitions.[^raw]
- `Splashback_Comparison.pdf` — comparison of the shock pressure-deficit radius $R_{\rm shock}$ with splashback radius $R_{\rm sp}$ measurements.[^raw]
- `MiscenteringIllustration.pdf` — illustration of cluster miscentering effects on stacked profiles.[^raw]
- `TAU_DEVN.pdf` — electron–ion equilibration timescale / temperature deviation diagnostic.[^raw]
- `Test_CIB.pdf` — systematic test for cosmic infrared background (CIB) contamination.[^raw]

[^raw]: Anbajagane, D. (2024). "Cosmological shocks around galaxy clusters: a coherent investigation with DES, SPT, and ACT." 2024MNRAS.527.9378A.
