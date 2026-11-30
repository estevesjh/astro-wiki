---
type: Entity
title: "Pantheon+"
description: "Type Ia supernova compilation of 1701 light curves from 1550 supernovae over 0.001 < z < 2.26 used for local Hubble-constant, dark-energy, and joint cosmological constraints."
tags: ["catalog", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:10Z }
sources:
  - id: "adame-2025b"
    resource: "../sources/adame-2025b.md"
    title: "DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations"
    author: "human:adame-a-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "calabrese-2025"
    resource: "../sources/calabrese-2025.md"
    title: "The Atacama Cosmology Telescope: DR6 constraints on extended cosmological models"
    author: "human:calabrese-erminia"
    last_modified: 2025-01-01T00:00:00Z
  - id: "qu-2026b"
    resource: "../sources/qu-2026b.md"
    title: "Unified and Consistent Structure Growth Measurements from Joint ACT, SPT, and Planck CMB Lensing"
    author: "human:qu-frank-j"
    last_modified: 2026-01-01T00:00:00Z
  - id: "riess-2022"
    resource: "../sources/riess-2022.md"
    title: "A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s<SUP>-1</SUP> Mpc<SUP>-1</SUP> Uncertainty from the Hubble Space Telescope and the SH0ES Team"
    author: "human:riess-adam-g"
    last_modified: 2022-01-01T00:00:00Z
  - id: "rubin-2025"
    resource: "../sources/rubin-2025.md"
    title: "Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework"
    author: "human:rubin-david"
    last_modified: 2025-01-01T00:00:00Z
  - id: "stolzner-2025"
    resource: "../sources/stolzner-2025.md"
    title: "KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes"
    author: "human:stolzner-benjamin"
    last_modified: 2025-01-01T00:00:00Z
---

# Pantheon+

## Overview

Pantheon+ is a Type Ia supernova (SN Ia) magnitude–redshift compilation comprising 1701 light curves from 1550 SNe Ia spanning the redshift range $0.001 < z < 2.26$, accompanied by a full SN covariance matrix.[^riess-2022][^stolzner-2025] It serves as a revised Hubble-flow dataset and covariance framework for local distance-ladder determinations of the Hubble constant ($H_0$) and as a late-time distance-modulus probe in multi-probe cosmological analyses.[^riess-2022][^adame-2025b][^calabrese-2025]

## Key Facts
- **Subtype:** catalog
- **Domain:** Supernova cosmology and late-time expansion history[^riess-2022][^calabrese-2025]
- **Key Specifications:** 1701 light curves of 1550 SNe Ia over $0.001 < z < 2.26$, providing a revised SN Ia magnitude–redshift compilation and full SN covariance framework.[^stolzner-2025][^riess-2022]

## Relevance

Pantheon+ is used across local distance-ladder, dark energy, cosmic shear, and cosmic microwave background (CMB) analyses to anchor the late-time expansion history and test cosmological models:

- **Local Hubble Constant:** The **SH0ES** (`entities/sh0es`, candidate) collaboration pairs Pantheon+ as its SN Ia Hubble-flow dataset and covariance framework with [HST](../entities/hst.md) Cepheid observations in 37 host galaxies of 42 SNe Ia to measure the local value of $H_0$.[^riess-2022]
- **BAO and CMB Joint Constraints:** [DESI](../entities/desi.md) DR1 [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) analyses combine Pantheon+ alongside **Union3** (`entities/union3`, candidate) and **DES-SN5YR** (`entities/des-sn5yr`, candidate) with primary CMB and lensing data from [Planck](../entities/planck.md) and [Atacama Cosmology Telescope (ACT)](../entities/act.md) to constrain [Dark Energy](../concepts/dark-energy.md).[^adame-2025b] Similarly, [ACT](../entities/act.md) DR6 extended-model analyses include Pantheon+ when constraining models that affect the late-time expansion history.[^calabrese-2025]
- **Sound-Horizon-Free $H_0$ and Neutrino Mass Sensitivity:** Joint [CMB Lensing](../concepts/cmb-lensing.md) analyses combining [ACT](../entities/act.md) DR6, [Planck](../entities/planck.md) PR4, and [SPT-3G](../entities/spt-3g.md) M2PM (APS) with [DESI](../entities/desi.md) DR2 BAO use Pantheon+ for sound-horizon-free $H_0$ and $\Sigma m_\nu$ sensitivity tests, cross-checked against **Union3** (`entities/union3`, candidate) and the [DES](../entities/des.md) `DESY5` supernova sample.[^qu-2026b]
- **Cosmic Shear Joint Probes:** **KiDS-Legacy (DR5)** (`entities/kids-legacy`, candidate) [Cosmic Shear](../concepts/cosmic-shear.md) consistency studies incorporate Pantheon+ in joint cosmological constraints alongside [DES Year 3](../entities/des-y3.md), [DESI](../entities/desi.md) Y1, [BOSS](../entities/boss.md) / eBOSS, and [Planck](../entities/planck.md).[^stolzner-2025]
- **Calibration Comparison:** In contrast to earlier frequentist Union compilations and Pantheon+, **Union3** (`entities/union3`, candidate) routes many component surveys through Landolt (1992) or Smith et al. (2002) standard stars (`Landolt-CALSPEC` and `Smith-CALSPEC` systems) for absolute-color calibration.[^rubin-2025]

## Related
- **SH0ES** (`entities/sh0es`, candidate) — Uses Pantheon+ as the SN Ia Hubble-flow dataset and covariance framework for local $H_0$ inference.[^riess-2022]
- **Union3** (`entities/union3`, candidate) — Alternative SN Ia compilation compared against Pantheon+ in calibration and joint dark-energy/lensing analyses.[^rubin-2025][^adame-2025b][^qu-2026b]
- **DES-SN5YR** (`entities/des-sn5yr`, candidate) — [DES](../entities/des.md) five-year supernova compilation analyzed alongside Pantheon+ in BAO and CMB lensing cross-checks.[^adame-2025b][^qu-2026b]
- [DESI](../entities/desi.md) — Combines DR1 and DR2 BAO measurements with Pantheon+ for dark-energy, $\Sigma m_\nu$, and $H_0$ constraints.[^adame-2025b][^qu-2026b]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Incorporates Pantheon+ in DR6 extended-model constraints and joint APS CMB lensing sensitivity tests.[^calabrese-2025][^qu-2026b]
- [Planck](../entities/planck.md) — Combined with Pantheon+ in joint CMB, BAO, lensing, and cosmic-shear cosmological fits.[^adame-2025b][^calabrese-2025][^stolzner-2025]
- [KiDS](../entities/kids.md) — **KiDS-Legacy (DR5)** (`entities/kids-legacy`, candidate) cosmic shear combines with Pantheon+ and external probes for joint cosmological constraints.[^stolzner-2025]
- [Dark Energy](../concepts/dark-energy.md) — Late-time expansion history constrained jointly by Pantheon+, BAO, and CMB probes.[^adame-2025b][^calabrese-2025]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Pantheon+ supplies a full SN covariance matrix used in Hubble-flow and multi-probe inference.[^riess-2022]

## Source History
- [qu-2026b](../sources/qu-2026b.md) — Uses Pantheon+ for sound-horizon-free $H_0$ and $\Sigma m_\nu$ sensitivity tests alongside joint APS CMB lensing and DESI DR2 BAO.[^qu-2026b]
- [adame-2025b](../sources/adame-2025b.md) — Combines Pantheon+ distance moduli with DESI DR1 BAO and CMB data for joint dark energy constraints.[^adame-2025b]
- [calabrese-2025](../sources/calabrese-2025.md) — Includes Pantheon+ in ACT DR6 extended cosmological model constraints affecting late-time expansion history.[^calabrese-2025]
- [rubin-2025](../sources/rubin-2025.md) — Contrasts the absolute-color calibration routing of Union3 against earlier Union compilations and Pantheon+.[^rubin-2025]
- [stolzner-2025](../sources/stolzner-2025.md) — Specifies the 1701 light curves of 1550 SNe Ia over $0.001 < z < 2.26$ and includes Pantheon+ in joint KiDS-Legacy cosmological constraints.[^stolzner-2025]
- [riess-2022](../sources/riess-2022.md) — Uses Pantheon+ as the revised SN Ia magnitude–redshift compilation and full covariance framework for the SH0ES $H_0$ measurement.[^riess-2022]

[^adame-2025b]: DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations. human:adame-a-g. 2025.
[^calabrese-2025]: The Atacama Cosmology Telescope: DR6 constraints on extended cosmological models. human:calabrese-erminia. 2025.
[^qu-2026b]: Unified and Consistent Structure Growth Measurements from Joint ACT, SPT, and Planck CMB Lensing. human:qu-frank-j. 2026.
[^riess-2022]: A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s<SUP>-1</SUP> Mpc<SUP>-1</SUP> Uncertainty from the Hubble Space Telescope and the SH0ES Team. human:riess-adam-g. 2022.
[^rubin-2025]: Union through UNITY: Cosmology with 2000 SNe Using a Unified Bayesian Framework. human:rubin-david. 2025.
[^stolzner-2025]: KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes. human:stolzner-benjamin. 2025.
