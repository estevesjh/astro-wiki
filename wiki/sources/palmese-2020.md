---
type: Source
title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
description: "Introduces the stellar-mass-based cluster mass proxy mu_star for DES Year 1 redMaPPer clusters and calibrates its X-ray temperature scaling relation and inferred total-mass scatter against archival Chandra and XMM-Newton observations."
tags: ["cluster-cosmology", "mass-proxy", "stellar-mass", "author-selection"]
author_selection: true
aliases: ["2020MNRAS.493.4591P", "1903.08813"]
bibcode: "2020MNRAS.493.4591P"
arxiv: "1903.08813"
doi: "10.48550/arXiv.1903.08813"
year: 2020
first_author: "Palmese, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.493.4591P"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.493.4591P"
    title: "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters"
    author: "human:palmese"
    last_modified: "2020-01-01T00:00:00Z"
---

# Palmese (2020): Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters

## Summary
This paper introduces $\mu_\star$, a physically motivated galaxy cluster mass observable built from the stellar masses of cluster member galaxies, and applies it to Dark Energy Survey (DES) Year 1 (Y1) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 5$, $87,297$ clusters) using deeper DES Year 3 (Y3) Multi-Object Fitting (MOF) photometry.[^raw] Galaxy stellar masses are computed with a Bayesian Model Averaging (BMA) SED-fitting method—validated on simulations and COSMOS data—and combined with photometric-redshift membership probabilities in a volume-limited sample ($M_r < -19.8$, complete at $\gtrsim 90\%$ above $M_\star > 10^{10}\,M_\odot$ across the redMaPPer redshift range).[^raw]

To evaluate $\mu_\star$ as a cluster mass proxy, the authors match the wide-field DES Y1 redMaPPer catalog to archival *Chandra* (`MATCha` pipeline) and *XMM-Newton* (`XCS3P` pipeline, $58$ clusters with $C_v < 0.25$) observations, yielding a joint sample of $129$ clusters over $0.1 < z < 0.7$.[^raw] Assuming a log-linear scaling relation with lognormal scatter, they measure the $T_X$–$\mu_\star$ relation and combine it with Weighing the Giants $T_X$–$M$ constraints and LoCuSS multi-wavelength correlation priors via the Evrard et al. (2014) lognormal covariance formalism to infer the $\mu_\star$-conditioned total halo mass scatter $\sigma_{\ln M|\mu_\star}$.[^raw] The resulting scatter is competitive with redMaPPer richness $\lambda$ and consistent with BAHAMAS/MACSIS simulation predictions, establishing $\mu_\star$ as a viable mass proxy for cluster cosmology and stellar-to-halo mass relation (SHMR) studies, including non-red-sequence cluster finders.[^raw]

## Key Claims & Measurements
- **Sample size and redshift range:** $129$ DES Y1 redMaPPer ($\lambda > 5$) clusters matched to archival *Chandra* and *XMM-Newton* ($58$ XCS clusters) observations over $0.1 < z < 0.7$.[^raw]
- **Galaxy sample completeness:** Volume-limited cut at rest-frame $M_r < -19.8$ achieves $\sim 90\%$ completeness relative to the DES Y1A1 gold $95\%$ limit ($i = 22.9$) and $\gtrsim 90\%$ stellar-mass completeness above $M_\star > 10^{10}\,M_\odot$.[^raw]
- **$T_X$–$\mu_\star$ scaling relation (joint *Chandra* + *XMM*):** Slope $\alpha_{T|\mu_\star} = 0.488 \pm 0.043$ and temperature scatter at fixed $\mu_\star$ of $\sigma_{\ln T_X|\mu_\star} = 0.266^{+0.019}_{-0.020}$, with no evidence for deviation from self-similar evolution.[^raw]
- **Inferred mass scatter at fixed $\mu_\star$:** Using Weighing the Giants ($\sigma_{\ln T|M} = 0.16 \pm 0.02$, $\alpha_{T|M} = 0.62 \pm 0.4$) and the LoCuSS $L_K$–$T_X$ correlation coefficient ($r_{\mu_\star T} = -0.43^{+0.49}_{-0.35}$), the inferred mass scatter is $\sigma_{\ln M|\mu_\star} = 0.19^{+0.15}_{-0.09}$ (*Chandra*), $0.28^{+0.16}_{-0.11}$ (*XMM*), and $0.26^{+0.15}_{-0.10}$ (joint *Chandra* + *XMM*).[^raw]
- **Simulation consistency:** The joint $\sigma_{\ln M|\mu_\star} = 0.26^{+0.15}_{-0.10}$ agrees with BAHAMAS and MACSIS simulation expectations ($\sigma_{\ln M|\mu_\star} \simeq 0.22$ at $M_{200c} \sim 10^{14}\,M_\odot$) and is comparable to redMaPPer richness $\lambda$ scatter.[^raw]

## Key Equations & Formalism
- **Spherical overdensity mass definition** (for $\Delta = 200$ or $2500$ relative to mean matter density $\rho_m$ or critical density $\rho_c$):
  $$M_{\Delta m} = \Delta \frac{4 \pi}{3} r_{\Delta m}^3 \rho_m$$
  where $r_{\Delta m}$ is the spherical overdensity radius at the cluster redshift.[^raw]
- **Limiting stellar mass for completeness estimation**:
  $$\mathrm{Log}(M_\star^{\rm lim}) = \mathrm{Log}(M_\star) + 0.4(M_r - M_r^{\rm lim})$$
  where $M_\star$ and $M_r$ are the BMA-estimated stellar mass and absolute $r$-band magnitude, and $M_r^{\rm lim} = -19.8$.[^raw]
- **Iterative X-ray temperature reliability metric (`XCS3P`)**:
  $$C_v = \frac{\sigma(T_X)}{\mu(T_X)}$$
  where $\sigma(T_X)$ and $\mu(T_X)$ are the standard deviation and mean of $T_X$ across `XCS3P` iterations, with $C_v < 0.25$ required for inclusion.[^raw]
- **Mass scatter at fixed X-ray temperature**:
  $$\sigma_{\ln M|T} = \frac{\sigma_{\ln T|M}}{\alpha_{T|M}}$$
  used to propagate Weighing the Giants $T_X$–$M$ constraints into $\sigma_{\ln M|\mu_\star}$.[^raw]
- **Simulation-based stellar-mass-conditioned mass scatter**:
  $$\sigma_{\ln M|\mu_\star} \simeq \frac{\sigma_{\mu_\star|\ln M}}{\alpha_{\mu_\star}}$$
  used to compare with BAHAMAS and MACSIS results at $M_{200c} \sim 10^{14}\,M_\odot$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mu_\star$ | Cluster stellar-mass-based mass proxy | dimensionless / $M_\odot$-scaled |
| $\lambda$ | redMaPPer cluster optical richness | dimensionless |
| $T_X$ | Cluster X-ray temperature (within $r_{2500c}$) | $\mathrm{keV}$ |
| $\alpha_{T|\mu_\star}$ | Logarithmic slope of $T_X$–$\mu_\star$ scaling relation | dimensionless |
| $\sigma_{\ln T_X|\mu_\star}$ | Lognormal scatter in $T_X$ at fixed $\mu_\star$ | dimensionless ($\ln$) |
| $\sigma_{\ln M|\mu_\star}$ | Inferred lognormal scatter in total mass at fixed $\mu_\star$ | dimensionless ($\ln$) |
| $M_{\Delta m}$, $M_{\Delta c}$ | Cluster mass within $r_{\Delta m}$ or $r_{\Delta c}$ | $M_\odot$ |
| $r_{\Delta m}$, $r_{\Delta c}$ | Overdensity radius ($\Delta = 200$ or $2500$) | $\mathrm{Mpc}$ / $\mathrm{kpc}$ |
| $M_\star$ | Galaxy stellar mass | $M_\odot$ (cut $> 10^{10}\,M_\odot$) |
| $M_r$ | Rest-frame $r$-band absolute magnitude | $\mathrm{mag}$ (cut $< -19.8$) |
| $r_{\mu_\star T}$ | Correlation coefficient between $\mu_\star$ and $T_X$ at fixed mass | dimensionless ($\in [-1, 1]$) |
| $C_v$ | Coefficient of variation of iterative $T_X$ measurements | dimensionless ($< 0.25$) |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — Y1A1 gold galaxy catalog (`MODEST_CLASS=1`, $1,839\,\mathrm{deg}^2$) and Y1 redMaPPer v6.4.14 cosmology catalog ($87,297$ clusters, $\lambda > 5$).[^raw]
- [DES Year 3](../entities/des-y3.md) — Deeper Y3 Multi-Object Fitting (MOF) photometry ($grizY$) via [ngmix](../entities/ngmix.md).[^raw]
- [redMaPPer](../entities/redmapper.md) — Provided cluster central galaxy positions ($p_{\rm cen}$) and cluster redshifts.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray observations processed with the `MATCha` pipeline for $T_X$ within $r_{2500c}$ and $r_{500c}$.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray observations from XCS processed with `XAPA` and `XCS3P` ($58$ clusters with $C_v < 0.25$) and [XSPEC](../entities/xspec.md).[^raw]
- [BPZ](../entities/bpz.md) — Template-based photometric redshifts calibrated with PRIMUS and COSMOS+UltraVISTA for membership probabilities.[^raw]
- [kcorrect](../entities/kcorrect.md) — v4.2 templates used to compute $K$-corrections from observed $i$-band to rest-frame $r$-band for $M_r < -19.8$.[^raw]
- [SExtractor](../entities/sextractor.md) & [TOPCAT](../entities/topcat.md) — Source detection on $riz$ coadds and catalog manipulation.[^raw]
- **Weighing the Giants** (`entities/weighing-the-giants`, candidate) & [LoCuSS](../entities/locuss.md) — External $T_X$–$M$ weak-lensing scaling relations and $L_K$–$T_X$ correlation coefficient $r_{\mu_\star T}$.[^raw]
- [BAHAMAS / MACSIS](../entities/bahamas.md) — Hydrodynamical simulations used for stellar-mass-conditioned halo mass scatter comparison.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary optical survey providing cluster and galaxy data.
- [DES Year 1](../entities/des-y1.md) — Source of the Y1A1 gold catalog and Y1 redMaPPer cluster sample.
- [DES Year 3](../entities/des-y3.md) — Source of deeper MOF photometry used for stellar mass estimation.
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder defining the cluster sample and $\lambda$.
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray temperatures via `MATCha`.
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray temperatures via `XCS3P`.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Prior optical survey context for redMaPPer $\lambda$ calibration.
- [Hubble Space Telescope (HST)](../entities/hst.md) — CLASH stellar mass validation benchmark in prior feasibility study.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future high-redshift photometric survey motivation.
- [Euclid](../entities/euclid.md) — Future high-redshift survey motivation.
- [COSMOS](../entities/cosmos.md) — Validation and photo-$z$ prior calibration dataset.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cluster abundance mass-proxy calibration for cosmological inference.
- [Cluster Richness](../concepts/cluster-richness.md) — Baseline optical richness proxy $\lambda$ compared against $\mu_\star$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Lognormal scaling relation framework extended to $\mu_\star$–$T_X$–$M$.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Optical-to-X-ray ($T_X$) calibration using Evrard et al. (2014) lognormal covariance.
- [Projection Effects](../concepts/projection-effects.md) — Foreground/background member contamination, potentially mitigated in $\mu_\star$ by massive centrals.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cosmological dependence of cluster abundance requiring low-scatter mass proxies.
- **Stellar Mass Proxy ($\mu_\star$)** (`concepts/stellar-mass-proxy`, candidate) — Core cluster mass observable introduced in this paper.
- **Stellar-to-Halo Mass Relation (SHMR)** (`concepts/stellar-to-halo-mass-relation`, candidate) — Physical motivation linking cluster stellar mass to total halo mass.
- **Bayesian Model Averaging (BMA)** (`concepts/bayesian-model-averaging`, candidate) — SED-fitting method used to compute galaxy stellar masses.

## Limitations & Caveats
- **X-ray selection and high-temperature regime:** Although optically selected, requiring an archival X-ray detection with sufficient SNR restricts both the matched sample and the Weighing the Giants calibration sample to the high-temperature end of the scaling relation, so extrapolation to low-$T_X$, low-$\mu_\star$, or low-mass clusters requires caution.[^raw]
- **Core-excised vs. non-core-excised temperatures:** Weighing the Giants $T_X$–$M$ measurements exclude cluster cores, whereas the archival `XCS3P` / `MATCha` temperatures here do not excise central point sources or cool cores, which may increase intrinsic scatter relative to Weighing the Giants.[^raw]
- **Uncertainty budget dominated by external priors:** Errors on $\sigma_{\ln M|\mu_\star}$ are dominated by marginalization over the $T_X$–$M$ scaling relation and the broad posterior on the LoCuSS $L_K$–$T_X$ correlation coefficient ($r_{\mu_\star T} = -0.43^{+0.49}_{-0.35}$), which also spans a lower redshift range ($z \lesssim 0.3$).[^raw]
- **Projection effects:** While massive central galaxies may reduce sensitivity to field galaxy contamination relative to number counts, projection effects can still bias $\mu_\star$ in photometric data similarly to $\lambda$.[^raw]

## Key Figures
- `all_lambda_z.png` — Distribution in richness $\lambda$ and redshift $z$ for DES Y1 redMaPPer clusters matched to archival *Chandra* and *XMM* (*XCS*) data.[^raw]
- `i_compl_199_Apr18.png` — Observed $i$-band magnitudes at $M_r^{\rm lim} = -19.8$ vs. redshift compared to the DES Y1 95% completeness limit ($i = 22.9$).[^raw]
- `mass_compl_23Apr18.png` — Limiting stellar mass $M_\star^{\rm lim}$ at $M_r^{\rm lim} = -19.8$ vs. redshift, demonstrating $\gtrsim 90\%$ completeness above $10^{10}\,M_\odot$.[^raw]
- `sigma-talk.pdf` — Posterior distribution of $\sigma_{\ln M|\mu_\star}$ showing the dominant uncertainty contributions from marginalizing over the $T_X$–$M$ relation and the correlation coefficient $r_{\mu_\star T}$.[^raw]
- `all_xray_scatter_log.png`, `chandra_log10.png`, `xcs_log10.png`, `delucia_delta_clustersmass.png`, `gaussian_kde_25.png`, `lam_vs_mus.pdf` — Additional figures present in the raw directory (specific captions/details omitted in truncated input sections).[^raw]

[^raw]: Palmese, A. (2020). "Stellar mass as a galaxy cluster mass proxy: application to the Dark Energy Survey redMaPPer clusters." 2020MNRAS.493.4591P.
