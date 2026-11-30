---
type: Entity
title: "Illustris"
description: "Cosmological hydrodynamical simulation suite—including the original Illustris model (Illustris-1) and its successor IllustrisTNG—used to model baryonic feedback, gas fractions, and matter and galaxy clustering."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:48Z }
sources:
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "liu-2026b"
    resource: "../sources/liu-2026b.md"
    title: "Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect"
    author: "human:liu-r-henry"
    last_modified: 2026-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# Illustris

## Overview
Illustris is a suite of cosmological hydrodynamical simulations—spanning the original Illustris run (`Illustris-1`) and its successor **IllustrisTNG** (`entities/illustristng`, candidate)—used across galaxy-evolution and large-scale structure studies to model the interplay of dark matter, gas, stars, and feedback physics.[^liu-2026b][^springel-2018] Compared to the original Illustris model, IllustrisTNG introduces an updated kinetic active galactic nucleus (AGN) feedback model at low accretion rates, revised galactic winds, ideal magnetohydrodynamics, and a $20\times$ larger cosmological volume in TNG300, executed with the moving-mesh code **AREPO** (`entities/arepo`, candidate) alongside matched dark-matter-only (DMO) and convergence runs.[^springel-2018]

Across observational probes of baryonic physics, Illustris and IllustrisTNG serve as benchmark simulations for radial baryon gas fraction profiles around galaxies and for baryonic suppression of small-scale matter clustering.[^liu-2026b][^to-2024b] In joint **DESI DR2** (`entities/desi-dr2`, candidate), **ACT DR6** (`entities/act-dr6`, candidate), and **HSC Y3** (`entities/hsc-y3`, candidate) kinematic Sunyaev–Zel'dovich (kSZ) and galaxy-galaxy lensing measurements, `Illustris-1` and `TNG300-1` bracket the observed small-radius gas fraction profiles from below and above, respectively.[^liu-2026b]

## Key Facts
- **Subtype:** simulation[^liu-2026b][^springel-2018]
- **Domain:** cosmology and hydrodynamical galaxy formation[^springel-2018]
- **Key Specifications:**
  - **Original Illustris (`Illustris-1`):** Included among six hydrodynamical runs across the Illustris, **IllustrisTNG** (`entities/illustristng`, candidate), **SIMBA** (`entities/simba`, candidate), and **FLAMINGO** (`entities/flamingo`, candidate) suites benchmarked against kSZ and lensing gas-fraction profiles.[^liu-2026b]
  - **IllustrisTNG Cosmology (**Planck Collaboration / CMB** (`entities/planck`, candidate)):** $\Omega_{\rm m} = 0.3089$, $\Omega_{\rm b} = 0.0486$, $\Omega_\Lambda = 0.6911$, $h = 0.6774$, $\sigma_8 = 0.8159$, $n_s = 0.9667$, evolved with **AREPO** (`entities/arepo`, candidate).[^springel-2018]
  - **TNG300-1:** $L = 205\,h^{-1}\,\mathrm{Mpc}$ ($302.6\,\mathrm{Mpc}$) periodic box with $2500^3$ gas cells and $2500^3$ dark matter particles, $m_{\rm b} = 7.44\times 10^6\,h^{-1}\,\mathrm{M}_\odot$, $m_{\rm dm} = 3.98\times 10^7\,h^{-1}\,\mathrm{M}_\odot$, and softening $\epsilon = 1.0\,h^{-1}\,\mathrm{kpc}$.[^springel-2018]
  - **TNG100-1:** $L = 75\,h^{-1}\,\mathrm{Mpc}$ ($110.7\,\mathrm{Mpc}$) periodic box with $1820^3$ gas cells and $1820^3$ dark matter particles, $m_{\rm b} = 9.44\times 10^5\,h^{-1}\,\mathrm{M}_\odot$, $m_{\rm dm} = 5.06\times 10^6\,h^{-1}\,\mathrm{M}_\odot$, and softening $\epsilon = 0.5\,h^{-1}\,\mathrm{kpc}$.[^springel-2018]

## Relevance
Illustris and IllustrisTNG provide essential hydrodynamical benchmarks for calibrating and testing **Baryonic Feedback** (`concepts/baryonic-feedback`, candidate) models in weak gravitational lensing and Sunyaev–Zel'dovich analyses.[^liu-2026b][^springel-2018][^to-2024b] In IllustrisTNG, baryonic physics enhances small-scale dark matter clustering while damping the total matter power spectrum by $20\%$ up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$, and reproduces low-redshift **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) galaxy clustering at $z \simeq 0.1$ across stellar mass and color.[^springel-2018]

In cluster cosmology and cosmic shear mitigation, IllustrisTNG (paired with **Magneticum** (`entities/magneticum`, candidate)) validates a dark matter + baryon (DMB) **Halo Model** (`concepts/halo-model`, candidate) showing that weak-lensing-calibrated thermal SZ mass scaling relations ($\langle M | Y_{500c} \rangle$ for $M_{500c} > 1.13 \times 10^{14}\,M_\odot$) with $5\%$ mass-calibration errors constrain matter-clustering suppression at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$, keeping systematic **S8 Tension** (`concepts/s8-tension`, candidate) parameter bias ($< 0.3\sigma$) subdominant for **DES Year 3** (`entities/des-y3`, candidate) and **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) Y1.[^to-2024b] Similarly, comparing `Illustris-1` and `TNG300-1` against model-independent kSZ/galaxy-galaxy lensing gas fractions quantifies how stronger versus weaker AGN feedback brackets observed baryon depletion at small radii in **DESI DR2** (`entities/desi-dr2`, candidate) Bright Galaxy Survey ($\bar{z} \approx 0.26$) and Luminous Red Galaxy samples.[^liu-2026b]

## Related
- **IllustrisTNG** (`entities/illustristng`, candidate) — successor magnetohydrodynamical suite updating Illustris with kinetic low-accretion AGN feedback, revised winds, and larger volumes such as TNG300[^springel-2018]
- **AREPO** (`entities/arepo`, candidate) — moving-mesh hydrodynamics code used to evolve the IllustrisTNG volumes[^springel-2018]
- **FLAMINGO** (`entities/flamingo`, candidate) — hydrodynamical suite compared alongside Illustris-1 and TNG300-1 against DESI DR2 $\times$ ACT DR6 $\times$ HSC Y3 gas fraction profiles[^liu-2026b]
- **SIMBA** (`entities/simba`, candidate) — hydrodynamical simulation suite compared alongside Illustris and IllustrisTNG in radial gas fraction tests[^liu-2026b]
- **Magneticum** (`entities/magneticum`, candidate) — hydrodynamical cluster simulation used alongside IllustrisTNG to validate DMB halo-model baryonic feedback constraints[^to-2024b]
- **Baryonic Feedback** (`concepts/baryonic-feedback`, candidate) — AGN and galactic-wind physics modeled in Illustris/IllustrisTNG that damps the matter power spectrum and redistributes halo gas[^liu-2026b][^springel-2018][^to-2024b]
- **Halo Model** (`concepts/halo-model`, candidate) — DMB analytical framework validated against IllustrisTNG mock tSZ cluster catalogs[^to-2024b]
- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — observable combined with galaxy-galaxy lensing to test Illustris-1 and TNG300-1 radial gas fractions[^liu-2026b]

## Source History
- [liu-2026b](../sources/liu-2026b.md) — Compares model-independent DESI DR2 $\times$ ACT DR6 kSZ $\times$ HSC Y3 galaxy-galaxy lensing baryon gas fraction profiles against six hydrodynamical runs, finding that `Illustris-1` and `TNG300-1` bracket the small-radius measurements from below and above.[^liu-2026b]
- [adhikari-2025](../sources/adhikari-2025.md) — Included as a supporting source constraining elastic and dissipative self-interacting dark matter via **DES Year 3** (`entities/des-y3`, candidate) weak lensing around 908 **Atacama Cosmology Telescope (ACT)** (`entities/act`, candidate) DR5 SZ-selected clusters (the provided excerpt covers dark-matter-only Gadget-2 and semi-analytical fluid simulations).[^adhikari-2025]
- [to-2024b](../sources/to-2024b.md) — Validates a DMB halo model for weak-lensing-calibrated tSZ cluster masses against IllustrisTNG and Magneticum mocks to forecast $\simeq 2\%$ baryonic-modulation constraints at $1\,h^{-1}\,\mathrm{Mpc}$.[^to-2024b]
- [springel-2018](../sources/springel-2018.md) — Contrasts the IllustrisTNG physics updates against the original Illustris model and quantifies TNG300/TNG100 non-linear matter and galaxy clustering, $20\%$ small-scale power-spectrum damping, and agreement with SDSS.[^springel-2018]

[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. Adhikari, Susmita. 2025.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. Liu, R. Henry. 2026.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. Springel, Volker. 2018.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
