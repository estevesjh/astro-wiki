---
type: Entity
title: "MillenniumTNG"
description: "Large-volume cosmological hydrodynamical and N-body simulation suite combining IllustrisTNG galaxy formation physics with Millennium-scale volumes for Stage-IV large-scale structure and cluster studies."
tags: ["simulation", "large-scale-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:13Z }
sources:
  - id: "bahar-2024"
    resource: "../sources/bahar-2024.md"
    title: "The SRG/eROSITA All-Sky Survey: Constraints on AGN feedback in galaxy groups"
    author: "human:bahar-y-e"
    last_modified: 2024-01-01T00:00:00Z
  - id: "hernandez-aguayo-2023"
    resource: "../sources/hernandez-aguayo-2023.md"
    title: "The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics"
    author: "human:hernandez-aguayo-cesar"
    last_modified: 2023-01-01T00:00:00Z
  - id: "popesso-2026"
    resource: "../sources/popesso-2026.md"
    title: "The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters"
    author: "human:popesso-p"
    last_modified: 2026-01-01T00:00:00Z
---

# MillenniumTNG

## Overview
**MillenniumTNG** (MTNG) is a cosmological simulation project that combines the hydrodynamical galaxy formation model of [IllustrisTNG](../entities/illustristng.md) with the large cosmological volume of the **Millennium** (`entities/millennium`, candidate) simulation to connect non-linear galaxy formation with large-scale structure predictions for Stage-IV galaxy surveys.[^hernandez-aguayo-2023] Its flagship full-physics hydrodynamical run (`MTNG740`) evolves $2 \times 4320^3$ dark matter particles and gas cells in a $(500\,h^{-1}\,\mathrm{Mpc})^3 \simeq (740\,\mathrm{Mpc})^3$ volume—14.5 times larger than TNG300—while maintaining a mass resolution intermediate between TNG300/TNG300-2 and TNG100-2/TNG100-3.[^hernandez-aguayo-2023]

Alongside `MTNG740`, the suite includes a five-level resolution series of fixed-and-paired dark-matter-only runs (`MTNG740-DM` through `MTNG740-DM-5`), smaller $125\,h^{-1}\,\mathrm{Mpc}$ (`MTNG185`) boxes for box-size checks, and a massive-neutrino $N$-body suite culminating in `MTNG3000-DM-0.1ν`, which evolves $10240^3$ cold dark matter particles and $2560^3$ neutrino particles in a $(3000\,\mathrm{Mpc})^3$ volume.[^hernandez-aguayo-2023]

## Key Facts
- **Subtype:** simulation[^hernandez-aguayo-2023]
- **Domain:** large-scale-structure, cosmology, galaxy-clusters[^hernandez-aguayo-2023][^popesso-2026][^bahar-2024]
- **Key Specifications:**
  - Flagship hydrodynamical box (`MTNG740`): $(500\,h^{-1}\,\mathrm{Mpc})^3 \simeq (740\,\mathrm{Mpc})^3$ with $2 \times 4320^3$ dark matter particles and gas cells.[^hernandez-aguayo-2023]
  - Dark-matter-only resolution series (`MTNG740-DM` to `MTNG740-DM-5`): five fixed-and-paired resolution levels from $4320^3$ down to $270^3$ particles, supplemented by $(125\,h^{-1}\,\mathrm{Mpc})^3$ (`MTNG185`) boxes.[^hernandez-aguayo-2023]
  - Massive-neutrino $N$-body flagship (`MTNG3000-DM-0.1ν`): $10240^3$ CDM particles and $2560^3$ neutrino particles in a $(3000\,\mathrm{Mpc})^3$ volume.[^hernandez-aguayo-2023]
  - Convergence and variance suppression: sub-percent agreement between $4320^3$ and $2160^3$ runs for the non-linear matter power spectrum, $M_{200c}$ and $M_{\mathrm{FoF}}$ halo mass functions, and real-space halo clustering, with fixed-and-paired initial conditions reaching statistical precision comparable to the mean of 100 independent realisations.[^hernandez-aguayo-2023]

## Relevance
MillenniumTNG bridges small-scale baryonic galaxy formation and cosmological clustering observables: it is used to benchmark matter power spectra against emulators (`CosmicEmu`, `Bacco`, `EuclidEmulator2`, and `DarkQuest`), extract [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) dilation parameters $\alpha$ and linear halo bias, and quantify [Baryonic Feedback](../concepts/baryonic-feedback.md) effects on the matter power spectrum, halo/subhalo abundances, and real- and redshift-space halo clustering.[^hernandez-aguayo-2023]

In observational tests of group and cluster thermodynamics using [SRG/eROSITA](../entities/erosita.md) X-ray data, MillenniumTNG serves as a primary reference model for [IllustrisTNG](../entities/illustristng.md)-like feedback at group and cluster scales, revealing tensions in intra-group medium gas retention and entropy.[^popesso-2026][^bahar-2024] Stacking eFEDS X-ray observations on [GAMA](../entities/gama.md) groups alongside cluster samples shows that MillenniumTNG (like [BAHAMAS](../entities/bahamas.md), [FLAMINGO](../entities/flamingo.md), **SIMBA** (`entities/simba`, candidate), [Illustris](../entities/illustris.md), and [IllustrisTNG](../entities/illustristng.md)) over-predicts the hot gas mass fraction $f_{\mathrm{gas}}$ by up to a factor of 3 over $10^{13.5}$–$10^{14.5}\,M_{\odot}$.[^popesso-2026] Similarly, a stacked eRASS:4 analysis of 1,178 eRASS1 galaxy groups ($5 \times 10^{12} < M_{500c} < 10^{14}\,M_{\odot}$) with the calibrated selection function applied finds that MillenniumTNG (along with [OWLS](../entities/owls.md)) underpredicts intra-group medium entropy ($S = T / n_{\mathrm{e}}^{2/3}$) in group outskirts ($r_{2500c}$ and $r_{500c}$), whereas [Magneticum](../entities/magneticum.md) reproduces the observed entropy across all probed radii.[^bahar-2024]

## Related
- [IllustrisTNG](../entities/illustristng.md) — source of the hydrodynamical galaxy formation model implemented in `MTNG740`[^hernandez-aguayo-2023]
- **Millennium** (`entities/millennium`, candidate) — predecessor large-volume simulation heritage motivating the MTNG volume scale[^hernandez-aguayo-2023]
- [Magneticum](../entities/magneticum.md) — compared alongside MillenniumTNG against eROSITA group $f_{\mathrm{gas}}$ and entropy measurements[^popesso-2026][^bahar-2024]
- [FLAMINGO](../entities/flamingo.md) — large-volume hydrodynamical simulation compared alongside MillenniumTNG in eFEDS $f_{\mathrm{gas}}$ tests[^popesso-2026]
- [BAHAMAS](../entities/bahamas.md) — hydrodynamical simulation compared alongside MillenniumTNG in eFEDS $f_{\mathrm{gas}}$ tests[^popesso-2026]
- [OWLS](../entities/owls.md) — hydrodynamical simulation compared alongside MillenniumTNG in eRASS:4 group entropy tests[^bahar-2024]
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey used to test MillenniumTNG group gas fractions and entropy profiles[^popesso-2026][^bahar-2024]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — physical process probed by MTNG matter power spectrum suppression and X-ray group gas/entropy comparisons[^hernandez-aguayo-2023][^popesso-2026][^bahar-2024]
- [Halo Mass Function](../concepts/halo-mass-function.md) — validated across `MTNG740-DM` resolution levels and compared with full-physics `MTNG740`[^hernandez-aguayo-2023]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — dilation parameters $\alpha$ extracted from MTNG clustering[^hernandez-aguayo-2023]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — redshift-space halo clustering and baryonic impacts quantified in MTNG[^hernandez-aguayo-2023]

## Source History
- [hernandez-aguayo-2023](../sources/hernandez-aguayo-2023.md) — introduced the MillenniumTNG simulation suite (`MTNG740`, `MTNG740-DM` resolution series, `MTNG185`, and `MTNG3000-DM-0.1ν`) and validated matter clustering, halo statistics, BAO parameters, and baryonic feedback impacts.[^hernandez-aguayo-2023]
- [bahar-2024](../sources/bahar-2024.md) — tested MillenniumTNG against stacked eRASS:4 X-ray entropy measurements of 1,178 eRASS1 galaxy groups, finding underpredicted entropy in group outskirts ($r_{2500c}$ and $r_{500c}$).[^bahar-2024]
- [popesso-2026](../sources/popesso-2026.md) — compared MillenniumTNG against stacked eFEDS X-ray $f_{\mathrm{gas}}$–$M_{\mathrm{halo}}$ measurements of GAMA groups and clusters, finding over-predicted $f_{\mathrm{gas}}$ by up to a factor of 3 in $10^{13.5}$–$10^{14.5}\,M_{\odot}$ halos.[^popesso-2026]

[^bahar-2024]: The SRG/eROSITA All-Sky Survey: Constraints on AGN feedback in galaxy groups. human:bahar-y-e. 2024.
[^hernandez-aguayo-2023]: The MillenniumTNG Project: high-precision predictions for matter clustering and halo statistics. human:hernandez-aguayo-cesar. 2023.
[^popesso-2026]: The hot gas mass fraction in halos: From Milky Way-like groups to massive clusters. human:popesso-p. 2026.
