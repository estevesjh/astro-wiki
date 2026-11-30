---
type: Relationship
title: "DES Y3 Weak Lensing Calibration of eROSITA Clusters"
description: "Dark Energy Survey Year 3 weak gravitational lensing provides the primary halo mass calibration for SRG/eROSITA (eRASS1) X-ray-selected galaxy clusters, anchoring the X-ray count rate–mass scaling relation for cosmological cluster abundance constraints."
tags: ["cluster-cosmology", "weak-lensing", "x-ray-clusters"]
relation: "calibrates"
between: ["entities/des-y3", "entities/erosita"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
sources:
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "grandis-2019"
    resource: "../sources/grandis-2019.md"
    title: "Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast"
    author: "human:grandis-s"
    last_modified: 2019-01-01T00:00:00Z
  - id: "grandis-2024"
    resource: "../sources/grandis-2024.md"
    title: "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters"
    author: "human:grandis-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
---

# DES Y3 Weak Lensing Calibration of eROSITA Clusters

## Summary

Weak gravitational lensing from the first three years of the Dark Energy Survey ([DES Year 3](../entities/des-y3.md)) serves as the primary mass-calibration anchor for X-ray-selected galaxy clusters and groups in the first [SRG/eROSITA](../entities/erosita.md) All-Sky Survey (eRASS1).[^grandis-2024][^ghirardini-2024] Early forecasting demonstrated that adding weak-lensing tangential shear profiles from [DES](../entities/des.md) and [HSC](../entities/hsc.md) substantially sharpens eROSITA cosmological parameter constraints on $\Omega_\mathrm{M}$, $\sigma_8$, and $w$ beyond baseline [SPT-SZ](../entities/spt-sz.md)-calibrated [XMM-Newton](../entities/xmm-newton.md) scaling-relation priors.[^grandis-2019]

In the eRASS1 cosmological analysis across the western Galactic hemisphere ($179.9442^\circ < l < 359.9442^\circ$), 2,201 of the 5,263 extended X-ray clusters in the eRASS1 cosmology catalog fall inside the $4,143\,\mathrm{deg}^2$ [DES Year 3](../entities/des-y3.md) footprint over $0.1 < z < 0.8$.[^grandis-2024] Combined with [KiDS](../entities/kids.md) (KiDS-1000) and [HSC-Y3](../entities/hsc-y3.md) across a total $4,968\,\mathrm{deg}^2$ overlap encompassing 2,588 clusters, [DES Year 3](../entities/des-y3.md) supplies the dominant share of the weak-lensing signal that calibrates the eRASS1 X-ray count rate–$M_{500}$ relation and enables CMB-competitive flat $\Lambda$CDM and neutrino-mass constraints.[^ghirardini-2024][^grandis-2024]

## Key Differences

Because `relation: calibrates` links a weak-lensing imaging survey to an X-ray cluster survey rather than comparing two homogeneous datasets, the scientific connection operates through forward-modeled mass calibration and cross-survey consistency:

- **Mechanism of Calibration:** [DES Year 3](../entities/des-y3.md) measures individual tangential reduced shear profiles around eRASS1-selected clusters using cosmic-shear-calibrated [METACALIBRATION](../entities/metacalibration.md) galaxy shapes and `SOM-PZ` redshift distributions combined into lens-redshift-dependent weighted sums of the DES Y3 tomographic source bins.[^grandis-2024] These shear profiles are jointly analyzed in a Bayesian population likelihood that accounts for the eRASS1 X-ray selection function, AGN/false-detection contamination via a mixture model, and simulation-calibrated weak-lensing mass bias.[^grandis-2024][^ghirardini-2024]
- **Impact on eROSITA Cosmology:** Prior to eRASS1, forecasts showed that weak-lensing calibration from DES+HSC (with an adopted $5.1\%$ systematic mass uncertainty) cuts $\nu$-$w$CDM uncertainties on $(\Omega_\mathrm{M}, \sigma_8, w)$ from $(0.032, 0.052, 0.101)$ to $(0.023, 0.017, 0.085)$, representing a factor of three improvement on $\sigma_8$.[^grandis-2019] In the actual eRASS1 release, the DES Y3-dominated weak-lensing calibration pins down the X-ray count rate–mass normalization $\ln A_\mathrm{X}$ to $\sim 4.5\%$ statistical precision, driving a factor of 5 to 9 improvement in cosmological precision over prior cluster abundance surveys.[^grandis-2024][^ghirardini-2024]
- **Comparison with Companion Stage-III Surveys:** While [DES Year 3](../entities/des-y3.md) covers $4,143\,\mathrm{deg}^2$ (2,201 eRASS1 clusters), [KiDS](../entities/kids.md) (KiDS-1000) contributes 237 overlapping clusters after masking cuts (101 in KiDS-North and 136 in KiDS-South) and [HSC-Y3](../entities/hsc-y3.md) contributes additional overlap in the northern/equatorial sky within the $4,968\,\mathrm{deg}^2$ combined calibration footprint.[^grandis-2024][^ghirardini-2024][^kleinebreil-2025] Cross-checks in the KiDS-South/DES Y3 and KiDS-North/HSC-Y3 overlap regions find statistical agreement across all three surveys in contamination-corrected density contrast profiles, scaled Einstein radii, and individual X-ray count rate–mass scaling relation posteriors.[^kleinebreil-2025]

## Evidence

- **Forecast Baseline (`grandis-2019`):** Over a $14,892\,\mathrm{deg}^2$ eROSITA-DE mock footprint generated from the [Tinker et al. (2008)](../sources/tinker-2008.md) [Halo Mass Function](../concepts/halo-mass-function.md), calibrating a $\sim 13,000$-cluster sample ($\eta > 2.5 \times 10^{-2}\,\mathrm{ct\,s}^{-1}$, $0.05 < z < 1.6$) with DES+HSC weak lensing narrows $\sigma_8$ uncertainty from $0.052$ to $0.017$ in $\nu$-$w$CDM, with further gains projected for [Euclid](../entities/euclid.md) ($1.3\%$ WL systematic floor) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) ($1.5\%$ WL systematic floor).[^grandis-2019]
- **DES Y3 eRASS1 Sample & Signal-to-Noise (`grandis-2024`):** Within the $4,143\,\mathrm{deg}^2$ [DES Year 3](../entities/des-y3.md) footprint, 2,201 eRASS1 cosmology clusters ($\mathtt{EXT\_LIKE} > 6$, $\mathtt{DET\_LIKE} > 12$, $0.1 < z < 0.8$, median $\bar{z} \approx 0.32$, median $\bar{M}_{500c} \approx 1.5 \times 10^{14}\,h^{-1}M_\odot$) yield a raw weak-lensing signal-to-noise ratio of $92$, or $65$ after radial scale cuts.[^grandis-2024]
- **Calibrated X-ray Count Rate–Mass Scaling Relation (`grandis-2024`):** At pivot mass $M_0 = 3 \times 10^{14}\,h^{-1}M_\odot$ and pivot redshift $z_0 = 0.35$ in the $0.2\text{--}2.3\,\mathrm{keV}$ band, DES Y3 weak lensing constrains the count rate–mass amplitude $\ln A_\mathrm{X}$ to $\sim 4.5\%$ statistical precision, with mass slope $B_\mathrm{X} = 1.48 \pm 0.08$ and redshift evolution $C_\mathrm{X} = 0.82 \pm 0.28$.[^grandis-2024]
- **Cosmological Constraints (`ghirardini-2024`):** Applying the weak-lensing mass calibration from 2,588 overlapping clusters (dominated by DES Y3 alongside KiDS and HSC-Y3) to the 5,259-cluster eRASS1 cosmology sample (optically confirmed over $12,791\,\mathrm{deg}^2$ of [DESI](../entities/desi.md) Legacy Survey DR10-South with **eROMaPPer** (`entities/erompper`, candidate), $\sim 94\%$ purity) yields flat $\Lambda$CDM parameters $\Omega_\mathrm{m} = 0.29^{+0.01}_{-0.02}$, $\sigma_8 = 0.88 \pm 0.02$, and $S_8 = \sigma_8 (\Omega_\mathrm{m}/0.3)^{0.5} = 0.86 \pm 0.01$, consistent with [Planck](../entities/planck.md) CMB constraints, as well as $\sum m_\nu < 0.43\,\mathrm{eV}$ ($95\%$ CL) from eRASS1 alone and $\sum m_\nu < 0.11\,\mathrm{eV}$ when combined with Planck 2020 chains.[^ghirardini-2024]
- **Cross-Survey Consistency (`kleinebreil-2025`):** Using [KiDS](../entities/kids.md) (KiDS-1000) shear measurements in 8 geometric radial bins ($500\,\mathrm{kpc}$ to $2.5\,\mathrm{Mpc}$), independent weak-lensing mass calibration agrees statistically with [DES Year 3](../entities/des-y3.md) and [HSC-Y3](../entities/hsc-y3.md) across shared sky footprints.[^kleinebreil-2025]

## Tradeoffs / Physical Mechanism

- **Hydrodynamical, Miscentering, and Photo-$z$ Systematics:** Translating the fitted weak-lensing mass $M_\mathrm{WL}$ to true halo mass $M_{500c}$ requires calibrating against $\mathcal{O}(1000)$ synthetic shear realizations combining [IllustrisTNG](../entities/illustristng.md) (TNG300) hydrodynamical surface mass density maps, [Magneticum Pathfinder](../entities/magneticum.md) X-ray [Miscentering](../concepts/miscentering.md) offsets, and DES Y3 source/noise properties.[^grandis-2024] [Baryonic Feedback](../concepts/baryonic-feedback.md) and hydrodynamical modeling uncertainties set a $\sim 2\%$ systematic floor at low lens redshifts ($z < 0.6$), whereas DES [Photometric Redshifts](../concepts/photometric-redshifts.md) calibration uncertainties dominate at $z > 0.6$.[^grandis-2024]
- **Cluster Member Contamination & Obscuration:** Retaining cosmic-shear-calibrated tomographic bins avoids breaking `METACALIBRATION` and photo-$z$ calibrations, requiring empirical calibration of cluster member contamination via radial source number density profiles and [DNF](../entities/dnf.md)/[BPZ](../entities/bpz.md) estimators in DES Y3, and via radial density profiles plus [GalSim](../entities/galsim.md) image-injection obscuration corrections ($5\text{--}12\%$ detection drop at $R = 1\,\mathrm{Mpc}$) in KiDS-1000 when $\Delta z \lesssim 0.2$ between cluster and tomographic bin boundary.[^grandis-2024][^kleinebreil-2025]
- **Selection Function & Residual Contamination:** X-ray selection in eRASS1 ($\approx 94\%$ purity) leaves $\sim 6\%$ residual AGN/false-detection contamination that must be forward-modeled with a statistical mixture model alongside end-to-end eROSITA sky simulations and correlated large-scale structure biases.[^ghirardini-2024][^grandis-2024]
- **Distance–Amplitude Degeneracy:** In dark energy extensions ($\nu$-$w$CDM), precision on $w$ from weak-lensing-calibrated cluster counts remains limited by a degeneracy between observable–mass scaling parameters and the luminosity distance–redshift relation, motivating joint analysis with BAO and CMB priors.[^grandis-2019]

## Related

- [DES Year 3](../entities/des-y3.md) — optical weak-lensing survey providing shapes (`METACALIBRATION`) and photo-$z$ (`SOM-PZ`, `DNF`, `BPZ`) over $4,143\,\mathrm{deg}^2$
- [SRG/eROSITA](../entities/erosita.md) — X-ray all-sky survey supplying the 5,259–5,263 cluster eRASS1 cosmology sample
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — framework linking X-ray count-rate observables to weak-lensing halo masses
- [Multiwavelength Calibration Calibrates eROSITA](../relationships/multiwavelength-calibration-calibrates-erosita.md) — broader multi-survey weak-lensing calibration context for eROSITA
- [DES Y3 vs HSC Y3](../relationships/des-y3-vs-hsc-y3.md) — Stage-III weak-lensing survey comparison
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological inference from cluster abundances and mass calibration
- [S8 Tension](../concepts/s8-tension.md) — cosmological $\sigma_8$/$S_8$ consistency between eRASS1+DES Y3 and CMB measurements

## Source History

- [grandis-2019](../sources/grandis-2019.md) — forecast quantifying the cosmological gain from DES+HSC weak-lensing mass calibration of eROSITA cluster counts and identifying the distance–amplitude degeneracy
- [grandis-2024](../sources/grandis-2024.md) — primary DES Y3 weak-lensing mass calibration of 2,201 eRASS1 clusters establishing the $0.2\text{--}2.3\,\mathrm{keV}$ count rate–mass relation and simulation-based systematic error budget
- [ghirardini-2024](../sources/ghirardini-2024.md) — eRASS1 western Galactic hemisphere cluster abundance cosmology combining DES Y3, KiDS, and HSC-Y3 weak-lensing calibration over 2,588 clusters
- [kleinebreil-2025](../sources/kleinebreil-2025.md) — KiDS-1000 weak-lensing calibration of eRASS1 clusters and cross-survey consistency checks against DES Y3 and HSC-Y3

[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. Ghirardini, V. et al. 2024.
[^grandis-2019]: Impact of weak lensing mass calibration on eROSITA galaxy cluster cosmological studies - a forecast. Grandis, S. et al. 2019.
[^grandis-2024]: The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters. Grandis, S. et al. 2024.
[^kleinebreil-2025]: The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3. Kleinebreil, F. et al. 2025.
