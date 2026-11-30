---
type: Source
title: "Evolution since z = 1 of the Morphology-Density Relation for Galaxies"
description: "Measures the galaxy morphology-density relation at z = 1 across three orders of magnitude in projected density using HST/WFPC2 imaging, finding steady early-type growth in cluster cores since z = 1, delayed evolution in intermediate-density regions until z < 0.5, and a constant field early-type fraction."
tags: ["galaxy-evolution", "morphology-density-relation", "galaxy-clusters"]
aliases: ["2005ApJ...620...78S", "astro-ph/0403455"]
bibcode: "2005ApJ...620...78S"
arxiv: "astro-ph/0403455"
doi: "10.48550/arXiv.astro-ph/0403455"
year: 2005
first_author: "Smith, Graham P."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005ApJ...620...78S"
sources:
  - id: "raw"
    resource: "../../raw/2005ApJ...620...78S"
    title: "Evolution since z = 1 of the Morphology-Density Relation for Galaxies"
    author: "human:smith"
    last_modified: "2005-01-01T00:00:00Z"
---

# Smith (2005): Evolution since z = 1 of the Morphology-Density Relation for Galaxies

## Summary
This paper measures the morphology–density relation of galaxies at $z \simeq 1$ across the full three orders of magnitude in projected galaxy number density ($1 < \Sigma < 1000\,{\rm Mpc^{-2}}$) probed by local studies, enabling a direct comparison over the last $\sim 8\,{\rm Gyr}$ with results at $z = 0$ and $z = 0.5$.[^raw] The analysis combines 13 [Hubble Space Telescope (HST)](../entities/hst.md) WFPC2 F814W pointings of six galaxy clusters at $0.75 \le z \le 1.25$ with 39 WFPC2 F814W pointings of the Cl 0024+1654 field, supplemented by ground-based $BVRIJK$ photometry to select a volume-limited sample down to $M_V \le M_V^\star + 1 = -21.2$ (accounting for 1 mag of luminosity evolution since $z=0$).[^raw]

The authors find that morphological segregation was already established at $z = 1$, but with a shallower dependence on local density than observed locally.[^raw] In the densest cluster cores, the early-type (E+S0) fraction rises steadily from $f_{\rm E+S0} = 0.7 \pm 0.1$ at $z = 1$ to $f_{\rm E+S0} = 0.9 \pm 0.1$ at $z = 0$, whereas in intermediate-density group and cluster-accretion environments significant evolution appears to begin only after $z = 0.5$, and the field early-type fraction remains constant at $f_{\rm E+S0} = 0.4 \pm 0.1$ across $0 < z < 1$.[^raw] Modeling the population balance between $z = 1$ and $z = 0.5$ suggests that cluster ellipticals formed early ($z > 2$) and that most of the subsequent density-dependent growth in $f_{\rm E+S0}$ is driven by the environmental transformation of infalling disk galaxies into lenticular (S0) galaxies.[^raw]

## Key Claims & Measurements
- **Sample and Density Coverage:** Across 52 HST/WFPC2 F814W observations (13 pointings across 6 clusters at $0.76 \le z \le 1.27$ yielding 957 cluster-field galaxies with median $\Sigma \simeq 400\,{\rm Mpc^{-2}}$, plus 39 pointings in the Cl 0024 field spanning $0.05\,{\rm deg^2}$ or $\sim 170\,{\rm Mpc^2}$ and $5 \times 10^5\,{\rm Mpc^3}$ at $0.75 \le z \le 1.25$), the study spans $1 < \Sigma < 1000\,{\rm Mpc^{-2}}$ down to $M_V \le -21.2$ ($M_V^\star + 1$).[^raw]
- **High-Density Evolution:** In the highest density regions ($\Sigma \simeq 1000\,{\rm Mpc^{-2}}$), the early-type fraction increases steadily from $f_{\rm E+S0} = 0.7 \pm 0.1$ at $z = 1$ to $f_{\rm E+S0} = 0.9 \pm 0.1$ at $z = 0$.[^raw]
- **Intermediate-Density Delay:** In intermediate-density regions ($\Sigma \simeq 100\,{\rm Mpc^{-2}}$, corresponding to groups and cluster accretion regions), the morphology–density relations at $z = 1$ and $z = 0.5$ are remarkably similar, with significant evolution occurring only at $0 < z < 0.5$.[^raw]
- **Constant Field Fraction:** At the lowest densities ($\Sigma \lesssim 10\,{\rm Mpc^{-2}}$), the early-type fraction of field galaxies shows no evolution, remaining constant at $f_{\rm E+S0} = 0.4 \pm 0.1$ over $0 < z < 1$.[^raw]
- **Shallower Slope at $z = 1$:** Morphological segregation is present at $z = 1$, but the slope of the $f_{\rm E+S0}$–$\log \Sigma$ relation is $\sim 3$ times shallower than observed locally.[^raw]
- **Photometric Redshift Accuracy:** Using `hyperz` on $BVRIJK$ photometry calibrated against spectroscopic redshifts in the Cl 0024 field yields a mean redshift error $\langle \Delta_z \rangle = 0.04$ and rms scatter $\sigma_z = 0.1$, with only 3% of the $z \simeq 1$ catalog undetected in $B$.[^raw]
- **Negligible $z = 1$ Lenticular Fraction:** Closed- and open-box evolutionary models (Models A–G) comparing $f_{\rm E+S0,z=1} = 0.7$ with $f_{\rm E,z=0.5} = 0.6$ yield $f_{\rm S0,z=1} \in [-0.03, 0.18]$, consistent with $f_{\rm S0} \lesssim 0.1$ at $z = 1$ and implying that most $z = 1$ cluster early-types are ellipticals.[^raw]

## Key Equations & Formalism
- **Projected 10-Nearest-Neighbor Galaxy Density:**
  $$\Sigma = \frac{10}{A}$$
  where $A$ is the solid angle (converted to physical ${\rm Mpc^2}$ at the cluster or galaxy redshift) enclosing the ten nearest neighbors brighter than $M_V \le M_V^\star + 1$.[^raw]

- **Early-Type Fraction Decomposition at $z = 1$:**
  $$f_{\rm E+S0,z=1} = f_{\rm E,z=1} + f_{\rm S0,z=1}$$
  where $f_{\rm E,z=1}$ and $f_{\rm S0,z=1}$ are the elliptical and lenticular fractions at $z = 1$, respectively.[^raw]

- **Evolution of Cluster Elliptical Counts:**
  $$\Delta N_{\rm E} = N_{\rm E,z=0.5} - N_{\rm E,z=1}$$
  where $N_{\rm E,z=0.5}$ and $N_{\rm E,z=1}$ are the numbers of cluster ellipticals at $z = 0.5$ and $z = 1$.[^raw]

- **Inferred Lenticular Fraction at $z = 1$ (Open/Closed Box Balance):**
  $$f_{\rm S0,z=1} = f_{\rm E+S0,z=1} - f_{\rm E,z=0.5}\frac{N_{\rm z=0.5}}{N_{\rm z=1}} + \frac{\Delta N_{\rm E}}{N_{\rm z=1}}$$
  where $f_{\rm E,z=0.5}$ is the elliptical fraction at $z = 0.5$, and $N_{\rm z=0.5}$ and $N_{\rm z=1}$ are the total numbers of cluster galaxies at $z = 0.5$ and $z = 1$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Sigma$ | Projected galaxy number density from 10 nearest neighbors | ${\rm Mpc^{-2}}$ (physical) |
| $A$ | Projected area enclosing the 10 nearest neighbors | ${\rm Mpc^2}$ / solid angle |
| $f_{\rm E+S0}$ | Early-type (elliptical + lenticular) galaxy fraction | dimensionless |
| $f_{\rm E}$ | Elliptical galaxy fraction | dimensionless |
| $f_{\rm S0}$ | Lenticular (S0) galaxy fraction | dimensionless |
| $M_V$ | Rest-frame $V$-band absolute magnitude | mag (Vega) |
| $M_V^\star$ | Characteristic Schechter $V$-band absolute magnitude | mag (Vega) |
| $N_{\rm z=1}, N_{\rm z=0.5}$ | Total number of cluster galaxies at $z=1$ and $z=0.5$ | dimensionless |
| $\Delta N_{\rm E}$ | Change in cluster elliptical galaxy count between $z=1$ and $z=0.5$ | dimensionless |
| $\langle \Delta_z \rangle, \sigma_z$ | Mean photometric redshift error and rms scatter | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 / 100\,{\rm km\,s^{-1}\,Mpc^{-1}} = 0.65$) | dimensionless |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — WFPC2 F814W imaging of six $0.75 \le z \le 1.25$ clusters (13 pointings) and the Cl 0024+1654 field mosaic (39 pointings).[^raw]
- [Canada-France-Hawaii Telescope (CFHT) / CFH12k](../entities/cfht.md) — Panoramic ground-based $BVRI$ optical imaging of the Cl 0024 field.[^raw]
- **Hale 200-inch Telescope / WIRC** (`entities/hale-wirc`, candidate) — Wide-field $3 \times 3$ mosaic near-infrared $J$- and $K_S$-band imaging of the Cl 0024 field.[^raw]
- [2MASS](../entities/2mass.md) — Point-source and extended-source catalogs used to verify $J$- and $K$-band absolute photometric calibration to 10%.[^raw]
- [SExtractor](../entities/sextractor.md) — Source detection and `MAG_AUTO` $I_{814}$-band photometry on WFPC2 frames.[^raw]
- [IRAF](../entities/iraf.md) — Space-based WFPC2 image reduction (`wfixup`, `wmosaic`, `imalign`, `imcombine`, `cosmicrays`).[^raw]
- **HYPERZ** (`entities/hyperz`, candidate) — Spectral template fitting for photometric redshift estimation in the Cl 0024 field.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based F814W imaging for galaxy morphology and cluster density measurements.[^raw]
- [2MASS](../entities/2mass.md) — NIR photometric calibration reference for WIRC $J$- and $K$-band mosaics.[^raw]
- [SExtractor](../entities/sextractor.md) — Photometric catalog extraction in cluster WFPC2 frames.[^raw]
- [Canada-France-Hawaii Telescope (CFHT) / CFH12k](../entities/cfht.md) — Ground-based $BVRI$ imaging facility and camera.[^raw]
- **Hale 200-inch Telescope / WIRC** (`entities/hale-wirc`, candidate) — Ground-based $J/K$ imaging facility and camera.[^raw]
- [IRAF](../entities/iraf.md) — Astronomical data reduction software package.[^raw]
- **HYPERZ** (`entities/hyperz`, candidate) — Photometric redshift template-fitting code.[^raw]

## Concepts Covered
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Primary focus: measurement of $f_{\rm E+S0}(\Sigma)$ at $z = 1$ and its cosmic evolution from $z = 1$ to $z = 0$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used to select the $0.75 \le z \le 1.25$ field galaxy sample from $BVRIJK$ photometry in the Cl 0024 field ($\sigma_z = 0.1$).[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Discussed via environmental transformation of infalling gas-rich spiral galaxies into gas-poor lenticulars.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Included in open-box Model F/G ("cannibalism" of 5% of ellipticals merging to form a BCG).[^raw]
- [Stellar Mass and Luminosity Functions](../concepts/stellar-mass-function.md) — Used via $B$- and $R$-band luminosity function evolution to set the $z=1$ selection threshold $M_V \le M_V^\star + 1 = -21.2$.[^raw]

## Limitations & Caveats
- **Photometric Redshift Reliance in the Field:** Lacking large-scale $z=1$ spectroscopic surveys over the HST mosaic, field galaxy selection relies on $BVRIJK$ photometric redshifts with rms scatter $\sigma_z = 0.1$.[^raw]
- **E vs. S0 Degeneracy at $z \simeq 1$:** Visually distinguishing elliptical and lenticular morphologies becomes increasingly difficult at $z \simeq 1$, requiring resolved dynamical studies to separate rotationally supported S0s from dynamically hot ellipticals.[^raw]
- **Luminosity Evolution Uncertainty:** Adopting 1 mag of $M_V^\star$ evolution between $z = 1$ and $z = 0$ by interpolating $B$- and $R$-band luminosity functions carries systematic uncertainty.[^raw]
- **Rest-Frame $V$ Conversion and Field Subtraction:** Converting $I_{814}$ magnitudes to rest-frame $M_V$ in cluster frames introduces $\lesssim 0.1\,{\rm mag}$ uncertainty, and line-of-sight field contamination is corrected statistically using $I$-band number counts rather than individual redshifts.[^raw]
- **Assumed Cosmology:** Distances and physical densities assume $h = 0.65$, $\Omega_{\rm M} = 0.3$, and $\Omega_\Lambda = 0.7$ ($1'' \equiv 8.63\,{\rm kpc}$ at $z=1$).[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Smith, Graham P. (2005). "Evolution since z = 1 of the Morphology-Density Relation for Galaxies." 2005ApJ...620...78S.
