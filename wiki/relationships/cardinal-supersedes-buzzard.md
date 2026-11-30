---
type: Relationship
title: "Cardinal Supersedes Buzzard for Optical Cluster Mocks"
description: "Cardinal supersedes the Buzzard mock galaxy catalogs by resolving small-scale clustering and redMaPPer cluster abundance deficits through orphan-augmented subhalo abundance matching, improved color assignment, Poisson photometric noise, and DES-Y3 empirical calibration."
tags: ["simulations", "mock-catalogs", "cluster-cosmology"]
relation: "supersedes"
between: ["entities/cardinal", "entities/buzzard"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
sources:
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "derose-2019b"
    resource: "../sources/derose-2019b.md"
    title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "to-2021a"
    resource: "../sources/to-2021a.md"
    title: "Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey"
    author: "human:to-chun-hao"
    last_modified: 2021-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
---

# Cardinal Supersedes Buzzard for Optical Cluster Mocks

## Summary

The [Cardinal](../entities/cardinal.md) mock galaxy catalogs are a direct successor to the [Buzzard](../entities/buzzard.md) synthetic sky catalogs, developed to support wide-field cosmological analyses for the [Dark Energy Survey (DES)](../entities/des.md), [DESI](../entities/desi.md), and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md).[^to-2024a] While [Buzzard](../entities/buzzard.md) enabled early end-to-end validation of [DES Year 1](../entities/des-y1.md) combined-probe [Cluster Cosmology](../concepts/cluster-cosmology.md) pipelines and the physical diagnosis of [Optical Selection Bias](../concepts/optical-selection-bias.md), Buzzard v2.0 suffered from suppressed galaxy clustering on scales $< 1\,h^{-1}\mathrm{Mpc}$ and a factor of 3–4 deficit in [redMaPPer](../entities/redmapper.md) cluster counts at fixed [Cluster Richness](../concepts/cluster-richness.md) $\lambda$.[^derose-2019b][^to-2021a][^wu-2022][^to-2024a]

[Cardinal](../entities/cardinal.md) resolves these deficits over a one-quarter-sky footprint reaching $z = 2.35$ and depth $m_r = 27$ by introducing an orphan-augmented **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) model, an improved environmentally dependent color assignment scheme, Poisson photometric noise, small-scale weak-lensing shear corrections, and a **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) afterburner calibrated on [DES Year 3](../entities/des-y3.md) photometry.[^to-2024a] These upgrades bring mock [redMaGiC](../entities/redmagic.md) lens galaxies and [redMaPPer](../entities/redmapper.md) cluster abundances into agreement with DES-Y3 observations and enable DES Year 6 ([DES Year 6](../entities/des-y6.md)) cluster-halo membership studies.[^to-2024a][^cao-2025]

## Key Differences

[Cardinal](../entities/cardinal.md) retains the multi-box lightcone strategy used in [Buzzard](../entities/buzzard.md) while overhauling the galaxy-halo connection, red-sequence color modeling, noise prescription, and small-scale lensing treatment to eliminate Buzzard's small-scale clustering and cluster richness deficits.[^derose-2019b][^to-2024a]

| Modeling Dimension | [Buzzard](../entities/buzzard.md) | [Cardinal](../entities/cardinal.md) |
|---|---|---|
| Footprint and depth | 18 catalogs of $1120\ \mathrm{deg}^2$ ($z \le 2.3$) for [DES Year 1](../entities/des-y1.md)[^derose-2019b] | One-quarter of the sky to $z = 2.35$ and $m_r = 27$ across three lightcone boxes (`L1`, `L2`, `L3`)[^to-2024a] |
| Galaxy-halo connection | `ADDGALS` luminosity tuning and density-rank SED assignment[^derose-2019b] | Extended **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) with semi-analytically tracked orphan subhalos and luminosity/mass-dependent scatter[^to-2024a] |
| Color and red-sequence modeling | `kcorrect` 5-template SEDs from [SDSS](../entities/sdss.md) VAGC with PRIMUS red-fraction reweighting[^derose-2019b] | Halo-size-normalized nonlinear color-distance model plus a [DES Year 3](../entities/des-y3.md)-calibrated **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) afterburner overcoming `kcorrect` red-sequence biases[^to-2024a] |
| Photometric noise | Gaussian flux errors from DES Y1 MOF $10\sigma$ limiting magnitude maps[^derose-2019b] | Poisson photometric noise[^to-2024a] |
| Small-scale lensing | `calclens` ray-tracing at $0.42\ \mathrm{arcmin}$ resolution[^derose-2019b] | Empirical correction to small-scale weak-lensing shears below ray-tracing resolution[^to-2024a] |
| [redMaPPer](../entities/redmapper.md) cluster abundance | Factor of 3–4 lower than DES-Y1 at fixed $\lambda$ (richnesses roughly a factor of two too low)[^to-2024a] | Brought into agreement with DES-Y3 observations[^to-2024a] |

## Evidence

- **Baseline Buzzard capabilities and validation:** [Buzzard](../entities/buzzard.md) provided 18 $\Lambda$CDM catalogs averaging $820$ million galaxies over $1120\ \mathrm{deg}^2$ each, resolving halos above $\sim 5 \times 10^{12}\,h^{-1}\,M_\odot$ at $z \le 0.32$ and $10^{13}\,h^{-1}\,M_\odot$ at $z \sim 2$, and plausibly reproducing DES-Y1 shear, [redMaGiC](../entities/redmagic.md), and [redMaPPer](../entities/redmapper.md) observables.[^derose-2019b]
- **Use of Buzzard for cluster systematics and combined probes:** Across `Buzzard v1.9.2`, `v1.9.2+2`, and `v1.9.8` ($1321\,\mathrm{deg}^2$ DES-Y1-like footprints), combined-probe [Cluster Cosmology](../concepts/cluster-cosmology.md) recovered $\Omega_{\rm m}$ and $\sigma_8$ within DES-Y1 statistical precision after modeling a large-scale [redMaPPer](../entities/redmapper.md) selection bias linked to [Projection Effects](../concepts/projection-effects.md) ($\mathrm{S}_z$) and halo alignment ($\mathbf{cosi} > 0.5$).[^to-2021a] Using [redMaPPer](../entities/redmapper.md) v6.4.22 on Buzzard, stacked weak-lensing analyses showed that correlated [Projection Effects](../concepts/projection-effects.md) within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the line of sight—rather than halo orientation or concentration—drive a $10\text{--}20\%$ bias in $\Sigma(r_p)$ around $r_p \approx 1\,\mathrm{pMpc}$ and a $20\text{--}60\%$ bias in [Weak Lensing $\Delta\Sigma$](../concepts/weak-lensing-deltasigma.md) at $r_p > 10\,\mathrm{pMpc}$.[^wu-2022]
- **Quantitative deficits in Buzzard v2.0:** Direct comparison against observations revealed that galaxy clustering in Buzzard at $< 1\,h^{-1}\mathrm{Mpc}$ is up to $50\%$ lower than [SDSS](../entities/sdss.md) measurements, producing cluster richnesses roughly a factor of two too low and a factor of 3–4 deficit in [redMaPPer](../entities/redmapper.md) cluster counts at fixed $\lambda$ relative to [DES Year 1](../entities/des-y1.md).[^to-2024a]
- **Empirical reconciliation in Cardinal:** By fitting projected galaxy clustering ($w_{\rm gg}$) and group–galaxy cross-correlations ($w_{\rm cg}$) across three volume-limited [SDSS](../entities/sdss.md) DR7 samples alongside color-dependent clustering in three luminosity bins and [DES Year 3](../entities/des-y3.md) photometry, [Cardinal](../entities/cardinal.md) matches observed DES-Y3 [redMaGiC](../entities/redmagic.md) galaxy and [redMaPPer](../entities/redmapper.md) cluster abundances.[^to-2024a]
- **Extension to DES-Y6 cluster-halo association studies:** Configured with [DES Year 6](../entities/des-y6.md) photometric noise and survey masks, [Cardinal](../entities/cardinal.md) has superseded [Buzzard](../entities/buzzard.md) as the testbed for quantifying [redMaPPer](../entities/redmapper.md) cluster-halo membership against [Rockstar](../entities/rockstar.md) halos ($M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}M_\odot$), finding that the top-ranked halo contributes a median $92\%$ of richness for $\lambda > 60$ at $z \in [0.2, 0.35)$ ($100\%$ clean with $f_{\mathrm{h,top}} \geq 50\%$) versus $67\%$ for $\lambda \in [20, 30)$ ($73\%$ clean), dropping at $z \in [0.5, 0.65)$ to $74\%$ for $\lambda > 60$ and $26\%$ for $\lambda \in [20, 30)$ ($\approx 20\%$ clean).[^cao-2025]

## Tradeoffs / Physical Mechanism

- **Subhalo disruption and small-scale galaxy deficiency:** [Buzzard](../entities/buzzard.md) lacked small-scale satellite galaxies inside massive halos, suppressing clustering below $1\,h^{-1}\mathrm{Mpc}$ and underestimating [Cluster Richness](../concepts/cluster-richness.md).[^to-2024a] Tracking semi-analytical orphan subhalos within an extended **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) framework restores small-scale halo occupation while constraining scatter jointly with $w_{\rm gg}$ and $w_{\rm cg}$.[^to-2024a]
- **Red-sequence color fidelity vs. template bias:** Relying purely on `kcorrect` SED templates from low-redshift [SDSS](../entities/sdss.md) spectra introduced red-sequence color biases that distorted color-selected [redMaGiC](../entities/redmagic.md) and [redMaPPer](../entities/redmapper.md) samples.[^derose-2019b][^to-2024a] [Cardinal](../entities/cardinal.md) mitigates this through halo-size-normalized environmental color assignment, a low-mass central color parameter, and a DES-Y3 **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) afterburner, trading purely forward template assignment for empirical survey-matched color calibration.[^to-2024a]
- **Simulation mass-resolution limits:** Even in [Cardinal](../entities/cardinal.md), finite dark matter halo mass resolution leaves an average of $19\%$ of [redMaPPer](../entities/redmapper.md) richness at $z = 0.3$ (and $\approx 40\%$ for $z \geq 0.5$, $\lambda < 60$) hosted in unresolved halos below $M_{\mathrm{vir}} > 6 \times 10^{12}\,h^{-1}M_\odot$.[^cao-2025]

## Related

- [Cardinal](../entities/cardinal.md) — successor simulation suite built for DES, DESI, and Rubin/LSST
- [Buzzard](../entities/buzzard.md) — predecessor DES synthetic sky catalog suite
- [redMaPPer](../entities/redmapper.md) — optical cluster finder whose richness and abundance deficits in Buzzard motivated Cardinal
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — systematic bias studied in Buzzard and calibrated across realistic mock catalogs
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight interloper contamination quantified in both Buzzard and Cardinal
- [Miscentering](../concepts/miscentering.md) — cluster-halo center offset systematic quantified in Cardinal DES-Y6 mocks
- [Optical Selection Bias Validates on Buzzard](../relationships/optical-selection-bias-validates-on-buzzard.md) — earlier validation studies conducted on Buzzard prior to Cardinal

## Source History

- [derose-2019b](../sources/derose-2019b.md) — introduced the 18-catalog Buzzard suite for DES Y1 using `ADDGALS`, `kcorrect`, and `calclens`
- [to-2021a](../sources/to-2021a.md) — validated combined-probe cluster cosmology across three Buzzard variants and identified large-scale redMaPPer selection bias
- [wu-2022](../sources/wu-2022.md) — used Buzzard DES-Y1/Y3 mocks to show correlated projection effects within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ drive optical weak-lensing selection bias
- [to-2024a](../sources/to-2024a.md) — introduced Cardinal to fix Buzzard's $< 1\,h^{-1}\mathrm{Mpc}$ clustering deficit and factor of 3–4 redMaPPer cluster underabundance
- [cao-2025](../sources/cao-2025.md) — used Cardinal DES-Y6 mocks to measure cluster-halo membership fractions, projection effects, completeness, and miscentering

[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Cao, Shulei. 2025.
[^derose-2019b]: The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs. DeRose, Joseph. 2019.
[^to-2021a]: Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey. To, Chun-Hao. 2021.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. To, Chun-Hao. 2024.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
