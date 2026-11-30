---
type: Source
title: "Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time"
description: "Demonstrates that a non-parametric abundance-matching model relating galaxy luminosity monotonically to halo maximum circular velocity—evaluated at accretion for subhalos and at observation for distinct halos—reproduces luminosity-dependent galaxy clustering from z ~ 5 to z ~ 0."
tags: ["galaxy-clustering", "halo-model", "abundance-matching"]
aliases: ["2006ApJ...647..201C", "astro-ph/0512234"]
bibcode: "2006ApJ...647..201C"
arxiv: "astro-ph/0512234"
doi: "10.48550/arXiv.astro-ph/0512234"
year: 2006
first_author: "Conroy, Charlie"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006ApJ...647..201C"
sources:
  - id: "raw"
    resource: "../../raw/2006ApJ...647..201C"
    title: "Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time"
    author: "human:conroy"
    last_modified: "2006-01-01T00:00:00Z"
---

# Conroy (2006): Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time

## Summary
Conroy, Wechsler, & Kravtsov (2006) use high-resolution dissipationless $\Lambda$CDM $N$-body simulations to test whether there is a one-to-one correspondence between dark matter halos (including subhalos) and luminous galaxies from $z \sim 5$ to $z \sim 0$.[^raw] They introduce a simple, non-parametric model that monotonically maps galaxy luminosity $L$ to halo maximum circular velocity $V_{\rm max}$ by preserving the observed galaxy luminosity function (i.e., matching cumulative number densities).[^raw]

The central innovation of the model is using the maximum circular velocity at the time of accretion, $V_{\rm max}^{\rm acc}$, for subhalos orbiting within larger host halos, while using the present-epoch maximum circular velocity, $V_{\rm max}^{\rm now}$, for distinct halos.[^raw] Because tidal stripping reduces $V_{\rm max}$ of subhalos after infall while tightly bound stellar components remain largely intact, $V_{\rm max}^{\rm acc}$ tracks galaxy luminosity and stellar mass far better than $V_{\rm max}^{\rm now}$.[^raw]

Comparing simulated halo clustering against observations from SDSS ($z \sim 0$), DEEP2 ($z \sim 1$), and Lyman-break galaxy (LBG) samples ($z \sim 3$–$5$), the model reproduces the shape, amplitude, luminosity dependence, and small-scale one-halo upturn of the two-point correlation function across $0.1 < r_p / (h^{-1}\,{\rm Mpc}) < 10.0$.[^raw]

## Key Claims & Measurements
- **Cosmology & simulation suite:** Two Adaptive Refinement Tree (ART) dissipationless $\Lambda$CDM simulations with $(\Omega_m, \Omega_\Lambda, h, \sigma_8) = (0.3, 0.7, 0.7, 0.9)$ and $512^3$ particles: **L80** ($80\,h^{-1}\,{\rm Mpc}$ box, $m_p = 3.16 \times 10^8\,h^{-1}\,M_\odot$, $h_{\rm peak} = 1.2\,h^{-1}\,{\rm kpc}$, complete above $50$ particles or $1.6 \times 10^{10}\,h^{-1}\,M_\odot$) and **L120** ($120\,h^{-1}\,{\rm Mpc}$ box, $m_p = 1.07 \times 10^9\,h^{-1}\,M_\odot$, $h_{\rm peak} = 1.8\,h^{-1}\,{\rm kpc}$).[^raw]
- **Merger-tree tracking:** Halo histories are tracked across $48$ timesteps from $z=7$ to $z=0$ in L80 and $89$ timesteps in L120 to record $V_{\rm max}^{\rm acc}$ when a subhalo first enters a larger distinct halo's virial radius ($180$ times the mean density).[^raw]
- **Clustering match across cosmic time:** The $L$–$V_{\rm max}$ abundance-matching model reproduces the projected two-point correlation function over $0.1 < r_p / (h^{-1}\,{\rm Mpc}) < 10.0$ for SDSS at $z \sim 0$, DEEP2 at $z \sim 1$, and the angular two-point correlation function of LBGs at $z \sim 3$–$5$, including the small-scale upturn from a power law.[^raw]
- **Role of $V_{\rm max}^{\rm acc}$ vs. $V_{\rm max}^{\rm now}$:** Selecting subhalos by $V_{\rm max}^{\rm acc}$ rather than $V_{\rm max}^{\rm now}$ produces a slight increase in large-scale clustering and a much stronger increase on small scales due to tidal stripping of subhalos inside host halos.[^raw]
- **Orphan galaxy constraint:** An "orphan" galaxy fraction (galaxies whose host subhalos were tidally disrupted) greater than $10\%$ is inconsistent with SDSS $z \sim 0$ galaxy correlation functions across all luminosities under the assumed cosmology and zero-scatter $L$–$V_{\rm max}^{\rm acc}$ relation.[^raw]
- **LBG host population:** Roughly $\sim 90\%$ of LBGs at $z \sim 3$–$5$ are central galaxies in distinct halos, while the remaining subhalo/satellite fraction is sufficient to drive the observed small-scale upturn in the LBG correlation function, indicating LBGs are fair tracers of the overall halo population.[^raw]
- **Origin of high-$z$ small-scale upturn:** Although the overall subhalo fraction decreases with increasing redshift, the average host halo mass decreases toward the sample threshold $M_{\rm min}$, making the 1-halo term "peakier" and the departure from a power law stronger at high $z$.[^raw]

## Key Equations & Formalism
- **Maximum circular velocity definition** (computed after iteratively removing unbound particles around BDM density maxima):
  $$V_{\rm max} = \left.\sqrt{\frac{GM(<r)}{r}}\right|_{\rm max}$$
  where $M(<r)$ is the bound mass enclosed within radius $r$ of the halo center.[^raw]
- **Hybrid velocity assignment for luminosity matching:**
  $$V_{\rm max}^{\rm model} = \begin{cases} V_{\rm max}^{\rm now} & \text{(distinct halos)} \\ V_{\rm max}^{\rm acc} & \text{(subhalos)} \end{cases}$$
  monotonically matched to galaxy luminosity $L$ by equating cumulative number densities $n(>L)$ and $n(>V_{\rm max}^{\rm model})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $V_{\rm max}$ | Maximum circular velocity of a halo ($\sqrt{GM(<r)/r}\|_{\rm max}$) | $\mathrm{km\,s^{-1}}$ |
| $V_{\rm max}^{\rm acc}$ | Maximum circular velocity of a subhalo at the epoch of accretion | $\mathrm{km\,s^{-1}}$ |
| $V_{\rm max}^{\rm now}$ | Maximum circular velocity of a halo at the epoch of observation | $\mathrm{km\,s^{-1}}$ |
| $L$ | Galaxy luminosity | $L_\ast$ or band magnitude |
| $n$ | Cumulative comoving number density of halos or galaxies | $h^3\,\mathrm{Mpc}^{-3}$ |
| $r_p$ | Projected comoving pair separation | $h^{-1}\,\mathrm{Mpc}$ |
| $r_{\rm find}$ | Minimum halo separation sphere radius in BDM ($50\,h^{-1}\,\mathrm{kpc}$) | $h^{-1}\,\mathrm{kpc}$ |
| $m_p$ | $N$-body simulation particle mass | $h^{-1}\,M_\odot$ |
| $h_{\rm peak}$ | Peak spatial force resolution of the ART simulation | $h^{-1}\,\mathrm{kpc}$ |
| $M_{\rm min}$ | Threshold host halo mass for a luminosity-selected sample | $h^{-1}\,M_\odot$ |
| $\Omega_m, \Omega_\Lambda$ | Present-day matter and vacuum energy density parameters | dimensionless ($0.3, 0.7$) |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless ($0.9$) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — $z \sim 0$ luminosity-selected galaxy clustering measurements.[^raw]
- [DEEP2](../entities/deep2.md) — $z \sim 1$ galaxy clustering measurements.[^raw]
- **GOODS** (`entities/goods`, candidate) — High-redshift clustering data referenced in acknowledgments.[^raw]
- **PSCz** (`entities/pscz`, candidate) — Local galaxy survey referenced in prior halo-clustering comparisons.[^raw]
- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — $N$-body code used to run the L80 and L120 $\Lambda$CDM simulations.[^raw]
- **Bound Density Maxima (BDM)** (`entities/bdm`, candidate) — Halo and subhalo finder (paired with `smooth` SPH density estimation).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Low-redshift ($z \sim 0$) galaxy clustering benchmark.[^raw]
- [DEEP2](../entities/deep2.md) — Intermediate-redshift ($z \sim 1$) galaxy clustering benchmark.[^raw]
- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — Simulation code for L80 and L120.[^raw]
- **Bound Density Maxima (BDM)** (`entities/bdm`, candidate) — Halo/subhalo identification algorithm.[^raw]

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo decomposition explaining the small-scale upturn in the two-point correlation function.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Implied central + satellite occupation and its redshift evolution near $M_{\rm min}$.[^raw]
- [Galaxy Stellar Mass Function / Luminosity Function](../concepts/stellar-mass-function.md) — Preserved via monotonic abundance matching to $V_{\rm max}$.[^raw]
- **Subhalo Abundance Matching** (`concepts/subhalo-abundance-matching`, candidate) — Non-parametric $L$–$V_{\rm max}^{\rm acc}$ mapping for subhalos and $L$–$V_{\rm max}^{\rm now}$ for distinct halos.[^raw]

## Limitations & Caveats
- **Dissipationless simulations:** Baryonic physics (gas cooling, star formation, and adiabatic contraction/baryon condensation) is omitted, so simulated $V_{\rm max}$ cannot be directly equated to observed Tully–Fisher velocities.[^raw]
- **Zero scatter assumed:** The fiducial model includes no scatter in the $L$–$V_{\rm max}$ relation; while $L < L_\ast$ clustering is insensitive to scatter, scatter is expected from Tully–Fisher/Faber–Jackson relations and affects the brightest galaxies, where galaxy-galaxy clustering favors small scatter while galaxy-mass clustering appears to require significant scatter.[^raw]
- **No separate central/satellite modeling:** Central and satellite galaxies are assigned luminosities from the same $L$–$V_{\rm max}$ relation without modeling distinct stellar-population aging or quenching histories.[^raw]
- **Fixed cosmology:** Results are evaluated for a single flat $\Lambda$CDM model with $\sigma_8 = 0.90$.[^raw]

## Key Figures
- `f1.eps` — Cumulative velocity function of all halos in L80 from $z=4$ to $z=0$ (top panel) and cumulative subhalo fraction as a function of $V_{\rm max}^{\rm acc}$ and redshift (bottom panel).[^raw]
- `f2.eps` — Projected two-point correlation function at $z \sim 0$ comparing halo selection by $V_{\rm max}^{\rm acc}$ versus $V_{\rm max}^{\rm now}$ across four number density thresholds.[^raw]
- `f3.eps`, `f4.eps`, `f5a.eps`, `f5b.eps`, `f6.eps`, `f7.eps`, `f8a.eps`, `f8b.eps`, `f9.eps`, `f10.eps`, `f11.eps` — Additional figures present in the raw directory (covering clustering comparisons across redshifts, HOD, and galaxy-mass correlation functions such as `f:xigm`).[^raw]

[^raw]: Conroy, Charlie (2006). "Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time." 2006ApJ...647..201C.
