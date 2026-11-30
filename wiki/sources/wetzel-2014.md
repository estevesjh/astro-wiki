---
type: Source
title: "Galaxy evolution near groups and clusters: ejected satellites and the spatial extent of environmental quenching"
description: "Demonstrates using SDSS group catalogs and a cosmological N-body simulation that ejected satellites orbiting out to 2.5 virial radii account for essentially all environmental star formation quenching beyond the virial radius of groups and clusters."
tags: ["galaxy-evolution", "environmental-quenching", "ejected-satellites"]
aliases: ["2014MNRAS.439.2687W", "1303.7231"]
bibcode: "2014MNRAS.439.2687W"
arxiv: "1303.7231"
doi: "10.1093/mnras/stu122"
year: 2014
first_author: "Wetzel, Andrew R."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.439.2687W"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.439.2687W"
    title: "Galaxy evolution near groups and clusters: ejected satellites and the spatial extent of environmental quenching"
    author: "human:wetzel"
    last_modified: "2014-01-01T00:00:00Z"
---

# Wetzel (2014): Galaxy evolution near groups and clusters: ejected satellites and the spatial extent of environmental quenching

## Summary
Galaxies located several virial radii outside of galaxy groups and clusters exhibit preferentially quiescent star formation rates (SFRs) compared to the cosmic average.[^raw] Combining a galaxy group/cluster catalog from Data Release 7 of the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) with a high-resolution cosmological $N$-body simulation processed with the same group-finding algorithm, this work investigates the physical origin of environmental quenching beyond the virial radius ($R_{200\mathrm{m}}$).[^raw]

After accounting for the clustering of neighboring host halos and applying a line-of-sight velocity cut ($\Delta v = \pm 2\,V_{200\mathrm{m}}$), central galaxies show enhanced SFR quenching out to $\approx 2.5\,R_{200\mathrm{m}}$ ($\approx 4\,R_{200\mathrm{c}}$), while all galaxies combined show an enhancement out to $\sim 6\,R_{200\mathrm{m}}$.[^raw] Using subhalo tracking in the simulation, the authors show that "ejected" satellite galaxies—subhalos that passed within a host halo's virial radius at first infall and subsequently orbited back out—remain beyond $R_{200\mathrm{m}}$ for several Gyr before re-infalling, composing up to $40\%$ of all central galaxies near groups and clusters.[^raw]

Applying the delayed-then-rapid satellite quenching model from Wetzel et al. (2013) identically to ejected satellites reproduces the observed environmental quenching of central galaxies beyond $R_{200\mathrm{m}}$ without requiring pre-infall environmental quenching.[^raw] Furthermore, ejected satellites continue to experience significant dark matter halo mass loss, biasing their stellar-to-halo mass ratios high and posing challenges for instantaneous halo-mass-based frameworks such as the standard [Halo Model](../concepts/halo-model.md) and [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md).[^raw]

## Key Claims & Measurements
- **Extent of quenching in SDSS:** Across all galaxies within $\Delta v = \pm 2\,V_{200\mathrm{m}}$ of cluster-mass host halos ($\log(M_{200\mathrm{m}}/M_\odot) = [14, 15]$), an enhanced quiescent fraction ($\mathrm{SSFR} < 10^{-11}\,\mathrm{yr}^{-1}$) extends out to $\sim 6\,R_{200\mathrm{m}}$ due to correlated neighboring host halos, whereas central galaxies alone exhibit a strong quenching enhancement out to $\approx 2.5\,R_{200\mathrm{m}}$ ($\approx 4\,R_{200\mathrm{c}}$).[^raw]
- **Ejected satellite fraction:** Ejected satellites orbit beyond the virial radius for several Gyr before falling back in, composing $10\text{--}40\%$ of all central galaxies in the $1\text{-halo}$ to $2\text{-halo}$ transition region near groups and clusters.[^raw] Globally, ejected satellites represent $< 5\%$ of all central galaxies at $M_{\rm star} \gtrsim 10^{10}\,M_\odot$ and $< 10\%$ at $M_{\rm star} > 10^9\,M_\odot$.[^raw]
- **Uniform quenching mechanism:** A model in which environmental quenching begins at first virial infall (with a $2\text{--}4\,\mathrm{Gyr}$ delay followed by rapid SFR fading with e-folding time $< 1\,\mathrm{Gyr}$) and proceeds identically for ejected satellites accounts for essentially all environmental dependence of galaxy quenching beyond $R_{200\mathrm{m}}$.[^raw]
- **Halo mass stripping and $M_{\rm star}\text{--}M_{\rm halo}$ scatter:** Ejected satellites retain elevated stellar masses relative to their stripped instantaneous halo masses; if $5\text{--}10\%$ of central galaxies at fixed $M_{\rm star}$ have systematically $60\%$ lower halo mass, this contributes $0.09\text{--}0.12\,\mathrm{dex}$ of scatter to the $M_{\rm star}\text{--}M_{\rm halo}$ relation (a non-trivial fraction of the observed $0.15\text{--}0.2\,\mathrm{dex}$ scatter).[^raw]
- **Satellite occupation reduction:** Because ejected halos are tidally stripped, the average number of hosted satellites above $M_{\rm star} = 10^{9.7}\,M_\odot$ around galaxies with $M_{\rm star} = 10^{10.1\text{--}10.5}\,M_\odot$ drops from $9\%$ for first-infalling halos to $3\%$ for ejected halos (and is up to $4\times$ lower near massive clusters).[^raw]
- **Phase-space velocity differences:** At $d / R_{200\mathrm{m}} = 1\text{--}2.5$, median velocities of ejected satellites are lower than first-infalling halos ($\sim 30\%$ in tangential velocity and $\sim 10\%$ in radial velocity near massive clusters), but a $68\%$ scatter of a factor of $3\text{--}4$ washes out the signal in projection.[^raw]
- **Post-ejection mass growth:** Fewer than $2\%$ of ejected satellites grow in halo mass by $> 50\%$ after ejection across all satellite masses.[^raw]

## Key Equations & Formalism
- **Spherical overdensity virial mass and radius** (defined for $\Delta = 200\mathrm{m}$ relative to mean matter density or $\Delta = 200\mathrm{c}$ relative to critical density):
  $$M_{\Delta} = \Delta \frac{4}{3} \pi \rho_{\rm ref} R_{\Delta}^3$$
  where $\rho_{\rm ref}$ is the reference cosmic density and $R_{\Delta}$ is the virial radius.[^raw]
- **Quiescent galaxy threshold** based on the bimodal specific star formation rate distribution:
  $$\mathrm{SSFR} = \frac{\mathrm{SFR}}{M_{\rm star}} < 10^{-11}\,\mathrm{yr}^{-1}$$
  where $\mathrm{SFR}$ is the star formation rate and $M_{\rm star}$ is the galaxy stellar mass.[^raw]
- **Group halo mass assignment** via abundance matching of total group stellar mass:
  $$n(> M_{\rm halo}) = n(> M_{\rm star,\,group})$$
  where $n(> M_{\rm halo})$ is the cumulative [Halo Mass Function](../concepts/halo-mass-function.md) of Tinker et al. (2008) and $M_{\rm star,\,group}$ is the total stellar mass of the group.[^raw]
- **Subhalo abundance matching (SHAM)** linking subhalo peak mass to galaxy stellar mass (with $0.15\,\mathrm{dex}$ log-normal scatter):
  $$n(> M_{\rm max}) = n(> M_{\rm star})$$
  where $M_{\rm max}$ is the maximum host halo mass a subhalo ever attained as a central subhalo prior to infall.[^raw]
- **Virial velocity** used for the line-of-sight velocity cut ($\Delta v = \pm 2\,V_{200\mathrm{m}}$):
  $$V_{200\mathrm{m}} = \sqrt{\frac{G M_{200\mathrm{m}}}{R_{200\mathrm{m}}}}$$
  with $V_{200\mathrm{m}}(10^{14}\,M_\odot) = 550\,\mathrm{km\,s^{-1}}$ at $h = 0.7$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm star}$ | Galaxy stellar mass | $M_\odot$ (Chabrier IMF, $h = 0.7$) |
| $\mathrm{SSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_{\rm star}$) | $\mathrm{yr}^{-1}$ (quiescent $< 10^{-11}\,\mathrm{yr}^{-1}$) |
| $M_{\Delta}$ | Spherical overdensity virial mass | $M_\odot$ ($\Delta = 200\mathrm{m}$ or $200\mathrm{c}$, $h = 0.7$) |
| $R_{\Delta}$ | Spherical overdensity virial radius | $\mathrm{Mpc}$ ($h = 0.7$) |
| $R_{200\mathrm{m}}$ | Virial radius enclosing $200\times$ mean matter density | $\mathrm{Mpc}$ |
| $V_{200\mathrm{m}}$ | Virial circular velocity at $R_{200\mathrm{m}}$ | $\mathrm{km\,s^{-1}}$ |
| $M_{\rm halo}$ | Host halo virial mass ($M_{200\mathrm{m}}$) | $M_\odot$ |
| $M_{\rm max}$ | Maximum historical central halo mass of a subhalo | $M_\odot$ |
| $M_{\rm bound}$ | Instantaneous bound subhalo mass from FoF6D | $M_\odot$ (disrupted if $M_{\rm bound}/M_{\rm max} < 0.007$) |
| $d_{\rm proj}$ | Projected halo-centric distance | $\mathrm{Mpc}$ or $R_{200\mathrm{m}}$ |
| $\Delta v$ | Line-of-sight velocity separation from host halo | $\mathrm{km\,s^{-1}}$ or $V_{200\mathrm{m}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 NYU-VAGC galaxy catalog with two volume-limited samples ($M_r - 5\log(h) < -18$ to $z = 0.04$ and $<-19$ to $z = 0.06$), MPA-JHU spectral $\mathrm{SSFR}$ reductions, and a modified Yang et al. (2005, 2007) group catalog.[^raw]
- **TreePM Cosmological N-body Simulation** (`entities/treepm`, candidate) — Dissipationless simulation of $2048^3$ particles ($1.98 \times 10^8\,M_\odot$ per particle, $3.5\,\mathrm{kpc}$ smoothing) in a $357\,\mathrm{Mpc}$ box ($\Omega_{\rm m} = 0.274$, $\sigma_8 = 0.8$, $h = 0.7$) with 45 outputs from $z = 10$ to $0$, processed with FoF ($b = 0.168$) and FoF6D subhalo tracking.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR7) for galaxy stellar masses, $\mathrm{SSFR}$s, and group/cluster identification.
- **TreePM Cosmological N-body Simulation** (`entities/treepm`, candidate) — Simulation used to track subhalo infall, ejection, orbital integration, and mock group catalogs.

## Concepts Covered
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Core focus of the paper, showing that delayed-then-rapid quenching initiated at first virial infall explains quiescent fractions out to $2.5\,R_{200\mathrm{m}}$ via ejected satellites.
- [Halo Model](../concepts/halo-model.md) — Discussed in relation to 1-halo to 2-halo transition biases caused by ejected satellites whose SFRs and stellar masses depend on formation history rather than instantaneous halo mass.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Highlighted as challenged by ejected satellites, which introduce unmodeled scatter and bias into $M_{\rm star}\text{--}M_{\rm halo}$ and SFR assignments.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used for abundance-matching group total stellar masses to $M_{200\mathrm{m}}$.
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — Included in the simulation mock group catalog and shown to wash out line-of-sight velocity differences between ejected and first-infalling halos.
- [Projection Effects](../concepts/projection-effects.md) — Central galaxies appear within $R_{200\mathrm{m}}$ in projection; line-of-sight velocity cuts ($\Delta v = \pm 2\,V_{200\mathrm{m}}$) mitigate foreground/background contamination.
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Spherical NFW potential used for continuous orbit integration between simulation snapshots and to assess alternative virial overdensity definitions.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed in comparison with SPH simulations regarding extended gas stripping prior to virial crossing.
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Li & White (2009) SDSS SMF used for SHAM stellar mass assignment.

## Limitations & Caveats
- **Pre-infall quenching not strictly ruled out:** While quenching starting at first virial infall explains the SDSS data for $M_{\rm star} \ge 5 \times 10^9\,M_\odot$, alternative models where quenching begins at larger radii are not completely ruled out, and lower-mass galaxies ($M_{\rm star} \lesssim 10^{9.5}\,M_\odot$) may experience stronger pre-infall gas stripping.[^raw]
- **Arbitrariness of virial boundary and spherical assumption:** The choice of $200\bar{\rho}_{\rm m}$ trades purity for completeness (extending to $2.5\,R_{200\mathrm{m}}$ corresponds to $\sim 20\bar{\rho}_{\rm m}$, typical of filaments), and the group finder assumes spherical halos whereas real density contours and virial shock fronts can be ellipsoidal.[^raw]
- **Observational discrimination limits:** Line-of-sight velocity cuts and hosted-satellite multiplicity cannot cleanly isolate ejected satellites from first-infalling centrals at $M_{\rm star} > 10^{9.7}\,M_\odot$ due to large velocity scatter ($3\text{--}4\times$) and low satellite occupation ($3\text{--}9\%$).[^raw]
- **Subhalo disruption prescription:** Subhalos with $M_{\rm bound} / M_{\rm max} < 0.007$ are removed to account for stellar stripping/merging below the resolution limit.[^raw]

## Key Figures
- `fig1a.pdf` — Quiescent fraction ($\mathrm{SSFR} < 10^{-11}\,\mathrm{yr}^{-1}$) versus projected distance $d_{\rm proj}/R_{200\mathrm{m}}$ to SDSS cluster-mass host halos ($\Delta v = \pm 2\,V_{200\mathrm{m}}$), decomposed into all galaxies, satellites, and neighboring centrals (lower stellar mass bin).[^raw]
- `fig1b.pdf` — Same decomposition as `fig1a.pdf` for the higher stellar mass bin, demonstrating enhanced quiescent fractions out to $\sim 6\,R_{200\mathrm{m}}$ for all galaxies and $\approx 2.5\,R_{200\mathrm{m}}$ for centrals.[^raw]
- `fig2a.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig2b.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig2c.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig3.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig4.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig5.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig6.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig7a.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig7b.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig7c.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig8.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig9a.pdf` — Figure file present in raw directory (caption not included in truncated text).
- `fig9b.pdf` — Figure file present in raw directory (caption not included in truncated text).

[^raw]: Wetzel, Andrew R. (2014). "Galaxy evolution near groups and clusters: ejected satellites and the spatial extent of environmental quenching." 2014MNRAS.439.2687W.
