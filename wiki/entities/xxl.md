---
type: Entity
title: "XXL Survey"
description: "An XMM-Newton X-ray galaxy group and cluster survey whose 25 deg^2 northern field (XXL-N) provides spectroscopically confirmed C1 and C2 cluster samples for weak-lensing mass calibration, scaling relations, and baryon-budget studies."
tags: ["survey", "x-ray-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:25:38Z }
sources:
  - id: "akino-2022"
    resource: "../sources/akino-2022.md"
    title: "HSC-XXL: Baryon budget of the 136 XXL groups and clusters"
    author: "human:akino-daichi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "huang-2020"
    resource: "../sources/huang-2020.md"
    title: "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey"
    author: "human:huang-n"
    last_modified: 2020-01-01T00:00:00Z
  - id: "umetsu-2020b"
    resource: "../sources/umetsu-2020b.md"
    title: "Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data"
    author: "human:umetsu-keiichi"
    last_modified: 2020-01-01T00:00:00Z
---

# XXL Survey

## Overview
The XXL Survey is an [XMM-Newton](../entities/xmm-newton.md) X-ray survey of galaxy groups and clusters spanning group-to-cluster mass scales ($M_{500} \sim 10^{13}$–$10^{15}\,M_\odot$) out to $z \sim 1$.[^akino-2022][^umetsu-2020b] Its second data release (DR2) in the $25\,\mathrm{deg}^2$ northern field (XXL-N) supplies a sample of 136 spectroscopically confirmed X-ray-selected systems—divided into 83 C1 and 53 C2 groups and clusters over $0.031 \le z \le 1.033$—with [XMM-Newton](../entities/xmm-newton.md) soft-band X-ray luminosities, gas masses, and X-ray temperatures ($0.6 \le T_\mathrm{X}/\mathrm{keV} \le 6.0$ for a 105-cluster subset).[^akino-2022][^umetsu-2020b]

Overlapping wide-field optical imaging from the [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Subaru Strategic Program (covering $21.4\,\mathrm{deg}^2$ in first-year data and $25\,\mathrm{deg}^2$ with HSC-SSP) and earlier [CFHTLenS](../entities/cfhtlens.md) observations in DR1 has made XXL a benchmark sample for weak-lensing mass calibration and multiwavelength cluster astrophysics.[^akino-2022][^umetsu-2020b] The XXL catalog is also used as an external X-ray reference for cross-checking Sunyaev-Zel'dovich-selected cluster masses from millimeter-wave surveys such as [SPTpol](../entities/sptpol.md).[^huang-2020]

## Key Facts
- **Subtype:** survey[^huang-2020]
- **Domain:** X-ray galaxy groups and clusters[^akino-2022][^umetsu-2020b]
- **Key Specifications:** Based on [XMM-Newton](../entities/xmm-newton.md) X-ray observations; the XXL-N field covers $25\,\mathrm{deg}^2$ ($21.4\,\mathrm{deg}^2$ overlap with first-year [HSC](../entities/hsc.md) data within $R_{\mathrm{min}} = 0.3\,h^{-1}\,\mathrm{Mpc}$).[^akino-2022][^umetsu-2020b] The DR2 spectroscopic sample contains 136 systems (83 C1 at $0.044 \le z \le 1.002$ and 53 C2 at $0.031 \le z \le 1.033$), with overall median redshift $z_{\mathrm{med}} = 0.30$ and mean redshift $\langle z_c \rangle = 0.38$ ($0.34$ for C1, $0.45$ for C2).[^akino-2022][^umetsu-2020b] The systems span weak-lensing masses $M_{500}^{\mathrm{WL}} \sim 10^{13}$–$6 \times 10^{14}\,M_\odot$ (reaching $10^{15}\,M_\odot$ within upper uncertainties) and X-ray temperatures $0.6 \le T_\mathrm{X}/\mathrm{keV} \le 6.0$ (median $T_\mathrm{X} = 1.9\,\mathrm{keV}$ across 105 systems).[^akino-2022][^umetsu-2020b]

## Relevance
Because XXL extends X-ray cluster selection down to the galaxy group regime ($M_{500} \sim 10^{13}\,M_\odot$), combining its [XMM-Newton](../entities/xmm-newton.md) observables with [HSC](../entities/hsc.md) weak-lensing measurements enables unified tests of cluster structure, scaling relations, and baryon physics across nearly two orders of magnitude in halo mass.[^akino-2022][^umetsu-2020b] In HSC-XXL analyses, stacked and individual [weak-lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) ($\Delta\Sigma$) profiles constrain the concentration–mass ($c_{200}$–$M_{200}$) relation in agreement with dark-matter-only $\Lambda$CDM expectations ($c_{200} = 3.5 \pm 0.9$ at $M_{200} = (8.7 \pm 0.8) \times 10^{13}\,h^{-1}\,M_\odot$) and yield a steeper $T_\mathrm{X}$–$M_{500}$ trend than earlier XXL DR1 [CFHTLenS](../entities/cfhtlens.md) results, implying a higher gas mass fraction and lower [hydrostatic mass bias](../concepts/hydrostatic-mass-bias.md).[^umetsu-2020b]

Self-consistently evaluating [XMM-Newton](../entities/xmm-newton.md) gas masses and [HSC](../entities/hsc.md)/[SDSS](../entities/sdss.md) stellar masses within weak-lensing overdensity radii $r_{500}^{\mathrm{WL}}$ across the 136 XXL DR2 systems further shows a steep gas mass–total mass slope ($\beta = 1.29_{-0.10}^{+0.16}$) and a total baryon fraction rising from roughly half the cosmic value $\Omega_b/\Omega_m$ at $10^{13}\,M_\odot$ to unity at $10^{15}\,M_\odot$, demonstrating that galaxy groups behave as open-box systems.[^akino-2022] Beyond X-ray and optical joint studies, XXL catalogs serve as overlapping cross-check references for millimeter-wave Sunyaev-Zel'dovich mass estimates in the [SPTpol](../entities/sptpol.md) 100-square-degree survey.[^huang-2020]

## Related
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing soft-band luminosities, gas masses, and temperatures for XXL clusters and groups[^akino-2022][^umetsu-2020b]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — wide-field optical survey overlapping XXL-N ($21.4$–$25\,\mathrm{deg}^2$) for weak-lensing mass calibration and stellar mass measurements[^akino-2022][^umetsu-2020b]
- [CFHTLenS](../entities/cfhtlens.md) — optical weak-lensing survey used in earlier XXL DR1 mass-calibration analyses[^umetsu-2020b]
- [SDSS](../entities/sdss.md) — optical photometry combined with HSC-SSP for XXL DR2 stellar mass measurements[^akino-2022]
- [SPTpol](../entities/sptpol.md) — SZ cluster survey whose 100-square-degree catalog cross-checks $M_{500}$ mass estimates against overlapping XXL clusters[^huang-2020]
- [Planck Collaboration](../entities/planck.md) — SZ cluster catalog used alongside XXL for mass cross-checks in SPTpol[^huang-2020]
- [Weak-Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — $\Delta\Sigma$ observable modeled with an **NFW Profile** (`concepts/nfw-profile`, candidate) to calibrate XXL cluster masses and concentrations[^umetsu-2020b]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — X-ray mass bias constrained through HSC weak-lensing calibration of the XXL $T_\mathrm{X}$–$M_{500}$ relation[^umetsu-2020b]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint Bayesian modeling of X-ray, weak-lensing, and optical stellar observables in XXL[^akino-2022][^umetsu-2020b]

## Source History
- [akino-2022](../sources/akino-2022.md) — performed a joint Bayesian multivariate scaling-relation and baryon-budget analysis of 136 XXL DR2 groups and clusters combining HSC-SSP weak-lensing masses, XMM-Newton gas masses, and HSC/SDSS stellar masses[^akino-2022]
- [huang-2020](../sources/huang-2020.md) — cross-checked SPTpol 100-square-degree Sunyaev-Zel'dovich cluster $M_{500}$ mass estimates against overlapping XXL Survey clusters[^huang-2020]
- [umetsu-2020b](../sources/umetsu-2020b.md) — measured HSC first-year weak-lensing masses and concentrations for 136 XXL-N DR2 systems, constraining the $c_{200}$–$M_{200}$ and $T_\mathrm{X}$–$M_{500}$ scaling relations[^umetsu-2020b]

[^akino-2022]: HSC-XXL: Baryon budget of the 136 XXL groups and clusters. human:akino-daichi. 2022.
[^huang-2020]: Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey. human:huang-n. 2020.
[^umetsu-2020b]: Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data. human:umetsu-keiichi. 2020.
