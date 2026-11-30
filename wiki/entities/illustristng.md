---
type: Entity
title: "IllustrisTNG"
description: "Suite of cosmological magnetohydrodynamical simulations run with AREPO featuring updated kinetic AGN feedback, galactic winds, and ideal MHD across multiple box sizes including TNG100 and TNG300."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:51Z }
sources:
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
  - id: "liu-2026b"
    resource: "../sources/liu-2026b.md"
    title: "Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect"
    author: "human:liu-r-henry"
    last_modified: 2026-01-01T00:00:00Z
  - id: "mazengo-2026"
    resource: "../sources/mazengo-2026.md"
    title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
    author: "human:mazengo-d-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "pop-2022"
    resource: "../sources/pop-2022.md"
    title: "Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations"
    author: "human:ana-roxana-pop"
    last_modified: 2022-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
  - id: "singh-2025"
    resource: "../sources/singh-2025.md"
    title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
    author: "human:singh-a"
    last_modified: 2025-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# IllustrisTNG

## Overview
IllustrisTNG is a suite of cosmological magnetohydrodynamical (MHD) simulations run with the moving-mesh code **AREPO** (`entities/arepo`, candidate) under a **Planck Collaboration / CMB** (`entities/planck`, candidate) cosmology ($\Omega_{\rm m} = 0.3089$, $\Omega_{\rm b} = 0.0486$, $\Omega_\Lambda = 0.6911$, $h = 0.6774$, $\sigma_8 = 0.8159$, $n_s = 0.9667$).[^springel-2018] Compared to the earlier **Illustris** (`entities/illustris`, candidate) simulation, IllustrisTNG introduces an updated kinetic active galactic nucleus (AGN) feedback model at low accretion rates, revised galactic winds, ideal MHD, and a $20\times$ larger cosmological volume in TNG300 alongside matched dark-matter-only (DMO) runs and lower-resolution convergence series.[^springel-2018]

Calibrated primarily on galaxy stellar mass functions and morphologies, the suite spans galaxy, group, and cluster scales—with TNG300 providing over $30{,}000$ central haloes with $M_{500{\rm crit}} \in [10^{12}, 2\times 10^{15}]\,M_\odot$ at $z = 0$—and is widely used to benchmark baryonic feedback, galaxy clustering, cluster matter profiles, and X-ray and Sunyaev-Zel'dovich (SZ) scaling relations.[^pop-2022][^mazengo-2026]

## Key Facts
- **Subtype:** simulation
- **Domain:** cosmology, galaxy-evolution, hydrodynamical-simulations[^springel-2018][^mazengo-2026]
- **Key Specifications:**
  - **TNG300-1:** $2500^3$ gas cells and $2500^3$ dark matter particles in a $205\,h^{-1}\,\mathrm{Mpc}$ ($302.6\,\mathrm{Mpc}$) periodic box, with baryonic particle mass $m_{\rm b} = 7.44\times 10^6\,h^{-1}\,\mathrm{M}_\odot$, dark matter particle mass $m_{\rm dm} = 3.98\times 10^7\,h^{-1}\,\mathrm{M}_\odot$, and softening length $\epsilon = 1.0\,h^{-1}\,\mathrm{kpc}$; yields $>2{,}500$ central haloes with $M_{500{\rm crit}} \geq 10^{13}\,M_\odot$ and $>150$ clusters above $10^{14}\,M_\odot$ at $z = 0$.[^springel-2018][^pop-2022]
  - **TNG100-1:** $1820^3$ gas cells and $1820^3$ dark matter particles in a $75\,h^{-1}\,\mathrm{Mpc}$ ($110.7\,\mathrm{Mpc}$) periodic box, with $m_{\rm b} = 9.44\times 10^5\,h^{-1}\,\mathrm{M}_\odot$, $m_{\rm dm} = 5.06\times 10^6\,h^{-1}\,\mathrm{M}_\odot$, and $\epsilon = 0.5\,h^{-1}\,\mathrm{kpc}$.[^springel-2018]
  - **Physics & Cosmology:** Moving-mesh hydrodynamics via **AREPO** (`entities/arepo`, candidate), ideal MHD, revised galactic winds, low-accretion-rate kinetic AGN feedback, matched DMO counterparts, and **Planck Collaboration / CMB** (`entities/planck`, candidate) cosmological parameters.[^springel-2018]

## Relevance
IllustrisTNG serves as a primary theoretical laboratory across weak lensing, galaxy clustering, and cluster astrophysics:

- **Matter clustering and baryonic feedback:** Baryonic physics in IllustrisTNG increases small-scale dark matter clustering and damps the total matter power spectrum by $20\%$ up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$, while reproducing low-redshift **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) galaxy clustering at $z \simeq 0.1$ across stellar mass and colour.[^springel-2018] Mock thermal SZ (tSZ) cluster mass calibrations ($\langle M | Y_{500c} \rangle$ for $M_{500c} > 1.13 \times 10^{14}\,M_\odot$ with $5\%$ mass-calibration uncertainty) built on IllustrisTNG and **Magneticum** (`entities/magneticum`, candidate) validate dark matter + baryon (DMB) **Halo model** (`concepts/halo-model`, candidate) constraints on matter clustering suppression at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$.[^to-2024b]
- **Cluster matter profiles and self-similarity:** In IllustrisTNG300-1 (alongside **Magneticum** (`entities/magneticum`, candidate) Box1), rescaling cluster **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) profiles $\Delta\Sigma(R)$ by $R_{\mathrm{200c}}$ and $\rho_{\mathrm{crit}}(z)$ to $\widetilde{\Delta\Sigma}(R/R_{\mathrm{200c}}) = \Delta\Sigma(R/R_{\mathrm{200c}}) / (R_{\mathrm{200c}}\rho_{\mathrm{crit}})$ reduces RMS/fractional variation by $\approx 6\times$ with redshift and $\approx 23\times$ with mass (down to $\approx 1\%$ with mass), underpinning self-similar Bayesian weak-lensing mass calibration.[^singh-2025]
- **X-ray and SZ scaling relations:** Mock $0.5$–$10\,$keV observations of $>30{,}000$ TNG300 haloes convolved with the **Chandra X-ray Observatory** (`entities/chandra`, candidate) ACIS-I response reveal an AGN-driven break in X-ray and tSZ scaling relations between $M_{500{\rm crit}} \sim 3\times 10^{13}\,M_\odot$ and $2\times 10^{14}\,M_\odot$, while recovering a high-mass $Y_{\rm SZ}$–$M$ smoothly broken power-law slope ($\alpha_{\rm SBPL,2}^{\rm SIM} = 1.687 \pm 0.015$) consistent with the self-similar $5/3$ expectation.[^pop-2022]
- **Baryon gas fraction and galaxy-evolution tensions:** When compared against model-independent radial gas fraction profiles $f_{\rm gas}(R)$ from DESI DR2 galaxy-galaxy lensing (**HSC Y3** (`entities/hsc-y3`, candidate)) and ACT DR6 kinetic SZ (kSZ) measurements, TNG300-1 and Illustris-1 bracket the observed small-scale gas distribution from above and below, respectively.[^liu-2026b] Similarly, against **MaNGA** (`entities/manga`, candidate) DR17 ($6{,}709$ galaxies) and **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate)/kSZ hot gas fractions ($\approx 20\text{--}40\%$ of the cosmic baryon fraction within $R_{200}$ for $M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$), IllustrisTNG100 reproduces the star-forming main sequence, green valley fraction ($28\%$), and stellar-to-halo mass relation, but retains too much hot gas in massive groups and poor clusters and produces a stellar-mass-driven horizontal AGN accretion-rate gradient across $\mathrm{SFR}$--$M_\star$ instead of the observed vertical SFR-axis gradient.[^mazengo-2026]

## Related
- **Magneticum** (`entities/magneticum`, candidate) — Hydrodynamical simulation suite compared alongside IllustrisTNG in DMB baryonic feedback validation, cluster $\widetilde{\Delta\Sigma}$ self-similarity tests, and AGN feedback / gas-fraction benchmarks.[^to-2024b][^singh-2025][^mazengo-2026]
- **SIMBA** (`entities/simba`, candidate) — Hydrodynamical simulation suite compared with IllustrisTNG on radial kSZ/GGL gas fractions and MaNGA/eROSITA AGN feedback trade-offs.[^liu-2026b][^mazengo-2026]
- **FLAMINGO** (`entities/flamingo`, candidate) — Large-volume cosmological hydrodynamical simulation suite calibrated directly to $z \approx 0.1\text{--}0.3$ cluster gas fractions and compared alongside IllustrisTNG against DESI×HSC×ACT gas-fraction profiles.[^schaye-2023][^liu-2026b]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — Low-redshift ($z \simeq 0.1$) galaxy clustering reference matched by IllustrisTNG.[^springel-2018]
- **Chandra X-ray Observatory** (`entities/chandra`, candidate) — ACIS-I instrumental response used to generate mock X-ray spectra from TNG300 haloes.[^pop-2022]
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray cluster and group gas-fraction benchmark against which IllustrisTNG100 retains excess hot gas in massive groups and poor clusters.[^mazengo-2026]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — Cluster lensing observable whose rescaled self-similarity is demonstrated in TNG300-1.[^singh-2025]
- **Halo model** (`concepts/halo-model`, candidate) — Dark matter + baryon halo model validated on IllustrisTNG mock tSZ cluster mass calibrations.[^to-2024b]

## Source History
- [liu-2026b](../sources/liu-2026b.md) — Compares TNG300-1 and Illustris-1 against model-independent DESI DR2 × HSC Y3 × ACT DR6 radial $f_{\rm gas}(R)$ measurements, showing they bracket the data from above and below at small radii.[^liu-2026b]
- [mazengo-2026](../sources/mazengo-2026.md) — Evaluates IllustrisTNG100 against MaNGA DR17 galaxy demographics, multi-wavelength AGN activity, and eROSITA/kSZ hot gas fractions.[^mazengo-2026]
- [kleinebreil-2025](../sources/kleinebreil-2025.md) — Calibrates weak-lensing masses of eRASS1 clusters in KiDS-1000 with cross-survey consistency checks against **DES Year 3** (`entities/des-y3`, candidate) and HSC-Y3.[^kleinebreil-2025]
- [singh-2025](../sources/singh-2025.md) — Demonstrates approximate self-similarity of rescaled cluster matter profiles $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ in IllustrisTNG300-1 and Magneticum Box1.[^singh-2025]
- [to-2024b](../sources/to-2024b.md) — Validates a DMB halo model for constraining baryonic modulation of matter clustering using mock tSZ cluster mass calibrations from IllustrisTNG and Magneticum.[^to-2024b]
- [schaye-2023](../sources/schaye-2023.md) — Introduces the FLAMINGO large-volume hydrodynamical simulation suite calibrated to the $z=0$ stellar mass function and $z \approx 0.1\text{--}0.3$ cluster gas fractions.[^schaye-2023]
- [pop-2022](../sources/pop-2022.md) — Analyzes X-ray and thermal SZ scaling relations for $>30{,}000$ TNG300 haloes using smoothly broken power-law fits and mock *Chandra* observations.[^pop-2022]
- [springel-2018](../sources/springel-2018.md) — Presents the TNG300 and TNG100 simulation specifications and first results on non-linear matter and galaxy clustering.[^springel-2018]

[^kleinebreil-2025]: The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3. Kleinebreil, F.. 2025.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. Liu, R. Henry. 2026.
[^mazengo-2026]: What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba. Mazengo, D. T.. 2026.
[^pop-2022]: Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations. Ana-Roxana Pop. 2022.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. Schaye, Joop. 2023.
[^singh-2025]: Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors. Singh, A.. 2025.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. Springel, Volker. 2018.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
