---
type: Source
title: "The 2dF Galaxy Redshift Survey: the environmental dependence of galaxy star formation rates near clusters"
description: "Uses Hα equivalent widths for 11,006 galaxies in 17 2dFGRS cluster fields to show that star formation suppression depends primarily on local projected galaxy density above ~1 galaxy Mpc⁻² rather than cluster-centric radius or velocity dispersion."
tags: ["galaxy-evolution", "star-formation", "galaxy-clusters"]
aliases: ["2002MNRAS.334..673L", "astro-ph/0203336"]
bibcode: "2002MNRAS.334..673L"
arxiv: "astro-ph/0203336"
doi: "10.1046/j.1365-8711.2002.05558.x"
year: 2002
first_author: "Lewis, Ian"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002MNRAS.334..673L"
sources:
  - id: "raw"
    resource: "../../raw/2002MNRAS.334..673L"
    title: "The 2dF Galaxy Redshift Survey: the environmental dependence of galaxy star formation rates near clusters"
    author: "human:lewis"
    last_modified: "2002-01-01T00:00:00Z"
---

# Lewis (2002): The 2dF Galaxy Redshift Survey: the environmental dependence of galaxy star formation rates near clusters

## Summary

Lewis et al. (2002) measure H$\alpha$ emission-line equivalent widths ($W_{\rm H\alpha}$) for 11,006 galaxies brighter than $M_b = -19$ in the redshift range $0.05 < z < 0.1$ from the [2dF Galaxy Redshift Survey](../entities/2df.md), selected within $\sim 20\,\mathrm{Mpc}$ of 17 known galaxy clusters.[^raw] Because 2dF spectra are not flux-calibrated, the authors normalize the Kennicutt (1992) H$\alpha$-derived star formation rate to a fiducial luminosity $L^\ast$ ($\mu^\ast$), adopting a flat $\Lambda$CDM cosmology ($\Omega_\Lambda = 0.7$, $\Omega_m = 0.3$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw] Limiting the sample to $0.05 < z < 0.1$ and to observations taken after August 1999 minimizes aperture bias, atmospheric dispersion compensator issues, and night-sky OH emission residuals.[^raw]

The authors trace the distribution of $\mu^\ast$ as a function of both projected cluster-centric radius normalized to the virial radius ($R_v$) and local projected galaxy density (measured to the tenth nearest neighbour brighter than $M_b = -19$).[^raw] They find that $\mu^\ast$ steadily shifts toward higher values with increasing radius, converging to the global field distribution only beyond $\sim 3\,R_v$.[^raw] Crucially, the correlation between star formation rate and local projected density is independent of cluster velocity dispersion ($\sigma > 800\,\mathrm{km\,s^{-1}}$ versus $400 < \sigma < 800\,\mathrm{km\,s^{-1}}$) and persists even for galaxies located more than $2\,R_v$ from the cluster centre, disappearing below a characteristic projected density of $\sim 1\,\mathrm{galaxy\,Mpc^{-2}}$ (roughly $0.3$ times the mean projected density within $R_v$).[^raw]

These results demonstrate that environmental suppression of star formation is not restricted to rich cluster cores, ruling out mechanisms that operate exclusively in extreme cluster centres—such as ram-pressure stripping of cold disk gas—as the sole driver of the star formation–density relation.[^raw] Instead, the observations align with hierarchical models in which satellite galaxies lose their hot gas reservoirs ("halo stripping") once accreted into group-scale haloes ($M \gtrsim 10^{13}\,M_\odot$).[^raw] Since such haloes contain $\sim 35\%$ of the mass in the present-day Universe (compared to $\sim 10\%$ at $z=1$), hierarchical structure growth can contribute substantially to the observed decline in the cosmic star formation rate since $z=1$.[^raw]

## Key Claims & Measurements

- **Sample size and selection:** From 53,018 post-August 1999 2dFGRS spectra within $20\,\mathrm{Mpc}$ of 17 clusters ($18\,000 < cz < 29\,000\,\mathrm{km\,s^{-1}}$), restricting to $0.05 < z < 0.1$ and $M_b < -19$ yields 12,020 galaxies; removing 734 poor fits/negative continua ($\sim 6\%$) and 280 likely AGN/non-thermal systems ($W_{\rm H\alpha} > 10\,\text{\AA}$ with $\mathrm{[N\,II]}\lambda 6583 > 0.55\,W_{\rm H\alpha}$, $2.3\%$) leaves a final sample of 11,006 galaxies, including 5,829 cluster members within $3\sigma$ of the cluster redshift.[^raw]
- **Cluster sample properties:** Ten clusters have velocity dispersions $\sigma > 800\,\mathrm{km\,s^{-1}}$ and seven have $400 < \sigma < 800\,\mathrm{km\,s^{-1}}$, with completeness within $5\,\mathrm{Mpc}$ ranging from $0.47$ (A1651) to $0.90$ (S0333) and generally $> 75\%$.[^raw]
- **Radial extent of suppression:** The $\mu^\ast$ distribution converges to the global field distribution only at projected distances $\gtrsim 3\,R_v$ from the cluster centre.[^raw]
- **Critical local density threshold:** Star formation rates correlate with local projected density above $\sim 1\,\mathrm{galaxy\,Mpc^{-2}}$ ($M_b < -19$), corresponding to $\sim 0.3$ times the mean projected density within $R_v$, and the correlation disappears below this threshold.[^raw]
- **Independence of radius and cluster mass:** The $\mu^\ast$–density relation holds identically for galaxies at $> 2\,R_v$ and is indistinguishable between high-$\sigma$ ($\sigma > 800\,\mathrm{km\,s^{-1}}$) and low-$\sigma$ ($\sigma < 800\,\mathrm{km\,s^{-1}}$) clusters.[^raw]
- **Comparison with halo-stripping models:** In the "group" halo-stripping model ($V_c > 600\,\mathrm{km\,s^{-1}}$), the mean star formation rate declines by a factor of $\sim 3$ per factor of 10 increase in projected surface density and flattens at $\sim 1/7$ of the mean projected density within $R_v$ (within a factor of $\sim 2$ of the observed threshold).[^raw]
- **Cosmological mass budget:** Extended Press-Schechter theory gives $\sim 11\%$ of present-day mass in haloes $> 10^{14}\,M_\odot$, whereas group-scale haloes ($M \gtrsim 10^{13}\,M_\odot$, $\gtrsim 10$ galaxies brighter than $M_b = -19$ for $M/L \approx 100$) account for $\sim 35\%$ of present-day mass versus $\sim 10\%$ at $z=1$.[^raw]

## Key Equations & Formalism

- **Normalized star formation rate ($\mu^\ast$):**
  $$\mu^\ast = \frac{\mu}{L_c / L^\ast} = \eta W_{\rm H\alpha} L^\ast = 0.087\,W_{\rm H\alpha}$$
  where $\mu$ is the star formation rate ($M_\odot\,\mathrm{yr}^{-1}$), $\eta = \mu / L_{\rm H\alpha} = 7.9 \times 10^{-42}\,M_\odot\,\mathrm{s}\,\mathrm{yr}^{-1}\,\mathrm{erg}^{-1}$, $W_{\rm H\alpha} \approx L_{\rm H\alpha}/L_c$ is the H$\alpha$ equivalent width corrected by $2\,\text{\AA}$ for stellar absorption, and $L^\ast = 1.1 \times 10^{40}\,\mathrm{erg\,s^{-1}\,\text{\AA}^{-1}}$ corresponds to the SDSS $r'$-band knee at $M_R = -21.8$ ($h=0.7$).[^raw]
- **Cluster virial radius definition:**
  $$\bar{\rho}(<R_v) = \Delta_c(z)\,\rho_c(z) = \frac{\Delta_c(z)\,\rho_b(z)}{\Omega_m(z)}$$
  where $\bar{\rho}(<R_v) = 3N / (4\pi R_v^3)$ is the mean cluster density within $R_v$, $\Delta_c(0.07) \approx 107$, $\Omega_m(0.07) = 0.343$, and $\Delta_c/\Omega_m = 312$.[^raw]
- **Iterative virial radius from galaxy counts:**
  $$R_v = 0.465\,N^{1/3}$$
  where $N$ is the completeness-weighted number of cluster members within $R_v$ brighter than $M_b = -19$, derived using the 2dFGRS background galaxy number density $\rho_b = 0.0076\,\mathrm{Mpc}^{-3}$ ($h=0.7$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_b$ | Absolute magnitude in the 2dFGRS photographic blue system | mag ($M_b < -19$ limit) |
| $W_{\rm H\alpha}$ | H$\alpha$ emission-line equivalent width (absorption-corrected) | $\text{\AA}$ ($2\,\text{\AA}$ correction) |
| $\mu$ | Galaxy star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\mu^\ast$ | Star formation rate normalized to fiducial luminosity $L^\ast$ | $M_\odot\,\mathrm{yr}^{-1}$ |
| $\eta$ | Conversion factor from H$\alpha$ luminosity to SFR | $7.9\times 10^{-42}\,M_\odot\,\mathrm{s}\,\mathrm{yr}^{-1}\,\mathrm{erg}^{-1}$ |
| $L_{\rm H\alpha}$ | Total H$\alpha$ emission-line luminosity | $\mathrm{erg\,s^{-1}}$ |
| $L_c$ | Continuum luminosity near H$\alpha$ | $\mathrm{erg\,s^{-1}\,\text{\AA}^{-1}}$ |
| $L^\ast$ | Characteristic $r'$-band luminosity function knee ($M_R = -21.8$) | $1.1\times 10^{40}\,\mathrm{erg\,s^{-1}\,\text{\AA}^{-1}}$ |
| $R_v$ | Cluster virial radius | $\mathrm{Mpc}$ |
| $\sigma$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $\Delta_c(z)$ | Spherical-collapse overdensity contrast parameter | dimensionless ($\approx 107$ at $z=0.07$) |
| $\rho_b$ | Mean background number density of galaxies ($M_b < -19$) | $0.0076\,\mathrm{Mpc}^{-3}$ ($h=0.7$) |

## Data, Mocks & Tools Used

- [2dF Galaxy Redshift Survey](../entities/2df.md) — 3600–8000 $\text{\AA}$ spectra (3600–7700 $\text{\AA}$ fitted at 9 $\text{\AA}$ resolution) for 11,006 galaxies in 17 cluster fields[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — $r'$-band luminosity function ($M_R = -21.8$) for $L^\ast$ normalization and preliminary SDSS SFR comparison[^raw]
- [Subaru](../entities/subaru.md) — cited wide-field photometric evidence for red-sequence emergence in infall groups around Cl0939+47 ($z=0.39$)[^raw]

## Entities Mentioned

- [2dF Galaxy Redshift Survey](../entities/2df.md) — primary spectroscopic survey providing cluster redshifts, velocity dispersions, and H$\alpha$ equivalent widths[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — $r'$-band $L^\ast$ calibration and corroborating preliminary SFR–density measurements[^raw]
- [Subaru](../entities/subaru.md) — wide-field imaging of Cl0939+47 ($z=0.39$) indicating a critical environment in infall groups[^raw]

## Concepts Covered

- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of H$\alpha$-traced star formation above $\sim 1\,\mathrm{galaxy\,Mpc^{-2}}$ out to $\sim 3\,R_v$, consistent with hot-gas halo stripping in groups[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — ruled out as the sole cause of environmental SFR suppression because low SFRs persist well beyond the virialized cluster core ($> 2\,R_v$)[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Dressler's relation predicts a shallower $\mu^\ast$–density slope than observed unless the Sa-to-late-spiral fraction increases strongly with density[^raw]
- [Galaxy Stellar Mass and Luminosity Function](../concepts/stellar-mass-function.md) — 2dFGRS Schechter function ($\rho_b = 0.0076\,\mathrm{Mpc^{-3}}$ for $M_b < -19$) and SDSS $r'$-band $L^\ast$ used for virial radius and SFR normalization[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — early-type BCGs identified from POSS plates define the cluster centroids[^raw]
- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — projected radii, tenth-nearest-neighbour projected densities, and overlapping cluster fields (e.g., S0258 and ED652; Abell 1238L) affect cluster membership and density comparisons[^raw]

## Limitations & Caveats

- 2dFGRS spectra are not flux-calibrated, requiring normalization of SFRs to $L^\ast$ ($\mu^\ast$) and an assumed constant $2\,\text{\AA}$ stellar absorption correction, while Case B recombination with a Salpeter IMF ignores dust extinction and bursty star formation timescales.[^raw]
- Many clusters in the sample are visibly non-spherical, limiting the physical precision of $R_v$ derived under a spherical geometry assumption.[^raw]
- The overall $0.05 < z < 0.1$ cut excludes the highest-velocity members ($2\sigma$–$3\sigma$) of the three highest-redshift clusters (A0933, A0954, and A1189).[^raw]
- The tenth-nearest-neighbour density estimator ($M_b < -19$) cannot probe environments with fewer than ten luminous galaxies, and the comparison dark-matter simulations lack sufficient volume to sample low-density regions well beyond $2\,R_v$.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Lewis, Ian (2002). "The 2dF Galaxy Redshift Survey: the environmental dependence of galaxy star formation rates near clusters." 2002MNRAS.334..673L.
