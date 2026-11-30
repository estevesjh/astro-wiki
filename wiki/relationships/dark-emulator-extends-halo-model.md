---
type: Relationship
title: "Dark Emulator Extends Halo Model Cosmological Inference"
description: "Dark Emulator extends the analytical halo model by replacing analytic halo statistics with N-body simulation-based emulators for cosmological inference down to nonlinear and quasi-nonlinear scales."
tags: ["relationship", "extends"]
relation: "extends"
between: ["entities/dark-emulator", "concepts/halo-model"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:38:02Z }
sources:
  - id: "miyatake-2022"
    resource: "../sources/miyatake-2022.md"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake-hironao"
    last_modified: 2022-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
---

# Dark Emulator Extends Halo Model Cosmological Inference

## Summary
[Dark Emulator](../entities/dark-emulator.md) extends the [Halo Model](../concepts/halo-model.md) framework by using an $N$-body simulation-based emulator to compute the core halo statistics needed to predict galaxy clustering and weak-lensing observables.[^miyatake-2022][^miyatake-2023] Specifically, [Dark Emulator](../entities/dark-emulator.md) provides fast, accurate predictions of the [Halo Mass Function](../concepts/halo-mass-function.md), halo-matter cross-correlations, and halo-halo auto-correlations for flat $w\mathrm{CDM}$ cosmologies.[^miyatake-2022][^miyatake-2023]

Combined with a [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) prescription, this emulator-based [Halo Model](../concepts/halo-model.md) enables blinded $2\times 2\mathrm{pt}$ and $3\times 2\mathrm{pt}$ cosmological parameter inference down to nonlinear and quasi-nonlinear scales in [SDSS](../entities/sdss.md) and Subaru Hyper Suprime-Cam ([HSC-Y3](../entities/hsc-y3.md) and **HSC-Y1** (`entities/hsc-y1`, candidate)) analyses.[^miyatake-2022][^miyatake-2023]

## Key Differences
Rather than acting as an analytical replacement for dark matter halo physics, [Dark Emulator](../entities/dark-emulator.md) supplies simulation-calibrated halo-level ingredients inside a [Halo Model](../concepts/halo-model.md) pipeline:

- **Emulated Halo Building Blocks:** [Dark Emulator](../entities/dark-emulator.md) predicts the [Halo Mass Function](../concepts/halo-mass-function.md), halo-matter cross-correlations, and halo-halo clustering directly from $N$-body simulations rather than relying solely on purely analytic approximations.[^miyatake-2022][^miyatake-2023]
- **Extension to Small Scales:** By grounding halo clustering and halo-matter correlations in $N$-body simulations, the emulator-based [Halo Model](../concepts/halo-model.md) extends theoretical modeling into nonlinear and quasi-nonlinear scales.[^miyatake-2022][^miyatake-2023]
- **Cosmological Parameter Space:** The emulator supports flat $w\mathrm{CDM}$ cosmologies and is applied in flat $\Lambda\mathrm{CDM}$ cosmological inference alongside [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) modeling.[^miyatake-2022][^miyatake-2023]

## Evidence
- **HSC-Y1 $\times$ SDSS $2\times 2\mathrm{pt}$ Analysis:** In a blinded joint $2\times 2\mathrm{pt}$ analysis combining galaxy-galaxy weak lensing ($\Delta\Sigma$) from **HSC-Y1** (`entities/hsc-y1`, candidate) ($136.9\,\mathrm{deg}^2$, 4 million source galaxies with $z_{\rm phot} > 0.75$ at $i < 24.5$) with projected galaxy clustering ($w_{gg}$) from luminosity-limited [SDSS](../entities/sdss.md) DR11 LOWZ and CMASS galaxies ($0.15 < z < 0.7$), [Dark Emulator](../entities/dark-emulator.md) and an HOD model enabled cosmological inference down to nonlinear scales.[^miyatake-2022]
- **HSC-Y3 $\times$ SDSS $3\times 2\mathrm{pt}$ Analysis:** Extending the framework to a blinded $3\times 2\mathrm{pt}$ flat-$\Lambda\mathrm{CDM}$ analysis combining [HSC-Y3](../entities/hsc-y3.md) [Cosmic Shear](../concepts/cosmic-shear.md) ($\xi_{\pm}(\vartheta)$) and [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) ($\Delta\Sigma(R)$) ($\sim 7$ million source galaxies with $z_{\rm ph} > 0.75$ over $416\,\mathrm{deg}^2$) with [SDSS](../entities/sdss.md) DR11 projected clustering ($w_{\rm p}(R)$ in LOWZ, CMASS1, and CMASS2 bins across $0.15 < z < 0.7$), the [Dark Emulator](../entities/dark-emulator.md)-based [Halo Model](../concepts/halo-model.md) yielded $S_8 = 0.763^{+0.040}_{-0.036}$ with an uninformative [Photometric Redshifts](../concepts/photometric-redshifts.md) bias prior.[^miyatake-2023]

## Tradeoffs / Physical Mechanism
- **Simulation Accuracy vs. Analytical Approximations:** Modeling projected galaxy clustering and [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) ($\Delta\Sigma$) into the quasi-nonlinear and nonlinear regimes requires accurate descriptions of the [Halo Mass Function](../concepts/halo-mass-function.md), halo-matter cross-correlations, and halo-halo correlations, which [Dark Emulator](../entities/dark-emulator.md) delivers rapidly from $N$-body simulations.[^miyatake-2022][^miyatake-2023]
- **Coupling to Galaxy-Halo Connection and Samplers:** Because [Dark Emulator](../entities/dark-emulator.md) outputs halo statistics rather than galaxy observables directly, it must be paired with a galaxy-halo model such as a [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) and evaluated within [Bayesian Inference](../concepts/bayesian-inference.md) pipelines such as [MultiNest](../entities/multinest.md) (validated against `nestcheck` and Metropolis MCMC).[^miyatake-2022][^miyatake-2023]
- **Luminosity-Limited Sample Construction:** Both [SDSS](../entities/sdss.md) joint analyses construct luminosity-cut, nearly volume-limited lens and clustering samples across $0.15 < z < 0.7$ rather than flux-limited samples when fitting the emulator-based [Halo Model](../concepts/halo-model.md).[^miyatake-2022][^miyatake-2023]

## Related
- [Dark Emulator](../entities/dark-emulator.md) — $N$-body simulation-based emulator for halo mass functions, halo-matter cross-correlations, and halo-halo clustering.[^miyatake-2022][^miyatake-2023]
- [Halo Model](../concepts/halo-model.md) — Underlying halo-based modeling framework extended to nonlinear and quasi-nonlinear scales.[^miyatake-2022][^miyatake-2023]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Emulated halo abundance ingredient provided by [Dark Emulator](../entities/dark-emulator.md).[^miyatake-2022][^miyatake-2023]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy-halo connection model combined with [Dark Emulator](../entities/dark-emulator.md) for $2\times 2\mathrm{pt}$ and $3\times 2\mathrm{pt}$ predictions.[^miyatake-2022][^miyatake-2023]
- [HSC-Y3](../entities/hsc-y3.md) — Stage-III weak-lensing survey used in the $3\times 2\mathrm{pt}$ emulator-based halo-model cosmology analysis.[^miyatake-2023]
- [SDSS](../entities/sdss.md) — Spectroscopic survey providing DR11 LOWZ and CMASS lens and clustering samples.[^miyatake-2022][^miyatake-2023]

## Source History
- [miyatake-2023](../sources/miyatake-2023.md) — Applied the [Dark Emulator](../entities/dark-emulator.md)-based [Halo Model](../concepts/halo-model.md) to a blinded $3\times 2\mathrm{pt}$ joint analysis of [HSC-Y3](../entities/hsc-y3.md) and [SDSS](../entities/sdss.md) DR11 down to quasi-nonlinear scales, obtaining $S_8 = 0.763^{+0.040}_{-0.036}$.[^miyatake-2023]
- [miyatake-2022](../sources/miyatake-2022.md) — Demonstrated blinded $2\times 2\mathrm{pt}$ cosmological inference combining **HSC-Y1** (`entities/hsc-y1`, candidate) $\Delta\Sigma$ and [SDSS](../entities/sdss.md) $w_{gg}$ down to nonlinear scales using [Dark Emulator](../entities/dark-emulator.md) and a [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) model.[^miyatake-2022]

[^miyatake-2022]: Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS. human:miyatake-hironao. 2022.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. human:miyatake-hironao. 2023.
