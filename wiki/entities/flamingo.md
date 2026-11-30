---
type: Entity
title: "FLAMINGO"
description: "The Virgo Consortium's suite of large-volume cosmological hydrodynamical simulations calibrated to observed galaxy stellar mass functions and cluster gas fractions for large-scale structure and galaxy cluster surveys."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:02Z }
sources:
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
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
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
---

# FLAMINGO

## Overview
FLAMINGO (Full-hydro Large-scale structure simulations with All-sky Mapping for the Interpretation of Next Generation Observations) is a suite of large-volume cosmological hydrodynamical simulations from the Virgo Consortium designed for **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) and large-scale structure (LSS) surveys.[^schaye-2023] Run with the open-source **SWIFT** (`entities/swift`, candidate) gravity and hydrodynamics solver, the simulations use 3-fluid initial conditions for cold dark matter (CDM), baryons, and massive neutrinos modeled with the $\delta f$ particle method to reduce shot noise, and generate on-the-fly full-sky lightcones and HEALPix maps for gravitational lensing, X-ray emission, thermal and kinematic Sunyaev-Zel'dovich effects (SZE), and dispersion measures for up to eight observers.[^schaye-2023]

A defining feature of FLAMINGO is its machine-learning-assisted calibration: rather than tuning subgrid parameters by trial and error, stellar and active galactic nuclei (AGN) feedback prescriptions are calibrated separately at each of three mass resolutions using Gaussian process emulators (`swift-emulator`) against the observed $z=0$ galaxy stellar mass function (SMF), $z \approx 0.1$–$0.3$ cluster gas fractions, and the $z=0$ black hole mass–stellar mass relation, incorporating observational biases and random stellar mass errors.[^schaye-2023] Beyond the fiducial runs, the project includes 12 model variations in $(1~\mathrm{Gpc})^3$ volumes at intermediate resolution—8 astrophysics variations at fixed fiducial **DES Year 3** (`entities/des-y3`, candidate) cosmology (shifting target cluster gas fractions, shifting the SMF, or switching from thermal to jet-like AGN feedback) and 4 cosmology variations at fixed calibration data (**Planck** (`entities/planck`, candidate) cosmologies with $\sum m_\nu c^2 = 0.06~\mathrm{eV}$ and $0.24~\mathrm{eV}$, plus a low-$S_8$ model).[^schaye-2023]

## Key Facts
- **Subtype:** simulation[^schaye-2023]
- **Domain:** cosmology, hydrodynamical simulations, galaxy clusters[^schaye-2023]
- **Key Specifications:** Flagship volumes reach $2.8~\mathrm{Gpc}$ at intermediate `m9` resolution (baryonic particle mass $1 \times 10^9~M_\odot$, with `L2p8_m9` following $3 \times 10^{11}$ particles to $z=0$) and $1.0~\mathrm{Gpc}$ at high `m8` resolution (baryonic particle mass $1 \times 10^8~M_\odot$), alongside 12 $(1~\mathrm{Gpc})^3$ astrophysics and cosmology variations and matched dark-matter-only (DMO) runs using **SWIFT** (`entities/swift`, candidate).[^schaye-2023]

## Relevance
FLAMINGO bridges the volume requirements of Stage-IV LSS and cluster surveys with the **Baryonic Feedback** (`concepts/baryonic-feedback`, candidate) physics needed to interpret small-scale weak lensing and gas probes.[^schaye-2023] Across converged mass and scale ranges, the fiducial FLAMINGO runs reproduce their calibration data, the cosmic star formation history, low-redshift cluster X-ray and SZE scaling relations, and the cross-correlation between thermal SZE and CMB lensing, while demonstrating relative to matched DMO runs that baryonic feedback suppresses both the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) and the matter power spectrum by up to $\approx 20\%$ in proportion to cluster baryon fractions.[^schaye-2023]

Recent multi-probe observations highlight why empirically calibrated, large-volume suites like FLAMINGO are central to constraining feedback and resolving **S8 Tension** (`concepts/s8-tension`, candidate) systematics.[^bigwood-2024][^liu-2026b] In model-independent radial gas fraction $f_{\rm gas}(R)$ measurements combining **DESI DR2** (`entities/desi-dr2`, candidate) galaxies with **HSC Y3** (`entities/hsc-y3`, candidate) galaxy-galaxy lensing and **ACT DR6** (`entities/act-dr6`, candidate) **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) maps—which detect baryon depletion at $\mathrm{SNR} = 17.2$ in BGS ($\bar{z} \approx 0.26$) and $\mathrm{SNR} = 13.8$ in LRG bin 1—the fiducial FLAMINGO simulation most closely tracks the observed radial gas distribution among six suites spanning Illustris, **IllustrisTNG** (`entities/illustristng`, candidate), **SIMBA** (`entities/simba`, candidate), and FLAMINGO.[^liu-2026b] More broadly, joint **DES Year 3** (`entities/des-y3`, candidate) cosmic shear and **ACT DR5** (`entities/act-dr5`, candidate) kSZ analyses indicate stronger mean baryonic feedback (and lower group gas fractions around $M_{500} \approx 10^{13}\,M_\odot$ than X-ray-inferred values) than predicted by most hydrodynamical simulations,[^bigwood-2024] while comparisons across **Magneticum** (`entities/magneticum`, candidate), **IllustrisTNG** (`entities/illustristng`, candidate), and **SIMBA** (`entities/simba`, candidate) against **MaNGA** (`entities/manga`, candidate) and **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) observations underscore the ongoing subgrid challenge of reproducing halo gas expulsion without over-quenching galaxies.[^mazengo-2026]

## Related
- **SWIFT** (`entities/swift`, candidate) — open-source gravity and hydrodynamics solver used to run FLAMINGO[^schaye-2023]
- **DES Year 3** (`entities/des-y3`, candidate) — fiducial cosmological parameter set for the FLAMINGO astrophysics variations[^schaye-2023]
- **Planck** (`entities/planck`, candidate) — source of alternative cosmological parameter sets with $\sum m_\nu c^2 = 0.06~\mathrm{eV}$ and $0.24~\mathrm{eV}$ in the FLAMINGO cosmology variations[^schaye-2023]
- **IllustrisTNG** (`entities/illustristng`, candidate) — hydrodynamical simulation suite compared alongside FLAMINGO against joint galaxy-galaxy lensing and kSZ gas fraction profiles[^liu-2026b]
- **SIMBA** (`entities/simba`, candidate) — hydrodynamical simulation suite compared alongside FLAMINGO against joint galaxy-galaxy lensing and kSZ gas fraction profiles[^liu-2026b]
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — suppressed by up to $\approx 20\%$ by baryonic feedback in FLAMINGO relative to DMO runs[^schaye-2023]
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — simulated on-the-fly in FLAMINGO lightcones and used observationally to test its radial gas distribution[^schaye-2023][^liu-2026b]

## Source History
- [schaye-2023](../sources/schaye-2023.md) — introduces the FLAMINGO simulation suite, its emulator-based calibration, 12 $(1~\mathrm{Gpc})^3$ variations, flagship `L2p8_m9` and `m8` runs, and halo mass function and power spectrum suppression results.[^schaye-2023]
- [bigwood-2024](../sources/bigwood-2024.md) — constrains matter power spectrum suppression and $S_8 = 0.823^{+0.019}_{-0.020}$ from joint DES Y3 cosmic shear and ACT DR5 + BOSS CMASS kSZ measurements, finding stronger feedback than most hydrodynamical simulations.[^bigwood-2024]
- [mazengo-2026](../sources/mazengo-2026.md) — diagnoses the trade-off across Magneticum, IllustrisTNG100, and SIMBA between matching eROSITA/kSZ halo gas depletion and avoiding galaxy over-quenching.[^mazengo-2026]
- [liu-2026b](../sources/liu-2026b.md) — compares model-independent DESI DR2 + HSC Y3 + ACT DR6 kSZ radial gas fraction profiles against six hydrodynamical simulations, finding that the fiducial FLAMINGO run most closely tracks the observed profiles in BGS and LRG bin 1.[^liu-2026b]

[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. Liu, R. Henry. 2026.
[^mazengo-2026]: What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba. Mazengo, D. T. 2026.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. Schaye, Joop. 2023.
