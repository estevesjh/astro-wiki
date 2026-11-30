---
type: Relationship
title: "Brightest Cluster Galaxies vs. Intracluster Light"
description: "Compares Brightest Cluster Galaxies (BCGs) and Intracluster Light (ICL) across their spatial boundary, mass-growth history, and utility as cluster halo mass proxies."
tags: ["relationship", "compares"]
relation: "compares"
between: ["concepts/brightest-cluster-galaxy", "concepts/intracluster-light"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "golden-marx-2022"
    resource: "../sources/golden-marx-2022.md"
    title: "The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies"
    author: "human:golden-marx-jesse-b"
    last_modified: 2022-01-01T00:00:00Z
  - id: "golden-marx-2025"
    resource: "../sources/golden-marx-2025.md"
    title: "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap"
    author: "human:golden-marx-jesse-b"
    last_modified: 2025-01-01T00:00:00Z
  - id: "kwiecien-2025"
    resource: "../sources/kwiecien-2025.md"
    title: "Improving galaxy cluster selection with the outskirt stellar mass of galaxies"
    author: "human:kwiecien-matthew"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sampaio-santos-2021"
    resource: "../sources/sampaio-santos-2021.md"
    title: "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?"
    author: "human:sampaio-santos-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "zhang-2019a"
    resource: "../sources/zhang-2019a.md"
    title: "Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
  - id: "zhang-2026b"
    resource: "../sources/zhang-2026b.md"
    title: "A Splashback-like Feature of Central Galaxies in Galaxy Clusters"
    author: "human:zhang-yuanyuan"
    last_modified: 2026-01-01T00:00:00Z
---

# Brightest Cluster Galaxies vs. Intracluster Light

## Summary

[Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md)—often referred to as central galaxies (CGs)—and [Intracluster Light (ICL)](../concepts/intracluster-light.md) form a coupled stellar system at the centers of galaxy clusters whose observational separation is inherently ambiguous.[^golden-marx-2025][^sampaio-santos-2021][^zhang-2019a] Rather than relying solely on parametric light-profile decompositions, optical studies in the [Dark Energy Survey (DES)](../entities/des.md) frequently analyze the combined CG+ICL distribution and separate the two regimes using fixed physical radial apertures or a physically motivated transition feature in the radial surface-brightness gradient.[^zhang-2026b][^golden-marx-2025][^zhang-2019a]

Across stacked imaging, hierarchical Bayesian scaling analyses, and [weak gravitational lensing](../concepts/weak-lensing-deltasigma.md), the BCG core and the diffuse ICL exhibit distinct radial behavior, evolutionary growth, and halo-mass sensitivity.[^zhang-2026b][^golden-marx-2025][^golden-marx-2022][^sampaio-santos-2021] While the inner BCG core ($<30\text{--}50\,\mathrm{kpc}$) shows little stellar mass growth at fixed halo mass over $0.03 \le z \le 0.60$ and weak mass dependence at small radii, the transition zone ($30\text{--}80\,\mathrm{kpc}$) and outer ICL ($>50\text{--}100\,\mathrm{kpc}$) record late-time hierarchical accretion, scale tightly with total cluster mass $M_{\mathrm{200m}}$, and trace the outer cluster matter distribution in observations.[^zhang-2026b][^golden-marx-2025][^kwiecien-2025][^golden-marx-2022][^sampaio-santos-2021][^zhang-2019a]

## Key Differences

| Property | Brightest Cluster Galaxy (BCG / CG) | Transition & Intracluster Light (ICL) |
|---|---|---|
| **Typical Radial Domain** | Inner core, commonly operationalized as $0\text{--}30\,\mathrm{kpc}$ or $<50\,\mathrm{kpc}$, bounded by a surface-brightness slope dip at $40\text{--}60\,\mathrm{kpc}$[^zhang-2026b][^golden-marx-2025][^golden-marx-2022] | Transition zone ($30\text{--}80\,\mathrm{kpc}$) and outer diffuse envelope ($>80\,\mathrm{kpc}$ or $[50,100]\,\mathrm{kpc}$ out to $\ge 1\,\mathrm{Mpc}$)[^golden-marx-2025][^kwiecien-2025][^zhang-2019a] |
| **Radial Slope & Physical Boundary** | Steep inner surface-brightness profile inside the $40\text{--}60\,\mathrm{kpc}$ logarithmic slope minimum; PSF alters slopes only within $\sim 20\,\mathrm{kpc}$[^zhang-2026b] | Onset of the actively accreting diffuse envelope beyond the $40\text{--}60\,\mathrm{kpc}$ splashback-like dip, exhibiting shells and accretion streaks in [IllustrisTNG](../entities/illustristng.md)[^zhang-2026b] |
| **Late-Time Mass Growth ($0.03 \le z \le 0.60$)** | Stellar mass within $50\,\mathrm{kpc}$ does not grow in overlapping $14.4 < \log_{10}(M_{\mathrm{halo}}/(M_\odot/h)) < 14.7$ halos[^golden-marx-2022] | Late-time hierarchical mergers deposit stripped stellar mass beyond $50\,\mathrm{kpc}$ into the transition zone and ICL, correlating with the magnitude gap $\mathrm{M14}$[^golden-marx-2025][^golden-marx-2022] |
| **Halo Mass Sensitivity & Scatter** | Inner core surface brightness remains similar across richness bins; SMHM scatter is reduced when incorporating $\mathrm{M14}$[^golden-marx-2025][^golden-marx-2022][^sampaio-santos-2021] | $30\text{--}80\,\mathrm{kpc}$ light shows the strongest halo-mass correlation across radial bins; outer diffuse light and $[50,100]\,\mathrm{kpc}$ $M_{\mathrm{out}}$ scale tightly with $M_{\mathrm{200m}}$ with low scatter[^golden-marx-2025][^kwiecien-2025][^sampaio-santos-2021] |
| **Color & Matter-Tracing Behavior** | Central galaxy dominates the inner profile where [IllustrisTNG](../entities/illustristng.md) diffuse light is more centrally concentrated than total cluster matter[^sampaio-santos-2021] | Overall color matches cluster red-sequence galaxies but becomes bluer with radius; $R_{\mathrm{200m}}$-scaled profile is self-similar and matches observational matter profiles from $100\,\mathrm{kpc}$ to $1\,\mathrm{Mpc}$[^sampaio-santos-2021][^zhang-2019a] |

## Evidence

- **Splashback-like CG–ICL Boundary:** Stacking over 4,000 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda \ge 20$, $0.2 \le z \le 0.5$) on [DES Year 6](../entities/des-y6.md) $r$, $i$, and $z$ imaging reveals a local minimum in the logarithmic surface-brightness slope $g(r)$ at $40\text{--}60\,\mathrm{kpc}$ ($42\text{--}52\,\mathrm{kpc}$ across redshift bins with no significant redshift evolution, and $40\text{--}70\,\mathrm{kpc}$ across richness bins with a $3.1\sigma$ richness trend under a $5\,\mathrm{kpc}$ uncertainty floor, dropping to $1.5\sigma$ under a $10\,\mathrm{kpc}$ floor).[^zhang-2026b]
- **Aperture Partition & Transition Region Dominance:** Across 2,800 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.20 < z < 0.60$) in [DES Year 6](../entities/des-y6.md) co-added imaging, partitioning the system into the BCG core ($0\text{--}30\,\mathrm{kpc}$), transition region ($30\text{--}80\,\mathrm{kpc}$), and outer ICL ($>80\,\mathrm{kpc}$) shows that the $30\text{--}80\,\mathrm{kpc}$ transition region correlates most strongly with halo mass and correlates significantly with the magnitude gap $\mathrm{M14}$ comparably to the BCG core, alongside a strong positive stacked correlation between $\mathrm{M14}$ and ICL fraction.[^golden-marx-2025]
- **Stalled Core Growth vs. Outer ICL Deposition:** In a joint sample of 2,323 [SDSS](../entities/sdss.md) and [DES Year 3](../entities/des-y3.md) clusters over $0.03 \le z \le 0.60$ ($\log_{10}(M_{\mathrm{halo}}/(M_\odot/h)) \ge 14.0$), BCG stellar mass within $50\,\mathrm{kpc}$ shows no growth across redshift in the overlapping halo-mass range $14.4 < \log_{10}(M_{\mathrm{halo}}/(M_\odot/h)) < 14.7$, whereas the SMHM slope ($\beta$), $\mathrm{M14}$ stretch ($\gamma$), and offset ($\alpha$) evolve significantly—implying late-time merger mass is deposited beyond $50\,\mathrm{kpc}$ into the ICL.[^golden-marx-2022]
- **Large-Scale Detection, Self-Similarity, and Total Luminosity:** Stacking $\sim 280$ [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($0.2 < z < 0.3$, mean mass $2.50 \times 10^{14}\,\mathrm{M_\odot}$) in [DES Year 3](../entities/des-y3.md) exposures detects diffuse light out to at least $1\,\mathrm{Mpc}$ at $\sim 30\,\mathrm{mag\,arcsec^{-2}}$, finding that combined CG+ICL accounts for $44\% \pm 17\%$ of total cluster stellar luminosity within $1\,\mathrm{Mpc}$ and closely traces a theoretical cluster mass profile from $100\,\mathrm{kpc}$ to $1\,\mathrm{Mpc}$ when scaled by $R_{\mathrm{200m}}$.[^zhang-2019a]
- **Mass Proxy Performance & Selection Bias Avoidance:** Using 528 [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($0.2 \le z \le 0.35$) and weak lensing, diffuse CG+ICL light at large radii scales tightly with $M_{\mathrm{200m}}$ and outperforms satellite stellar mass in [IllustrisTNG](../entities/illustristng.md) TNG300.[^sampaio-santos-2021] Independently, in $136\,\mathrm{deg}^2$ of overlapping [DES Year 3](../entities/des-y3.md) ($603$ [redMaPPer](../entities/redmapper.md) clusters) and [Hyper Suprime-Cam (HSC)](../entities/hsc.md) S16A ($608$ massive galaxies) data at $0.19 < z < 0.51$, outskirt stellar mass $M_{\mathrm{out}}$ within $[50,100]\,\mathrm{kpc}$ achieves halo-mass scatter comparable to [cluster richness](../concepts/cluster-richness.md) $\lambda$ without the $R \sim 1\,\mathrm{Mpc}$ [weak-lensing $\Delta\Sigma$](../concepts/weak-lensing-deltasigma.md) bump caused by $\lambda$-selection and [projection effects](../concepts/projection-effects.md).[^kwiecien-2025]

## Tradeoffs / Physical Mechanism

- **Co-Assembly via Dry Mergers:** Incorporating the $r$-band magnitude gap $\mathrm{M14}$ between the BCG ($<30\,\mathrm{kpc}$) and fourth-brightest member within $0.5\,R_{200,c}$ steepens the SMHM slope and lowers intrinsic scatter while correlating strongly with both the $30\text{--}80\,\mathrm{kpc}$ transition light and the ICL fraction, indicating that hierarchical mergers simultaneously assemble the BCG–ICL transition zone and diffuse ICL, with high $\mathrm{M14}$ plus high ICL fraction tracing dynamically relaxed clusters.[^golden-marx-2025][^golden-marx-2022]
- **Splashback-Like Accretion Transition:** In [IllustrisTNG](../entities/illustristng.md) (TNG50-1, TNG50-2, TNG50-3, TNG300-1), density bumps, shells, and accretion streaks appear in the diffuse stellar component at CG outskirts due to recent satellite disruption and accretion, supporting the interpretation of the $40\text{--}60\,\mathrm{kpc}$ slope dip as the physical outer edge of the CG and onset of the actively accreting ICL—analogous to a [splashback radius](../concepts/splashback-radius.md) for central stellar orbits.[^zhang-2026b]
- **Observation vs. Simulation Tensions:** Two tensions persist between DES observations and [IllustrisTNG](../entities/illustristng.md) TNG300: simulated clusters lack the observed redshift evolution in the BCG SMHM parameters ($\alpha$, $\beta$, $\gamma$),[^golden-marx-2022] and the simulated diffuse CG+ICL component is more centrally concentrated than the total cluster matter distribution, whereas DES stacked profiles match [weak-lensing](../concepts/weak-lensing-deltasigma.md) matter slopes.[^sampaio-santos-2021]
- **Aperture Choice vs. Measurement Tradeoffs:** Fixed physical apertures ($0\text{--}30\,\mathrm{kpc}$, $30\text{--}80\,\mathrm{kpc}$, $>80\,\mathrm{kpc}$, or $[50,100]\,\mathrm{kpc}$) avoid model-dependent decomposition ambiguity and isolate low-scatter halo-mass information in the outskirts,[^golden-marx-2025][^kwiecien-2025] while detecting the $40\text{--}60\,\mathrm{kpc}$ slope dip or mapping ICL to $1\,\mathrm{Mpc}$ at $\sim 30\,\mathrm{mag\,arcsec^{-2}}$ still requires stacking due to low surface brightness and [PSF](../concepts/psf-and-sensor-effects.md)/sky-subtraction systematics.[^zhang-2026b][^zhang-2019a]

## Related

- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Central galaxy core ($<30\text{--}50\,\mathrm{kpc}$) whose SMHM relation and merger history link directly to surrounding diffuse light
- [Intracluster Light](../concepts/intracluster-light.md) — Diffuse ex-situ stellar envelope beyond $40\text{--}60\,\mathrm{kpc}$ that traces late-time accretion and total cluster mass
- [Splashback Radius](../concepts/splashback-radius.md) — Halo boundary analogue for the $40\text{--}60\,\mathrm{kpc}$ surface-brightness slope dip separating the CG from the ICL
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Halo-mass calibration baseline against which BCG+ICL, $\mathrm{M14}$, and $[50,100]\,\mathrm{kpc}$ outskirt stellar mass $M_{\mathrm{out}}$ are evaluated
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Observational probe used to compare diffuse light against total matter profiles and to test [optical selection bias](../concepts/optical-selection-bias.md) in $M_{\mathrm{out}}$ vs. $\lambda$

## Source History

- [zhang-2026b](../sources/zhang-2026b.md) — Identifies the $40\text{--}60\,\mathrm{kpc}$ splashback-like dip in stacked DES CG+ICL surface-brightness slopes and links it via IllustrisTNG to the CG-to-ICL accretion transition.
- [golden-marx-2025](../sources/golden-marx-2025.md) — Partitions DES BCG+ICL into $0\text{--}30$, $30\text{--}80$, and $>80\,\mathrm{kpc}$ apertures, showing the $30\text{--}80\,\mathrm{kpc}$ transition zone dominates halo-mass correlation and links BCG $\mathrm{M14}$ growth to the ICL fraction.
- [kwiecien-2025](../sources/kwiecien-2025.md) — Demonstrates that $[50,100]\,\mathrm{kpc}$ outskirt stellar mass $M_{\mathrm{out}}$ tracing ex-situ/ICL light matches [redMaPPer](../entities/redmapper.md) $\lambda$ mass scatter while avoiding the $R \sim 1\,\mathrm{Mpc}$ $\Delta\Sigma$ selection bump.
- [golden-marx-2022](../sources/golden-marx-2022.md) — Establishes that BCG stellar mass within $50\,\mathrm{kpc}$ does not grow over $0.03 \le z \le 0.60$ at fixed halo mass, implying late-time mergers deposit stellar mass beyond $50\,\mathrm{kpc}$ into the ICL.
- [sampaio-santos-2021](../sources/sampaio-santos-2021.md) — Compares stacked DES CG+ICL profiles with weak lensing and IllustrisTNG TNG300, finding tight large-radius mass scaling alongside tension in central concentration.
- [zhang-2019a](../sources/zhang-2019a.md) — Detects DES ICL to $1\,\mathrm{Mpc}$ ($\sim 30\,\mathrm{mag\,arcsec^{-2}}$), measures a $44\% \pm 17\%$ CG+ICL stellar luminosity fraction, and separates CG and ICL via radial cuts.

[^golden-marx-2022]: The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies. human:golden-marx-jesse-b. 2022.
[^golden-marx-2025]: The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap. human:golden-marx-jesse-b. 2025.
[^kwiecien-2025]: Improving galaxy cluster selection with the outskirt stellar mass of galaxies. human:kwiecien-matthew. 2025.
[^sampaio-santos-2021]: Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?. human:sampaio-santos-h. 2021.
[^zhang-2019a]: Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25. human:zhang-y. 2019.
[^zhang-2026b]: A Splashback-like Feature of Central Galaxies in Galaxy Clusters. human:zhang-yuanyuan. 2026.
