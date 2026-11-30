---
type: Source
title: "Investigating the Relation between Galaxy Properties and the Gaussianity of the Velocity Distribution of Groups and Clusters"
description: "Classifies 319 Yang SDSS-DR7 groups into Gaussian and Non-Gaussian velocity-distribution systems using Hellinger Distance and MCLUST, finding evidence for higher infall rates and pre-processing in Non-Gaussian groups."
tags: ["galaxy-clusters", "galaxy-evolution", "dynamical-state"]
aliases: ["2017AJ....154...96D", "1707.00651"]
bibcode: "2017AJ....154...96D"
arxiv: "1707.00651"
doi: "10.48550/arXiv.1707.00651"
year: 2017
first_author: "de Carvalho, R. R."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017AJ....154...96D"
sources:
  - id: "raw"
    resource: "../../raw/2017AJ....154...96D"
    title: "Investigating the Relation between Galaxy Properties and the Gaussianity of the Velocity Distribution of Groups and Clusters"
    author: "human:de-carvalho"
    last_modified: "2017-01-01T00:00:00Z"
---

# de Carvalho (2017): Investigating the Relation between Galaxy Properties and the Gaussianity of the Velocity Distribution of Groups and Clusters

## Summary
This paper investigates how the stellar population properties of galaxies (age, metallicity $[\mathrm{Z/H}]$, and stellar mass $M_*$) depend on the dynamical state of their host galaxy group or cluster, as traced by the Gaussianity of the line-of-sight velocity distribution.[^raw] Using a subsample of 319 groups from the updated [SDSS](../entities/sdss.md)-DR7 Yang et al. (2007) catalog with $0.03 \le z \le 0.1$, $M_{200} \ge 10^{14}\,M_\odot$, and richness $N_{R_{200}} > 20$, the authors measure group membership and dynamical properties via the shift-gapper technique and derive stellar population parameters for 570,685 galaxies using `STARLIGHT` with MILES single stellar population (SSP) models.[^raw]

To classify groups into Gaussian (G) and Non-Gaussian (NG) systems, the authors compare two independent methods: Gaussian mixture modeling (`MCLUST`) and the Hellinger Distance (HD) between the empirical velocity distribution and a theoretical Gaussian.[^raw] They show that HD outperforms `MCLUST` at small mode separations $\delta$, and that both methods agree at the $75\%$ level for $\delta \ge 1.7$.[^raw] Analyzing bright ($M_r \le -20.55$) and faint ($-20.55 < M_r \le -18.40$) galaxy regimes in Projected Phase Space (PPS), they find that G groups have bright and faint galaxies distributed similarly (consistent with dynamical equilibrium), whereas NG groups exhibit higher halo masses, more distorted velocity distributions, and distinct PPS distributions for faint galaxies.[^raw]

By comparing measured skewness and kurtosis against infall simulations and examining radial trends in age and metallicity, the authors conclude that faint galaxies in NG groups are predominantly infalling for the first time prior to first pericentric passage.[^raw] Furthermore, galaxies in the outskirts ($R \ge 0.75\,R_{200}$) of NG groups are older and more metal-rich than those in the outskirts of G groups, while galaxies in the inner regions ($R \le 0.75\,R_{200}$) of G groups are older and more metal-rich than those in NG cores—supporting a picture in which NG systems experience higher infall rates of galaxies that underwent pre-processing prior to group accretion.[^raw]

## Key Claims & Measurements
- **Sample selection and cosmology:** 319 groups from the Yang et al. (2007) catalog in [SDSS](../entities/sdss.md)-DR7 ($r < 17.78$) within $0.03 \le z \le 0.1$, $M_{200} \ge 10^{14}\,M_\odot$, and $N_{R_{200}} > 20$, analyzed under $\Lambda$CDM with $H_0 = 72\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_{\mathrm{M}} = 0.27$, and $\Omega_\Lambda = 0.73$.[^raw]
- **Luminosity regimes:** Bright galaxies are defined as $M_r \le -20.55$ (complete to $z = 0.1$, probing down to $M^\star + 1$); faint galaxies are defined as $-20.55 < M_r \le -18.40$ (complete in $0.03 \le z \le 0.04$, probing down to $\sim M^\star + 3$).[^raw]
- **Gaussian vs. Non-Gaussian fraction and mass offset:** $76\%$ of the 319 Yang groups have Gaussian velocity distributions; NG groups are more massive than G groups by $0.22\,\mathrm{dex}$ (with shift-gapper $M_{200}$ uncertainty $\sim 0.22\,\mathrm{dex}$).[^raw]
- **X-ray counterparts:** Inspection of the BAX database shows that $58\%$ of NG groups and $43\%$ of G groups have X-ray detections.[^raw]
- **Method agreement:** HD and `MCLUST` agree at $75\%$ when the mode separation $\delta \ge 1.7$, with reliable classification at membership probability $> 70\%$; HD outperforms `MCLUST` at smaller $\delta$.[^raw]
- **Stellar population uncertainties:** Repeated [SDSS](../entities/sdss.md)-DR7 observations (6,148 spectra of 2,543 galaxies with $\mathrm{S/N} > 20$) yield internal uncertainties of $\Delta\,\mathrm{Age} = -0.01 \pm 1.19\,\mathrm{Gyr}$, $\Delta\,[\mathrm{Z/H}] = 0.0038 \pm 0.0439$, and $\Delta\log M_* = -0.001 \pm 0.0746\,\mathrm{dex}$.[^raw] Comparison against [SDSS](../entities/sdss.md)-DR12 BC03 PCA estimates gives $\Delta\,\mathrm{Age} = 3.46 \pm 2.74\,\mathrm{Gyr}$, $\Delta\,[\mathrm{Z/H}] = -0.006 \pm 0.082$, and $\Delta\log M_* = 0.10 \pm 0.081\,\mathrm{dex}$.[^raw]
- **Skewness and kurtosis of faint galaxies in NG groups:** Faint galaxies in NG groups have a median skewness of $0.17 \pm 0.16$ and kurtosis of $-0.66 \pm 0.57$, with 6 out of 9 NG systems having kurtosis $< -0.5$, consistent with first-time infall prior to first pericentric passage.[^raw]
- **Radial and orbital stellar population trends:** In G groups, no faint galaxies in the infall (backsplash) region are older than $7\,(10)\,\mathrm{Gyr}$, whereas NG groups show statistically similar age distributions across orbit classes and an excess of metal-rich and higher-$M_*$ faint galaxies.[^raw] For $R \le 0.75\,R_{200}$, galaxies in G groups are older and more metal-rich than in NG groups, while for $R \ge 0.75\,R_{200}$ galaxies in NG groups are older and more metal-rich than in G groups (with ages $\sim 4\,\mathrm{Gyr}$ in NG systems even at $1.5\,R_{200}$).[^raw]

## Key Equations & Formalism
- **Aperture-corrected stellar mass:**
  $$\log(M_{*}) = \log(M_{*})^{\prime} + 0.4 \left(m_{\mathrm{fiber},z} - m_{\mathrm{model},z}\right)$$
  where $\log(M_{*})^{\prime}$ is the stellar mass derived from `STARLIGHT` within the $3''$ SDSS fiber aperture, and $m_{\mathrm{fiber},z}$ and $m_{\mathrm{model},z}$ are the $z$-band fiber and model magnitudes used to extrapolate to the full extent of the galaxy.[^raw]
- **Unimodality condition for equal-variance Gaussian mixtures:**
  $$|\mu_1 - \mu_2| < 2\sigma$$
  where $\mu_1$ and $\mu_2$ are the means of two normal velocity-distribution components with common variance $\sigma^2$; a two-component mixture appears unimodal if and only if this condition holds.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Galaxy or group redshift | dimensionless ($0.03 \le z \le 0.1$) |
| $M_r$ | Absolute $r$-band magnitude | mag (Bright: $\le -20.55$; Faint: $-20.55 < M_r \le -18.40$) |
| $M_{*}$ | Aperture-extrapolated galaxy stellar mass | $M_\odot$ ($\log M_*$) |
| $m_{\mathrm{fiber},z}, m_{\mathrm{model},z}$ | SDSS $z$-band fiber and model apparent magnitudes | mag |
| $R_{200}$ | Group virial radius | $\mathrm{Mpc}$ (analysis out to $2.5\,h^{-1}\,\mathrm{Mpc}$) |
| $M_{200}$ | Group dynamical virial mass within $R_{200}$ | $M_\odot$ ($M_{200} \ge 10^{14}\,M_\odot$) |
| $N_{R_{200}}$ | Number of member galaxies within $R_{200}$ | dimensionless ($N_{R_{200}} > 20$) |
| $[\mathrm{Z/H}]$ | Stellar population metallicity | dex (SSP grid: $\{-1.71, -0.71, -0.38, 0.00, +0.20\}$) |
| $\delta$ | Separation between Gaussian mixture modes | dimensionless |
| $Z_{\mathrm{Skewness}}$ | Excess skewness of the line-of-sight velocity distribution | dimensionless |
| $Z_{\mathrm{Kurtosis}}$ | Excess kurtosis of the line-of-sight velocity distribution | dimensionless |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — [SDSS](../entities/sdss.md)-DR7 spectroscopic galaxy sample ($0.03 \le z \le 0.1$, $r < 17.78$, 570,685 galaxies with `zWarning=0`) and [SDSS](../entities/sdss.md)-DR12 BC03 PCA stellar population comparison.[^raw]
- **Yang et al. (2007) Group Catalog** (`entities/yang-2007-catalog`, candidate) — Parent group catalog providing initial centers and redshifts for the 319-group sample.[^raw]
- **STARLIGHT** (`entities/starlight`, candidate) — Full-spectrum fitting code run with MILES SSP models, Kroupa (2001) IMF, Girardi et al. (2000) isochrones, and Cardelli et al. (1989) extinction ($R_V = 3.1$).[^raw]
- **MCLUST** (`entities/mclust`, candidate) — R package for Gaussian mixture modeling of group velocity distributions.[^raw]
- **BAX** (`entities/bax`, candidate), [NORAS](../entities/noras.md), and [REFLEX](../entities/reflex.md) — X-ray cluster databases/surveys used to identify X-ray counterparts for the group sample.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Primary spectroscopic dataset (SDSS-DR7) and stellar-population comparison catalog (SDSS-DR12).[^raw]
- [REFLEX](../entities/reflex.md) — ROSAT-ESO Flux-Limited X-ray cluster survey cross-matched with the group catalog.[^raw]
- [LoCuSS](../entities/locuss.md) — Local Cluster Substructure Survey cited for slow quenching timescales ($0.7\text{--}2.0\,\mathrm{Gyr}$).[^raw]
- **Yang et al. (2007) Group Catalog** (`entities/yang-2007-catalog`, candidate) — Optical group catalog from which the 319 massive groups are selected.[^raw]
- **STARLIGHT** (`entities/starlight`, candidate) — Spectral synthesis fitting code used to measure galaxy ages, metallicities, and stellar masses.[^raw]
- **MILES** (`entities/miles`, candidate) — Empirical stellar library ($\sim 2.5\,\text{\AA}$ resolution) used for SSP templates.[^raw]
- **MCLUST** (`entities/mclust`, candidate) — R Gaussian mixture modeling package benchmarked against Hellinger Distance.[^raw]
- **BAX** (`entities/bax`, candidate) — X-ray galaxy cluster database used to compute X-ray detection fractions ($58\%$ NG, $43\%$ G).[^raw]
- [NORAS](../entities/noras.md) — Northern ROSAT All-Sky X-ray cluster survey cross-matched for X-ray counterparts.[^raw]
- **CNOC2** (`entities/cnoc2`, candidate) — Group survey cited for Anderson-Darling normality testing of velocity distributions.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental vs. stellar-mass ("nature" vs. "nurture") quenching, slow quenching in infall regions, and pre-processing.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Environmental segregation of galaxy properties in Gaussian vs. Non-Gaussian groups.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Cluster environmental mechanism discussed alongside starvation and harassment.[^raw]
- **Hellinger Distance** (`concepts/hellinger-distance`, candidate) — Distance metric between empirical and theoretical Gaussian velocity distributions used to classify G vs. NG groups.[^raw]
- **Projected Phase Space** (`concepts/projected-phase-space`, candidate) — 2D $(R/R_{200}, |v|/\sigma)$ plane used to compare bright and faint galaxies, infall/backsplash orbits, and low- vs. high-velocity populations.[^raw]
- **Pre-processing** (`concepts/pre-processing`, candidate) — Environmental processing of galaxies prior to infall, inferred from older, more metal-rich galaxies in NG outskirts.[^raw]
- **Dynamical State of Galaxy Clusters** (`concepts/dynamical-state`, candidate) — Distinction between virialized (Gaussian) and dynamically young / high-infall (Non-Gaussian) systems.[^raw]

## Limitations & Caveats
- **Multiplicity limit:** Normality and multimodality tests degrade for low-multiplicity systems, restricting the sample to groups with $N_{R_{200}} > 20$ within $R_{200}$.[^raw]
- **Redshift completeness split:** Due to the [SDSS](../entities/sdss.md)-DR7 spectroscopic limit ($r < 17.78$), faint galaxies ($-20.55 < M_r \le -18.40$) can only be studied in $0.03 \le z \le 0.04$, whereas bright galaxies ($M_r \le -20.55$) span $0.03 \le z \le 0.1$.[^raw]
- **Aperture and SSP model systematics:** Fixed $3''$ fiber spectra require $z \ge 0.03$ and $z$-band extrapolation for total stellar masses, and MILES SSP ages exhibit a systematic offset of $3.46 \pm 2.74\,\mathrm{Gyr}$ relative to BC03 PCA estimates in [SDSS](../entities/sdss.md)-DR12.[^raw]
- **Dynamical mass uncertainty and bias:** Shift-gapper $M_{200}$ estimates have $\sim 0.22\,\mathrm{dex}$ uncertainty, and the $0.22\,\mathrm{dex}$ higher mass of NG groups relative to G groups can bias velocity-dispersion-based mass estimates, particularly at higher redshifts where NG systems are expected to be more prevalent.[^raw]
- **Classification regime:** HD and `MCLUST` agree at $75\%$ for $\delta \ge 1.7$, and reliable G/NG separation requires high membership probability ($> 70\%$).[^raw]

## Key Figures
- `fig1.png` — Distribution of group richness $N_{R_{200}}$ for the 319 groups studied.[^raw]
- `fig5.jpg` — Stacked/compared velocity distributions of G and NG groups, illustrating symmetric profiles for G groups and pronounced tails for NG groups.[^raw]
- `fig7.jpg` — Excess kurtosis ($Z_{\mathrm{Kurtosis}}$) vs. excess skewness ($Z_{\mathrm{Skewness}}$) for bright galaxies in G and NG groups (panel `7a` cited in text).[^raw]
- `fig2.png`, `fig3.jpg`, `fig4.png`, `fig6.jpg`, `fig8.jpg`, `fig9.jpg`, `fig10.jpg`, `fig11.jpg`, `fig12.jpg` — Additional figures present in the raw directory (captions not included in the provided excerpt).[^raw]

[^raw]: de Carvalho, R. R. (2017). "Investigating the Relation between Galaxy Properties and the Gaussianity of the Velocity Distribution of Groups and Clusters." 2017AJ....154...96D.
