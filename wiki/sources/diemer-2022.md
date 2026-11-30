---
type: Source
title: "A dynamics-based density profile for dark haloes - I. Algorithm and basic results"
description: "Introduces a pericentre-counting algorithm in SPARTA to dynamically split dark matter halo density profiles out to 10 R_200m into orbiting and infalling components across mass, redshift, and cosmology."
tags: ["cosmology", "halo-profiles", "dark-matter"]
aliases: ["2022MNRAS.513..573D", "2112.03921"]
bibcode: "2022MNRAS.513..573D"
arxiv: "2112.03921"
doi: "10.48550/arXiv.2112.03921"
year: 2022
first_author: "Diemer, Benedikt"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.513..573D"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.513..573D"
    title: "A dynamics-based density profile for dark haloes - I. Algorithm and basic results"
    author: "human:diemer"
    last_modified: "2022-01-01T00:00:00Z"
---

# Diemer (2022): A dynamics-based density profile for dark haloes - I. Algorithm and basic results

## Summary

Modeling the outer density profiles of dark matter haloes near and beyond the virial radius is complicated by the superposition of particles orbiting within the halo (the orbiting or one-halo term) and matter falling in for the first time (the infalling term). Because these two populations overlap in phase space, simple radial or phase-space cuts cannot cleanly separate them, obscuring the true asymptotic truncation of the orbiting component near the splashback radius. This paper introduces an algorithm implemented in [SPARTA](../entities/sparta.md) that counts the pericentric passages of billions of particles in dissipationless $N$-body simulations to dynamically separate orbiting particles (at least one pericentre) from infalling particles (zero pericentres).[^raw]

Using the [Erebos](../entities/erebos.md) simulation suite spanning WMAP7, Planck, and four self-similar Einstein–de Sitter power-law cosmologies ($P \propto k^n$), the paper analyzes dynamically split density profiles from $0.01$ to $10\ R_{\rm 200m}$ across wide ranges of halo mass and redshift. The orbiting term exhibits a sharp truncation at the edge of the orbital apocentre distribution (the splashback radius), whose position and sharpness are primarily governed by the halo mass accretion rate $\Gamma$ rather than peak height $\nu$. Because the truncation radius and scale radius depend differently on halo properties, single-scale fitting functions such as the NFW or Einasto profiles cannot capture the orbiting profile shape near its edge.[^raw]

The dynamical split also reveals the infalling term inside the transition region for the first time. Unlike simple power-law or linear-bias expectations, the infalling profile displays diverse shapes that depend on accretion rate for fast-accreting haloes and on environment for slowly accreting haloes. Furthermore, redshift evolution in $\Lambda$CDM at fixed peak height is shown to correspond closely to variations in the effective slope $n$ of the matter power spectrum, positioning outer density profiles as sensitive cosmological probes.[^raw]

## Key Claims & Measurements

- **Radial coverage and dynamical split:** Profiles are decomposed into orbiting and infalling components between $0.01$ and $10\ R_{\rm 200m}$ across WMAP7, Planck, and self-similar cosmologies ($n = -1, -1.5, -2, -2.5$).[^raw]
- **Orbiting profile truncation and scatter:** The orbiting term truncates sharply at the edge of the orbital apocentre distribution (splashback radius), with a logarithmic 68% scatter between $0.1$ and $0.4$ dex that is nearly constant with radius inside the truncation radius.[^raw]
- **Infalling profile scatter and diversity:** The infalling term exhibits a logarithmic 68% scatter reaching $1$ dex, driven primarily by the surrounding environment for slowly accreting haloes, and shows strong slope variations with peak height $\nu$ and mass accretion rate $\Gamma$.[^raw]
- **Accretion-rate control of profile slope:** All orbiting profiles approach a logarithmic slope $\gamma \approx 1.5$ at the smallest resolved radii; slowly accreting haloes ($\Gamma \approx 0$) steepen to $\gamma = 3$ at the truncation radius, whereas rapidly accreting haloes ($\Gamma > 2$) remain nearly power-law-like and barely steepen past $\gamma = 2$.[^raw]
- **Splashback vs. steepest slope:** The physical splashback boundary is generally visible in total density profiles but does not always coincide exactly with the operational radius of steepest logarithmic slope $R_{\rm steep}$, which arises from the interplay between the orbiting and infalling terms.[^raw]
- **Redshift evolution and power-spectrum slope:** In $\Lambda$CDM, the redshift evolution of profiles at fixed peak height $\nu$ is explained by changes in the effective slope of the matter power spectrum probed by haloes of different physical sizes.[^raw]
- **Numerical convergence and sensitivity:** The pericentre-counting split converges with mass, force, and time resolution, though measured profiles remain sensitive to halo boundary definitions (bound-only vs. all-particle spherical overdensity) and the exclusion of merging systems.[^raw]

## Key Equations & Formalism

- **Secondary infall power-spectrum scaling:** Relating the power-law initial spectrum $P \propto k^n$ (via $\xi \propto r^{-3-n}$) to the density slope $\gamma$ in self-similar collapse:
  $$\varepsilon = -\frac{1}{3} \frac{\mathrm{d}\ln \delta}{\mathrm{d}\ln r} \sim -\frac{1}{3} \frac{\mathrm{d}\ln \xi}{\mathrm{d}\ln r} \sim 1 + \frac{n}{3} \quad \implies \quad \gamma \sim \frac{9 + 3n}{4 + n}$$
  where $\varepsilon$ is the radial scaling exponent of the overdensity $\delta$, $n$ is the initial power-spectrum spectral index, and $\gamma$ is the predicted orbiting profile slope (yielding $\gamma = 2, 1.5, 1$ for $n = -1, -2, -2.5$, though simulations span a narrower range).[^raw]

- **Accretion-rate scaling in secondary infall:** Connecting the mass accretion rate $\Gamma$ to the profile slope $\gamma$ via Lagrangian radius growth $R_{\rm L} \propto a^{\Gamma/3}$ and linear overdensity collapse $\delta \propto a R_{\rm L}^{-3\varepsilon} \approx \delta_{\rm c}$:
  $$\delta \propto a R_{\rm L}^{-3\varepsilon} \approx \delta_{\rm c} \implies R_{\rm L} \propto a^{1/3\varepsilon} \implies \Gamma \sim \frac{1}{\varepsilon} \implies \gamma \sim \frac{9}{\Gamma + 3}$$
  where $a$ is the scale factor, $\delta_{\rm c} \approx 1.686$ is the spherical collapse threshold, and $\Gamma$ is the mass accretion rate (predicting $\gamma = 3, 2, 1.5, 1$ for $\Gamma = 0, 1.5, 3, 6$).[^raw]

- **Linear-bias outer profile baseline:** A simple theoretical model for the infalling/outer density profile tested against simulations:
  $$\frac{\rho_{\rm inf}}{\rho_{\rm m}} = b(\nu)\,\xi_{\rm mm}(r) + 1$$
  where $\rho_{\rm inf}$ is the infalling mass density, $\rho_{\rm m}$ is the mean cosmic matter density, $b(\nu)$ is a scale-independent halo bias as a function of peak height $\nu$, and $\xi_{\rm mm}(r)$ is the matter–matter correlation function; simulations show significant slope variations with $\nu$ not captured by this model.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm 200m}$ | Spherical overdensity radius enclosing $200\rho_{\rm m}$ | $h^{-1}\,{\rm Mpc}$ or $h^{-1}\,{\rm kpc}$ (all-particle default) |
| $M_{\rm 200m}$ | Mass enclosed within $R_{\rm 200m}$ | $h^{-1}\,M_\odot$ |
| $R_{\rm 200m,bnd}$ | Bound-only spherical overdensity radius enclosing $200\rho_{\rm m}$ | $h^{-1}\,{\rm Mpc}$ |
| $R_{\rm vir}$ | Virial spherical overdensity radius (Bryan & Norman 1998) | $h^{-1}\,{\rm Mpc}$ |
| $R_{\rm sp}$ | Splashback radius (edge of orbital apocentre distribution) | $h^{-1}\,{\rm Mpc}$ |
| $R_{\rm steep}$ | Radius where total logarithmic density slope is steepest | $h^{-1}\,{\rm Mpc}$ |
| $\Gamma$ | Halo mass accretion rate | dimensionless ($\mathrm{d}\ln M / \mathrm{d}\ln a$) |
| $\nu$ | Halo peak height | dimensionless |
| $\rho_{\rm inf}$ | Density profile of infalling particles | $h^2\,M_\odot\,{\rm Mpc}^{-3}$ (often normalized by $\rho_{\rm m}$) |
| $\rho_{\rm m}$ | Mean matter density of the Universe | $h^2\,M_\odot\,{\rm Mpc}^{-3}$ |
| $\gamma$ | Negative logarithmic density profile slope | dimensionless ($-\mathrm{d}\ln\rho / \mathrm{d}\ln r$) |
| $n$ | Initial power-law matter power spectrum slope ($P \propto k^n$) | dimensionless |

## Data, Mocks & Tools Used

- [SPARTA](../entities/sparta.md) — Core framework implementing the particle pericentre-counting algorithm, all-particle spherical overdensity measurements, and splashback radius computations.[^raw]
- [Erebos](../entities/erebos.md) — Suite of dissipationless $N$-body simulations ($1024^3$ particles in boxes from $31.25$ to $2000\ h^{-1}\,{\rm Mpc}$, plus $256^3$ `TestSim` runs) across WMAP7, Planck, and self-similar power-law cosmologies.[^raw]
- [GADGET-2](../entities/gadget2.md) — $N$-body simulation code used to evolve the Erebos simulations.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to generate linear matter power spectra for the $\Lambda$CDM runs.[^raw]
- [2LPTic](../entities/2lptic.md) — Initial conditions generator for the simulations.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space friends-of-friends halo and subhalo finder used to compute bound-only halo properties and centres.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — Merger tree builder used to track halo histories.[^raw]
- [Colossus](../entities/colossus.md) — Cosmology and halo-profile Python toolkit used in the analysis.[^raw]

## Entities Mentioned

- [SPARTA](../entities/sparta.md) — Pericentre-counting and splashback analysis framework.
- [Erebos](../entities/erebos.md) — Primary $N$-body simulation suite analyzed.
- **MORIA** (`entities/moria`, candidate) — Simulation catalogue data product referenced alongside SPARTA.
- [WMAP](../entities/wmap.md) — WMAP7 cosmology ($\Omega_{\rm m}=0.27$, $\sigma_8=0.82$) used in the main Erebos runs.
- [Planck](../entities/planck.md) — Planck cosmology ($\Omega_{\rm m}=0.32$, $\sigma_8=0.834$) used for cosmology comparison.
- [Bolshoi](../entities/bolshoi.md) — Reference simulation sharing the WMAP7 cosmology.
- [GADGET-2](../entities/gadget2.md) — $N$-body gravity solver.
- [CAMB](../entities/camb.md) — Power spectrum generator.
- [2LPTic](../entities/2lptic.md) — Initial conditions code.
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.
- [Consistent-Trees](../entities/consistent-trees.md) — Merger tree code.
- [Colossus](../entities/colossus.md) — Python astrophysics library used in the analysis.

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — Physical edge of the orbiting particle apocentre distribution and its relation to $R_{\rm steep}$.
- [NFW Profile](../concepts/nfw-profile.md) — Classical inner density profile compared against dynamically split outer profiles.
- [Einasto Profile](../concepts/einasto-profile.md) — Classical fitting function compared in the transition region.
- [Halo Model](../concepts/halo-model.md) — Physical distinction between the orbiting (one-halo) and infalling/two-halo regimes.
- **Mass Accretion Rate** (`concepts/mass-accretion-rate`, candidate) — Primary dynamical parameter $\Gamma$ controlling orbiting profile shape and truncation.
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Referenced for median cluster concentration ($c_{\rm 200m} \approx 6.5$ at $M_{\rm 200m} = 5 \times 10^{14}\ h^{-1}\,M_\odot$).
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed as dominant at $r \lesssim 0.1\ R_{\rm 200m}$ while leaving the outer transition region largely intact.

## Limitations & Caveats

- Simulations are dissipationless dark-matter-only runs; baryonic physics strongly affects halo centres ($r \lesssim 0.1\ R_{\rm 200m}$ and beyond) and is not modeled here.[^raw]
- Near the halo centre ($r < 0.01$–$0.1\ R_{\rm 200m}$), the particle count per logarithmic radial bin for the infalling component drops, causing infalling profile lines to be omitted at the smallest radii.[^raw]
- Subhaloes within the infalling stream can have large internal velocity dispersions that give constituent particles positive radial velocities $v_r$, preventing simple radial-velocity cuts from identifying pericentres.[^raw]
- The paper notes an erratum in earlier Erebos publications (`diemer_15`, `diemer_17_sparta`, `diemer_20_catalogs`): the force softening length $\epsilon$ is fixed in comoving units, not physical units, though this had no impact on prior calculations.[^raw]
- Accurate analytical fitting functions and parameter-space modeling for the split profiles are deferred to Papers II and III of the series.[^raw]

## Key Figures

- `profile_comic_paper.pdf` — Schematic illustration of orbiting and infalling contributions summing to the total density profile and logarithmic slope for a $M_{\rm 200m} = 5 \times 10^{14}\ h^{-1}\,M_\odot$ cluster, contrasted with NFW and Einasto fits.[^raw]
- `viz_terms_135.pdf` — Projected density, phase-space density, and split radial profiles for a slowly accreting halo ($\Gamma = 1.3$) in `TestSim200` at $z \approx 0$, showing clean phase-space separation.[^raw]
- `viz_terms_8762.pdf` — Same diagnostic view for a rapidly accreting halo ($\Gamma = 3$) in `TestSim200` at $z \approx 0$, illustrating irregular orbiting phase-space structure and massive infalling subhaloes.[^raw]
- `orbit_tcr_926439.pdf`, `orbit_tcr_1258229.pdf`, `orbit_tcr_1781733.pdf`, `orbit_tcr_1979116.pdf` — Particle orbit/pericentre-crossing diagnostic figures extracted from the raw source.[^raw]
- `profiles_paper_example.pdf`, `profiles_paper_conv1.pdf`, `profiles_paper_conv2.pdf`, `profiles_paper_nu.pdf`, `profiles_paper_nugamma.pdf`, `profiles_paper_cosmo.pdf` — Split density profile figures covering example haloes, resolution convergence tests, peak-height/accretion-rate trends, and cosmology comparisons extracted from the raw source.[^raw]
- `scatter_wmap7_colz.pdf`, `scatter_selfsim_coln.pdf` — Profile scatter figures across redshift in WMAP7 and power-law slope in self-similar runs extracted from the raw source.[^raw]

[^raw]: Diemer, Benedikt (2022). "A dynamics-based density profile for dark haloes - I. Algorithm and basic results." 2022MNRAS.513..573D.
