---
type: Relationship
title: "Observed Gas Expulsion Tensions with Fiducial FLAMINGO Feedback"
description: "Multi-probe observations of galaxy groups and clusters reveal stronger AGN-driven baryon feedback and gas expulsion than predicted by fiducial FLAMINGO simulations."
tags: ["relationship", "tensions-with"]
relation: "tensions-with"
between: ["concepts/agn-feedback", "entities/flamingo"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:57Z }
sources:
  - id: "mcdonald-2026"
    resource: "../sources/mcdonald-2026.md"
    title: "The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure"
    author: "human:mcdonald-william"
    last_modified: 2026-01-01T00:00:00Z
  - id: "seppi-2026a"
    resource: "../sources/seppi-2026a.md"
    title: "Bound or blown: The fate of hot gas in galaxy groups"
    author: "human:seppi-r"
    last_modified: 2026-01-01T00:00:00Z
  - id: "siegel-2026a"
    resource: "../sources/siegel-2026a.md"
    title: "Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters"
    author: "human:siegel-jared-c"
    last_modified: 2026-01-01T00:00:00Z
---

# Observed Gas Expulsion Tensions with Fiducial FLAMINGO Feedback

## Summary

Observations of hot gas and total matter around galaxy groups and clusters across $M_{500} = 10^{13\text{--}14}\,M_\odot$ challenge the fiducial [AGN Feedback](../concepts/agn-feedback.md) prescription in the [FLAMINGO](../entities/flamingo.md) cosmological hydrodynamical simulation suite.[^siegel-2026a] A joint multi-probe analysis combining [DESI](../entities/desi.md)+[ACT](../entities/act.md) and [SDSS](../entities/sdss.md)/[BOSS](../entities/boss.md)+[ACT](../entities/act.md) kinetic [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) (kSZ) profiles, [eROSITA](../entities/erosita.md) eRASS1 X-ray gas mass fractions, and [DES](../entities/des.md)/[KiDS](../entities/kids.md)/[HSC](../entities/hsc.md) [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) (GGL) mass calibrations finds stronger [Baryonic Feedback](../concepts/baryonic-feedback.md) and more efficient gas expulsion beyond several $R_{500}$ than predicted by fiducial FLAMINGO models.[^siegel-2026a]

Complementary X-ray and lensing tests probe this same feedback regime across scales and observables.[^mcdonald-2026][^seppi-2026a] Full-sky FLAMINGO lightcones have been used to model the diffuse soft X-ray-[Cosmic Shear](../concepts/cosmic-shear.md) cross-correlation against [ROSAT](../entities/rosat.md)/[RASS](../entities/rass.md) and [DES Y3](../entities/des-y3.md) while noting that optically selected eRASS1 cluster stacks also point toward stronger feedback, and end-to-end forward modeling of the 49 **X-GAP** (`entities/x-gap`, candidate) [XMM-Newton](../entities/xmm-newton.md) galaxy groups tests FLAMINGO's thermal and kinetic jet AGN feedback variants in observable space.[^mcdonald-2026][^seppi-2026a]

## Key Differences

Rather than comparing two independent simulations, this relationship captures the discrepancy between observed multi-wavelength gas profiles and the fiducial feedback calibration of [FLAMINGO](../entities/flamingo.md):[^siegel-2026a]

- **Radial Gas Expulsion:** Joint kSZ, X-ray, and GGL measurements require stronger baryon feedback and gas expulsion extending beyond several $R_{500}$ across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$ than produced by fiducial FLAMINGO runs.[^siegel-2026a]
- **Simulation Feedback Variations:** To bracket the observed range of gas depletion, analyses must test FLAMINGO variants with shifted gas-fraction calibrations ($\mathrm{f_{gas}} \pm N\sigma$, including $N \in [2,4,8]$) as well as kinetic jet AGN feedback implementations alongside the fiducial thermal model.[^seppi-2026a][^siegel-2026a]
- **Selection and Projection Sensitivity:** Because optically selected [eROSITA](../entities/erosita.md) cluster stacks and X-ray-selected group samples probe different selection regimes, end-to-end forward modeling of survey selection functions (such as RASS/SDSS for **X-GAP** (`entities/x-gap`, candidate) and [DES Y3](../entities/des-y3.md)/[ROSAT](../entities/rosat.md) matching for X-ray-shear cross-correlations) is required to isolate true physical feedback tensions from observational selection effects.[^mcdonald-2026][^seppi-2026a]

## Evidence

- **Joint kSZ, X-Ray, and GGL Analysis ($0 < z < 1$):** Combining [DESI](../entities/desi.md) DR1 BGS ($96{,}000$ galaxies, $0.1 < z < 0.4$) and LRGs ($0.4 < z < 1.1$, four stellar mass bins) with [ACT](../entities/act.md) DR6 ($90, 150, 220\,\mathrm{GHz}$) + [Planck](../entities/planck.md) hILC ($1.6'$ FWHM), alongside [BOSS](../entities/boss.md) DR10 LOWZ ($\sim 140{,}000$ galaxies, $0.15 < z < 0.4$) and CMASS ($\sim 350{,}000$ galaxies, $0.4 < z < 0.8$) with ACT DR5 ($150\,\mathrm{GHz}$, $1.3'$ beam) + Planck, [eROSITA](../entities/erosita.md) eRASS1 gas density profiles ($>12{,}000$ groups and clusters; $5{,}249$-cluster cosmology sample with **eROMaPPer** (`entities/erompper`, candidate) optical confirmation), and [DES Y3](../entities/des-y3.md)/[KiDS](../entities/kids.md)/[HSC](../entities/hsc.md) GGL mass calibrations reveals stronger baryon feedback and gas expulsion beyond several $R_{500}$ than predicted by fiducial $1\,\mathrm{Gpc}^3$ [FLAMINGO](../entities/flamingo.md) simulations ($m_\mathrm{gas} = 1.09 \times 10^9\,M_\odot$, $2 \times 1800^3$ gas/DM particles), requiring comparison against $N\sigma$ ($N \in [2,4,8]$) feedback variants.[^siegel-2026a]
- **Diffuse Soft X-Ray–Cosmic Shear Cross-Correlations:** Modeling full-sky lightcones from FLAMINGO `L1_m9` $(1~\mathrm{Gpc})^3$ simulations across `fgas` and jet-feedback variations and `D3A`, `Planck`, `PlanckNu0p24Fix`, `PlanckNu0p48Fix`, and `LS8` cosmologies enables direct tests against [ROSAT](../entities/rosat.md)/[RASS](../entities/rass.md)–[DES Y3](../entities/des-y3.md) measurements while explicitly accounting for degeneracies between cosmology, baryonic feedback, and unresolved AGN; optically selected [eROSITA](../entities/erosita.md) eRASS1 cluster stacks similarly indicate stronger feedback.[^mcdonald-2026]
- **Forward-Modeled Galaxy Group Scaling Relations ($z < 0.05$):** The 49-group [XMM-Newton](../entities/xmm-newton.md) **X-GAP** (`entities/x-gap`, candidate) sample ($M_{\rm 500c} \sim 10^{13}$--$10^{14}\ \mathrm{M}_\odot$), selected from the **AXES** (`entities/axes`, candidate) [RASS](../entities/rass.md)/[SDSS](../entities/sdss.md) parent catalog, provides an apples-to-apples test of FLAMINGO's thermal ($\mathrm{f_{gas}} \pm N\sigma$) and kinetic jet AGN feedback models via mock XMM-Newton observations generated from `L1_m9` ($m_g = 10^9\ \mathrm{M}_\odot$) and validated for galaxy selection against high-resolution `L1_m8` ($3600^3$ DM particles, $m_g = 10^8\ \mathrm{M}_\odot$).[^seppi-2026a]

## Tradeoffs / Physical Mechanism

- **Subgrid Feedback Mode and Strength:** In [FLAMINGO](../entities/flamingo.md), [AGN Feedback](../concepts/agn-feedback.md) is varied both by shifting the target cluster gas fraction calibration ($\mathrm{f_{gas}} \pm N\sigma$) in thermal feedback runs and by employing kinetic jet AGN models, each altering how effectively gas is heated and expelled from group and cluster potentials.[^seppi-2026a][^siegel-2026a]
- **Cosmology–Feedback–AGN Degeneracies:** In diffuse X-ray and weak-lensing cross-correlations, inferences about feedback-driven gas expulsion are degenerate with cosmological parameters (such as $S_8$ and neutrino mass variations `PlanckNu0p24Fix`/`PlanckNu0p48Fix` or `LS8` vs. `D3A`) and emission from unresolved AGN, motivating joint multi-observable constraints across kSZ, X-ray, and lensing probes.[^mcdonald-2026][^siegel-2026a]
- **Group-Scale Potential Sensitivity:** At group masses ($M_{500} \sim 10^{13\text{--}14}\,M_\odot$), shallow gravitational potentials make hot gas retention highly sensitive to AGN energy injection, making multi-observable X-ray, optical, kSZ, and weak-lensing [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) essential to distinguish between bound and expelled gas.[^seppi-2026a][^siegel-2026a]

## Related

- [AGN Feedback](../concepts/agn-feedback.md) — Physical mechanism driving gas heating and expulsion from groups and clusters.
- [FLAMINGO](../entities/flamingo.md) — Cosmological hydrodynamical simulation suite whose fiducial and $\mathrm{f_{gas}} \pm N\sigma$ / jet-feedback variants are tested against observations.
- [Baryonic Feedback Tensions With FLAMINGO](../relationships/baryonic-feedback-tensions-with-flamingo.md) — Closely related relationship tracking broader baryonic-feedback tensions against FLAMINGO.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Matter and gas redistribution driven by AGN and stellar feedback.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — kSZ tracer of extended ionized gas profiles beyond $R_{500}$.
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Weak-lensing halo mass calibration anchoring kSZ and X-ray gas profiles.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing tracer cross-correlated with diffuse soft X-ray maps.

## Source History

- [siegel-2026a](../sources/siegel-2026a.md) — Demonstrated through joint DESI/SDSS+ACT kSZ, eROSITA eRASS1 X-ray, and DES/KiDS/HSC GGL measurements that gas expulsion beyond several $R_{500}$ exceeds fiducial FLAMINGO predictions across $M_{500} = 10^{13\text{--}14}\,M_\odot$ and $0 < z < 1$.
- [mcdonald-2026](../sources/mcdonald-2026.md) — Tested FLAMINGO `fgas` and jet-feedback lightcones against ROSAT–DES Y3 diffuse soft X-ray–cosmic-shear cross-correlations and noted stronger feedback hints from optically selected eROSITA cluster stacks.
- [seppi-2026a](../sources/seppi-2026a.md) — Built an end-to-end forward-modeled XMM-Newton comparison between 49 X-GAP groups and FLAMINGO thermal and kinetic jet AGN feedback variants at $z < 0.05$.

[^mcdonald-2026]: The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure. human:mcdonald-william. 2026.
[^seppi-2026a]: Bound or blown: The fate of hot gas in galaxy groups. human:seppi-r. 2026.
[^siegel-2026a]: Joint X-Ray, Kinetic Sunyaev─Zeldovich, and Weak Lensing Measurements: Toward a Consensus Picture of Efficient Gas Expulsion from Groups and Clusters. human:siegel-jared-c. 2026.
