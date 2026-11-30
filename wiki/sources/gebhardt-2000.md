---
type: Source
title: "A Relationship between Nuclear Black Hole Mass and Galaxy Velocity Dispersion"
description: "Establishes a tight power-law correlation between central black hole mass and host-galaxy luminosity-weighted aperture velocity dispersion within the half-light radius across 26 galaxies."
tags: ["galaxies", "black-holes", "scaling-relations"]
aliases: ["2000ApJ...539L..13G", "astro-ph/0006289"]
bibcode: "2000ApJ...539L..13G"
arxiv: "astro-ph/0006289"
doi: "10.1086/312840"
year: 2000
first_author: "Gebhardt, Karl"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000ApJ...539L..13G"
sources:
  - id: "raw"
    resource: "../../raw/2000ApJ...539L..13G"
    title: "A Relationship between Nuclear Black Hole Mass and Galaxy Velocity Dispersion"
    author: "human:gebhardt"
    last_modified: "2000-01-01T00:00:00Z"
---

# Gebhardt (2000): A Relationship between Nuclear Black Hole Mass and Galaxy Velocity Dispersion

## Summary
Gebhardt et al. (2000) present a tight empirical correlation between the mass of a galaxy's central supermassive black hole ($M_{\bullet}$) and the luminosity-weighted line-of-sight velocity dispersion ($\sigma_e$) measured within the galaxy's effective (half-light) radius $R_e$. Using a curated sample of 26 galaxies—comprising 16 galaxies with stellar-kinematic three-integral dynamical models (plus the Milky Way and M31), 6 galaxies with gas-kinematic masses, and 2 galaxies with maser masses—the authors replace heterogeneous central dispersions with the aperture dispersion $\sigma_e$, which offers higher signal-to-noise and reduced sensitivity to orbital anisotropy and the black hole's immediate gravitational influence.[^raw]

The resulting $M_{\bullet}$–$\sigma_e$ relation spans nearly three orders of magnitude in black hole mass with a measured scatter of only $0.30\ {\rm dex}$, much of which is attributable to observational errors (implying an intrinsic scatter $< 0.15\ {\rm dex}$). The authors show that the substantially larger scatter ($0.6\ {\rm dex}$) in the earlier $M_{\bullet}$–$L$ relation arises because elliptical galaxies and bulges occupy a two-dimensional fundamental plane in the four-dimensional space $(\log M_{\bullet}, \log L, \log \sigma, \log R_e)$ that is viewed nearly edge-on when projected onto $(\log M_{\bullet}, \log L)$? Rather, it is viewed nearly edge-on in $(\log M_{\bullet}, \log \sigma)$ and oblique in $(\log M_{\bullet}, \log L)$, demonstrating a close causal link between central black hole growth and host-bulge formation.[^raw]

## Key Claims & Measurements
- **Sample composition:** 26 galaxies with reliable black hole mass and velocity dispersion measurements, including 13 new stellar-kinematic detections from [Hubble Space Telescope (HST)](../entities/hst.md) spectroscopy and three-integral axisymmetric dynamical models, 6 gas-kinematic detections, 2 maser detections (NGC 4258 and NGC 1068), the Milky Way, and M31.[^raw]
- **Best-fit $M_{\bullet}$–$\sigma_e$ relation:** $M_{\bullet} = 1.2 (\pm 0.2) \times 10^8\,M_\odot (\sigma_e / 200\ {\rm km\,s^{-1}})^{3.75 (\pm 0.3)}$ over nearly three orders of magnitude in $M_{\bullet}$, with a normalization uncertainty of $0.057\ {\rm dex}$ at $200\ {\rm km\,s^{-1}}$.[^raw]
- **Correlation strength:** Pearson correlation coefficient of $0.93$, significant at well above the $99\%$ confidence level, and robust across subsamples (e.g., Gebhardt et al. 2000b galaxies alone, or gas/maser-only subsamples).[^raw]
- **Scatter:** Total measured biweight scatter is $0.30\ {\rm dex}$ in $M_{\bullet}$ at fixed $\sigma_e$; given measurement uncertainties, the intrinsic scatter is probably $< 0.15\ {\rm dex}$ ($< 40\%$ in $M_{\bullet}$) and is consistent with zero. For the 7 galaxies with the best-measured quantities (Milky Way, M32, NGC 4261, NGC 4486, NGC 4564, NGC 4697, NGC 7052), the scatter drops to $0.14\ {\rm dex}$.[^raw]
- **Aperture dispersion stability:** Across 13 galaxies with radially resolved ground-based dispersion profiles, variations in the normalized aperture dispersion within $0.5 R_e < R < 2 R_e$ are generally $< 5\%$. Viewing-angle variations for ellipticals are always $< 20\%$ and on average $< 5\%$.[^raw]
- **Weak second-parameter dependence:** Adding $R_e$ yields only a marginal improvement with a very weak scaling $M_{\bullet} \propto R_e^{-0.1}$ at fixed $\sigma_e$; using aperture dispersions within other radii increases the scatter by $0.03\ {\rm dex}$.[^raw]
- **Comparison to Ferrarese & Merritt (2000):** Restricting the sample to the 11 galaxies shared with Ferrarese & Merritt (2000)—who found a steeper $M_{\bullet} \propto \sigma^{5.2}$ slope from 12 objects—recovers the same $M_{\bullet} \propto \sigma_e^{3.75}$ slope when using Gebhardt et al.'s black hole masses and $\sigma_e$ values.[^raw]
- **4D Fundamental Plane:** Extending the $(\log L, \log \sigma, \log R_e)$ fundamental plane to $(\log M_{\bullet}, \log L, \log \sigma, \log R_e)$ increases the scatter normal to the plane from $0.05\ {\rm dex}$ in 3D to only $0.08\ {\rm dex}$ in 4D, whereas the $(\log M_{\bullet}, \log L)$ projection exhibits $0.6\ {\rm dex}$ scatter in $\log M_{\bullet}$.[^raw]
- **Low-mass extrapolation:** Extrapolating the relation to $\sigma \approx 10\ {\rm km\,s^{-1}}$ (characteristic of dwarf spheroidal galaxies or massive globular clusters) predicts $M_{\bullet} \approx 2 \times 10^3\,M_\odot$, comparable to the central mass of $2500\,M_\odot$ inferred for M15 by Gebhardt et al. (2000c).[^raw]

## Key Equations & Formalism
- **Best-fit $M_{\bullet}$–$\sigma_e$ scaling relation:**
  $$M_{\bullet} = 1.2 \times 10^8\,M_\odot \left(\frac{\sigma_e}{200\,{\rm km\,s^{-1}}}\right)^{3.75}$$
  where $M_{\bullet}$ is the central black hole mass and $\sigma_e$ is the luminosity-weighted line-of-sight velocity dispersion (including rotation, relative to systemic velocity) integrated within the effective radius $R_e$.[^raw]
- **Weak residual effective-radius scaling at fixed $\sigma_e$:**
  $$M_{\bullet} \propto R_e^{-0.1}$$
  where $R_e$ is the effective (half-light) radius, showing negligible improvement in scatter when added as a second parameter.[^raw]
- **Four-dimensional fundamental plane coordinates:**
  $$(\log M_{\bullet},\, \log L,\, \log \sigma,\, \log R_e)$$
  where galaxies remain confined to a two-dimensional manifold whose projection onto $(\log M_{\bullet}, \log \sigma)$ is viewed nearly edge-on.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\bullet}$ | Central nuclear black hole mass | $M_\odot$ |
| $\sigma_e$ | Luminosity-weighted line-of-sight velocity dispersion within $R_e$ | ${\rm km\,s^{-1}}$ (edge-on convention, includes rotation) |
| $R_e$ | Effective (half-light) radius of galaxy or bulge | arcsec or physical length |
| $R$ | Circular aperture radius for integrated dispersion | normalized to $R_e$ |
| $L$ | Total galaxy or bulge luminosity | solar units (in fundamental plane space) |
| $\sigma$ | Luminosity-weighted velocity dispersion (general fundamental plane axis) | ${\rm km\,s^{-1}}$ |
| $H_0$ | Hubble constant adopted for distance scaling | $80\ {\rm km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — source of nuclear spectroscopy (including STIS) for 16 stellar-kinematic black hole mass determinations.[^raw]
- **Space Telescope Imaging Spectrograph (STIS)** (`entities/stis`, candidate) — HST spectrograph used for nuclear stellar kinematics in the sample.[^raw]
- **Three-integral axisymmetric dynamical models** — used to derive $M_{\bullet}$ from HST stellar kinematics while excluding two-integral, isotropic, and spherical models.[^raw]
- **Surface brightness fluctuations (SBF) and Virgo infall models** — used to assign galaxy distances (Tonry et al. 2000; Dekel 2000), scaled to $H_0 = 80\ {\rm km\,s^{-1}\,Mpc^{-1}}$.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — primary space-based observatory providing nuclear spectroscopy for the new stellar-kinematic black hole mass measurements.[^raw]
- **Space Telescope Imaging Spectrograph (STIS)** (`entities/stis`, candidate) — instrument whose spectra were used to measure nuclear velocity dispersions (e.g., in NGC 4649).[^raw]

## Concepts Covered
- **Black Hole Mass–Velocity Dispersion ($M_{\bullet}$–$\sigma_e$) Relation** (`concepts/m-sigma-relation`, candidate) — tight empirical power-law scaling between central black hole mass and bulge aperture velocity dispersion.[^raw]
- **Fundamental Plane of Galaxies** (`concepts/fundamental-plane`, candidate) — two-dimensional manifold of ellipticals and bulges extended to four dimensions $(\log M_{\bullet}, \log L, \log \sigma, \log R_e)$.[^raw]
- **Supermassive Black Holes** (`concepts/supermassive-black-holes`, candidate) — central massive black holes in galactic nuclei and their co-evolution with host bulges.[^raw]
- **Three-Integral Dynamical Modeling** (`concepts/three-integral-dynamical-modeling`, candidate) — axisymmetric orbit-superposition modeling required for reliable stellar-kinematic $M_{\bullet}$ determinations.[^raw]

## Limitations & Caveats
- **Sample selection bias:** Most galaxies in the sample were drawn from HST programs targeting "normal" galaxies without unusual morphology, active galactic nuclei, or disturbed gas kinematics; testing on a broader sample is required.[^raw]
- **Distance and dispersion heterogeneity:** Velocity dispersions come from heterogeneous literature sources (typically accurate to $\pm 5\%$), and distances combine SBF and Virgo infall estimates scaled to $H_0 = 80\ {\rm km\,s^{-1}\,Mpc^{-1}}$.[^raw]
- **Inclination effects:** The aperture dispersion includes rotational velocity relative to systemic velocity and is treated as edge-on; inclination uncertainty can shift $\sigma_e$ by up to $< 20\%$ ($< 5\%$ on average) in elliptical models.[^raw]
- **Extreme-mass lever-arm uncertainties:** At the low-mass end, NGC 7457 has a nuclear point source that may cause $M_{\bullet}$ to be overestimated, and the Milky Way bulge $R_e$ ($50$–$500\ {\rm arcsec}$) is uncertain due to disk contamination ($\sigma_e \approx 65$–$85\ {\rm km\,s^{-1}}$, adopted $75\ {\rm km\,s^{-1}}$). At the high-mass end, NGC 4649 has substantial $M_{\bullet}$ uncertainty because its large nuclear dispersion washes out STIS absorption lines.[^raw]
- **Fitting assumptions:** The least-squares fit assumes zero measurement error in $\sigma_e$ and uniform errors in $\log M_{\bullet}$ across all galaxies.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Gebhardt, Karl (2000). "A Relationship between Nuclear Black Hole Mass and Galaxy Velocity Dispersion." 2000ApJ...539L..13G.
