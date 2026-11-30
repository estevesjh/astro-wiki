---
type: Source
title: "Towards a realistic population of simulated galaxy groups and clusters"
description: "Introduces the 400 h^-1 Mpc cosmo-OWLS cosmological hydrodynamical simulation suite with varied sub-grid AGN feedback models and demonstrates that fiducial AGN heating reproduces observed X-ray, SZ, optical, and black hole scaling relations and gas profiles across two decades in halo mass."
tags: ["simulations", "baryonic-feedback", "cluster-cosmology"]
aliases: ["2014MNRAS.441.1270L", "1312.5462"]
bibcode: "2014MNRAS.441.1270L"
arxiv: "1312.5462"
doi: "10.48550/arXiv.1312.5462"
year: 2014
first_author: "Le Brun, Amandine M. C."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.441.1270L"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.441.1270L"
    title: "Towards a realistic population of simulated galaxy groups and clusters"
    author: "human:le-brun"
    last_modified: "2014-01-01T00:00:00Z"
---

# Le Brun (2014): Towards a realistic population of simulated galaxy groups and clusters

## Summary
This paper introduces **cosmo-OWLS** (`entities/cosmo-owls`, candidate), an extension of the [OWLS](../entities/owls.md) cosmological hydrodynamical simulation project designed to model large, representative populations of galaxy groups and clusters in $400~h^{-1}$ (comoving) Mpc periodic boxes.[^raw] Each simulation uses $2 \times 1024^3$ particles in both [WMAP](../entities/wmap.md) 7-year and [Planck](../entities/planck.md) cosmologies and systematically varies sub-grid baryonic physics across five models: a non-radiative run (`NOCOOL`), a cooling/star-formation/supernova-feedback run (`REF`), and three runs incorporating active galactic nucleus (AGN) feedback with increasing heating temperatures ($\Delta T_{\mathrm{heat}} = 10^{8.0}~\mathrm{K}$, $10^{8.5}~\mathrm{K}$, and $10^{8.7}~\mathrm{K}$).[^raw]

To perform like-with-like comparisons with X-ray, Sunyaev–Zel'dovich (SZ), optical, and central supermassive black hole (BH) observations, the authors generate synthetic observations and mimic observational analysis pipelines, including fitting single-temperature plasma models to synthetic X-ray spectra and performing hydrostatic mass analyses.[^raw] In the [Planck](../entities/planck.md) cosmology, the fiducial AGN model (`AGN 8.0`, $\Delta T_{\mathrm{heat}} = 10^{8.0}~\mathrm{K}$) reproduces both the median trends and, for the first time, the observed scatter in global hot-gas and optical properties across $10^{13}~\textrm{M}_\odot \la M_{500} \la 10^{15}~\textrm{M}_\odot$, as well as radial density and entropy profiles over $0.05 \la r/r_{500} \la 1.5$.[^raw]

Higher AGN heating temperatures (`AGN 8.5` and `AGN 8.7`) produce more bursty and violent feedback that ejects too much gas from cluster progenitors at $z \sim 2$, yielding under-luminous, under-dense clusters with lower-than-observed SZ fluxes even though they still match BH scaling relations.[^raw] Consequently, the suite demonstrates that SZ flux ($Y_{500}$) and its X-ray analogue ($Y_X$) are sensitive to baryonic physics and provides bracketing models for constructing synthetic surveys and quantifying selection effects in cluster cosmology.[^raw]

## Key Claims & Measurements
- **Simulation volume and resolution:** Each **cosmo-OWLS** (`entities/cosmo-owls`, candidate) box is $400~h^{-1}$ comoving Mpc on a side with $2 \times 1024^3$ particles (a factor of 64 larger in volume and 8 lower in mass resolution than the $100~h^{-1}$ Mpc [OWLS](../entities/owls.md) runs), giving dark matter and initial baryon particle masses of $\approx 4.44 \times 10^9~h^{-1}~\textrm{M}_\odot$ and $\approx 8.12 \times 10^8~h^{-1}~\textrm{M}_\odot$ in the [Planck](../entities/planck.md) cosmology ($\approx 3.75 \times 10^9~h^{-1}~\textrm{M}_\odot$ and $\approx 7.54 \times 10^8~h^{-1}~\textrm{M}_\odot$ in [WMAP](../entities/wmap.md) 7-year), with a fixed gravitational softening of $4~h^{-1}~\mathrm{kpc}$ (physical below $z=3$).[^raw]
- **Sample size:** Extracting all galaxy groups and clusters with $M_{500} \ge 10^{13}~\textrm{M}_\odot$ at $z=0$ yields roughly $14,000$ systems in the `NOCOOL` [Planck](../entities/planck.md) run.[^raw]
- **Fiducial AGN success across mass and radius:** In the [Planck](../entities/planck.md) cosmology, `AGN 8.0` ($\Delta T_{\mathrm{heat}} = 10^{8.0}~\mathrm{K}$) reproduces the observed $L_X$–$M$, $M$–$T$, $f_{\mathrm{gas}}$–$M$, $Y_X$–$M$, and SZ flux–mass relations and their scatter over $10^{13}~\textrm{M}_\odot \la M_{500} \la 10^{15}~\textrm{M}_\odot$, as well as radial density and entropy profiles over $0.05 \la r/r_{500} \la 1.5$.[^raw]
- **Central gas density distribution:** `AGN 8.0` reproduces the observed large scatter in central hot-gas density without showing significant bimodality between cool-core and non-cool-core systems.[^raw]
- **Sensitivity of $Y_X$ and SZ flux to baryonic physics:** Gas ejection by violent AGN feedback (`AGN 8.5` and `AGN 8.7`) substantially reduces both $Y_X$ and SZ flux ($Y_{500}$) because the temperature increase from ejecting low-entropy gas does not compensate for the lower gas density, cautioning against blind application of $Y_X$/SZ scalings below $M_{500} \la 10^{14}~\textrm{M}_\odot$ or at high redshift.[^raw]
- **Star formation efficiency and BCG properties:** AGN feedback is required to reproduce the observed gas-fraction trend with mass, high total mass-to-light ratios (weak dependence of star formation efficiency on halo mass), reduced [BCG](../concepts/brightest-cluster-galaxy.md) dominance relative to satellites, and suppressed central star formation; however, simulated BCGs are too blue in $J-K$ by $\approx 0.15~\mathrm{dex}$ on average unless stellar metallicities are tripled.[^raw]
- **Black hole scaling relations:** With feedback efficiency $\epsilon = 0.015$, all three AGN models (`AGN 8.0`, `AGN 8.5`, `AGN 8.7`) yield similar $M_{\mathrm{BH}}$–$M_{\mathrm{halo}}$–$\sigma$ relations that broadly match observations, showing that BH self-regulation holds even at lower mass resolution and higher halo masses.[^raw]

## Key Equations & Formalism
- **Cosmological parameter sets** for [WMAP](../entities/wmap.md) 7-year and [Planck](../entities/planck.md) initial conditions:
  $$\{\Omega_m, \Omega_b, \Omega_\Lambda, \sigma_8, n_s, h\} = \{0.272, 0.0455, 0.728, 0.81, 0.967, 0.704\} \quad (\mathrm{WMAP7})$$
  $$\{\Omega_m, \Omega_b, \Omega_\Lambda, \sigma_8, n_s, h\} = \{0.3175, 0.0490, 0.6825, 0.834, 0.9624, 0.6711\} \quad (\mathrm{Planck})$$
  where $\Omega_m$, $\Omega_b$, and $\Omega_\Lambda$ are the matter, baryon, and dark energy density parameters, $\sigma_8$ is the linear matter fluctuation amplitude on $8~h^{-1}~\mathrm{Mpc}$ scales, $n_s$ is the scalar spectral index, and $h$ is the dimensionless Hubble parameter.[^raw]
- **Effective equation of state for star-forming gas** (imposed above the star formation density threshold $n_H^* = 0.1~\mathrm{cm}^{-3}$):
  $$P \propto \rho^{4/3} \quad (n_H > n_H^*)$$
  where $P$ is gas pressure and $\rho$ is gas density, yielding a pressure-dependent star formation rate that reproduces the Kennicutt–Schmidt law.[^raw]
- **Black hole seeding threshold** in on-the-fly friends-of-friends (FoF) dark matter haloes (with linking length $b = 0.2$ and $>100$ particles):
  $$\log_{10}\!\left[M_{\mathrm{FoF}}\,(\textrm{M}_\odot / h)\right] \approx 11.6$$
  where seed BHs are injected with initial mass $0.001$ times the gas particle mass and grow via Eddington-limited Bondi–Hoyle–Lyttleton accretion (boosted by $\alpha \propto (n_H/n_H^*)^\beta$ with $\beta = 2$ for $n_H > n_H^*$) and BH mergers.[^raw]
- **AGN thermal feedback temperature jump** (applied to $n_{\mathrm{heat}} = 1$ neighbouring gas particle within the 48-particle SPH kernel once stored feedback energy $\epsilon \dot{M}_{\mathrm{BH}} c^2 \Delta t$ is sufficient):
  $$\Delta T_{\mathrm{heat}} \in \{10^{8.0}, 10^{8.5}, 10^{8.7}\}~\mathrm{K}$$
  corresponding to `AGN 8.0`, `AGN 8.5` ($3 \times 10^8~\mathrm{K}$), and `AGN 8.7` ($5 \times 10^8~\mathrm{K}$) with fixed $\epsilon = 0.015$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total spherical overdensity mass within $r_{500}$ (mean density $500\,\rho_{\mathrm{crit}}$) | $\textrm{M}_\odot$ (physical) |
| $r_{500}$ | Radius enclosing mean internal density $500\,\rho_{\mathrm{crit}}$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $M_{\Delta}$ | Spherical overdensity mass for $\Delta \in \{200, 500, 2500\}$ | $\textrm{M}_\odot$ (physical) |
| $\Delta T_{\mathrm{heat}}$ | Sub-grid AGN gas heating temperature increment | $\mathrm{K}$ |
| $n_{\mathrm{heat}}$ | Number of neighbouring gas particles heated per AGN event ($n_{\mathrm{heat}}=1$) | dimensionless |
| $\epsilon$ | Radiative/feedback coupling efficiency ($\epsilon = 0.015$) | dimensionless |
| $n_H^*$ | Star formation hydrogen number density threshold ($0.1~\mathrm{cm}^{-3}$) | $\mathrm{cm}^{-3}$ |
| $\eta$ | Supernova wind initial mass-loading factor ($\eta = 2$) | dimensionless |
| $v_w$ | Supernova wind initial velocity ($600~\mathrm{km\,s^{-1}}$) | $\mathrm{km\,s^{-1}}$ |
| $f_{\mathrm{gas}}$ | Cluster hot gas mass fraction | dimensionless |
| $Y_X$ | X-ray analogue of integrated SZ Comptonization parameter | $\textrm{M}_\odot\,\mathrm{keV}$ |
| $Y_{500}$ | Integrated Sunyaev–Zel'dovich flux within $r_{500}$ | $\mathrm{Mpc}^2$ |
| $T_{\mathrm{vir}}$ | Halo virial temperature | $\mathrm{K}$ |

## Data, Mocks & Tools Used
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — $400~h^{-1}~\mathrm{Mpc}$, $2 \times 1024^3$ particle cosmological hydrodynamical simulation suite introduced in this paper.[^raw]
- [OWLS](../entities/owls.md) — precursor $100~h^{-1}~\mathrm{Mpc}$ simulation suite providing the sub-grid physics prescriptions and resolution convergence baseline.[^raw]
- [GADGET-3](../entities/gadget-3.md) — Lagrangian TreePM-SPH hydrodynamics code used to run all simulations.[^raw]
- [SUBFIND](../entities/subfind.md) — substructure finder used to unbind spurious FoF haloes and identify galaxies as bound subhaloes.[^raw]
- **N-GenIC** (`entities/n-genic`, candidate) — Zel'dovich-approximation initial-conditions generator used with Eisenstein & Hu (1999) transfer functions.[^raw]
- [CLOUDY](../entities/cloudy.md) — photoionization code used to pre-compute element-by-element radiative cooling tables.[^raw]

## Entities Mentioned
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — primary simulation suite presented and analyzed.[^raw]
- [OWLS](../entities/owls.md) — parent simulation project.[^raw]
- [Planck](../entities/planck.md) — cosmology parameters and all-sky SZ cluster survey context.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 (and WMAP3 for OWLS) cosmological parameter baseline.[^raw]
- [GADGET-3](../entities/gadget-3.md) — TreePM-SPH simulation code.[^raw]
- [SUBFIND](../entities/subfind.md) — halo/subhalo unbinding algorithm.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — historical X-ray all-sky cluster survey context.[^raw]
- [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) — high-resolution X-ray observatories motivating cluster ICM studies.[^raw]
- [SDSS](../entities/sdss.md) — optical cluster survey context.[^raw]
- [ACT](../entities/act.md) and [SPT-SZ](../entities/spt-sz.md) — ground-based SZ cluster survey context.[^raw]
- [eROSITA](../entities/erosita.md), [Euclid](../entities/euclid.md), and [DES](../entities/des.md) — ongoing and upcoming precision cluster cosmology surveys motivating synthetic survey generation.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — systematic variation of SN and AGN thermal feedback ($\Delta T_{\mathrm{heat}}$) and its impact on ICM gas fractions, radial profiles, and star formation.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — baryonic physics and selection effects as the limiting systematic uncertainties in cluster cosmology.[^raw]
- [Sunyaev–Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — sensitivity of the SZ flux–mass ($Y_{500}$–$M$) relation and its X-ray analogue $Y_X$ to AGN gas ejection.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — synthetic X-ray spectral fitting and hydrostatic mass reconstruction mimicking observational analyses.[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — BCG stellar mass dominance, $J-K$ colours, and spatially extended star formation.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — cold ISM gas stripped from satellite galaxies fueling extended low-level star formation in simulated BCGs.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of central cooling flows and star formation in BCGs by AGN feedback.[^raw]

## Limitations & Caveats
- **Mass resolution:** Increasing the box volume by a factor of 64 relative to [OWLS](../entities/owls.md) while increasing particle number by 8 reduces mass resolution by a factor of 8, shifting BH seeding to $\sim 8\times$ more massive haloes and preventing resolution of small-scale galaxy velocity dispersions inside the half-light radius.[^raw]
- **SPH mixing suppression:** Standard SPH suppresses mixing (e.g., Kelvin–Helmholtz instabilities), likely contributing artificially to spatially extended star formation in BCGs fed by ram-pressure-stripped satellite gas.[^raw]
- **BCG colour offset:** Simulated BCGs are $\approx 0.15~\mathrm{dex}$ too blue in $J-K$ compared to observations, potentially reflecting factor-of-2 uncertainties in stellar yields and Type Ia supernova rates.[^raw]
- **Observational selection:** Comparisons in this paper are largely evaluated without full survey selection functions (especially in the group regime) and without mimicking full observational selection in the BH–$\sigma$ relation.[^raw]
- **Progenitor sensitivity:** Raising $\Delta T_{\mathrm{heat}}$ strongly alters $z \sim 2$ group-scale progenitors, causing knock-on gas depletion in $z=0$ massive clusters that cannot be tuned independently without challenging AGN demographics.[^raw]

## Key Figures
- `f1a.eps` — extracted LaTeX figure file from the raw source (specific plot mapping resides in the truncated middle sections).[^raw]
- `f1b.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f2a.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f2b.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f3.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f4a.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f4b.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f5a.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f5b.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f10.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f11.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f12.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f13.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f14a.eps` — extracted LaTeX figure file from the raw source.[^raw]
- `f14b.eps` — extracted LaTeX figure file from the raw source.[^raw]

[^raw]: Le Brun, Amandine M. C. (2014). "Towards a realistic population of simulated galaxy groups and clusters." 2014MNRAS.441.1270L.
