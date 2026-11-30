---
type: Source
title: "The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog"
description: "Presents the ACT DR6 Sunyaev-Zel'dovich galaxy cluster catalog of 10,040 optically confirmed clusters (including 3,747 in the cosmological Legacy sample) from 2008–2022 millimeter observations."
tags: ["cluster-cosmology", "sz-effect", "act-dr6"]
aliases: ["2026OJAp....955863A", "2507.21459"]
bibcode: "2026OJAp....955863A"
arxiv: "2507.21459"
doi: "10.33232/001c.155863"
year: 2026
first_author: "Aguena, M."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:23:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026OJAp....955863A"
sources:
  - id: "raw"
    resource: "../../raw/2026OJAp....955863A"
    title: "The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog"
    author: "human:aguena"
    last_modified: "2026-01-01T00:00:00Z"
---

# Aguena (2026): The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog

## Summary
This paper presents a blind search for galaxy clusters via the thermal Sunyaev-Zel'dovich (SZ) effect in the [Atacama Cosmology Telescope (ACT)](../entities/act.md) Data Release 6 (DR6) millimeter sky maps, combining daytime and nighttime observations collected from 2008 to 2022 across three frequency bands (`f090`, `f150`, and `f220`) coadded with [Planck](../entities/planck.md) data over roughly $19{,}000\,\mathrm{deg}^2$[^raw]. Using a multi-pass multi-frequency matched filter implemented in **Nemo** (`entities/nemo`, candidate), the authors identify 21,558 cluster candidates and report redshifts and mass estimates for 10,040 optically confirmed clusters detected at signal-to-noise $> 4$ at a reference $2.4\arcmin$ filter scale—more than 1.5 times the size of ACT DR5 catalogs[^raw].

Alongside the full confirmed catalog, the release defines a high signal-to-noise `Legacy sample` of 3,747 clusters ($\mathrm{SNR}_{2.4} > 5.5$) intended for cosmological analyses, accompanied by public masks, flagged regions, random catalogs, noise maps, and end-to-end simulation validation tools[^raw]. Assuming a flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) and an SZ-mass relation consistent with weak-lensing measurements, the sample reaches 90% completeness for $M_{\rm 500c} > 5 \times 10^{14}\,M_\odot$ at $\mathrm{SNR}_{2.4} > 5$, and finds no cluster with a mass-redshift combination extreme enough to falsify standard $\Lambda$CDM with Gaussian initial perturbations[^raw].

## Key Claims & Measurements
- **Catalog size:** Out of 21,558 total SZ cluster candidates, 10,040 are optically confirmed with redshift and mass estimates at $\mathrm{SNR}_{2.4} > 4$, including 1,180 clusters at $z > 1$ and 124 clusters at $z > 1.5$[^raw].
- **Legacy cosmology sample:** A clean, high signal-to-noise subsample of 3,747 clusters is defined at $\mathrm{SNR}_{2.4} > 5.5$ within the ACT Legacy footprint[^raw].
- **Survey maps and beams:** The search uses ACT DR6 + Planck day+night coadded maps (incorporating ACT DR4 data from 2008–2022) in three bands—`f090` ($2.1\arcmin$), `f150` ($1.4\arcmin$), and `f220` ($1.0\arcmin$)—covering $\approx 19{,}000\,\mathrm{deg}^2$[^raw].
- **Mass completeness:** At $\mathrm{SNR}_{2.4} > 5$, the catalog is estimated to be 90% complete for clusters with $M_{\rm 500c} > 5 \times 10^{14}\,M_\odot$ under a weak-lensing-consistent SZ-mass scaling relation[^raw].
- **Cosmological extreme systems:** El Gordo (originally found in a $755\,\mathrm{deg}^2$ ACT survey) remains the most extreme cluster in mass and redshift; no DR6 cluster falsifies standard $\Lambda$CDM with Gaussian initial perturbations[^raw].
- **Optimization bias calibration:** Across 30 end-to-end simulated ACT DR6 map realizations, matched-filter optimization bias $y_0 / y_{0,\mathrm{FP}}$ reaches $1.03$ at $\mathrm{SNR}_{2.4,\mathrm{FP}} \approx 5$ and is fitted by a power law with index $p = 2.1$[^raw].
- **Forward-model validation:** In the Legacy footprint at $\mathrm{SNR}_{2.4} > 5$, **Nemo** (`entities/nemo`, candidate) detects an average of 5,732 clusters across the 30 simulations compared to 5,766 predicted by the forward model (agreement within $<1\%$)[^raw].

## Key Equations & Formalism
- **Multi-frequency matched filter** used by **Nemo** (`entities/nemo`, candidate) to detect SZ clusters:
  $$\psi(k_x, k_y, \nu_i) = A \sum_j \mathbf{N}^{-1}_{ij}(k_x, k_y) f_{\rm SZ}(\nu_j) S(k_x, k_y, \nu_j)$$
  where $(k_x, k_y)$ are spatial frequencies, $\mathbf{N}$ is the inter-frequency noise covariance estimated from the maps, $S$ is the beam-convolved cluster signal template, and $A$ normalizes the filter to return the central Comptonization parameter[^raw].
- **Non-relativistic thermal SZ spectral dependence:**
  $$f_{\rm SZ} = x \frac{e^x + 1}{e^x - 1} - 4$$
  where $x = h\nu / (k_B T_{\rm CMB})$ (with relativistic corrections applied later when inferring cluster masses)[^raw].
- **Matched-filter optimization bias correction:**
  $$C = 1 + \frac{1}{(\mathrm{SNR}_{2.4,\mathrm{FP}})^p}$$
  with $p = 2.1$ fitted from end-to-end simulations (and $C = 1$ when $\mathrm{SNR}_{2.4}$ is 3 or more below the selection cut $\mathrm{SNR}_{2.4,\mathrm{cut}}$) to correct predicted $\tilde{y}_0$ in completeness calculations[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\psi(k_x, k_y, \nu_i)$ | Multi-frequency matched filter in Fourier space | dimensionless / temperature$^{-1}$ |
| $\mathbf{N}_{ij}(k_x, k_y)$ | Noise covariance matrix between frequency channels $\nu_i, \nu_j$ | $\mu\mathrm{K}^2$ |
| $f_{\rm SZ}(\nu)$ | Non-relativistic thermal SZ spectral distortion function | dimensionless |
| $S(k_x, k_y, \nu)$ | Beam-convolved cluster spatial signal template | dimensionless |
| $\theta_{\rm 500c}$ | Angular scale $R_{\rm 500c} / D_{\rm A}$ (reference filter scale $2.4\arcmin$) | arcmin |
| $\mathrm{SNR}$ | Optimal signal-to-noise ratio maximized across all filter scales | dimensionless |
| $\mathrm{SNR}_{2.4}$ | Signal-to-noise ratio measured at the fixed $2.4\arcmin$ reference filter scale | dimensionless |
| $\tilde{y}_0$ | Central Comptonization parameter at the fixed $2.4\arcmin$ filter scale | dimensionless |
| $M_{\rm \Delta c}$ | Spherical overdensity mass enclosing $\Delta \in \{200, 500\}$ times critical density | $M_\odot$ |
| $R_{\rm \Delta c}$ | Cluster radius enclosing mean density $\Delta$ times critical density | Mpc |
| $C$ | Multiplicative optimization bias correction factor $1 + (\mathrm{SNR}_{2.4,\mathrm{FP}})^{-p}$ | dimensionless |
| $\delta$ | `zCluster` optical density contrast statistic at photometric redshift | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6+DR4+Planck day+night coadded millimeter maps (`f090`, `f150`, `f220`) from 2008–2022 observations[^raw].
- [Planck](../entities/planck.md) — Combined with ACT in the coadded maps and used for 353 GHz Galactic dust comparison[^raw].
- **Nemo** (`entities/nemo`, candidate) & **nemo-sim-kit** (`entities/nemo-sim-kit`, candidate) — Multi-pass matched-filter cluster/point-source finder and end-to-end simulation validation pipeline[^raw].
- [Core Cosmology Library (CCL)](../entities/ccl.md) — Used in completeness and number-count forward modeling[^raw].
- [Dark Energy Survey (DES)](../entities/des.md) ([DES Y6](../entities/des-y6.md)), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [KiDS](../entities/kids.md), [SDSS](../entities/sdss.md), [DECaLS](../entities/decals.md), and [Pan-STARRS](../entities/pan-starrs.md) — Optical/IR imaging and footprint overlaps for redshift estimation and confirmation[^raw].
- [redMaPPer](../entities/redmapper.md), [WaZP](../entities/wazp.md), [CAMIRA](../entities/camira.md), **MaDCoWS2** (`entities/madcows2`, candidate), and **zCluster** (`entities/zcluster`, candidate) — Optical/IR cluster finders and photometric redshift estimators cross-matched against ACT candidates[^raw].

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary millimeter survey (MBAC, ACTPol, AdvACT receivers)[^raw].
- [Planck](../entities/planck.md) — Coadded CMB maps and 353 GHz dust map[^raw].
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced for state-of-the-art SZ cluster cosmology and deep SZ catalogs[^raw].
- [SRG/eROSITA](../entities/erosita.md) — eRASS1 Western Galactic hemisphere X-ray cluster catalog cross-matched and compared in overlap footprint[^raw].
- [Dark Energy Survey (DES)](../entities/des.md) & [DES Y6](../entities/des-y6.md) — Optical survey overlap and [redMaPPer](../entities/redmapper.md)/[WaZP](../entities/wazp.md) cluster cross-matching[^raw].
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Deep optical survey overlap and [CAMIRA](../entities/camira.md) S23B cross-matching[^raw].
- [KiDS](../entities/kids.md) — Optical survey overlap and DR4 photometry for `zCluster`[^raw].
- [SDSS](../entities/sdss.md), [DECaLS](../entities/decals.md), [Pan-STARRS](../entities/pan-starrs.md) — Photometry sources for `zCluster` and [redMaPPer](../entities/redmapper.md) cross-matches[^raw].
- [Core Cosmology Library (CCL)](../entities/ccl.md) — Cosmological calculation backend for $N(z)$ and $N(q)$ predictions[^raw].

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal SZ inverse-Compton signal and non-relativistic spectral dependence $f_{\rm SZ}(\nu)$ used for blind cluster detection[^raw].
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Construction of the `Legacy sample` (3,747 clusters at $\mathrm{SNR}_{2.4} > 5.5$) and extreme-cluster tests of $\Lambda$CDM[^raw].
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) HMF used to generate simulated catalogs and forward-model cluster counts[^raw].
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-matching SZ detections with optical/IR cluster catalogs and eRASS1 X-ray clusters, plus weak-lensing-consistent SZ-mass calibration[^raw].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — `zCluster` and external optical/IR cluster finder redshifts assigned to SZ candidates[^raw].
- [Projection Effects](../concepts/projection-effects.md) — Flagging of possible projected systems in catalog redshift warnings[^raw].

## Limitations & Caveats
- **Flat-sky / CAR projection tiling:** Using large tiles at high declination in the plate carrée (`CAR`) projection can bias cluster detection efficiency; DR6 mitigates this using thinner $25\,\mathrm{deg} \times 2\,\mathrm{deg}$ tiles, verified on simulations[^raw].
- **Optimization bias at low S/N:** Matched-filter peak-finding drags low-$\mathrm{SNR}_{2.4}$ detections onto positive noise fluctuations, inflating $\tilde{y}_0$ by $\sim 3\%$ at $\mathrm{SNR}_{2.4,\mathrm{FP}} \approx 5$ and requiring an empirical $C = 1 + (\mathrm{SNR}_{2.4,\mathrm{FP}})^{-2.1}$ correction that diverges at very low S/N unless capped ($C=1$ for $\mathrm{SNR}_{2.4} \le \mathrm{SNR}_{2.4,\mathrm{cut}} - 3$)[^raw].
- **Noise modeling in simulations:** End-to-end simulations exclude point sources and require scaling the white noise by $1.16$ (plus adding $1/f$ atmospheric noise) to match the median real DR6 $\tilde{y}_0$ noise map[^raw].
- **Galactic dust and projected systems:** Extending the search mask to lower Galactic latitudes increases candidate yield in dusty regions, which must be flagged for statistical cosmology samples, and some candidates carry warnings for possible line-of-sight projections[^raw].

## Key Figures
- `Nz_pred_5.0_50.0_10_0.10_2.00_19_2_CCL_100__2.1__cosmo_lowAcc_fast.pdf` — Predicted vs. simulated `Nemo` cluster counts as a function of redshift $z$ at $\mathrm{SNR}_{2.4} > 5$ in the Legacy footprint across 30 realizations[^raw].
- `Nq_pred_5.0_50.0_10_0.10_2.00_19_2_CCL_100__2.1__cosmo_lowAcc_fast.pdf` — Predicted vs. simulated `Nemo` cluster counts as a function of $\mathrm{SNR}_{2.4}$ in the Legacy footprint across 30 realizations[^raw].
- `MzCompleteness_fast_full.pdf` — Mass-redshift completeness across the full search area[^raw].
- `cumulativeArea_massLimit_z0.45_comp0.90.pdf` — Cumulative sky area as a function of 90% completeness mass limit at $z = 0.45$[^raw].
- `cumulativeArea_massLimit_z0.45_comp0.90_deepest20percent.pdf` — Cumulative sky area vs. 90% completeness mass limit at $z = 0.45$ for the deepest 20% of the footprint[^raw].
- `WISEBCGs_colourVz.pdf` — WISE BCG color vs. redshift relation[^raw].
- `a1.jpg`, `a2.jpg`, `a3.jpg`, `b1.jpg`, `b2.jpg`, `b3.jpg`, `c1.jpg`, `c2.jpg`, `c3.jpg` — Optical/IR imaging cutouts of selected cluster candidates[^raw].

[^raw]: Aguena, M. (2026). "The Atacama Cosmology Telescope: DR6 Sunyaev-Zel'dovich Selected Galaxy Clusters Catalog." 2026OJAp....955863A.
