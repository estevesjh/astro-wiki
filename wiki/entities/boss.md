---
type: Entity
title: "Baryon Oscillation Spectroscopic Survey (BOSS)"
description: "Wide-field optical spectroscopic survey within SDSS-III that mapped 1.2 million massive galaxies and high-redshift quasar Lyman-alpha forests to measure baryon acoustic oscillations and redshift-space distortions."
tags: ["survey", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "alam-2017"
    resource: "../sources/alam-2017.md"
    title: "The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample"
    author: "human:alam-shadab"
    last_modified: 2017-01-01T00:00:00Z
  - id: "amendola-2018"
    resource: "../sources/amendola-2018.md"
    title: "Cosmology and fundamental physics with the Euclid satellite"
    author: "human:amendola-luca"
    last_modified: 2018-01-01T00:00:00Z
  - id: "castignani-2016"
    resource: "../sources/castignani-2016.md"
    title: "A new method to assign galaxy cluster membership using photometric redshifts"
    author: "human:castignani-g"
    last_modified: 2016-01-01T00:00:00Z
  - id: "du-mas-des-bourboux-2020"
    resource: "../sources/du-mas-des-bourboux-2020.md"
    title: "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests"
    author: "human:du-mas-des-bourboux-helion"
    last_modified: 2020-01-01T00:00:00Z
  - id: "rozo-2014"
    resource: "../sources/rozo-2014.md"
    title: "redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog"
    author: "human:rozo-e"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rykoff-2014"
    resource: "../sources/rykoff-2014.md"
    title: "redMaPPer. I. Algorithm and SDSS DR8 Catalog"
    author: "human:rykoff-e-s"
    last_modified: 2014-01-01T00:00:00Z
  - id: "rykoff-2016"
    resource: "../sources/rykoff-2016.md"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff-e-s"
    last_modified: 2016-01-01T00:00:00Z
---

# Baryon Oscillation Spectroscopic Survey (BOSS)

## Overview
The Baryon Oscillation Spectroscopic Survey (BOSS) is a large-scale spectroscopic redshift survey conducted as part of **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) III (SDSS-III), operating from Fall 2009 through Spring 2014.[^alam-2017][^du-mas-des-bourboux-2020] In its completed Data Release 12 (DR12) galaxy sample, BOSS maps 1.2 million massive galaxies over an effective area of $9329\ \mathrm{deg}^2$ and a comoving volume of $18.7\ \mathrm{Gpc}^3$, divided into three partially overlapping redshift slices centered at $z_{\rm eff} = 0.38$, $0.51$, and $0.61$.[^alam-2017]

In addition to intermediate-redshift galaxy clustering, BOSS collected optical spectra of high-redshift quasars whose neutral hydrogen Lyman-$\alpha$ ($\mathrm{Ly}\alpha$) absorption forests probe large-scale structure at $z \approx 2.4$.[^du-mas-des-bourboux-2020] These ten years of combined BOSS (2009–2014) and SDSS-IV **eBOSS** (`entities/eboss`, candidate) (2014–2019) observations culminate in the SDSS-IV DR16 $\mathrm{Ly}\alpha$ forest **Baryon Acoustic Oscillations (BAO)** (`concepts/baryon-acoustic-oscillations`, candidate) analysis, while BOSS imaging masks also define the footprint of the updated SDSS DR8 **redMaPPer** (`entities/redmapper`, candidate) galaxy cluster catalog.[^du-mas-des-bourboux-2020][^rykoff-2016]

## Key Facts
- **Subtype:** survey[^alam-2017]
- **Domain:** cosmology, large-scale structure, baryon acoustic oscillations, redshift-space distortions[^alam-2017][^du-mas-des-bourboux-2020]
- **Key Specifications:** Operated Fall 2009–Spring 2014 under SDSS-III; DR12 galaxy sample covers $9329\ \mathrm{deg}^2$ ($18.7\ \mathrm{Gpc}^3$) with $1.2 \times 10^6$ massive galaxies across $z_{\rm eff} = 0.38$, $0.51$, and $0.61$, and BOSS-masked SDSS DR8 imaging spans $10,401\,\mathrm{deg}^2$.[^alam-2017][^du-mas-des-bourboux-2020][^rykoff-2016]
- **Consensus BAO & Growth Precision (DR12):** Detects the BAO feature at $> 10\sigma$ significance, constrains $H(z)$ to $< 2.4\%$ and $D_M(z)$ to $< 1.5\%$ per bin ($1.0\%$ transverse and $1.6\%$ radial combined), measures $f\sigma_8(z)$ to $\le 9.2\%$ per bin, and yields a $6\%$ bulk growth-rate constraint $A_L = 0.96 \pm 0.06$.[^alam-2017]

## Relevance
BOSS DR12 provides benchmark low- and intermediate-redshift geometric and structure-growth constraints on the flat $\Lambda$CDM + General Relativity cosmological model.[^alam-2017] Combining the 9-dimensional DR12 consensus BAO and **Redshift-Space Distortions (RSD)** (`concepts/redshift-space-distortions`, candidate) likelihood (incorporating density-field reconstruction and the Alcock–Paczynski effect) with **Planck Collaboration / CMB** (`entities/planck`, candidate) 2015 temperature and polarization data yields $\Omega_m = 0.310 \pm 0.005$ (abstract) / $0.311 \pm 0.006$ (conclusions) and $H_0 = 67.6 \pm 0.5\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^alam-2017]

At higher redshift ($z \approx 2.4$), BOSS quasar spectra form the foundation extended by **eBOSS** (`entities/eboss`, candidate) in SDSS-IV DR16, which grows the tracer ($z_q > 1.77$) and background forest ($z_q > 2.10$) quasar samples by $52\%$ and $23\%$ over DR12, cuts auto- and cross-correlation variance by a factor of $0.5$, and measures $D_H(z_{\mathrm{eff}})/r_d = 8.99 \pm 0.19$ and $D_M(z_{\mathrm{eff}})/r_d = 37.5 \pm 1.1$ within $1.5\sigma$ of flat-$\Lambda$CDM predictions from **Planck Collaboration / CMB** (`entities/planck`, candidate) (2016).[^du-mas-des-bourboux-2020] Within **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate), the BOSS-masked SDSS DR8 footprint hosts $26,311$ **redMaPPer** (`entities/redmapper`, candidate) v6.3 clusters over $0.08 < z < 0.6$ (updating the $25,325$-cluster v5.x DR8 catalog calibrated on $\approx 20\%$ of the DR9 spectroscopic sample), whose **Cluster Richness** (`concepts/cluster-richness`, candidate), **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) scatter ($\sigma_{\ln M|\lambda} \approx 25\% \pm 5\%$), **Projection Effects** (`concepts/projection-effects`, candidate), and **Miscentering** (`concepts/miscentering`, candidate) benchmarks inform wider optical-cluster and next-generation surveys such as **Dark Energy Survey (DES)** (`entities/des`, candidate), **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), and **Euclid** (`entities/euclid`, candidate).[^rozo-2014][^rykoff-2014][^rykoff-2016][^castignani-2016][^amendola-2018]

## Related
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — parent survey program hosting SDSS-III BOSS and SDSS-IV eBOSS.[^alam-2017][^du-mas-des-bourboux-2020]
- **eBOSS** (`entities/eboss`, candidate) — SDSS-IV successor that extended BOSS galaxy and quasar $\mathrm{Ly}\alpha$ forest BAO observations through DR16.[^du-mas-des-bourboux-2020]
- **Planck Collaboration / CMB** (`entities/planck`, candidate) — CMB dataset combined with BOSS DR12 for flat-$\Lambda$CDM constraints and compared against DR16 $\mathrm{Ly}\alpha$ BAO measurements.[^alam-2017][^du-mas-des-bourboux-2020]
- **redMaPPer** (`entities/redmapper`, candidate) — photometric cluster finder run on $10,401\,\mathrm{deg}^2$ of BOSS-masked SDSS DR8 imaging.[^rykoff-2016]
- **Euclid** (`entities/euclid`, candidate) — next-generation space mission extending wide-field galaxy clustering ($15\,000\,\mathrm{deg}^2$ to $z = 2$), weak lensing ($z = 3$), and cluster cosmology.[^amendola-2018][^castignani-2016]
- **Baryon Acoustic Oscillations (BAO)** (`concepts/baryon-acoustic-oscillations`, candidate) — primary standard-ruler observable measured in BOSS galaxies and $\mathrm{Ly}\alpha$ forests.[^alam-2017][^du-mas-des-bourboux-2020]
- **Redshift-Space Distortions (RSD)** (`concepts/redshift-space-distortions`, candidate) — anisotropic clustering signal modeled in BOSS DR12 to constrain $f\sigma_8(z)$ and General Relativity.[^alam-2017]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — subfield drawing on SDSS/BOSS-masked optical cluster catalogs and multiwavelength calibrations.[^rozo-2014][^rykoff-2014][^rykoff-2016]

## Source History
- [alam-2017](../sources/alam-2017.md) — presents the final consensus BAO and RSD cosmological analysis of the completed SDSS-III BOSS DR12 sample of 1.2 million galaxies.[^alam-2017]
- [du-mas-des-bourboux-2020](../sources/du-mas-des-bourboux-2020.md) — combines ten years of BOSS (2009–2014) and eBOSS (2014–2019) quasar spectra in DR16 to constrain high-redshift ($z \approx 2.4$) $\mathrm{Ly}\alpha$ forest BAO distances and quantifies sample growth relative to DR12.[^du-mas-des-bourboux-2020]
- [rykoff-2016](../sources/rykoff-2016.md) — applies redMaPPer v6.3 to $10,401\,\mathrm{deg}^2$ of BOSS-masked SDSS DR8 imaging alongside DES Science Verification data.[^rykoff-2016]
- [rykoff-2014](../sources/rykoff-2014.md) — introduces redMaPPer on SDSS DR8 imaging and trains the red-sequence model using $\approx 20\%$ of the SDSS DR9 spectroscopic sample over $2000\,\mathrm{deg}^2$.[^rykoff-2014]
- [rozo-2014](../sources/rozo-2014.md) — benchmarks the SDSS DR8 redMaPPer catalog against X-ray and SZ samples, calibrating richness–mass scatter and projection-outlier rates.[^rozo-2014]
- [amendola-2018](../sources/amendola-2018.md) — reviews theoretical frameworks, statistical methodology, and Stage-IV galaxy clustering and cluster surveys for the Euclid mission.[^amendola-2018]
- [castignani-2016](../sources/castignani-2016.md) — introduces a Bayesian photometric cluster membership and richness estimator validated on Euclid light-cone mocks for deep-field cluster cosmology.[^castignani-2016]

[^alam-2017]: The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample. Alam, Shadab. 2017.
[^amendola-2018]: Cosmology and fundamental physics with the Euclid satellite. Amendola, Luca. 2018.
[^castignani-2016]: A new method to assign galaxy cluster membership using photometric redshifts. Castignani, G. 2016.
[^du-mas-des-bourboux-2020]: The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests. du Mas des Bourboux, Hélion. 2020.
[^rozo-2014]: redMaPPer II: X-Ray and SZ Performance Benchmarks for the SDSS Catalog. Rozo, E. 2014.
[^rykoff-2014]: redMaPPer. I. Algorithm and SDSS DR8 Catalog. Rykoff, E. S. 2014.
[^rykoff-2016]: The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data. Rykoff, E. S. 2016.
