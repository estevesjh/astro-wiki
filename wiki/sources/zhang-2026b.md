---
type: Source
title: "A Splashback-like Feature of Central Galaxies in Galaxy Clusters"
description: "Detects a splashback-like dip at 40–60 kpc in the radial surface brightness slope of stacked DES redMaPPer central galaxies and interprets it with IllustrisTNG as the CG-to-ICL accretion transition."
tags: ["galaxy-clusters", "intracluster-light", "splashback-radius"]
aliases: ["2026ApJ..1006....8Z", "2509.22780"]
bibcode: "2026ApJ..1006....8Z"
arxiv: "2509.22780"
doi: "10.48550/arXiv.2509.22780"
year: 2026
first_author: "Zhang, Yuanyuan"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026ApJ..1006....8Z"
sources:
  - id: "raw"
    resource: "../../raw/2026ApJ..1006....8Z"
    title: "A Splashback-like Feature of Central Galaxies in Galaxy Clusters"
    author: "human:zhang"
    last_modified: "2026-01-01T00:00:00Z"
---

# Zhang (2026): A Splashback-like Feature of Central Galaxies in Galaxy Clusters

## Summary
This paper investigates a splashback-like transition feature in the outer regions of central galaxies (CGs) within galaxy clusters using stacked surface brightness profiles of CGs and [Intracluster Light (ICL)](../concepts/intracluster-light.md) from the [Dark Energy Survey (DES)](../entities/des.md). Building on prior DES Year 6 imaging measurements of over 4,000 [redMaPPer](../entities/redmapper.md) clusters at $0.2 \le z \le 0.5$ with richness $\lambda \ge 20$, the authors compute the logarithmic radial gradient (slope) $g(r)$ of the combined CG+ICL surface brightness profile $S(r)$ and identify a prominent local minimum ("dip") between $40$ and $60\text{ kpc}$ from the CG center.[^raw]

Across three redshift bins, the dip minimum lies between $42$ and $52\text{ kpc}$ with no significant redshift evolution, while subdividing the sample by cluster richness yields dip radii of $40$ to $70\text{ kpc}$ and a mild positive richness dependence ($3.1\sigma$ under a $5\text{ kpc}$ uncertainty floor, dropping to $1.5\sigma$ under a $10\text{ kpc}$ floor). Robustness tests confirm that the feature is consistent across DES $r$, $i$, and $z$ bands and is not an artifact of the point spread function (PSF), which only alters slopes within $\sim 20\text{ kpc}$, whereas individual cluster profiles are too noisy to reliably isolate the dip without stacking.[^raw]

To interpret the physical origin of this inner slope minimum, the authors examine hydrodynamic [IllustrisTNG](../entities/illustristng.md) simulations (including TNG50-1, TNG50-2, TNG50-3, and TNG300-1). They identify density bumps, shells, and accretion streaks in the diffuse stellar component at CG outskirts tied to recent disruption and accretion, concluding that the splashback-like dip marks the outer edge of the CG and the onset of the actively accreting ICL region.[^raw]

## Key Claims & Measurements
- **Sample & Cosmology:** Stacked surface brightness profiles of over 4,000 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) v6.4.22+2 clusters ($\lambda \ge 20$, $0.2 \le z \le 0.5$) measured on [DES Year 6](../entities/des-y6.md) single-epoch $r$, $i$, and $z$ imaging, assuming flat $\Lambda$CDM with $\Omega_m = 0.30$ and $h = 0.7$.[^raw]
- **Dip Location Across Redshift:** In three stacked redshift bins (each $>1,000$ clusters), the smoothed slope $g(r)$ reaches a local minimum between $42$ and $52\text{ kpc}$ from the CG center, with no significant redshift dependence.[^raw]
- **Richness & Redshift Scaling:** Fitting dip radii across richness and redshift subsets yields a richness exponent $b = 0.229 \pm 0.073$ ($3.1\sigma$ above zero) and redshift exponent $a = 0.94 \pm 0.59$ when adopting a $5\text{ kpc}$ minimum measurement uncertainty; assuming a $10\text{ kpc}$ uncertainty floor reduces the richness trend to $b = 0.22 \pm 0.15$ ($1.5\sigma$).[^raw]
- **Multi-band & PSF Robustness:** The dip location and slope profile within $200\text{ kpc}$ are consistent across [DECam](../entities/decam.md) $r$, $i$, and $z$ bands; PSF convolution on TNG300-1 profiles affects slopes only within $\sim 20\text{ kpc}$ up to $z = 0.5$ and does not produce the dip.[^raw]
- **Simulation Resolution Threshold:** In [IllustrisTNG](../entities/illustristng.md), sharp phase-space shells and 3D stellar density slope transitions appear in TNG50-1 ($m_{\mathrm{DM}} = 4.5 \times 10^5\,M_\odot$, $m_{\mathrm{gas}} = 8.5 \times 10^4\,M_\odot$) and are weaker in TNG50-2 ($m_{\mathrm{DM}} = 3.6 \times 10^6\,M_\odot$), but are absent or difficult to discern in TNG50-3 ($m_{\mathrm{DM}} = 2.9 \times 10^7\,M_\odot$) and stacked TNG300-1 ($m_{\mathrm{DM}} = 5.9 \times 10^7\,M_\odot$), indicating TNG50-2 or higher resolution is required.[^raw]

## Key Equations & Formalism
- **Logarithmic Radial Slope Profile:**
  $$g(r) = \frac{\mathrm{d}\log_{10} S(r)}{\mathrm{d}\log_{10}(r)}$$
  where $S(r)$ is the stacked CG+ICL surface brightness radial profile and $r$ is the projected radial distance from the CG center (smoothed with a Savitzky-Golay filter of window length 5 and polynomial order 3 before locating the minimum between $10$ and $100\text{ kpc}$).[^raw]

- **Dip Radius Scaling Relation:**
  $$R = R_0 \times \left(\frac{1 + z_{\mathrm{bin}}}{1 + 0.25}\right)^a \times \left(\frac{\lambda_{\mathrm{bin}}}{25.0}\right)^b$$
  where $R$ is the dip minimum radius, $R_0$ is the normalization at $z_{\mathrm{bin}} = 0.25$ and $\lambda_{\mathrm{bin}} = 25.0$, $a$ parameterizes redshift evolution, and $b$ parameterizes [Cluster Richness](../concepts/cluster-richness.md) dependence.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S(r)$ | Stacked CG+ICL surface brightness radial profile | surface brightness vs. radius |
| $g(r)$ | Logarithmic radial gradient (slope) of $S(r)$, $\mathrm{d}\log_{10} S(r)/\mathrm{d}\log_{10}(r)$ | dimensionless |
| $r$ | Projected radial distance from the CG center | kpc |
| $R$ | Radius of the local minimum (dip) in $g(r)$ | kpc |
| $R_0$ | Normalization of dip radius at $z_{\mathrm{bin}}=0.25$, $\lambda_{\mathrm{bin}}=25.0$ | kpc |
| $\lambda_{\mathrm{bin}}$ | Median redMaPPer cluster richness in a subset | dimensionless |
| $z_{\mathrm{bin}}$ | Median cluster redshift in a subset | dimensionless |
| $a$ | Power-law index for redshift dependence of $R$ | dimensionless |
| $b$ | Power-law index for richness dependence of $R$ | dimensionless |
| $R_{200m}$ | Radius enclosing 200 times the mean matter density of the Universe | physical/comoving radius |
| $\Omega_m$ | Present-day cosmic matter density parameter | dimensionless ($\Omega_m = 0.30$) |
| $h$ | Dimensionless Hubble parameter | dimensionless ($h = 0.7$) |
| $m_{\mathrm{DM}},\, m_{\mathrm{gas}}$ | Dark matter and gas particle mass resolution in IllustrisTNG | $M_\odot$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — source of wide-field optical $g, r, i, z, Y$ imaging processed with full-FOV PCA sky background subtraction.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — instrument used for DES single-epoch $r$, $i$, and $z$ observations (2012–2019).[^raw]
- [DES Year 3](../entities/des-y3.md) — gold coadd catalogs used to construct the redMaPPer v6.4.22+2 cluster catalog ($\lambda \ge 20$, $0.2 \le z \le 0.5$).[^raw]
- [DES Year 6](../entities/des-y6.md) — coadded object catalogs used for redshift-dependent masking and 50-patch sky footprint for Jackknife uncertainties (depths 23.9, 23.4, 22.7 mag in $r, i, z$ at $S/N=10$).[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder (v6.4.22+2) providing cluster richnesses and central galaxy identifications ($\sim 80\%$ centering success rate).[^raw]
- **SWarp** (`entities/swarp`, candidate) — coaddition software run with internal background subtraction disabled.[^raw]
- [emcee](../entities/emcee.md) — MCMC sampler used to fit the dip radius scaling relation with a Gaussian likelihood.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — cosmological hydrodynamic simulations (TNG50-1, TNG50-2, TNG50-3, TNG300-1) used to trace stellar accretion shells and test resolution and PSF effects.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — primary observational survey dataset.
- [DES Year 3](../entities/des-y3.md) — cluster catalog release.
- [DES Year 6](../entities/des-y6.md) — deep imaging and masking catalog release.
- [Dark Energy Camera (DECam)](../entities/decam.md) — imaging camera.
- [redMaPPer](../entities/redmapper.md) — optical cluster catalog and CG identifier.
- [IllustrisTNG](../entities/illustristng.md) — hydrodynamic simulation suite for theoretical interpretation.
- [emcee](../entities/emcee.md) — MCMC parameter inference package.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming survey noted for future CG+ICL and cluster evolution studies.
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — upcoming survey noted for future diffuse light studies.

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — physical halo accretion boundary motivating the search for a local slope minimum in CG+ICL profiles.
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — diffuse cluster stellar component beyond the CG transition dip.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — central cluster galaxies whose outer surface brightness slope exhibits the 40–60 kpc dip.
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer probabilistic member count $\lambda$ used to bin clusters and test dip scaling.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — invoked to interpret richness dependence of the dip radius as cluster mass dependence.
- [Cluster Miscentering](../concepts/miscentering.md) — noted via redMaPPer's $\sim 80\%$ CG identification rate.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF convolution tested on TNG300-1 profiles, affecting slopes only inside $\sim 20\text{ kpc}$.

## Limitations & Caveats
- **Jackknife Uncertainty Underestimation:** Jackknife resampling across 50 DES patches can yield underestimated or zero variance in large radial bins, requiring an imposed minimum uncertainty floor ($5\text{ kpc}$ fiducial, or $10\text{ kpc}$ conservatively).[^raw]
- **Sensitivity of Richness Trend to Error Floor:** The $3.1\sigma$ detection of positive richness scaling ($b = 0.229 \pm 0.073$) drops to $1.5\sigma$ ($b = 0.22 \pm 0.15$) if a $10\text{ kpc}$ uncertainty floor is assumed.[^raw]
- **Noise in Individual Profiles:** Single-cluster slope profiles are noisy outside $\sim 20\text{ kpc}$ and can display multiple spurious dips due to measurement noise, dense environments, or substructures, making stacking necessary.[^raw]
- **Simulation Resolution Limits:** Stacked TNG300-1 and TNG50-3 runs lack clear dip features due to coarse particle mass resolution compared to TNG50-1 and TNG50-2.[^raw]
- **Centering Purity:** redMaPPer correctly identifies the halo central galaxy in $\sim 80\%$ of clusters, introducing potential miscentering dilution into stacked CG profiles.[^raw]

## Key Figures
- `Data_redshift_SPL_v2.png` — stacked CG+ICL surface brightness profiles, logarithmic radial slopes $g(r)$, and dip minima ($42$–$52\text{ kpc}$) across three redshift bins.[^raw]
- `Data_richnessv2.png` — slope profiles and dip minimum radii ($40$–$70\text{ kpc}$) across cluster redshift and richness subsets with fitted linear richness relations.[^raw]
- `SPL_individual.png` — radial slope profiles of individual redMaPPer clusters at $0.3 < z < 0.4$ (with three highlighted), illustrating noise beyond $\sim 20\text{ kpc}$.[^raw]
- `Data_bandsv2.png` — comparison of stacked CG+ICL slope profiles across DECam $r$, $i$, and $z$ optical bands, showing consistent dip locations.[^raw]
- `TNG_resolution_effect.png` — stellar phase-space diagrams, 3D density profiles, and radial density slopes across TNG50-3, TNG50-2, and TNG50-1 demonstrating resolution dependence.[^raw]
- `TNG300_1simv2.png` — IllustrisTNG TNG300-1 simulation figure in the raw directory (referenced in the truncated simulation section).[^raw]
- `sim_history_all.png` — IllustrisTNG accretion history simulation figure in the raw directory (referenced in the truncated simulation section).[^raw]
- `sim_history_v3.png` — IllustrisTNG accretion history simulation figure in the raw directory (referenced in the truncated simulation section).[^raw]
- `sim_z0v3_annotated.png` — annotated $z=0$ IllustrisTNG simulation figure in the raw directory (referenced in the truncated simulation section).[^raw]

[^raw]: Zhang, Yuanyuan (2026). "A Splashback-like Feature of Central Galaxies in Galaxy Clusters." 2026ApJ..1006....8Z.
