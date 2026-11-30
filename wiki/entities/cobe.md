---
type: Entity
title: "Cosmic Background Explorer (COBE)"
description: "First-generation space mission that measured the cosmic microwave background blackbody spectrum, dipole, and large-scale primordial temperature anisotropies."
tags: ["telescope", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:54Z }
sources:
  - id: "balogh-2000"
    resource: "../sources/balogh-2000.md"
    title: "The Origin of Star Formation Gradients in Rich Galaxy Clusters"
    author: "human:balogh-michael-l"
    last_modified: 2000-01-01T00:00:00Z
  - id: "birkinshaw-1999"
    resource: "../sources/birkinshaw-1999.md"
    title: "The Sunyaev-Zel'dovich effect"
    author: "human:birkinshaw-m"
    last_modified: 1999-01-01T00:00:00Z
  - id: "eisenstein-1998"
    resource: "../sources/eisenstein-1998.md"
    title: "Baryonic Features in the Matter Transfer Function"
    author: "human:eisenstein-daniel-j"
    last_modified: 1998-01-01T00:00:00Z
  - id: "lewis-2002b"
    resource: "../sources/lewis-2002b.md"
    title: "Cosmological parameters from CMB and other data: A Monte Carlo approach"
    author: "human:lewis-antony"
    last_modified: 2002-01-01T00:00:00Z
  - id: "navarro-1996"
    resource: "../sources/navarro-1996.md"
    title: "The Structure of Cold Dark Matter Halos"
    author: "human:navarro-julio-f"
    last_modified: 1996-01-01T00:00:00Z
  - id: "planck-2020a"
    resource: "../sources/planck-2020a.md"
    title: "Planck 2018 results. I. Overview and the cosmological legacy of Planck"
    author: "human:planck-collaboration"
    last_modified: 2020-01-01T00:00:00Z
---

# Cosmic Background Explorer (COBE)

## Overview
The **Cosmic Background Explorer (COBE)** is the first-generation space mission dedicated to measuring the Cosmic Microwave Background (CMB), preceding [WMAP](../entities/wmap.md) and [Planck Collaboration](../entities/planck.md).[^planck-2020a][^birkinshaw-1999] COBE established the blackbody spectrum of the CMB, measured the CMB dipole, and made the first space-based detections of large-scale primordial temperature anisotropies.[^planck-2020a][^birkinshaw-1999]

Across cosmology and large-scale structure studies, COBE measurements provide both the baseline CMB temperature ($T_{\rm CMB}$) and the large-scale normalization of the primordial matter power spectrum used to anchor theoretical transfer functions, $N$-body simulations, and cosmological parameter analyses.[^eisenstein-1998][^balogh-2000][^lewis-2002b]

## Key Facts
- **Subtype:** telescope[^planck-2020a]
- **Domain:** Cosmology and the Cosmic Microwave Background (CMB)[^planck-2020a][^birkinshaw-1999]
- **Key Specifications:** Full-sky satellite observations providing the FIRAS blackbody CMB temperature measurement of $T_{\rm rad} = 2.728 \pm 0.002\ \mathrm{K}$ ($1\sigma$) and $T_{\rm CMB} = 2.728 \pm 0.004\ \mathrm{K}$ ($95\%$ confidence), a dipole amplitude of $3.372 \pm 0.004\ \mathrm{mK}$ (implying a peculiar velocity of $371 \pm 1\ \mathrm{km\,s^{-1}}$), $7^\circ$ DMR anisotropy maps, and a 4-year anisotropy power-spectrum normalization $\delta_H$ with $7\%$ ($1\sigma$) statistical uncertainty.[^birkinshaw-1999][^eisenstein-1998]

## Relevance
COBE serves as a foundational benchmark across observational and theoretical cosmology. In early structure-formation studies, COBE temperature fluctuation measurements placed the standard $\Omega = 1$ Cold Dark Matter (CDM) model in tension with observations while remaining the canonical normalization reference for $\Lambda$CDM $N$-body cluster simulations.[^navarro-1996][^balogh-2000] In analytic transfer-function modeling, COBE's $T_{\rm CMB}$ and 4-year $\delta_H$ normalization anchor linear power-spectrum predictions calibrated against **CMBfast** (`entities/cmbfast`, candidate).[^eisenstein-1998]

In CMB and joint cosmological parameter inference, COBE's large-scale temperature anisotropy band-powers (compiled with offset-lognormal likelihoods and covariance matrices in **RADPACK** (`entities/radpack`, candidate)) anchored early [CAMB](../entities/camb.md)-based MCMC analyses alongside balloon-borne and ground-based experiments such as **BOOMERANG** (`entities/boomerang`, candidate), **MAXIMA** (`entities/maxima`, candidate), **DASI** (`entities/dasi`, candidate), **VSA** (`entities/vsa`, candidate), and **CBI** (`entities/cbi`, candidate).[^lewis-2002b] Later space missions—[WMAP](../entities/wmap.md) and [Planck Collaboration](../entities/planck.md)—extended COBE's full-sky measurements to higher angular resolution and cosmic-variance-limited polarization and temperature spectra.[^planck-2020a]

## Related
- [WMAP](../entities/wmap.md) — second-generation CMB anisotropy satellite succeeding COBE.[^planck-2020a]
- [Planck Collaboration](../entities/planck.md) — third-generation CMB space mission extending COBE and WMAP measurements across nine frequency bands.[^planck-2020a]
- [CAMB](../entities/camb.md) — Boltzmann code used to fit COBE and complementary CMB band-power datasets via MCMC.[^lewis-2002b]
- **CMBfast** (`entities/cmbfast`, candidate) — Boltzmann solver used alongside COBE normalizations for matter transfer-function fitting.[^eisenstein-1998]
- **RADPACK** (`entities/radpack`, candidate) — compilation providing COBE offset-lognormal band-powers and covariance matrices.[^lewis-2002b]
- [Sunyaev-Zel'dovich effect](../concepts/sunyaev-zeldovich-effect.md) — cluster CMB spectral distortion contrasted with COBE's primordial blackbody spectrum and $7^\circ$ anisotropy baseline.[^birkinshaw-1999]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — acoustic features in matter transfer functions normalized using COBE $T_{\rm CMB}$ and $\delta_H$.[^eisenstein-1998]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation applied to COBE and small-scale CMB datasets.[^lewis-2002b]

## Source History
- [planck-2020a](../sources/planck-2020a.md) — situates COBE as the first-generation CMB satellite preceding WMAP and Planck.[^planck-2020a]
- [lewis-2002b](../sources/lewis-2002b.md) — incorporates COBE large-scale temperature anisotropy band-powers (via RADPACK) into MCMC cosmological parameter fits.[^lewis-2002b]
- [balogh-2000](../sources/balogh-2000.md) — uses COBE as the CMB normalization reference for $\Lambda$CDM $N$-body cluster simulations.[^balogh-2000]
- [birkinshaw-1999](../sources/birkinshaw-1999.md) — cites COBE measurements of the CMBR blackbody temperature, dipole, peculiar velocity, and $7^\circ$ DMR anisotropies as the cosmological baseline for Sunyaev-Zel'dovich studies.[^birkinshaw-1999]
- [eisenstein-1998](../sources/eisenstein-1998.md) — adopts COBE FIRAS $T_{\rm CMB}$ and 4-year anisotropy normalization $\delta_H$ for linear matter transfer-function predictions.[^eisenstein-1998]
- [navarro-1996](../sources/navarro-1996.md) — notes that COBE microwave background temperature fluctuations placed standard $\Omega = 1$ CDM in disrepute.[^navarro-1996]

[^balogh-2000]: The Origin of Star Formation Gradients in Rich Galaxy Clusters. human:balogh-michael-l. 2000.
[^birkinshaw-1999]: The Sunyaev-Zel'dovich effect. human:birkinshaw-m. 1999.
[^eisenstein-1998]: Baryonic Features in the Matter Transfer Function. human:eisenstein-daniel-j. 1998.
[^lewis-2002b]: Cosmological parameters from CMB and other data: A Monte Carlo approach. human:lewis-antony. 2002.
[^navarro-1996]: The Structure of Cold Dark Matter Halos. human:navarro-julio-f. 1996.
[^planck-2020a]: Planck 2018 results. I. Overview and the cosmological legacy of Planck. human:planck-collaboration. 2020.
