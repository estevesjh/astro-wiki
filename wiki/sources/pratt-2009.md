---
type: Source
title: "Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS)"
description: "Investigates bolometric X-ray luminosity scaling relations, scatter drivers, core-exclusion/central-density scatter reduction, and mass-dependent gas mass fractions in 31 representative local galaxy clusters from REXCESS."
tags: ["x-ray-clusters", "scaling-relations", "intracluster-medium"]
aliases: ["2009A&A...498..361P", "0809.3784"]
bibcode: "2009A&A...498..361P"
arxiv: "0809.3784"
doi: "10.48550/arXiv.0809.3784"
year: 2009
first_author: "Pratt, G. W."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009A&A...498..361P"
sources:
  - id: "raw"
    resource: "../../raw/2009A&A...498..361P"
    title: "Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS)"
    author: "human:pratt"
    last_modified: "2009-01-01T00:00:00Z"
---

# Pratt (2009): Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS)

## Summary

Pratt et al. (2009) investigate the bolometric ([0.01–100] keV) X-ray luminosity scaling relations of 31 nearby ($z < 0.2$) galaxy clusters from the Representative [XMM-Newton](../entities/xmm-newton.md) Cluster Structure Survey (**REXCESS**, `entities/rexcess`, candidate), excluding two complex-morphology systems (RXC J0956.4-1004 and J2157.4-0747) from the original 33-cluster sample drawn from the [REFLEX](../entities/reflex.md) catalogue.[^raw] Selected solely in X-ray luminosity to sample the cluster luminosity function without morphological bias, the clusters span temperatures from 2 to 9 keV and are analysed uniformly within scaled apertures of $R_{500}$ estimated iteratively via the $M_{500}$--$Y_X$ mass proxy.[^raw]

All observed luminosity scaling relations—$L$--$T$, $L$--$Y_X$, and $L$--$M$—exhibit power-law slopes steeper than self-similar gravitational collapse expectations at $>99\%$ confidence.[^raw] Examining the radially averaged structure factor $\hat{Q}(T)_{|\mathrm{bin}}$ shows no significant dependence on temperature and only $\sim 15\%$ scatter outside the core ($[0.15-1]\,R_{500}$), ruling out large-scale structural variations as the primary driver of the steepening; instead, the steepening is driven predominantly by a systematic increase in the gas mass fraction $f_{\rm gas,500}$ with total mass.[^raw]

Intrinsic scatter about the raw scaling relations is dominated by cool-core clusters, which occupy the high-luminosity envelope while morphologically disturbed systems lie systematically toward the low-luminosity envelope.[^raw] Excluding the central $0.15\,R_{500}$ region or incorporating the central electron gas density $n_{e,0}$ as a third parameter reduces the natural logarithmic scatter by roughly a factor of two and yields residuals consistent with a Gaussian distribution, demonstrating that X-ray luminosity can serve as a controlled-scatter mass proxy for upcoming all-sky surveys such as [Planck](../entities/planck.md) and [eROSITA](../entities/erosita.md).[^raw]

## Key Claims & Measurements

- **Sample & Cosmology:** 31 local ($z < 0.2$) clusters with temperatures $2$–$9\ \mathrm{keV}$ analysed under $\Lambda$CDM ($H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$), with uncertainties quoted at the 68% confidence level.[^raw]
- **Steeper-than-Self-Similar Slopes:** The $L$--$T$, $L$--$Y_X$, and $L$--$M$ relations are all steeper than self-similar predictions at $>99\%$ confidence, and a Malmquist-bias-corrected $L$--$M$ relation is steeper still due to under-representation of low-luminosity systems at a given mass.[^raw]
- **Raw Scatter:** Across the full $R < R_{500}$ aperture, the natural logarithmic scatter is up to $\sim 75\%$ ($\sim 70\%$ typical) for $L$--$T$ and $<40\%$ for $L$--$Y_X$, with non-Gaussian tails driven by cool-core systems.[^raw]
- **Core Exclusion & Third-Parameter Scatter Reduction:** Excluding emission within $0.15\,R_{500}$ reduces the natural logarithmic scatter in $L$--$T$ to $30\%$ (more than a factor of two reduction) and yields Gaussian residuals at $>85\%$ confidence; including central gas density $n_{e,0}$ as a third parameter reduces scatter to $47\%$ for $L$--$T$--$n_{e,0}$ and $22\%$ for $L$--$Y_X$--$n_{e,0}$.[^raw]
- **Subsample Behavior:** Cool-core clusters (the top third in central density) have $48\%$ scatter in $L$--$T$—nearly twice that of non-cool-core systems—while morphologically disturbed systems show $65\%$ scatter (statistically indistinguishable from relaxed systems within uncertainties due to cool-core prevalence among regular clusters).[^raw]
- **Structural Similarity:** The radially averaged structure factor $\hat{Q}(T)_{|\mathrm{bin}}$ shows weak correlation with temperature (Kendall's $\tau$ significance $\sim 8\%$ for $R < R_{500}$ and $\sim 15\%$ for $[0.15-1]\,R_{500}$) and a standard deviation $\sigma_{\hat{Q}(T)} = 0.14$ in $[0.15-1]\,R_{500}$.[^raw]
- **Gas Mass Fraction Scaling:** From 41 groups and clusters ($10^{13}$–$10^{15}\,M_\odot$) with hydrostatic mass estimates, an orthogonal BCES fit yields $f_{\rm gas,500} \propto M^{0.21 \pm 0.03}$ with intrinsic dispersion $\sigma_{\ln f} = 0.12 \pm 0.03$, consistent with the binned REXCESS trend and explaining the steepened luminosity scaling.[^raw]

## Key Equations & Formalism

- **Overdensity Mass and Radius Definition:**
  $$M_{500} = 500 \rho_{\rm c}(z) \frac{4\pi}{3} R_{500}^3, \quad \rho_{\rm c}(z) = \frac{3 H_0^2 h^2(z)}{8\pi G}, \quad h^2(z) = \Omega_M (1+z)^3 + \Omega_\Lambda$$
  where $\rho_{\rm c}(z)$ is the critical density at cluster redshift $z$ and $h(z)$ is the dimensionless Hubble parameter.[^raw]

- **Iterative $R_{500}$ Estimation from $Y_X$ Proxy:**
  $$h(z)^{2/5} M_{500} = 10^{14.556 \pm 0.015} \left[\frac{Y_X}{2 \times 10^{14}\, M_\odot\,\mathrm{keV}}\right]^{0.548 \pm 0.027}\, h_{70}^{-1}\, M_\odot$$
  where $Y_X = M_{\rm g,500} T_2$ is the product of gas mass within $R_{500}$ and spectroscopic temperature in $[0.15-1]\,R_{500}$.[^raw]

- **Power-Law Luminosity Scaling Form:**
  $$h(z)^n L = C \left(\frac{A}{A_0}\right)^\alpha$$
  where $A \in \{T, Y_X, M\}$, pivot values are $A_0 = 5\,\mathrm{keV}$, $2\times 10^{14}\,M_\odot\,\mathrm{keV}$, and $2\times 10^{14}\,M_\odot$, and redshift evolution exponents are $n = -1$, $-9/5$, and $-7/3$, respectively.[^raw]

- **Gas Mass Fraction–Mass Relation:**
  $$h(z)^{3/2} \ln f_{\rm gas,500} = (-2.37 \pm 0.03) + (0.21 \pm 0.03) \times \ln\left(\frac{M}{2 \times 10^{14}\, M_\odot}\right)$$
  derived from an orthogonal BCES fit to 41 hydrostatic systems with dispersion $\sigma_{\ln f} = 0.12 \pm 0.03$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Bolometric [0.01–100 keV] X-ray luminosity | $10^{44}\ \mathrm{erg\,s^{-1}}$ |
| $L_1, L_2$ | Bolometric luminosity in $R < R_{500}$ and $[0.15-1]\,R_{500}$ | $10^{44}\ \mathrm{erg\,s^{-1}}$ |
| $T_1, T_2, T_3$ | Spectroscopic ICM temperature in $<R_{500}$, $[0.15-1]\,R_{500}$, and $[0.15-0.75]\,R_{500}$ | $\mathrm{keV}$ |
| $R_{500}$ | Radius enclosing mean density $500\,\rho_{\rm c}(z)$ | $\mathrm{kpc}$ |
| $M_{500}$ | Total cluster mass within $R_{500}$ | $h_{70}^{-1}\, M_\odot$ |
| $M_{\rm g,500}$ | Gas mass within $R_{500}$ | $M_\odot$ |
| $Y_X$ | X-ray Compton-like proxy $M_{\rm g,500} T_2$ | $10^{13}\, M_\odot\,\mathrm{keV}$ |
| $f_{\rm gas,500}$ | Gas mass fraction $M_{\rm g,500}/M_{500}$ | dimensionless |
| $n_{e,0}$ | Central electron gas density | $\mathrm{cm^{-3}}$ |
| $\hat{Q}(T)_{|\mathrm{bin}}$ | Radially averaged gas structure factor estimator | dimensionless |
| $\langle w \rangle$ | X-ray surface brightness centre shift parameter | dimensionless |
| $h(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used

- [XMM-Newton](../entities/xmm-newton.md) — Single-satellite X-ray imaging and spectroscopy for all 31 REXCESS clusters, enabling uniform local background modelling out to $\sim R_{500}$.[^raw]
- [REXCESS](../entities/rexcess.md) — Representative local ($z < 0.2$) luminosity-selected cluster sample of 33 systems (31 analysed here).[^raw]
- [REFLEX](../entities/reflex.md) — Parent [ROSAT](../entities/rosat.md)-based cluster catalogue from which REXCESS was drawn.[^raw]
- [WMAP](../entities/wmap.md) — WMAP 5-Year baryon fraction constraints used as a reference band in the $f_{\rm gas,500}$--$M_{500}$ comparison.[^raw]

## Entities Mentioned

- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory for REXCESS observations and the calibrating Arnaud et al. (2007) relaxed sample.[^raw]
- [ROSAT](../entities/rosat.md) — Provided the REFLEX parent catalogue and earlier $M_{\rm gas}$--$T$ scaling studies.[^raw]
- [Planck](../entities/planck.md) — Upcoming all-sky SZ cluster survey motivating controllable-scatter luminosity mass proxies.[^raw]
- [eROSITA](../entities/erosita.md) — Upcoming all-sky X-ray cluster survey motivating controllable-scatter luminosity mass proxies.[^raw]
- [WMAP](../entities/wmap.md) — Provided 5-Year cosmic baryon fraction constraints for comparison with $f_{\rm gas,500}$.[^raw]
- [REXCESS](../entities/rexcess.md) — Primary 31-cluster representative local sample analysed in this work.[^raw]
- [REFLEX](../entities/reflex.md) — Parent X-ray luminosity-selected survey catalogue.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Use of X-ray luminosity scaling relations and Malmquist-bias-corrected $L$--$M$ calibration for cosmological constraints.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Motivation for using $Y_X$ rather than hydrostatic equilibrium masses across dynamically varied clusters, and comparison with hydrostatic $f_{\rm gas,500}$ samples.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Use of $Y_X$ (the X-ray analogue of $Y_{SZ}$) as a low-scatter mass proxy and need for joint X-ray + SZ data to constrain gas clumpiness.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — *In situ* non-gravitational heating from supernovae or AGN (and star-formation efficiency variations) invoked to explain $f_{\rm gas,500} \propto M^{0.21}$.[^raw]
- **X-ray Luminosity Scaling Relations** (`concepts/xray-scaling-relations`, candidate) — $L$--$T$, $L$--$Y_X$, and $L$--$M$ power-law relations, slopes, and intrinsic scatter.[^raw]
- **Cool Cores** (`concepts/cool-cores`, candidate) — High-central-density systems driving the high-luminosity envelope and non-Gaussian scatter.[^raw]

## Limitations & Caveats

- **Gas Clumpiness Sensitivity:** Because $\rho_{\rm gas}(r)$ is obtained via spherically symmetric deprojection of surface brightness, $\hat{Q}(T)_{|\mathrm{bin}}$ probes $\sqrt{\langle \rho_{\rm gas}^2 \rangle}$ in radial shells and cannot constrain small-scale gas clumpiness variations with mass without high-quality SZ data.[^raw]
- **Mass-Proxy Dependence:** Total masses $M_{500}$ for REXCESS are inferred from $Y_X$ rather than direct hydrostatic profiles, and the observed $M_{500}$--$Y_X$ normalisation differs by $\sim 8\%$ from numerical simulations (causing $<1.5\%$ changes in $L$ and $T$ and $\le 7\%$ change in scatter).[^raw]
- **Group Regime & Redshift Evolution:** Better constraints in the low-mass group regime ($10^{13}$–$10^{14}\,M_\odot$) and representative high-redshift samples are still required to separate star-formation efficiency from non-gravitational feedback and calibrate redshift evolution.[^raw]

## Key Figures

- `0944f8a.eps` — Gas mass fraction $f_{\rm gas,500}$ versus total mass $M_{500}$ for 41 groups and clusters with hydrostatic mass estimates, showing the orthogonal BCES fit $f_{\rm gas,500} \propto M^{0.2}$.[^raw]
- `0944f8b.eps` — Approximate $f_{\rm gas,500}$ versus mass for the REXCESS sample (masses from $M_{500}$--$T$) compared against the hydrostatic fit and WMAP 5-Year baryon fraction band.[^raw]
- `0944f1a.eps`, `0944f1b.eps`, `0944f1c.eps`, `0944f2b.eps`, `0944f3b.eps`, `0944f4b.eps`, `0944f5b.eps`, `0944f6a.eps`, `0944f6b.eps`, `0944f6c.eps`, `0944fb1a.eps`, `0944fb1b.eps`, `0944fb2a.eps` — Additional extracted figures from the raw source whose captions reside in the truncated body/appendix sections.[^raw]

[^raw]: Pratt, G. W. (2009). "Galaxy cluster X-ray luminosity scaling relations from a representative local sample (REXCESS)." 2009A&A...498..361P.
