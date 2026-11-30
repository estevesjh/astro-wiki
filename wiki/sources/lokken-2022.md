---
type: Source
title: "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking"
description: "Uses oriented stacking of an ACT Compton-y map on DES redMaPPer clusters aligned with DES galaxy large-scale structure to detect an extended thermal energy quadrupole at 3.5 sigma and compare it against Buzzard simulations."
tags: ["large-scale-structure", "thermal-sunyaev-zeldovich", "superclustering"]
aliases: ["2022ApJ...933..134L", "2107.05523"]
bibcode: "2022ApJ...933..134L"
arxiv: "2107.05523"
doi: "10.3847/1538-4357/ac7043"
year: 2022
first_author: "Lokken, M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJ...933..134L"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJ...933..134L"
    title: "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking"
    author: "human:lokken"
    last_modified: "2022-01-01T00:00:00Z"
---

# Lokken (2022): Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking

## Summary
This paper introduces a flexible oriented-stacking method to measure the anisotropic distribution of hot gas in multi-scale cosmic web structures (superclusters and inter-cluster bridges spanning from a few Mpc up to beyond 100 Mpc) via the thermal Sunyaev-Zel'dovich (tSZ) effect.[^raw] Using a Compton-$y$ map from the Atacama Cosmology Telescope (ACT) stacked on [redMaPPer](../entities/redmapper.md) galaxy cluster positions from the Dark Energy Survey (DES), cutout images are rotated to align with the surrounding large-scale structure traced by DES galaxy data before stacking.[^raw]

The authors detect an extended quadrupole ($m=2$) moment in the stacked Compton-$y$ signal at the $3.5\sigma$ level, providing evidence that thermal energy around galaxy clusters is anisotropically distributed along superclustering structures.[^raw] They compare the ACT $\times$ DES measurements with [Buzzard](../entities/buzzard.md) mock simulations—where clusters are selected and oriented using [redMaGiC](../entities/redmagic.md) mock galaxies and the Compton-$y$ map is constructed from dark-matter halo information—finding broad agreement.[^raw] The paper also forecasts the constraining power of this method for full-footprint ACT $\times$ DES data and upcoming microwave and optical/X-ray surveys.[^raw]

## Key Claims & Measurements
- Oriented stacking of the ACT Compton-$y$ map on DES [redMaPPer](../entities/redmapper.md) clusters yields a $3.5\sigma$ detection of an extended quadrupole ($m=2$) moment in the stacked $y$ signal.[^raw]
- The ACT $\times$ DES anisotropic Compton-$y$ signal shows broad agreement with the [Buzzard](../entities/buzzard.md) simulations.[^raw]
- Cluster richness $\lambda$ correlates with the anisotropic Compton-$y$ signal, though this dependence is subdominant compared to the dependence on the large-scale overdensity parameter $\nu$.[^raw]
- Systematic errors in the current ACT Compton-$y$ map are at the few percent level, leaving random errors dominant.[^raw]
- Repeating the analysis with the full DES cluster sample—approximately $14\times$ larger than the sample used in this study—over the $5000\ \mathrm{sq.\ deg.}$ overlapping footprint is forecast to shrink error bars by a factor of $\sqrt{14} = 3.7$.[^raw]
- Assuming unchanged binned $y$ values at 18 Mpc smoothing after $\nu$ and $e$ cuts with $3.7\times$ smaller error bars, the $m=2$ signal would reach $13\sigma$, the $m=4$ component would reach $5\sigma$, and slight tension with [Buzzard](../entities/buzzard.md) would appear at $\chi^2_{\mathrm{red}} = 2.5$.[^raw]
- While the DES [redMaPPer](../entities/redmapper.md) catalog extends to $z \sim 0.9$, the [Simons Observatory (SO)](../entities/simons-observatory.md) is forecast to detect $\sim 200$ tSZ clusters in a redshift bin of width $\Delta z = 0.1$ at $z \sim 1.5$.[^raw]

## Key Equations & Formalism
- Note: The middle sections of the source text containing the full oriented-stacking and multipole equations were truncated in the provided excerpt; only the forecast scaling and goodness-of-fit relations appear in the available text.[^raw]
- Forecast error reduction for the full DES cluster sample ($14\times$ larger sample size):
  $$\sqrt{14} = 3.7$$
  giving the factor by which random errors on the stacked $y$ profile are expected to decrease.[^raw]
- Forecast comparison metric between full-sample ACT $\times$ DES $m=2$ data (at 18 Mpc smoothing after $\nu$ and $e$ cuts) and [Buzzard](../entities/buzzard.md):
  $$\chi^2_{\mathrm{red}} = 2.5$$
  representing the reduced chi-squared statistic.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Compton-$y$ parameter (tSZ signal) | dimensionless |
| $m$ | Azimuthal multipole moment of the oriented stack ($m = 0, 2, 4$) | dimensionless |
| $\lambda$ | Optical cluster richness from redMaPPer | dimensionless |
| $\nu$ | Large-scale overdensity / peak-height parameter used for selection cuts | dimensionless |
| $e$ | Ellipticity / elongation parameter used for selection cuts | dimensionless |
| $z$ | Redshift | dimensionless |
| $\Delta z$ | Redshift bin width | dimensionless |
| $\chi^2_{\mathrm{red}}$ | Reduced chi-squared statistic | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — source of the Compton-$y$ tSZ map stacked on cluster positions (with future 30, 40, and 230 GHz Advanced ACT arrays discussed).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — source of the optical galaxy data and cluster catalogs over up to $5000\ \mathrm{sq.\ deg.}$[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster catalog providing cluster positions for Compton-$y$ cutout stacking (extending to $z \sim 0.9$).[^raw]
- [redMaGiC](../entities/redmagic.md) — mock and observed galaxy data used to select and orient clusters along large-scale structure.[^raw]
- [Buzzard](../entities/buzzard.md) — dark-matter-only simulation suite with pasted halo Compton-$y$ maps and mock [redMaGiC](../entities/redmagic.md)/[redMaPPer](../entities/redmapper.md) catalogs used for validation.[^raw]
- **COOP** (`entities/coop`, candidate) — software package used in the analysis.[^raw]
- **Healpy** (`entities/healpy`, candidate) / [HEALPix](../entities/healpix.md) — spherical pixelization and map-handling tools used in the analysis.[^raw]
- [Astropy](../entities/astropy.md) and **NumPy** (`entities/numpy`, candidate) — Python astronomical and numerical libraries used in the analysis.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — millimeter CMB experiment providing the Compton-$y$ map
- [Dark Energy Survey (DES)](../entities/des.md) — optical survey providing galaxy and cluster catalogs
- [redMaPPer](../entities/redmapper.md) — optical cluster finder and catalog
- [redMaGiC](../entities/redmagic.md) — luminous red galaxy sample used for orientation
- [Buzzard](../entities/buzzard.md) — N-body mock galaxy and tSZ simulation
- [Simons Observatory (SO)](../entities/simons-observatory.md) — upcoming 6-frequency CMB experiment for future high-$z$ tSZ stacking
- [CMB-S4](../entities/cmb-s4.md) — future millimeter-wave CMB survey
- [DESI](../entities/desi.md) — spectroscopic survey for future tomographic slicing
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future Southern-sky optical survey
- [eROSITA](../entities/erosita.md) — X-ray survey expected to deliver hundreds of superclusters
- **Fred Young Sub-millimeter Telescope (CCAT-p)** (`entities/ccat-p`, candidate) — upcoming sub-millimeter telescope

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — richness $\lambda$ correlation with the anisotropic Compton-$y$ signal and purity cuts
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — mass-richness systematics in [Buzzard](../entities/buzzard.md) versus DES [redMaPPer](../entities/redmapper.md)
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — combining optical cluster/galaxy surveys with millimeter tSZ maps
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — probing large-scale structure and non-Gaussianity with clusters
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — future potential of anisotropic clustering to complement two-point statistics
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — Compton-$y$ tracer of hot gas thermal energy
- **Oriented Stacking** (`concepts/oriented-stacking`, candidate) — rotating and stacking map cutouts along large-scale structure orientation

## Limitations & Caveats
- The DES cluster sample used in this study covers only a subset of the full DES footprint, making the sample $\sim 14\times$ smaller than the eventual full DES overlap and leaving random errors dominant over the few-percent $y$-map systematic errors.[^raw]
- Mass-richness systematics in [Buzzard](../entities/buzzard.md) affect [redMaPPer](../entities/redmapper.md) cluster selection, though this is mitigated because the mock Compton-$y$ map uses halo information directly and orientation relies on [redMaGiC](../entities/redmagic.md) galaxies.[^raw]
- Disentangling cosmology, galaxy/cluster modeling and selection, and the gas pasting prescription in simulations requires further study (deferred to a follow-up paper applying oriented stacking to the galaxy distribution alone).[^raw]
- DES [redMaPPer](../entities/redmapper.md) clusters are limited to $z \lesssim 0.9$ due to optical flux dimming, limiting high-redshift superclustering studies with current optical catalogs.[^raw]

## Key Figures
- `3_massbins.png` — figure from the raw source directory.[^raw]
- `3panel_deltag.png` — figure from the raw source directory.[^raw]
- `3panel_des_buzz_grf_xe_vs_nu_zbin2.png` — figure from the raw source directory.[^raw]
- `3panel_des_buzz_grf_xe_vs_x_zbin2.png` — figure from the raw source directory.[^raw]
- `3panel_stacks.png` — figure from the raw source directory.[^raw]
- `3panel_y.png` — figure from the raw source directory.[^raw]
- `PkP_allz_bins_fullsky_orient_by_1pt5E12_to_1E15_msun_halos_massgt1e+14_meq2_48reg.png` — figure from the raw source directory.[^raw]
- `PkP_allz_bins_fullsky_orient_by_1pt5E12_to_1E15_msun_halos_massgt1e+14_meq4_48reg.png` — figure from the raw source directory.[^raw]
- `Websky_massbins_m024.png` — figure from the raw source directory.[^raw]
- `act_buzzard_comparison_meq0_nocuts_cuts_1032_2632_18.png` — figure from the raw source directory.[^raw]
- `act_buzzard_comparison_meq2_cuts_1032_2632_3scales.png` — figure from the raw source directory.[^raw]
- `act_buzzard_comparison_meq2_nocuts_cuts_1032_2632_18.png` — figure from the raw source directory.[^raw]
- `act_buzzard_comparison_meq4_cuts_1032_2632_3scales.png` — figure from the raw source directory.[^raw]
- `act_buzzard_comparison_meq4_nocuts_cuts_1032_2632_18.png` — figure from the raw source directory.[^raw]
- `act_covmats_meq2_nocuts_cuts_1032_2632_18.png` — figure from the raw source directory.[^raw]

[^raw]: Lokken, M. (2022). "Superclustering with the Atacama Cosmology Telescope and Dark Energy Survey. I. Evidence for Thermal Energy Anisotropy Using Oriented Stacking." 2022ApJ...933..134L.
