---
type: Entity
title: "SIMBA"
description: "Cosmological galaxy formation hydrodynamical simulation suite built on GIZMO with torque-limited black hole accretion and multi-mode bipolar AGN feedback."
tags: ["simulation", "galaxy-formation"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:03Z }
sources:
  - id: "bigwood-2026"
    resource: "../sources/bigwood-2026.md"
    title: "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT"
    author: "human:bigwood-leah"
    last_modified: 2026-01-01T00:00:00Z
  - id: "dave-2019"
    resource: "../sources/dave-2019.md"
    title: "SIMBA: Cosmological simulations with black hole growth and feedback"
    author: "human:dave-romeel"
    last_modified: 2019-01-01T00:00:00Z
  - id: "de-santi-2023"
    resource: "../sources/de-santi-2023.md"
    title: "Robust Field-level Likelihood-free Inference with Galaxies"
    author: "human:de-santi-natali-s-m"
    last_modified: 2023-01-01T00:00:00Z
  - id: "liu-2026b"
    resource: "../sources/liu-2026b.md"
    title: "Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect"
    author: "human:liu-r-henry"
    last_modified: 2026-01-01T00:00:00Z
  - id: "mazengo-2026"
    resource: "../sources/mazengo-2026.md"
    title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
    author: "human:mazengo-d-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "popesso-2025b"
    resource: "../sources/popesso-2025b.md"
    title: "Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters"
    author: "human:popesso-p"
    last_modified: 2025-01-01T00:00:00Z
  - id: "popesso-2026"
    resource: "../sources/popesso-2026.md"
    title: "The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters"
    author: "human:popesso-p"
    last_modified: 2026-01-01T00:00:00Z
  - id: "siegel-2026b"
    resource: "../sources/siegel-2026b.md"
    title: "The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing"
    author: "human:siegel-jared"
    last_modified: 2026-01-01T00:00:00Z
  - id: "villaescusa-navarro-2021"
    resource: "../sources/villaescusa-navarro-2021.md"
    title: "The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations"
    author: "human:villaescusa-navarro-francisco"
    last_modified: 2021-01-01T00:00:00Z
---

# SIMBA

## Overview

**SIMBA** is a cosmological galaxy formation hydrodynamical simulation suite that succeeds **MUFASA** (`entities/mufasa`, candidate) using a forked version of the **GIZMO** (`entities/gizmo`, candidate) code with Meshless Finite Mass (MFM) hydrodynamics.[^dave-2019] Building on **MUFASA** (`entities/mufasa`, candidate)'s $\mathrm{H}_2$-based star formation and decoupled two-phase galactic winds calibrated to **FIRE** (`entities/fire`, candidate) particle-tracking outflow scalings, SIMBA replaces heuristic halo quenching with explicit supermassive black hole growth and multi-mode active galactic nucleus (AGN) feedback.[^dave-2019]

Across recent observational and theoretical studies, SIMBA serves as a primary benchmark for [Baryonic Feedback](../concepts/baryonic-feedback.md), kinetic Sunyaev-Zel'dovich (kSZ) and X-ray halo gas depletion, and field-level cosmological inference.[^bigwood-2026][^popesso-2026][^de-santi-2023] Its subgrid physics prescription is also one of the two foundational hydrodynamic implementations in the **CAMELS** (`entities/camels`, candidate) simulation suite alongside [IllustrisTNG](../entities/illustristng.md).[^villaescusa-navarro-2021]

## Key Facts

- **Subtype:** simulation
- **Domain:** Cosmological galaxy formation and [Baryonic Feedback](../concepts/baryonic-feedback.md)[^dave-2019][^bigwood-2026]
- **Code & Cooling Physics:** Runs on a forked version of **GIZMO** (`entities/gizmo`, candidate) with MFM hydrodynamics, radiative cooling and self-shielding via **Grackle-3.1** (`entities/grackle`, candidate), and an on-the-fly dust production, growth, and destruction model tracking metals locked into dust without **MUFASA** (`entities/mufasa`, candidate)'s arbitrary factor-of-two supernova yield reduction.[^dave-2019]
- **Volumes & Resolution:** The flagship simulation models a $(100\,h^{-1}\mathrm{Mpc})^3$ comoving volume with $1024^3$ dark matter particles and $1024^3$ gas elements, supplemented by $(50\,h^{-1}\mathrm{Mpc})^3$ AGN feedback variant runs (`full SIMBA`, `No-Xray`, and `No-jet`) with $2 \times 512^3$ elements.[^dave-2019]
- **Black Hole Accretion & Feedback:** Cold and star-forming gas accretes onto black holes via gravitational torque-limited accretion ($\sim 10\%$ accretion disk-to-black hole transfer efficiency), while hot gas accretes via Bondi accretion.[^dave-2019] Bipolar kinetic AGN outflows (zero opening angle along the inner disk angular momentum vector) inject constant momentum $20L/c$, transitioning from $\sim 10^3\,\mathrm{km\,s^{-1}}$ radiative winds at high Eddington ratios ($f_{\mathrm{Edd}}$) to $\sim 8000\,\mathrm{km\,s^{-1}}$ jets at $f_{\mathrm{Edd}} < 0.02$, supplemented by X-ray energy injection.[^dave-2019]
- **CAMELS Parameter Variations:** Within **CAMELS** (`entities/camels`, candidate), SIMBA subgrid physics is evolved with **GIZMO** (`entities/gizmo`, candidate) in $(25~h^{-1}{\rm Mpc})^3$ boxes ($256^3$ dark matter particles and $256^3$ gas elements) across a grid varying $\Omega_{\rm m} \in [0.1, 0.5]$, $\sigma_8 \in [0.6, 1.0]$, and four supernova and AGN feedback parameters ($A_{\rm SN1}$, $A_{\rm SN2}$, $A_{\rm AGN1}$, $A_{\rm AGN2}$).[^villaescusa-navarro-2021]

## Relevance

- **Galaxy demographics and quenching:** The flagship SIMBA run reproduces the **Galaxy Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) across $z = 0\text{--}6$, the star-forming main sequence, $\mathrm{HI}$ and $\mathrm{H}_2$ gas fractions, mass–metallicity relations at $z \approx 0$ and $z \approx 2$, star-forming galaxy sizes, hot halo gas fractions, the $M_{\mathrm{BH}}\text{--}M_*$ relation, and $z=0$ dust properties.[^dave-2019] Controlled variants show that high-velocity AGN jets drive the massive-end truncation—omitting jets (`No-jet`) overpredicts the $z=0$ number density of $M_* = 10^{12}\,M_\odot$ galaxies by an order of magnitude—and cause quenched galaxies to dominate at $M_* > 2 \times 10^{10}\,M_\odot$ by $z=0$, while X-ray feedback is required to fully quench the most massive galaxies.[^dave-2019] When confronted with **MaNGA** (`entities/manga`, candidate) DR17 integral-field spectroscopy, however, SIMBA severely over-quenches central and satellite galaxies onto the red sequence, depletes the green valley, and produces a horizontal AGN accretion-rate gradient driven by host stellar mass rather than the observed vertical gradient along star formation rate.[^mazengo-2026]
- **kSZ gas profiles and matter power suppression:** In a systematic comparison against [DESI](../entities/desi.md) Y1 + [ACT](../entities/act.md) stacked kSZ measurements, SIMBA is the only fiducial hydrodynamical simulation to reproduce the BGS and stellar-mass-binned LRG observations within $<2\sigma$, whereas other fiducial models are disfavoured at $>3\sigma$.[^bigwood-2026] At $z = 0$ and $M_{500} = 10^{13.25}\,\mathrm{M}_\odot$, SIMBA predicts a normalized baryon fraction $f_{\rm b}/(\Omega_{\rm b}/\Omega_{\rm m}) = 0.316$ and a matter power spectrum suppression factor $SP(1\,h/\mathrm{Mpc}) = 0.935$.[^bigwood-2026] Across wider simulation comparisons, SIMBA belongs to the set of suites whose $k = 1~h~\mathrm{Mpc}^{-1}$ matter power spectrum suppression predictions differ by $>10\%$[^siegel-2026b], and is benchmarked alongside [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), and [FLAMINGO](../entities/flamingo.md) against model-independent [DESI](../entities/desi.md) DR2 + [ACT](../entities/act.md) DR6 kSZ and [HSC Y3](../entities/hsc-y3.md) galaxy–galaxy lensing radial gas fraction profiles.[^liu-2026b]
- **X-ray hot gas fractions in groups and clusters:** Compared against [eROSITA](../entities/erosita.md) group gas fraction constraints, SIMBA provides an intermediate match to $f_{\mathrm{gas}}$–$M_{\mathrm{h}}$ between [Magneticum](../entities/magneticum.md) and [IllustrisTNG](../entities/illustristng.md).[^mazengo-2026] In [eROSITA](../entities/erosita.md) EDR stacking of [GAMA](../entities/gama.md) groups supplemented by eFEDS and CHEX-MATE clusters, SIMBA over-predicts $f_{\mathrm{gas}}$ less severely than most tested simulations (which diverge by up to a factor of 3 in the $10^{13.5}$–$10^{14.5}\,M_\odot$ mass range), though only [Magneticum](../entities/magneticum.md) matches the full observed relation.[^popesso-2026] Similarly, eFEDS [GAMA](../entities/gama.md) X-ray stacking indicates that simulations calibrated on $z=0$ galaxy properties—including SIMBA, **EAGLE** (`entities/eagle`, candidate), [IllustrisTNG](../entities/illustristng.md), and [FLAMINGO](../entities/flamingo.md)—do not reproduce the observed X-ray gas distribution across the full mass range.[^popesso-2025b]
- **Machine-learning marginalization over baryonic physics:** Within **CAMELS** (`entities/camels`, candidate), SIMBA and [IllustrisTNG](../entities/illustristng.md) yield broadly similar galaxy property distributions but substantially different halo baryon fractions and matter power spectrum suppression, highlighting the need to marginalize over subgrid physics in cosmological analyses.[^villaescusa-navarro-2021] In field-level graph neural network inference of $\Omega_{\rm m}$ from $z=0$ galaxy phase-space catalogs, SIMBA-trained models perform accurately on SIMBA test sets but fail to generalize to [Magneticum](../entities/magneticum.md) due to its much higher galaxy number density.[^de-santi-2023]

## Related

- **GIZMO** (`entities/gizmo`, candidate) — Meshless Finite Mass hydrodynamics code forked to run SIMBA.[^dave-2019]
- **MUFASA** (`entities/mufasa`, candidate) — predecessor simulation providing SIMBA's $\mathrm{H}_2$-based star formation and **FIRE** (`entities/fire`, candidate)-calibrated galactic wind prescriptions.[^dave-2019]
- **CAMELS** (`entities/camels`, candidate) — machine-learning simulation project running SIMBA subgrid physics across cosmological and feedback parameter variations.[^villaescusa-navarro-2021]
- [IllustrisTNG](../entities/illustristng.md) — companion **CAMELS** (`entities/camels`, candidate) subgrid model[^villaescusa-navarro-2021] that retains more hot gas in groups than SIMBA while avoiding severe galaxy over-quenching.[^mazengo-2026]
- [Magneticum](../entities/magneticum.md) — hydrodynamical suite compared with SIMBA on [eROSITA](../entities/erosita.md) gas fractions, **MaNGA** (`entities/manga`, candidate) galaxy quenching[^mazengo-2026], and cross-suite GNN generalization.[^de-santi-2023]
- [FLAMINGO](../entities/flamingo.md) — hydrodynamical suite compared alongside SIMBA against [DESI](../entities/desi.md) + [ACT](../entities/act.md) kSZ signals[^bigwood-2026] and [eROSITA](../entities/erosita.md) X-ray gas fractions.[^popesso-2026]
- [BAHAMAS](../entities/bahamas.md) — hydrodynamical suite benchmarked alongside SIMBA in kSZ feedback tests[^bigwood-2026] and eROSITA gas fraction comparisons.[^popesso-2026]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — physical mechanism driven in SIMBA by multi-mode bipolar AGN winds, relativistic-velocity jets, and X-ray heating.[^dave-2019]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — driven in massive galaxies by SIMBA's AGN jet and X-ray feedback modes.[^dave-2019]
- **Galaxy Stellar Mass Function** (`concepts/stellar-mass-function`, candidate) — benchmark observable reproduced across $z = 0\text{--}6$ in the flagship SIMBA volume.[^dave-2019]

## Source History

- [bigwood-2026](../sources/bigwood-2026.md) — Confronts SIMBA with [DESI](../entities/desi.md) Y1 + [ACT](../entities/act.md) stacked kSZ observations, finding $<2\sigma$ agreement and reporting $f_{\rm b}/(\Omega_{\rm b}/\Omega_{\rm m}) = 0.316$ and $SP(1\,h/\mathrm{Mpc}) = 0.935$ at $M_{500}=10^{13.25}\,\mathrm{M}_\odot$.[^bigwood-2026]
- [liu-2026b](../sources/liu-2026b.md) — Benchmarks SIMBA against model-independent [DESI](../entities/desi.md) DR2 + [ACT](../entities/act.md) DR6 kSZ and [HSC Y3](../entities/hsc-y3.md) galaxy–galaxy lensing gas fraction profiles.[^liu-2026b]
- [mazengo-2026](../sources/mazengo-2026.md) — Tests SIMBA against **MaNGA** (`entities/manga`, candidate) DR17 galaxy demographics and [eROSITA](../entities/erosita.md) $f_{\mathrm{gas}}$–$M_{\mathrm{h}}$ constraints, identifying over-quenching and a stellar-mass-driven AGN accretion gradient.[^mazengo-2026]
- [popesso-2026](../sources/popesso-2026.md) — Compares SIMBA to stacked [eROSITA](../entities/erosita.md) EDR/eFEDS and CHEX-MATE $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ measurements across groups and clusters.[^popesso-2026]
- [siegel-2026b](../sources/siegel-2026b.md) — Places SIMBA among simulation suites whose $k = 1~h~\mathrm{Mpc}^{-1}$ matter power spectrum suppression predictions diverge by $>10\%$.[^siegel-2026b]
- [popesso-2025b](../sources/popesso-2025b.md) — Notes that $z=0$-calibrated simulations including SIMBA fail to reproduce the full stacked [GAMA](../entities/gama.md) X-ray gas distribution in eFEDS.[^popesso-2025b]
- [de-santi-2023](../sources/de-santi-2023.md) — Evaluates field-level GNN $\Omega_{\rm m}$ inference on **CAMELS** (`entities/camels`, candidate) SIMBA catalogs and documents cross-simulation generalization failure onto [Magneticum](../entities/magneticum.md).[^de-santi-2023]
- [villaescusa-navarro-2021](../sources/villaescusa-navarro-2021.md) — Incorporates SIMBA subgrid physics via **GIZMO** (`entities/gizmo`, candidate) into the 2,184 hydrodynamic runs of **CAMELS** (`entities/camels`, candidate).[^villaescusa-navarro-2021]
- [dave-2019](../sources/dave-2019.md) — Introduces the flagship $(100\,h^{-1}\mathrm{Mpc})^3$ SIMBA simulation suite, torque-limited black hole accretion, bipolar AGN wind/jet/X-ray feedback, and on-the-fly dust physics.[^dave-2019]

[^bigwood-2026]: The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT. human:bigwood-leah. 2026.
[^dave-2019]: SIMBA: Cosmological simulations with black hole growth and feedback. human:dave-romeel. 2019.
[^de-santi-2023]: Robust Field-level Likelihood-free Inference with Galaxies. human:de-santi-natali-s-m. 2023.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. human:liu-r-henry. 2026.
[^mazengo-2026]: What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba. human:mazengo-d-t. 2026.
[^popesso-2025b]: Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters. human:popesso-p. 2025.
[^popesso-2026]: The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters. human:popesso-p. 2026.
[^siegel-2026b]: The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing. human:siegel-jared. 2026.
[^villaescusa-navarro-2021]: The CAMELS Project: Cosmology and Astrophysics with Machine-learning Simulations. human:villaescusa-navarro-francisco. 2021.
