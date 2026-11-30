---
type: Source
title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
description: "Presents a suite of 18 synthetic sky catalogs (Buzzard) for DES Y1 built with ADDGALS and calclens ray-tracing, validated against weak lensing, redMaGiC, and redMaPPer observables."
tags: ["simulations", "mock-catalogs", "weak-lensing", "cluster-cosmology", "author-selection"]
author_selection: true
aliases: ["2019arXiv190102401D", "1901.02401"]
bibcode: "2019arXiv190102401D"
arxiv: "1901.02401"
doi: "10.48550/arXiv.1901.02401"
year: 2019
first_author: "DeRose, Joseph"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019arXiv190102401D"
sources:
  - id: "raw"
    resource: "../../raw/2019arXiv190102401D"
    title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
    author: "human:derose"
    last_modified: "2019-01-01T00:00:00Z"
---

# DeRose (2019): The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs

## Summary
This paper introduces the Buzzard suite of 18 synthetic sky catalogs built to support cosmological and systematic-error analyses for the Dark Energy Survey Year 1 (DES Y1) data.[^raw] Rather than running a single ultra-high-resolution $N$-body simulation, the pipeline embeds galaxies into light-cone outputs of three modest-resolution dark matter-only simulations using the empirical `ADDGALS` algorithm, resolving halos above $\sim 5 \times 10^{12}\,h^{-1}\,M_\odot$ at $z \le 0.32$ and $10^{13}\,h^{-1}\,M_\odot$ at $z \sim 2$.[^raw]

Galaxy luminosities are tuned to match observed galaxy counts and clustering, with discrepancies relative to DES-COSMOS deep counts parameterized by a redshift-dependent shift $\Delta M_*(z)$ in $griz$ magnitudes.[^raw] Spectral energy distributions (SEDs) are assigned from SDSS VAGC ($0.005 < z < 0.2$) using $r$-band absolute magnitude $M_r$ and projected 5th-nearest-neighbor density rank $\mathcal{R}_{\Sigma_5}$, reweighted for redshift evolution using PRIMUS red fractions and represented via 5-template `kcorrect` coefficients.[^raw]

Gravitational lensing—including shear, magnification, and multiple images—is computed via full ray-tracing with `calclens` at $0.42\ \mathrm{arcmin}$ resolution, while intrinsic ellipticities and angular sizes (`FLUX_RADIUS`) are drawn from a 20-component Gaussian mixture model fit to DES Y1 `metacalibration` and `SExtractor` data.[^raw] Photometric errors are applied using DES Y1 Multi-Object Fitting (MOF) $10\sigma$ limiting magnitude maps and effective exposure times, yielding catalogs that plausibly reproduce DES Y1 weak-lensing shear, `redMaGiC` galaxy, and `redMaPPer` cluster observables.[^raw]

## Key Claims & Measurements
- The Buzzard suite comprises 18 $\Lambda$CDM synthetic sky catalogs, each averaging $820$ million galaxies over $1120\ \mathrm{deg}^2$ with positions, magnitudes, shapes, photometric errors, and photometric redshift estimates.[^raw]
- Underlying dark matter simulations resolve halos with masses above $\sim 5 \times 10^{12}\,h^{-1}\,M_\odot$ at $z \le 0.32$ and $10^{13}\,h^{-1}\,M_\odot$ at $z \sim 2$, with no galaxies placed at $z > 2.3$.[^raw]
- Full ray-tracing with `calclens` computes weak-lensing shear, magnification, and multiple images at $0.42\ \mathrm{arcmin}$ resolution at galaxy positions across the full catalog.[^raw]
- Total computational cost for both the $N$-body simulations and post-processing is approximately $150\mathrm{K}$ CPU hours per $10,313\ \mathrm{deg}^2$ of unique, contiguous sky.[^raw]
- Luminosity function evolution $\Delta M_*(z)$ is fit against DES-COSMOS overlap ($\sim 1.5\ \mathrm{deg}^2$, $\sim 1\ \mathrm{mag}$ deeper than DES Y1 wide field) across magnitude ranges $\{18.6, 17.8, 17.4, 17.1\}$ to $\{24.38, 24.25, 23.71, 23.26\}$ in $g, r, i, z$ bands.[^raw]
- SED assignment uses $570{,}000$ spectroscopic galaxies from the SDSS VAGC ($0.005 < z < 0.2$), matching on $M_r$ and density rank $\mathcal{R}_{\Sigma_5}$ (computed from the 5th nearest galaxy brighter than $M_r = -19.75$ in $\Delta z = 0.02$ slices).[^raw]
- Intrinsic galaxy shapes and sizes are sampled from a 20-component Gaussian mixture model fit to the joint distribution of $|\varepsilon|$, `FLUX_RADIUS`, and $i$-band magnitude $m_i$ in the DES Y1 `metacalibration` catalog.[^raw]
- Photometric errors use DES Y1 MOF $10\sigma$ limiting magnitude maps and $t_{\mathrm{eff}}$ with zero-point $ZP = 22.5$; galaxies with negative observed fluxes are assigned a magnitude of $99$.[^raw]

## Key Equations & Formalism
- Redshift-dependent luminosity function shift fit to DES-COSMOS counts:
  $$\Delta M_*(z) = \frac{\Delta Q}{1.1}\frac{0.1 - z}{1+z}$$
  where $\Delta Q$ is a free evolution parameter maximized against cumulative galaxy counts $\vec{n}^{\mathrm{DES}}$ in $griz$.[^raw]
- Red-fraction redshift evolution weight from PRIMUS:
  $$\mathcal{W}_{\textrm{red}}(M_r,z) = \frac{P(\textrm{red} |z, M_{r}; \textrm{PRIMUS})}{P(\textrm{red} | 0.0<z<0.2, M_r; \textrm{PRIMUS})}$$
  used to scale the low-redshift SDSS red-sequence probability $P(\textrm{red}|M_r,z,\mathcal{R}_{\Sigma_5};\textrm{SDSS})$, where red-sequence galaxies satisfy $^{0.1}(g-r) > 0.15 - 0.03\,^{0.1}M_r$.[^raw]
- Joint intrinsic ellipticity, size, and $i$-band magnitude distribution modeled as a 20-component Gaussian mixture:
  $$p(|\varepsilon|, r, m_{i}) = \sum_{i=0}^{19} \alpha_{i}\mathcal{N}(\mu_{i}, \Sigma_{i})$$
  where $|\varepsilon|$ is absolute ellipticity, $r$ is `FLUX_RADIUS`, and $\alpha_i, \mu_i, \Sigma_i$ are the component weights, means, and covariances.[^raw]
- Galaxy and sky signal counts and sky noise rate from $10\sigma$ limiting magnitudes:
  $$S_{\mathrm{gal}} = 10^{-0.4(m_\mathrm{gal} - ZP)}\times t_{\mathrm{eff}}, \qquad S_{\mathrm{sky}} = f_{\mathrm{sky}} \times t_{\mathrm{eff}}, \qquad f_{\mathrm{sky}} = \frac{f_{\mathrm{lim},1}^2 \times t_{\mathrm{eff}}}{100} - f_{\mathrm{lim},1}$$
  where $ZP = 22.5$, $t_{\mathrm{eff}}$ is effective exposure time, and $f_{\mathrm{lim},1}$ is the 1-second flux at the $10\sigma$ limiting magnitude $m_{\mathrm{lim}}$.[^raw]
- Observed magnitude and magnitude error from noisy flux $f_{\mathrm{nmgy}} = S_{\mathrm{gal,obs}}/t_{\mathrm{eff}}$:
  $$m_{\mathrm{obs}} = 22.5 - 2.5\log_{10}(f_{\mathrm{nmgy}}), \qquad m_{\mathrm{err,obs}} = \frac{2.5}{\ln(10)}\frac{f_{\mathrm{err,nmgy}}}{f_{\mathrm{nmgy}}}$$
  with photometric noise drawn from width $\sigma_{\mathrm{flux}} = \sqrt{S_{\mathrm{gal}} + S_{\mathrm{sky}}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness (`redMaPPer`) | dimensionless |
| $\Delta M_*(z)$ | Redshift-dependent shift to $griz$ characteristic magnitude | mag (AB, $h = 1.0$) |
| $\Delta Q$ | Luminosity evolution shift parameter fit to DES-COSMOS | dimensionless |
| $\Sigma_5$ | Projected distance to 5th nearest galaxy brighter than $M_r = -19.75$ | projected distance ($h = 1.0$) |
| $\mathcal{R}_{\Sigma_5}$ | Galaxy density rank of $\Sigma_5$ in $M_r$ and $z$ bins | dimensionless |
| $\mathcal{W}_{\textrm{red}}(M_r,z)$ | Ratio of red galaxy fraction at $z$ to $0.0 < z < 0.2$ (PRIMUS) | dimensionless |
| $|\varepsilon|$ | Absolute value of intrinsic galaxy ellipticity | dimensionless |
| $r$ | Galaxy angular size (`SExtractor` `FLUX_RADIUS`) | angular size / pixels |
| $m_i$ | Galaxy $i$-band apparent magnitude | mag (AB) |
| $t_{\mathrm{eff}}$ | Effective exposure time in nominal observing conditions | s |
| $f_{\mathrm{sky}}$ | Sky noise flux rate per band | counts $\mathrm{s}^{-1}$ |
| $f_{\mathrm{nmgy}}$ | Galaxy flux in nanomaggies ($ZP = 22.5$) | nanomaggies |

## Data, Mocks & Tools Used
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — The 18-realization synthetic sky catalog suite presented and validated in this work.[^raw]
- [DES Year 1](../entities/des-y1.md) — Target survey footprint, MOF $10\sigma$ depth maps, `metacalibration` shape/size distributions, `redMaGiC`, and `redMaPPer` validation data.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS VAGC ($570{,}000$ galaxies at $0.005 < z < 0.2$) used as the training set for $M_r$–$\mathcal{R}_{\Sigma_5}$–SED mapping.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Photometric cluster finder run on Buzzard catalogs and compared against DES Y1 cluster abundances and mass-richness relations.[^raw]
- **ADDGALS** (`entities/addgals`, candidate) — Empirical galaxy-embedding algorithm used to populate dark matter light-cones.[^raw]
- **calclens** (`entities/calclens`, candidate) — Ray-tracing code computing shear, magnification, and multiple images at $0.42\ \mathrm{arcmin}$ resolution.[^raw]
- [kcorrect](../entities/kcorrect.md) — 5-template SED fitting representation used to generate multiband photometry from SDSS-matched SEDs.[^raw]
- [PRIMUS](../entities/primus.md) — Spectroscopic redshift survey used to calibrate red-fraction redshift evolution $\mathcal{W}_{\textrm{red}}(M_r, z)$.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent wide-field imaging survey supported by the Buzzard simulations.[^raw]
- [DES Year 1](../entities/des-y1.md) — Primary observational dataset used to calibrate shapes, sizes, depth maps, and validation comparisons.[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Synthetic sky catalog suite introduced in this paper (and earlier `Buzzard v1.6`).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of low-redshift spectroscopic SED templates and cluster comparison samples.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder evaluated on Buzzard mocks.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation imaging survey motivating synthetic catalog QA.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration pursuing quantitative QA frameworks for synthetic sky catalogs.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Cited for cosmological evidence of dark matter and dark energy.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Testing cluster abundance and lensing cosmology pipelines on synthetic skies.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ of `redMaPPer` clusters, sensitive to galaxy density profiles in halos.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mass-observable scaling relations and standard-error comparisons between Buzzard and DES Y1.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Ray-traced weak-lensing shear, tangential shear $\gamma_t$, and cluster lensing profiles.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Dark matter halo mass resolution requirements and comparisons against Aemulus and Tinker models.[^raw]

## Limitations & Caveats
- **High-redshift SED deficiency ($z > 1.5$):** Because SED templates are constrained by SDSS $griz$ photometry at $z \le 0.2$, rest-frame UV spectra are poorly constrained; above $z \sim 1.5$, galaxy colors evolve too little, causing higher-redshift galaxies to contaminate the fourth BPZ source bin ($0.9 < z_{\mathrm{BPZ}} \le 1.3$).[^raw]
- **Redshift ceiling:** Galaxies at $z > 2.3$ cannot be placed in the simulations, requiring faint-end magnitude cuts in the DES-COSMOS luminosity function fit to keep $z > 2.3$ contamination below $10\%$.[^raw]
- **Simplified photometric detection and shape models:** The photometric error model neglects the dependence of detection efficiency on galaxy size, and the intrinsic shape model is restricted to ellipticities without higher-order morphological terms.[^raw]
- **Qualitative QA only:** Comparisons with DES Y1 data are presented as plausibility checks without quantitative pass/fail verdicts, and the catalogs are intended for testing systematics rather than calibrating survey pipelines directly.[^raw]

## Key Figures
- `Buzzard_cosmos_color_comparison_highz_w_shift_sv_and_sbins.pdf` — High-redshift color comparison between Buzzard and DES-COSMOS including luminosity shifts and source bins.[^raw]
- `buzzard_1_6_gold_bpz_bias_std_vape.pdf` — BPZ photometric redshift bias and scatter in `Buzzard v1.6` Gold sample.[^raw]
- `buzzard_aemulus_mass_function_comparison_fracdiff_vape.pdf` — Fractional difference between the Buzzard halo mass function and Aemulus predictions.[^raw]
- `buzzard_b_of_m_v_tinker_fracdiff_vape.pdf` — Fractional difference in halo bias $b(M)$ relative to the Tinker relation.[^raw]
- `buzzard_cosmos_color_color_comparison.pdf` — Color-color distribution comparison between Buzzard and DES-COSMOS data.[^raw]
- `buzzard_coyote_pk_comparison_vape.pdf` — Matter power spectrum $P(k)$ comparison against Coyote emulator predictions.[^raw]
- `buzzard_desy1_nm_comparison_vape.pdf` — Galaxy number counts $N(m)$ comparison between Buzzard and DES Y1.[^raw]
- `buzzard_desy1_redsequence_mean_scatter_comparison.pdf` — Red-sequence mean color and scatter comparison between Buzzard and DES Y1.[^raw]
- `buzzard_shearshear_halofit_comparison_fracdev.pdf` — Fractional deviation of cosmic shear correlations relative to Halofit.[^raw]
- `buzzard_v192_des_redmapper_nlambda_comparison.pdf` — `redMaPPer` richness distribution $N(\lambda)$ comparison between Buzzard v1.9.2 and DES.[^raw]
- `buzzard_v192_des_redmapper_number_density_comparison.pdf` — `redMaPPer` cluster number density comparison between Buzzard v1.9.2 and DES.[^raw]
- `buzzard_v192_desy1_mass_richness_standard_error_comparison.pdf` — Mass-richness relation standard error comparison between Buzzard v1.9.2 and DES Y1.[^raw]
- `buzzard_v192_v_sdss_sigma_mass_richness_comparison_nopsub.pdf` — Mass-richness scatter comparison between Buzzard v1.9.2 and SDSS without projection subtraction.[^raw]
- `buzzard_v19_desy1_gammat_comparison_noylabels.pdf` — Tangential shear $\gamma_t$ comparison between Buzzard v1.9 and DES Y1.[^raw]
- `buzzard_v19_desy1_redmagic_wtheta_comparison.pdf` — Angular clustering $w(\theta)$ of `redMaGiC` galaxies in Buzzard v1.9 vs. DES Y1.[^raw]

[^raw]: DeRose, Joseph (2019). "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs." 2019arXiv190102401D.
