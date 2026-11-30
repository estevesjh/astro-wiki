---
type: Source
title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
description: "Measurements of X-ray ICM observables (L_X, M_ICM, T_X, Y_X) and their mass and redshift scaling relations for 59 SPT-SZ selected clusters at 0.20 < z < 1.5 observed with XMM-Newton."
tags: ["cluster-cosmology", "x-ray-scaling-relations", "sz-clusters", "author-selection"]
author_selection: true
aliases: ["2019ApJ...871...50B", "1807.02556"]
bibcode: "2019ApJ...871...50B"
arxiv: "1807.02556"
doi: ""
year: 2019
first_author: "Esra Bulbul"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...871...50B"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...871...50B"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:bulbul"
    last_modified: "2019-01-01T00:00:00Z"
---

# Esra Bulbul (2019): X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton

## Summary
This work measures the intracluster medium (ICM) X-ray observables—luminosity $L_X$ (rest-frame $0.5\text{--}2.0\text{ keV}$ and bolometric), ICM gas mass $M_{\mathrm{ICM}}$, emission-weighted mean temperature $T_X$, and integrated pressure $Y_X$—from XMM-Newton EPIC-MOS observations of 59 Sunyaev-Zel'dovich Effect (SZE) selected galaxy clusters from the $2500\text{ deg}^2$ South Pole Telescope (SPT-SZ) survey spanning $0.20 < z < 1.5$.[^raw] Using SZE-selected clusters and SZE-based halo masses $M_{500}$ ($3 \times 10^{14}\,M_\odot \le M_{500} \le 1.8 \times 10^{15}\,M_\odot$) calibrated within a self-consistent $\Lambda$CDM cosmological analysis, the study constrains power-law scaling relations with mass and redshift out to high redshift while mitigating X-ray cool-core selection biases.[^raw]

The authors extract both core-included ($<R_{500}$) and core-excised ($0.15\,R_{500}\text{--}R_{500}$) observables (except $M_{\mathrm{ICM}}$) and marginalize over $\approx 25\%$ SZE mass uncertainties, self-consistently recomputing $R_{500}$ at each step in the chain.[^raw] They fit three power-law models (Forms I, II, and III) to constrain normalization, mass slope, redshift evolution, intrinsic scatter, and potential redshift-dependent mass trends, and also report a second set of fits using SZE-based masses with external baryon acoustic oscillation (BAO) cosmological priors.[^raw]

## Key Claims & Measurements
- **Sample properties:** 59 SPT-SZ clusters at $0.20 < z < 1.5$ with $\ge 1000$ filtered EPIC-MOS source counts, median mass $M_{500} = 4.77 \times 10^{14}\,M_\odot$, median redshift $z_{\mathrm{med}} = 0.45$, and 5 clusters at $z > 1$.[^raw]
- **Steeper-than-self-similar mass trends:** Mass slopes are steeper than self-similarity in all observables at $\gtrsim 1.6\sigma$ confidence, and at $\ge 2.5\sigma$ significance for $L_X$ and $M_{\mathrm{ICM}}$:[^raw]
  - $M_{\mathrm{ICM}} \propto M_{500}^{1.26 \pm 0.10}$[^raw]
  - $L_{X,\mathrm{ce}} \propto M_{500}^{1.60 \pm 0.15}$ (soft band $0.5\text{--}2.0\text{ keV}$, core-excised)[^raw]
  - $T_{X,\mathrm{ce}} \propto M_{500}^{0.80 \pm 0.09}$ (core-excised)[^raw]
  - $Y_{X,\mathrm{ce}} \propto M_{500}^{2.0 \pm 0.16}$ (core-excised)[^raw]
- **Core-included vs. core-excised:** Core-included scaling relations tend to exhibit steeper mass trends for $L_X$.[^raw]
- **Redshift evolution:** Redshift trends (parameter $\gamma_{\mathcal{O}_X}$ in Form II) are consistent with self-similar $E(z)$ evolution across all observables, though uncertainties remain large; adopting BAO priors shifts $C_\zeta$ from $0.55 \pm 0.3$ to $0.80 \pm 0.15$ and tightens redshift trend constraints.[^raw]
- **No redshift-dependent mass trend:** Form III fits show no convincing evidence for a redshift-dependent mass slope ($\delta_{\mathcal{O}_X}$).[^raw]
- **Intrinsic scatter at fixed halo mass ($\sigma_{\ln \mathcal{O}_X}$):** $\approx 10\%$ for $M_{\mathrm{ICM}}$ and core-excised $Y_X$, $\approx 13\%$ for core-excised $T_X$, and $\approx 27\%$ for $L_X$.[^raw]
- **Literature comparison:** Results are statistically consistent within $2\sigma$ with most literature, but show significant departures from Mantz et al. (2016) soft-band core-excised luminosity ($3.4\sigma$), $M_{\mathrm{ICM}}$ ($2.9\sigma$), and $Y_X$ ($2.3\sigma$).[^raw]

## Key Equations & Formalism
- **Measured mass scaling relations (baseline fits):**
  $$M_{\mathrm{ICM}} \propto M_{500}^{1.26 \pm 0.10}, \quad L_{X,\mathrm{ce}} \propto M_{500}^{1.60 \pm 0.15}, \quad T_{X,\mathrm{ce}} \propto M_{500}^{0.80 \pm 0.09}, \quad Y_{X,\mathrm{ce}} \propto M_{500}^{2.0 \pm 0.16}$$
  where $M_{500}$ is the total halo mass within $R_{500}$ (the radius enclosing a mean density 500 times the critical density at redshift $z$), and the subscript $\mathrm{ce}$ denotes core-excised ($0.15\,R_{500}\text{--}R_{500}$) quantities.[^raw]
- **Form II redshift departure parameterization:**
  $$(1+z)^{\gamma_{\mathcal{O}_X}}$$
  used in Form II to model departures from self-similar $E(z)$ redshift evolution in a cosmologically agnostic manner.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total halo mass within $R_{500}$ | $M_\odot$ (fiducial cosmology $H_0=67.74\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_{\mathrm{M}}=0.304$, $\sigma_8=0.82$) |
| $R_{500}$ | Overdensity radius enclosing $500\,\rho_c(z)$ | Mpc |
| $L_X$ | X-ray luminosity (0.5–2.0 keV rest frame and bolometric) | $\text{erg s}^{-1}$ (core-included $<R_{500}$ and core-excised $0.15\text{--}1\,R_{500}$) |
| $M_{\mathrm{ICM}}$ | Intracluster medium gas mass within $R_{500}$ | $M_\odot$ |
| $T_X$ | Emission-weighted mean X-ray temperature | keV |
| $Y_X$ | Integrated X-ray pressure proxy ($M_{\mathrm{ICM}} T_X$) | $M_\odot\text{ keV}$ |
| $z$ | Cluster redshift | dimensionless |
| $\xi$ | Observed SZE detection signal-to-noise ratio | dimensionless |
| $A_{\mathcal{O}_X}, B_{\mathcal{O}_X}, C_{\mathcal{O}_X}$ | Scaling relation normalization, mass slope, and $E(z)$ redshift slope | dimensionless |
| $\gamma_{\mathcal{O}_X}$ | Departure from self-similar redshift evolution in $(1+z)^{\gamma}$ | dimensionless |
| $\delta_{\mathcal{O}_X}$ | Redshift dependence of the mass trend (Form III) | dimensionless |
| $\sigma_{\ln \mathcal{O}_X}$ | Log-normal intrinsic scatter in observable at fixed $M_{500}$ | dimensionless (fractional) |

## Data, Mocks & Tools Used
- [XMM-Newton](../entities/xmm-newton.md) — EPIC-MOS1 and EPIC-MOS2 X-ray imaging and spectroscopy ($0.3\text{--}10\text{ keV}$ spectral fits; $0.5\text{--}2\text{ keV}$ imaging).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $2500\text{ deg}^2$ SZE-selected cluster sample and SZE-based halo masses $M_{500}$ via the $\zeta$–$M_{500}$ relation.[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Soft X-ray background spectra extracted beyond $R_{\mathrm{vir}}$.[^raw]
- **XMM-SAS** (`entities/xmm-sas`, candidate) — SAS v16.0.0 and ESAS tools (`mos-spectra`, `rmfgen`, `arfgen`) for data reduction and QPB subtraction.[^raw]
- [XSPEC](../entities/xspec.md) — XSPEC v12.9.0 with ATOMDB v3.0.8 and `apec` thermal plasma models using *C-stat*.[^raw]
- [CIAO / wavdetect](../entities/ciao.md) — Point-source detection convolved with the XMM-Newton PSF.[^raw]
- [emcee](../entities/emcee.md), [ChainConsumer](../entities/chainconsumer.md), **Sherpa** (`entities/sherpa`, candidate), [Astropy](../entities/astropy.md), [TOPCAT](../entities/topcat.md) — MCMC sampling, posterior visualization, and analysis utilities.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory for cluster follow-up.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Source of the SZE-selected cluster catalog and $\zeta$–$M_{500}$ masses.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Referenced for XMM-PN vs. Chandra soft-band temperature calibration differences.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Mentioned as a major SZE cluster survey.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited for ongoing weak-lensing mass calibration and RASS $z \approx 1$ follow-up.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Highlighted as an upcoming X-ray survey for discovering high-redshift clusters.[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Used for soft X-ray foreground modeling and comparison to low-$z$ X-ray samples.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Mentioned among large solid-angle SZE surveys.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Referenced as a next-generation SZE experiment.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivates cluster scaling relations for constraining $\sigma_8$, $\Omega_{\mathrm{M}}$, and dark energy.[^raw]
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Power-law scaling relations between X-ray observables ($L_X$, $M_{\mathrm{ICM}}$, $T_X$, $Y_X$), $M_{500}$, and $z$.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Uses SZE-based $M_{500}$ (calibrated with weak lensing and dynamical masses) to anchor X-ray scaling relations without X-ray selection bias.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Enters the cosmological calibration of the SPT $\zeta$–$M_{500}$ relation and tests of baryonic physics.[^raw]
- [Stacked cluster weak lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing mass calibration of SPT-SZ clusters used to validate the SZE mass scale.[^raw]

## Limitations & Caveats
- The 59-cluster sample is not a complete SZE signal-to-noise selected sample; clusters at $z < 0.20$ are excluded due to CMB primary filtering impacts on $\zeta$–$M_{500}$, 4 clusters are excluded due to background flares, and 1 scattered below threshold.[^raw]
- XMM-Newton EPIC-PN data are excluded due to proton flare sensitivity and up to a $54\%$ soft-band ($0.7\text{--}2\text{ keV}$) temperature bias relative to Chandra.[^raw]
- Scaling relation amplitudes are limited by $\approx 25\%$ combined statistical and systematic uncertainties on the SZE-based halo masses, and any bias in the $\zeta$–$M_{500}$ mass or redshift slope directly propagates into the X-ray scaling relations.[^raw]
- Mass and redshift trends are limited by the X-ray sample size and measurement uncertainties; for low-count high-$z$ clusters, metallicity is fixed to $0.3\,Z_\odot$.[^raw]
- Correlated scatter between SZE and X-ray observables is not modeled, as prior SPT-SZ analyses found it to be undetected and negligible.[^raw]

## Key Figures
- `fig1.pdf` — Distribution of the 59 SPT-selected galaxy clusters observed with XMM-Newton in SZE halo mass $M_{500}$ and redshift $z$, with an inset redshift histogram.[^raw]
- `fig2.pdf`, `fig2a.pdf`, `fig2b.pdf`, `fig3.pdf`, `fig4.pdf`, `fig5.pdf`, `fig6.pdf`, `fig7a.pdf`, `fig7b.pdf`, `fig7c.pdf`, `fig10a.pdf`, `fig10b.pdf`, `fig11a.pdf`, `fig11b.pdf` — Additional figure files present in the raw directory (including mass and redshift scaling relation trend plots referenced in the text).[^raw]

[^raw]: Esra Bulbul (2019). "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton." 2019ApJ...871...50B.
