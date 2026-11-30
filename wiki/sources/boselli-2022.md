---
type: Source
title: "Ram pressure stripping in high-density environments"
description: "Comprehensive review of ram pressure stripping across clusters and groups, synthesizing its hydrodynamical physics, multifrequency observational signatures, impact on galaxy ISM and star formation quenching, and the fate of stripped gas."
tags: ["galaxy-evolution", "ram-pressure-stripping", "intracluster-medium"]
aliases: ["2022A&ARv..30....3B", "2109.13614"]
bibcode: "2022A&ARv..30....3B"
arxiv: "2109.13614"
doi: "10.48550/arXiv.2109.13614"
year: 2022
first_author: "Boselli, Alessandro"
journal: "A&ARv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:18:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022A&ARv..30....3B"
sources:
  - id: "raw"
    resource: "../../raw/2022A&ARv..30....3B"
    title: "Ram pressure stripping in high-density environments"
    author: "human:boselli"
    last_modified: "2022-01-01T00:00:00Z"
---

# Boselli (2022): Ram pressure stripping in high-density environments

## Summary
This review examines ram pressure stripping (RPS)—the hydrodynamic drag exerted by the hot, dense intracluster medium (ICM) on galaxies moving at high velocities within cluster and group gravitational potentials—and its role in removing the interstellar medium (ISM) and quenching star formation in dense environments.[^raw] It contrasts hydrodynamic mechanisms (ram pressure, thermal evaporation, Rayleigh-Taylor and Kelvin-Helmholtz instabilities, and starvation/strangulation) against gravitational perturbations (tidal encounters and galaxy harassment), noting that gravitational forces act indifferently on dark matter, stars, gas, and dust, whereas hydrodynamic interactions directly perturb only the diffuse ISM.[^raw]

Combining analytical prescriptions, tuned hydrodynamic simulations, semi-analytic models, and deep multifrequency surveys of nearby clusters (Virgo, Fornax, Coma, Norma, and A1367) alongside higher-redshift systems, the review tracks RPS across gas phases (cold atomic, molecular, ionised, and hot), magnetic fields, cosmic rays, and stellar populations.[^raw] It also compiles a catalog of 74 galaxies undergoing RPS across Virgo, Norma, Coma, and A1367, and evaluates the fate of stripped material and its contribution to ICM enrichment.[^raw]

## Key Claims & Measurements
- Galaxies in rich clusters move at typical velocity dispersions $\sigma \simeq 500\text{--}1000\text{ km s}^{-1}$ through an ICM with $T_{\rm ICM} \simeq 10^7\text{--}10^8\text{ K}$ and $n_{\rm ICM} \sim 10^{-4}\text{--}10^{-2}\text{ cm}^{-3}$ ($\rho_{\rm ICM} \simeq 10^{-3}\text{ cm}^{-3}$ typical).[^raw]
- Ram pressure of the ICM originates primarily from ions (mainly protons), with a negligible contribution from electrons, whereas ICM thermal pressure receives roughly equal contributions from free electrons and ions.[^raw]
- Adopting $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_{\rm M} = 0.3$, and $\Omega_\Lambda = 0.7$, the reference systems span from a Fornax-like group ($r_{200} = 0.70\text{ Mpc}$, $M_{200} = 0.39 \times 10^{14} M_\odot$) and Virgo ($D_L = 16.5\text{ Mpc}$, $r_{200} = 0.974\text{ Mpc}$, $M_{200} = 1.06 \times 10^{14} M_\odot$) to A1367 ($D_L = 92.2\text{ Mpc}$, $r_{200} = 1.41\text{ Mpc}$, $M_{200} = 3.26 \times 10^{14} M_\odot$), Norma ($D_L = 69.6\text{ Mpc}$, $r_{200} = 1.80\text{ Mpc}$, $M_{200} = 6.75 \times 10^{14} M_\odot$), and Coma ($D_L = 100\text{ Mpc}$, $r_{200} = 1.97\text{ Mpc}$, $M_{200} = 8.90 \times 10^{14} M_\odot$).[^raw]
- For NFW cluster halos, overdensity radius ratios are $r_{2500}/r_{500} = 0.405$, $r_{500}/r_{200} = 0.638$, and $r_{200}/r_{101} = 0.730$ for concentration $c_{200} = 3$, and $0.479$, $0.677$, and $0.755$, respectively, for $c_{200} = 8$.[^raw]
- The compiled sample of nearby RPS galaxies includes 74 systems across four clusters: 24 in Virgo ($\log(M_{\rm star}/M_\odot) = 7.89\text{--}10.98$, $R/r_{200} = 0.27\text{--}1.36$, $\mathrm{HI\text{-}def}$ up to $>2.36$), 2 in Norma ($R/r_{200} = 0.13\text{--}0.18$, $n_{\rm e} = 8.5\text{--}12.0 \times 10^{-4}\text{ cm}^{-3}$), 35 in Coma ($\log(M_{\rm star}/M_\odot) = 7.39\text{--}11.34$, $R/r_{200} = 0.10\text{--}1.40$, $n_{\rm e}$ up to $25.9 \times 10^{-4}\text{ cm}^{-3}$), and 13 in A1367 ($\log(M_{\rm star}/M_\odot) = 8.78\text{--}10.53$, $R/r_{200} = 0.05\text{--}2.24$, $n_{\rm e}$ up to $48.1 \times 10^{-4}\text{ cm}^{-3}$).[^raw]
- On stellar scales, RPS also operates on individual evolved stars such as Mira, which exhibits a $4\text{ pc}$ $\mathrm{H}_2$ tail under a ram pressure of $\sim 1.3 \times 10^{-11}\text{ dyn}$.[^raw]

## Key Equations & Formalism
- **Ram pressure:**
  $$P = \rho_{\rm ICM} V^2$$
  where $\rho_{\rm ICM}$ is the ICM mass density and $V$ is the galaxy velocity relative to the ICM (normal to the gas cloud surface).[^raw]
- **Thin-disc gravitational potential and local stripping condition:**
  $$\Phi(R,z) = -\frac{G M_{\rm star}}{\sqrt{R^2 + (a+z)^2}}$$
  $$P \geq \Sigma_{\rm gas} \left|\frac{\partial \Phi(R,z)}{\partial z}\right|_{\rm max} = G \Sigma_{\rm gas} M_{\rm star} \left|\frac{a+z}{(R^2+(a+z)^2)^{3/2}}\right|_{\rm max}$$
  where $M_{\rm star}$ is the stellar mass, $a \geq 0$ is the radial scale-length, $z$ is the height perpendicular to the disc, and $\Sigma_{\rm gas}$ is the gas surface density.[^raw]
- **Gunn & Gott (1972) instantaneous stripping criterion:**
  $$\rho_{\rm ICM} V_{\perp}^2 > 2\pi G \Sigma_{\rm star} \Sigma_{\rm gas} = \frac{v_{\rm rot}^2 \Sigma_{\rm gas}}{R_{\rm gal}}$$
  where $V_{\perp}$ is the velocity component perpendicular to the disc plane, $\Sigma_{\rm star} = v_{\rm rot}^2 / (2\pi G R_{\rm gal})$ from virial equilibrium, $v_{\rm rot}$ is the rotational velocity, and $R_{\rm gal}$ is the disc scale radius.[^raw]
- **Cluster overdensity mass and NFW halo profile:**
  $$M_{\Delta} = \Delta \frac{4}{3} \pi r_{\Delta}^{3} \rho_{\rm crit}(z), \qquad \rho(r) = \rho_{\rm crit} \frac{\delta_{\rm c}}{(r/r_{\rm s})(1+r/r_{\rm s})^2}$$
  with $\delta_{\rm c} = \frac{200}{3} \frac{c^3}{\ln(1+c) - c/(1+c)}$, $c = r_{200}/r_{\rm s}$, and $M_{200} = 1.14 \times 10^{14} M_\odot (r_{200}/\mathrm{Mpc})^3 E(z)^2$ where $E(z)^2 = \Omega_{\rm M}(1+z)^3 + \Omega_\Lambda$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P$ | Ram pressure exerted by the ICM | $\mathrm{dyn\ cm^{-2}}$ |
| $\rho_{\rm ICM}$, $n_{\rm ICM}$ | ICM mass density and number density | $\mathrm{g\ cm^{-3}}$, $\mathrm{cm^{-3}}$ |
| $T_{\rm ICM}$ | ICM temperature | $\mathrm{K}$ (or $\mathrm{keV}$) |
| $V$, $V_{\perp}$ | Galaxy velocity relative to the ICM (total and disc-normal) | $\mathrm{km\ s^{-1}}$ |
| $\Sigma_{\rm star}$, $\Sigma_{\rm gas}$ | Stellar and total gas surface densities | $M_\odot\ \mathrm{pc^{-2}}$ |
| $v_{\rm rot}$ | Galaxy rotational velocity | $\mathrm{km\ s^{-1}}$ |
| $R_{\rm gal}$ | Galaxy disc scale radius | $\mathrm{kpc}$ |
| $r_{\Delta}$, $M_{\Delta}$ | Cluster radius and mass enclosing $\Delta \rho_{\rm crit}(z)$ (e.g., $r_{200}$, $M_{200}$) | $\mathrm{Mpc}$, $M_\odot$ |
| $c_{200}$, $r_{\rm s}$ | NFW concentration ($r_{200}/r_{\rm s}$) and scale radius | dimensionless, $\mathrm{Mpc}$ |
| $n_{\rm e}$ | Local ICM electron number density | $10^{-4}\ \mathrm{cm^{-3}}$ |
| $\mathrm{HI\text{-}def}$ | Neutral atomic hydrogen deficiency parameter | dimensionless (dex) |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — Cited (`Planck13`) for Coma cluster mass parameters.[^raw]
- **VESTIGE** (`entities/vestige`, candidate) — Deep narrow-band H$\alpha$ imaging survey of the Virgo cluster used for RPS tail and archival analyses.[^raw]
- **VIVA** (`entities/viva`, candidate) — VLA Imaging of Virgo in Atomic gas survey providing HI morphology and deficiency measurements.[^raw]
- **NGVS** (`entities/ngvs`, candidate), **GUViCS** (`entities/guvics`, candidate), **HeViCS** (`entities/hevics`, candidate), **ACSVCS** (`entities/acsvcs`, candidate) — Optical, UV, and FIR surveys of the Virgo cluster.[^raw]
- **Fornax surveys** (`entities/meerkat-fornax-survey`, candidate; `entities/fornax3d`, candidate; `entities/fds`, candidate; `entities/alfocs`, candidate; `entities/ngfs`, candidate; `entities/hefocs`, candidate; `entities/acsfcs`, candidate; `entities/fcos`, candidate) — Multifrequency surveys of the Fornax cluster.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — Source for Coma $M_{200}$ mass estimate in Table 1.[^raw]
- **VESTIGE** (`entities/vestige`, candidate) — Virgo H$\alpha$ survey referenced in the introduction and acknowledgements.[^raw]
- **VIVA** (`entities/viva`, candidate) — Virgo HI survey referenced in the introduction.[^raw]

## Concepts Covered
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Central physical mechanism reviewed across analytical theory, simulations, and observations.[^raw]
- [Galaxy Morphology-Density Relation](../concepts/morphology-density-relation.md) — Observational context motivating environmental quenching and gas stripping studies.[^raw]
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Star formation cessation driven by ISM removal and gas infall suppression.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Analytic dark matter halo profile used to relate cluster overdensity radii ($r_{2500}$, $r_{500}$, $r_{200}$, $r_{101}$) and masses.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Mentioned as an alternative characteristic cluster boundary alongside virial overdensity radii.[^raw]

## Limitations & Caveats
- Multiple perturbing mechanisms (RPS, tidal interactions, harassment, thermal evaporation, and starvation) operate simultaneously with additive effects in clusters and groups, complicating the isolation of RPS as the sole driver, especially in loose/compact groups and high-redshift assembling clusters (pre-processing).[^raw]
- Second-order effects of RPS—such as induced star formation in compressed ISM layers, perturbation of stellar winds from evolved stars, and mild heating of stellar discs in low-mass dwarf systems—blur the strict separation between pure gas-only hydrodynamic stripping and stellar perturbations.[^raw]
- Note on source excerpt: the middle sections of the paper text (Sections 2.2 through 7/8) were truncated in the provided input, limiting extracted quantitative claims to Sections 1–2.1 and Tables 1–2.[^raw]

## Key Figures
- `N4569_image.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `NGC4438_rgb_cut.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `NGC4569_rgb_cut.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `RPS_AGN_frac_review.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `SAM_RPS_profile.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `acc.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `den.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `gas_phase.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `mainall.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `modellorho.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `phase.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `profili.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `ramnew.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]
- `trunc.pdf` — Figure in the raw source (caption not included in provided excerpt).[^raw]

[^raw]: Boselli, Alessandro (2022). "Ram pressure stripping in high-density environments." 2022A&ARv..30....3B.
