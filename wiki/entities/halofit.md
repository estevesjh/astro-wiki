---
type: Entity
title: "Halofit"
description: "Empirical fitting formula for the non-linear cosmological matter power spectrum used as a baseline benchmark for halo-model and simulation-calibrated predictors."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:45Z }
sources:
  - id: "ebina-2026"
    resource: "../sources/ebina-2026.md"
    title: "Probing baryonic feedback using fast radio bursts and galaxy surveys"
    author: "human:ebina-haruki"
    last_modified: 2026-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "philcox-2020"
    resource: "../sources/philcox-2020.md"
    title: "Effective halo model: Creating a physical and accurate model of the matter power spectrum and cluster counts"
    author: "human:philcox-oliver-h-e"
    last_modified: 2020-01-01T00:00:00Z
---

# Halofit

## Overview

`halofit` is an empirical fitting formula for computing the non-linear cosmological matter power spectrum across $\Lambda$CDM and $w$CDM cosmologies.[^mead-2015] Within the compiled literature here, it serves as the baseline empirical prescription against which physically motivated analytical [Halo Model](../concepts/halo-model.md) extensions and simulation-calibrated predictors are benchmarked.[^mead-2015]

In particular, Mead et al. (2015) introduced empirical modifications and free parameters into the analytical [Halo Model](../concepts/halo-model.md) calibrated to $N$-body simulations from the **Coyote Universe** (`entities/coyote-universe`, candidate) cosmic emulator, achieving $\simeq 5$ per cent accuracy for $k \leq 10\,\mathrm{Mpc}^{-1}$ and $z \leq 2$ and improving upon `halofit` while extending physically beyond the emulator cube ($k > 10\,\mathrm{Mpc}^{-1}$ and $z > 4$).[^mead-2015] Unlike a purely empirical fitting formula, retaining the full halo-model apparatus enables direct modeling of [Baryonic Feedback](../concepts/baryonic-feedback.md) via modifications to halo internal structure.[^mead-2015]

## Key Facts

- **Subtype:** code[^mead-2015]
- **Domain:** cosmology[^mead-2015]
- **Key Specifications:** Empirical fitting formula for the non-linear matter power spectrum; outperformed in $\Lambda$CDM and $w$CDM accuracy by the emulator-calibrated halo model of Mead et al. (2015), which reaches $\simeq 5\%$ accuracy for $k \leq 10\,\mathrm{Mpc}^{-1}$ and $z \leq 2$ and incorporates two-parameter ($A$, $\eta_0$) [Baryonic Feedback](../concepts/baryonic-feedback.md) fits to [OWLS](../entities/owls.md) hydrodynamical simulations at the $5\%$ level for $z \leq 1$ and $k \leq 10\,\mathrm{Mpc}^{-1}$.[^mead-2015]

## Relevance

Accurate non-linear matter power spectrum predictions are essential for translating theoretical cosmological models into [Cosmic Shear](../concepts/cosmic-shear.md) observables such as convergence power spectra $C(\ell)$ and shear two-point correlation functions $\xi_\pm(\theta)$.[^mead-2015] Because empirical dark-matter-only prescriptions such as `halofit` do not natively track halo internal structure, subsequent weak-lensing and large-scale structure pipelines have increasingly turned to parameterized halo models and hybrid effective-theory approaches that jointly capture non-linear clustering and [Baryonic Feedback](../concepts/baryonic-feedback.md):[^mead-2015]

- **Halo-model descendants:** The **HMCode** (`entities/hmcode`, candidate) halo model—developed from Mead et al. (2015)—was paired with Galilean-invariant renormalised perturbation theory (gRPT, for $k \lesssim 0.25\,h\,\mathrm{Mpc}^{-1}$) in the joint [KiDS](../entities/kids.md)-1000, [BOSS](../entities/boss.md), and 2dFLenS analysis to model non-linear weak-lensing scales and AGN [Baryonic Feedback](../concepts/baryonic-feedback.md).[^mead-2015][^joachimi-2021]
- **Effective-theory alternatives:** The Effective Halo Model combines smoothed non-linear density fields from one-loop Effective Field Theory with halo exclusion to reach $1\%$ matter power spectrum accuracy over $k = 0.02\text{--}1\,h\,\mathrm{Mpc}^{-1}$ ($z \in [0, 2]$), while Hybrid Effective Field Theory (HEFT) with a Padé damping term models baryonic suppression up to $k \approx 1\,h\,\mathrm{Mpc}^{-1}$ for Stage IV [Cosmic Shear](../concepts/cosmic-shear.md) surveys ([Euclid](../entities/euclid.md), [Rubin Observatory / LSST](../entities/rubin-lsst.md), and [Roman](../entities/roman.md)) calibrated with [FLAMINGO](../entities/flamingo.md) simulations.[^philcox-2020][^ebina-2026]

## Related

- [Halo Model](../concepts/halo-model.md) — analytical alternative whose emulator-calibrated formulation improves upon `halofit` and accommodates baryonic structure parameters[^mead-2015]
- **HMCode** (`entities/hmcode`, candidate) — halo-model implementation used for non-linear weak-lensing scales and AGN feedback in [KiDS](../entities/kids.md)-1000[^joachimi-2021]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — small-scale matter power suppression modeled through halo-structure modifications rather than dark-matter-only fitting formulas[^mead-2015]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing observable sensitive to non-linear matter power spectrum predictions[^mead-2015]
- [OWLS](../entities/owls.md) — hydrodynamical simulation suite used to calibrate baryonic modifications in the halo-model alternative to `halofit`[^mead-2015]

## Source History

- [mead-2015](../sources/mead-2015.md) — benchmarks an optimized analytical [Halo Model](../concepts/halo-model.md) calibrated to the **Coyote Universe** (`entities/coyote-universe`, candidate) emulator against `halofit`, demonstrating improved accuracy across $\Lambda$CDM and $w$CDM cosmologies and extensibility to [OWLS](../entities/owls.md) [Baryonic Feedback](../concepts/baryonic-feedback.md) models.[^mead-2015]

[^ebina-2026]: Probing baryonic feedback using fast radio bursts and galaxy surveys. human:ebina-haruki. 2026.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. human:mead-a-j. 2015.
[^philcox-2020]: Effective halo model: Creating a physical and accurate model of the matter power spectrum and cluster counts. human:philcox-oliver-h-e. 2020.
