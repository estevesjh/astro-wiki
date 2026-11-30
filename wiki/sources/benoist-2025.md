---
type: Source
title: "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data"
description: "Presents the final DES-Y6 WaZP optical galaxy cluster catalog (>417k clusters up to z=1.32) and characterizes its completeness, redshift accuracy, multiplicity, and centering against SPT and ACT SZE cluster samples."
tags: ["cluster-cosmology", "optical-clusters", "sze", "author-selection"]
author_selection: true
aliases: ["2025arXiv250705360B", "2507.05360"]
bibcode: "2025arXiv250705360B"
arxiv: "2507.05360"
doi: "10.48550/arXiv.2507.05360"
year: 2025
first_author: "Benoist, C."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025arXiv250705360B"
sources:
  - id: "raw"
    resource: "../../raw/2025arXiv250705360B"
    title: "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data"
    author: "human:benoist"
    last_modified: "2025-01-01T00:00:00Z"
---

# Benoist (2025): The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data

## Summary
This work presents and characterizes the final galaxy cluster catalog produced by the [WaZP](../entities/wazp.md) cluster finder applied to the full six-year observations of the [Dark Energy Survey (DES)](../entities/des.md) ([DES-Y6](../entities/des-y6.md)).[^raw] Unlike red-sequence-based finders such as [redMaPPer cluster finder](../entities/redmapper.md), [WaZP](../entities/wazp.md) detects clusters without relying on the presence of a red sequence, operating on a magnitude-limited $z$-band galaxy catalog ($z < 23.4$, average density $15.84\text{ galaxies arcmin}^{-2}$) over an effective unmasked area of $4,545\,\mathrm{deg}^2$ ($\sim 90\%$ of the total DES footprint).[^raw]

Photometric redshifts are computed using the [DNF](../entities/dnf.md) machine learning algorithm trained on 592,269 spectroscopic galaxies up to $z = 2.0$, achieving substantial improvements over [DES Year 1](../entities/des-y1.md) due to deeper Single-Object Fitting (SOF) photometry and a sixfold larger spectroscopic training sample.[^raw] Adopting the $z$-band as the reference band increases the maximum completeness redshift $z_{\max}$ by $\sim 0.14$ on average (up to $0.3$) compared to DES-Y1.[^raw]

To evaluate completeness, purity, centering, and multiplicity, the [DES-Y6](../entities/des-y6.md) [WaZP](../entities/wazp.md) catalog is cross-matched against Sunyaev-Zel'dovich Effect (SZE) cluster catalogs from the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [ACT](../entities/act.md).[^raw] Nearly all well-sampled SZE systems have optical counterparts, and the optical-SZE centering offset distribution is well described by a two-component Rayleigh model consistent with the combined optical and SZE beams once multi-counterpart systems are excluded.[^raw]

## Key Claims & Measurements
- The full [DES-Y6](../entities/des-y6.md) [WaZP](../entities/wazp.md) catalog contains 417k detected clusters with richness $\lambda \ge 5$ up to $z = 1.32$ over $4,545\,\mathrm{deg}^2$; a depth-homogenized cosmological subset contains 33k rich ($\lambda > 25$) clusters (a 25% reduction in total counts after completeness cuts).[^raw]
- Over 25k [WaZP](../entities/wazp.md) clusters are assigned spectroscopic redshifts, yielding a cluster redshift bias of $0.2\%$ and an average scatter of $1.4\%$.[^raw]
- For individual galaxies in the common $0 < z < 1$ range, [DNF](../entities/dnf.md) photometric redshift bias improves from $0.7\%$ (DES-Y1) to $0.3\%$ (DES-Y6), scatter improves from $4.9\%$ to $3.2\%$, and the catastrophic failure fraction ($|\delta_z| > 0.15$) drops from $6.8\%$ to $3.4\%$, with reduced $\chi_r^2 = 1.02$ for $z_{\rm phot} \ge 0.25$.[^raw]
- Over $95\%$ of rich ($\lambda > 50$) clusters in [DES Year 1](../entities/des-y1.md) are recovered in DES-Y6 with compatible richness assignments.[^raw]
- Essentially all SZE clusters well sampled within the DES-Y6 footprint and below the local $z_{\max}$ limit (801 for SPT and 1,842 for ACT) have a [WaZP](../entities/wazp.md) counterpart, with $93\%$ of matched pairs having consistent redshifts (scatter $1\text{--}2\%$, offset $< 1\%$).[^raw]
- Conversely, $>90\%$ of optical detections with $\lambda \gtrsim 175$ (and $\lambda \gtrsim 150$ in deeper SZE regions) have an SZE counterpart.[^raw]
- Between $15\%$ and $20\%$ of SZE-matched systems have more than one possible [WaZP](../entities/wazp.md) counterpart at the same redshift within $R_{500c}$, indicating potential interacting or unrelaxed systems.[^raw]
- Modeling the optical-SZE centering offset distribution with two Rayleigh distributions yields a primary component containing $80\text{--}90\%$ of clusters with scatter $\sigma_0 \approx 3\text{--}6\%$ of $R_{500c}$ (e.g., $f_{\rm cen} = 0.83^{+0.03}_{-0.04}$, $\sigma_0 = 0.031^{+0.014}_{-0.016}$ at $\mathrm{SNR} > 4.0$, and $f_{\rm cen} = 0.86^{+0.06}_{-0.07}$, $\sigma_0 = 0.042^{+0.013}_{-0.015}$ at $\mathrm{SNR} > 5.0$) and a secondary component with $5\text{--}20\times$ larger offsets.[^raw]

## Key Equations & Formalism
- Normalized photometric redshift residual used to evaluate [DNF](../entities/dnf.md) bias $b_z = \langle \delta_z \rangle$, scatter $\sigma_z = \mathrm{std}(\delta_z)$, and catastrophic failure fraction $f_z^{\rm cf} = \mathrm{frac}(|\delta_z| > 0.15)$:
  $$\delta_z = \frac{z_{\rm phot} - z_{\rm spec}}{1 + z_{\rm spec}}$$
  where $z_{\rm phot}$ is the photometric redshift and $z_{\rm spec}$ is the spectroscopic redshift.[^raw]
- Reduced chi-squared validating the 1-$\sigma$ [DNF](../entities/dnf.md) photometric redshift error estimates $z_{\rm phot}^{\rm err}$:
  $$\chi_r^2 = \frac{1}{N_{\rm dof}} \sum \frac{(z_{\rm phot} - z_{\rm spec})^2}{(z_{\rm phot}^{\rm err})^2}$$
  where $N_{\rm dof}$ is the number of degrees of freedom.[^raw]
- Maximum redshift $z_{\max}$ for complete richness estimation at local $10\sigma$ survey depth $m_{\rm lim}$:
  $$m_{\rm lim} = m^*(z_{\max}) + \delta\mathrm{mag}$$
  where $m^*(z)$ is the characteristic luminosity-function magnitude and $\delta\mathrm{mag} = 2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | WaZP optical cluster richness | dimensionless |
| $z_{\rm phot}$ | DNF photometric redshift | dimensionless |
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $\delta_z$ | Normalized photometric redshift residual | dimensionless |
| $\sigma_z$ | Photometric redshift scatter excluding catastrophic outliers | dimensionless |
| $b_z$ | Mean photometric redshift bias | dimensionless |
| $f_z^{\rm cf}$ | Fraction of catastrophic redshift failures ($|\delta_z| > 0.15$) | dimensionless |
| $z_{\rm phot}^{\rm err}$ | Estimated 1-$\sigma$ DNF photometric redshift uncertainty | dimensionless |
| $z_{\max}$ | Maximum redshift for complete richness estimation | dimensionless |
| $m^*$ | Characteristic magnitude at knee of luminosity function | mag |
| $m_{\rm lim}$ | $10\sigma$ limiting magnitude in reference band | mag |
| $R_{500c}$ | Cluster radius enclosing 500 times critical density | Mpc |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) ([DES-Y6](../entities/des-y6.md)) — 6-year COADD and Y6 Gold galaxy catalog ($grizY$ photometry, SOF magnitudes, EXTENDED\_FITVD star-galaxy separation).[^raw]
- [WaZP](../entities/wazp.md) — Non-red-sequence optical galaxy cluster finder applied to DES-Y6.[^raw]
- [DNF](../entities/dnf.md) — Directional Neighborhood Fitting machine-learning photometric redshift estimator.[^raw]
- **ClEvaR** (`entities/clevar`, candidate) — Cluster cross-matching software used for optical-optical and optical-SZE comparisons.[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelization ($\mathrm{NSIDE}=4096$) for footprint, depth, and $z_{\max}$ maps.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR16 spectroscopic redshifts providing $>50\%$ of the DNF training sample.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — HFI 857 GHz all-sky map used to mask Galactic cirrus regions.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary optical/NIR imaging survey ($5,000\,\mathrm{deg}^2$).
- [DES Year 1](../entities/des-y1.md) — Baseline earlier WaZP release (Paper-1) used for completeness and redshift comparisons.
- [DES-Y6](../entities/des-y6.md) — Final six-year DES data release analyzed in this work.
- [WaZP](../entities/wazp.md) — Wavelet Z Photometric cluster finder.
- [redMaPPer cluster finder](../entities/redmapper.md) — Red-sequence cluster finder compared in Paper-1 and SZE centering literature.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter SZE survey cross-matched with WaZP (combined releases).
- [ACT](../entities/act.md) — Atacama Cosmology Telescope SZE cluster catalog cross-matched with WaZP.
- [SPT-3G](../entities/spt-3g.md) — Next-generation SPT SZE survey noted for future multiwavelength studies.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey noted for multiwavelength cluster studies.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming wide-field optical survey.
- [Euclid](../entities/euclid.md) — Upcoming optical/NIR space survey.
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming millimeter SZE survey.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic redshift training source (DR16).
- [Planck Collaboration / CMB](../entities/planck.md) — Source of 857 GHz Galactic dust map.

## Concepts Covered
- [Cluster richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ defined without red-sequence selection down to $m^*(z) + 2$.
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Cosmological utility of depth-homogenized cluster samples and selection functions.
- [Halo mass function](../concepts/halo-mass-function.md) — Mass density of dark matter halos constrained by cluster abundance evolution.
- [Mass-richness relation](../concepts/mass-richness-relation.md) — Scaling between WaZP $\lambda$ and SZE mass (preliminary comparison; full calibration deferred).
- [Miscentering](../concepts/miscentering.md) — Two-component Rayleigh modeling of optical-SZE centering offsets relative to $R_{500c}$.
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — Cross-matching optical WaZP clusters with SPT and ACT SZE catalogs.
- [Projection effects](../concepts/projection-effects.md) — Line-of-sight ambiguities and multi-counterpart SZE systems ($15\text{--}20\%$).

## Limitations & Caveats
- The full [WaZP](../entities/wazp.md) catalog ($\lambda \ge 5$) is subject to spatially varying survey depth; cosmological analyses require the depth-homogenized subset ($\lambda > 25$, 25% count reduction).[^raw]
- High-background regions at survey edges and Galactic cirrus locations (identified via Planck 857 GHz) required manual masking to suppress false-positive galaxy concentrations.[^raw]
- Missing SZE counterparts for optical detections are likely driven by SZE SNR cuts and survey selection functions, while rare missing optical counterparts for SZE clusters are caused by bright stars, foreground galaxies, or redshifts exceeding the local $z_{\max}$ limit.[^raw]
- A small subset of optical-SZE pairs with discrepant redshifts stems from two rich optical counterparts aligned along the same line of sight.[^raw]
- Full [WaZP](../entities/wazp.md) mass-richness calibration and simulation-based selection function characterization are deferred to companion papers.[^raw]

## Key Figures
- `HFI_857_DES.png` — Planck HFI 857 GHz dust map over the DES footprint used to identify and mask Galactic cirrus.[^raw]
- `ngals_dist.png` — Richness distribution of detected DES-Y6 WaZP clusters.[^raw]
- `venn3.png` — Three-way overlap comparison across cluster catalogs.[^raw]
- `multiplicity_ngals_cut.png` — Multiplicity of WaZP counterparts per SZE-matched system as a function of richness threshold.[^raw]
- `da_arcmin_cf8cf8.png` — Angular centering offset distribution in arcminutes between WaZP and SZE cluster centers.[^raw]
- `da_r500_final_kfix_cf8cf8_unified_wbeam_2p.png` — Centering offset distribution in units of $R_{500c}$ fitted with the two-component Rayleigh + beam model.[^raw]
- `da_r500_final_pars_kfix_cf8cf8_unified_wbeam.png` — Posterior constraints on the two-component Rayleigh centering model parameters.[^raw]
- `mz_scat_cf0.5_v3_act.png` — Mass-redshift distribution and scatter for WaZP-ACT matched clusters.[^raw]
- `mz_scat_cf0.5_v3_spt.png` — Mass-redshift distribution and scatter for WaZP-SPT matched clusters.[^raw]
- `mosaic.png` — Mosaic of DES-Y6 optical cluster cutouts.[^raw]
- `des_cutout_superpo_CLS_01_ACT-CL_J0357.8-4859_framed_color.png` — DES color cutout with WaZP and ACT-CL J0357.8-4859 overlays.[^raw]
- `des_cutout_superpo_CLS_05_ACT-CL_J0109.8-3613_framed_color.png` — DES color cutout with WaZP and ACT-CL J0109.8-3613 overlays.[^raw]
- `des_cutout_superpo_CLS_06_ACT-CL_0159.3-5100_framed_color.png` — DES color cutout with WaZP and ACT-CL 0159.3-5100 overlays.[^raw]
- `des_cutout_superpo_CLS_09_SPT-CL_J0143-4452_framed_color.png` — DES color cutout with WaZP and SPT-CL J0143-4452 overlays.[^raw]
- `des_cutout_superpo_CLS_10_SPT-CL_J0225-4327_framed_color.png` — DES color cutout with WaZP and SPT-CL J0225-4327 overlays.[^raw]

[^raw]: Benoist, C. (2025). "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data." 2025arXiv250705360B.
