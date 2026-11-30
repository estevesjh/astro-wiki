---
type: Source
title: "A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s<SUP>-1</SUP> Mpc<SUP>-1</SUP> Uncertainty from the Hubble Space Telescope and the SH0ES Team"
description: "SH0ES distance-ladder measurement of the local Hubble constant with 1 km/s/Mpc total uncertainty using HST Cepheid observations in 37 hosts of 42 Type Ia supernovae."
tags: ["cosmology", "hubble-constant", "cepheids"]
aliases: ["2022ApJ...934L...7R", "2112.04510"]
bibcode: "2022ApJ...934L...7R"
arxiv: "2112.04510"
doi: "10.3847/2041-8213/ac5c5b"
year: 2022
first_author: "Riess, Adam G."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJ...934L...7R"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJ...934L...7R"
    title: "A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s<SUP>-1</SUP> Mpc<SUP>-1</SUP> Uncertainty from the Hubble Space Telescope and the SH0ES Team"
    author: "human:riess"
    last_modified: "2022-01-01T00:00:00Z"
---

# Riess (2022): A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s<SUP>-1</SUP> Mpc<SUP>-1</SUP> Uncertainty from the Hubble Space Telescope and the SH0ES Team

## Summary

This paper presents a comprehensive local measurement of the Hubble constant ($H_0$) from the **SH0ES** (`entities/sh0es`, candidate) program using [HST](../entities/hst.md) observations of Cepheid variable stars in 37 host galaxies of 42 Type Ia supernovae (SNe Ia), more than doubling the previous calibrator sample.[^raw] The sample comprises all suitable SNe Ia discovered over the preceding four decades at redshift $z \le 0.01$, observed over $\ge 1000$ [HST](../entities/hst.md) orbits across 18 proposals.[^raw] Cepheid luminosities are calibrated geometrically using [Gaia](../entities/gaia.md) EDR3 parallaxes in the Milky Way, megamasers in **NGC 4258** (`entities/ngc-4258`, candidate) (with a tripled Cepheid sample), and detached eclipsing binaries (DEBs) in the **LMC** (`entities/lmc`, candidate).[^raw]

To eliminate zeropoint errors, all Cepheids in the geometric anchors and SN Ia hosts were observed with the same instrument (WFC3) and filter set (*F555W*, *F814W*, *F160W*), with near-infrared (*F160W*) photometry reducing sensitivity to host-galaxy dust, metallicity, and period–luminosity breaks.[^raw] The calibrated SNe Ia tie directly into the revised [Pantheon+](../entities/pantheon-plus.md) magnitude–redshift relation with full SN covariance and matched host properties and surveys.[^raw] Nearly 70 analysis variants are evaluated—varying anchor selections, SN surveys, redshift ranges, Cepheid dust and metallicity treatments, period–luminosity relation forms, SN color, and peculiar-velocity corrections—and the baseline $H_0$ measurement includes systematic uncertainties and lies near the median of all variants, confirming a significant discrepancy with [Planck](../entities/planck.md) CMB predictions under $\Lambda$CDM.[^raw]

## Key Claims & Measurements

- The local determination of $H_0$ reaches an uncertainty of $1\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ including systematic uncertainties, based on Cepheids in 37 hosts of 42 SNe Ia at $z \le 0.01$.[^raw]
- Multiple photometric verifications and six background-determination tests demonstrate that [HST](../entities/hst.md) WFC3 Cepheid photometry remains accurate in crowded galactic backgrounds.[^raw]
- Simultaneous inclusion of [HST](../entities/hst.md) TRGB distances between SN Ia hosts and **NGC 4258** (`entities/ngc-4258`, candidate) is consistent with the Cepheid-based $H_0$ measurement, and high-redshift SNe Ia are included to jointly constrain $H_0$ and the deceleration parameter $q_0$.[^raw]
- In the Milky Way, Cepheid oxygen abundances yield a metallicity gradient of $12 + \log\,[\mathrm{O/H}] = 9.303(\pm 0.028) - 0.056(\pm 0.003)\,\mathrm{dex\,kpc^{-1}}$, agreeing with strong-line H II region abundances on the PP04 O3N2 scale to $\mathrm{PP04} - \mathrm{stellar} = 0.035 \pm 0.06\,\mathrm{dex}$ (and $\mathrm{PP04} - \mathrm{ave} = 0.047\,\mathrm{dex}$ relative to the mean of 9 recent systems).[^raw]
- Using LMC Cepheids, the intrinsic period–luminosity–color (PLC) slope is $\Delta H = 0.635(\pm 0.021)\,\Delta(V - I)$, while Milky Way Cepheids constrain the global reddening ratio to $R = 0.363 \pm 0.038$.[^raw]
- Mean host-galaxy NIR extinction for Cepheids inferred from the EDA framework spans $A_H = 0.07\,\mathrm{mag}$ (NGC 4424) to $0.30\,\mathrm{mag}$ with a mean of $0.18\,\mathrm{mag}$ and dispersion $0.05\,\mathrm{mag}$, consistent with $\langle A_H \rangle = 0.14\,\mathrm{mag}$ from mean $E(V-I) \times R$.[^raw]
- No indication is found across nearly 70 analysis variants that the tension with [Planck](../entities/planck.md) CMB + $\Lambda$CDM arises from measurement uncertainties or analysis choices.[^raw]

## Key Equations & Formalism

- **Cepheid apparent color decomposition** (separating intrinsic instability-strip color, strip-width offset, and dust reddening):
  $$V - I = (V - I)_0 + \Delta(V - I) + E(V - I)$$
  where $(V - I)_0$ is the intrinsic color at the midline of the Cepheid instability strip at a given period ($\approx 0.8\,\mathrm{mag}$ at $P = 10\,\mathrm{d}$), $\Delta(V - I)$ is the color displacement across the strip, and $E(V - I)$ is dust reddening.[^raw]
- **Intrinsic Cepheid period–luminosity–color (PLC) displacement** (from LMC Cepheids):
  $$\Delta H = 0.635(\pm 0.021)\,\Delta(V - I)$$
  where $\Delta H$ is the $H$-band luminosity displacement associated with $\Delta(V - I)$ across the instability strip.[^raw]
- **Milky Way Cepheid oxygen abundance gradient**:
  $$12 + \log\,[\mathrm{O/H}] = 9.303(\pm 0.028) - 0.056(\pm 0.003)\,\mathrm{dex\,kpc^{-1}}$$
  used to cross-check strong-line H II region metallicity calibrations on the PP04 O3N2 scale.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $H_0$ | Present-day Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $q_0$ | Present-day deceleration parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter ($P / \rho c^2$) | dimensionless |
| $z$ | Cosmological redshift | dimensionless |
| $P$ | Cepheid pulsation period | $\mathrm{d}$ |
| $M_V$ | Absolute $V$-band magnitude | $\mathrm{mag}$ |
| $V - I$ | Apparent optical color index | $\mathrm{mag}$ |
| $(V - I)_0$ | Intrinsic color at midline of instability strip | $\mathrm{mag}$ |
| $\Delta(V - I)$ | Color offset from instability-strip midline | $\mathrm{mag}$ |
| $E(V - I)$ | Optical color excess due to dust reddening | $\mathrm{mag}$ |
| $R$ | Wesenheit reddening-to-extinction ratio | dimensionless |
| $A_H$ | Near-infrared $H$-band dust extinction | $\mathrm{mag}$ |
| $12 + \log\,[\mathrm{O/H}]$ | Gas-phase or stellar oxygen abundance | $\mathrm{dex}$ |

## Data, Mocks & Tools Used

- [HST](../entities/hst.md) — WFC3/UVIS (*F555W*, *F814W*, *F350LP*), WFC3/NIR (*F160W*), ACS, WFPC2, and NICMOS observations of Cepheids across 37 SN Ia host galaxies and **NGC 4258** (`entities/ngc-4258`, candidate), plus spatial-scanning parallax observations.[^raw]
- [Gaia](../entities/gaia.md) — EDR3 parallaxes for geometric calibration of Milky Way Cepheids.[^raw]
- [Pantheon+](../entities/pantheon-plus.md) — Revised SN Ia magnitude–redshift compilation with full SN covariance matrix.[^raw]
- **NGC 4258** (`entities/ngc-4258`, candidate) — Megamaser geometric distance anchor with tripled WFC3 Cepheid sample.[^raw]
- **LMC** (`entities/lmc`, candidate) — Geometric anchor calibrated via detached eclipsing binaries (DEBs).[^raw]

## Entities Mentioned

- [HST](../entities/hst.md) — Primary space telescope for Cepheid discovery, light curves, and NIR photometry.[^raw]
- [Gaia](../entities/gaia.md) — EDR3 astrometric parallaxes for Milky Way Cepheids.[^raw]
- [Planck](../entities/planck.md) — Early-Universe CMB + $\Lambda$CDM $H_0$ reference exhibiting tension with local measurements.[^raw]
- [WMAP](../entities/wmap.md) — Earlier CMB constraints combined with prior SH0ES $H_0$ iterations.[^raw]
- **SH0ES** (`entities/sh0es`, candidate) — Collaboration conducting the 15-year HST Cepheid–SN Ia distance ladder program.[^raw]
- [Pantheon+](../entities/pantheon-plus.md) — SN Ia Hubble-flow dataset and covariance framework.[^raw]
- **NGC 4258** (`entities/ngc-4258`, candidate) — Maser-host anchor galaxy.[^raw]
- **LMC** (`entities/lmc`, candidate) — Detached-eclipsing-binary anchor galaxy.[^raw]

## Concepts Covered

- [Dark Energy](../concepts/dark-energy.md) — Motivation for percent-level $H_0$ measurements to break CMB parameter degeneracies.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameter $w = P/(\rho c^2)$ constrained alongside $H_0$ and CMB data.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Full SN Ia covariance matrix and Cepheid metallicity/color error propagation.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Model comparison and parameter-justification arguments (e.g., against per-host free reddening ratios $R$).[^raw]
- **Hubble Constant** (`concepts/hubble-constant`, candidate) — Primary cosmological parameter measured via the local distance ladder.[^raw]
- **Hubble Tension** (`concepts/hubble-tension`, candidate) — Persistent discrepancy between local $H_0$ measurements and early-Universe [Planck](../entities/planck.md) $\Lambda$CDM predictions.[^raw]
- **Cepheid Period-Luminosity Relation** (`concepts/cepheid-period-luminosity-relation`, candidate) — Leavitt Law and PLC relation underlying primary distance calibration.[^raw]
- **Wesenheit Magnitude** (`concepts/wesenheit-magnitude`, candidate) — Reddening-free magnitude formalism and pitfalls of varying $R$ per host without subtracting $(V-I)_0$.[^raw]

## Limitations & Caveats

- Varying the Wesenheit coefficient $R$ independently across hosts without first subtracting the intrinsic color $(V - I)_0$ introduces an unphysical luminosity shift of $R_1(V-I)_0 - R_2(V-I)_0$ rather than modeling dust variation.[^raw]
- Beyond the nearest galaxies (such as M31, M101, and NGC 5643), Cepheid color ranges are narrow relative to measurement uncertainties, making per-host $R$ fits uninformative ($\sigma_R \sim 1.5$) and biased if $E(V-I)$ errors are neglected.[^raw]
- Metallicity scale differences between strong-line H II region diagnostics and stellar abundances increase at high metallicity (up to $0.10\,\mathrm{dex}$ at $12 + \log\,[\mathrm{O/H}] = 8.8$ and $0.15\,\mathrm{dex}$ at $9.0$) and must be propagated into the fit covariance matrix.[^raw]
- Detailed modeling of Cepheid selection in the presence of variable dust depth is noted as beyond the scope of the Appendix D extinction comparison.[^raw]

## Key Figures

- `fig01.png` — Schematic of data sources for the Cepheid–SN Ia distance ladder, highlighting new data from this work.[^raw]
- `fig02.png` — Timeline and camera/filter summary of >1000 orbits of [HST](../entities/hst.md) Cepheid observations in 37 SN Ia hosts and NGC 4258 over 20 years.[^raw]
- `fig03.png`, `fig04.jpg`, `fig05.png`, `fig06.png`, `fig07.png`, `fig08.png`, `fig09.png`, `fig10.png`, `fig11.png`, `fig12.png`, `fig13.png`, `fig14.png`, `fig15.png` — Additional main-text figures present in the raw directory (captions omitted in the truncated source excerpt).[^raw]

[^raw]: Riess, Adam G. (2022). "A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s<SUP>-1</SUP> Mpc<SUP>-1</SUP> Uncertainty from the Hubble Space Telescope and the SH0ES Team." 2022ApJ...934L...7R.
