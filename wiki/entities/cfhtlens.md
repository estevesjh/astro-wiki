---
type: Entity
title: "CFHTLenS"
description: "Public weak-lensing survey providing galaxy shear catalogues used in cosmic shear cosmology comparisons and stacked galaxy cluster lensing analyses."
tags: ["survey", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:43Z }
sources:
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "gonzalez-2021"
    resource: "../sources/gonzalez-2021.md"
    title: "Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing"
    author: "human:gonzalez-elizabeth-j"
    last_modified: 2021-01-01T00:00:00Z
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "pereira-2018"
    resource: "../sources/pereira-2018.md"
    title: "Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82"
    author: "human:pereira-maria-e-s"
    last_modified: 2018-01-01T00:00:00Z
  - id: "schneider-2019"
    resource: "../sources/schneider-2019.md"
    title: "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation"
    author: "human:schneider-aurel"
    last_modified: 2019-01-01T00:00:00Z
---

# CFHTLenS

## Overview

CFHTLenS is a public weak-lensing survey providing galaxy shear catalogues used across both cosmic shear cosmology analyses and stacked galaxy cluster weak-lensing measurements.[^mead-2015][^gonzalez-2021] In cosmic shear studies, CFHTLenS measurements of the convergence power spectrum $C(\ell)$ and real-space shear correlation functions $\xi_\pm(\theta)$ serve as a benchmark for testing non-linear matter power spectrum models, baryonic feedback prescriptions, and cosmological parameter tension with **Planck Collaboration / CMB** (`entities/planck`, candidate).[^mead-2015]

In cluster weak-lensing applications, CFHTLenS shear catalogues have been combined with three other public lensing surveys—**CS82** (`entities/cs82`, candidate), **RCSLenS** (`entities/rcslens`, candidate), and **KiDS-450** (`entities/kids-450`, candidate)—to increase background source statistics over overlapping **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) footprints.[^gonzalez-2021] Together, these catalogues enable stacked quadrupole lensing measurements of projected halo mass density ellipticity around **redMaPPer cluster finder** (`entities/redmapper`, candidate) galaxy clusters.[^gonzalez-2021]

## Key Facts

- **Subtype:** survey
- **Domain:** weak-lensing[^gonzalez-2021][^mead-2015]
- **Key Specifications:** Public weak-lensing shear catalogue; modelled in cosmic shear feedback tests with a representative source redshift of $z_\mathrm{s} = 0.7$, where current CFHTLenS measurement uncertainties exceed model differences between baryonic feedback prescriptions and baryonic feedback changes $\xi_+$ at the $> 1$ per cent level only at $\theta < 0.1^\circ$.[^mead-2015][^gonzalez-2021]

## Relevance

CFHTLenS plays a dual role in the weak-lensing literature compiled in this wiki. First, its cosmic shear constraints and apparent cosmological tension with **Planck Collaboration / CMB** (`entities/planck`, candidate) motivated halo-model studies of baryonic feedback, which demonstrated that baryonic suppression alone cannot resolve the CFHTLenS–Planck discrepancy given current survey uncertainties.[^mead-2015] Second, its public shear catalogue contributes directly to multi-survey cluster lensing stacks—alongside **CS82** (`entities/cs82`, candidate), **RCSLenS** (`entities/rcslens`, candidate), and **KiDS-450** (`entities/kids-450`, candidate)—that constrain the projected surface mass density ellipticity of $2\,275$ **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) v6.3 clusters to $\epsilon = 0.21 \pm 0.04$ (or $\epsilon = 0.28 \pm 0.04$ after Poisson sampling-noise correction).[^gonzalez-2021]

## Related

- **Planck Collaboration / CMB** (`entities/planck`, candidate) — exhibits cosmological parameter tension with CFHTLenS cosmic shear measurements that is not resolved by baryonic feedback alone[^mead-2015]
- **CS82** (`entities/cs82`, candidate) — public weak-lensing survey combined with CFHTLenS in stacked cluster ellipticity measurements and used for cluster mass calibration[^gonzalez-2021][^pereira-2018]
- **RCSLenS** (`entities/rcslens`, candidate) — public weak-lensing survey combined with CFHTLenS for stacked cluster quadrupole shear measurements[^gonzalez-2021]
- **KiDS-450** (`entities/kids-450`, candidate) — public weak-lensing survey combined with CFHTLenS for stacked cluster quadrupole shear measurements[^gonzalez-2021]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — source of the DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster sample stacked against CFHTLenS and companion shear catalogues[^gonzalez-2021]
- **1-halo + 2-halo + halo-matter correlation model** (`concepts/halo-model`, candidate) — used to translate non-linear matter power spectra and baryonic feedback into CFHTLenS $C(\ell)$ and $\xi_\pm(\theta)$ predictions[^mead-2015]
- **S_8 / sigma_8 cosmological tension across probes** (`concepts/s8-tension`, candidate) — broader context of the tension between CFHTLenS cosmic shear and CMB constraints[^mead-2015]

## Source History

- [gonzalez-2021](../sources/gonzalez-2021.md) — Combined CFHTLenS shear catalogues with **CS82** (`entities/cs82`, candidate), **RCSLenS** (`entities/rcslens`, candidate), and **KiDS-450** (`entities/kids-450`, candidate) to stack $2\,275$ **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters and measure projected surface mass density ellipticity.[^gonzalez-2021]
- [bellagamba-2019](../sources/bellagamba-2019.md) — Performed weak-lensing mass calibration of AMICO clusters in KiDS-DR3 using `lensfit` $r$-band shear measurements, `BPZ` photometric redshifts, and stacked excess surface mass density $\Delta\Sigma(R)$ profiles.[^bellagamba-2019]
- [schneider-2019](../sources/schneider-2019.md) — Quantified baryonic suppression on the matter power spectrum, weak-lensing angular shear power spectrum $C(\ell)$, and cosmic shear correlations $\xi_\pm(\theta)$ using an X-ray-calibrated baryonic correction model.[^schneider-2019]
- [pereira-2018](../sources/pereira-2018.md) — Calibrated the stellar-mass-based cluster mass proxy $\mu_{\star}$ for **redMaPPer cluster finder** (`entities/redmapper`, candidate) and Voronoi Tessellation clusters in SDSS Stripe 82 using **CS82** (`entities/cs82`, candidate) shear data and `BPZ` photometric redshifts.[^pereira-2018]
- [mead-2015](../sources/mead-2015.md) — Evaluated an optimized **1-halo + 2-halo + halo-matter correlation model** (`concepts/halo-model`, candidate) on CFHTLenS-like weak-lensing observables ($z_\mathrm{s} = 0.7$), finding that CFHTLenS uncertainties exceed baryonic feedback differences and that feedback alone does not resolve the CFHTLenS–Planck tension.[^mead-2015]

[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. Bellagamba, Fabio. 2019.
[^gonzalez-2021]: Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing. Gonzalez, Elizabeth J. 2021.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. Mead, A. J. 2015.
[^pereira-2018]: Weak-lensing calibration of a stellar mass-based mass proxy for redMaPPer and Voronoi Tessellation clusters in SDSS Stripe 82. Pereira, Maria E. S. 2018.
[^schneider-2019]: Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation. Schneider, Aurel. 2019.
