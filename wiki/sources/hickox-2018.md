---
type: Source
title: "Obscured Active Galactic Nuclei"
description: "Comprehensive review of multi-wavelength identification techniques, demographics, physical obscuration scales, and cosmological implications of obscured active galactic nuclei."
tags: ["agn", "obscuration", "multiwavelength-surveys"]
aliases: ["2018ARA&A..56..625H", "1806.04680"]
bibcode: "2018ARA&A..56..625H"
arxiv: "1806.04680"
doi: "10.48550/arXiv.1806.04680"
year: 2018
first_author: "Hickox, Ryan C."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ARA&A..56..625H"
sources:
  - id: "raw"
    resource: "../../raw/2018ARA&A..56..625H"
    title: "Obscured Active Galactic Nuclei"
    author: "human:hickox"
    last_modified: "2018-01-01T00:00:00Z"
---

# Hickox (2018): Obscured Active Galactic Nuclei

## Summary

Active Galactic Nuclei (AGN) are powered by gas accretion onto supermassive black holes (SMBHs) at radiative efficiencies of $\approx 5$--$42\%$ depending on black hole spin, making luminous AGN the most powerful non-explosive sources in the Universe.[^raw] In the majority of AGN, however, direct UV--optical emission from the accretion disk ($\approx 30$--$300\text{ nm}$ for $T \approx 10^4$--$10^5\text{ K}$) and the broad-line region (BLR) is hidden behind gas and dust, producing obscured AGN.[^raw] Obscuration arises both from a nuclear, anisotropic dusty and molecular torus within the SMBH gravitational sphere of influence and from larger-scale interstellar medium structures in inclined, edge-on, or gas-rich merging host galaxies.[^raw]

Because obscuration diminishes intrinsic AGN emission while host-galaxy starlight and star formation dilute remaining signatures, identifying obscured AGN requires multi-wavelength strategies across UV--near-IR ($0.1$--$3\,\mu\text{m}$), X-ray, mid-IR ($3$--$30\,\mu\text{m}$), and far-IR--radio ($>30\,\mu\text{m}$) bands, evaluated in terms of both reliability and completeness.[^raw] The review synthesizes how selection effects vary with hydrogen column density ($N_{\rm H}$) and AGN-to-host dominance ($f_{\rm AGN}$), examines the demographics and physical scales of obscuring material, and assesses why a complete census of obscured accretion is essential for measuring cosmic SMBH growth, radiative efficiency, and AGN--galaxy co-evolution.[^raw]

## Key Claims & Measurements

- Radiative efficiency of SMBH accretion converts $\approx 5$--$42\%$ of accreted mass into emission depending on SMBH spin.[^raw]
- High-accretion-rate AGN considered in the review typically satisfy $L/L_{\rm Edd} > 10^{-3}$, with accretion disk temperatures $T \approx 10^4$--$10^5\text{ K}$ peaking at $\approx 30$--$300\text{ nm}$ (UV--optical).[^raw]
- Seyfert galaxies correspond to low-to-moderate bolometric luminosities ($L_{\rm bol} \approx 10^{42}$--$10^{45}\text{ erg s}^{-1}$), whereas quasars correspond to $L_{\rm bol} > 10^{45}\text{ erg s}^{-1}$.[^raw]
- Broad-line region (BLR) gas exhibits emission-line velocity widths of $\approx 1,000$--$10,000\text{ km s}^{-1}$ within the SMBH gravitational influence, whereas narrow-line region (NLR) forbidden-line gas exhibits widths of $\approx 100$--$500\text{ km s}^{-1}$ on host-galaxy scales (predominantly within the central kpc, extending up to $\sim 10\text{ kpc}$).[^raw]
- The classical optical definition of an obscured AGN (absence of broad permitted BLR lines, with permitted line widths $< 1,000\text{ km s}^{-1}$) corresponds to dust extinction $A_V \approx 5$--$10\text{ mag}$ at $550\text{ nm}$ and an equivalent X-ray absorbing gas column density $N_{\rm H} > 10^{22}\text{ cm}^{-2}$ for Galactic dust-to-gas ratios.[^raw]
- Heavily obscured AGN populations can reach extreme column densities of $N_{\rm H} \gg 10^{25}\text{ cm}^{-2}$, where most conventional electromagnetic signatures are heavily suppressed and long-wavelength submillimeter or high-resolution radio core diagnostics become critical.[^raw]
- Multi-scale 3D hydrodynamic simulations now span $0.1\text{ pc}$ to $100\text{ pc}$ for feeding, feedback, and obscuration, while full galaxy-scale SMBH feeding/feedback simulations reach resolutions as fine as $3\text{ pc}$.[^raw]

## Key Equations & Formalism

- Optical depth of the obscuring medium as the product of wavelength-dependent opacity $\kappa_\lambda$, density $\rho$, and path length $s$:
  $$\tau_\lambda = \kappa_\lambda \rho s$$
  where dust dominates $\kappa_\lambda$ at UV--IR wavelengths and gas dominates absorption at X-ray energies.[^raw]
- High-accretion-rate AGN regime targeted by the standard optically thick accretion disk framework:
  $$\frac{L}{L_{\rm Edd}} > 10^{-3}$$
  where $L$ is the AGN luminosity and $L_{\rm Edd}$ is the Eddington luminosity.[^raw]
- Classical optical-to-X-ray obscuration correspondence for Galactic dust-to-gas ratios:
  $$A_V \approx 5\text{--}10\text{ mag} \iff N_{\rm H} > 10^{22}\text{ cm}^{-2}$$
  where $A_V$ is the $V$-band ($550\text{ nm}$) dust extinction and $N_{\rm H}$ is the hydrogen column density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{\rm bol}$ | Bolometric luminosity of the AGN accretion disk | $\text{erg s}^{-1}$ |
| $L / L_{\rm Edd}$ | Eddington ratio | dimensionless |
| $T$ | Accretion disk gas temperature | $\text{K}$ |
| $\kappa_\lambda$ | Opacity of obscuring material at wavelength $\lambda$ | mass absorption coefficient |
| $\rho$ | Density of obscuring gas and dust | mass density |
| $s$ | Line-of-sight path length through obscuring medium | length |
| $A_V$ | Optical dust extinction in the $V$-band ($550\text{ nm}$) | $\text{mag}$ |
| $N_{\rm H}$ | Hydrogen absorbing column density along the line of sight | $\text{cm}^{-2}$ |
| $f_{\rm AGN}$ | Fraction of intrinsic AGN emission at $1\,\mu\text{m}$ relative to host galaxy | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical spectra for Type 1 and Type 2 AGN composites and optical--mid-IR quasar SEDs.[^raw]
- [WISE](../entities/wise.md) — mid-IR photometry for composite Type 1 and Type 2 quasar SEDs.[^raw]
- **UKIDSS** (`entities/ukidss`, candidate) — near-IR photometry for composite quasar SEDs.[^raw]
- [EAGLE](../entities/eagle.md) — cosmological hydrodynamic simulations incorporating sub-grid SMBH accretion and feedback.[^raw]
- **ALMA** (`entities/alma`, candidate) — submillimeter line diagnostics and spatially resolved molecular torus studies.[^raw]
- **VLT Interferometer (MATISSE / GRAVITY)** (`entities/vlti`, candidate) — high-angular-resolution IR interferometric imaging of nearby AGN dust emission.[^raw]
- **SKA** (`entities/ska`, candidate) and precursors (**LOFAR**, **ASKAP**, **MeerKAT**, **MWA**, **HERA**) — deep radio-excess and compact-core AGN surveys out to $z = 5$--$6$.[^raw]
- **LMT** (`entities/lmt`, candidate), **CCAT** (`entities/ccat`, candidate), **OST** (`entities/ost`, candidate), **SPICA** (`entities/spica`, candidate), and **LISA** (`entities/lisa`, candidate) — future submillimeter, far-IR, and gravitational-wave facilities for obscured AGN and SMBH mergers.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical spectroscopic and photometric survey.[^raw]
- [WISE](../entities/wise.md) — mid-IR all-sky survey.[^raw]
- [EAGLE](../entities/eagle.md) — cosmological hydrodynamic galaxy formation simulation.[^raw]
- **UKIDSS** (`entities/ukidss`, candidate) — near-IR sky survey.[^raw]
- **ALMA** (`entities/alma`, candidate) — millimeter/submillimeter interferometer.[^raw]
- **SKA** (`entities/ska`, candidate) — next-generation radio observatory.[^raw]
- **LISA** (`entities/lisa`, candidate) — space-based gravitational-wave observatory for SMBH mergers.[^raw]

## Concepts Covered

- **Obscured AGN** (`concepts/obscured-agn`, candidate) — AGN whose direct accretion-disk and BLR emission is absorbed or scattered by gas and dust.[^raw]
- **AGN Unified Model** (`concepts/agn-unified-model`, candidate) — orientation-based model attributing Type 1 vs. Type 2 differences to an anisotropic dusty torus.[^raw]
- **Dusty Torus** (`concepts/dusty-torus`, candidate) — parsec-scale clumpy/smooth molecular and dusty structure within the SMBH gravitational sphere of influence.[^raw]
- **Spectral Energy Distribution (SED)** (`concepts/spectral-energy-distribution`, candidate) — broadband emission decomposition into accretion disk, corona, torus, and host galaxy.[^raw]
- **Cosmic X-ray Background (CXB)** (`concepts/cosmic-x-ray-background`, candidate) — integrated X-ray emission used to constrain the obscured AGN census and SMBH radiative efficiency.[^raw]
- **X-ray Luminosity Function (XLF)** (`concepts/x-ray-luminosity-function`, candidate) — demographic distribution of AGN X-ray luminosity across redshift.[^raw]
- **Eddington Ratio** (`concepts/eddington-ratio`, candidate) — normalized accretion rate $L / L_{\rm Edd}$ governing accretion regime and obscuration trends.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN-driven winds and sub-grid feedback in hydrodynamic and cosmological models.[^raw]

## Limitations & Caveats

- The review focuses on high-accretion-rate AGN ($L / L_{\rm Edd} > 10^{-3}$) and does not cover low-accretion-rate systems in detail.[^raw]
- Selection completeness and reliability depend strongly on both $N_{\rm H}$ and host-galaxy dilution ($f_{\rm AGN}$), making direct inversion from single-band surveys challenging without forward modeling.[^raw]
- Cosmological hydrodynamic simulations rely on simplified sub-grid prescriptions for SMBH accretion and feedback and lack the dynamic range to resolve scales from $> \text{kpc}$ halos down to the sub-parsec accretion disk simultaneously.[^raw]
- Extremely heavily obscured AGN ($N_{\rm H} \gg 10^{25}\text{ cm}^{-2}$) and high-redshift obscured SMBH seeds remain poorly constrained by current electromagnetic surveys.[^raw]

## Key Figures

- `harrison_sed.pdf` — Schematic SED of an unobscured AGN decomposed into physical components and compared with a star-forming galaxy.[^raw]
- `ramos_AGN_model_update.png` — Schematic AGN physical model showing scales of the accretion disk, corona, BLR, dusty torus, and NLR.[^raw]
- `composites.pdf` — Composite SDSS optical spectra and SDSS/UKIDSS/*WISE* optical--mid-IR SEDs of Type 1 and Type 2 AGN/quasars.[^raw]
- `detection_schem.pdf` — Schematic effectiveness of multi-wavelength AGN identification techniques across the $N_{\rm H}$--$f_{\rm AGN}$ parameter space.[^raw]
- Additional figures extracted in the raw directory: `aird15cxb.pdf`, `aird_abs.png`, `aird_cthick.png`, `blecha.pdf`, `chen.pdf`, `kewley_BPT.pdf`, `koss_NH.pdf`, `lansbury_LX_L6.pdf`, `merloni_obscured_lum.pdf`, `ricci_NH_dist.pdf`, `scales.pdf`.[^raw]

[^raw]: Hickox, Ryan C. (2018). "Obscured Active Galactic Nuclei." 2018ARA&A..56..625H.
