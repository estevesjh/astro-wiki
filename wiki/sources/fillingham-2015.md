---
type: Source
title: "Taking care of business in a flash: constraining the time-scale for low-mass satellite quenching with ELVIS"
description: "Combines Local Group dwarf galaxy observations with the ELVIS N-body simulation suite to show that low-mass satellites (10^6-10^8 M_sun) quench rapidly (~2 Gyr) via ram-pressure stripping, whereas more massive satellites quench over longer timescales (~8 Gyr) consistent with starvation."
tags: ["galaxy-evolution", "galaxy-quenching", "ram-pressure-stripping", "local-group"]
aliases: ["2015MNRAS.454.2039F", "1503.06803"]
bibcode: "2015MNRAS.454.2039F"
arxiv: "1503.06803"
doi: "10.1093/mnras/stv2058"
year: 2015
first_author: "Fillingham, Sean P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.454.2039F"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.454.2039F"
    title: "Taking care of business in a flash: constraining the time-scale for low-mass satellite quenching with ELVIS"
    author: "human:fillingham"
    last_modified: "2015-01-01T00:00:00Z"
---

# Fillingham (2015): Taking care of business in a flash: constraining the time-scale for low-mass satellite quenching with ELVIS

## Summary

Fillingham (2015) investigates the environmental quenching timescale ($\tau_{\rm quench}$) of low-mass satellite galaxies ($M_{\star} \sim 10^{6}$–$10^{8}~{\rm M}_{\odot}$) in the Local Group by combining observations of Milky Way and M31 dwarf satellites with the Exploring the Local Volume In Simulations (ELVIS) suite of high-resolution dissipationless $N$-body simulations.[^raw] Selecting bound satellites within $300$~kpc of the Milky Way or M31 and classifying galaxies with atomic hydrogen (${\rm H\,\textsc{i}}$) gas fractions below $10\%$ as quenched, the authors identify $12$ satellites in this stellar mass range, of which $11$ are quenched ($>90\%$) and only one (IC 10) is star-forming.[^raw]

By mapping Local Group dwarfs onto surviving ELVIS subhalos ($V_{\rm max}/V_{\rm peak} > 0.3$) with peak masses ${\rm M}_{\rm peak} = 5 \times 10^{9}$–$6 \times 10^{10}~{\rm M}_{\odot}$, the paper finds that reproducing the high observed quenched fraction requires a very short post-infall quenching timescale of $\tau_{\rm quench} \sim 2$~Gyr.[^raw] This contrasts sharply with the $\sim 8$~Gyr (and $>7$~Gyr at $M_{\star} \sim 10^{8.5}$–$10^{9.5}~{\rm M}_{\odot}$) quenching timescales inferred for more massive satellites in the literature.[^raw]

Combining these results with cold gas (${\rm H}_{2}$ plus ${\rm H\,\textsc{i}}$) depletion timescales of field galaxies, the authors argue for a transition in the dominant environmental quenching mechanism at a critical stellar mass scale of $M_{\star} \sim 10^{8}~{\rm M}_{\odot}$.[^raw] Above $\sim 10^{8}~{\rm M}_{\odot}$, quenching timescales match total cold gas depletion times, favoring starvation; below $\sim 10^{8}~{\rm M}_{\odot}$, total gas depletion times exceed $\gtrsim 10$~Gyr due to abundant atomic gas, so rapid quenching on the host halo dynamical time ($\tau_{\rm dyn} \sim 1$–$2$~Gyr) is attributed to ram-pressure stripping by an extended ($\sim 150$~kpc) hot circumgalactic medium around the Milky Way and M31.[^raw]

## Key Claims & Measurements

- **Local Group quenched fraction ($10^{6}$–$10^{8}~{\rm M}_{\odot}$):** Out of $12$ bound satellites within $300$~kpc of the Milky Way or M31, $11$ have ${\rm H\,\textsc{i}}$ gas fractions $<10\%$ and are classified as quenched ($>90\%$), leaving only IC 10 as star-forming.[^raw]
- **Sensitivity to lower mass limit:** Extending the stellar mass floor down to $3 \times 10^{5}~{\rm M}_{\odot}$ adds Leo II, And XXI, And XXV, and LGS 3 (with only LGS 3 star-forming), yielding a similar quenched fraction of $\sim 87\%$.[^raw]
- **Low-mass satellite quenching timescale:** Reproducing the Local Group quenched fraction in ELVIS requires $\tau_{\rm quench} \sim 2$~Gyr following infall for $M_{\star} \sim 10^{6}$–$10^{8}~{\rm M}_{\odot}$.[^raw]
- **High-mass satellite quenching timescale:** More massive satellites ($M_{\star} \sim 10^{8}$–$10^{11}~{\rm M}_{\odot}$) require significantly longer quenching timescales ($\sim 8$~Gyr, and $>7$~Gyr at $\sim 10^{8.5}$–$10^{9.5}~{\rm M}_{\odot}$ from prior work), consistent with cold gas (${\rm H}_{2}$ + ${\rm H\,\textsc{i}}$) depletion times under starvation.[^raw]
- **Critical transition mass scale:** A sharp change in quenching efficiency occurs near $M_{\star} \sim 10^{8}~{\rm M}_{\odot}$, below which field gas depletion timescales are $\gtrsim 10$~Gyr while satellite quenching operates on the host halo dynamical time ($\tau_{\rm dyn} \sim 1$–$2$~Gyr), pointing to ram-pressure stripping.[^raw]
- **ELVIS simulation parameters:** Uses $48$ Milky Way-like halos ($24$ isolated, $12$ Local Group-like pairs) with particle mass $1.9 \times 10^{5}~{\rm M}_{\odot}$, force softening $\epsilon = 141$~pc, complete to ${\rm M}_{\rm peak} > 6 \times 10^{7}~{\rm M}_{\odot}$ and $V_{\rm peak} > 12~{\rm km~s^{-1}}$ under a WMAP7 $\Lambda$CDM cosmology ($\sigma_{8}=0.801$, $\Omega_{m}=0.266$, $\Omega_{\Lambda}=0.734$, $n_{s}=0.963$, $h=0.71$).[^raw]
- **Subhalo selection:** Fiducial abundance matching selects $9$ subhalos per parent halo in ${\rm M}_{\rm peak} = 5 \times 10^{9}$–$6 \times 10^{10}~{\rm M}_{\odot}$ after excluding tidally disrupted systems with $V_{\rm max}/V_{\rm peak} \le 0.3$.[^raw]

## Key Equations & Formalism

- **Bound satellite selection criterion:**
  $$\sqrt{3} \cdot V_{\rm los} < V_{\rm esc}(r)$$
  where $V_{\rm los}$ is the observed line-of-sight velocity (scaled by $\sqrt{3}$ to account for unknown tangential velocity components) and $V_{\rm esc}(r)$ is the escape velocity at radial distance $r$ for an NFW halo with concentration $c = 8$ and total halo mass $2 \times 10^{12}~{\rm M}_{\odot}$.[^raw]

- **Subhalo survival against tidal disruption:**
  $$\frac{V_{\rm max}}{V_{\rm peak}} > 0.3$$
  where $V_{\rm max}$ is the present-day ($z=0$) maximum circular velocity and $V_{\rm peak}$ is the maximum circular velocity at the halo's peak mass (approximating $V_{\rm infall}$), removing subhalos that lost $>90\%$ of their mass since infall.[^raw]

- **Cold gas depletion timescale:**
  $$\tau_{\rm depl} = \frac{{\rm M}_{\rm gas}}{\rm SFR}$$
  where ${\rm M}_{\rm gas}$ is the mass of the satellite's cold gas reservoir upon infall and ${\rm SFR}$ is the star formation rate; in the starvation picture without further accretion, $\tau_{\rm quench}$ is bounded by $\tau_{\rm depl}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\tau_{\rm quench}$ | Satellite quenching timescale relative to host infall | Gyr |
| $\tau_{\rm depl}$ | Cold gas depletion timescale (${\rm M}_{\rm gas}/{\rm SFR}$) | Gyr |
| $\tau_{\rm dyn}$ | Host halo dynamical time | Gyr |
| $M_{\star}$ | Galaxy stellar mass | ${\rm M}_{\odot}$ |
| ${\rm M}_{\rm H\,\textsc{i}}$ | Atomic hydrogen gas mass | ${\rm M}_{\odot}$ |
| ${\rm M}_{\rm gas}$ | Cold gas reservoir mass upon infall | ${\rm M}_{\odot}$ |
| ${\rm M}_{\rm peak}$ | Peak dark matter halo mass prior to infall | ${\rm M}_{\odot}$ |
| $D_{\rm host}$ | Radial distance from nearest host galaxy (MW or M31) | kpc |
| $R_{\rm vir}$ | Host halo virial radius (adopted as $300$~kpc) | kpc |
| $V_{\rm los}$ | Line-of-sight velocity relative to host | ${\rm km~s^{-1}}$ |
| $V_{\rm esc}(r)$ | Host NFW escape velocity at radius $r$ | ${\rm km~s^{-1}}$ |
| $V_{\rm max}$ | Present-day ($z=0$) subhalo maximum circular velocity | ${\rm km~s^{-1}}$ |
| $V_{\rm peak}$ | Subhalo maximum circular velocity at peak halo mass | ${\rm km~s^{-1}}$ |
| $c$ | NFW halo concentration parameter ($c = 8$ adopted) | dimensionless |

## Data, Mocks & Tools Used

- **ELVIS Simulations** (`entities/elvis`, candidate) — Suite of $48$ high-resolution dissipationless $N$-body simulations of Milky Way-like halos ($24$ isolated, $12$ Local Group pairs) used to track subhalo infall and survival.[^raw]
- **Local Group Dwarf Compilation (McConnachie 2012)** (`entities/mcconnachie-2012`, candidate) — Primary observational catalog of Milky Way and M31 dwarf stellar masses, ${\rm H\,\textsc{i}}$ masses, distances, and velocities.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited for Milky Way satellite completeness limits down to $\gtrsim 3 \times 10^{5}~{\rm M}_{\odot}$ beyond $300$~kpc.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Cited for Milky Way and outer M31 satellite searches (e.g., And XXX–XXXIV).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited for southern-sky Milky Way dwarf completeness.[^raw]
- **PAndAS** (`entities/pandas`, candidate) — Pan-Andromeda Archaeological Survey providing M31 satellite completeness within $\sim 150$~kpc.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 $\Lambda$CDM cosmological parameters adopted by the ELVIS simulations.[^raw]

## Entities Mentioned

- **ELVIS Simulations** (`entities/elvis`, candidate) — $N$-body simulation suite modeling Milky Way and Local Group dark matter halos.[^raw]
- **PAndAS** (`entities/pandas`, candidate) — Optical imaging survey of M31's halo.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-field optical survey establishing Milky Way satellite completeness.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Wide-field optical survey used for Local Group dwarf searches.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Southern-sky imaging survey contributing to Milky Way dwarf census.[^raw]
- [WMAP](../entities/wmap.md) — CMB mission providing the WMAP7 cosmology for ELVIS.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Cited via STScI theory grant support and proper-motion/stellar-population studies.[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of star formation in satellite galaxies following infall into host halos.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Rapid removal of cold gas from low-mass ($M_{\star} \lesssim 10^{8}~{\rm M}_{\odot}$) satellites moving through a host's hot circumgalactic medium.[^raw]
- **Starvation** (`concepts/starvation`, candidate) — Halt of fresh gas accretion after infall, leading to quenching on the cold gas depletion timescale for $M_{\star} \gtrsim 10^{8}~{\rm M}_{\odot}$.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Navarro-Frenk-White dark matter halo profile ($c=8$, $M_{\rm halo}=2\times 10^{12}~{\rm M}_{\odot}$) used to define the escape velocity bound criterion.[^raw]
- **Abundance Matching** (`concepts/abundance-matching`, candidate) — Empirical mapping between galaxy stellar mass $M_{\star}$ and peak subhalo mass ${\rm M}_{\rm peak}$.[^raw]
- **Cosmic Reionization** (`concepts/cosmic-reionization`, candidate) — Non-environmental suppression of star formation in the lowest-mass ultra-faint dwarf halos ($M_{\star} \lesssim 10^{4}$–$10^{5}~{\rm M}_{\odot}$).[^raw]

## Limitations & Caveats

- **Local Group sample size and cosmic variance:** The analysis is restricted to satellites of the Milky Way and M31 ($12$ systems in $10^{6}$–$10^{8}~{\rm M}_{\odot}$); the Local Group could be unusually quenched if it has an atypically dense hot circumgalactic medium or early satellite infall times.[^raw]
- **Disk obscuration and M31 outer incompleteness:** Satellite catalogs may be incomplete behind the Milky Way/M31 disks and beyond $\sim 150$~kpc around M31, though the quenched fraction is assumed insensitive unless star-forming satellites are strongly biased to large radii.[^raw]
- **Low-mass abundance matching uncertainty:** The stellar mass–halo mass relation is uncertain at dwarf scales (e.g., the "Too Big to Fail" regime), though the authors test shallower relations and broadened scatter in ${\rm M}_{\rm peak}$ and find the quenching timescale results unchanged.[^raw]
- **Qualitative ram-pressure modeling:** A detailed quantitative calculation of ram-pressure stripping and tidal forces in the Local Group hot halo is deferred to future work (Fillingham et al. in prep).[^raw]

## Key Figures

- `f1.pdf` — Host-centric velocity ($\sqrt{3} V_{\rm los}$) versus distance from the nearest host for Local Group dwarfs ($10^{6}$–$10^{8}~{\rm M}_{\odot}$), showing the $300$~kpc virial radius, NFW escape velocity curve, and quenched vs. star-forming classification.[^raw]
- `f2.pdf` — Observed ${\rm H\,\textsc{i}}$ gas fraction versus distance from the nearest host galaxy for Local Group dwarfs ($10^{6}$–$10^{8}~{\rm M}_{\odot}$), illustrating the $10\%$ gas-fraction threshold separating quenched and star-forming systems.[^raw]
- `f3.pdf` — Included in the raw paper directory (figure caption not included in the provided text excerpt).[^raw]
- `f4.pdf` — Included in the raw paper directory (figure caption not included in the provided text excerpt).[^raw]
- `f5.pdf` — Included in the raw paper directory (figure caption not included in the provided text excerpt).[^raw]
- `f6.png` — Included in the raw paper directory (figure caption not included in the provided text excerpt).[^raw]

[^raw]: Fillingham, Sean P. (2015). "Taking care of business in a flash: constraining the time-scale for low-mass satellite quenching with ELVIS." 2015MNRAS.454.2039F.
