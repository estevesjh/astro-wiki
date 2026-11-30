---
type: Source
title: "Cosmological Constraints from Galaxy Clusters in the 2500 Square-degree SPT-SZ Survey"
description: "Derives cosmological constraints on LCDM, neutrino mass, relativistic species, and dark energy from tSZ-selected galaxy clusters in the 2500 deg^2 SPT-SZ survey calibrated with Chandra X-ray and weak-lensing mass priors."
tags: ["cluster-cosmology", "sz-clusters", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2016ApJ...832...95D", "1603.06522"]
bibcode: "2016ApJ...832...95D"
arxiv: "1603.06522"
doi: "10.48550/arXiv.1603.06522"
year: 2016
first_author: "de Haan, T."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016ApJ...832...95D"
sources:
  - id: "raw"
    resource: "../../raw/2016ApJ...832...95D"
    title: "Cosmological Constraints from Galaxy Clusters in the 2500 Square-degree SPT-SZ Survey"
    author: "human:de-haan"
    last_modified: "2016-01-01T00:00:00Z"
---

# de Haan (2016): Cosmological Constraints from Galaxy Clusters in the 2500 Square-degree SPT-SZ Survey

## Summary
This paper presents cosmological parameter constraints from galaxy clusters detected via the thermal Sunyaev-Zel'dovich (tSZ) effect across the full $2500~\mathrm{deg}^2$ SPT-SZ survey.[^raw] The analysis uses a high-purity ($\sim 95\%$) subsample of cluster candidates selected at redshift $z > 0.25$ and tSZ detection significance $\xi > 5$, where the selection function is nearly redshift-independent.[^raw] To tie the observed cluster abundance as a function of $\xi$ and $z$ to the theoretical halo mass function, the authors calibrate the SZ-mass scaling relation using follow-up X-ray integrated pressure ($Y_X$) measurements from the Chandra X-ray Observatory, anchored to an overall mass-scale normalization prior derived from recent weak gravitational lensing studies (Hoekstra et al. 2015 and Weighing the Giants).[^raw]

Methodologically, the authors introduce a likelihood algorithm that scales linearly rather than exponentially with the number of mass proxies, enabling computationally tractable joint modeling of multiple observables with power-law scaling relations and potentially correlated log-normal scatter.[^raw] Under a spatially flat $\Lambda\mathrm{CDM}$ cosmology with $\sum m_\nu = 0.06~\mathrm{eV}$, the SPT-SZ cluster sample combined with $H_0$ and BBN priors yields constraints on $\sigma_8$ and $\Omega_m$ that are in good agreement with cosmic microwave background (CMB) measurements from SPT, WMAP, and Planck, as well as with independent cluster surveys such as Weighing the Giants (WtG).[^raw] Extending the analysis to free $\sum m_\nu$, $N_{\mathrm{eff}}$, and the dark energy equation of state $w$, the cluster data break geometric degeneracies when combined with CMB, BAO, $H_0$, and SNe datasets, tightening constraints on $w$ and remaining consistent with $\Lambda\mathrm{CDM}$ ($w = -1$).[^raw]

## Key Claims & Measurements
- **Sample selection:** Uses SPT-SZ cluster candidates from Bleem et al. (2015) with $z > 0.25$ and detection significance $\xi > 5$, corresponding to a $\sim 95\%$ purity threshold across 19 survey fields ($2500~\mathrm{deg}^2$) observed at 95 and 150 GHz to $\lesssim 18~\mu\mathrm{K}$-arcmin depth at 150 GHz (exact candidate counts are stored in an unexpanded LaTeX macro in the provided source excerpt).[^raw]
- **Weak-lensing mass calibration prior:** Adopts a purely weak-lensing-based prior on the overall mass scale from a reanalysis of Vikhlinin et al. (2009) using Hoekstra et al. (2015) and WtG weak-lensing mass estimates, with a $1\sigma$ width of $10\%$ limited by the small number of calibration clusters.[^raw]
- **Linear-scaling multi-proxy likelihood:** Introduces a numerical likelihood algorithm scaling linearly with the number of mass proxies, allowing marginalization over all possible correlations between observables with log-normal scatter.[^raw]
- **$\Lambda\mathrm{CDM}$ consistency:** Combining SPT-SZ clusters with $H_0 + \mathrm{BBN}$ priors ($\sum m_\nu = 0.06~\mathrm{eV}$) yields $\sigma_8$, $\Omega_m$, and $S_8$-like parameter constraints consistent with SPT, WMAP9, Planck+WP CMB, and WtG cluster constraints ($\sigma_8 = 0.830 \pm 0.035$, $\Omega_m = 0.259 \pm 0.030$ for WtG; exact SPT-SZ macro values are omitted in the provided excerpt).[^raw]
- **Neutrino mass & relativistic species:** Allowing $\sum m_\nu$ to vary with Planck CMB + BAO causes the posterior to peak at positive neutrino mass while remaining consistent with zero; simultaneously freeing $\sum m_\nu$ and $N_{\mathrm{eff}}$ with CMB+$H_0$+BAO yields consistent constraints (exact macro values omitted in the provided excerpt).[^raw]
- **Dark energy equation of state ($w\mathrm{CDM}$):** Combining SPT-SZ clusters with priors on $H_0$ and $\Omega_b h^2$ yields a $w$ constraint consistent with $w = -1$; adding SPT-SZ clusters to Planck+WP+$H_0$+BAO+SNe breaks the $w$–$\sigma_8$ degeneracy and improves the $w$ constraint (exact macro values omitted in the provided excerpt).[^raw]
- **Survey field overlap:** Overlapping regions comprise $\sim 2\%$ of the survey area; 18 candidates correspond to 9 physical clusters detected in two fields, treated as independent with negligible impact on cosmological constraints.[^raw]

## Key Equations & Formalism
- **Spherical overdensity cluster mass definition:**
  $$M_{\Delta} = \frac{4}{3} \pi R_{\Delta}^3 \Delta \rho_c(z)$$
  where $M_{\Delta}$ is the mass enclosed within radius $R_{\Delta}$ at mean interior density equal to $\Delta$ times the critical density $\rho_c(z)$ of the universe at redshift $z$.[^raw]
- **Approximate $f_{\mathrm{gas}}$ comparison prior:**
  $$\frac{\Omega_b}{\Omega_m} h^{1.5} = 0.089 \pm 0.012$$
  used to mimic the cluster gas-mass fraction ($f_{\mathrm{gas}}$) constraints of Mantz et al. (2014) when comparing SPT-SZ cosmological contours directly against WtG in the $\sigma_8$–$\Omega_m$ plane.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | SPT-SZ tSZ cluster detection significance | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $M_{\Delta}$ | Spherical overdensity cluster mass at overdensity $\Delta \rho_c(z)$ | $M_\odot$ |
| $R_{\Delta}$ | Spherical overdensity radius enclosing $M_{\Delta}$ | Mpc |
| $\rho_c(z)$ | Critical density of the universe at redshift $z$ | $\mathrm{g\,cm^{-3}}$ or $M_\odot\,\mathrm{Mpc^{-3}}$ |
| $Y_X$ | X-ray integrated cluster pressure proxy | $M_\odot\,\mathrm{keV}$ |
| $M_{\mathrm{gas}}$ | Cluster gas mass | $M_\odot$ |
| $f_{\mathrm{gas}}$ | Cluster gas mass fraction | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |
| $\sum m_\nu$ | Sum of neutrino species masses | $\mathrm{eV}$ |
| $N_{\mathrm{eff}}$ | Effective number of relativistic species | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary $2500~\mathrm{deg}^2$ mm-wave survey (95 and 150 GHz) providing the $\xi > 5$, $z > 0.25$ tSZ-selected cluster catalog.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Targeted X-ray follow-up observations providing $Y_X$ measurements to calibrate the SZ-mass scaling relation.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Baseline CMB temperature and polarization likelihoods (Planck+WP) combined with SPT-SZ clusters and compared in $\sigma_8$–$\Omega_m$ and $w$CDM.[^raw]
- **Weighing the Giants (WtG)** (`entities/wtg`, candidate) — Weak-lensing mass measurements used to set the $10\%$ mass-normalization prior and RASS+Chandra cluster cosmology comparison.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 CMB dataset used alongside SPT CMB for $\Lambda\mathrm{CDM}$ consistency checks.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $2500~\mathrm{deg}^2$, 10-m South Pole mm-wave survey producing the cluster sample.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up observatory for $Y_X$ mass-proxy calibration.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB and SZ cluster survey comparison dataset.[^raw]
- [SPTpol](../entities/sptpol.md) — Polarization-sensitive SPT receiver reobserving $500~\mathrm{deg}^2$ of the SPT-SZ footprint to deeper mass thresholds.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Next-generation SPT receiver with $\sim 20\times$ higher mapping speed than SPTpol, projected to detect $\sim 5000$ clusters and enable CMB-cluster lensing calibration.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — External SZ cluster survey comparison dataset (Hasselfield et al. 2013).[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — X-ray cluster selection survey underlying the WtG cosmology comparison sample.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter inference from cluster abundance as a function of mass proxy and redshift.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical prediction of cluster abundance $dn/dM$ across mass and redshift.[^raw]
- [Mass-Observable / Richness-Mass Scaling Relation](../concepts/mass-richness-relation.md) — Power-law scaling relations with correlated log-normal scatter linking $\xi$, $Y_X$, and true cluster mass.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint tSZ selection, Chandra X-ray $Y_X$ follow-up, and optical weak-lensing mass normalization.[^raw]
- [Weak Lensing Cluster Mass Calibration](../concepts/weak-lensing-deltasigma.md) — Optical weak-lensing mass estimates (H15, WtG) anchoring the absolute cluster mass scale.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Comparison of $\sigma_8$–$\Omega_m$ constraints between tSZ clusters, WtG X-ray clusters, and Planck CMB.[^raw]

## Limitations & Caveats
- **Mass calibration uncertainty:** Cosmological constraints are limited by the $10\%$ ($1\sigma$) width of the weak-lensing mass normalization prior, which is constrained by the small number of calibration clusters in the H15/WtG reanalysis of Vikhlinin et al. (2009).[^raw]
- **Mass-proxy scatter and non-thermal pressure:** Integrated pressure proxies ($Y_X$, tSZ) can be affected by non-thermal pressure support in clusters, requiring external weak-lensing calibration to avoid cosmological bias.[^raw]
- **Field-overlap approximation:** Treating the 19 slightly overlapping SPT-SZ fields ($\sim 2\%$ overlap area, 9 clusters double-counted) as independent slightly underestimates uncertainties, though the effect on final constraints is negligible.[^raw]
- **Unresolved macro values in source excerpt:** Exact numerical constraints and sample counts stored as LaTeX macros (e.g., `\nclust`, `\nclustx`, `\constrainthsptclsigmaeight`, `\mnuplanckbaoresult`, `\wresultallw`) and middle sections of the manuscript were not expanded in the provided source text.[^raw]

## Key Figures
- `2500d_cmb_comparison.pdf` — Comparison of SPT-SZ cluster cosmological constraints with CMB measurements.[^raw]
- `b13_r13_2500d_9_2500d_14.pdf` — Comparison of SPT-SZ cosmological constraints across earlier and current SPT cluster analyses.[^raw]
- `dndX_twocol.pdf` — Cluster abundance distribution as a function of observable/redshift.[^raw]
- `mass_vs_mass_h15.pdf` — Comparison of cluster mass estimates against Hoekstra et al. (2015) weak-lensing masses.[^raw]
- `mnu_nnu.pdf` — Joint posterior constraints on $\sum m_\nu$ and $N_{\mathrm{eff}}$.[^raw]
- `mnu_planck_1d.pdf` — One-dimensional marginalized posterior on $\sum m_\nu$ combining SPT-SZ clusters with Planck CMB and BAO.[^raw]
- `sr_sptcl_planck.pdf` — Constraints on SZ-mass scaling relation parameters and comparison with Planck.[^raw]
- `w_vs_sigma8.pdf` — Joint constraints in the $w$–$\sigma_8$ plane showing degeneracy breaking between SPT-SZ clusters and geometric probes.[^raw]
- `wcdm_2500d_14.pdf` — $w\mathrm{CDM}$ cosmological parameter constraints from the 2500 $\mathrm{deg}^2$ SPT-SZ cluster sample.[^raw]
- `wtg_comparison.pdf` — Comparison of $\sigma_8$ and $\Omega_m$ constraints from SPT-SZ clusters (with and without an $f_{\mathrm{gas}}$ prior), Weighing the Giants (WtG), and Planck+WP CMB.[^raw]

[^raw]: de Haan, T. (2016). "Cosmological Constraints from Galaxy Clusters in the 2500 Square-degree SPT-SZ Survey." 2016ApJ...832...95D.
