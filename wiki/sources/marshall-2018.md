---
type: Source
title: "Triggering active galactic nuclei in galaxy clusters"
description: "Tests ram-pressure triggering of active galactic nuclei (AGN) and star formation in galaxy clusters by applying semi-analytic prescriptions to SAGE galaxies on the Millennium Simulation and comparing their phase-space distribution to SDSS cluster observations."
tags: ["galaxy-evolution", "active-galactic-nuclei", "ram-pressure-stripping"]
aliases: ["2018MNRAS.474.3615M", "1708.05519"]
bibcode: "2018MNRAS.474.3615M"
arxiv: "1708.05519"
doi: "10.48550/arXiv.1708.05519"
year: 2018
first_author: "Marshall, Madeline A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.474.3615M"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.474.3615M"
    title: "Triggering active galactic nuclei in galaxy clusters"
    author: "human:marshall"
    last_modified: "2018-01-01T00:00:00Z"
---

# Marshall (2018): Triggering active galactic nuclei in galaxy clusters

## Summary
This paper investigates whether ram pressure experienced by satellite galaxies moving through the intracluster medium (ICM) can trigger both star formation and Active Galactic Nuclei (AGN) activity. Using the Semi-Analytic Galaxy Evolution model (**SAGE**) run on the [Millennium Simulation](../entities/millennium.md), the authors assign ICM density profiles based on [Chandra X-ray Observatory](../entities/chandra.md) cluster observations and test prescriptions for ram-pressure triggering across varying ram-pressure ranges, ram-to-internal pressure ratios, and starburst-to-AGN time delays (0 and 250 Myr).[^raw]

The simulated phase-space distributions (clustercentric radius and velocity) of triggered galaxies are compared against emission-line AGN and intense star-forming galaxies in six low-redshift ($0.070 < z < 0.089$), relaxed [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) clusters from the Pimbblet et al. sample. The model that best reproduces the observed phase-space distribution triggers AGN and star formation at intermediate ram pressures ($2.5\times10^{-14} < P_{\textrm{ram}} < 2.5\times10^{-13}$ Pa) and $P_{\textrm{ram}} > 2 P_{\textrm{internal}}$, a regime below the ram-pressure stripping threshold where hydrodynamical simulations predict gas compression and enhanced star formation.[^raw]

Extending the model to galaxy groups and higher redshifts predicts that AGN activity in low-redshift groups ($0.5\times10^{13} < M_{\textrm{vir}} < 1.5\times10^{13}\,\mathrm{M}_\odot$) peaks at smaller radii ($0 < r < 1\,r_{\textrm{vir}}$) due to lower ICM densities, and broadly matches X-ray AGN observations in high-redshift groups ($0.5 < z < 1.1$). In contrast, mergers occur too infrequently ($<1\%$ of low-redshift SAGE cluster galaxies have a neighbour within $40\,h^{-1}$ kpc, versus $>10\%$ meeting the ram-pressure triggering criteria) to be the dominant triggering mechanism in low-redshift clusters.[^raw]

## Key Claims & Measurements
- **Best-fitting triggering regime:** AGN and star formation are triggered when $2.5\times10^{-14} < P_{\textrm{ram}} < 2.5\times10^{-13}$ Pa and $P_{\textrm{ram}}/P_{\textrm{internal}} > 2$, consistent with hydrodynamical simulations where gas compression enhances star formation below the stripping threshold ($\sim 2.5\times10^{-13}$ Pa).[^raw]
- **Ram-pressure stripping at small radii:** High ram pressures ($2.5\times10^{-13} < P_{\textrm{ram}} < 2.5\times10^{-12}$ Pa) occur preferentially at low clustercentric radii ($< 1\,r_{\textrm{vir}}$), consistent with ram-pressure stripping and satellite quenching near cluster centres.[^raw]
- **Prevalence of ram-pressure vs. merger triggering:** Over $10\%$ of simulated low-redshift SAGE cluster galaxies satisfy the best-fitting ram-pressure triggering conditions at a given time, whereas $< 1\%$ have a neighbour within $40\,h^{-1}$ kpc capable of merger-induced triggering.[^raw]
- **Internal pressure comparison:** Thermal internal pressures assuming pressure equilibrium with the virialized ICM are on average $1.2^{+0.9}_{-1.1}$ dex smaller (spanning $\sim 5$ orders of magnitude) than values from the Blitz & Rosolowsky scaling relation.[^raw]
- **Group and high-redshift predictions:** In low-redshift galaxy groups ($0.5\times10^{13}\,\mathrm{M}_\odot < M_{\textrm{vir}} < 1.5\times10^{13}\,\mathrm{M}_\odot$), triggered AGN peak at $0 < r < 1\,r_{\textrm{vir}}$; at $z=1$ ($12.7 < \log M_{\textrm{vir}}/\mathrm{M}_\odot < 14.5$), the phase-space distribution reasonably matches the $0.5 < z < 1.1$ X-ray group AGN sample of Oh et al.[^raw]
- **Cosmology and simulation parameters:** Assumes $h=0.73$, $\Omega_m = 0.25$, $\Omega_\Lambda = 0.75$ on the Millennium Simulation ($2160^3$ particles, particle mass $8.6\times10^8\,h^{-1}\mathrm{M}_\odot$, box size $(500\,h^{-1}\mathrm{Mpc})^3$, 64 snapshots from $z=127$ to $z=0$).[^raw]

## Key Equations & Formalism
- **Ram pressure:**
  $$P_{\textrm{ram}} = \rho_{\textrm{ICM}} v^2$$
  where $\rho_{\textrm{ICM}}$ is the intracluster medium density at the galaxy's clustercentric distance (interpolated from Chandra cluster profiles) and $v$ is the galaxy's velocity relative to the cluster.[^raw]
- **Best-fitting AGN and star-formation triggering criteria:**
  $$2.5\times10^{-14}\ \textrm{Pa} < P_{\textrm{ram}} < 2.5\times10^{-13}\ \textrm{Pa}, \qquad \frac{P_{\textrm{ram}}}{P_{\textrm{internal}}} > 2$$
  where $P_{\textrm{internal}}$ is the galaxy's internal thermal pressure assumed in equilibrium with the surrounding ICM at the virial temperature.[^raw]
- **AGN bolometric luminosity prescription:**
  $$\frac{L_{\textrm{Bol}}}{L_{\textrm{Edd}}} = 0.1$$
  where $L_{\textrm{Bol}}$ is the bolometric AGN luminosity and $L_{\textrm{Edd}}$ is the Eddington luminosity derived from the simulated black hole mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_{\textrm{ram}}$ | Ram pressure experienced by a cluster galaxy | Pa |
| $P_{\textrm{internal}}$ | Galaxy internal thermal pressure | Pa |
| $\rho_{\textrm{ICM}}$ | Intracluster medium gas density | $\textrm{kg}\,\textrm{m}^{-3}$ |
| $v$ | Galaxy velocity relative to the cluster | $\textrm{m}\,\textrm{s}^{-1}$ |
| $r_{\textrm{vir}}$ | Cluster or group virial radius | length (normalized) |
| $M_{\textrm{vir}}$ | Dark matter halo virial mass | $\mathrm{M}_\odot$ |
| $M_\ast$ | Galaxy total stellar mass | $\mathrm{M}_\odot$ |
| $L_{\textrm{Bol}}$ | AGN bolometric luminosity | $L_\odot$ |
| $L_{\textrm{Edd}}$ | Black hole Eddington luminosity | $L_\odot$ |
| $z$ | Redshift | dimensionless |

## Data, Mocks & Tools Used
- **SAGE (Semi-Analytic Galaxy Evolution)** (`entities/sage`, candidate) — semi-analytic model (Croton et al. 2016) providing galaxy stellar masses, black hole masses, gas masses, positions, and velocities across 64 snapshots.[^raw]
- [Millennium Simulation](../entities/millennium.md) — underlying $N$-body dark matter simulation ($2160^3$ particles, $500\,h^{-1}\mathrm{Mpc}$ box) on which SAGE is run.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray cluster density profiles (Vikhlinin et al. 2006; Fujita et al. 2008) used to assign $\rho_{\textrm{ICM}}(r)$ to simulated clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — observational validation sample of six relaxed clusters in $0.070 < z < 0.089$ (Pimbblet et al. 2013) with $\log(M_\ast/\mathrm{M}_\odot) > 10.4$ and $M_r < -19.96$.[^raw]

## Entities Mentioned
- [Millennium Simulation](../entities/millennium.md) — $N$-body dark matter simulation hosting the SAGE galaxy catalog.
- **SAGE (Semi-Analytic Galaxy Evolution)** (`entities/sage`, candidate) — semi-analytic galaxy formation model used to simulate cluster and group galaxies.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — source of the low-redshift relaxed cluster AGN and star-forming galaxy validation sample.
- [Chandra X-ray Observatory](../entities/chandra.md) — source of observed ICM density profiles for cluster post-processing.
- [Galaxy and Mass Assembly (GAMA)](../entities/gama.md) — cited as a current deep multi-wavelength group/cluster survey.
- [4MOST](../entities/4most.md) — cited via the 4MOST WAVES survey as a future group/cluster survey.

## Concepts Covered
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — central physical mechanism; moderate ram pressures compress gas to trigger AGN/star formation, while high pressures ($> 2.5\times10^{-13}$ Pa) strip gas.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — discussed in the context of central cluster ram-pressure stripping depleting cold gas and increasing the quenched satellite fraction at small radii.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback modeled in SAGE and referenced in regulating cosmic star formation histories.
- **Active Galactic Nuclei (AGN) Triggering** (`concepts/agn-triggering`, candidate) — core focus of the paper, comparing ram-pressure triggering against merger-driven triggering in cluster phase space.

## Limitations & Caveats
- **Gas-independent triggering prescription:** Triggering depends only on $P_{\textrm{ram}}$ and $P_{\textrm{internal}}$ and does not require a minimum cold gas reservoir in the host galaxy, even though cold gas is required to fuel AGN accretion; using the Blitz & Rosolowsky internal pressure prescription would couple triggering to gas properties but requires unmodeled disk scale heights and velocity dispersions.[^raw]
- **Smooth, spherically symmetric ICM profiles:** Cluster density profiles are smooth, spherically symmetric averages/matches from Chandra observations, which omit clumpiness and substructure and become increasingly uncertain at large radii ($\gtrsim 2\,r_{\textrm{vir}}$); the same cluster-based average profile is also applied to galaxy groups.[^raw]
- **Simplified AGN luminosity and time-delay treatment:** Luminosities assume a fixed Eddington ratio $L_{\textrm{Bol}}/L_{\textrm{Edd}} = 0.1$, and the 250 Myr time-delay test requires interpolating galaxy positions and velocities across discrete SAGE snapshots ($z = 0.000, 0.020, 0.041, 0.064, 0.089$) in $\sim 3$ Myr steps.[^raw]
- **Sample specificity and filaments:** The validation sample consists exclusively of six relaxed low-redshift clusters ($0.070 < z < 0.089$), omitting merging/unrelaxed systems with strong pre-processing; additionally, filaments observed in some of the clusters and minor line-of-sight interlopers may affect outer-radius AGN counts.[^raw]
- **High-redshift merger rates:** While galaxy interactions within $40\,h^{-1}$ kpc affect $<1\%$ of simulated low-redshift cluster galaxies, mergers are more frequent at higher redshift and cannot be neglected there.[^raw]

## Key Figures
- `RamPressureSims_jet.pdf` — Ram pressure versus pressure ratio ($P_{\textrm{ram}}/P_{\textrm{internal}}$) for hydrodynamical simulations (Kronberger, Kapferer, Tonnesen) and SAGE cluster galaxies, illustrating the $2.5\times10^{-14} \lesssim P_{\textrm{ram}} \lesssim 2.5\times10^{-13}$ Pa triggering window below the stripping regime.[^raw]
- `Groups.pdf` — Phase-space diagrams of simulated AGN at $z=0$ comparing galaxy groups ($0.5\times10^{13}\,\mathrm{M}_\odot < M_{\textrm{vir}} < 1.5\times10^{13}\,\mathrm{M}_\odot$) and clusters ($M_{\textrm{vir}} > 5\times10^{13}\,\mathrm{M}_\odot$).[^raw]
- `Highz.pdf` — Phase-space contours comparing simulated AGN in high-redshift clusters against $z=0$ clusters ($M_{\textrm{vir}} > 5\times10^{13}\,\mathrm{M}_\odot$).[^raw]
- `HighzPlot_Oh.pdf` — Phase-space diagram of simulated AGN in $z=1$ groups ($12.7 < \log M_{\textrm{vir}}/\mathrm{M}_\odot < 14.7$, $M_\ast > 10^{10.4}\,\mathrm{M}_\odot$) compared with the Oh et al. observational X-ray AGN sample.[^raw]
- `PimbbletPP.pdf` — Phase-space distribution for the Pimbblet et al. comparison, showing high-ram-pressure galaxies concentrated at $<1\,r_{\textrm{vir}}$.[^raw]
- `Substructure.pdf` — Substructure and filament mapping in the Pimbblet et al. cluster sample.[^raw]
- `BPT_jet.pdf` — BPT diagnostic diagram (figure caption in truncated section of source text).[^raw]
- `Fig6_substructure.pdf` — Substructure analysis figure (figure caption in truncated section of source text).[^raw]
- `Fractions.pdf` — AGN/star-forming fraction plot (figure caption in truncated section of source text).[^raw]
- `FullPP_new.pdf` — Full phase-space distribution plot (figure caption in truncated section of source text).[^raw]
- `RadialFractionPlot.pdf` — Radial AGN fraction plot (figure caption in truncated section of source text).[^raw]
- `sSFR.pdf` — Specific star formation rate plot (figure caption in truncated section of source text).[^raw]

[^raw]: Marshall, Madeline A. (2018). "Triggering active galactic nuclei in galaxy clusters." 2018MNRAS.474.3615M.
