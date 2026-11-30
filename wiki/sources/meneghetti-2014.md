---
type: Source
title: "The MUSIC of CLASH: predictions on the concentration-mass relation"
description: "Uses 1419 cluster-sized halos from the non-radiative MUSIC-2 simulations and synthetic Chandra X-ray images to predict the concentration-mass relation, projection biases, and orientation bias of the CLASH cluster sample."
tags: ["cluster-cosmology", "concentration-mass-relation", "strong-lensing"]
aliases: ["2014ApJ...797...34M", "1404.1384"]
bibcode: "2014ApJ...797...34M"
arxiv: "1404.1384"
doi: ""
year: 2014
first_author: "M. Meneghetti"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014ApJ...797...34M"
sources:
  - id: "raw"
    resource: "../../raw/2014ApJ...797...34M"
    title: "The MUSIC of CLASH: predictions on the concentration-mass relation"
    author: "human:meneghetti"
    last_modified: "2014-01-01T00:00:00Z"
---

# M. Meneghetti (2014): The MUSIC of CLASH: predictions on the concentration-mass relation

## Summary

Meneghetti et al. (2014) investigate the expected concentration-mass ($c$–$M$) relation and selection biases of the CLASH galaxy cluster sample using 1419 cluster-sized halos ($M_{\mathrm{vir}} > 2 \times 10^{14}\,h^{-1}\,M_\odot$) from the non-radiative {\tt MUSIC-2} N-body/SPH re-simulations across four redshift snapshots ($z = 0.250, 0.333, 0.429$, and $0.667$) drawn from the $(1\,h^{-1}\,\mathrm{Gpc})^3$ MultiDark volume.[^raw] The authors fit both 3D density profiles and 2D projected surface-density profiles with Navarro-Frenk-White (NFW), generalized NFW (gNFW), and Einasto models, and combine these with lensing-like fits from Vega et al. (in prep.) using the same fitting pipeline as Merten et al. (2014).[^raw]

To replicate the X-ray morphological selection of CLASH, the authors generate synthetic {\em Chandra} observations along three orthogonal lines of sight for halos above the completeness limit using the X-MAS simulator, and compute a global X-ray regularity parameter $M$ from five morphological estimators.[^raw] Selecting simulated halos that match the X-ray regularity distribution of CLASH yields a sample that is $\sim 70\%$ relaxed yet still includes un-relaxed systems aligned along the line of sight, resulting in a $\sim 11 \pm 3\%$ higher average 2D concentration than the full simulated halo sample and an expected NFW concentration range of $[3$–$6]$ with a modest orientation bias.[^raw]

## Key Claims & Measurements

- **Simulated sample and cosmology:** 1419 halos with $M_{\mathrm{vir}} > 2 \times 10^{14}\,h^{-1}\,M_\odot$ across $z = 0.250, 0.333, 0.429, 0.667$ in a WMAP7+BAO+SNIa cosmology ($\Omega_M = 0.27$, $\Omega_b = 0.0469$, $\Omega_\Lambda = 0.73$, $\sigma_8 = 0.82$, $n = 0.95$, $h = 0.7$), with particle masses $m_{\mathrm{DM}} = 9.01 \times 10^8\,h^{-1}\,M_\odot$ and $m_{\mathrm{SPH}} = 1.9 \times 10^8\,h^{-1}\,M_\odot$ and $6\,h^{-1}\,\mathrm{kpc}$ gravitational softening.[^raw]
- **Completeness mass limits:** $M_{\mathrm{vir}} = (6.3, 6.4, 6.0, 3.9) \times 10^{14}\,h^{-1}\,M_\odot$ and $M_{200} = (4.3, 5.1, 5.0, 4.0) \times 10^{14}\,h^{-1}\,M_\odot$ at $z = (0.250, 0.333, 0.429, 0.667)$, containing 128, 97, 80, and 89 halos above the limits, respectively.[^raw]
- **Profile shapes (3D vs. 2D):** A large fraction of {\tt MUSIC-2} halos (especially un-relaxed systems) are better fit by gNFW and Einasto profiles than by NFW, with Einasto fitting slightly better than gNFW.[^raw] In 2D projection, the inner logarithmic slope from gNFW fits is $\sim 15\%$ smaller on average than in 3D, with $\sim 15\%$ of halos having inner slopes $< 0.5$.[^raw]
- **Mass and concentration offsets:** Projected 2D lensing-like mass estimates are biased low by $< 5\%$ on average relative to true 3D masses—roughly $50\%$ smaller than semi-analytical expectations for randomly oriented prolate halos—and even smaller for relaxed halos.[^raw] Einasto concentrations are $10$–$15\%$ smaller than NFW and gNFW concentrations.[^raw]
- **Intrinsic and strong-lensing $c$–$M$ relations:** The intrinsic 3D NFW $c$–$M$ relation shows weak redshift evolution and a slightly higher normalization than other literature relations, while strong-lensing-selected subsamples exhibit a steeper slope and higher normalization across all profile models.[^raw]
- **X-ray regularity selection and CLASH predictions:** Selecting halos with X-ray regularity $M$ matching the CLASH median boosts the measured 2D concentration by $\sim 11 \pm 3\%$ relative to the full sample; the X-ray-selected sample is $\sim 70\%$ relaxed, contains only $8\%$ of halos lacking extended critical lines for $z \sim 2$ sources, and scales as $c \propto M^{-0.16 \pm 0.11}$ for NFW over $2 \times 10^{14} \lesssim M_{200} \lesssim 10^{15}\,h^{-1}\,M_\odot$.[^raw]
- **Individual CLASH cluster predictions and orientation bias:** Matching simulated projections to individual CLASH clusters by X-ray morphology predicts NFW concentrations in $[3$–$6]$ with mean $3.87$, standard deviation $0.61$, median $3.76$, and interquartile range $3.62$–$3.93$.[^raw] The mean/median angle between the halo major axis and the line of sight is $54^\circ$, indicating a modest orientation bias.[^raw]

## Key Equations & Formalism

- **Navarro-Frenk-White (NFW) density profile:**
  $$\rho(r) = \frac{\rho_s}{(r/r_s)(1+r/r_s)^2}$$
  where $\rho_s$ is the characteristic density and $r_s$ is the scale radius of the halo.[^raw]
- **Halo concentration definition:**
  $$c_\Delta = \frac{r_\Delta}{r_s}$$
  where $r_\Delta$ is the radius enclosing a mean overdensity $\Delta$ (such as $\Delta = 200$ or $\Delta_{\mathrm{vir}}$) above the critical density of the universe $\rho_{\mathrm{crit}}(z)$.[^raw]
- **Expected NFW concentration-mass scaling for CLASH-like clusters:**
  $$c \propto M^{-0.16 \pm 0.11}$$
  valid over $2 \times 10^{14} \lesssim M_{200} \lesssim 10^{15}\,h^{-1}\,M_\odot$ after accounting for projection and X-ray selection effects.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho(r)$ | Three-dimensional halo mass density profile | mass per unit volume |
| $\rho_s$ | NFW characteristic scale density | same units as $\rho(r)$ |
| $r_s$ | NFW scale radius | $h^{-1}\,\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $c_\Delta$ | Halo concentration at overdensity $\Delta$, $r_\Delta / r_s$ | dimensionless |
| $r_{200}$ | Radius enclosing mean overdensity $200\,\rho_{\mathrm{crit}}(z)$ | $h^{-1}\,\mathrm{Mpc}$ |
| $M_{200}$ | Halo mass enclosed within $r_{200}$ | $h^{-1}\,M_\odot$ |
| $M_{\mathrm{vir}}$ | Virial mass enclosed within the virial radius | $h^{-1}\,M_\odot$ |
| $\Delta_{\mathrm{vir}}$ | Virial overdensity relative to $\rho_{\mathrm{crit}}(z)$ | dimensionless |
| $\rho_{\mathrm{crit}}(z)$ | Critical density of the universe at redshift $z$ | mass per unit volume |
| $M$ | Global X-ray regularity parameter (five-parameter composite) | dimensionless |
| $m_{\mathrm{DM}}$ | Dark matter particle mass in {\tt MUSIC-2} | $9.01 \times 10^8\,h^{-1}\,M_\odot$ |
| $m_{\mathrm{SPH}}$ | SPH gas particle mass in {\tt MUSIC-2} | $1.9 \times 10^8\,h^{-1}\,M_\odot$ |

## Data, Mocks & Tools Used

- [Chandra](../entities/chandra.md) — X-ray observatory whose morphological criteria define the CLASH X-ray-selected sample and whose observations are simulated with X-MAS.[^raw]
- [CLASH](../entities/clash.md) — 20-cluster X-ray-selected sample whose lensing concentrations and masses are modeled and compared against companion observational papers.[^raw]
- **MUSIC-2** (`entities/music-2`, candidate) — Non-radiative N-body/SPH zoom-in simulation suite providing 1419 cluster halos across $0.250 \leq z \leq 0.667$.[^raw]
- [MultiDark](../entities/multidark.md) — Parent $2048^3$-particle $(1\,h^{-1}\,\mathrm{Gpc})^3$ dark-matter-only cosmological simulation from which {\tt MUSIC-2} halos were drawn.[^raw]
- **GADGET** (`entities/gadget`, candidate) — Parallel TREEPM+SPH code used to run the {\tt MUSIC-2} re-simulations.[^raw]
- **ART** (`entities/art`, candidate) — Adaptive Refinement Tree code used to run the parent MultiDark simulation.[^raw]
- **X-MAS** (`entities/x-mas`, candidate) — X-ray image simulator used to generate synthetic {\em Chandra} observations of {\tt MUSIC-2} halos.[^raw]

## Entities Mentioned

- [Chandra](../entities/chandra.md) — Target X-ray observatory for morphological selection and synthetic image generation.
- [CLASH](../entities/clash.md) — Cluster Lensing And Supernova survey with Hubble; reference observational cluster sample.
- **MUSIC-2** (`entities/music-2`, candidate) — Hydrodynamical zoom-in simulation suite of massive clusters.
- [MultiDark](../entities/multidark.md) — Parent cosmological N-body simulation box.
- **MareNostrum Universe** (`entities/marenostrum-universe`, candidate) — Cosmological simulation compared for strong-lensing cluster orientation bias.
- **GADGET** (`entities/gadget`, candidate) — Simulation code for {\tt MUSIC-2} re-simulations.
- **ART** (`entities/art`, candidate) — Simulation code for MultiDark.
- **X-MAS** (`entities/x-mas`, candidate) — Synthetic X-ray observation simulator.

## Concepts Covered

- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Primary radial density model (alongside gNFW and Einasto) used to parameterize 3D and 2D halo profiles.
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Scaling of halo concentration with mass and redshift in 3D, 2D projection, strong-lensing, and X-ray-selected samples.
- **Strong Gravitational Lensing** (`concepts/strong-lensing`, candidate) — Selection of halos by Einstein radius and critical lines, and its impact on $c$–$M$ slope and normalization.
- [Projection Effects](../concepts/projection-effects.md) — Triaxiality and line-of-sight projection effects biasing 2D masses low by $<5\%$ and flattening inner gNFW slopes.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussion of over-cooling in radiative runs without AGN feedback motivating the use of non-radiative {\tt MUSIC-2} runs.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context of galaxy clusters as tracers of the exponential tail of the mass function and structure formation.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Sensitivity of cluster abundance to cosmological parameters and mass calibration.

## Limitations & Caveats

- The {\tt MUSIC-2} runs analyzed here are non-radiative and omit radiative cooling, star formation, and AGN feedback to avoid artificial core concentration boosts from over-cooling.[^raw]
- Evaluating the X-ray regularity parameter $M$ in a relatively small central region does not cleanly isolate relaxed halos: the X-ray-selected sample still contains $\sim 30\%$ un-relaxed systems, some aligned along the line of sight.[^raw]
- Halos below the redshift-dependent mass completeness limits (down to $M_{\mathrm{vir}} > 2 \times 10^{14}\,h^{-1}\,M_\odot$) are included to widen the mass lever arm for $c$–$M$ fitting.[^raw]
- The $(1\,h^{-1}\,\mathrm{Gpc})^3$ MultiDark box contains too few extreme high-mass, high-redshift systems to find an X-ray morphological counterpart for CLJ1226+3332 ($z = 0.89$, $M_{200} \sim 1.5 \times 10^{15}$).[^raw]
- Synthetic {\em Chandra} observations with X-MAS were generated only along three orthogonal lines of sight per halo above the mass completeness limit.[^raw]

## Key Figures

- `ab_map.png` — Parameter/map diagnostic in the {\tt MUSIC-2} analysis.[^raw]
- `alphares.png` — Einasto/gNFW shape or inner-slope parameter residuals.[^raw]
- `c_relp.png` — Concentration dependence on halo relaxation parameter.[^raw]
- `cm_clash.png` — Predicted NFW concentration-mass relation for matched CLASH clusters across redshifts compared to the X-ray-selected $c$–$M$–$z$ relation.[^raw]
- `cm_fitfunc.png` — Concentration-mass relation across density profile fitting functions.[^raw]
- `cm_fitfuncsl.png` — Strong-lensing concentration-mass relation across profile fitting functions.[^raw]
- `cm_fitfuncxray.png` — X-ray-selected concentration-mass relation across profile fitting functions.[^raw]
- `cm_rel_all.png` — Concentration-mass relation for the full halo sample.[^raw]
- `cm_rel_relaxed.png` — Concentration-mass relation for relaxed halos.[^raw]
- `cmplane_shift.png` — Shifts in the $c$–$M$ plane for NFW fits.[^raw]
- `cmplane_shift_einasto.png` — Shifts in the $c$–$M$ plane for Einasto fits.[^raw]
- `cmplane_shift_gnfw.png` — Shifts in the $c$–$M$ plane for gNFW fits.[^raw]
- `comparison_1149_67z.png` — Comparison at $z = 0.667$ / MACS1149-like system.[^raw]
- `cratios_3D.png` — Ratios of 3D concentrations across profile models.[^raw]
- `frac_relp.png` — Fraction of relaxed halos as a function of selection/regularity parameters.[^raw]

[^raw]: M. Meneghetti (2014). "The MUSIC of CLASH: predictions on the concentration-mass relation." 2014ApJ...797...34M.
