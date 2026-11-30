---
type: Source
title: "Mass variance from archival X-ray properties of Dark Energy Survey Year-1 galaxy clusters"
description: "Constraints on the intrinsic scatter in halo mass at fixed redMaPPer optical richness for DES Year-1 galaxy clusters using archival Chandra and XMM-Newton X-ray temperatures."
tags: ["cluster-cosmology", "mass-richness-relation", "x-ray-calibration"]
aliases: ["2019MNRAS.490.3341F", "1903.08042"]
bibcode: "2019MNRAS.490.3341F"
arxiv: "1903.08042"
doi: "10.1093/mnras/stz2689"
year: 2019
first_author: "Farahi, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.490.3341F"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.490.3341F"
    title: "Mass variance from archival X-ray properties of Dark Energy Survey Year-1 galaxy clusters"
    author: "human:farahi"
    last_modified: "2019-01-01T00:00:00Z"
---

# Farahi (2019): Mass variance from archival X-ray properties of Dark Energy Survey Year-1 galaxy clusters

## Summary
This paper places empirical constraints on the intrinsic scatter in halo mass at fixed optical richness, $\sigma_{\ln M|\lambda}$, for galaxy clusters identified in [DES Year 1](../entities/des-y1.md) imaging with the [redMaPPer](../entities/redmapper.md) algorithm (v6.4.17).[^raw] While stacked weak-lensing analyses measure the mean mass-richness relation, they integrate out the variance of $\Pr(M|\lambda)$, which weakens cosmological parameter constraints when marginalized over without empirical priors.[^raw] Using archival X-ray observations from the [Chandra X-ray Observatory](../entities/chandra.md) (58 clusters via MATCha) and [XMM-Newton](../entities/xmm-newton.md) (110 clusters via XAPA/XCS) over $0.2 < z < 0.7$, the authors measure the scaling of X-ray temperature $T_X$ with richness $\lambda_{\rm RM}$ re-centered at the X-ray emission peak.[^raw]

By applying Bayesian linear regression and a log-normal multi-property population model (Evrard et al. 2014), the study links the residual temperature scatter at fixed richness ($\sigma_{T_X|\lambda}$) to the underlying mass scatter ($\sigma_{\ln M|\lambda}$).[^raw] Combining the richness-conditioned temperature scatter with external $T_X$--$M_{\rm wl}$ scaling constraints from Weighing the Giants and richness--temperature covariance at fixed halo mass from the LoCuSS sample yields $\sigma_{\ln M|\lambda} = 0.30 \pm 0.04\,_{\rm (stat)} \pm 0.09\,_{\rm (sys)}$ at $\lambda_{\rm RM} \approx 70$.[^raw] Systematic uncertainties are dominated by external parameter priors—specifically the slope and variance of the $T_X$--$M$ relation and the fixed-mass correlation between $T_X$ and $\lambda_{\rm RM}$.[^raw]

## Key Claims & Measurements
- **Sample sizes and medians:** 58 [Chandra X-ray Observatory](../entities/chandra.md) clusters (median $z = 0.41$, $\lambda_{\rm med} = 76$, $kT_{X,{\rm med}} = 7.45\text{ keV}$) and 110 [XMM-Newton](../entities/xmm-newton.md) clusters (median $z = 0.41$, $\lambda_{\rm med} = 38$, $kT_{X,{\rm med}} = 4.41\text{ keV}$ in Table 1; $\lambda_{\rm med} = 47$ reported in Conclusion), drawn from the $\sim 7,000$ cluster ($\lambda \ge 20$) [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) catalog over $\sim 1,500\text{ deg}^2$ in $0.2 < z < 0.7$.[^raw]
- **X-ray completeness:** Despite non-uniform archival sky coverage, $T_X$ measurements are $>50\%$ complete for clusters with $\lambda_{\rm RM} \gtrsim 130$, and $\sim 60\%$ of the matched clusters are newly detected X-ray systems.[^raw]
- **Temperature scatter at fixed richness:** Independent regression yields $\sigma_{T_X|\lambda} = 0.26 \pm 0.03$ for [Chandra X-ray Observatory](../entities/chandra.md) and $\sigma_{T_X|\lambda} = 0.29 \pm 0.03$ for [XMM-Newton](../entities/xmm-newton.md), with a combined constraint of $\sigma_{T_X|\lambda} = 0.275 \pm 0.019$.[^raw]
- **Mass scatter at fixed richness:** Combining $\sigma_{T_X|\lambda}$ with Weighing the Giants $T_X$--$M_{\rm wl}$ priors and LoCuSS $T_X$--$\lambda_{\rm RM}$ covariance gives $\sigma_{\ln M|\lambda} = 0.30 \pm 0.04\,_{\rm (stat)} \pm 0.09\,_{\rm (sys)}$ at $\lambda_{\rm RM} \approx 70$.[^raw]
- **Broad 95% confidence interval:** The joint sample analysis yields a 95% confidence region of $\sigma_{\ln M|\lambda} \in [0.14, 0.55]$, corresponding to a factor of ten in variance.[^raw]

## Key Equations & Formalism
- **Chandra--XMM temperature cross-calibration** (from Rykoff et al. 2016, used to place XMM-Newton temperatures onto the Chandra scale before joint regression):
  $$\log_{10} ( T_X^{\rm Chandra} ) = 1.0133 \log_{10} ( T_X^{\rm XMM} ) + 0.1008$$
  where $T_X^{\rm Chandra}$ and $T_X^{\rm XMM}$ are X-ray temperatures in keV.[^raw]
- **Optical richness definition** (sum of red-sequence membership weights):
  $$\lambda_{\rm RM} = \sum p_{\rm mem}$$
  where $p_{\rm mem}$ are the matched-filter membership probabilities assigned by [redMaPPer](../entities/redmapper.md) (re-evaluated at the X-ray emission peak for matched clusters).[^raw]
- **Conditional scaling distribution** (modeled via Bayesian regression following Kelly 2007 and the log-normal population model of Evrard et al. 2014):
  $$\Pr(\ln T_X \, | \, \lambda_{\rm RM}) \quad \text{and} \quad \Pr(M \, | \, \lambda)$$
  where $T_X$ is the core-included $r_{2500}$ X-ray temperature, $\lambda_{\rm RM}$ is optical richness, and $M$ is host halo mass ($M_{200\mathrm{c}}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_X$ | X-ray gas temperature within $r_{2500}$ | $\mathrm{keV}$ (Chandra scale) |
| $\lambda_{\rm RM}$ | redMaPPer optical richness (at X-ray peak) | dimensionless |
| $L_X$ | X-ray cluster luminosity | archival X-ray band |
| $M_{200\mathrm{c}}$ | Halo mass within $200\rho_{\rm crit}(z)$ | physical mass ($H_0=70$) |
| $M_{\rm wl}$ | Weak-lensing halo mass | physical mass |
| $M_{\rm gas}$ | Intracluster gas mass | physical mass |
| $\sigma_{T_X|\lambda}$ | Residual scatter in $\ln T_X$ at fixed $\lambda_{\rm RM}$ | dimensionless |
| $\sigma_{\ln M|\lambda}$ | Intrinsic scatter in $\ln M$ at fixed $\lambda_{\rm RM}$ | dimensionless |
| $p_{\rm mem}$ | redMaPPer galaxy membership probability | dimensionless |
| $r_{2500}$ | Radius enclosing $2500\rho_{\rm crit}(z)$ | physical kpc / Mpc |
| $z$ | Cluster redshift | dimensionless |
| $\Omega_{\rm m}$ | Cosmic matter density parameter | dimensionless ($0.3$) |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($70$) |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — Y1A1 GOLD wide-area optical imaging ($g,r,i,z$) over $\sim 1,500\text{ deg}^2$ overlapping [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Stripe-82.[^raw]
- [redMaPPer](../entities/redmapper.md) — Version 6.4.17 volume-limited cluster catalog ($\lambda \ge 20$, $0.2 < z < 0.7$).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray observations of 58 clusters processed with **MATCha** (`entities/matcha`, candidate).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray observations of 110 clusters processed via [XMM Cluster Survey (XCS)](../entities/xcs.md) / **XAPA** (`entities/xapa`, candidate) and [XSPEC](../entities/xspec.md) with an absorbed MeKaL model (metallicity fixed at $0.3\,Z_\odot$).[^raw]
- **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) — External $T_X$--$M_{\rm wl}$ scaling relation priors.[^raw]
- [LoCuSS](../entities/locuss.md) — External richness--temperature covariance priors at fixed halo mass.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical imaging survey.[^raw]
- [DES Year 1](../entities/des-y1.md) — Primary optical cluster sample source.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe-82 overlap footprint and prior DR-8 redMaPPer calibration.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Footprint overlap with DES-Y1.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray follow-up (58 clusters).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray follow-up (110 clusters).[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — X-ray post-processing pipeline for XMM-Newton.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster-finding algorithm (v6.4.17).[^raw]

## Concepts Covered
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Primary focus on constraining the intrinsic scatter $\sigma_{\ln M|\lambda}$ of $\Pr(M|\lambda)$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda_{\rm RM}$ re-measured at X-ray emission peaks.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for empirical mass-variance priors to tighten cosmological likelihoods.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Local slope and curvature enter the log-normal population convolution.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Jointly combining optical richness, X-ray $T_X$, and external weak-lensing mass priors.[^raw]
- [Miscentering](../concepts/miscentering.md) — Corrected empirically by re-evaluating $\lambda_{\rm RM}$ at the X-ray emission peak.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Identified as a source of extrinsic scatter in optical richness.[^raw]

## Limitations & Caveats
- **Unmodeled archival X-ray selection:** The archival Chandra and XMM-Newton pointings have non-uniform sky coverage, variable exposure depths, and differing background noise levels; detailed synthetic X-ray selection modeling is deferred to future work.[^raw]
- **No richness or redshift evolution of scatter:** Given the modest sample size (168 clusters total) and lack of a detailed X-ray selection model, $\sigma_{\ln M|\lambda}$ is not parameterized as a function of $\lambda_{\rm RM}$ or $z$.[^raw]
- **External prior systematics:** Systematic error ($\pm 0.09$) exceeds statistical error ($\pm 0.04$) and is dominated by uncertainties in the external $T_X$--$M_{\rm wl}$ slope/scatter (WtG) and the off-diagonal $\lambda_{\rm RM}$--$T_X$ correlation at fixed mass (LoCuSS).[^raw]
- **Core-included $T_X$ and missing $M_{\rm gas}$:** The analysis uses core-included $r_{2500}$ temperatures rather than core-excised $r_{500}$ or $M_{\rm gas}$, which is deferred to future work.[^raw]

## Key Figures
- `lambda-z.pdf` — Optical richness $\lambda_{\rm RM}$ (re-measured at the X-ray peak) versus redshift $z$ for the Chandra and XMM-Newton archival samples.[^raw]
- `temp-z.pdf` — X-ray temperature $T_X$ (scaled to Chandra) versus redshift $z$ for the Chandra and XMM-Newton archival samples.[^raw]
- `Chandra-selection.pdf` — X-ray completeness fraction of DES-Y1 redMaPPer clusters with $L_X$ and $T_X$ measurements from Chandra archival data as a function of original richness and redshift.[^raw]
- `XMM-selection.pdf` — X-ray completeness fraction of DES-Y1 redMaPPer clusters with $L_X$ and $T_X$ measurements from XMM-Newton archival data as a function of original richness and redshift.[^raw]
- Additional figures present in the raw archive (not detailed in the available text excerpt): `Chandra-richness-comp.pdf`, `XMM-richness-comp.pdf`, `Selection-sig.pdf`, `RM-DESY1-all-tx-scaling.pdf`, `RM-DESY1-chandra-tx-scaling.pdf`, `RM-DESY1-xmm-tx-scaling.pdf`, `all-tx-residuals.pdf`, `chandra-tx-residuals.pdf`, `corr.pdf`, `sigma.pdf`, `sigma-talk.pdf`.[^raw]

[^raw]: Farahi, A. (2019). "Mass variance from archival X-ray properties of Dark Energy Survey Year-1 galaxy clusters." 2019MNRAS.490.3341F.
