---
type: Relationship
title: "Cluster Galaxy Quenching Validated on IllustrisTNG"
description: "The IllustrisTNG magneto-hydrodynamical simulation suite validates key observables and physical mechanisms of galaxy quenching across groups and clusters, linking cold-gas ram-pressure stripping, feedback-driven star formation suppression, and measurement systematics."
tags: ["relationship", "validates-on"]
relation: "validates-on"
between: ["concepts/galaxy-quenching", "entities/illustristng"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "donnari-2019"
    resource: "../sources/donnari-2019.md"
    title: "The star formation activity of IllustrisTNG galaxies: main sequence, UVJ diagram, quenched fractions, and systematics"
    author: "human:donnari-martina"
    last_modified: 2019-01-01T00:00:00Z
  - id: "pillepich-2018b"
    resource: "../sources/pillepich-2018b.md"
    title: "First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies"
    author: "human:pillepich-annalisa"
    last_modified: 2018-01-01T00:00:00Z
  - id: "rohr-2023"
    resource: "../sources/rohr-2023.md"
    title: "Jellyfish galaxies with the IllustrisTNG simulations - when, where, and for how long does ram pressure stripping of cold gas occur?"
    author: "human:rohr-eric"
    last_modified: 2023-01-01T00:00:00Z
---

# Cluster Galaxy Quenching Validated on IllustrisTNG

## Summary

[Galaxy Quenching](../concepts/galaxy-quenching.md) is tested and calibrated across the [IllustrisTNG](../entities/illustristng.md) suite—spanning the large-volume TNG100 ($L_{\rm box} = 110.7\,{\rm cMpc}$) and TNG300 ($L_{\rm box} = 302.6\,{\rm cMpc}$) runs and the high-resolution TNG50 ($\sim 50\,{\rm cMpc}$) simulation—run with the moving-mesh magneto-hydrodynamics code [Arepo](../entities/arepo.md).[^pillepich-2018b][^rohr-2023] Together, these volumes provide both a statistical sample of roughly 4,000 galaxy groups and clusters ($10^{13} \leq M_{\rm 200c}/M_\odot \leq 10^{15}$ at $z \leq 1$) and resolved satellite evolutionary tracks down to $M_{\star}^{\rm sat} \sim 10^{8-10.5}\,\mathrm{M}_\odot$.[^pillepich-2018b][^rohr-2023]

On the galaxy-population side, TNG100 and TNG300 reproduce the observed bimodal separation in the UVJ color-color diagram up to $z \le 2$ and yield systematically higher quenched fractions at high stellar masses and intermediate redshifts than the original [Illustris](../entities/illustris.md) simulation, bringing simulated quenching statistics into closer agreement with observations.[^donnari-2019] On the satellite-quenching side, Lagrangian tracer particle tracking in TNG50 isolates [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) (RPS) as the dominant mechanism removing cold gas ($T \leq 10^{4.5}\ \text{K}$) after infall into host groups and clusters.[^rohr-2023]

## Key Differences

Rather than a single quenching mode or observational metric, validating [Galaxy Quenching](../concepts/galaxy-quenching.md) on [IllustrisTNG](../entities/illustristng.md) highlights distinct physical regimes and measurement sensitivities across the simulation suite:

- **Simulation volumes and resolution:** TNG100-1 ($m_{\rm baryon} = 1.4 \times 10^6\,M_\odot$, $\epsilon_{\rm DM,stars}^{z=0} = 0.74\,{\rm kpc}$) and TNG300-1 ($m_{\rm baryon} = 1.1 \times 10^7\,M_\odot$, $\epsilon_{\rm DM,stars}^{z=0} = 1.48\,{\rm kpc}$) sample over 18,800 and 253,000 [SUBFIND](../entities/subfind.md) galaxies ($M_{\rm star} > 10^9\,\mathrm{M}_\odot$) at $z=0$, respectively, enabling massive cluster demographics up to $M_{\rm 200c} \sim 10^{15}\,M_\odot$, whereas TNG50 resolves jellyfish morphologies and Lagrangian cold-gas sinks in 1,543 first-infalling satellites across hosts up to $M_{\rm vir} \sim 10^{14.3}\,\mathrm{M}_\odot$.[^pillepich-2018b][^donnari-2019][^rohr-2023]
- **Updated feedback relative to Illustris:** Compared to [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md) incorporates kinetic black hole wind feedback, ideal magneto-hydrodynamics, and revised galactic winds, driving higher quenched fractions at high stellar masses and intermediate redshifts.[^pillepich-2018b][^donnari-2019]
- **Observational definition sensitivity:** Quenched fractions and star-forming main sequence (MS) normalizations measured in TNG100 and TNG300 depend significantly on aperture definitions (e.g., 5 pkpc vs. full gravitationally bound subhalo apertures), star formation rate (SFR) averaging timescales (instantaneous gas SFR vs. 10, 50, 200, and 1000 Myr stellar-particle averages), and classification criteria (UVJ vs. SFR cuts).[^donnari-2019]

## Evidence

- **Color bimodality and quenched fractions:** Across $0 \le z \le 2$ for galaxies with $M_{\rm star} > 10^9\,\mathrm{M}_\odot$ (analyzed without separating centrals from satellites), TNG100 and TNG300 reproduce the observed UVJ bimodality and produce a tight star-forming MS below $M_{\rm star} < 10^{10.5}\,\mathrm{M}_\odot$ whose slope remains nearly constant while its normalization rises with redshift.[^donnari-2019]
- **Color vs. SFR distributions:** Although TNG100 and TNG300 exhibit strong color bimodality in $(U-V)$ and UVJ space, their logarithmic SFR distribution above the resolution limit is unimodal with an asymmetric low-SFR tail.[^donnari-2019]
- **Systematics in validation comparisons:** Changing SFR averaging timescales, physical apertures, and quenching cuts shifts the inferred TNG MS locus by up to $0.2\text{--}0.3\ \text{dex}$ and shifts the quenched fraction by roughly 15 percentage points; meanwhile, the simulated MS locus at $0.75 \le z < 2$ lies $0.2\text{--}0.5\ \text{dex}$ below observational estimates taken at face value even though the $z=0$ normalization and slope match.[^donnari-2019]
- **Dominance of ram-pressure stripping in satellites:** Out of 53,610 visually inspected TNG50 satellite images ($M_{\star}^{\rm sat} > 10^{8.3}\,\mathrm{M}_\odot$, $f_{\rm gas} > 0.01$) since $z=0.5$ (plus snapshots at $z=0.7, 1.0, 1.5, 2.0$), 4,144 (7.7 per cent) are classified as jellyfish (score $\geq 0.8$).[^rohr-2023] Among 1,543 pure first-infalling $z=0$ satellites without pre-processing, 512 ($\approx 33\text{ per cent}$) appear as jellyfish galaxies for at least one snapshot since $z \leq 0.5$, and Lagrangian tracer accounting establishes RPS as the dominant cold-gas sink after infall into a Friends-of-Friends host group.[^rohr-2023]
- **Cluster stellar mass partitioning:** Across $\sim 4000$ groups and clusters in TNG100 and TNG300, hierarchical accretion and tidal stripping distribute stellar mass such that in the richest clusters ($M_{\rm 200c} \sim 10^{15}\,M_\odot$), half of the total stellar mass remains bound to satellite galaxies while the other half resides in the central galaxy and diffuse [Intracluster Light](../concepts/intracluster-light.md).[^pillepich-2018b]

## Tradeoffs / Physical Mechanism

- **Internal feedback vs. environmental stripping:** In [IllustrisTNG](../entities/illustristng.md), kinetic AGN wind feedback and revised stellar winds drive high-mass quenching across the overall galaxy population, whereas after satellite infall into group and cluster haloes ($M_{\rm vir} \sim 10^{12-14.3}\,\mathrm{M}_\odot$), [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) dominates cold-gas removal over supermassive black hole accretion, star formation, gas heating, and outflows.[^pillepich-2018b][^donnari-2019][^rohr-2023]
- **Long total stripping vs. rapid peak phase:** While total RPS durations in TNG50 span $\approx 1.5\text{--}8\ \text{Gyr}$ (or $\approx 1\text{--}7\ \text{Gyr}$ for completely stripped satellites), at least 50 per cent of the stripping occurs during a peak phase that begins within $\approx 1\ \text{Gyr}$ of infall, lasts $\lesssim 2\ \text{Gyr}$, and takes place at large host-centric radii of $\sim 0.2\text{--}2\,R_{\rm vir}$.[^rohr-2023] Over the past $\sim 5\ \text{Gyr}$, infalling satellites deposit more cold gas into massive host haloes ($M_{\rm vir}^{\rm host} \gtrsim 10^{13}\,\mathrm{M}_\odot$) than remains in their circumgalactic or intracluster media at $z=0$.[^rohr-2023]
- **Aperture and metric caveats:** Because central galaxy light profiles blend smoothly into the diffuse stellar envelope without a sharp physical transition, fixed physical apertures (such as 30 kpc or 100 kpc) are favored for cluster centrals, and comparisons of quenched fractions against observations must match apertures, SFR timescales, and color/SFR selection cuts to avoid $\sim 15$ percentage-point systematic offsets.[^pillepich-2018b][^donnari-2019]

## Related

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — physical processes suppressing star formation in cluster and field galaxies
- [IllustrisTNG](../entities/illustristng.md) — cosmological magneto-hydrodynamical simulation suite (TNG50, TNG100, TNG300) used for validation
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — dominant cold-gas removal channel for first-infalling TNG50 satellites
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — kinetic AGN and stellar wind prescriptions governing massive-galaxy quenching in TNG
- [Intracluster Light](../concepts/intracluster-light.md) — diffuse stellar component built alongside stripped satellite populations in TNG100/TNG300 clusters
- [Illustris](../entities/illustris.md) — predecessor simulation showing lower quenched fractions at high stellar masses and intermediate redshifts
- [Arepo](../entities/arepo.md) — moving-mesh MHD code underlying IllustrisTNG
- [SUBFIND](../entities/subfind.md) — subhalo finder used to construct TNG galaxy catalogs

## Source History

- [rohr-2023](../sources/rohr-2023.md) — quantified the onset, duration, radial location ($\sim 0.2\text{--}2\,R_{\rm vir}$), and cold-gas budget of ram-pressure stripping across 512 first-infalling jellyfish satellites in TNG50
- [donnari-2019](../sources/donnari-2019.md) — benchmarked TNG100 and TNG300 UVJ bimodality, star-forming main sequence, quenched fractions, and measurement systematics at $0 \le z \le 2$
- [pillepich-2018b](../sources/pillepich-2018b.md) — introduced TNG100 and TNG300, their updated feedback model, and the stellar mass census of $\sim 4000$ groups and clusters at $z \leq 1$

[^donnari-2019]: The star formation activity of IllustrisTNG galaxies: main sequence, UVJ diagram, quenched fractions, and systematics. human:donnari-martina. 2019.
[^pillepich-2018b]: First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies. human:pillepich-annalisa. 2018.
[^rohr-2023]: Jellyfish galaxies with the IllustrisTNG simulations - when, where, and for how long does ram pressure stripping of cold gas occur?. human:rohr-eric. 2023.
