---
type: Source
title: "The SPT-deep Cluster Catalog: Sunyaev─Zel'dovich Selected Clusters from Combined SPT-3G and SPTpol Measurements over 100 Square Degrees"
description: "Presents a thermal Sunyaev-Zel'dovich catalog of 500 galaxy cluster candidates (442 confirmed) over 100 deg^2 from combined SPT-3G and SPTpol observations, achieving a median redshift of 0.74 and median mass of 1.7 x 10^14 M_sun/h_70, and quantifies high-redshift dust contamination using Herschel/SPIRE."
tags: ["cluster-cosmology", "sz-clusters", "dust-contamination"]
aliases: ["2026ApJ..1004...48K", "2503.17271"]
bibcode: "2026ApJ..1004...48K"
arxiv: "2503.17271"
doi: "10.48550/arXiv.2503.17271"
year: 2026
first_author: "Kornoelje, K."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026ApJ..1004...48K"
sources:
  - id: "raw"
    resource: "../../raw/2026ApJ..1004...48K"
    title: "The SPT-deep Cluster Catalog: Sunyaev─Zel'dovich Selected Clusters from Combined SPT-3G and SPTpol Measurements over 100 Square Degrees"
    author: "human:kornoelje"
    last_modified: "2026-01-01T00:00:00Z"
---

# Kornoelje (2026): The SPT-deep Cluster Catalog: Sunyaev─Zel'dovich Selected Clusters from Combined SPT-3G and SPTpol Measurements over 100 Square Degrees

## Summary
This paper presents a new galaxy cluster catalog selected via the thermal Sunyaev-Zel'dovich (tSZ) effect in the 100 deg$^2$ SPT-Deep field ($10^\circ \times 10^\circ$, centered at R.A. 23h 30m, Dec. $-55^\circ$), combining millimeter-wave data from SPT-3G (2019--2023) and SPTpol (100d and 500d surveys).[^raw] The coadded maps reach noise levels of 3.0, 2.2, and 9.0 $\mu\mathrm{K}_{\mathrm{CMB}}$-arcmin at 95, 150, and 220 GHz, respectively, comparable to the wide-field survey depth expected for CMB-S4.[^raw]

Selecting candidates down to a minimum detection significance of $\xi = 4.0$ yields 500 cluster candidates with an estimated catalog purity of $\sim 89\%$, where purity estimation incorporates the effects of point-source subtraction in SPT-Deep-like simulated maps.[^raw] Optical follow-up using the Dark Energy Survey (DES) redMaPPer algorithm and infrared overdensity searches with *Spitzer* Space Telescope data probabilistically confirm 442 cluster candidates spanning $0.12 < z \lesssim 1.8$ and $1.0 \times 10^{14}\, M_\odot/h_{70} < M_{500c} < 8.7 \times 10^{14}\, M_\odot/h_{70}$, representing the lowest median mass and highest median redshift of any SZ-selected cluster sample to date.[^raw]

To evaluate whether infrared dust emission from cluster member galaxies biases tSZ cluster selection at high redshift, the authors perform a joint tSZ-dust spectral fit combining SPT (95, 150, 220 GHz) and *Herschel*/SPIRE (600, 857, 1200 GHz) measurements.[^raw] Although dust contamination partially fills in the tSZ decrement at $z > 1$, repeating cluster detection on dust-nulled constrained ILC (cILC) maps yields significances consistent with the nominal minimum-variance catalog (median significance ratio $0.99$), demonstrating that including the 220 GHz band effectively mitigates dust-induced selection bias.[^raw]

## Key Claims & Measurements
- **Catalog size and purity:** 500 galaxy cluster candidates selected at $\xi \ge 4.0$ over 100 deg$^2$ in coadded SPT-3G + SPTpol maps (noise levels 3.0, 2.2, and 9.0 $\mu\mathrm{K}_{\mathrm{CMB}}$-arcmin at 95, 150, and 220 GHz), with $\sim 89\%$ purity.[^raw]
- **Confirmed sample and redshift/mass range:** 442 candidates probabilistically confirmed using DES redMaPPer and *Spitzer* IR data, spanning $0.12 < z \lesssim 1.8$ and $1.0 \times 10^{14}\, M_\odot/h_{70} < M_{500c} < 8.7 \times 10^{14}\, M_\odot/h_{70}$, with median redshift $z = 0.74$ and median mass $M_{500c} = 1.7 \times 10^{14}\, M_\odot/h_{70}$.[^raw]
- **Completeness and high-redshift yield:** The sample is $> 90\%$ complete above $M_{500c} = 2.1 \times 10^{14}\, M_\odot/h_{70}$ at $z > 0.25$, and includes 186 clusters ($42\%$) at $z > 0.8$, 103 ($23\%$) at $z > 1$, and 28 ($6\%$) at $z \ge 1.6$.[^raw]
- **Depth improvement over prior SPT catalogs:** For clusters in common, SPT-Deep detection significances $\xi$ are roughly $2\times$ larger than SPTpol 500d and $5\times$ larger than SPT-SZ.[^raw]
- **High-redshift dust contamination:** Joint SPT + *Herschel*/SPIRE fits yield best-fit dust temperatures of $13.8^{+3.4}_{-2.2}\ \mathrm{K}$ ($0.25 < z < 0.5$), $23.6^{+2.1}_{-1.7}\ \mathrm{K}$ ($0.5 < z < 1$), and $21.5^{+1.0}_{-0.9}\ \mathrm{K}$ ($z > 1$), with dust emission reducing the $z > 1$ tSZ signal by $17.4^{+3.1}_{-2.9}\%$ at 150 GHz and $3.7^{+0.7}_{-0.7}\%$ at 95 GHz; mass evolution of the dust amplitude at high redshift is consistent with no evolution.[^raw]
- **Dust-nulled cILC catalog consistency:** The dust-nulled cILC catalog (incorporating SPIRE) yields 462 candidates at $\xi > 4$ (281 at $\xi > 5$, 414 confirmed); across 416 cross-matched clusters with the minimum-variance catalog, the median significance ratio is $0.99$ ($0.96$ for SPT-only cILC), and adding the SPT-3G 220 GHz band increases $\xi$ by $\sim 20\%$ at $z > 1$ ($\xi > 4.5$) compared to $\sim 14\%$ at $z < 1$.[^raw]

## Key Equations & Formalism
- **Thermal Sunyaev-Zel'dovich CMB temperature distortion:**
  $$\Delta T_{\mathrm{SZ}} = T_{\mathrm{CMB}} f_{\mathrm{SZ}}(x)\int n_e \frac{k_B T_e}{m_e c^2}\sigma_\mathrm{T} dl \equiv T_{\mathrm{CMB}} f_{\mathrm{SZ}}(x)y_{\mathrm{SZ}}$$
  where $T_{\mathrm{CMB}}$ is the CMB temperature, $n_e$ is the electron number density, $T_e$ is the electron temperature, $\sigma_\mathrm{T}$ is the Thomson cross section, and $y_{\mathrm{SZ}}$ is the Compton-$y$ parameter integrated along the line of sight.[^raw]
- **tSZ frequency dependence:**
  $$f_{\mathrm{SZ}}(x) = \left(x \frac{e^x +1}{e^x -1} \right) \left( 1+\delta_{\mathrm{rc}} \right)$$
  where $x$ depends on observing frequency and $\delta_{\mathrm{rc}}$ represents the relativistic correction to the tSZ effect.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta T_{\mathrm{SZ}}$ | Thermal Sunyaev-Zel'dovich CMB temperature distortion | $\mu\mathrm{K}_{\mathrm{CMB}}$ |
| $T_{\mathrm{CMB}}$ | Mean CMB blackbody temperature | $\mathrm{K}$ ($2.73\ \mathrm{K}$) |
| $f_{\mathrm{SZ}}(x)$ | Frequency dependence of the tSZ effect | dimensionless |
| $y_{\mathrm{SZ}}$ | Compton-$y$ parameter (integrated line-of-sight electron pressure) | dimensionless |
| $n_e$ | Electron number density in the intracluster medium | $\mathrm{cm}^{-3}$ |
| $T_e$ | Electron temperature in the intracluster medium | $\mathrm{K}$ |
| $\delta_{\mathrm{rc}}$ | Relativistic correction to the tSZ spectrum | dimensionless |
| $\xi$ | Cluster detection significance in matched-filtered maps | dimensionless |
| $M_{500c}$ | Mass enclosed within $r_{500c}$ ($500\times$ critical density) | $M_\odot / h_{70}$ |
| $r_{500c}$ | Radius enclosing $500\times$ the critical density at cluster redshift $z$ | $\mathrm{Mpc}$ |
| $z$ | Cluster redshift | dimensionless |
| $\ell$ | Angular multipole | dimensionless |

## Data, Mocks & Tools Used
- [SPT-3G](../entities/spt-3g.md) — 95, 150, and 220 GHz observations (2019--2023) at 3.2, 2.6, and 9.0 $\mu\mathrm{K}$-arcmin depth.[^raw]
- [SPTpol](../entities/sptpol.md) — 95 and 150 GHz observations from the SPTpol 100d (2012--2013) and 500d (2013--2016) surveys.[^raw]
- **Herschel/SPIRE** (`entities/herschel-spire`, candidate) — Sub-mm maps at 250, 350, and 500 $\mu$m (1200, 857, and 600 GHz) used to constrain cluster dust SEDs and build cILC maps.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging used for cluster confirmation and richness/redshift characterization.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder run on DES data for candidate confirmation.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — Infrared (IRAC) observations used to confirm high-redshift cluster candidates via IR galaxy overdensities.[^raw]
- [DECam](../entities/decam.md) — Blanco/DECam optical imaging underlying DES follow-up.[^raw]

## Entities Mentioned
- [SPT-3G](../entities/spt-3g.md) — Primary millimeter-wave dataset in the SPT-Deep coadd.[^raw]
- [SPTpol](../entities/sptpol.md) — Earlier SPT survey data combined with SPT-3G.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Previous SPT cluster catalog compared in detection significance ($\sim 5\times$ boost in SPT-Deep).[^raw]
- **Herschel/SPIRE** (`entities/herschel-spire`, candidate) — Submillimeter mission providing 600--1200 GHz maps for dust characterization.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical survey used for cluster confirmation.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — Infrared facility used for high-$z$ cluster confirmation.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster-finding algorithm applied to DES data.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Future CMB experiment whose wide-field noise levels are matched by SPT-Deep.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB survey referenced for future high-$z$ cluster samples.[^raw]
- [Euclid](../entities/euclid.md) — Upcoming space-based infrared survey referenced for future cluster cosmology.[^raw]
- [Roman Space Telescope](../entities/roman.md) — Upcoming space-based infrared survey referenced for future cluster cosmology.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming ground-based optical survey referenced for future cluster cosmology.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Using SZ-selected cluster abundances, masses, and redshifts to constrain cosmological parameters ($\Omega_M$, $\sigma_8$, $w$, $\sum m_\nu$).[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining mm-wave tSZ, sub-mm *Herschel*/SPIRE, optical DES, and IR *Spitzer* data for confirmation and dust mitigation.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discussed as a driver of large mass-observable scatter in optical cluster selection compared to tSZ selection.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Richness characterization via DES redMaPPer for optical confirmation.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological parameter $w$ targeted by cluster abundance studies.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of star formation in cluster galaxies at $z < 1$ versus elevated star formation and AGN activity at $z \sim 1.5$.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental mechanism stripping hot halos and cool gas disks of cluster galaxies.[^raw]

## Limitations & Caveats
- **Dust contamination at $z > 1$:** Infrared emission from cluster member galaxies partially fills in the tSZ decrement at $z > 1$ by $17.4^{+3.1}_{-2.9}\%$ at 150 GHz and $3.7^{+0.7}_{-0.7}\%$ at 95 GHz; without a high-frequency tracer such as 220 GHz, this could bias high-redshift cluster selection.[^raw]
- **Incomplete SPIRE coverage:** *Herschel*/SPIRE does not cover the full 100 deg$^2$ SPT-Deep footprint, reducing the area available for the SPIRE-assisted cILC catalog (462 candidates vs. 500 in the minimum-variance catalog).[^raw]
- **Cosmology-dependent mass estimates:** Cluster masses $M_{500c}$ are estimated from a $\xi$-mass relation calibrated by abundance matching to a fixed fiducial $\Lambda$CDM cosmology ($\sigma_8 = 0.80$, $h = 0.70$, $\Omega_m = 0.30$, $\Omega_b = 0.046$, $n_s = 0.972$, $\sum m_\nu = 0.06\ \mathrm{eV}$).[^raw]
- **cILC noise assumptions:** Incorporating SPIRE maps into the cILC matched filter assumes SPIRE maps are dominated by dust emission and ignores other astrophysical noise terms, treating SPIRE instrumental noise as white.[^raw]

## Key Figures
- `footprint_figure.pdf` — Survey footprint of the 100 deg$^2$ SPT-Deep field and overlapping multiwavelength datasets.[^raw]
- `source_subtracted_map_plot.pdf` — SPT-Deep map illustrating point-source subtraction.[^raw]
- `source_residuals_plot.pdf` — Residuals from point-source subtraction used to characterize point-source contamination.[^raw]
- `cutouts_plot.pdf` — Multiwavelength cutouts of selected SPT-Deep galaxy cluster candidates.[^raw]
- `Completeness_plot.pdf` — Catalog completeness as a function of cluster mass and redshift.[^raw]
- `purity_plot.pdf` — Estimated catalog purity as a function of detection significance $\xi$.[^raw]
- `Mass_Redshift_plot.pdf` — Distribution of confirmed SPT-Deep clusters in the $M_{500c}$--$z$ plane.[^raw]
- `CIB_fit_plot.pdf` — Joint tSZ and modified-blackbody dust SED fit across SPT and *Herschel*/SPIRE frequencies.[^raw]
- `psi_plot.pdf` — Filter response / power subtraction showing how the 220 GHz band removes dust power across cluster-sensitive multipole $\ell$-ranges.[^raw]

[^raw]: Kornoelje, K. (2026). "The SPT-deep Cluster Catalog: Sunyaev─Zel'dovich Selected Clusters from Combined SPT-3G and SPTpol Measurements over 100 Square Degrees." 2026ApJ..1004...48K.
