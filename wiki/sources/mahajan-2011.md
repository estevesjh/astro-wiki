---
type: Source
title: "The velocity modulation of galaxy properties in and near clusters: quantifying the decrease in star formation in backsplash galaxies"
description: "Quantifies how galaxy stellar mass and recent star formation vary with projected radius and line-of-sight velocity around 268 SDSS DR4 clusters, showing that backsplash galaxies are strongly quenched in a single cluster passage."
tags: ["galaxy-evolution", "galaxy-clusters", "galaxy-quenching"]
aliases: ["2011MNRAS.416.2882M", "1106.3062"]
bibcode: "2011MNRAS.416.2882M"
arxiv: "1106.3062"
doi: "10.48550/arXiv.1106.3062"
year: 2011
first_author: "Mahajan, Smriti"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011MNRAS.416.2882M"
sources:
  - id: "raw"
    resource: "../../raw/2011MNRAS.416.2882M"
    title: "The velocity modulation of galaxy properties in and near clusters: quantifying the decrease in star formation in backsplash galaxies"
    author: "human:mahajan"
    last_modified: "2011-01-01T00:00:00Z"
---

# Mahajan (2011): The velocity modulation of galaxy properties in and near clusters: quantifying the decrease in star formation in backsplash galaxies

## Summary
Mahajan et al. (2011) investigate how the stellar mass and star formation properties of galaxies in and around galaxy clusters depend not only on projected cluster-centric radius $R$, but also on absolute line-of-sight velocity $|v_{\rm LOS}|$ in the cluster rest frame.[^raw] Using a complete sample of 19,904 galaxies ($M_r \leq -20.5$, $0.02 \leq z \leq 0.15$) around 268 clusters from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR4, compared against 21,100 matched field galaxies at least 10 Mpc from any group or cluster, the authors stack galaxies in projected phase space $(R, |v_{\rm LOS}|)$ out to $2\,R_{\rm v}$ and $3\,\sigma_v$.[^raw] They focus on Galaxies with Ongoing or Recent ($<1$--$3\,\mathrm{Gyr}$) Efficient Star Formation (GORES), selected via emission-corrected $\mathrm{H}\delta_A$ and the $4000\,\text{\AA}$ break $D_n4000$, and find that at fixed projected radius the GORES fraction is slightly but significantly lower for low-$|v_{\rm LOS}|$ galaxies than for high-velocity counterparts.[^raw]

To disentangle projection effects and separate virialised, infalling, and backsplash populations, the authors calibrate their projected phase-space distributions using a dark matter (DM) cosmological simulation.[^raw] Particles are classified into virial, infall, and backsplash classes in $(r, v_r)$ radial phase space under several classification schemes, and the resulting class frequencies in $(R, |v_{\rm LOS}|)$ cells are used to deproject the observed GORES fraction.[^raw] The best-fitting models show that backsplash galaxies are strongly quenched relative to infalling galaxies—nearly to the level of the virialised population—indicating that star formation is almost completely quenched during a single passage through the cluster core.[^raw]

## Key Claims & Measurements
- **Cluster and galaxy sample:** 268 SDSS DR4 clusters ($0.02 \leq z \leq 0.12$, $\geq 15$ members, $M_{180} \geq 10^{14}\,\mathrm{M_\odot}$, median $M_{180} \sim 10^{14.2}\,\mathrm{M_\odot}$, median virial radius $R_{100} = 1.5\,\mathrm{Mpc}$) containing 19,904 galaxies ($M_r \leq -20.5$, $0.02 \leq z \leq 0.15$, $R < 2\,R_{\rm v}$, $|v_{\rm LOS} - v_{\rm LOS}^{\rm cluster}| \leq 3\,\sigma_v^{\rm cluster}$), compared with 21,100 field galaxies located $>10\,\mathrm{Mpc}$ ($\sim 6.7\,R_{\rm v}$) from groups with $N \geq 5$ and mass $\geq 10^{12.5}\,\mathrm{M_\odot}$.[^raw]
- **Stellar mass velocity segregation:** For projected radii $R < 0.5\,R_{\rm v}$, the fraction of high-mass non-BCG galaxies ($M^* \geq 10^{11}\,\mathrm{M_\odot}$) increases toward the cluster centre for low $|v_{\rm LOS}|$, consistent with faster orbital decay of massive galaxies via dynamical friction.[^raw]
- **Backsplash dominance in simulations:** At projected radii slightly larger than the virial radius, DM backsplash particles account for at least one-third of all particles for $|v_{\rm LOS}| < \sigma_v$ and at least half for $|v_{\rm LOS}| \ll \sigma_v$.[^raw]
- **Observed vs. deprojected GORES fractions:** GORES account for $17.9 \pm 0.4\%$ ($18 \pm 1\%$ in the abstract; $0.176$ in Table 1) of all galaxies within the virial cylinder ($R < R_{\rm v}$, $|v_{\rm LOS}| < 3\,\sigma_v$), corresponding to $88 \pm 0.5\%$ of the blue galaxy fraction ($20.3 \pm 0.4\%$).[^raw]
- **Population-specific GORES fractions (best-fit Scheme 3):** GORES comprise $13 \pm 1\%$ of galaxies within the virial sphere ($r < R_{\rm v}$), $11 \pm 1\%$ of the virialised class, $34 \pm 1\%$ of the infall population ($R < 2\,R_{\rm v}$), and $19 \pm 4\%$ of backsplash galaxies (reaching $20 \pm 4\%$ across Schemes 1--3 and up to $27 \pm 4\%$ in Schemes 4--5).[^raw]
- **Interloper contribution:** $44 \pm 2\%$ of GORES within the virial cylinder actually lie outside the virial sphere.[^raw]
- **Single-passage quenching timescale:** For the best-fitting Scheme 3, the quenching efficiency parameter at the virial sphere is $Q = 1.1$ (and $Q = 0.9$ for Scheme 2), indicating that star formation is nearly fully quenched on a $1$--$2\,\mathrm{Gyr}$ cluster-crossing timescale, matching the $1$--$3\,\mathrm{Gyr}$ lookback sensitivity of the $\mathrm{H}\delta_A$--$D_n4000$ diagnostic.[^raw]

## Key Equations & Formalism
- **Virial radius conversion:** Adopting $R_{100}$ as the virial radius $R_{\rm v}$,
  $$R_{\rm v} = 1.3\,R_{180}$$
  where $R_{180}$ is the radius enclosing a mean density 180 times the critical density; this relation matches $R_{100}$ to within 2% for [NFW Profile](../concepts/nfw-profile.md) concentrations between 3 and 10.[^raw]
- **Projected phase-space selection:** Cluster-region galaxies satisfy
  $$R < 2\,R_{\rm v}, \qquad \left|v_{\rm LOS} - v_{\rm LOS}^{\rm cluster}\right| \leq 3\,\sigma_v^{\rm cluster}$$
  where $R$ is the projected separation from the cluster centre and $v_{\rm LOS}^{\rm cluster}$ and $\sigma_v^{\rm cluster}$ are the cluster line-of-sight velocity and velocity dispersion.[^raw]
- **GORES spectral selection:** Galaxies with Ongoing or Recent ($<1$--$3\,\mathrm{Gyr}$) Efficient Star Formation are identified by combining $\mathrm{H}\delta_A$ absorption equivalent width and the $4000\,\text{\AA}$ break:
  $$\mathrm{H}\delta_A > 2\,\text{\AA} \quad \text{and} \quad D_n4000 < 1.5$$
  (Section 2.3; note that the abstract prints $D_n4000 > 1.5$), which selects stellar populations younger than $1\,\mathrm{Gyr}$ (solar metallicity) to $3\,\mathrm{Gyr}$ ($0.2$ solar metallicity) largely independent of metallicity and dust extinction.[^raw]
- **Virial-cylinder to virial-sphere GORES relation:** Using the simulation-calibrated interloper fraction ($23 \pm 1\%$ outside the virial sphere within the virial cylinder),
  $$\frac{0.13 \times (1 - 0.23)}{0.18} = 0.56$$
  demonstrating that $56\%$ of GORES in the virial cylinder reside inside the virial sphere while $44 \pm 2\%$ lie outside it.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm v}$ | Cluster virial radius (adopted as $R_{100} = 1.3\,R_{180}$) | $\mathrm{Mpc}$ (median $1.5\,\mathrm{Mpc}$) |
| $R_{180}$ | Radius enclosing mean density $180\rho_{\rm crit}$ | $\mathrm{Mpc}$ |
| $R_{100}$ | Radius enclosing mean density $100\rho_{\rm crit}$ | $\mathrm{Mpc}$ |
| $R$ | Projected cluster-centric radius | $\mathrm{Mpc}$ or $R_{\rm v}$ |
| $r$ | 3D physical cluster-centric radius | $\mathrm{Mpc}$ or $R_{\rm v}$ |
| $v_{\rm LOS}$ | Line-of-sight velocity in the cluster rest frame | $\mathrm{km\,s^{-1}}$ or $\sigma_v$ |
| $\sigma_v$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $v_r$ | 3D radial velocity in radial phase space | $\mathrm{km\,s^{-1}}$ |
| $M_r$ | $r$-band absolute magnitude ($k$-corrected to $z = 0.1$) | $\mathrm{mag}$ ($M_r \leq -20.5$) |
| $M^*$ | Galaxy stellar mass | $\mathrm{M_\odot}$ |
| $\mathrm{SFR}/M^*$ | Specific star formation rate | $\mathrm{yr^{-1}}$ |
| $\mathrm{H}\delta_A$ | Emission-corrected $\mathrm{H}\delta$ absorption equivalent width | $\text{\AA}$ |
| $D_n4000$ | $4000\,\text{\AA}$ spectral break index | dimensionless |
| $Q$ | Backsplash quenching efficiency at $r = R_{\rm v}$ | dimensionless ($0$: none, $1$: full) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4 photometric and spectroscopic galaxy catalogue ($r \leq 17.77$) and Yang et al. (2007) FoF group/cluster catalogue.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — $g$- and $r$-band magnitudes, galactic extinctions, and $k$-corrections to $z = 0.1$.[^raw]
- **Cosmological DM simulation** (`entities/cosmological-dm-simulation`, candidate) — $N$-body simulation (provided by G. Murante; also used in Mamon et al. 2010) used to classify virial, infall, and backsplash particles in $(r, v_r)$ and calibrate $(R, |v_{\rm LOS}|)$ projection effects.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR4).[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Quantifies single-passage quenching of star formation in backsplash galaxies relative to infalling and virialised populations.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed alongside tidal stripping and starvation as candidate physical mechanisms for gas depletion in cluster cores.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Assumed surface density profile in the Yang et al. (2007) group membership algorithm and used to relate $R_{\rm v} = R_{100}$ to $R_{180}$.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Context for environmental gradients in galaxy morphology, colour, and star formation.[^raw]
- **Backsplash Galaxies** (`concepts/backsplash-galaxies`, candidate) — Intermediate population that has passed through the cluster core and bounced out to $1$--$2.5\,R_{\rm v}$ with low $|v_{\rm LOS}|$.[^raw]
- **Projected Phase Space** (`concepts/projected-phase-space`, candidate) — $(R, |v_{\rm LOS}|)$ plane used to statistically segregate virial, infall, and backsplash galaxies.[^raw]

## Limitations & Caveats
- **Cosmological assumptions:** Assumes a fixed concordance cosmology ($\Omega_{\rm m} = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$).[^raw]
- **Statistical error budget:** Reported uncertainties on GORES fractions are binomial and do not incorporate cosmic variance.[^raw]
- **Lookback time degeneracy:** The $\mathrm{H}\delta_A$--$D_n4000$ GORES indicator probes star formation over a $1$--$3\,\mathrm{Gyr}$ lookback window (depending on metallicity), which can leave residual GORES ($11 \pm 1\%$) in the virialised class from low-metallicity galaxies or rapid flybys/mergers.[^raw]
- **Asymptotic field discrepancy:** The best-fitting deprojected models predict an asymptotic GORES fraction at large radii that disagrees with the observed field value by at least $10\%$, even though high-$|v_{\rm LOS}|$ galaxies at $R > R_{\rm v}$ are expected to lie at $\sim 12\,R_{\rm v}$ in the simulation; the cause of this discontinuity remains an open question.[^raw]
- **Physical mechanism agnosticism:** The analysis cannot uniquely distinguish among ram-pressure stripping, tidal stripping, harassment, starvation, or group pre-processing as the dominant quenching driver.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Mahajan, Smriti (2011). "The velocity modulation of galaxy properties in and near clusters: quantifying the decrease in star formation in backsplash galaxies." 2011MNRAS.416.2882M.
