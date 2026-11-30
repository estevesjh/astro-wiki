---
type: Source
title: "A joint SZ-X-ray-optical analysis of the dynamical state of 288 massive galaxy clusters"
description: "Joint DES Y3 optical, SPT-SZ, Chandra, and XMM-Newton analysis classifying the dynamical state of 288 massive galaxy clusters at 0.1 <= z <= 0.9 and comparing their luminosity functions and BCG properties."
tags: ["galaxy-clusters", "dynamical-state", "multiwavelength"]
aliases: ["2020MNRAS.495..705Z", "2004.01721"]
bibcode: "2020MNRAS.495..705Z"
arxiv: "2004.01721"
doi: "10.1093/mnras/staa1157"
year: 2020
first_author: "Zenteno, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.495..705Z"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.495..705Z"
    title: "A joint SZ-X-ray-optical analysis of the dynamical state of 288 massive galaxy clusters"
    author: "human:zenteno"
    last_modified: "2020-01-01T00:00:00Z"
---

# Zenteno (2020): A joint SZ-X-ray-optical analysis of the dynamical state of 288 massive galaxy clusters

## Summary
Zenteno et al. (2020) combine optical imaging from the first three years of the [Dark Energy Survey (DES)](../entities/des.md) ([DES Year 3](../entities/des-y3.md)) with Sunyaev-Zeldovich (SZ) detections from the 2,500 deg$^2$ [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) survey and archival X-ray observations from the [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) to characterize the dynamical state of 288 massive galaxy clusters over $0.1 \lesssim z \lesssim 0.9$.[^raw] By measuring spatial offsets between the brightest cluster galaxy (BCG) and the intracluster gas center—traced by the SPT-SZ centroid and X-ray centroid or peak—alongside X-ray morphological indices, the authors test whether SZ-selected samples exhibit a higher merger fraction than X-ray-selected samples and find no evidence for an elevated merger fraction in SPT-SZ clusters.[^raw]

Using these multiwavelength proxies, the study identifies the most disturbed and relaxed cluster subsamples, with roughly half of the disturbed systems lying at $z \gtrsim 0.5$.[^raw] Comparing Schechter luminosity function fits between disturbed and relaxed clusters reveals no significant difference at $z \le 0.55$, whereas at $z > 0.55$ disturbed clusters exhibit steeper faint-end slopes and brighter characteristic magnitudes, and relaxed clusters host brighter BCGs.[^raw] The red-sequence galaxy population is found to be less sensitive to cluster dynamical state than the overall cluster galaxy population.[^raw]

## Key Claims & Measurements
- **Cluster sample & cosmology:** The analysis assumes a flat $\Lambda$CDM cosmology with $H_0 = 68.3\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_{\rm M} = 0.299$, starting from 516 (387) optically confirmed SPT-SZ clusters at $\mathrm{S/N} > 4.5$ ($5$) with a nearly redshift-independent mass threshold $M_{200} > 4 \times 10^{14}\ M_\odot$.[^raw]
- **DES Y3–SPT selection cuts:** Applying redshift and mass cuts of $z \in [0.1, 0.9]$ and $M_{200} < 9 \times 10^{14}\ M_\odot$ (to mitigate mass-selection bias toward massive relaxed X-ray systems) yields the final DESY3-SPT sample of 288 massive clusters.[^raw]
- **Survey depth:** DES Y3 multi-object PSF-fitting photometry reaches an average depth of $m^* + 2$ up to $z = 0.66 \pm 0.04$ at $10\sigma$ and $z = 0.83 \pm 0.06$ at $5\sigma$.[^raw]
- **BCG identification & purity:** BCGs are selected within $r_{200}$ by combining visual inspection of $gri$/$riz$ pseudo-color images with automated red-sequence fitting ($\pm 0.22$ mag color window around a passively evolving simple stellar population model, capped at $m^* - 4$ at the bright end).[^raw] Statistical background checks give a $14\%$ chance of BCG misidentification across the sample, while spectroscopic cross-matching indicates a $\sim 2\%$ misidentification rate (consistent with 20–30% of [redMaPPer](../entities/redmapper.md) centrals not being the brightest cluster member).[^raw]
- **Merger fraction & dynamical state:** The radial distribution of BCG–gas offsets provides no evidence that SPT SZ-selected clusters include a higher fraction of mergers than X-ray-selected cluster samples.[^raw]
- **Luminosity function & BCG evolution at $z > 0.55$:** Schechter function fits to disturbed versus relaxed clusters agree at lower redshift but diverge at $z > 0.55$, where disturbed clusters show steeper faint-end slopes ($\alpha$) and brighter characteristic magnitudes ($M^*$), while relaxed clusters tend to host brighter BCGs; red-sequence galaxies are less affected by dynamical state than the total galaxy population.[^raw]
- **Relaxed vs. disturbed classification criteria:** Relaxed clusters are selected if the BCG lies within $42\ \mathrm{kpc}$ ($71\ \mathrm{kpc}$) of the X-ray peak (centroid), if central entropy $K_0 < 30\ \mathrm{keV\,cm}^2$, or if X-ray photon asymmetry $A_{\rm phot} \le 0.1$; disturbed clusters are selected primarily via BCG–SZ offsets exceeding $0.4\,r_{200}$ or via $A_{\rm phot}$.[^raw]

## Key Equations & Formalism
- **Statistical BCG misidentification probability** over background red-sequence galaxies in an annulus spanning $1$–$3\,r_{200}$ (8 times the cluster area):
  $$P_{\rm tot} = 1 - \sum_{i=0}^{6} p_i \frac{1}{1 + N_{{\rm BCG},i}^{\rm back}/8} = 14\%$$
  where $p_i$ is the fraction of clusters with $i$ red-sequence galaxies brighter than the candidate BCG in the background region ($p_0 = 26\%$, $p_1 = 32\%$, $p_2 = 23\%$, $p_3 = 10\%$, $p_4 = 6\%$, $p_5 = 2\%$, $p_6 = 1\%$), and $N_{{\rm BCG},i}^{\rm back}$ is that background count.[^raw]
- **Disturbed cluster BCG–SZ offset threshold:**
  $$d_{\mathrm{BCG-SZ}} > 0.4\,r_{200}$$
  where $d_{\mathrm{BCG-SZ}}$ is the projected spatial offset between the BCG and the SPT-SZ centroid, and $r_{200}$ is the radius enclosing a mean density of $200\rho_{\rm crit}(z)$.[^raw]
- **X-ray relaxation thresholds** (applied alongside BCG–X-ray peak/centroid offsets of $< 42 / 71\ \mathrm{kpc}$):
  $$K_0 < 30\ \mathrm{keV\,cm}^2, \qquad A_{\rm phot} \le 0.1$$
  where $K_0$ is the central gas entropy and $A_{\rm phot}$ is the X-ray photon asymmetry index.[^raw]
- *(Note: Formalism sections defining the Schechter luminosity function parameters $\alpha$ and $M^*$ were in the truncated middle portion of the provided LaTeX source, though fitted $(\alpha, M^*)$ values across All, Intermediate, Unrelaxed, Relaxed, Not Gaussian, and Gaussian subsamples are tabulated in the source.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $M_{200}$ | Cluster mass within $r_{200}$ (relative to critical density) | $M_\odot$ |
| $M_{500}$ | SZE-based cluster mass within $r_{500}$ (relative to critical density) | $M_\odot$ |
| $r_{200}$ | Radius within which mean density is $200\rho_{\rm crit}(z)$ | $\mathrm{Mpc}$ (or $h^{-1}\mathrm{kpc}$) |
| $\lambda$ | Optical cluster richness (redMaPPer) | dimensionless |
| $m^*$ | Characteristic apparent magnitude of the cluster galaxy population | $\mathrm{mag}$ (AB) |
| $P_{\rm tot}$ | Statistical probability of BCG misidentification | dimensionless |
| $N_{{\rm BCG},i}^{\rm back}$ | Background red-sequence galaxies brighter than candidate BCG in $1$–$3\,r_{200}$ | count |
| $K_0$ | Central intracluster gas entropy | $\mathrm{keV\,cm}^2$ |
| $A_{\rm phot}$ | X-ray morphological photon asymmetry index | dimensionless |
| $T_X$ | X-ray intracluster gas temperature | $\mathrm{keV}$ |
| $L_X$ | X-ray cluster luminosity | $\mathrm{erg\,s^{-1}}$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — $griz$ optical imaging from [DECam](../entities/decam.md) over $\sim 5,000\ \mathrm{deg}^2$ (DES Y3 Gold catalog and DESDM photometry) for BCG identification, red-sequence fitting, and cluster galaxy luminosity functions.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $2,500\ \mathrm{deg}^2$ SZ cluster catalog (516 clusters at $\mathrm{S/N} > 4.5$), providing SZ centroids and $M_{500}$ masses converted to $M_{200}$.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray Visionary Project (XVP) morphological/cool-core classifications and public archival reductions via the MATCha pipeline ($T_X$, $L_X$, X-ray centroids, and peaks).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) / [XMM Cluster Survey (XCS)](../entities/xcs.md) — Archival XMM X-ray counterparts identified using the XAPA wavelet detection algorithm (extended sources with $> 100$ photon counts within $1.5\ \mathrm{Mpc}$).[^raw]
- [redMaPPer](../entities/redmapper.md) — DES Y3 redMaPPer ($\lambda > 20$) catalog used to cross-check cluster matching and BCG selection consistency.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the footprint and photometry.[^raw]
- [DES Year 3](../entities/des-y3.md) — Specific three-year DES data release used in the DESY3-SPT sample.[^raw]
- [DECam](../entities/decam.md) — Wide-field optical camera on the Blanco telescope used for DES imaging.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter-wave SZ survey supplying the parent cluster catalog and gas centroids.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — High-resolution X-ray observatory providing XVP and MATCha archival cluster centroids, peaks, $K_0$, and $A_{\rm phot}$.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray space observatory providing complementary archival cluster detections.[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — Survey pipeline supplying extended XMM-Newton counterparts.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder compared against the DESY3-SPT BCG catalog.[^raw]
- [Planck Collaboration](../entities/planck.md) — Referenced for SZ cluster samples and spectroscopic/redshift compilations.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Referenced among large SZ cluster surveys.[^raw]

## Concepts Covered
- [Miscentering](../concepts/miscentering.md) — Spatial offsets between the BCG and the SZ/X-ray gas center used as the primary dynamical state proxy.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — BCG identification, misidentification rates, and BCG luminosity differences between relaxed and disturbed clusters at $z > 0.55$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint SZ, X-ray, and optical cross-matching to classify cluster dynamical states.[^raw]
- [Galaxy Stellar Mass and Luminosity Functions](../concepts/stellar-mass-function.md) — Schechter luminosity function fits ($\alpha$, $M^*$) for all galaxies and red-sequence galaxies as a function of dynamical state and redshift.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a physical mechanism transforming galaxies and producing jellyfish galaxies in disturbed clusters.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental transformation of cluster galaxies and differential impact on red-sequence vs. total galaxy populations.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological motivation for studying disturbed clusters and mass-selected SZ samples.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda > 20$ cut used when matching DESY3-SPT clusters to redMaPPer Y3.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Red-sequence photometric redshift priors ($\Delta z = \pm 0.15$) combined with literature spectroscopic redshifts.[^raw]

## Limitations & Caveats
- **X-ray selection mass bias:** Archival X-ray observations (especially Chandra XVP) preferentially target the most massive SPT systems, causing relaxed clusters selected via X-ray proxies to skew toward higher masses unless restricted to $M_{200} < 9 \times 10^{14}\ M_\odot$ and $z \in [0.1, 0.9]$.[^raw]
- **BCG misidentification:** Statistical background tests indicate a $14\%$ conservative upper-limit probability of BCG misidentification (and $\sim 2\%$ from spectroscopic cross-matching), while differences between stacked and single-epoch photometry can alter BCG choices in crowded or masked regions.[^raw]
- **Incomplete X-ray coverage:** Not all DESY3-SPT clusters in the XMM-Newton footprint have XCS counterparts due to low exposure time, high background, chip gaps, or field-of-view edges.[^raw]
- **Truncated source excerpt:** Middle sections of the manuscript (including detailed Schechter fitting methodology and intermediate results text) were omitted from the input excerpt, limiting extraction of intermediate prose details.[^raw]

## Key Figures
- `BCG-SZ_offsets_distribution_Y3_m200_v3.png` — Mass–redshift distribution of SPT clusters imaged with DES Y3 data, showing the $z \in [0.1, 0.9]$ and $M_{200} < 9 \times 10^{14}\ M_\odot$ selection box and BCG–SZ offset coding.[^raw]
- `final_density_relaxed_disturbed.pdf` — Optical density contours, $r_{200}$ and $0.4\,r_{200}$ circles, X-ray peaks, and $i$-band BCG cutouts for the 12 highest-redshift relaxed (top) and disturbed (bottom) clusters.[^raw]
- `ALL_RELAX_vs_DISTURBED_BCGs_color_distribution_py.pdf` — Color distribution comparison of BCGs in relaxed versus disturbed clusters.[^raw]
- `BCG_CDF.png` — Cumulative distribution function of BCG properties/offsets.[^raw]
- `LF_fourPanels25CLS_Randome2_zhigher_z055_M3.pdf` — Four-panel luminosity function comparison for the high-redshift ($z > 0.55$) subsample.[^raw]
- `LF_fourPanels26CLS_Randome2_zlower_z055_M3_oldaxes.pdf` — Four-panel luminosity function comparison for the low-redshift ($z < 0.55$) subsample.[^raw]
- `MASTER_ALL_C_mssub_list_1R200_VARIABLEpctC_80gals_M3_BCGcenter.pdf` — Luminosity function / Schechter parameter summary within $1\,r_{200}$ centered on the BCG.[^raw]
- `MASTER_CC_XRAY_C_0_8810_MASTER_SZXRAY_C_0_7800_0_5R200_VARIABLEpctC_10gals_weighted_mean_ALL_manual.pdf` — Luminosity function comparison within $0.5\,r_{200}$ for cool-core/X-ray and SZ-X-ray subsamples.[^raw]
- `MASTER_CC_XRAY_DISTURBED_M200.pdf` — Mass ($M_{200}$) comparison across cool-core, X-ray, and disturbed cluster subsamples.[^raw]
- `Y3_MOF_LinConvolved_Y3MzCut.png` — DES Y3 multi-object fitting (MOF) depth/completeness diagnostic for the mass–redshift-cut sample.[^raw]
- `alphaevolution.png` — Redshift evolution of the Schechter faint-end slope $\alpha$.[^raw]
- `fullGTC_r200.pdf` — Joint posterior contour plot for Schechter parameters within $r_{200}$.[^raw]
- `histogram.pdf` — Distribution histogram of cluster/offset measurements.[^raw]

[^raw]: Zenteno, A. (2020). "A joint SZ-X-ray-optical analysis of the dynamical state of 288 massive galaxy clusters." 2020MNRAS.495..705Z.
