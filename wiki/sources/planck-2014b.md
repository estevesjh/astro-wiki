---
type: Source
title: "Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts"
description: "Derives cosmological constraints on sigma_8, Omega_m, and neutrino mass from 189 S/N > 7 Planck Sunyaev-Zeldovich clusters and highlights tension with Planck primary CMB anisotropies."
tags: ["cluster-cosmology", "sz-cluster-counts", "s8-tension", "author-selection"]
author_selection: true
aliases: ["2014A&A...571A..20P", "1303.5080"]
bibcode: "2014A&A...571A..20P"
arxiv: "1303.5080"
doi: "10.1051/0004-6361/201321521"
year: 2014
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014A&A...571A..20P"
sources:
  - id: "raw"
    resource: "../../raw/2014A&A...571A..20P"
    title: "Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck"
    last_modified: "2014-01-01T00:00:00Z"
---

# Planck Collaboration (2014): Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts

## Summary

This paper derives cosmological parameter constraints in a flat $\Lambda$CDM model from galaxy cluster number counts as a function of redshift using a sub-sample of 189 confirmed clusters from the Planck Sunyaev-Zeldovich (PSZ) catalogue selected above a signal-to-noise threshold of $\mathrm{S/N} > 7$ (with a 35% sky mask applied and all but one cluster having a redshift estimate).[^raw] Using a relation between cluster mass $M$ and integrated SZ signal $Y$ calibrated to X-ray measurements, the analysis constrains the matter density parameter $\Omega_{\mathrm{m}}$ and the power spectrum normalization $\sigma_8$, finding that systematic uncertainties in the $Y$--$M$ relation and halo mass function exceed the statistical uncertainties of the cluster sample.[^raw]

Comparing the PSZ cluster counts against Planck's 2013 primary cosmic microwave background (CMB) temperature anisotropy constraints reveals a significant tension: for the baseline mass bias $(1-b) = 0.8$, the primary CMB model predicts roughly a factor of two more clusters than observed.[^raw] The paper explores two main avenues to reconcile this discrepancy: a much larger X-ray-to-true mass bias of $(1-b) \simeq 0.59$ (which is difficult to reconcile with numerical simulations), or an extension of the minimal $\Lambda$CDM model that suppresses small-scale power, such as non-zero neutrino masses $\sum m_{\nu}$.[^raw]

## Key Claims & Measurements

- **Sample definition:** 189 confirmed galaxy clusters from the Planck SZ (PSZ) catalogue with $\mathrm{S/N} > 7$ outside a 35% sky mask, with redshift estimates for all but one object.[^raw]
- **Baseline flat $\Lambda$CDM constraints (varying mass bias $(1-b) \in [0.7, 1.0]$):** $\sigma_8 = 0.75 \pm 0.03$, $\Omega_{\mathrm{m}} = 0.29 \pm 0.02$, and $\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3} = 0.764 \pm 0.025$.[^raw]
- **Fixed mass bias constraints ($(1-b) = 0.8$, 20% bias):** $\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3} = 0.78 \pm 0.01$ and $\sigma_8 = 0.77 \pm 0.02$.[^raw]
- **Mass bias from simulations:** Comparison of observed mass scaling relations with numerical simulations motivates $(1-b) = 0.8^{+0.2}_{-0.1}$ (plausible range $[0.7, 1.0]$) with 30% scatter in amplitude at a fiducial mass of $6 \times 10^{14}\,M_{\odot}$.[^raw]
- **CMB vs. SZ cluster tension:** For $(1-b) = 0.8$, the Planck primary CMB best-fit $\Lambda$CDM model predicts $\sim 2\times$ more clusters than observed; a joint CMB + SZ likelihood fit sampling $(1-b) \in [0.1, 1.5]$ yields $(1-b) = 0.59 \pm 0.05$ (roughly 40% bias).[^raw]
- **Missing-cluster requirement:** Reconciling the SZ and primary CMB number counts without changing cosmology or mass bias would require Planck to have missed $\sim 40\%$ of clusters with predicted $\mathrm{S/N} > 7$.[^raw]
- **Massive neutrino extension ($\sum m_\nu$):** Combining Planck CMB (Planck+WP) + SZ with $(1-b) = 0.8$ yields a $2.8\sigma$ preference for $\sum m_\nu = (0.53 \pm 0.19)\,\mathrm{eV}$; allowing $(1-b) \in [0.7, 1.0]$ gives $1.9\sigma$ with $\sum m_\nu = (0.40 \pm 0.21)\,\mathrm{eV}$; adding BAO data yields $\sum m_\nu = (0.20 \pm 0.09)\,\mathrm{eV}$ by breaking the $H_0$--$\sum m_\nu$ degeneracy.[^raw]

## Key Equations & Formalism

*(Note: Detailed likelihood and $Y_{500}$--$M_{500}$ scaling equations appear in the middle sections not included in the provided text excerpt; below are the explicit parameterizations and scaling expressions present in the excerpt.)*

- **Cluster count $\sigma_8$--$\Omega_{\mathrm{m}}$ degeneracy combination:**
  $$\sigma_8 \left(\frac{\Omega_{\mathrm{m}}}{0.27}\right)^{0.3}$$
  where $\sigma_8$ is the linear matter power spectrum amplitude on $8\,h^{-1}\mathrm{Mpc}$ scales and $\Omega_{\mathrm{m}}$ is the present-day matter density parameter.[^raw]
- **X-ray mass bias parameterization:**
  $$(1 - b)$$
  denotes the ratio between the X-ray-estimated cluster mass proxy and the true halo mass (with $(1-b) \simeq 0.8$ as the fiducial value from simulations, corresponding to a 20% low bias in X-ray mass).[^raw]
- **X-ray temperature--mass scaling sensitivity:**
  $$M \propto T^{3/2}$$
  expressing how systematic uncertainties in X-ray temperature measurements propagate into hydrostatic mass estimates.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\sigma_8$ | Amplitude of linear matter fluctuations at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Total matter density parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\sum m_{\nu}$ | Sum of neutrino masses over all families | $\mathrm{eV}$ |
| $M$ / $M_{500}$ | Cluster total mass (within $R_{500}$) | $M_{\odot}$ |
| $Y$ / $Y_{500}$ | Integrated Compton-$y$ Sunyaev-Zeldovich signal | angular / physical SZ flux |
| $Y_{\mathrm{X}}$ | X-ray Compton-like mass proxy (gas mass times temperature) | $M_{\odot}\,\mathrm{keV}$ |
| $1-b$ | Ratio of X-ray-estimated mass to true cluster mass (mass bias factor) | dimensionless |
| $T$ | X-ray gas temperature | $\mathrm{keV}$ |
| $\mathrm{S/N}$ | Sunyaev-Zeldovich detection signal-to-noise ratio | dimensionless |

## Data, Mocks & Tools Used

- [Planck Collaboration / CMB](../entities/planck.md) — Provided the Planck SZ (PSZ) cluster catalogue (189 clusters at $\mathrm{S/N} > 7$), the $y$-map, and the primary CMB temperature anisotropy likelihood (Planck+WP).[^raw]
- **BAO and BBN datasets** (`entities/bao-bbn`, candidate) — External baryon acoustic oscillation and Big Bang nucleosynthesis priors combined with Planck SZ and CMB data to break degeneracies such as $H_0$--$\sum m_\nu$.[^raw]
- [WMAP](../entities/wmap.md) — Referenced via WMAP-7/WMAP-9 primary CMB comparisons and WMAP polarization (WP) in the Planck+WP CMB likelihood.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Referenced for South Pole Telescope cluster cosmology and neutrino mass tension analyses.[^raw]

## Entities Mentioned

- [Planck Collaboration / CMB](../entities/planck.md) — Primary mission, PSZ cluster sample, and CMB anisotropy likelihood.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Referenced for independent SZ cluster constraints and neutrino mass discussions.[^raw]
- [SDSS MaxBCG](../entities/maxbcg.md) — Referenced for stacking analyses of X-ray, SZ, and weak-lensing scaling relations.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter inference ($\sigma_8$, $\Omega_{\mathrm{m}}$, $\sum m_\nu$) from redshift-binned SZ cluster number counts.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical mass function predictions (comparing Tinker et al. 2008 and Watson et al. 2012/2013) and high-mass volume uncertainties.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Discrepancy between lower $\sigma_8$ inferred from Planck SZ cluster counts and higher $\sigma_8$ preferred by Planck primary CMB anisotropies.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Calibration of the SZ $Y_{500}$--$M_{500}$ relation using X-ray mass proxies ($Y_{\mathrm{X}}$) and comparison with weak-lensing and simulation scaling relations.[^raw]

## Limitations & Caveats

- **Dominance of mass-calibration systematics:** Uncertainties on $\sigma_8$ and $\Omega_{\mathrm{m}}$ are dominated by gas-physics modeling and systematic uncertainties in the $Y$--$M$ relation rather than cluster sample statistics.[^raw]
- **X-ray temperature and instrument calibration:** Because $M \propto T^{3/2}$, systematic uncertainties in X-ray temperature measurements and instrument calibration directly bias hydrostatic mass estimates.[^raw]
- **Selection and scatter effects:** Biases in the $Y_{500}$--$Y_{\mathrm{X}}$ and $Y_{500}$--$M_{500}$ relations from object selection or underestimated intrinsic scatter correlated with cluster dynamical state could affect completeness and inferred counts, though a $\sim 40\%$ missing-cluster fraction appears inconsistent with hydrodynamical simulations.[^raw]
- **Halo mass function uncertainty:** Theoretical mass functions calibrated on numerical simulations may suffer from volume effects at the highest halo masses (e.g., differences between Tinker et al. 2008 and Watson et al.), though this alone does not resolve the CMB--SZ tension.[^raw]

## Key Figures

- `cosmo_sample.pdf` — Sky distribution of the 189-cluster Planck SZ sub-sample with the 35% Galactic/point-source mask overlaid.[^raw]
- `NEW-base_planck_lowl_lowLike_reorder_2D.pdf` — 2D $\Omega_{\mathrm{m}}$--$\sigma_8$ likelihood contours comparing Planck CMB only (red) against Planck SZ + BAO + BBN (blue) with $(1-b) \in [0.7, 1]$.[^raw]
- `pneutrinos.pdf` — Marginalized posterior distributions for $\sum m_{\nu}$ from Planck CMB alone, Planck CMB + SZ with $(1-b) \in [0.7, 1]$, Planck CMB + SZ + BAO with $(1-b) \in [0.7, 1]$, and Planck CMB + SZ with $(1-b) = 0.8$.[^raw]
- Additional figures present in the raw directory (captions not included in the provided text excerpt): `CPPP_old_C_OSbnH_BAO_on_MMF37_watson_2D_PP.pdf`, `C_OSbnH_BAO_MMF1reorder_2D_pp.pdf`, `Mlim4.pdf`, `comp_ratio.pdf`, `comp_scal.pdf`, `completeness.pdf`, `counts.pdf`, `figA1.pdf`, `lpbvsM.pdf`, `newfig6.pdf`, `noisemap.pdf`, `sigma8.pdf`.[^raw]

[^raw]: Planck Collaboration (2014). "Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts." 2014A&A...571A..20P.
