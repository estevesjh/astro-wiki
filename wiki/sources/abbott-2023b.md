---
type: Source
title: "Dark Energy Survey Year 3 results: Constraints on extensions to Λ CDM with weak lensing and galaxy clustering"
description: "Constrains five extensions to ΛCDM—w0wa, spatial curvature, sterile neutrinos/Neff, modified gravity, and redshift-binned growth—using DES Y3 3×2pt measurements and external cosmological probes, finding no significant deviation from ΛCDM."
tags: ["cosmology", "weak-lensing", "beyond-lcdm"]
aliases: ["2023PhRvD.107h3504A", "2207.05766"]
bibcode: "2023PhRvD.107h3504A"
arxiv: "2207.05766"
doi: "10.48550/arXiv.2207.05766"
year: 2023
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:02Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.107h3504A"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.107h3504A"
    title: "Dark Energy Survey Year 3 results: Constraints on extensions to Λ CDM with weak lensing and galaxy clustering"
    author: "human:abbott"
    last_modified: "2023-01-01T00:00:00Z"
---

# Abbott (2023): Dark Energy Survey Year 3 results: Constraints on extensions to Λ CDM with weak lensing and galaxy clustering

## Summary
This paper presents constraints on extensions to the standard $\Lambda$CDM cosmological model using [DES Year 3](../entities/des-y3.md) $3\times 2$pt summary statistics—combining [Cosmic Shear](../concepts/cosmic-shear.md), galaxy–galaxy lensing, and galaxy clustering—alongside external cosmological datasets including BAO, RSD, Type Ia supernovae (SN), and [Planck](../entities/planck.md) CMB observations.[^raw] Built on the DES Y3 [Metacalibration](../entities/metacalibration.md) galaxy shape catalog and **MagLim** (`entities/maglim`, candidate) lens sample, the analysis validates how beyond-$\Lambda$CDM physics alters $3\times 2$pt observables using simulated and blinded data so that known systematics do not produce false detections.[^raw]

Five categories of $\Lambda$CDM extensions are tested: time-varying dark energy ($w_0$–$w_a$), spatial curvature ($\Omega_k$), additional relativistic species ($N_{\rm eff}$) and massive sterile neutrinos ($m_{\rm eff}$), modified gravity ($\Sigma_0, \mu_0$), and a binned growth-of-structure parameterization across four lens redshift bins.[^raw] Across Bayesian evidence ratios ($R$), Suspiciousness ($S$), $\Delta\mathrm{AIC}$, $\Delta\chi^2$, and $\Delta\mathrm{DIC}$, none of the extended models provides a compelling alternative to $\Lambda$CDM, which remains the favored model for the combined data.[^raw]

## Key Claims & Measurements
- **Time-varying dark energy ($w_0$–$w_a$):** DES Y3 $3\times 2$pt alone achieves precision comparable to *Planck* alone and yields $w_a$ constraints slightly tighter than Pantheon+ alone; combining all datasets gives constraints consistent with a cosmological constant, with low-redshift $3\times 2$pt+BAO+RSD+SN matching the constraining power of combinations including CMB observables.[^raw]
- **Spatial curvature ($\Omega_k$):** DES Y3 $3\times 2$pt constrains $\Omega_m$ and helps break the $\Omega_m$–$\Omega_k$ degeneracy when combined with BAO+RSD+SN, improving low-redshift curvature constraints by $20\%$.[^raw] The low-redshift $\Omega_k$ measurement is an order of magnitude weaker than CMB-included combinations, provides an independent check on the $\sim 3\sigma$ tension between *Planck* and BAO curvature constraints, and yields combined constraints compatible with flatness whether or not *Planck* likelihoods are included.[^raw]
- **Relativistic species and sterile neutrinos ($N_{\rm eff}, m_{\rm eff}$):** While $N_{\rm eff}$ is primarily constrained by CMB data, combining growth information from DES Y3 $3\times 2$pt and external RSD data with all external probes tightens the upper limit on sterile neutrino effective mass by a factor of three to $m_{\rm eff} < 0.20\text{ eV}$.[^raw] With a thermal mass prior $m_{\rm th} < 10\text{ eV}$, the model-comparison $p(S, \Delta k)$ preference remains slightly above $1\sigma$.[^raw]
- **Modified gravity ($\Sigma_0, \mu_0$):** Combining DES Y3 $3\times 2$pt with external RSD breaks degeneracies between modified gravity parameters and $S_8$, yielding tight constraints on $\Sigma_0$ consistent with General Relativity (GR).[^raw] *Planck* temperature and polarization data prefer slightly higher $\Sigma_0$ than $3\times 2$pt alone or all low-redshift probes (likely driven by high-$\ell$ CMB power spectrum features), while the joint dataset remains consistent with GR.[^raw] Because linear scale cuts remove a larger fraction of data points in Y3 than in Y1 due to higher statistical precision, $\Sigma_0$ constraints from $3\times 2$pt alone weaken relative to [DES Year 1](../entities/des-y1.md) (`DES-Y1Ext`).[^raw]
- **Binned structure growth:** Allowing the matter power spectrum normalization to vary independently in four lens redshift bins reveals no significant deviation from $\Lambda$CDM; the largest shift between $R$ and $S$ occurs for this model in the all-data baseline, but $p$-values indicate a preference below $2\sigma$ given the large number of added parameters.[^raw]
- **Model comparison:** $\Delta\mathrm{AIC}$ roughly tracks the Bayesian evidence ratio $R$, while $\Delta\chi^2$ and $\Delta\mathrm{DIC}$ track the Suspiciousness $S$, with no extended model favored over $\Lambda$CDM.[^raw]

## Key Equations & Formalism
- The provided excerpt omits the main body sections containing displayed equations; only symbolic parameter bounds and model-comparison correspondences are present in the available text:
  - Upper bound on sterile neutrino effective mass from the combined all-data analysis: $m_{\rm eff} < 0.20\text{ eV}$ (with thermal mass prior $m_{\rm th} < 10\text{ eV}$ noted in model comparison).[^raw]
  - Model-comparison statistic correspondences reported in the conclusion of the model comparison section: $\Delta\mathrm{AIC}$ tracks the evidence ratio $R$, and $\Delta\chi^2$ and $\Delta\mathrm{DIC}$ track the Suspiciousness $S$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Lambda$ | Cosmological constant in $\Lambda$CDM | — |
| $w_0, w_a$ | Time-varying dark energy equation-of-state parameters | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\Omega_k$ | Spatial curvature density parameter | dimensionless |
| $N_{\rm eff}$ | Effective number of relativistic particle species | dimensionless |
| $m_{\rm eff}$ | Effective sterile neutrino mass | $\mathrm{eV}$ |
| $m_{\rm th}$ | Thermal mass parameter in sterile neutrino prior | $\mathrm{eV}$ |
| $\Sigma_0, \mu_0$ | Modified gravity lensing and growth parameters | dimensionless |
| $S_8$ | Structure growth amplitude combination ($\sigma_8 (\Omega_m / 0.3)^{0.5}$) | dimensionless |
| $\sigma_8$ | Matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $R$ | Bayesian evidence ratio | dimensionless |
| $S$ | Bayesian Suspiciousness statistic | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — source of the $3\times 2$pt summary statistics, [Metacalibration](../entities/metacalibration.md) galaxy shape catalog, and **MagLim** (`entities/maglim`, candidate) lens galaxy catalog.[^raw]
- [Planck](../entities/planck.md) — external CMB temperature and polarization likelihoods.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — cosmological parameter inference framework.[^raw]
- [CAMB](../entities/camb.md) and **MGCAMB** (`entities/mgcamb`, candidate) — Boltzmann solvers for $\Lambda$CDM extensions and modified gravity.[^raw]
- [MultiNest](../entities/multinest.md), [PolyChord](../entities/polychord.md), **Anesthetic** (`entities/anesthetic`, candidate), and [GetDist](../entities/getdist.md) — nested sampling and posterior analysis tools.[^raw]
- [CosmoLike](../entities/cosmolike.md), **CosmoCov** (`entities/cosmocov`, candidate), [Halofit](../entities/halofit.md), **Fast-PT** (`entities/fast-pt`, candidate), and **Nicaea** (`entities/nicaea`, candidate) — DES modeling and covariance pipeline components.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — overarching survey and collaboration.[^raw]
- [DES Year 3](../entities/des-y3.md) — primary $3\times 2$pt dataset analyzed.[^raw]
- [DES Year 1](../entities/des-y1.md) — earlier release (`DES-Y1Ext`) used as a comparison benchmark for $\Sigma_0$ constraints.[^raw]
- [DES Year 6](../entities/des-y6.md) — upcoming survey phase motivating improved non-linear modeling.[^raw]
- [Metacalibration](../entities/metacalibration.md) — weak-lensing galaxy shape catalog.[^raw]
- [Planck](../entities/planck.md) — external CMB dataset.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used in the modeling pipeline.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — inference pipeline.[^raw]
- [MultiNest](../entities/multinest.md) — nested sampler used for parameter estimation and evidence calculation.[^raw]

## Concepts Covered
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — constraints on $w_0$ and $w_a$.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — one of the three probes in the DES Y3 $3\times 2$pt data vector.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — external low-redshift geometric probe combined with DES Y3.[^raw]
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — external growth probe breaking degeneracies with $m_{\rm eff}$ and modified gravity parameters.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — source photo-$z$ uncertainties affecting sampled binned-growth amplitude parameters.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — $S_8$ degeneracies with modified gravity parameters and bin-wise $\sigma_8$ inference.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — nested sampling, evidence ratio $R$, Suspiciousness $S$, $\Delta\mathrm{DIC}$, and model dimensionality $d_{\rm BMD}$.[^raw]

## Limitations & Caveats
- **Theoretical modeling limits on small scales:** Lack of validated non-linear large-scale-structure modeling and non-Limber projection calculations for non-flat geometry limits the $\Omega_k$ constraining power contributed by DES $3\times 2$pt.[^raw]
- **Conservative linear scale cuts:** Absence of validated small-scale modeling for massive sterile neutrinos and modified gravity forces conservative linear scale cuts, which remove a larger fraction of data points in DES Y3 than in DES Y1 and weaken $3\times 2$pt-only constraints on $\Sigma_0$.[^raw]
- **Photometric redshift sensitivity:** In the binned growth model, sampled matter-power-spectrum amplitude parameters are not robust to changes in how source galaxy [Photometric Redshifts](../concepts/photometric-redshifts.md) uncertainties are treated, though inferred per-bin $\sigma_8$ values are more robust (especially at higher redshift with external data).[^raw]
- **Undefined $p(S, d_{\rm BMD})$:** For the sterile neutrino model with $m_{\rm th} < 10\text{ eV}$, the prior restricts parameter space such that the Bayesian model dimensionality becomes smaller than in $\Lambda$CDM, leaving $p(S, d_{\rm BMD})$ undefined.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Abbott, T. M. C. (2023). "Dark Energy Survey Year 3 results: Constraints on extensions to Λ CDM with weak lensing and galaxy clustering." 2023PhRvD.107h3504A.
