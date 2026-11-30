---
type: Source
title: "The Baryon Oscillation Spectroscopic Survey of SDSS-III"
description: "Overview of the SDSS-III Baryon Oscillation Spectroscopic Survey (BOSS) design, target selection, data analysis, early BAO and clustering results, and cosmological parameter forecasts."
tags: ["cosmology", "baryon-acoustic-oscillations", "large-scale-structure"]
aliases: ["2013AJ....145...10D", "1208.0022"]
bibcode: "2013AJ....145...10D"
arxiv: "1208.0022"
doi: "10.1088/0004-6256/145/1/10"
year: 2013
first_author: "Dawson, Kyle S."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013AJ....145...10D"
sources:
  - id: "raw"
    resource: "../../raw/2013AJ....145...10D"
    title: "The Baryon Oscillation Spectroscopic Survey of SDSS-III"
    author: "human:dawson"
    last_modified: "2013-01-01T00:00:00Z"
---

# Dawson (2013): The Baryon Oscillation Spectroscopic Survey of SDSS-III

## Summary
The Baryon Oscillation Spectroscopic Survey (BOSS), the largest of the four surveys comprising SDSS-III, is designed to measure the scale of baryon acoustic oscillations (BAO) in the clustering of matter over a larger volume than all previous spectroscopic large-scale structure surveys combined.[^raw] Utilizing a rebuilt SDSS spectrograph with smaller fibers, improved detectors, higher throughput, and a wider wavelength range, BOSS targets 1.5 million luminous galaxies down to $i = 19.9$ over $10{,}000\,\mathrm{deg}^2$ at $z < 0.7$, alongside $\mathrm{Ly}\alpha$ forest absorption in more than $150{,}000$ quasar spectra ($g < 22$) over $2.15 < z < 3.5$.[^raw]

Early BOSS analyses reported in this overview include the first detection of large-scale three-dimensional flux clustering and redshift-space distortions in the $\mathrm{Ly}\alpha$ forest from first-year data, as well as a strong BAO detection in Data Release 9 (DR9) using $264{,}283$ CMASS galaxies.[^raw] Beyond BAO cosmology, BOSS spectra combined with multi-wavelength imaging from SDSS, [Hubble Space Telescope (HST)](../entities/hst.md), and [Atacama Cosmology Telescope (ACT)](../entities/act.md) enable studies of massive galaxy evolution, strong galaxy-galaxy lensing (BELLS), quasar clustering, and the first detection of the kinematic Sunyaev-Zel'dovich effect.[^raw]

For the full five-year survey, Fisher matrix forecasts predict separate measurements of the angular diameter distance $D_A(z)$ and Hubble expansion rate $H(z)$ at percent-level precision in two galaxy redshift bins, together with an overall dilation constraint from the high-redshift $\mathrm{Ly}\alpha$ forest.[^raw] When combined with [Planck](../entities/planck.md) cosmic microwave background priors and Stage II dark energy priors, BOSS BAO measurements tightly constrain spatial curvature and the dark energy equation of state.[^raw]

## Key Claims & Measurements
- **Survey footprint and sample sizes:** BOSS targets $1.5\times 10^6$ luminous galaxies ($i < 19.9$) over $10{,}000\,\mathrm{deg}^2$ at $z < 0.7$ and $>150{,}000$ quasars ($g < 22$) for $\mathrm{Ly}\alpha$ forest studies over $2.15 < z < 3.5$.[^raw]
- **DR9 galaxy BAO detection:** Using $264{,}283$ CMASS galaxies over $3{,}275\,\mathrm{deg}^2$ ($0.43 < z < 0.7$, effective volume $>2\,\mathrm{Gpc}^3$) combined with the [SDSS](../entities/sdss.md) LRG sample, BOSS achieves a $1.7\%$ distance measurement to $z = 0.57$.[^raw]
- **Five-year galaxy BAO forecasts ($1\sigma$):** BOSS projects constraints of $1.0\%$ on $D_A(z)$ and $1.8\%$ on $H(z)$ at $z = 0.35$ ($0.2 < z < 0.5$; summarized as $z = 0.3$ in the abstract), and $1.0\%$ on $D_A(z)$ and $1.7\%$ on $H(z)$ at $z = 0.6$ ($0.5 < z < 0.7$; summarized as $z = 0.57$ in the abstract), with a $40\%$ correlation between $D_A(z)$ and $H(z)$ at a given redshift.[^raw]
- **Five-year $\mathrm{Ly}\alpha$ forest BAO forecast ($1\sigma$):** BOSS projects a $1.9\%$ measurement at $z \sim 2.5$ on an overall dilation factor scaling $D_A(z)$ and $H^{-1}(z)$, where $D_A(z)$ and $H(z)$ have a correlation coefficient of $0.6$.[^raw]
- **Dark energy and curvature forecasts:** Combining five-year BOSS BAO forecasts with [Planck](../entities/planck.md) and Stage II priors within the [Dark Energy Task Force (DETF)](../entities/detf.md) framework yields $1\sigma$ uncertainties of $0.030$ on $w_p$ (at pivot redshift $z_p \approx 0.5$), $0.320$ on $w_a$, $2\times 10^{-3}$ on $\Omega_k$, and $0.9\%$ on $H_0$.[^raw]
- **CMASS galaxy morphology:** Cross-matching with [Hubble Space Telescope (HST)](../entities/hst.md) imaging shows that $74 \pm 6\%$ of CMASS galaxies exhibit early-type morphology, rising to $\ge 90\%$ when excluding galaxies with $g - i < 2.35$.[^raw]
- **Quasar clustering:** The CORE quasar sample at $2.2 < z < 2.8$ exhibits a redshift-space two-point correlation function consistent with a linear bias $b \sim 3.5$, corresponding to typical host halo masses of $\sim 10^{12}\,M_{\odot}$.[^raw]

## Key Equations & Formalism
- **Dark energy equation of state parameterization (DETF framework):**
  $$w(a) = w_p + w_a(a_p - a)$$
  where $a$ is the cosmic scale factor, $a_p$ is the scale factor at the pivot redshift $z_p \approx 0.5$ best constrained by BOSS, $w_p = w(z_p)$ is the equation of state at the pivot redshift, and $w_a$ parameterizes its time evolution.[^raw]
- **Cosmic scale factor-redshift relation:**
  $$a = (1 + z)^{-1}$$
  where $a$ is the scale factor and $z$ is the cosmological redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cosmological redshift | dimensionless |
| $D_A(z)$ | Angular diameter distance | $\mathrm{Mpc}$ (or $h^{-1}\,\mathrm{Mpc}$) |
| $H(z)$ | Hubble expansion rate | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_M$ | Cosmic matter density parameter | dimensionless |
| $\Omega_k$ | Spatial curvature density parameter | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $w_p$ | Dark energy equation of state at pivot redshift $z_p \approx 0.5$ | dimensionless |
| $w_a$ | Dark energy equation of state evolution parameter | dimensionless |
| $a$ | Cosmic scale factor, $(1+z)^{-1}$ | dimensionless |
| $b$ | Linear clustering bias factor | dimensionless |
| $g, r, i$ | SDSS photometric apparent magnitudes | mag |

## Data, Mocks & Tools Used
- [BOSS](../entities/boss.md) — Primary spectroscopic galaxy (LOWZ and CMASS) and quasar ($\mathrm{Ly}\alpha$ forest) survey of SDSS-III.[^raw]
- [SDSS](../entities/sdss.md) — Provides $ugriz$ imaging over the $10{,}000\,\mathrm{deg}^2$ high-Galactic-latitude footprint and legacy LRG/quasar samples.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-resolution imaging within the BOSS footprint for CMASS morphology and BELLS strong-lensing studies.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Millimeter-wave maps cross-correlated with BOSS galaxies to detect the kinematic Sunyaev-Zel'dovich effect.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 CMB anisotropy priors used in pre-BOSS cosmological constraints.[^raw]
- [Planck](../entities/planck.md) — CMB priors used in BOSS cosmological parameter forecasts and planned multi-wavelength studies.[^raw]

## Entities Mentioned
- [BOSS](../entities/boss.md) — Core subject of this survey overview paper.
- [SDSS](../entities/sdss.md) — Parent imaging and earlier SDSS-I/II spectroscopic survey.
- [2dFGRS](../entities/2df.md) — Earlier galaxy redshift survey providing early BAO detections.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Used for CMASS morphology, strong lensing (BELLS), and $H_0$ measurements.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Cross-correlated with BOSS galaxies for the kinematic Sunyaev-Zel'dovich detection.
- [Planck](../entities/planck.md) — CMB experiment providing forecast priors and planned cross-correlations.
- [WMAP](../entities/wmap.md) — CMB experiment providing WMAP7 priors for reconstructed SDSS LRG constraints.
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming Stage III survey noted for complementary supernova, weak lensing, and cluster abundance constraints.
- [WISE](../entities/wise.md) — Multi-wavelength dataset noted for future cross-correlations with BOSS spectra.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory noted for future multi-wavelength studies with BOSS.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory noted for future multi-wavelength studies with BOSS.
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Framework used for dark energy figure-of-merit and $w_p$–$w_a$ forecasts.

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Primary standard-ruler cosmological probe of BOSS in both galaxy clustering and the $\mathrm{Ly}\alpha$ forest.
- [Redshift-space distortions (RSD)](../concepts/redshift-space-distortions.md) — Peculiar-velocity anisotropy measured in galaxy clustering, $\mathrm{Ly}\alpha$ flux correlations, and removed via BAO reconstruction.
- [Dark energy](../concepts/dark-energy.md) — Cosmic acceleration constrained through $D_A(z)$ and $H(z)$ measurements.
- [Dark energy equation of state](../concepts/dark-energy-equation-of-state.md) — Parameterized via $w(a) = w_p + w_a(a_p - a)$ in DETF cosmological forecasts.
- [Galaxy bias](../concepts/galaxy-bias.md) — Linear bias of CMASS/LOWZ galaxies, CORE quasars ($b \sim 3.5$), and $\mathrm{Ly}\alpha$ optical depth.
- [Halo occupation distribution](../concepts/halo-occupation-distribution.md) — Modeling framework applied to first-year CMASS clustering.
- [Galaxy-galaxy lensing](../concepts/galaxy-galaxy-lensing.md) — Strong galaxy-galaxy lens systems discovered spectroscopically in CMASS (BELLS).
- [Galaxy stellar mass function](../concepts/stellar-mass-function.md) — Measured for BOSS galaxies at $0.4 < z < 0.7$ and compared against hierarchical formation models.
- [Sunyaev-Zel'dovich effect](../concepts/sunyaev-zeldovich-effect.md) — First detection of the kinematic SZ effect via cross-correlation of BOSS galaxies with ACT maps.

## Limitations & Caveats
- Non-linear gravitational evolution and large-scale bulk flows broaden the BAO acoustic peak and degrade detection significance at low redshift, requiring density-field reconstruction to recover optimal precision.[^raw]
- In the $\mathrm{Ly}\alpha$ forest at $z \sim 2.5$, $D_A(z)$ and $H(z)$ are strongly degenerate (correlation coefficient $0.6$), and exact BAO precision forecasts depend on the clustering bias and redshift-space distortion parameters of the forest.[^raw]
- Full-shape and redshift-space anisotropy analyses of galaxy clustering place stronger demands on theoretical models of non-linear gravitational evolution and galaxy bias than pure BAO peak measurements.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Dawson, Kyle S. (2013). "The Baryon Oscillation Spectroscopic Survey of SDSS-III." 2013AJ....145...10D.
