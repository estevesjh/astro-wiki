---
type: Source
title: "Assembly bias and splashback in galaxy clusters"
description: "Uses the Millennium Simulation and a simplified redMaPPer-like cluster finder to show that apparent assembly bias and anomalous splashback trends in SDSS clusters arise from line-of-sight projection effects and cluster-definition artifacts."
tags: ["cluster-cosmology", "assembly-bias", "splashback-radius", "author-selection"]
author_selection: true
aliases: ["2017MNRAS.470.4767B", "1702.01682"]
bibcode: "2017MNRAS.470.4767B"
arxiv: "1702.01682"
doi: "10.48550/arXiv.1702.01682"
year: 2017
first_author: "Busch, Philipp"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.470.4767B"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.470.4767B"
    title: "Assembly bias and splashback in galaxy clusters"
    author: "human:busch"
    last_modified: "2017-01-01T00:00:00Z"
---

# Busch (2017): Assembly bias and splashback in galaxy clusters

## Summary
This paper investigates the physical origin of the strong [Halo Assembly Bias](../concepts/assembly-bias.md) ($b_{\rm lo}/b_{\rm hi} \sim 1.5$) and anomalous [Splashback Radius](../concepts/splashback-radius.md) signatures reported in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters split by projected member concentration $c_{\rm gal}$ (Miyatake et al. 2016; More et al. 2016).[^raw] Using the $z = 0.24$ snapshot of the **Millennium Simulation** (`entities/millennium-simulation`, candidate) populated by the Guo et al. (2011) semi-analytic galaxy formation model, the author constructs three orthogonal sky projections and applies a simplified redMaPPer-inspired cluster finder across three maximal redshift-space depth offsets ($\Delta z_m = 60, 120, 250\,h^{-1}\,\mathrm{Mpc}$).[^raw]

The simulated projected galaxy and mass profiles reproduce the observed large-scale assembly bias and the inverted concentration dependence of the logarithmic slope minima found in SDSS.[^raw] However, comparison with the full three-dimensional matter and galaxy distributions reveals that the 3D assembly bias is much weaker ($b \sim 1.15$) and that the apparent 2D signal is driven by preferential contamination of low-concentration clusters by foreground and background groups projected along the line of sight.[^raw] Furthermore, varying the cluster limiting radius $R_c$ demonstrates that the apparent splashback features near $R_c$ are strongly imprinted by the cluster-identification radius and the $c_{\rm gal}$ splitting procedure rather than representing pure physical caustics.[^raw]

## Key Claims & Measurements
- The $z = 0.24$ simulated galaxy catalogue ($M_i < -19.43 + 5\log_{10} h$, or $M_i < -20.20$ for $h = 0.7$) contains $2,239,661$ galaxies, of which $897,604$ qualify as passive red galaxies with $\mathrm{SSFR} < 1.5 \times 10^{-11}\,h\,\mathrm{yr}^{-1}$.[^raw]
- Selecting clusters with richness $20 \le \lambda \le 100$ across three orthogonal projections yields $9,196$ clusters in `CS60` ($\Delta z_m = 60\,h^{-1}\,\mathrm{Mpc}$), $9,213$ in `CS120` ($\Delta z_m = 120\,h^{-1}\,\mathrm{Mpc}$), and $8,930$ in `CS250` ($\Delta z_m = 250\,h^{-1}\,\mathrm{Mpc}$), comparable to the $8,648$ SDSS/DR8 clusters in More et al. (2016); rescaling to the [Planck](../entities/planck.md) 2013 cosmology reduces the counts to $2,307$, $2,244$, and $2,407$, respectively.[^raw]
- Between $18.8\%$ (`CS60`), $21.8\%$ (`CS120`), and $26.7\%$ (`CS250`) of clusters share at least one member galaxy with another cluster in the same projection, with an average overlap of $\sim 14$ galaxies out of $37\text{--}46$ members per cluster.[^raw]
- In 2D projection, `CS250` reproduces the observed large-scale assembly bias ($b_{\rm lo}/b_{\rm hi} \sim 1.5$ over $5\,h^{-1}\,\mathrm{Mpc} < R < 30\,h^{-1}\,\mathrm{Mpc}$); reducing $\Delta z_m$ to $120\,h^{-1}\,\mathrm{Mpc}$ slightly weakens the signal and reducing it to $60\,h^{-1}\,\mathrm{Mpc}$ weakens it significantly, while having negligible impact on the logarithmic slope profiles.[^raw]
- In 3D, assembly bias over $3\text{--}30\,h^{-1}\,\mathrm{Mpc}$ drops to $b \sim 1.15$, and the peak of the low-to-high concentration galaxy number density ratio shifts from $R \sim 800\,h^{-1}\,\mathrm{kpc}$ in 2D to $r \sim 2.5\,h^{-1}\,\mathrm{Mpc}$ in 3D.[^raw]
- In redshift space, the small-radius excess of high-concentration clusters appears at velocity offsets $\sim 800\,\mathrm{km}\,\mathrm{s}^{-1}$, the excess around low-concentration clusters at $500\,h^{-1}\,\mathrm{kpc} < R < 2\,h^{-1}\,\mathrm{Mpc}$ is offset in depth by $\sim 1\,h^{-1}\,\mathrm{Mpc}$, and the large-scale excess responsible for apparent assembly bias is distributed nearly uniformly across the full allowed depth $\pm \Delta z_m$.[^raw]
- Varying the cluster radius scaling parameter $\eta \in \{2/3, 1, 3/2\}$ shifts the peak of the low-to-high concentration profile ratio to match $\langle R_c \rangle$ and forces the logarithmic slope profiles of $\Delta\Sigma_g$ for the two subsamples to cross near $R \sim \langle R_c \rangle$ at a slope of approximately $-1.4$.[^raw]

## Key Equations & Formalism
- Cluster richness–radius relation adopted from redMaPPer (Rykoff et al. 2014):
  $$R_c(\lambda) = 1.0 \left(\frac{\lambda}{100}\right)^{0.2}\,h^{-1}\,\mathrm{Mpc}$$
  where $R_c$ is the physical outer cluster radius and $\lambda = N_g - \bar{N}$ is the background-subtracted richness.[^raw]
- Mean projected member distance and projected galaxy concentration:
  $$\langle R_{\mathrm{mem}} \rangle = \frac{1}{N_{\mathrm{mem}}} \sum_{i=1}^{N_{\mathrm{mem}}} R_{\mathrm{mem}, i}, \qquad c_{\rm gal} = \frac{R_c}{\langle R_{\mathrm{mem}} \rangle}$$
  where $R_{\mathrm{mem}, i}$ is the projected separation of the $i$-th member from the central galaxy and $N_{\mathrm{mem}}$ is the number of cluster members.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness ($\lambda = N_g - \bar{N}$) | dimensionless |
| $R_c(\lambda)$ | Outer cluster radius defining richness and membership | $h^{-1}\,\mathrm{Mpc}$ (physical) |
| $c_{\rm gal}$ | Projected galaxy concentration ($R_c / \langle R_{\rm mem} \rangle$) | dimensionless |
| $\langle R_{\rm mem} \rangle$ | Mean projected distance of cluster members from centre | $h^{-1}\,\mathrm{Mpc}$ |
| $\Delta z_m$ | Maximal allowed redshift-space depth offset for members | $h^{-1}\,\mathrm{Mpc}$ |
| $N_g$ | Number of red galaxies within $R_c$ and $\Delta z_m$ | dimensionless |
| $\bar{N}$ | Expected uncorrelated background galaxy count within $R_c$ and $\Delta z_m$ | dimensionless |
| $R$ | Projected radial separation from cluster centre | $h^{-1}\,\mathrm{Mpc}$ or $h^{-1}\,\mathrm{kpc}$ |
| $r$ | Three-dimensional radial separation from cluster centre | $h^{-1}\,\mathrm{Mpc}$ |
| $\Delta\Sigma_g$ | Projected galaxy surface number density profile | $h^2\,\mathrm{Mpc}^{-2}$ |
| $b_{\rm lo}/b_{\rm hi}$ | Relative large-scale bias of low- to high-concentration clusters | dimensionless |
| $\eta$ | Scaling parameter modulating $R_c$ in richness-radius tests | dimensionless |
| $\gamma$ | Logarithmic slope of the projected density profile | dimensionless |

## Data, Mocks & Tools Used
- **Millennium Simulation** (`entities/millennium-simulation`, candidate) — $500\,h^{-1}\,\mathrm{Mpc}$ dark-matter-only N-body simulation ($2160^3$ particles of mass $8.6 \times 10^8\,h^{-1}\,M_\odot$, softening $5\,h^{-1}\,\mathrm{kpc}$) analysed at $z = 0.24$ with the Guo et al. (2011) semi-analytic galaxy catalogue.[^raw]
- **Millennium-II Simulation** (`entities/millennium-ii`, candidate) — higher-resolution simulation used alongside Millennium to tune the Guo et al. (2011) semi-analytic model.[^raw]
- [SUBFIND](../entities/subfind.md) — subhalo finder used to construct the Millennium halo and subhalo merger trees.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric cluster and galaxy profiles from Miyatake et al. (2016) and More et al. (2016) used as the observational benchmark.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster-finding algorithm whose richness–radius relation and membership logic are simplified and emulated on the simulation.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — source of the DR8 cluster and galaxy catalogues compared against simulations.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder used in the observational analyses and emulated via a simplified projection algorithm.[^raw]
- [Planck](../entities/planck.md) — 2013 cosmology used in the rescaled Henriques et al. (2015) Millennium catalogue check.[^raw]
- **Millennium Simulation** (`entities/millennium-simulation`, candidate) — primary N-body simulation and galaxy database used in this study.[^raw]
- **Millennium-II Simulation** (`entities/millennium-ii`, candidate) — calibration simulation for the Guo et al. (2011) semi-analytic model.[^raw]
- [SUBFIND](../entities/subfind.md) — algorithm identifying haloes and self-bound subhaloes in Millennium.[^raw]
- [WMAP](../entities/wmap.md) — first-year cosmology ($\sigma_8 = 0.9$) adopted by the original Millennium Simulation.[^raw]

## Concepts Covered
- [Halo Assembly Bias](../concepts/assembly-bias.md) — tested in 2D projection versus 3D matter and galaxy distributions as a function of $c_{\rm gal}$.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — outer caustic slope minimum investigated in 2D and 3D stacked profiles and shown to be confused with $R_c$ artifacts.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — identified as the primary driver of the apparent 2D assembly bias via foreground/background groups projected onto low-concentration clusters.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — background-subtracted red-galaxy count $\lambda$ within $R_c(\lambda)$ used to define the $20 \le \lambda \le 100$ cluster sample.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — imprint of cluster-definition radius $R_c$ and concentration splitting $c_{\rm gal}$ on stacked profiles.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — observational context from Miyatake et al. (2016) and analogous projected galaxy surface density $\Delta\Sigma_g$ profiles.[^raw]

## Limitations & Caveats
- The cluster finder is a simplified redMaPPer analogue using hard cuts in $R_c$ and $\Delta z_m$ rather than full photometric-redshift and radial membership probabilities.[^raw]
- The original Millennium Simulation uses a first-year WMAP cosmology with $\sigma_8 = 0.9$, which boosts rich cluster abundance by a factor of $\sim 3$ relative to Planck cosmology, and is analysed at a single snapshot ($z = 0.24$).[^raw]
- Passive galaxies are selected via $\mathrm{SSFR} < 1.5 \times 10^{-11}\,h\,\mathrm{yr}^{-1}$ rather than model colours to avoid dust-attenuation uncertainties.[^raw]
- No single value of the radius scaling parameter $\eta$ simultaneously reproduces the observed SDSS logarithmic slope curves for both low- and high-concentration clusters, indicating sensitivity to exact redMaPPer and $c_{\rm gal}$ implementation details.[^raw]

## Key Figures
- `gal_surf_dens_rat_Rc_comp.pdf` — ratio of projected galaxy number density profiles for low- and high-concentration `CS250` subsamples compared across $\eta = 2/3, 1, 3/2$ and SDSS observations, with vertical lines marking $\langle R_c \rangle$.[^raw]
- `gal_surf_dens_deriv_Rc_comp.pdf` — logarithmic derivatives of simulated and observed $\Delta\Sigma_g$ profiles for $\eta = 2/3, 1, 3/2$ showing the slope crossing near $\langle R_c \rangle$.[^raw]
- `gal_surf_dens_prof_250.pdf`, `gal_surf_dens_prof_deep.pdf`, `gal_surf_dens_prof_rats.pdf`, `gal_surf_dens_rat_comp.pdf` — projected galaxy surface density profiles and low/high-concentration ratios across depth-offset samples.[^raw]
- `gal_surf_dens_deriv_250.pdf`, `gal_surf_dens_deriv_deep.pdf` — logarithmic derivatives of projected galaxy surface density profiles.[^raw]
- `3d_gal_dens_deriv_comp.pdf`, `3d_gal_dens_rat_comp.pdf`, `3d_mat_dens_deriv_comp.pdf`, `3d_mat_dens_rat_comp.pdf`, `3d_mat_dens_stack_comp.pdf` — 3D galaxy and matter density profiles, ratios, and logarithmic derivatives comparing low- and high-concentration subsamples.[^raw]
- `asymmetry_norsd.pdf`, `asymmetry_rsd.pdf` — 2D projected separation vs. line-of-sight depth diagnostics without and with redshift-space distortions.[^raw]

[^raw]: Busch, Philipp (2017). "Assembly bias and splashback in galaxy clusters." 2017MNRAS.470.4767B.
