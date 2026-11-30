---
type: Entity
title: "WiggleZ Dark Energy Survey"
description: "A wide-area spectroscopic survey of UV-selected emission-line galaxies over 0.2 < z < 1 used for baryon acoustic oscillation distance measurements and clustering-redshift calibration."
tags: ["survey", "large-scale-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:29:55Z }
sources:
  - id: "beutler-2011"
    resource: "../sources/beutler-2011.md"
    title: "The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant"
    author: "human:beutler-florian"
    last_modified: 2011-01-01T00:00:00Z
  - id: "hikage-2013"
    resource: "../sources/hikage-2013.md"
    title: "Where are the Luminous Red Galaxies (LRGs)? Using correlation measurements and lensing to relate LRGs to dark matter halos"
    author: "human:chiaki-hikage"
    last_modified: 2013-01-01T00:00:00Z
  - id: "hildebrandt-2020"
    resource: "../sources/hildebrandt-2020.md"
    title: "KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data"
    author: "human:hildebrandt-h"
    last_modified: 2020-01-01T00:00:00Z
  - id: "hildebrandt-2021"
    resource: "../sources/hildebrandt-2021.md"
    title: "KiDS-1000 catalogue: Redshift distributions and their calibration"
    author: "human:hildebrandt-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hinshaw-2013"
    resource: "../sources/hinshaw-2013.md"
    title: "Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results"
    author: "human:hinshaw-g"
    last_modified: 2013-01-01T00:00:00Z
  - id: "kazin-2014"
    resource: "../sources/kazin-2014.md"
    title: "The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature"
    author: "human:kazin-eyal-a"
    last_modified: 2014-01-01T00:00:00Z
  - id: "ross-2015"
    resource: "../sources/ross-2015.md"
    title: "The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15"
    author: "human:ross-ashley-j"
    last_modified: 2015-01-01T00:00:00Z
---

# WiggleZ Dark Energy Survey

## Overview
The WiggleZ Dark Energy Survey is a wide-area spectroscopic galaxy redshift survey targeting UV-selected emission-line galaxies across six equatorial regions (9-hr, 11-hr, 15-hr, 22-hr, 1-hr, and 3-hr) over the redshift range $0.2 < z < 1$, with a final clustering sample of $158{,}741$ galaxies.[^kazin-2014] For [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) distance-scale analyses, the sample is divided into three overlapping redshift bins ($0.2 < z < 0.6$, $0.4 < z < 0.8$, and $0.6 < z < 1.0$) with effective redshifts $z_{\rm eff} = 0.44$, $0.60$, and $0.73$.[^kazin-2014][^hinshaw-2013]

In addition to constraining the cosmic expansion history at intermediate redshifts through BAO measurements, WiggleZ serves as a wide-area spectroscopic reference dataset for calibrating [Photometric Redshifts](../concepts/photometric-redshifts.md) via clustering redshifts in weak-lensing surveys such as [KiDS](../entities/kids.md).[^hildebrandt-2020][^hildebrandt-2021]

## Key Facts
- **Subtype:** survey
- **Domain:** Large-scale structure, [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md), and spectroscopic redshift calibration[^kazin-2014][^hildebrandt-2021]
- **Key Specifications:** Final BAO sample of $158{,}741$ UV-selected emission-line galaxies across six equatorial regions (9-hr, 11-hr, 15-hr, 22-hr, 1-hr, and 3-hr) over $0.2 < z < 1$, analyzed in three overlapping bins ($0.2 < z < 0.6$, $0.4 < z < 0.8$, $0.6 < z < 1.0$) at $z_{\rm eff} = 0.44$, $0.60$, and $0.73$[^kazin-2014][^hinshaw-2013]
- **BAO Precision:** Density-field reconstruction sharpens the acoustic feature to yield model-independent distance constraints with $3.4\text{--}4.8\%$ precision across the three redshift bins[^kazin-2014]
- **Dedicated Mock Suite:** **WiZ-COLA** (`entities/wiz-cola`, candidate), consisting of $3{,}600$ 10-timestep parallel COLA simulations ($600$ realizations per WiggleZ region, $1296^3$ particles in a $600\,h^{-1}\mathrm{Mpc}$ box resolving $\sim 10^{12}\,h^{-1}M_\odot$ haloes) plus $300$ stitched mocks for overlapping-bin covariances[^kazin-2014]

## Relevance
WiggleZ extends spectroscopic BAO distance measurements from the low-redshift universe—bridging **6dF Galaxy Survey (6dFGS)** (`entities/6dfgs`, candidate) at $z_{\rm eff} = 0.106$ and [SDSS](../entities/sdss.md) DR7 Main Galaxy Sample at $z_{\rm eff} = 0.15$—out to $z = 1$.[^beutler-2011][^ross-2015][^kazin-2014] Its correlated BAO distance measurements at $z = 0.44$, $0.60$, and $0.73$ are combined with cosmic microwave background observations from [WMAP](../entities/wmap.md) and the [Planck Collaboration](../entities/planck.md) (as well as low-redshift BAO from 6dFGS) to tighten cosmological parameter constraints and break degeneracies between $H_0$ and the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) $w$.[^hinshaw-2013][^kazin-2014]

Within weak gravitational lensing, WiggleZ provides wide-area spectroscopic coverage extending to $z \sim 1$ for clustering-redshift calibration of tomographic source redshift distributions.[^hildebrandt-2020][^hildebrandt-2021] It is used alongside [SDSS](../entities/sdss.md)/[BOSS](../entities/boss.md), [GAMA](../entities/gama.md), and [2dFLenS](../entities/2dflens.md) for cross-correlation and optimal quadratic estimator calibration in [KiDS](../entities/kids.md) + [VIKING](../entities/viking.md) (KV450) and KiDS-1000 [Cosmic Shear](../concepts/cosmic-shear.md) analyses.[^hildebrandt-2020][^hildebrandt-2021]

## Related
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — primary cosmological distance-scale probe measured with WiggleZ over $0.2 < z < 1$[^kazin-2014]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — calibrated using WiggleZ wide-area spectroscopy via clustering redshifts[^hildebrandt-2020][^hildebrandt-2021]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing probe in KiDS whose tomographic $n(z)$ distributions rely on WiggleZ clustering-redshift calibration[^hildebrandt-2020][^hildebrandt-2021]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — constrained by combining WiggleZ BAO distances with CMB and low-redshift BAO datasets[^kazin-2014][^hinshaw-2013]
- **WiZ-COLA** (`entities/wiz-cola`, candidate) — dedicated COLA mock galaxy catalog suite used for WiggleZ BAO reconstruction and overlapping-bin covariances[^kazin-2014]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — optical weak-lensing survey calibrated with WiggleZ clustering redshifts in KV450 and KiDS-1000[^hildebrandt-2020][^hildebrandt-2021]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — complementary spectroscopic survey referenced for BAO benchmarks and combined with WiggleZ in KiDS clustering-redshift calibration[^kazin-2014][^hildebrandt-2020][^hildebrandt-2021]
- [BOSS / eBOSS](../entities/boss.md) — contemporary spectroscopic survey paired with WiggleZ in KiDS-1000 clustering-redshift calibration[^hildebrandt-2021]
- **6dF Galaxy Survey (6dFGS)** (`entities/6dfgs`, candidate) — low-redshift BAO survey combined with WiggleZ and CMB data to break $H_0$–$w$ degeneracies[^kazin-2014]
- [Planck Collaboration](../entities/planck.md) — CMB dataset combined with WiggleZ BAO distance constraints[^kazin-2014]
- [WMAP](../entities/wmap.md) — CMB mission whose nine-year parameter analysis incorporates correlated WiggleZ BAO measurements[^hinshaw-2013][^kazin-2014]

## Source History
- [kazin-2014](../sources/kazin-2014.md) — Applies density-field BAO reconstruction to $158{,}741$ WiggleZ emission-line galaxies across six equatorial regions ($0.2 < z < 1$) using **WiZ-COLA** (`entities/wiz-cola`, candidate) mocks to obtain $3.4\text{--}4.8\%$ distance constraints at $z_{\rm eff} = 0.44, 0.60, 0.73$.[^kazin-2014]
- [hildebrandt-2021](../sources/hildebrandt-2021.md) — Uses WiggleZ wide-area spectroscopy for clustering-redshift calibration of the KiDS-1000 weak-lensing source redshift distributions.[^hildebrandt-2021]
- [hildebrandt-2020](../sources/hildebrandt-2020.md) — Uses WiggleZ alongside [SDSS](../entities/sdss.md), [GAMA](../entities/gama.md), and [2dFLenS](../entities/2dflens.md) for clustering-redshift calibration (CC and OQE) in the KiDS+VIKING-450 cosmic shear analysis.[^hildebrandt-2020]
- [ross-2015](../sources/ross-2015.md) — References WiggleZ reconstructed BAO measurements alongside SDSS DR7 Main Galaxy Sample BAO constraints.[^ross-2015]
- [hinshaw-2013](../sources/hinshaw-2013.md) — Combines correlated WiggleZ BAO distance measurements at $z = 0.44$, $0.60$, and $0.73$ with nine-year [WMAP](../entities/wmap.md) CMB observations.[^hinshaw-2013]
- [hikage-2013](../sources/hikage-2013.md) — Mentions WiggleZ among spectroscopic galaxy surveys in the context of redshift-space distortion and galaxy clustering studies.[^hikage-2013]
- [beutler-2011](../sources/beutler-2011.md) — References the WiggleZ Dark Energy Survey alongside other BAO galaxy redshift surveys.[^beutler-2011]

[^beutler-2011]: The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant. human:beutler-florian. 2011.
[^hikage-2013]: Where are the Luminous Red Galaxies (LRGs)? Using correlation measurements and lensing to relate LRGs to dark matter halos. human:chiaki-hikage. 2013.
[^hildebrandt-2020]: KiDS+VIKING-450: Cosmic shear tomography with optical and infrared data. human:hildebrandt-h. 2020.
[^hildebrandt-2021]: KiDS-1000 catalogue: Redshift distributions and their calibration. human:hildebrandt-h. 2021.
[^hinshaw-2013]: Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results. human:hinshaw-g. 2013.
[^kazin-2014]: The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature. human:kazin-eyal-a. 2014.
[^ross-2015]: The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15. human:ross-ashley-j. 2015.
