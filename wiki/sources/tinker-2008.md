---
type: Source
title: "Toward a Halo Mass Function for Precision Cosmology: The Limits of Universality"
description: "Calibrates the spherical overdensity halo mass function to <=5% precision across z <= 2.5 in LCDM simulations and demonstrates that it is non-universal with redshift."
tags: ["cluster-cosmology", "halo-mass-function", "n-body-simulations", "author-selection"]
author_selection: true
aliases: ["2008ApJ...688..709T", "0803.2706"]
bibcode: "2008ApJ...688..709T"
arxiv: "0803.2706"
doi: "10.1086/591439"
year: 2008
first_author: "Tinker, Jeremy"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008ApJ...688..709T"
sources:
  - id: "raw"
    resource: "../../raw/2008ApJ...688..709T"
    title: "Toward a Halo Mass Function for Precision Cosmology: The Limits of Universality"
    author: "human:tinker"
    last_modified: "2008-01-01T00:00:00Z"
---

# Tinker (2008): Toward a Halo Mass Function for Precision Cosmology: The Limits of Universality

## Summary
This paper calibrates the dark matter halo mass function using a large suite of collisionless and non-cooling SPH cosmological simulations of flat $\Lambda$CDM cosmologies (spanning WMAP1 and WMAP3 parameter sets) out to $z \lesssim 2.5$.[^raw] Rather than using the standard friends-of-friends (FOF) percolation algorithm, halos are identified as spherical overdensity (SO) regions centered on local density peaks within radii enclosing specified overdensities $\Delta$ with respect to the mean matter density of the Universe $\bar{\rho}(z)$.[^raw] The authors argue that SO masses are far more directly tied to X-ray, Sunyaev-Zel'dovich (SZ), and optical cluster observables than FOF masses, which suffer from large, asymmetric, redshift-dependent scatter relative to SO masses and spuriously bridge distinct structures.[^raw]

Across virial masses $10^{11} \le M \le 10^{15}\,h^{-1}\,\mathrm{M}_\odot$ at $z=0$ (and $0.25 \lesssim \sigma^{-1} \lesssim 2.5$), the calibrated SO fitting functions achieve $\lesssim 5\%$ accuracy (percent-level for WMAP1 in the cluster mass regime), improving on earlier approximations by $10$–$20\%$.[^raw] Crucially, the study demonstrates that the halo mass function $f(\sigma, z)$ is not universal at this precision: its amplitude decreases monotonically by $\approx 20$–$50\%$ from $z=0$ to $z=2.5$ depending on the overdensity definition, accompanied by redshift evolution in its overall shape.[^raw] This non-universality is attributed in part to the redshift evolution of halo concentrations driven by changes in $\Omega_m(z)$, which affects SO masses more strongly than FOF masses because FOF linking of distinct halos at higher redshift partially masks the underlying evolution.[^raw]

## Key Claims & Measurements
- **Calibration accuracy:** The $z=0$ SO halo mass function is calibrated over $10^{11} \le M \le 10^{15}\,h^{-1}\,\mathrm{M}_\odot$ to $\lesssim 5\%$ accuracy overall, reaching percent-level accuracy for the WMAP1 cosmology in the cluster-mass regime and $\lesssim 5\%$ for WMAP3, improving on previous fitting functions by $10$–$20\%$.[^raw]
- **Calibration domain:** The fitting function $f(\sigma)$ is calibrated over $0.25 \lesssim \sigma^{-1} \lesssim 2.5$, corresponding to $10^{10.5} \lesssim M \lesssim 10^{15.5}\,h^{-1}\,\mathrm{M}_\odot$ at $z=0$ and extending down to $\sim 10^5\,h^{-1}\,\mathrm{M}_\odot$ by $z=3$.[^raw]
- **Breakdown of universality:** The amplitude of the mass function decreases monotonically with redshift by $\approx 20$–$50\%$ from $z=0$ to $z=2.5$ depending on the overdensity $\Delta$, with stronger evolution at the high-mass end and from $0 < z < 1.25$ than from $1.25 < z < 2.5$.[^raw]
- **Overdensity range:** Halo mass functions are calibrated for spherical apertures spanning $\Delta \sim 200$–$2000$ (with direct measurements up to $\Delta_{\max} = 600, 800, 3200$ across the simulation suite).[^raw]
- **Halo overlap treatment:** Allowing neighboring SO halos to overlap when their centers lie outside each other's $R_\Delta$ results in only $\sim 0.75\%$ of halo mass being double-counted, with no dependence on halo mass.[^raw]
- **FOF vs. SO evolution:** FOF halos with linking length $l=0.2$ exhibit weaker redshift evolution ($\sim 10\%$ at $z=1.25$, roughly half that of $\Delta=200$ SO halos), whereas $l=0.1$ FOF halos (compared against $\Delta=1600$) show stronger evolution and dramatic shape changes.[^raw]
- **Matter-density sensitivity:** The low-$\Omega_m$ simulation H384$\Omega$ ($\Omega_m=0.2$) lies $\sim 5\%$ above the $z=0$ $f(\sigma)$ fit, while the $\Omega_m=1$ SO(180) fit of Jenkins et al. (2001) lies $\sim 15\%$ below the $z=0$ result and matches the $\Delta=200$ fit near $z=1.25$ where $\Omega_m(z)$ approaches unity.[^raw]

## Key Equations & Formalism
- **Spherical overdensity mass definition:** Halos are defined within spherical radii $R_\Delta$ enclosing a mean interior overdensity $\Delta$ relative to the mean matter density $\bar{\rho}(z) \equiv \Omega_m(z)\rho_{\mathrm{crit}}(z) = \bar{\rho}(0)(1+z)^3$:
  $$\Delta = \frac{M_\Delta}{(4/3)\pi R_\Delta^3 \bar{\rho}}$$
  where $M_\Delta$ is the enclosed halo mass and $R_\Delta$ is the spherical overdensity radius.[^raw]
- **Circular velocity profile (parent halo selection):** When two candidate halo centers fall within the larger halo's $R_\Delta$, the parent halo is chosen as the one with the larger maximum circular velocity:
  $$V_c(r) = \left[\frac{G M(<r)}{r}\right]^{1/2}$$
  where $M(<r)$ is the mass enclosed within radius $r$.[^raw]
- **Redshift-dependent mass function scaling:** The evolution of the mass function $f(\sigma, z)$ is parameterized by scaling the $z=0$ fitting parameters with $(1+z)^\alpha$ over $z \in [0, 2.5]$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta$ | Mean interior spherical overdensity relative to $\bar{\rho}(z)$ | dimensionless |
| $M_\Delta$ | Halo mass enclosed within radius $R_\Delta$ | $h^{-1}\,\mathrm{M}_\odot$ |
| $R_\Delta$ | Radius enclosing mean overdensity $\Delta$ | $h^{-1}\,\mathrm{Mpc}$ (or comoving) |
| $\bar{\rho}(z)$ | Mean matter density of the Universe at redshift $z$ | $\Omega_m(z)\rho_{\mathrm{crit}}(z)$ |
| $\rho_{\mathrm{crit}}(z)$ | Critical density of the Universe at redshift $z$ | mass / volume |
| $f(\sigma, z)$ | Multiplicity / mass function in terms of $\sigma$ and $z$ | dimensionless |
| $\sigma$ | RMS linear matter density fluctuation on mass scale $M$ | dimensionless |
| $V_c(r)$ | Circular velocity profile $[G M(<r)/r]^{1/2}$ | velocity |
| $L_{\mathrm{box}}$ | Simulation box side length | $h^{-1}\,\mathrm{Mpc}$ |
| $\epsilon$ | Force softening length | $h^{-1}\,\mathrm{kpc}$ |
| $N_p$ | Number of simulation particles | dimensionless |
| $m_p$ | Simulation particle mass | $h^{-1}\,\mathrm{M}_\odot$ |
| $\Omega_m, \Omega_b, \sigma_8, h, n$ | Flat $\Lambda$CDM cosmological parameters | standard dimensionless ($h$ in $100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $l$ | Friends-of-friends (FOF) linking length | fraction of mean interparticle spacing |

## Data, Mocks & Tools Used
- **HOT** (`entities/hot`, candidate) — Hashed Oct-Tree $N$-body code used for 7 simulations (H768, H384, H271, H192, H96 in WMAP1; H384W, H384$\Omega$ in WMAP3/low-$\Omega_m$).[^raw]
- [ART](../entities/art.md) — Adaptive Refinement Technique $N$-body code used for 6 simulations (L250, L120, L80 in WMAP1; L1000W, L120W, L80W in WMAP3).[^raw]
- [GADGET2](../entities/gadget2.md) — TreePM $N$-body/SPH code used for 50 realizations of L1280 (2LPT initial conditions) and 4 MareNostrum dark-matter + non-cooling SPH boxes (L500, L500Wa, L500Wb, L500Wc).[^raw]
- **Spherical Overdensity (SO) Halo Finder** (`concepts/spherical-overdensity`, candidate) — Modified peak-centered SO algorithm with iterative center-of-mass refinement from $R_\Delta/3$ to $R_\Delta/15$ (or 20 particles), jackknife error estimation in octants, and $\Delta \log M = 0.1$ binning.[^raw]

## Entities Mentioned
- **HOT** (`entities/hot`, candidate) — Tree $N$-body simulation code.[^raw]
- [ART](../entities/art.md) — Adaptive mesh refinement $N$-body code.[^raw]
- [GADGET2](../entities/gadget2.md) — Tree-grid $N$-body/SPH simulation code.[^raw]
- **Millennium Simulation** (`entities/millennium-simulation`, candidate) — Reference simulation compared for FOF mass function redshift evolution.[^raw]
- [WMAP](../entities/wmap.md) — WMAP1 and WMAP3 cosmological parameter sets defining the simulation suite.[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Primary subject: calibration of $f(\sigma, z)$ for SO halos and demonstration of non-universality across $0 \le z \le 2.5$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological motivation for percent-level halo abundance predictions for optical, X-ray, and SZ cluster surveys.[^raw]
- [Halo Model](../concepts/halo-model.md) — Theoretical framework requiring consistent spherical halo definitions for halo abundance, bias, and profiles.[^raw]
- **Spherical Overdensity Halos** (`concepts/spherical-overdensity`, candidate) — Peak-centered SO halo definition and overlap treatment.[^raw]
- **Friends-of-Friends Halos** (`concepts/friends-of-friends`, candidate) — Comparison against FOF ($l=0.2$ and $l=0.1$) showing spurious linking and artificial universality.[^raw]

## Limitations & Caveats
- **Redshift extrapolation:** Calibration of the redshift evolution parameters is limited to $z \in [0, 2.5]$; extrapolating the $(1+z)^\alpha$ scaling to $z > 2.5$ is cautioned against without additional simulations.[^raw]
- **Cosmological parameter coverage:** The suite probes a narrow range around flat $\Lambda$CDM (WMAP1 and WMAP3) and cannot distinguish $(1+z)^\alpha$ evolution from growth-rate-driven evolution in dark energy models, nor achieve $5\%$ accuracy for large $\Omega_m$ excursions (e.g., $\Omega_m = 0.1$ or $1$).[^raw]
- **Initial conditions and starting redshift:** First-order Zel'dovich approximation initial conditions started insufficiently early can bias the high-mass exponential tail; large-box simulations from Warren et al. (2006) that deviated systematically at high $\Delta$ were excluded.[^raw]
- **Baryonic physics and beyond-$\Lambda$CDM:** The calibration is based on collisionless (plus non-cooling SPH in L500) simulations and does not include radiative cooling/feedback baryonic effects on halo concentrations, massive neutrinos, or primordial non-Gaussianity.[^raw]
- **Bin correlations:** Mass-function fits use diagonal jackknife errors (retaining bins with $<25\%$ error) without computing the full bin-to-bin covariance matrix.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Tinker, Jeremy (2008). "Toward a Halo Mass Function for Precision Cosmology: The Limits of Universality." 2008ApJ...688..709T.
