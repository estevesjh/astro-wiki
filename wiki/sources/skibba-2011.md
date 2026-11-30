---
type: Source
title: "Are Brightest Halo Galaxies Central Galaxies?"
description: "Tests the central galaxy paradigm in SDSS DR4 galaxy groups using velocity and spatial offset statistics, finding that 25–40% of brightest halo galaxies are non-central satellites."
tags: ["galaxy-clusters", "miscentering", "central-galaxy-paradigm", "author-selection"]
author_selection: true
aliases: ["Skibba2011", "2011MNRAS.410..417S", "1001.4533"]
bibcode: "2011MNRAS.410..417S"
arxiv: "1001.4533"
doi: ""
year: 2011
first_author: "Ramin A. Skibba"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:12:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011MNRAS.410..417S"
sources:
  - id: "raw"
    resource: "../../raw/2011MNRAS.410..417S"
    title: "Are Brightest Halo Galaxies Central Galaxies?"
    author: "human:skibba"
    last_modified: "2011-01-01T00:00:00Z"
---

# Ramin A. Skibba (2011): Are Brightest Halo Galaxies Central Galaxies?

## Summary

This paper tests the Central Galaxy Paradigm (CGP)—the standard assumption that the galaxy with the lowest specific potential energy in a dark matter halo (the central galaxy) is also the brightest halo galaxy (BHG) and resides at rest at the centre of the halo potential well.[^raw] Using 7234 galaxy groups with three or more members ($50\ \mathrm{km\,s^{-1}} \leq \hat{\sigma}_{\rm sat} \leq 1000\ \mathrm{km\,s^{-1}}$ and halo mass $M > 10^{12}\,h^{-1}\,M_\odot$) from the Yang et al. (2007) [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR4 group catalogue, the authors compute two phase-space offset statistics: $\mathcal{R}$ for line-of-sight velocity offsets and $\mathcal{S}$ for projected spatial offsets between the BHG and satellite members.[^raw]

By comparing the cumulative distributions of $|\mathcal{R}|$ and $|\mathcal{S}|$ against detailed mock group catalogues that incorporate survey masks, incompleteness, and interlopers, the authors evaluate three hypotheses: $\mathcal{H}_0$ (strict CGP), $\mathcal{H}_1$ (central galaxies are always BHGs but have a non-zero velocity bias $b_{\rm vel}$ and spatial offset in Jeans equilibrium), and $\mathcal{H}_2$ (central galaxies reside at rest at the halo centre, but are not the BHG in a fraction $f_{\rm BNC}$ of haloes).[^raw] Both $\mathcal{H}_0$ and $\mathcal{H}_1$ are ruled out because $\mathcal{H}_1$ cannot simultaneously reproduce the observed $|\mathcal{R}|$ and $|\mathcal{S}|$ distributions.[^raw]

Instead, the SDSS data are consistent with $\mathcal{H}_2$, demonstrating that the BHG is a satellite galaxy rather than the true central in a substantial, mass-dependent fraction $f_{\rm BNC}(M)$ of haloes, rising from $\sim 0.25$ at $10^{12}\,h^{-1}\,M_\odot \leq M \lesssim 2 \times 10^{13}\,h^{-1}\,M_\odot$ to $\sim 0.4$ in massive haloes ($M \gtrsim 5 \times 10^{13}\,h^{-1}\,M_\odot$).[^raw] These inferred fractions are significantly higher than predictions from semi-analytical models (SAMs) and conditional luminosity function (CLF) halo occupation models, with direct implications for halo masses inferred from satellite kinematics, stacked weak lensing, and comparisons of central versus satellite galaxy properties.[^raw]

## Key Claims & Measurements

- **Null hypothesis ($\mathcal{H}_0$) and pure velocity bias ($\mathcal{H}_1$) ruled out:** The strict CGP ($\mathcal{H}_0$) is strongly falsified, and a non-zero velocity bias model ($\mathcal{H}_1$) fails to simultaneously match the cumulative distributions of $|\mathcal{R}|$ and $|\mathcal{S}|$.[^raw]
- **Non-central BHG fraction $f_{\rm BNC}(M)$:** Under $\mathcal{H}_2$, $f_{\rm BNC}$ increases from $\sim 0.25$ in low-mass haloes ($10^{12}\,h^{-1}\,M_\odot \leq M \lesssim 2 \times 10^{13}\,h^{-1}\,M_\odot$) to $\sim 0.4$ in massive haloes ($M \gtrsim 5 \times 10^{13}\,h^{-1}\,M_\odot$), reaching $43^{+2}_{-3}\%$ in the most massive clusters.[^raw]
- **Combined velocity bias constraint:** Allowing both $f_{\rm BNC} > 0$ and $b_{\rm vel} > 0$ constrains any central velocity bias to $b_{\rm vel} \lesssim 0.2$, though a non-zero $b_{\rm vel}$ is not required by the data.[^raw]
- **Discrepancy with SAMs and CLF models:** Semi-analytical models (Croton et al. 2006; Lo Faro et al. 2009) predict $0.1 \lesssim f_{\rm BNC} \lesssim 0.2$ over $10^{13}\,h^{-1}\,M_\odot \lesssim M \lesssim 10^{15}\,h^{-1}\,M_\odot$, and standard CLF halo occupation models also underpredict $f_{\rm BNC}(M)$ relative to the SDSS measurements.[^raw]
- **Sample selection and cosmology:** Analysis uses 7234 groups from Sample II of the SDSS DR4 group catalogue ($0.01 \leq z \leq 0.20$, $m_r < 17.77$, redshift completeness $\mathcal{C}_z > 0.7$, 344010 galaxies total) assuming a flat $\Lambda$CDM cosmology with $\Omega_m = 0.238$, $\Omega_\Lambda = 1 - \Omega_m$, $n = 0.951$, and $\sigma_8 = 0.744$.[^raw]
- **Impact on satellite kinematics:** A non-zero $f_{\rm BNC}(M)$ can bias halo mass estimates from satellite kinematics high at the bright end if $f_{\rm BNC}(L_{\rm BHG})$ remains large ($\sim 0.4$), whereas if non-central BHGs occur preferentially in haloes hosting the faintest centrals, $f_{\rm BNC}(L_{\rm BHG})$ drops toward zero at the bright end and the mass bias is negligible.[^raw]

## Key Equations & Formalism

- **Line-of-sight velocity offset statistic ($\mathcal{R}$):**
  $$\mathcal{R} = \frac{\sqrt{N_{\rm sat}}(\bar{v}_{\rm sat} - v_{\rm BHG})}{\hat{\sigma}_{\rm sat}}$$
  where $N_{\rm sat}$ is the number of satellite galaxies in the group, $\bar{v}_{\rm sat}$ is their mean line-of-sight velocity, $v_{\rm BHG}$ is the line-of-sight velocity of the BHG, and $\hat{\sigma}_{\rm sat}$ is the unbiased sample velocity dispersion estimator.[^raw]

- **Unbiased satellite velocity dispersion estimator ($\hat{\sigma}_{\rm sat}$):**
  $$\hat{\sigma}_{\rm sat} = \sqrt{\frac{1}{N_{\rm sat}-1} \sum_{i=1}^{N_{\rm sat}} (v_{{\rm sat},i} - \bar{v}_{\rm sat})^2}$$
  where $v_{{\rm sat},i}$ is the line-of-sight velocity of the $i$-th satellite galaxy.[^raw]

- **Projected spatial offset statistic ($\mathcal{S}$):**
  $$\mathcal{S} = \frac{\sqrt{N_{\rm sat}}(\bar{r}_{p,{\rm sat}} - r_{p,{\rm BHG}})}{\hat{\sigma}_{r_{p,{\rm sat}}}}$$
  with
  $$\hat{\sigma}_{r_{p,{\rm sat}}} = \sqrt{\frac{1}{N_{\rm sat}-1} \sum_{i=1}^{N_{\rm sat}} (r_{p,{\rm sat},i} - \bar{r}_{p,{\rm sat}})^2}$$
  where $\bar{r}_{p,{\rm sat}} - r_{p,{\rm BHG}}$ and $\hat{\sigma}_{r_{p,{\rm sat}}}$ are measured in $h^{-1}\,\mathrm{kpc}$ perpendicular to the line of sight.[^raw]

- **Conditional mock BHG-switching criterion:**
  $$\int_0^{L_{\rm cen}} \Phi_{\rm cen}(L|M) \, \mathrm{d}L < 0.4$$
  where $\Phi_{\rm cen}(L|M)$ is the conditional luminosity function of central galaxies in haloes of mass $M$, used to test luminosity-dependent satellite-central switching in mock catalogues with $f_{\rm BNC}(M) = 0.4$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_{\rm BNC}$ | Fraction of haloes where the BHG is not the central galaxy | dimensionless |
| $\mathcal{R}$ | Normalized line-of-sight velocity offset between BHG and satellites | dimensionless |
| $\mathcal{S}$ | Normalized projected spatial offset between BHG and satellites | dimensionless |
| $N_{\rm sat}$ | Number of satellite galaxies in a group | dimensionless |
| $v_{\rm BHG}$, $v_{{\rm sat},i}$ | Line-of-sight velocities of the BHG and $i$-th satellite | $\mathrm{km\,s^{-1}}$ |
| $\hat{\sigma}_{\rm sat}$ | Unbiased estimator of satellite line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $\bar{r}_{p,{\rm sat}}$, $r_{p,{\rm BHG}}$ | Mean satellite and BHG projected positions | $h^{-1}\,\mathrm{kpc}$ |
| $\hat{\sigma}_{r_{p,{\rm sat}}}$ | Unbiased estimator of satellite projected spatial dispersion | $h^{-1}\,\mathrm{kpc}$ |
| $b_{\rm vel}$ | Central galaxy velocity bias parameter under $\mathcal{H}_1$ | dimensionless |
| $M$ | Dark matter halo mass | $h^{-1}\,M_\odot$ |
| $\Phi_{\rm cen}(L\|M)$ | Conditional luminosity function of central galaxies at halo mass $M$ | $\mathrm{dex^{-1}}$ / luminosity density |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4 Main Galaxy Sample ($m_r < 17.77$, $0.01 \leq z \leq 0.20$, $\mathcal{C}_z > 0.7$) via the [New York University Value-Added Galaxy Catalog (NYU-VAGC)](../entities/nyu-vagc.md) and the **Yang et al. (2007) SDSS Group Catalog** (`entities/yang-2007-sdss-groups`, candidate).[^raw]
- **2dF Galaxy Redshift Survey (2dFGRS)** (`entities/2dfgrs`, candidate), **IRAS PSCz** (`entities/iras-pscz`, candidate), and **RC3** (`entities/rc3`, candidate) — supplementary redshifts included in Sample II for galaxies with SDSS photometry.[^raw]
- Mock galaxy group catalogues constructed to mirror SDSS DR4 survey geometry, redshift completeness, fiber collisions, and interlopers under $\mathcal{H}_0$, $\mathcal{H}_1$, and $\mathcal{H}_2$.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary spectroscopic galaxy survey (DR4).[^raw]
- [New York University Value-Added Galaxy Catalog (NYU-VAGC)](../entities/nyu-vagc.md) — value-added galaxy catalogue underlying the group sample.[^raw]
- **Yang et al. (2007) SDSS Group Catalog** (`entities/yang-2007-sdss-groups`, candidate) — halo-based galaxy group catalogue providing group membership and stellar-mass-ranked halo masses.[^raw]
- **2dF Galaxy Redshift Survey (2dFGRS)** (`entities/2dfgrs`, candidate) — external redshift source for Sample II.[^raw]

## Concepts Covered

- [Miscentering](../concepts/miscentering.md) — quantifies spatial and velocity offsets of BHGs relative to the halo potential centre via $f_{\rm BNC}(M)$, $\mathcal{R}$, and $\mathcal{S}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — compares measured $f_{\rm BNC}(M)$ against conditional luminosity function (CLF) and abundance-matching halo occupation models.[^raw]
- [Stacked Cluster Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — discusses how a non-zero $f_{\rm BNC}$ dilutes small- to intermediate-scale stacked lensing signals when BHGs are assumed to trace halo centres.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — notes that misidentifying a satellite as the central galaxy can lead to underestimates of cluster richness and lensing profiles.[^raw]

## Limitations & Caveats

- **Minimum group richness:** The $\mathcal{R}$ and $\mathcal{S}$ statistics are only defined for groups with three or more members ($N_{\rm sat} \geq 2$), excluding isolated galaxies and pairs.[^raw]
- **Fiber collision incompleteness:** In Sample II, $\sim 7\%$ of eligible galaxies lack SDSS redshifts due to the 55 arcsec fiber collision limit; missing a true BHG due to fiber collisions causes offsets to be measured relative to a satellite galaxy.[^raw]
- **Halo substructure ignored:** The mock comparison ignores phase-space correlations among satellites induced by dark matter halo substructure, though simple tests suggest substructure correlations are insufficient to alter the main conclusions.[^raw]
- **Edge-effect exclusions:** Groups missing $40\%$ or more of their members due to survey boundaries ($1.6\%$ of all groups) are excluded from the catalogue.[^raw]

## Key Figures

- `fig10.eps` — Figure from the raw LaTeX source (caption not included in the provided text excerpt).[^raw]

[^raw]: Ramin A. Skibba (2011). "Are Brightest Halo Galaxies Central Galaxies?." 2011MNRAS.410..417S.
