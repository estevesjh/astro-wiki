---
type: Source
title: "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?"
description: "Investigates whether diffuse intracluster light (central galaxy included) traces cluster total matter using 528 DES Y1 redMaPPer clusters, weak lensing, and IllustrisTNG TNG300 simulations."
tags: ["cluster-astrophysics", "intracluster-light", "weak-lensing"]
aliases: ["2021MNRAS.501.1300S", "2005.12275"]
bibcode: "2021MNRAS.501.1300S"
arxiv: "2005.12275"
doi: "10.1093/mnras/staa3680"
year: 2021
first_author: "Sampaio-Santos, H."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.501.1300S"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.501.1300S"
    title: "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?"
    author: "human:sampaio-santos"
    last_modified: "2021-01-01T00:00:00Z"
---

# Sampaio-Santos (2021): Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?

## Summary

This paper tests whether diffuse intracluster light (defined operationally as the combination of intracluster light and the cluster central galaxy) faithfully traces the total (baryonic and dark) matter distribution of galaxy clusters.[^raw] Using 528 [redMaPPer](../entities/redmapper.md) clusters at $0.2 \leq z \leq 0.35$ identified in [DES Year 1](../entities/des-y1.md) data and imaged with [DES Year 3](../entities/des-y3.md) $r$-band single-epoch exposures, the authors stack surface brightness profiles across four richness bins and compare them against weak-lensing matter profiles from the same cluster sample.[^raw]

Observationally, the diffuse light surface brightness exhibits a clear mass dependence at large radii while remaining similar in the core, and appears self-similar with a universal radial dependence after scaling by cluster radius $R_\mathrm{200m}$.[^raw] Direct comparison with weak-lensing measurements shows that the diffuse light radial profile is comparable to the total cluster matter distribution.[^raw] However, analysis of the [IllustrisTNG](../entities/illustristng.md) (TNG300) hydrodynamic simulation reveals that the simulated diffuse stellar component is more centrally concentrated than the total cluster matter distribution, whereas the cluster satellite (subhalo) stellar mass profile matches the total matter slope.[^raw]

Despite this tension in radial slope between observations and simulations, both datasets demonstrate that the total amount of diffuse light at large radii scales tightly with total cluster mass $M_\mathrm{200m}$ with low scatter—outperforming the total stellar mass of cluster satellite galaxies in TNG300.[^raw] The authors conclude that there is not yet consistent evidence on whether diffuse light is a faithful radial tracer of cluster matter, but it is a promising low-scatter mass proxy for wide-field optical surveys.[^raw]

## Key Claims & Measurements

- **Cluster sample:** 538 [redMaPPer](../entities/redmapper.md) clusters at $0.2 \leq z \leq 0.35$ in [DES Year 1](../entities/des-y1.md) are reduced to 528 after removing 10 clusters with incomplete masking or bright-star contamination, split into four richness bins: $20 \leq \lambda < 30$ (297 clusters), $30 \leq \lambda < 45$ (148), $45 \leq \lambda < 60$ (52), and $60 \leq \lambda < 150$ (31), spanning $M_\mathrm{200m}$ from $1.2 \times 10^{14}\,\mathrm{M}_\odot$ to $1.8 \times 10^{15}\,\mathrm{M}_\odot$ with bin mean masses of $1.6 \times 10^{14}$, $2.7 \times 10^{14}$, $4.3 \times 10^{14}$, and $8.0 \times 10^{14}\,\mathrm{M}_\odot$.[^raw]
- **Masking and residual light:** Masking detected objects to $\mathrm{S/N} > 1.5$ (`magerr_auto_i < 0.72`, `mag_auto_i < 30.0`) with $3.5$ Kron radius apertures reduces unmasked cluster galaxy residue by $\sim 50\%$ compared to $2.5$ Kron radius apertures (expected residue $\lesssim 7\%$ of measured diffuse light, compared to $\sim 14\%$ in Z19).[^raw]
- **Sky background subtraction:** Residual background profiles are measured around 3859 [redMaPPer](../entities/redmapper.md) random points at least $5\arcmin$ from cluster centers across 40 `kmeans` sky regions, and profiles are shifted to an observer frame at median redshift $z = 0.275$ ($1\arcsec \approx 4.2\text{ kpc}$).[^raw]
- **Diffuse light fraction:** The cumulative fraction of diffuse light in total cluster stellar luminosity decreases with cluster radius, reaching $\sim 24\%$ at $\sim 700\text{ kpc}$, and shows no dependence on cluster mass within $1\text{ Mpc}$.[^raw]
- **Self-similarity and weak-lensing comparison:** Diffuse light profiles show a universal radial dependence at intermediate and large radii after scaling by $R_\mathrm{200m}$, and resemble the radial total matter distribution measured via weak lensing.[^raw]
- **IllustrisTNG TNG300 results:** In TNG300, the diffuse stellar mass radial profile is steeper (more centrally concentrated) than total cluster matter, whereas satellite subhalo stellar mass matches the total matter slope; nevertheless, diffuse stellar mass at large radii exhibits a low-scatter power-law scaling with cluster total mass comparable to gas mass within $150\text{ kpc}$ and outperforming satellite stellar mass across $0\text{--}500\text{ kpc}$.[^raw]

## Key Equations & Formalism

- **Luptitude (asinh magnitude) surface brightness and uncertainty:**
  $$\mu = m_0 - 2.5 \log_{10} b - a \times \sinh^{-1} \left(\frac{f}{2b}\right)$$
  $$\sigma_{\mu} = \sqrt{ \frac{a^{2} \sigma_f^{2}} {4 b^{2} + f}}$$
  where $m_0 = 30$ is the zeropoint magnitude, $a \equiv 2.5 \log_{10}\mathrm{e} = 1.0857$ is the Pogson ratio, $f$ and $\sigma_f$ are the flux and its measurement uncertainty, and $b \equiv \sqrt{a}\sigma_f \equiv 1.042\sigma_f = 0.66571579$ is the softening parameter fixed at $500\text{ kpc}$.[^raw]
- **Integrated diffuse light luminosity profile:**
  $$F(R) = 2\pi\int_{0}^{R} r' L(r')\, dr'$$
  where $L(r')$ is the azimuthally averaged diffuse light flux profile as a function of projected radius $r'$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness from redMaPPer | dimensionless |
| $M_\mathrm{200m}$ | Spherical overdensity mass at $200\times$ mean matter density | $\mathrm{M}_\odot$ |
| $R_\mathrm{200m}$ | Cluster radius enclosing $M_\mathrm{200m}$ | $\text{kpc}$ or $\text{Mpc}$ |
| $\mu$ | Diffuse light surface brightness in luptitudes | $\text{lup}$ ($\text{asinh mag}/\text{arcsec}^2$, $m_0=30$) |
| $\sigma_\mu$ | Uncertainty on luptitude surface brightness | $\text{lup}$ |
| $f, \sigma_f$ | Diffuse light flux and its measurement uncertainty | linear flux units |
| $b$ | Luptitude softening parameter fixed at $500\text{ kpc}$ | $b = 0.66571579$ |
| $a$ | Pogson ratio $2.5 \log_{10}\mathrm{e}$ | $1.0857$ |
| $F(R)$ | Integrated diffuse light luminosity within radius $R$ | $\mathrm{L}_\odot$ or $\text{lup}$ |
| $L(r')$ | Radial diffuse light flux profile | flux per unit area |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey ($grizY$) providing the dataset for diffuse light and weak-lensing measurements.[^raw]
- [DES Year 1](../entities/des-y1.md) — Source of the 528-cluster [redMaPPer](../entities/redmapper.md) catalog ($0.2 \leq z \leq 0.35$) and corresponding weak-lensing mass calibration.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of single-epoch $r$-band images (typical 450 s total exposure) and deeper coadd object catalogs for masking.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field camera on the 4-meter Blanco telescope used for DES imaging ($526\arcsec = 2000\text{ pixels}$ bright-star exclusion).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder defining cluster centers, richness $\lambda$, and 3859 random points.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamic galaxy formation simulation (specifically TNG300) used to compare diffuse stellar mass and total matter profiles and scaling relations.[^raw]
- **SWarp** (`entities/swarp`, candidate) — Coaddition software used to stack single-epoch $r$-band images with internal sky subtraction disabled.[^raw]
- **kmeans_radec** (`entities/kmeans-radec`, candidate) — K-means clustering tool used to partition the sky footprint into 40 equal-area jackknife/background regions.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Primary observational survey analyzed.[^raw]
- [DES Year 1](../entities/des-y1.md) — Cluster catalog and weak-lensing reference sample.[^raw]
- [DES Year 3](../entities/des-y3.md) — Imaging and masking catalog campaign.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Imaging instrument.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster and central-galaxy selection algorithm.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamic simulation suite (TNG300) compared against observations.[^raw]
- [SDSS](../entities/sdss.md) — Earlier wide-field survey benchmark for stacked ICL studies.[^raw]
- [HST](../entities/hst.md) — Hubble Frontier Fields observations cited for 3-D ICL slope comparisons.[^raw]
- [Cluster-EAGLE](../entities/eagle.md) — Simulation suite cited for stellar-to-total-matter distribution comparisons.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field survey highlighted for deep diffuse light studies.[^raw]
- [Euclid](../entities/euclid.md) — Future wide-field survey highlighted for diffuse light studies.[^raw]

## Concepts Covered

- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Core subject: unbound diffuse stellar component and its combination with the central galaxy as "diffuse light."[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central galaxy light within $\sim 30\text{ kpc}$, analyzed jointly with ICL as diffuse light.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Richness $\lambda$ used to bin the 528 clusters into four mass-ordered sub-samples.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Used to convert $\lambda$ to mean $M_\mathrm{200m}$, and contrasted with diffuse light as a low-scatter mass proxy.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing measurement of cluster total matter distribution compared against diffuse light radial profiles.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Referenced via PSF influence on diffuse light profile interpretation and bright-star masking.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for developing diffuse light luminosity as a low-scatter mass indicator for low-mass clusters.[^raw]

## Limitations & Caveats

- Diffuse light is analyzed as the sum of intracluster light and the cluster central galaxy because separating the two observationally is ambiguous.[^raw]
- Unmasked cluster satellite galaxy residue is estimated at $\lesssim 7\%$ using $3.5$ Kron radius masks (assuming Sérsic profiles) and is not explicitly subtracted.[^raw]
- Observations show resemblance between diffuse light and weak-lensing matter profiles, whereas TNG300 simulations show a steeper diffuse stellar profile than total matter; thus radial tracing remains inconclusive.[^raw]
- The study does not investigate the impact of cluster dynamical relaxation or cluster morphological parameters (smoothness, cuspiness, asymmetry, concentration) on diffuse light production.[^raw]

## Key Figures

- `IclClustersds9.png` — $r$-band DS9 images of three $z \sim 0.27$ redMaPPer clusters before (top) and after (bottom) elliptical masking of non-central objects.[^raw]
- `iclprofiles_lup.png` — Stacked diffuse light surface brightness profiles in luptitudes across four richness bins and differences relative to the lowest richness bin.[^raw]
- `int_mag_lup.png` — Integrated diffuse light profiles in luptitudes and solar luminosities across the four richness bins.[^raw]
- `icl_frac.png` — Cumulative diffuse light fraction in total cluster stellar luminosity as a function of radius and cluster mass.[^raw]
- `rrdep.png`, `rrdep_unm.png` — Scaled radial dependence ($R / R_\mathrm{200m}$) of diffuse light profiles (masked and unmasked comparisons).[^raw]
- `mag_unm_lup_comparison.png`, `int_mag_unm_lup_comparison.png` — Comparison between masked diffuse light and unmasked total cluster light profiles in surface brightness and integrated brightness.[^raw]
- `icl_wl.png`, `icl_wl_ratio.png`, `full_wl.png`, `full_wl_ratio.png` — Comparisons and ratios of diffuse light and total cluster light radial profiles against weak-lensing total matter distributions.[^raw]
- `TNG-profiles.png`, `TNG-gamma.png`, `TNG-tracer.png` — IllustrisTNG TNG300 radial profiles, power-law slopes, and mass-tracer scaling relations for diffuse stellar mass, subhalo stellar mass, and total matter.[^raw]

[^raw]: Sampaio-Santos, H. (2021). "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?." 2021MNRAS.501.1300S.
