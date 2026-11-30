---
type: Source
title: "MaxBCG: A Red-Sequence Galaxy Cluster Finder"
description: "Presents the maxBCG optical cluster-finding algorithm combining red-sequence galaxy clustering, NFW spatial filtering, and brightest cluster galaxy likelihoods, achieving >90% purity and completeness at 0.1 < z < 0.3 in mock catalogs."
tags: ["cluster-cosmology", "cluster-finding", "red-sequence"]
aliases: ["2007ApJ...660..221K", "astro-ph/0701268"]
bibcode: "2007ApJ...660..221K"
arxiv: "astro-ph/0701268"
doi: "10.1086/512092"
year: 2007
first_author: "Koester, Benjamin P."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007ApJ...660..221K"
sources:
  - id: "raw"
    resource: "../../raw/2007ApJ...660..221K"
    title: "MaxBCG: A Red-Sequence Galaxy Cluster Finder"
    author: "human:koester"
    last_modified: "2007-01-01T00:00:00Z"
---

# Koester (2007): MaxBCG: A Red-Sequence Galaxy Cluster Finder

## Summary
Koester et al. (2007) present **maxBCG**, an automated optical galaxy cluster-finding algorithm designed for wide-field, multi-band CCD imaging surveys such as the [SDSS](../entities/sdss.md).[^raw] Rather than pixelizing the sky, the algorithm evaluates a redshift-dependent composite likelihood at the position of each individual galaxy in an input photometric catalog to assess whether it is a brightest cluster galaxy (BCG) residing at the center of a spatially clustered overdensity of uniformly red E/S0 ridgeline galaxies.[^raw]

For each galaxy, maxBCG determines the redshift that maximizes the total likelihood $\mathcal{L}_{tot}(z)$, ranks all objects by their maximum likelihood, and applies a percolation step that removes lower-likelihood candidate centers within $\Delta z = \pm 0.02$ and a scaled radius $r_{200}$.[^raw] Unflagged objects form the final BCG-centered cluster catalog, each assigned a photometric redshift and two richness estimates: $N_{gals}$ (measured within a fixed $1\,h^{-1}\,\mathrm{Mpc}$ aperture) and $N_{gals}^{r200}$ (measured within the scaled $r_{200}$ aperture).[^raw]

Testing on realistic mock galaxy catalogs demonstrates that maxBCG achieves $>90\%$ purity for clusters with $N_{gals}^{r200} \geq 10$ and $>90\%$ completeness for dark matter halos with $M_{200} > 2 \times 10^{14}\,h^{-1}\,M_{\odot}$ across $0.1 < z < 0.3$.[^raw] The algorithm rarely fragments single halos, occasionally overmerges neighboring halos separated along the line of sight by $\simeq 10\,h^{-1}\,\mathrm{Mpc}$, and overestimates the intrinsic halo red-sequence galaxy population by no more than $20\%$.[^raw]

## Key Claims & Measurements
- **Purity and completeness:** In mock galaxy catalogs over $0.1 < z < 0.3$, maxBCG is $>90\%$ pure for clusters with $N_{gals}^{r200} \geq 10$ (10 or more red galaxies) and $>90\%$ complete for halos with masses $M_{200} > 2 \times 10^{14}\,h^{-1}\,M_{\odot}$.[^raw]
- **Richness and abundance recovery:** MaxBCG approximately recovers the underlying halo abundance function, produces cluster richnesses strongly coupled to underlying halo mass, and overestimates the intrinsic halo red-sequence galaxy population by at most $20\%$.[^raw]
- **Fragmentation vs. overmerging:** Halo fragmentation is not significant, whereas halos separated by $\simeq 10\,h^{-1}\,\mathrm{Mpc}$ along the line of sight are occasionally overmerged.[^raw]
- **Percolation window:** Potential cluster centers with lower maximum likelihoods are flagged and removed if they lie within $z = \pm 0.02$ (typical red-galaxy $\sigma_z$) and $r_{200}$ of a higher-likelihood center.[^raw]
- **Spatial filter parameters:** The projected NFW spatial filter uses a fixed scale radius $r_s = 150\,\mathrm{kpc}$, truncated at $x = 0.667$ ($r = 100\,h^{-1}\,\mathrm{kpc}$) and normalized over $0.0 < r < 3\,h^{-1}\,\mathrm{Mpc}$ ($0.0 < x < 20$).[^raw]
- **Magnitude-limit sensitivity:** A $0.15\,\mathrm{mag}$ error in the $k$-corrected limiting luminosity $L_{min}$ inflates cluster galaxy counts by $20\%$, following $\delta N_c / N_c \simeq 1.33\,\delta m$.[^raw]
- **Companion SDSS application:** A companion paper applies maxBCG to $\simeq 7500\,\mathrm{deg}^2$ of SDSS imaging over $0.1 < z < 0.3$, identifying $13,823$ clusters in an approximately volume-limited catalog.[^raw]
- **Fiducial cosmology:** All calculations assume $\Omega_m = 0.3$, $\Omega_{\Lambda} = 0.7$, and $h = 1$.[^raw]

## Key Equations & Formalism
- **Composite cluster likelihood:**
  $$\mathcal{L}_{tot}(z) = \mathcal{L}_{BCG}(z)\mathcal{L}_R(z)$$
  where $\mathcal{L}_{BCG}(z)$ evaluates a galaxy's similarity to a BCG and $\mathcal{L}_R(z)$ is the matched-filter ridgeline likelihood combining spatial and color filters.[^raw]
- **Three-dimensional NFW density profile:**
  $$\rho(r) = \delta_c \rho_c \frac{1}{(r/r_s)(1 + r/r_s)^2}$$
  where $r_s = r_{200}/c$ is the scale radius, $c$ and $\delta_c$ are dimensionless parameters, and $\rho_c$ is the critical density.[^raw]
- **Projected NFW surface density filter:**
  $$\Sigma(x) = \frac{2\rho_s r_s}{x^2 - 1} f(x)$$
  with $x = r/r_s$ and $f(x)$ defined piecewise for $x>1$, $x<1$, $x=1$, and truncated to $0$ for $x>20$ (and flattened inside $x = 0.667$).[^raw]
- **Scaled cluster radius:**
  $$r_{200} = 0.156\,N_{gals}^{0.6}\,h^{-1}\,\mathrm{Mpc}$$
  where $N_{gals}$ is the initial richness measured within a fixed $1\,h^{-1}\,\mathrm{Mpc}$ projected aperture.[^raw]
- **Richness sensitivity to limiting magnitude errors:**
  $$\frac{\delta N_c}{N_c} \simeq 1.33\,\delta m$$
  relating fractional richness bias $\delta N_c / N_c$ to a magnitude offset $\delta m$ in $L_{min}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathcal{L}_{tot}(z)$ | Total composite cluster-center likelihood | dimensionless |
| $\mathcal{L}_{BCG}(z)$ | BCG similarity likelihood component | dimensionless |
| $\mathcal{L}_R(z)$ | E/S0 ridgeline matched-filter likelihood | dimensionless |
| $N_{gals}$ | Initial richness within fixed $1\,h^{-1}\,\mathrm{Mpc}$ aperture, $\pm 2\sigma$ of ridgeline, $>L_{min}$ | dimensionless |
| $N_{gals}^{r200}$ | Scaled richness within $r_{200}$ of the BCG | dimensionless |
| $r_{200}$ | Scaled cluster radius ($0.156 N_{gals}^{0.6}$) | $h^{-1}\,\mathrm{Mpc}$ |
| $r_s$ | NFW scale radius ($150\,\mathrm{kpc}$ fixed in spatial filter) | $\mathrm{kpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $x$ | Dimensionless radius $r/r_s$ | dimensionless |
| $\Sigma(x)$ | Projected NFW surface density profile | $M_{\odot}\,\mathrm{Mpc}^{-2}$ (normalized to 1 over $0 < r < 3\,h^{-1}\,\mathrm{Mpc}$) |
| $L_{min}$ | Minimum galaxy luminosity threshold for richness counting | luminosity |
| $\delta m$ | Magnitude error in $k$-corrected limiting luminosity $L_{min}$ | $\mathrm{mag}$ |
| $\sigma_z$ | Typical photometric redshift uncertainty on a red galaxy ($\sim 0.02$) | dimensionless |

## Data, Mocks & Tools Used
- [maxBCG](../entities/maxbcg.md) — The red-sequence and BCG-based optical cluster-finding algorithm introduced and benchmarked in this work.[^raw]
- [SDSS](../entities/sdss.md) — Target wide-field multi-band CCD imaging survey ($\simeq 7500\,\mathrm{deg}^2$ in the companion catalog paper) motivating the algorithm design.[^raw]
- **Mock galaxy catalogs** — Realistic mock galaxy catalogs used to quantify purity, completeness, fragmentation, overmerging, and richness–mass coupling over $0.1 < z < 0.3$.[^raw]

## Entities Mentioned
- [maxBCG](../entities/maxbcg.md) — Primary subject of the paper.[^raw]
- [SDSS](../entities/sdss.md) — Primary imaging survey for which maxBCG is tailored.[^raw]
- [ROSAT](../entities/rosat.md) — Referenced via the Northern ROSAT All-Sky (NORAS) and BCS X-ray cluster surveys for purity/completeness comparisons.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited as a future optical dark energy survey that will benefit from SDSS cluster-finding lessons.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Cited as a future wide-field optical survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as the Large Synoptic Survey Telescope among future dark energy surveys.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Cited among spectroscopic group/cluster surveys.[^raw]

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Defines $N_{gals}$ and scaled $N_{gals}^{r200}$ richness estimators and analyzes their sensitivity to $L_{min}$ and photometric errors.[^raw]
- [Percolation](../concepts/percolation.md) — Uses likelihood-ranked percolation within $\Delta z = \pm 0.02$ and $r_{200}$ to identify unique BCG cluster centers.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Quantifies line-of-sight overmerging at $\simeq 10\,h^{-1}\,\mathrm{Mpc}$ scales and up to $20\%$ richness inflation.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Demonstrates richness–mass coupling in mock catalogs and discusses Eddington bias and scatter.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Evaluates purity, completeness, and selection function modeling as a function of mass and richness.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Assigns cluster redshifts from the maximum-likelihood E/S0 ridgeline color-redshift relation.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Motivates probing lower-mass groups to extend dynamic range along the abundance function.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Frames cluster abundance, clustering, and mass-to-light measurements as cosmological probes.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Notes weak lensing of optical cluster galaxies as a key mass-calibration observable.[^raw]
- [Dark Energy](../concepts/dark-energy-equation-of-state.md) — Discusses future wide-field cluster surveys aimed at constraining dark energy.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Used as the 2D projected spatial matched filter $\Sigma(x)$ in $\mathcal{L}_R(z)$.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central pillar of $\mathcal{L}_{BCG}(z)$ and cluster centering.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Mentioned as part of the stellar baryonic component of clusters.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Cited to motivate red-sequence galaxy selection down to group mass scales.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Referenced via passive evolution of E/S0 galaxies and increasing red fraction with halo mass.[^raw]
- [Luminosity / Stellar Mass Function](../concepts/stellar-mass-function.md) — Used to define $L_{min}$ and noted as an input requiring cosmological/observational calibration.[^raw]

## Limitations & Caveats
- **Cooling-flow / blue BCGs:** Clusters with cooling-flow BCGs exhibiting star formation and emission lines (e.g., A1835 with $g - r \simeq 0.6$ vs. $\simeq 1.3$ on the red sequence) are still detected, but maxBCG does not select the blue BCG as the cluster center.[^raw]
- **Line-of-sight overmerging:** Neighboring halos separated by $\simeq 10\,h^{-1}\,\mathrm{Mpc}$ along the line of sight are occasionally overmerged, biasing both richness and the mean mass and scatter at fixed richness.[^raw]
- **Redshift-dependent $k$-correction and photometric errors:** Biases in $L_{min}$ introduce redshift-dependent richness errors ($\delta N_c / N_c \simeq 1.33\,\delta m$), and growing photometric color errors at higher redshift can inflate richness by allowing more galaxies into the ridgeline window.[^raw]
- **Extension beyond $z > 0.35$:** Above $z > 0.35$, the $4000\,\text{\AA}$ break shifts into the $r$-band so $r - i$ carries more information, requiring multi-color likelihood weighting and careful handling of survey flux limits.[^raw]
- **Cosmological and mock dependence:** The spatial filter and $L_{min}$ assume a fiducial cosmology (angular diameter distance and luminosity function), and selection-function quantification relies on how faithfully mock catalogs represent real cluster and background populations.[^raw]

## Key Figures
- `f1.eps` — Illustrates the E/S0 ridgeline in the color-magnitude diagram (referenced as Figure 1 in the text).[^raw]
- `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f5.jpg`, `f6.eps`, `f7.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f13.eps`, `f14.eps`, `f15.eps`, `f16.eps` — Additional figure files present in the raw directory (captions reside in the omitted middle sections of the source text).[^raw]

[^raw]: Koester, Benjamin P. (2007). "MaxBCG: A Red-Sequence Galaxy Cluster Finder." 2007ApJ...660..221K.
