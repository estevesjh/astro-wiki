---
type: Entity
title: "6dF Galaxy Survey (6dFGS)"
description: "A southern-sky near-infrared-selected spectroscopic galaxy redshift survey providing a low-redshift Baryon Acoustic Oscillation distance anchor at z_eff = 0.106."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:24:48Z }
sources:
  - id: "aiola-2020"
    resource: "../sources/aiola-2020.md"
    title: "The Atacama Cosmology Telescope: DR4 maps and cosmological parameters"
    author: "human:aiola-simone"
    last_modified: 2020-01-01T00:00:00Z
  - id: "beutler-2011"
    resource: "../sources/beutler-2011.md"
    title: "The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant"
    author: "human:beutler-florian"
    last_modified: 2011-01-01T00:00:00Z
  - id: "carron-2022"
    resource: "../sources/carron-2022.md"
    title: "CMB lensing from Planck PR4 maps"
    author: "human:carron-julien"
    last_modified: 2022-01-01T00:00:00Z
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

# 6dF Galaxy Survey (6dFGS)

## Overview

The 6dF Galaxy Survey (6dFGS) is a wide-field spectroscopic galaxy redshift survey conducted with the **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) at Siding Spring Observatory across nearly the entire southern sky, excluding the Galactic plane and regions with completeness below $60\%$.[^beutler-2011] Targets were drawn in the $K$ band ($K \leq 12.9$) from the **2MASS Extended Source Catalog (2MASS XSC)** (`entities/2mass-xsc`, candidate), producing a large-scale structure sample of $75\,117$ galaxies with spectroscopic redshifts at an effective redshift $z_{\rm eff} = 0.106$.[^beutler-2011]

Using Feldman–Kaiser–Peacock (FKP) inverse-density weighting ($P_0 = 40\,000h^{-3}\;\mathrm{Mpc}^3$), the 6dFGS clustering sample spans an effective volume $V_{\rm eff} = 0.08h^{-3}\;\mathrm{Gpc}^3$ and detects the [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) peak in the two-point correlation function $\xi(s)$ at $2.4\sigma$ significance.[^beutler-2011] Because it probes the local Universe at lower redshift than major northern spectroscopic surveys, 6dFGS serves as the standard low-redshift ($z \approx 0.1$–$0.11$) BAO distance anchor in multi-probe cosmological parameter analyses.[^ross-2015][^hinshaw-2013][^beutler-2011]

## Key Facts

- **Subtype:** survey
- **Domain:** cosmology[^beutler-2011]
- **Telescope & Target Catalog:** Conducted on the **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) at Siding Spring Observatory, targeting $K \leq 12.9$ galaxies selected from the **2MASS Extended Source Catalog (2MASS XSC)** (`entities/2mass-xsc`, candidate).[^beutler-2011]
- **Key Specifications:** Covers nearly the entire southern sky outside the Galactic plane and below-$60\%$ completeness regions; the BAO clustering catalog contains $75\,117$ galaxies at $z_{\rm eff} = 0.106$ with $V_{\rm eff} = 0.08h^{-3}\;\mathrm{Gpc}^3$.[^beutler-2011]
- **Primary BAO & Cosmological Measurements:** Measures the isotropic BAO volume-averaged distance $D_V(z_{\rm eff}) = 456 \pm 27\;\mathrm{Mpc}$ (reported as $r_s/D_V = 0.336 \pm 0.015$ at $z=0.1$), yielding $H_0 = 67 \pm 3.2\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$ when combined with **WMAP-7** (`entities/wmap-7`, candidate) sound-horizon calibration and $w = -0.97 \pm 0.13$ in joint BAO + CMB fits.[^hinshaw-2013][^beutler-2011]

## Relevance

Across cosmological parameter studies in this wiki, 6dFGS anchors the low-redshift end of the BAO Hubble diagram alongside higher-redshift distance measurements from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [BOSS / eBOSS](../entities/boss.md), and **WiggleZ Dark Energy Survey** (`entities/wigglez`, candidate).[^carron-2022][^ross-2015][^kazin-2014][^hinshaw-2013] Combining 6dFGS BAO measurements with primary Cosmic Microwave Background (CMB) temperature/polarization observations and [CMB Lensing](../concepts/cmb-lensing.md) from [WMAP](../entities/wmap.md), [Planck Collaboration](../entities/planck.md), and [Atacama Cosmology Telescope (ACT)](../entities/act.md) breaks geometric degeneracies involving $H_0$, the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) $w$, and the total neutrino mass $\sum m_\nu$.[^carron-2022][^aiola-2020][^kazin-2014][^beutler-2011]

## Related

- **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) — Telescope at Siding Spring Observatory used to obtain 6dFGS spectroscopic redshifts.[^beutler-2011]
- **2MASS Extended Source Catalog (2MASS XSC)** (`entities/2mass-xsc`, candidate) — Parent $K$-band catalog ($K \leq 12.9$) from which 6dFGS targets were selected.[^beutler-2011]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Earlier southern-sky redshift survey used for selection-function methodology comparisons and prior local BAO analyses.[^beutler-2011]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Higher-redshift spectroscopic BAO survey (DR7 MGS at $z_{\rm eff} = 0.15$ and LRG samples) combined with 6dFGS in cosmological likelihoods.[^carron-2022][^aiola-2020][^ross-2015][^hinshaw-2013][^beutler-2011]
- [BOSS / eBOSS](../entities/boss.md) — Intermediate- and high-redshift spectroscopic BAO surveys combined with 6dFGS and CMB datasets.[^carron-2022][^aiola-2020][^ross-2015][^hinshaw-2013]
- **WiggleZ Dark Energy Survey** (`entities/wigglez`, candidate) — Emission-line galaxy survey ($0.2 < z < 1$) combined with 6dFGS and CMB data to break $H_0$–$w$ degeneracies.[^kazin-2014][^hinshaw-2013]
- [WMAP](../entities/wmap.md) — CMB mission combined with 6dFGS BAO to calibrate $r_s(z_d)$ and constrain flat $\Lambda$CDM and $w$CDM parameters.[^aiola-2020][^kazin-2014][^hinshaw-2013][^beutler-2011]
- [Planck Collaboration](../entities/planck.md) — Primary CMB and PR4 [CMB Lensing](../concepts/cmb-lensing.md) dataset combined with 6dFGS BAO in joint cosmological chains.[^carron-2022][^aiola-2020][^ross-2015][^kazin-2014]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR4 CMB temperature and polarization experiment combined with [WMAP](../entities/wmap.md), [Planck Collaboration](../entities/planck.md) lensing, and 6dFGS BAO to constrain $\sum m_\nu$.[^aiola-2020]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard-ruler clustering feature measured by 6dFGS at $z_{\rm eff} = 0.106$.[^beutler-2011]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological parameter ($w$) constrained by combining 6dFGS low-redshift distances with CMB and higher-redshift BAO.[^kazin-2014][^beutler-2011]

## Source History

- [beutler-2011](../sources/beutler-2011.md) — Measures the $2.4\sigma$ BAO peak in the 6dFGS two-point correlation function ($75\,117$ galaxies, $z_{\rm eff} = 0.106$), constraining $D_V(z_{\rm eff}) = 456 \pm 27\;\mathrm{Mpc}$, $H_0 = 67 \pm 3.2\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, and $w = -0.97 \pm 0.13$.[^beutler-2011]
- [hinshaw-2013](../sources/hinshaw-2013.md) — Incorporates the 6dFGS BAO measurement ($r_s/D_V = 0.336 \pm 0.015$ at $z=0.1$) into the final nine-year [WMAP](../entities/wmap.md) cosmological parameter combinations.[^hinshaw-2013]
- [kazin-2014](../sources/kazin-2014.md) — Combines the 6dFGS low-redshift BAO measurement with reconstructed **WiggleZ Dark Energy Survey** (`entities/wigglez`, candidate) BAO and CMB data to break $H_0$–$w$ degeneracies.[^kazin-2014]
- [ross-2015](../sources/ross-2015.md) — Uses the 6dFGS BAO distance constraint ($z=0.11$) alongside the SDSS DR7 Main Galaxy Sample ($z_{\rm eff}=0.15$), [BOSS / eBOSS](../entities/boss.md), and CMB data in joint cosmological fits.[^ross-2015]
- [aiola-2020](../sources/aiola-2020.md) — Includes 6dFGS BAO alongside [BOSS / eBOSS](../entities/boss.md), [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR4, [WMAP](../entities/wmap.md), and [Planck Collaboration](../entities/planck.md) lensing to break degeneracies on $\sum m_\nu$.[^aiola-2020]
- [carron-2022](../sources/carron-2022.md) — Combines 6dFGS low-redshift BAO measurements with [Planck Collaboration](../entities/planck.md) PR4 CMB lensing, [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7, and [BOSS / eBOSS](../entities/boss.md) BAO in parameter chains.[^carron-2022]

[^aiola-2020]: The Atacama Cosmology Telescope: DR4 maps and cosmological parameters. human:aiola-simone. 2020.
[^beutler-2011]: The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant. human:beutler-florian. 2011.
[^carron-2022]: CMB lensing from Planck PR4 maps. human:carron-julien. 2022.
[^hinshaw-2013]: Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results. human:hinshaw-g. 2013.
[^kazin-2014]: The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature. human:kazin-eyal-a. 2014.
[^ross-2015]: The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15. human:ross-ashley-j. 2015.
