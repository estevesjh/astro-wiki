---
type: Entity
title: "Gadget2"
description: "Cosmological N-body simulation code used to evolve particle boxes for calibrating dark matter halo density profiles and concentration-mass-redshift relations."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:23:24Z }
sources:
  - id: "duffy-2008"
    resource: "../sources/duffy-2008.md"
    title: "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology"
    author: "human:duffy-alan-r"
    last_modified: 2008-01-01T00:00:00Z
---

# Gadget2

## Overview
**Gadget2** is a cosmological $N$-body simulation code used to evolve dark matter particle distributions in expanding $\Lambda$CDM volumes.[^duffy-2008] In the compiled corpus, it was employed to run a suite of three $512^3$-particle simulations (*L025*, *L100*, and *L400* with box sizes of 25, 100, and $400\,h^{-1}\mathrm{Mpc}$) in the [WMAP](../entities/wmap.md) year 5 (WMAP5) cosmology to quantify dark matter halo concentrations across four orders of magnitude in mass ($10^{11}\text{--}10^{15}\,h^{-1}\mathrm{M}_\odot$) and redshifts $z = 0\text{--}2$.[^duffy-2008]

## Key Facts
- **Subtype:** code[^duffy-2008]
- **Domain:** Cosmological $N$-body simulations and dark matter halo structure[^duffy-2008]
- **Key Specifications:** Used to evolve $512^3$-particle boxes (*L025*, *L100*, *L400*) in a WMAP5 CMB-only flat $\Lambda$CDM cosmology ($[\Omega_m, \Omega_b, \Omega_\Lambda, h, \sigma_8, n_{\rm s}] = [0.258, 0.0441, 0.742, 0.719, 0.796, 0.963]$), yielding 1,269 default haloes ($\ge 10^4$ particles within $r_{\rm vir}$ and convergence radius $< 0.05\,r_{\rm vir}$) and 561 dynamically relaxed haloes at $z = 0$.[^duffy-2008]

## Relevance
Simulations run with Gadget2 provide the resolved dark matter halo populations needed to fit **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) and Einasto density profiles across multiple overdensity definitions ($M_{\rm vir}$, $M_{200}$, and $M_{\rm mean}$).[^duffy-2008] The WMAP5 Gadget2 suite demonstrated that lower $\sigma_8$ ($0.796$ versus $0.9$ in WMAP1) delays halo formation and lowers $z = 0$ concentrations by 16 per cent at $10^{14}\,h^{-1}\mathrm{M}_\odot$ to 23 per cent at $10^{11}\,h^{-1}\mathrm{M}_\odot$ relative to the WMAP1 **Millennium Simulation** (`entities/millennium`, candidate), while also revealing tensions with higher NFW concentrations inferred from $z \approx 0.1$ X-ray observations of galaxy groups and clusters.[^duffy-2008] These outputs were further used to recalibrate semi-empirical NFW and Eke, Navarro & Steinmetz (ENS) formation-time concentration prescriptions.[^duffy-2008]

## Related
- [WMAP](../entities/wmap.md) — supplies the WMAP5 cosmological parameters used in the Gadget2 simulation suite[^duffy-2008]
- **Millennium Simulation** (`entities/millennium`, candidate) — WMAP1 simulation benchmark against which WMAP5 Gadget2 halo concentrations were compared[^duffy-2008]
- **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) — density profile fitted to simulated Gadget2 haloes to measure $c(M, z)$[^duffy-2008]

## Source History
- [duffy-2008](../sources/duffy-2008.md) — used Gadget2 to run the *L025*, *L100*, and *L400* WMAP5 $N$-body simulations and calibrate the $c(M, z)$ relation[^duffy-2008]

[^duffy-2008]: Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology. human:duffy-alan-r. 2008.
