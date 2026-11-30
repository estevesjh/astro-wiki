---
type: Source
title: "The influence of the environmental history on quenching star formation in a Λ cold dark matter universe"
description: "Compares SDSS DR8 quiescent fractions of central and satellite galaxies against the Guo et al. (2011) Millennium semi-analytic model to constrain environmental quenching mechanisms and satellite quenching timescales."
tags: ["galaxy-evolution", "galaxy-quenching", "environmental-effects"]
aliases: ["2014MNRAS.444.2938H", "1407.5621"]
bibcode: "2014MNRAS.444.2938H"
arxiv: "1407.5621"
doi: "10.1093/mnras/stu1609"
year: 2014
first_author: "Hirschmann, Michaela"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.444.2938H"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.444.2938H"
    title: "The influence of the environmental history on quenching star formation in a Λ cold dark matter universe"
    author: "human:hirschmann"
    last_modified: "2014-01-01T00:00:00Z"
---

# Hirschmann (2014): The influence of the environmental history on quenching star formation in a Λ cold dark matter universe

## Summary
This paper investigates how present-day environment and past environmental history regulate star formation quenching in central and satellite galaxies in the local Universe.[^raw] Using galaxy merger trees from the [Millennium Simulation](../entities/millennium.md) paired with the semi-analytic galaxy formation model of Guo et al. (2011), the authors compare theoretical predictions against a volume-limited-neighbour sample of 300,000 primary galaxies from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8, cross-correlated with JHU-MPA DR7 stellar masses and star formation rates and the Yang et al. (2007) DR7 group catalogue.[^raw] Environment is quantified both by host halo mass and by projected neighbour surface densities $\Sigma_r$ measured within cylinders of radii $0.2~\mathrm{Mpc}$ and $1~\mathrm{Mpc}$ and velocity depth $\pm 1000~\mathrm{km\,s^{-1}}$, with quiescent galaxies defined by specific star formation rate $\mathrm{sSFR} < 10^{-11}~\mathrm{yr}^{-1}$.[^raw]

The comparison reveals significant discrepancies between current semi-analytic models and observations: while SDSS observations show a remarkably similar environmental dependence for the quiescent fractions of central and satellite galaxies, the model predicts markedly different trends, slightly under-estimating quiescent centrals and significantly over-estimating quiescent satellites at fixed stellar mass.[^raw] In the model, the density dependence of quiescent low-mass centrals arises solely from a population of "backsplash" centrals that were previously satellites inside a larger halo for typically $1.5\text{--}3~\mathrm{Gyr}$, whereas observations show an even stronger density dependence on super-halo scales of $0.2\text{--}1~\mathrm{Mpc}$.[^raw] For satellites, the density dependence reflects a superposition of host halo mass and halocentric distance, and comparing model environmental histories with refined observational transition fractions implies long satellite quenching timescales of $\sim 5~\mathrm{Gyr}$ at low stellar masses that decrease with increasing stellar mass.[^raw]

## Key Claims & Measurements
- **SDSS primary sample and density completeness:** The observational sample comprises 300,000 primary galaxies ($M_r < -18$, $0.015 < z < 0.08$, $V_{\mathrm{max}}$-corrected) with $>99.35\%$ photometric completeness within $3~\mathrm{Mpc}$ and volume-limited neighbour galaxies ($M_r < -20$).[^raw]
- **Quiescence criterion:** Quiescent galaxies are selected by $\mathrm{sSFR} = \mathrm{SFR}/M_{\mathrm{star}} < 0.3\,t_{\mathrm{hubble}}^{-1} \approx 10^{-11}~\mathrm{yr}^{-1}$ rather than colour, noting that roughly one-third of red galaxies are star forming.[^raw]
- **Central/satellite misclassification:** Applying the Yang et al. (2007) group-finder to a Guo et al. (2011) mock catalogue yields central and satellite contamination fractions below $10\%$ across stellar mass bins and $1~\mathrm{Mpc}$ densities, except for low-mass satellite galaxies.[^raw]
- **Model vs. observed quiescent fractions:** At fixed stellar mass, the Guo et al. (2011) model slightly under-estimates the quiescent fraction of central galaxies, significantly over-estimates that of satellite galaxies, and predicts a much weaker environmental dependence for low-mass galaxies than observed in SDSS.[^raw]
- **Backsplash centrals and super-halo scales:** In the model, the $1~\mathrm{Mpc}$ density dependence of quiescent low-mass centrals is driven exclusively by backsplash centrals that experienced satellite environmental effects for typically $1.5\text{--}3~\mathrm{Gyr}$; observations show a stronger density dependence on $0.2\text{--}1~\mathrm{Mpc}$ super-halo scales, suggesting missing environmental processes on centrals.[^raw]
- **Satellite quenching timescales:** Accounting for time evolution in the central quiescent fraction, refined observational transition fractions imply long quenching timescales of $\sim 5~\mathrm{Gyr}$ for low-mass satellites, decreasing with increasing stellar mass to roughly $3\text{--}5~\mathrm{Gyr}$ for higher-mass galaxies depending on the method used.[^raw]

## Key Equations & Formalism
- **Projected neighbour surface density** (within a cylinder of radius $r$ and velocity depth $\pm 1000~\mathrm{km\,s^{-1}}$):
  $$\Sigma_{r} = \frac{N_{r}}{\pi r^2}$$
  where $r \in \{0.2, 1\}~\mathrm{Mpc}$ is the cylinder radius and $N_r$ is the number of neighbour galaxies ($M_r < -20$) corrected for spectroscopic completeness.[^raw]
- **Specific star formation rate quiescence threshold** (following Franx et al. 2008):
  $$\mathrm{sSFR} = \frac{\mathrm{SFR}}{M_{\mathrm{star}}} < 0.3\, t_{\mathrm{hubble}}^{-1} \approx 10^{-11}~\mathrm{yr}^{-1}$$
  where $\mathrm{SFR}$ is the star formation rate, $M_{\mathrm{star}}$ is the galaxy stellar mass, and $t_{\mathrm{hubble}}$ is the Hubble time.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Sigma_{r}$ | Projected surface density of neighbour galaxies within radius $r$ | $\mathrm{Mpc}^{-2}$ |
| $r$ | Projected cylinder radius for local density ($0.2$ or $1$) | $\mathrm{Mpc}$ |
| $N_{r}$ | Spectroscopic-completeness-corrected neighbour count within radius $r$ | dimensionless |
| $\Delta v$ | Velocity depth of projected density cylinder ($\pm 1000$) | $\mathrm{km\,s^{-1}}$ |
| $M_r$ | SDSS $r$-band Petrosian absolute magnitude ($<-18$ primary, $<-20$ neighbours) | $\mathrm{mag}$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_{\mathrm{star}}$) | $\mathrm{yr}^{-1}$ |
| $M_{\mathrm{star}}$ | Galaxy stellar mass | $M_\odot$ |
| $t_{\mathrm{hubble}}$ | Hubble time | $\mathrm{yr}$ |
| $R_{\mathrm{vir}}$ | Host dark matter halo virial radius | $\mathrm{Mpc}$ |
| $\Omega_m, \Omega_\Lambda, \Omega_b$ | Matter, dark energy, and baryon density parameters ($0.25, 0.75, 0.045$ in WMAP1) | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres ($0.9$ Millennium; $0.83$ Planck) | dimensionless |
| $h$ | Dimensionless Hubble parameter ($0.73$ in Millennium) | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 primary and neighbour galaxy photometry/spectroscopy cross-correlated with the Wilman et al. (2010) cylinder-density catalogue, JHU-MPA DR7 SFRs and stellar masses, and the Yang et al. (2007) DR7 friends-of-friends group catalogue.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Dark matter merger trees (WMAP1 cosmology: $\Omega_\Lambda=0.75$, $\Omega_m=0.25$, $\Omega_b=0.045$, $n=1$, $\sigma_8=0.9$, $h=0.73$) paired with the Guo et al. (2011) semi-analytic galaxy formation model.[^raw]
- `k-correct` IDL tool (Blanton & Roweis 2007) — Used to $k$-correct SDSS $r$-band Petrosian magnitudes.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational galaxy survey providing the DR8/DR7 primary, neighbour, SFR, stellar mass, and group catalogues.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Cosmological $N$-body simulation providing merger trees for the Guo et al. (2011) semi-analytic model.[^raw]
- [WMAP](../entities/wmap.md) — WMAP1 cosmology assumed by the Millennium Simulation.[^raw]
- [Planck](../entities/planck.md) — Referenced for its lower CMB measurement of $\sigma_8 = 0.83$ relative to the Millennium value $\sigma_8 = 0.9$.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus: comparing environmental and internal quenching of central and satellite galaxies in observations and semi-analytic models.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Modeled alongside tidal stripping in Guo et al. (2011) for gradual hot-gas stripping of satellites within $R_{\mathrm{vir}}$.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Noted as reproduced at $z=0$ by Guo et al. (2011) via stronger supernova feedback, though low-mass galaxies remain over-predicted at higher redshifts.[^raw]

## Limitations & Caveats
- The Millennium Simulation adopts a WMAP1 cosmology ($\sigma_8 = 0.9$), higher than Planck ($\sigma_8 = 0.83$), which would slightly shift quantitative quiescent fractions without altering qualitative trends.[^raw]
- The analysis is restricted to the local Universe ($0.015 < z < 0.08$); inferred long quenching timescales ($\sim 5~\mathrm{Gyr}$) cannot apply unchanged at high redshift where the Universe is younger, suggesting redshift-dependent scaling with dynamical time or improved internal quenching.[^raw]
- Observed central/satellite classification via the Yang et al. (2007) group-finder introduces $<10\%$ contamination in most bins, but higher contamination for low-mass satellite galaxies.[^raw]
- The relative contributions of internal quenching (e.g., AGN feedback) versus orbital/dynamical-friction timescales to the stellar-mass dependence of satellite quenching remain unresolved.[^raw]

## Key Figures
- `Cont_massbins_dens.eps` — Fraction of central and satellite galaxies misclassified by the Yang et al. (2007) group-finder applied to a Guo et al. (2011) mock catalogue as a function of $1~\mathrm{Mpc}$ density across stellar mass bins.[^raw]
- `Density_halocent_Guo.eps` — Extracted figure in raw directory.[^raw]
- `Density_halocent_Guo_02.eps` — Extracted figure in raw directory.[^raw]
- `Distr_dens_massbins_obs_onlycyl1_all-18_Guo.eps` — Extracted figure in raw directory.[^raw]
- `Quies_2dens_centall-18_Guo_02.eps` — Extracted figure in raw directory.[^raw]
- `Fbsp_cent_new.eps` — Extracted figure in raw directory.[^raw]
- `Quies_bspcent_annu_new.eps` — Extracted figure in raw directory.[^raw]
- `Dens_distsat-18_Guo_new.eps` — Extracted figure in raw directory.[^raw]
- `Meantimes_dens.eps` — Extracted figure in raw directory.[^raw]
- `Dens_transfrac_halo_m10_allsat-18_new1.eps` — Extracted figure in raw directory.[^raw]
- `Dens_transfrac_halo_m10_allsat-18_new2.eps` — Extracted figure in raw directory.[^raw]
- `Dens_transfrac_halo_m105_allsat-18_new1.eps` — Extracted figure in raw directory.[^raw]
- `Dens_transfrac_halo_m105_allsat-18_new2.eps` — Extracted figure in raw directory.[^raw]
- `Dens_transfrac_halo_m11_allsat-18_new1.eps` — Extracted figure in raw directory.[^raw]
- `Dens_transfrac_halo_m11_allsat-18_new2.eps` — Extracted figure in raw directory.[^raw]

[^raw]: Hirschmann, Michaela (2014). "The influence of the environmental history on quenching star formation in a Λ cold dark matter universe." 2014MNRAS.444.2938H.
