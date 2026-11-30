---
type: Source
title: "Physical Models of Galaxy Formation in a Cosmological Framework"
description: "Annual Review of Astronomy and Astrophysics synthesis of semi-analytic models and cosmological hydrodynamic simulations of galaxy formation from Cosmic Noon (z ~ 2-3) to the present."
tags: ["galaxy-formation", "cosmological-simulations", "semi-analytic-models"]
aliases: ["2015ARA&A..53...51S", "1412.2712"]
bibcode: "2015ARA&A..53...51S"
arxiv: "1412.2712"
doi: "10.1146/annurev-astro-082812-140951"
year: 2015
first_author: "Somerville, Rachel S."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015ARA&A..53...51S"
sources:
  - id: "raw"
    resource: "../../raw/2015ARA&A..53...51S"
    title: "Physical Models of Galaxy Formation in a Cosmological Framework"
    author: "human:somerville"
    last_modified: "2015-01-01T00:00:00Z"
---

# Somerville (2015): Physical Models of Galaxy Formation in a Cosmological Framework

## Summary

This review examines the status of physically motivated cosmological models of galaxy formation—specifically semi-analytic models (SAMs) and numerical hydrodynamic simulations—within the Cold Dark Matter ($\Lambda$CDM) paradigm.[^raw] It evaluates how well these complementary approaches reproduce observed global distribution functions, scaling relations, galaxy demographics, and structural-kinematic scaling relations from roughly Cosmic High Noon ($z \sim 2$--$3$) to $z \sim 0$.[^raw]

Although minor discrepancies persist, the review highlights a remarkable convergence across different modeling methodologies on a core set of physical processes required to shape galaxy properties.[^raw] These core ingredients include smooth cosmological gas accretion, efficient star-formation-driven outflows at low masses, supermassive black hole (SMBH) feedback that quenches star formation in massive galaxies, merger-driven morphological transformation, and environmental processes acting on satellite galaxies.[^raw] Because genuinely *ab initio* simulations spanning sub-parsec stellar/black-hole scales to megaparsec cosmic-web scales remain infeasible, cosmological models rely on phenomenological sub-grid prescriptions calibrated to observations, while emerging zoom-in simulations and next-generation gas-probing facilities promise to place these recipes on a firmer physical footing.[^raw]

## Key Claims & Measurements

- Wide-field surveys sample millions of nearby galaxies spanning roughly six orders of magnitude in stellar mass, while medium-deep surveys sample tens of thousands of galaxies out to $z \sim 6$ and ultra-deep surveys identify hundreds to thousands of candidates at $z \sim 6$--$8$ (with a few lensing-cluster candidates at $z \sim 9$--$10$).[^raw]
- The comoving number density of massive galaxies ($M_* > M_{\rm char}$) increases rapidly from $z \sim 4$ to $z \sim 2$, then remains nearly constant or grows slowly from $z \sim 2$ to $z \sim 0$, whereas low-mass galaxies ($M_* < M_{\rm char}$) increase in number density more rapidly at $z \lesssim 1$--$2$ ("mass assembly downsizing").[^raw]
- The bimodal separation between star-forming ("blue cloud") and quiescent ("red sequence") galaxies is established at least up to $z \sim 2$ and possibly $z \sim 3$--$4$; since $z \sim 2$, the comoving number and mass density of quiescent galaxies has increased while that of star-forming galaxies has remained roughly constant or declined.[^raw]
- The normalization of the star-forming main sequence (SFMS) has declined by a factor of $\sim 20$ since $z \sim 2$, with a tight sequence already in place up to $z \sim 6$.[^raw]
- Gas-phase metallicities at fixed stellar mass (the mass-metallicity relation, MZR) were lower at high redshift, and cold gas fractions ($f_{\rm gas}$) have decreased significantly from $z \sim 2$ to the present, with second-parameter scatter correlations linking higher star formation rates and higher $\mathrm{H\,I}$ masses to lower metallicities.[^raw]
- Literature classifications dividing disk-dominated and spheroid-dominated galaxies adopt critical bulge-to-total ratios spanning $0.3 < (B/T)_{\rm crit} < 0.7$.[^raw]
- Classical bulges exhibit centrally concentrated light profiles with Sérsic indices $n_s \sim 2$--$3$ (compared to $n_s = 4$ for a de Vaucouleurs profile) and lie on the giant elliptical Fundamental Plane, whereas pseudobulges have disk-like profiles ($n_s \sim 1$) and follow distinct structural and SMBH-mass correlations.[^raw]
- Smooth gas accretion onto disks is expected to occur in diffuse phases at temperatures $T \sim 10^4\ \mathrm{K}$ to $T \sim 10^5\ \mathrm{K}$, making direct observational detection challenging.[^raw]

## Key Equations & Formalism

- Specific star formation rate (used alongside color-mass cuts to separate star-forming and quiescent galaxies):
  $$\mathrm{sSFR} \equiv \frac{\mathrm{SFR}}{M_*}$$
  where $\mathrm{SFR}$ is the star formation rate and $M_*$ is the galaxy stellar mass.[^raw]
- Cold gas fraction in the interstellar medium (ISM):
  $$f_{\rm gas} \equiv \frac{m_{\rm gas}}{M_*}$$
  where $m_{\rm gas}$ is the cold ISM gas mass and $M_*$ is the stellar mass.[^raw]
- Morphological classification threshold between disk-dominated and spheroid-dominated systems:
  $$0.3 < (B/T)_{\rm crit} < 0.7$$
  where $B/T$ is the bulge-to-total mass or light ratio.[^raw]
- Optical concentration proxy for galaxy morphology:
  $$C = \frac{r_{90}}{r_{50}}$$
  where $r_{90}$ and $r_{50}$ are the radii enclosing $90\%$ and $50\%$ of the galaxy light, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $M_{\rm char}$ | Characteristic turnover mass in the Schechter function | $M_\odot$ |
| $\mathrm{SFR}$ | Star formation rate | $M_\odot\ \mathrm{yr}^{-1}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ |
| $f_{\rm gas}$ | Cold ISM gas-to-stellar mass fraction ($m_{\rm gas}/M_*$) | dimensionless |
| $m_{\rm gas}$ | Cold interstellar medium gas mass | $M_\odot$ |
| $B/T$ | Bulge-to-total light or mass ratio | dimensionless |
| $B/D$ | Bulge-to-disk light or mass ratio | dimensionless |
| $n_s$ | Sérsic index of the radial surface-brightness profile | dimensionless |
| $r_s$ | Exponential disk scale radius | $\mathrm{kpc}$ |
| $r_e$ | Effective (half-light) radius of a spheroid | $\mathrm{kpc}$ |
| $V_{\rm rot}$ | Maximum disk rotation velocity (typically near $2r_s$) | $\mathrm{km\ s^{-1}}$ |
| $\sigma$ | Line-of-sight stellar velocity dispersion | $\mathrm{km\ s^{-1}}$ |

## Data, Mocks & Tools Used

- [Hubble Space Telescope (HST)](../entities/hst.md) — High-resolution rest-frame optical imaging (notably WFC3) used to measure galaxy structure and morphology back to $z \sim 2$--$3$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-field local-Universe galaxy survey providing distribution functions, color bimodality, and structural scaling constraints.[^raw]
- [Illustris](../entities/illustris.md) — Cosmological hydrodynamic simulation referenced in the model comparison figures.[^raw]
- [EAGLE](../entities/eagle.md) — Cosmological hydrodynamic simulation suite referenced in the model comparison figures.[^raw]

## Entities Mentioned

- [Hubble Space Telescope (HST)](../entities/hst.md) — Space observatory providing high-resolution imaging for high-redshift galaxy morphology and structure.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-field optical survey anchoring $z \sim 0$ galaxy demographics and scaling relations.[^raw]
- [James Webb Space Telescope (JWST)](../entities/jwst.md) — Upcoming space observatory highlighted for Integral Field Unit spectroscopy of winds and resolved stellar populations.[^raw]
- [Wide-Field Infrared Survey Telescope (WFIRST)](../entities/wfirst.md) — Upcoming wide-field imaging mission highlighted for mapping galaxy structure across diverse environments.[^raw]
- [Illustris](../entities/illustris.md) — Hydrodynamic simulation box visualized in the review figures.[^raw]
- [EAGLE](../entities/eagle.md) — Hydrodynamic simulation zoom-in visualized in the review figures.[^raw]
- **Atacama Large Millimeter/submillimeter Array (ALMA)** (`entities/alma`, candidate) — Sub-mm interferometer highlighted for probing cold ISM gas out to high redshifts.[^raw]

## Concepts Covered

- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Comoving number density of galaxies as a function of $M_*$, Schechter parameterization, and mass assembly downsizing.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Growth of the quiescent red sequence since $z \sim 2$ via internal SMBH feedback and environmental satellite processes.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Redshift estimation from multi-wavelength SED fitting for faint galaxy samples.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Stellar-driven outflows at low masses and AGN/SMBH feedback suppressing star formation at high masses.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Empirical galaxy-halo connection formalism listed among modeling tools.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Standard dark matter halo density profile referenced in cosmological modeling.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Correlations between galaxy morphology, quiescence, stellar mass, and large-scale environment.[^raw]

## Limitations & Caveats

- Because physical processes span sub-parsec stellar and SMBH scales to super-Mpc cosmological scales, all current cosmological models rely on phenomenological sub-grid prescriptions tuned to observations, raising concerns about predictive power.[^raw]
- Mainstream cosmological models often omit physical processes such as turbulence, magnetic fields, cosmic rays, and self-consistent radiative transfer, whose quantitative impact remains an active area of investigation.[^raw]
- Direct observational confirmation of key model mechanisms is difficult: smooth accretion ($T \sim 10^4$--$10^5\ \mathrm{K}$) is diffuse and hard to detect, multi-phase outflow mass-loss rates are uncertain, and AGN energy coupling efficiencies and merger rates are difficult to constrain directly.[^raw]
- At $z > 4$, stellar mass function estimates rely on rest-UV fluxes and are consequently less robust than rest-frame optical-NIR measurements at lower redshifts.[^raw]

## Key Figures

- `TreeVis_group_fancy.pdf` — Visualization of a dark matter halo merger tree structure used in galaxy formation modeling.[^raw]
- `eagle_zoom_reduced.png` — Zoom-in visualization from the EAGLE cosmological hydrodynamic simulation.[^raw]
- `illustris_box_z0124_4panel.png` — Four-panel visualization of the Illustris simulation box across cosmic epochs ($z = 0, 1, 2, 4$).[^raw]
- `mfcomp.png` — Comparison of model predictions for the galaxy stellar mass function.[^raw]
- `sfrcomp.png` — Comparison of model predictions for star formation rates.[^raw]
- `fgascomp.png` — Comparison of model predictions for galaxy cold gas fractions ($f_{\rm gas}$).[^raw]
- `zgascomp.png` — Comparison of model predictions for gas-phase metallicities.[^raw]
- `gasoline_sfh1.pdf` — Star formation history output from Gasoline hydrodynamic simulations.[^raw]
- `gasoline_vcirc1.pdf` — Circular velocity profile from Gasoline hydrodynamic simulations.[^raw]
- `h986_H2_pretty.pdf` — Visualization of molecular hydrogen ($\mathrm{H_2}$) gas distribution in a simulated galaxy.[^raw]
- `jjtot1.pdf` — Comparison of galaxy specific angular momentum relations.[^raw]

[^raw]: Somerville, Rachel S. (2015). "Physical Models of Galaxy Formation in a Cosmological Framework." 2015ARA&A..53...51S.
