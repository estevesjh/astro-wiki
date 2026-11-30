---
type: Source
title: "Galaxy evolution in groups and clusters: satellite star formation histories and quenching time-scales in a hierarchical Universe"
description: "Combines SDSS DR7 group catalogs with a high-resolution N-body simulation to constrain a delayed-then-rapid quenching scenario for satellite galaxies and show that group preprocessing drives the host-halo mass dependence of satellite quiescence."
tags: ["galaxy-evolution", "galaxy-quenching", "groups-and-clusters"]
aliases: ["2013MNRAS.432..336W", "1206.3571"]
bibcode: "2013MNRAS.432..336W"
arxiv: "1206.3571"
doi: "10.48550/arXiv.1206.3571"
year: 2013
first_author: "Wetzel, Andrew R."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.432..336W"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.432..336W"
    title: "Galaxy evolution in groups and clusters: satellite star formation histories and quenching time-scales in a hierarchical Universe"
    author: "human:wetzel"
    last_modified: "2013-01-01T00:00:00Z"
---

# Wetzel (2013): Galaxy evolution in groups and clusters: satellite star formation histories and quenching time-scales in a hierarchical Universe

## Summary

Wetzel et al. (2013) investigate the star formation histories and quenching timescales of satellite galaxies ($M_* > 5 \times 10^9\,M_\odot$) at $z \approx 0$ by combining galaxy group and cluster catalogs from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 7 with a high-resolution cosmological $N$-body simulation ($2048^3$ particles in a $250\,h^{-1}\,\mathrm{Mpc}$ box).[^raw] To compare models to observations without projection or redshift-space biases, the authors apply the same group-finding algorithm to a mock galaxy catalog constructed via subhalo abundance matching (SHAM) on tracked dark matter subhalos.[^raw]

Accounting for hierarchical halo growth, group preprocessing, and ejected orbits, the study finds that satellite infall typically occurred at $z \sim 0.5$ ($\sim 5\,\mathrm{Gyr}$ ago) and constructs an empirical parametrization for central galaxy star formation rates (SFRs) and quiescent fractions to set accurate initial conditions at infall.[^raw] Using the full specific star formation rate ($\mathrm{SSFR}$) distribution rather than a simple quiescent fraction cut, the authors demonstrate that satellites follow a "delayed-then-rapid" quenching history: their SFRs evolve unaffected for $2\text{--}4\,\mathrm{Gyr}$ after infall before quenching rapidly with an $e$-folding fading timescale of $< 0.8\,\mathrm{Gyr}$.[^raw]

These quenching timescales decrease with increasing satellite stellar mass but show no significant dependence on host halo mass.[^raw] Consequently, the observed increase in the satellite quiescent fraction with host halo mass arises from satellites having been quenched in lower-mass groups prior to falling into a cluster (group preprocessing), which accounts for up to half of quenched satellites in massive clusters.[^raw] Because of the long pre-quenching delay, satellites experience substantial stellar mass growth after infall, nearly identical to central galaxies, providing physical support for SHAM.[^raw]

## Key Claims & Measurements

- **Volume-limited SDSS DR7 sample:** Combines two volume-limited samples with $M_r - 5\log(h) < -18$ ($z < 0.04$, complete to $M_* = 5 \times 10^9\,M_\odot$) and $M_r - 5\log(h) < -19$ ($0.04 < z < 0.06$, complete to $M_* = 1.3 \times 10^{10}\,M_\odot$), yielding an overall median redshift of $z = 0.045$.[^raw]
- **Typical satellite infall epoch:** Properly accounting for group preprocessing and ejected orbits, satellite infall typically occurred at $z \sim 0.5$, or $\sim 5\,\mathrm{Gyr}$ ago.[^raw]
- **Dominance of satellite quenching at low mass:** Satellite quenching is the dominant process responsible for building up the entire quiescent galaxy population at $M_* < 10^{10}\,M_\odot$.[^raw]
- **Delayed-then-rapid quenching timescales:** Satellite SFRs evolve environmentally unaffected for $t_{\rm Q, delay} = 2\text{--}4\,\mathrm{Gyr}$ after infall, followed by rapid quenching with an exponential $e$-folding fading timescale $\tau_{\rm Q, fade} = 0.8\text{--}0.2\,\mathrm{Gyr}$ across $M_* = 5 \times 10^9$ to $2 \times 10^{11}\,M_\odot$ (always $< 0.8\,\mathrm{Gyr}$).[^raw]
- **Independence from host halo mass and role of group preprocessing:** Quenching timescales are shorter for more massive satellites but do not depend on host halo mass; group preprocessing in lower-mass halos prior to cluster infall accounts for up to half of all quenched satellites in massive clusters.[^raw]
- **Onset relative to pericentric passage:** In an NFW potential with typical initial orbital parameters, the average time from infall to first pericentric passage is $2(1 + z)^{-3/2}\,\mathrm{Gyr}$ independent of satellite mass, meaning quenching begins near first pericentric passage for massive satellites and $1\text{--}2\,\mathrm{Gyr}$ after pericentric passage for lower-mass satellites.[^raw]
- **Comparison with molecular gas depletion times:** Observed SDSS molecular gas depletion times are $\sim 1\,\mathrm{Gyr}$ at $M_* = 10^{10\text{--}11}\,M_\odot$ and $\sim 2\,\mathrm{Gyr}$ near $\mathrm{SSFR} \sim 10^{-11}\,\mathrm{yr}^{-1}$, which are longer than $\tau_{\rm Q, fade}$ and suggest that additional processes beyond simple gas consumption may act near the quenching threshold.[^raw]
- **Group-finder interlopers:** [Projection Effects](../concepts/projection-effects.md) and [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) cause an average of $\sim 10\%$ of galaxies to be mis-assigned between central and satellite status in the group catalog.[^raw]
- **Redshift evolution:** Applying the $z = 0$ quenching timescales to higher redshifts matches the observed global quiescent fraction within uncertainties at $z \lesssim 0.3$ but under-quenches at higher $z$, implying shorter satellite quenching timescales at higher redshift ($t_{\rm Q} \propto (1 + z)^{-3/2}$).[^raw]

## Key Equations & Formalism

- **Specific star formation rate ($\mathrm{SSFR}$):** Defined as the star formation rate normalized by stellar mass, derived from SDSS emission lines (primarily $\mathrm{H}\alpha$) at $\mathrm{SSFR} \gtrsim 10^{-11}\,\mathrm{yr}^{-1}$ and from $D_n4000$ at $\mathrm{SSFR} \lesssim 10^{-12}\,\mathrm{yr}^{-1}$:
  $$\mathrm{SSFR} = \frac{\mathrm{SFR}}{M_*}$$
  where $\mathrm{SFR}$ is the star formation rate and $M_*$ is the galaxy stellar mass.[^raw]
- **Host halo virial mass definition:** Groups in the SDSS catalog are assigned dark matter halo masses using a spherical overdensity threshold of $200$ times the mean background matter density $\bar{\rho}_{\rm m}$:
  $$M_{200\mathrm{m}} = 200\,\bar{\rho}_{\rm m}\,\frac{4}{3}\pi R_{200\mathrm{m}}^3$$
  where $R_{200\mathrm{m}}$ is the virial radius.[^raw]
- **Group halo mass assignment via abundance matching:** Group halo masses are assigned by matching the cumulative number density of dark matter halos to that of galaxy groups ranked by total stellar mass:
  $$n(> M_{\rm vir, halo}) = n(> M_{\rm star, group})$$
  using the [Halo Mass Function](../concepts/halo-mass-function.md) of Tinker et al. (2008).[^raw]
- **Halo crossing time and pericentric passage timescale:** Under the $200\bar{\rho}_{\rm m}$ virial definition, the halo crossing time is independent of host halo mass:
  $$t_{\rm cross} = \frac{R_{\rm vir}}{V_{\rm vir}} = 2.7 (1 + z)^{-3/2}\,\mathrm{Gyr}$$
  while numerical orbit integration in an NFW potential yields an average infall-to-first-pericenter time of $2(1 + z)^{-3/2}\,\mathrm{Gyr}$.[^raw]
- **Redshift scaling of quenching time:** Requiring a non-evolving satellite quiescent fraction at fixed mass relative to the dynamical friction lifetime implies:
  $$t_{\rm Q} \propto (1 + z)^{-3/2}$$
  where $t_{\rm Q}$ is the total satellite quenching time.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $M_\odot$ (Chabrier IMF, $h = 0.7$) |
| $\mathrm{SFR}$ | Galaxy star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\mathrm{SSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ |
| $f_{\rm sat, Q}$ | Fraction of satellite galaxies that are quiescent | dimensionless |
| $M_{200\mathrm{m}}$ | Host halo virial mass enclosing $200\bar{\rho}_{\rm m}$ | $M_\odot$ ($h = 0.7$) |
| $R_{200\mathrm{m}}$ | Host halo virial radius enclosing $200\bar{\rho}_{\rm m}$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ ($h = 0.7$) |
| $M_{\rm subhalo}$ | Dark matter subhalo mass | $M_\odot$ ($h = 0.7$) |
| $t_{\rm Q, delay}$ | Delay time after infall before satellite quenching starts | $\mathrm{Gyr}$ |
| $\tau_{\rm Q, fade}$ | Exponential $e$-folding fading timescale during quenching | $\mathrm{Gyr}$ |
| $t_{\rm Q}$ | Total satellite quenching timescale after infall | $\mathrm{Gyr}$ |
| $t_{\rm cross}$ | Halo crossing time ($R_{\rm vir}/V_{\rm vir}$) | $\mathrm{Gyr}$ |
| $b$ | Friends-of-Friends linking length in mean inter-particle spacing units | dimensionless ($b = 0.168$) |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 NYU Value-Added Galaxy Catalog (`kcorrect` stellar masses with Chabrier IMF) and MPA-JHU spectral reductions ($\mathrm{H}\alpha$ and $D_n4000$ SSFRs) used to build the $z \approx 0$ galaxy and group catalogs.[^raw]
- **TreePM $N$-body Simulation** — Dissipationless $2048^3$-particle simulation in a $250\,h^{-1}\,\mathrm{Mpc}$ box ($m_{\rm p} = 1.98 \times 10^8\,M_\odot$, $2.5\,h^{-1}\,\mathrm{kpc}$ Plummer softening, $\Omega_{\rm m} = 0.274$, $\Omega_{\rm b} = 0.0457$, $h = 0.7$, $n = 0.95$, $\sigma_8 = 0.8$, 45 outputs from $z = 10$ to $0$) used to track host halos (FoF $b = 0.168$) and subhalos (FoF6D) and construct a mock group catalog.[^raw]
- [SUBFIND](../entities/subfind.md) — Benchmarked against the FoF6D subhalo finder, showing good agreement for massive well-resolved subhalos while FoF6D is more robust for low-mass and central-passage subhalos.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR7 galaxy and group catalogs) and literature baseline.[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo finder compared against FoF6D.[^raw]
- [COSMOS](../entities/cosmos.md) — Referenced for X-ray-selected group observations out to $z \sim 1$ supporting non-evolving satellite quiescent fractions.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Referenced in comparison with semi-analytic modeling of satellite infall and group preprocessing by De Lucia et al. (2012).[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Core topic; constrains the delayed-then-rapid satellite quenching scenario, delay and fading timescales, and group preprocessing.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used for abundance-matching group halo masses.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Used for numerical integration of satellite orbits to determine the average time to first pericentric passage.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Causes $\sim 10\%$ central/satellite mis-assignment in the SDSS group catalog, accounted for via the mock group catalog.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Contributes to group-finder interlopers alongside projection effects.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Referenced via clustering-based constraints on redshift evolution of satellite quiescent fractions (Tinker & Wetzel 2010).[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a physical mechanism that strips diffuse atomic gas from outer discs while leaving dense molecular gas largely intact.[^raw]

## Limitations & Caveats

- **Dependence on SHAM accuracy:** The derived quenching timescales rely on the statistical accuracy of subhalo abundance matching (with $0.15\,\mathrm{dex}$ scatter) for assigning stellar masses to central and satellite subhalos across $z = 0\text{--}1$; any SHAM bias in satellite stellar masses would bias the inferred timescales.[^raw]
- **Redshift validity ($z \sim 0$):** The constrained timescales apply directly to $z \sim 0$ satellites (sensitive to SFR evolution within the last $\sim 4\,\mathrm{Gyr}$) and appear to be shorter at higher redshift ($z > 0.3$).[^raw]
- **No-rejuvenation ansatz:** The models assume that once a satellite is quenched, it remains quiescent indefinitely without subsequent rejuvenation.[^raw]
- **Upper limits on low SSFRs:** Spectral SSFR measurements below $\sim 10^{-12}\,\mathrm{yr}^{-1}$ rely on $D_n4000$ and represent upper limits to the true star formation rate.[^raw]
- **Group-finder interlopers:** Projection effects and redshift-space distortions mis-assign $\sim 10\%$ of galaxies between central and satellite classes, requiring forward modeling through a mock group catalog.[^raw]

## Key Figures

- `fig1.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig2.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig3a.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig3b.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig3c.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig4.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig5.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig6.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig10a.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig10b.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig10c.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig11.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig12.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig13a.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]
- `fig13b.pdf` — Extracted figure in raw directory (details not included in provided text excerpt).[^raw]

[^raw]: Wetzel, Andrew R. (2013). "Galaxy evolution in groups and clusters: satellite star formation histories and quenching time-scales in a hierarchical Universe." 2013MNRAS.432..336W.
