---
type: Relationship
title: "Splashback Radius Calibrates Cluster Galaxy Quenching Timescales"
description: "Color-split galaxy density profiles around the splashback boundary link radial halo structure and backsplash orbits to subhalo infall times, calibrating cluster galaxy quenching timescales and environmental stripping beyond the virial radius."
tags: ["relationship", "calibrates"]
relation: "calibrates"
between: ["concepts/splashback-radius", "concepts/galaxy-quenching"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:37:26Z }
sources:
  - id: "adhikari-2021"
    resource: "../sources/adhikari-2021.md"
    title: "Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock"
    author: "human:adhikari-susmita"
    last_modified: 2021-01-01T00:00:00Z
  - id: "cheng-2026"
    resource: "../sources/cheng-2026.md"
    title: "H I Depletion Begins Well Beyond the Virial Radius: A FAST Stacking Study of 36 Galaxy Clusters to 5 × R<SUB>200</SUB>"
    author: "human:cheng-cheng"
    last_modified: 2026-01-01T00:00:00Z
  - id: "diemer-2021"
    resource: "../sources/diemer-2021.md"
    title: "Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary"
    author: "human:diemer-benedikt"
    last_modified: 2021-01-01T00:00:00Z
  - id: "morgan-2024"
    resource: "../sources/morgan-2024.md"
    title: "A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment"
    author: "human:morgan-c-r"
    last_modified: 2024-01-01T00:00:00Z
---

# Splashback Radius Calibrates Cluster Galaxy Quenching Timescales

## Summary

The [Splashback Radius](../concepts/splashback-radius.md) serves as a physical dynamical boundary and "cosmic clock" that calibrates [Galaxy Quenching](../concepts/galaxy-quenching.md) timescales in galaxy clusters.[^adhikari-2021][^diemer-2021] Because the splashback feature marks the apocenter of recently accreted dark matter and satellite galaxies, splitting cluster galaxy samples by color and comparing their projected number density and logarithmic slope profiles against subhalo infall-time distributions in $N$-body simulations maps observed star-formation shutdown onto orbital age since infall.[^adhikari-2021]

At the same time, dissipationless $N$-body simulations demonstrate that conventional spherical overdensity (SO) radii ($R_{\rm 500c}$, $R_{\rm 200c}$, $R_{\rm vir}$, $R_{\rm 200m}$) misclassify the orbital history of infalling and "flyby" (backsplash) subhalos, whereas splashback definitions ($R_{\rm sp,mn}$, $R_{\rm sp,90\%}$) capture the physical halo extent where subhalos have already experienced pericentric passage and mass loss beginning around $2\,R_{\rm vir}$.[^diemer-2021] Complementary gas and star-formation observations outside the virial radius—including truncated $\mathrm{H}\alpha$ star-forming disks in Virgo[^morgan-2024] and neutral atomic hydrogen ($\mathrm{H\,I}$) depletion extending out to $5\,R_{200}$[^cheng-2026]—confirm that environmental transformation begins well outside standard virial boundaries, reinforcing the need for splashback-anchored calibration of quenching histories.[^diemer-2021][^morgan-2024][^cheng-2026]

## Key Differences

Rather than a comparison between competing estimators, this `calibrates` relationship links a dynamical halo boundary ([Splashback Radius](../concepts/splashback-radius.md)) to an astrophysical evolutionary process ([Galaxy Quenching](../concepts/galaxy-quenching.md)) through two complementary calibration mechanisms:

- **Orbital-age mapping via color-split slope profiles:** In massive [Atacama Cosmology Telescope (ACT)](../entities/act.md) (AdvACT / ACT DR5) Sunyaev--Zeldovich-selected clusters observed with [Dark Energy Survey (DES)](../entities/des.md) photometry, the total galaxy population follows a splashback radius consistent with cold dark matter (CDM)-only $N$-body expectations, while splitting galaxies into red, green-valley, and blue populations isolates distinct radial slope shapes that map directly onto subhalo infall times in [MultiDark](../entities/multidark.md) simulations.[^adhikari-2021]
- **Boundary definition for environmental onset and backsplash populations:** Replacing SO radii with splashback boundaries in the [Erebos](../entities/erebos.md) simulation suite changes subhalo and flyby fractions across mass, redshift, and cosmology, accounting for former satellites orbiting outside $R_{\rm vir}$ and infalling systems losing mass near $2\,R_{\rm vir}$—the same outer cluster regime where $\mathrm{H\,I}$ depletion and star-forming disk truncation are observed.[^diemer-2021][^morgan-2024][^cheng-2026]

## Evidence

- **Color-dependent splashback signatures in AdvACT + DES clusters:** Projected galaxy density and logarithmic slope profiles measured in AdvACT SZ-selected clusters using [Dark Energy Survey (DES)](../entities/des.md) galaxies show that red and green-valley galaxies exhibit a splashback-like minimum in their density slope consistent with CDM-only $N$-body predictions, whereas the bluest galaxies show a weaker slope minimum located at a smaller radius.[^adhikari-2021] Mapping these color-split profiles onto subhalos binned by infall time in [MultiDark](../entities/multidark.md) / CosmoSim simulations constrains cluster galaxy quenching timescales.[^adhikari-2021]
- **Subhalo mass loss and flyby orbits outside $R_{\rm vir}$:** Analysis of the [Erebos](../entities/erebos.md) $N$-body simulations with [Rockstar](../entities/rockstar.md), [Consistent-Trees](../entities/consistent-trees.md), and [SPARTA](../entities/sparta.md) shows that infalling subhalos begin losing mass around $2\,R_{\rm vir}$ and that a substantial population of flyby or backsplash halos orbits outside $R_{\rm vir}$, causing SO boundary definitions to under-represent environmentally processed halos relative to splashback boundaries ($R_{\rm sp,mn}$, $R_{\rm sp,90\%}$).[^diemer-2021]
- **Star-forming disk truncation beyond the virial radius:** Deep narrow-band $\mathrm{H}\alpha + [\mathrm{N\,\textsc{ii}}]$ imaging from **VESTIGE** (`entities/vestige`, candidate) paired with **NGVS** (`entities/ngvs`, candidate) optical data across $104~\mathrm{deg}^2$ of the Virgo cluster down to stellar masses $M_* \simeq 10^7~\mathrm{M}_\odot$ reveals ubiquitous truncated star-forming disks extending beyond the virial radius, consistent with early starvation followed by rapid [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md).[^morgan-2024]
- **$\mathrm{H\,I}$ depletion out to $5\,R_{200}$:** Spectral stacking of **FASHI** (`entities/fashi`, candidate) $21\;\mathrm{cm}$ data with [DESI](../entities/desi.md) DR1 and **Siena Galaxy Atlas 2020 (SGA)** (`entities/sga`, candidate) redshifts across 36 **AXES-SDSS** (`entities/axes-sdss`, candidate) clusters at $z < 0.07$ demonstrates that $\mathrm{H\,I}$ depletion begins out to a projected radius of $5\,R_{200}$ and persists at fixed $g - r$ color, alongside [eROSITA](../entities/erosita.md) X-ray stacking tracing extended hot gas to $\sim 2\,R_{200}$.[^cheng-2026]

## Tradeoffs / Physical Mechanism

- **Delayed optical quenching vs. rapid gas removal:** Because red and green-valley galaxies trace the theoretical splashback minimum while the bluest galaxies show a weaker slope minimum at a smaller radius, blue star-forming galaxies either quench or turn green-valley before or near first apocenter, whereas older red and green-valley populations populate the full splashback envelope.[^adhikari-2021] Meanwhile, gas-phase probes reveal $\mathrm{H\,I}$ depletion out to $5\,R_{200}$ even at fixed $g - r$ color and star-forming disk truncation outside $R_{\rm vir}$, indicating that cold-gas removal and starvation precede full optical color transformation.[^morgan-2024][^cheng-2026]
- **Backsplash contamination in outer-cluster bins:** Subhalos that have passed pericenter and orbited back outside $R_{\rm vir}$ (flyby/backsplash halos) mix with first-infall galaxies in the $1$–$2\,R_{\rm vir}$ radial range, so calibrating environmental quenching against SO radii alone conflates pre-infall and post-pericenter populations unless splashback boundaries are modeled.[^diemer-2021]
- **Mass, redshift, and depth extensions:** Current splashback-based quenching constraints from AdvACT + [Dark Energy Survey (DES)](../entities/des.md) rely on massive SZ-selected clusters; extending the calibration to fainter galaxies and lower-mass clusters and groups requires deeper optical data such as [DES Year 6](../entities/des-y6.md) and next-generation X-ray/SZ catalogs from [eROSITA](../entities/erosita.md), [Simons Observatory](../entities/simons-observatory.md), and [CMB-S4](../entities/cmb-s4.md).[^adhikari-2021]

## Related

- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary defined by orbital apocenters and the steepening outer density slope.[^adhikari-2021][^diemer-2021]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of star formation and cold gas in cluster and group galaxies.[^adhikari-2021][^morgan-2024][^cheng-2026]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Rapid gas-stripping mechanism inferred alongside early starvation from truncated $\mathrm{H}\alpha$ disks in Virgo.[^morgan-2024]
- [Splashback Radius Cross-Correlates Assembly Bias](../relationships/splashback-radius-cross-correlates-assembly-bias.md) — Related halo-boundary link connecting host/subhalo classification and splashback structure to [Assembly Bias](../concepts/assembly-bias.md).[^diemer-2021]
- [Galaxy Quenching Validates on IllustrisTNG](../relationships/galaxy-quenching-validates-on-illustristng.md) — Simulation validation context, noting [IllustrisTNG](../entities/illustristng.md) / **TNG-Cluster** (`entities/tng-cluster`, candidate) benchmarks for the $M_{\rm HI}$–$M_{\rm halo}$ relation.[^cheng-2026]

## Source History

- [adhikari-2021](../sources/adhikari-2021.md) — Measured color-split galaxy density and slope profiles in AdvACT + DES clusters and mapped them to MultiDark subhalo infall times to calibrate quenching timescales.[^adhikari-2021]
- [diemer-2021](../sources/diemer-2021.md) — Quantified how SO vs. splashback boundaries affect subhalo and flyby fractions, mass loss near $2\,R_{\rm vir}$, and backsplash populations outside $R_{\rm vir}$.[^diemer-2021]
- [morgan-2024](../sources/morgan-2024.md) — Found ubiquitous truncated $\mathrm{H}\alpha$ star-forming disks beyond the Virgo virial radius down to $M_* \simeq 10^7~\mathrm{M}_\odot$, supporting early starvation plus rapid ram-pressure stripping.[^morgan-2024]
- [cheng-2026](../sources/cheng-2026.md) — Stacked FASHI $\mathrm{H\,I}$ spectra with DESI/SGA redshifts in 36 AXES-SDSS clusters, showing $\mathrm{H\,I}$ depletion beginning out to $5\,R_{200}$ and persisting at fixed $g - r$ color.[^cheng-2026]

[^adhikari-2021]: Probing Galaxy Evolution in Massive Clusters Using ACT and DES: Splashback as a Cosmic Clock. human:adhikari-susmita. 2021.
[^cheng-2026]: H I Depletion Begins Well Beyond the Virial Radius: A FAST Stacking Study of 36 Galaxy Clusters to 5 × R<SUB>200</SUB>. human:cheng-cheng. 2026.
[^diemer-2021]: Flybys, Orbits, Splashback: Subhalos and the Importance of the Halo Boundary. human:diemer-benedikt. 2021.
[^morgan-2024]: A Virgo Environmental Survey Tracing Ionised Gas Emission (VESTIGE): XVI. The ubiquity of truncated star-forming discs across the Virgo cluster environment. human:morgan-c-r. 2024.
