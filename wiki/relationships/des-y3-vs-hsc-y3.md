---
type: Relationship
title: "DES Y3 vs. HSC-Y3 Weak-Lensing Mass Calibration"
description: "Compares DES Y3 and HSC-Y3 as Stage-III weak-lensing surveys used to calibrate eRASS1 cluster masses and cross-checked for consistency via overlaps with KiDS-1000."
tags: ["weak-lensing", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
relation: "compares"
between: ["entities/des-y3", "entities/hsc-y3"]
sources:
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
---

# DES Y3 vs. HSC-Y3 Weak-Lensing Mass Calibration

## Summary

[DES Y3](../entities/des-y3.md) and [HSC-Y3](../entities/hsc-y3.md) are two Stage-III weak-lensing surveys used together with **KiDS-1000** (`entities/kids-1000`, candidate) to calibrate the scaling relation between observed X-ray photon count rate and total halo mass $M_{500}$ for galaxy clusters in the first [SRG/eROSITA](../entities/erosita.md) All-Sky Survey (eRASS1) in the western Galactic hemisphere.[^ghirardini-2024][^kleinebreil-2025] Across their combined overlap with KiDS, [DES Y3](../entities/des-y3.md) and [HSC-Y3](../entities/hsc-y3.md) contribute to weak-lensing mass calibration measurements for 2,588 eRASS1 cosmology clusters spanning $4,968~\mathrm{deg}^2$.[^ghirardini-2024]

Because **KiDS-1000** (`entities/kids-1000`, candidate) overlaps [DES Y3](../entities/des-y3.md) in the southern sky (KiDS-1000 South) and [HSC-Y3](../entities/hsc-y3.md) in the northern sky (KiDS-1000 North), these footprints provide an empirical bridge for cross-survey consistency checks.[^kleinebreil-2025] Comparing contamination-corrected density contrast profiles, scaled Einstein radii, and individual X-ray count rate–mass scaling relation posteriors demonstrates statistical agreement across [DES Y3](../entities/des-y3.md), [HSC-Y3](../entities/hsc-y3.md), and **KiDS-1000** (`entities/kids-1000`, candidate).[^kleinebreil-2025]

## Key Differences

| Aspect | [DES Y3](../entities/des-y3.md) | [HSC-Y3](../entities/hsc-y3.md) |
|---|---|---|
| Survey class | Stage-III weak-lensing survey[^kleinebreil-2025] | Stage-III weak-lensing survey[^kleinebreil-2025] |
| Role in eRASS1 calibration | Jointly calibrates the eRASS1 X-ray count rate–$M_{500}$ relation alongside KiDS and HSC-Y3[^ghirardini-2024] | Jointly calibrates the eRASS1 X-ray count rate–$M_{500}$ relation alongside DES Y3 and KiDS[^ghirardini-2024] |
| Cross-survey bridge footprint | Overlaps KiDS-1000 South (which contains 136 unmasked eRASS1 cosmology clusters)[^kleinebreil-2025] | Overlaps KiDS-1000 North (which contains 101 unmasked eRASS1 cosmology clusters)[^kleinebreil-2025] |
| Consistency test metrics | Contamination-corrected density contrast profiles, scaled Einstein radii, and count rate–mass posteriors vs. KiDS-1000[^kleinebreil-2025] | Contamination-corrected density contrast profiles, scaled Einstein radii, and count rate–mass posteriors vs. KiDS-1000[^kleinebreil-2025] |
| Cross-survey agreement | Statistically consistent with KiDS-1000 and HSC-Y3[^kleinebreil-2025] | Statistically consistent with KiDS-1000 and DES Y3[^kleinebreil-2025] |

## Evidence

- **Joint eRASS1 weak-lensing calibration footprint:** From the eRASS1 cosmology subsample of 5,259 optically confirmed clusters ($12,791~\mathrm{deg}^2$, $0.1 < z_\lambda < 0.8$, $\approx 94\%$ purity, confirmed with **eROMaPPer** (`entities/erompper`, candidate) on DESI Legacy Survey DR10-South), weak-lensing measurements from [DES Y3](../entities/des-y3.md), KiDS, and [HSC-Y3](../entities/hsc-y3.md) cover 2,588 clusters over $4,968~\mathrm{deg}^2$.[^ghirardini-2024]
- **Cosmological yield from combined calibration:** Using this combined weak-lensing mass calibration, eRASS1 cluster abundances alone yield flat $\Lambda$CDM constraints of $\Omega_{\mathrm{m}} = 0.29^{+0.01}_{-0.02}$, $\sigma_8 = 0.88 \pm 0.02$, and $S_8 = \sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5} = 0.86 \pm 0.01$.[^ghirardini-2024]
- **Hemisphere-split consistency checks:** Using 237 eRASS1 clusters in **KiDS-1000** (`entities/kids-1000`, candidate) ($0.1 < z_\mathrm{cl} < 0.8$, after excluding clusters with $>50\%$ masked area: 136 in KiDS-South and 101 in KiDS-North), cross-survey checks exploiting the KiDS-South overlap with [DES Y3](../entities/des-y3.md) and KiDS-North overlap with [HSC-Y3](../entities/hsc-y3.md) find statistical agreement in contamination-corrected density contrast profiles, scaled Einstein radii, and individual X-ray count rate–mass scaling relation posteriors.[^kleinebreil-2025]

## Tradeoffs / Physical Mechanism

Combining or comparing cluster mass calibrations between [DES Y3](../entities/des-y3.md) and [HSC-Y3](../entities/hsc-y3.md) requires consistent treatment of astrophysical and observational weak-lensing systematics across surveys.[^ghirardini-2024][^kleinebreil-2025] In the eRASS1 cosmology analysis, weak-lensing mass calibration explicitly accounts for cluster [miscentering](../concepts/miscentering.md), baryonic feedback, and correlated large-scale structure.[^ghirardini-2024]

In the KiDS-1000 consistency framework, radial tangential reduced shear is measured from $500\ \mathrm{kpc}$ to $2.5\ \mathrm{Mpc}$ to balance signal-to-noise against core miscentering and non-NFW deviations, while calibrating the weak-lensing mass bias $b_\mathrm{WL}$ against synthetic mock shear profiles.[^kleinebreil-2025] Residual biases also depend on how each survey handles cluster member contamination—which becomes significant when the separation between cluster redshift $z_\mathrm{cl}$ and the lower photometric-redshift boundary of a tomographic bin satisfies $\Delta z \lesssim 0.2$—and optical obscuration by cluster and foreground galaxies, which reduces weighted background source detection probability in KiDS-1000 $r$-band mosaics by $5\text{--}12\%$ at $R = 1\ \mathrm{Mpc}$ as a function of tomographic bin, $z_\mathrm{cl}$, and richness $\lambda$.[^kleinebreil-2025] Notice that in the available source summaries, consistency between [DES Y3](../entities/des-y3.md) and [HSC-Y3](../entities/hsc-y3.md) is established indirectly through their respective overlaps with KiDS-1000 South and KiDS-1000 North rather than via separate per-survey parameter tables or a direct DES Y3–HSC-Y3 overlap count.[^ghirardini-2024][^kleinebreil-2025]

## Related

- [DES Y3](../entities/des-y3.md) — Stage-III weak-lensing survey overlapping KiDS-1000 South and contributing to eRASS1 mass calibration
- [HSC-Y3](../entities/hsc-y3.md) — Stage-III weak-lensing survey overlapping KiDS-1000 North and contributing to eRASS1 mass calibration
- **KiDS-1000** (`entities/kids-1000`, candidate) — Bridge survey overlapping both DES Y3 (South) and HSC-Y3 (North) for cross-survey consistency tests
- [SRG/eROSITA](../entities/erosita.md) — X-ray cluster survey whose eRASS1 count rate–mass scaling relation is calibrated by DES Y3, KiDS, and HSC-Y3
- [Weak-Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing profile observable used to infer cluster masses
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint calibration of X-ray cluster observables with optical weak lensing
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological inference relying on unbiased weak-lensing mass calibration across surveys

## Source History

- [ghirardini-2024](../sources/ghirardini-2024.md) — Combined DES Y3, KiDS, and HSC-Y3 weak-lensing data over $4,968~\mathrm{deg}^2$ (2,588 clusters) to calibrate the eRASS1 cluster abundance cosmology analysis.
- [kleinebreil-2025](../sources/kleinebreil-2025.md) — Performed cross-survey consistency checks between KiDS-1000, DES Y3 (South overlap), and HSC-Y3 (North overlap) on density contrast profiles, scaled Einstein radii, and count rate–mass posteriors.

[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. Ghirardini, V. 2024.
[^kleinebreil-2025]: The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3. Kleinebreil, F. 2025.
