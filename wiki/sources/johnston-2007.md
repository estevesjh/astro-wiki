---
type: Source
title: "Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation"
description: "Models stacked SDSS maxBCG weak-lensing shear profiles across 130,000 clusters—accounting for BCG miscentering, non-linear shear, central galaxy, and 2-halo terms—to calibrate the cluster mass–richness and mass–luminosity relations to ~13% precision."
tags: ["weak-lensing", "mass-richness-relation", "miscentering", "author-selection"]
author_selection: true
aliases: ["Johnston2007", "2007arXiv0709.1159J", "0709.1159"]
bibcode: "2007arXiv0709.1159J"
arxiv: "0709.1159"
doi: "10.48550/arXiv.0709.1159"
year: 2007
first_author: "Johnston, David E."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:12:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007arXiv0709.1159J"
sources:
  - id: "raw"
    resource: "../../raw/2007arXiv0709.1159J"
    title: "Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation"
    author: "human:johnston"
    last_modified: "2007-01-01T00:00:00Z"
---

# Johnston (2007): Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation

## Summary

This paper interprets and models the statistical cross-correlation weak-lensing measurements around $\sim 130{,}000$ galaxy groups and clusters in the Sloan Digital Sky Survey (SDSS) maxBCG catalog, originally presented in Sheldon et al. (2007, Paper I).[^raw] Using non-parametric Abel-type inversions of the stacked 2D tangential shear profiles $\Delta\Sigma(R)$ out to $R_{\max} = 30\,h^{-1}\,\mathrm{Mpc}$, the authors reconstruct the mean 3D cluster mass density $\Delta\rho(r)$ and aperture mass $M(R)$ profiles in 12 bins of optical richness $N_{200}$ and 16 bins of $i$-band luminosity $L_{200}$.[^raw] Because the mean stacked profile is proportional to the cluster–mass two-point correlation function $\xi_{cm}(r)$, it is statistically spherically symmetric under large-scale homogeneity and isotropy, avoiding the line-of-sight projection noise that limits individual cluster lensing mass estimates.[^raw]

To extract physical dark matter halo properties from the stacked profiles, the authors develop a parameterized forward model incorporating four key components: the brightest cluster galaxy (BCG), an NFW cluster dark matter halo, neighboring halos (2-halo term), and systematic corrections for non-linear shear and cluster miscentering—accounting for the fact that cluster halos are not always centered on their BCGs.[^raw] Fitting this model yields the mean virial mass $M_{200}$ as a function of $N_{200}$ and $L_{200}$ over two orders of magnitude in mass, as well as mass-dependent halo concentration and halo bias relations that agree with $\Lambda$CDM $N$-body simulation predictions and with dynamical velocity-dispersion masses from the same sample.[^raw]

## Key Claims & Measurements

- **Sample & Binning:** The analysis models stacked $\Delta\Sigma(R)$ profiles around $\sim 130{,}000$ SDSS maxBCG groups and clusters divided into 12 $N_{200}$ richness bins (spanning $N_{200} = 3$ with 58,788 clusters up to $N_{200} = 71$–$220$ with 47 clusters) and 16 $i$-band luminosity bins $L_{200}$ (spanning $5$–$450 \times 10^{10}\,h^{-2}\,L_{\odot}$).[^raw]
- **Mass–Richness & Mass–Luminosity Precision:** Mean cluster virial mass $M_{200}$ at fixed optical richness $N_{200}$ or luminosity $L_{200}$ is calibrated over two orders of magnitude in cluster mass with a total precision of $\sim 13\%$, including both statistical and systematic errors.[^raw]
- **Optical Aperture vs. Lensing $r_{200}$:** The galaxy-based aperture $r_{200}^{\mathrm{gals}} = 0.156\,N_{\mathrm{gal}}^{0.6}\,h^{-1}\,\mathrm{Mpc}$ used to define $N_{200}$ and $L_{200}$ approximates the lensing-determined $r_{200}$ to within about $5\%$.[^raw]
- **Radial Coverage & Fiducial Cosmology:** Profiles are measured in physical units out to $R_{\max} = 30\,h^{-1}\,\mathrm{Mpc}$ assuming a flat $\Lambda$CDM cosmology with $\Omega_m = 0.27$, $\Omega_b = 0.045$, $h = 0.71$ (for the linear power spectrum), and $n_s = 0.95$.[^raw]
- **Halo Concentration & Bias:** Lensing-inferred halo concentration and halo bias as functions of $M_{200}$ agree well with $\Lambda$CDM $N$-body simulation predictions (with $M_{200c}$ converted to $M_{180b}$ at $z = 0.25$ via $D_{180b}/D_{200c} = 0.377$ for bias comparisons).[^raw]
- **Comparison with Dynamical Masses:** Lensing $M_{200}$ estimates agree closely with stacked velocity-dispersion mass estimates on the same maxBCG sample (Becker et al.); applying Becker et al.'s $25\%$ mock correction to the dynamical masses would imply a positive velocity bias $b_v \simeq 1.1$, consistent with $b_v \approx 1$ within current systematic uncertainties.[^raw]

## Key Equations & Formalism

- **Excess Surface Mass Density & Tangential Shear:**
  $$\gamma(R) = \frac{\Delta\Sigma(R)}{\Sigma_{\mathrm{crit}}} \equiv \frac{\overline{\Sigma}(<R) - \overline{\Sigma}(R)}{\Sigma_{\mathrm{crit}}}, \qquad \Sigma_{\mathrm{crit}} \equiv \frac{c^2}{4\pi G}\,\frac{D_S}{D_L D_{LS}}$$
  where $\overline{\Sigma}(<R)$ is the mean projected mass density inside radius $R$, $\overline{\Sigma}(R)$ is the azimuthal average in a thin annulus at $R$, and $D_S, D_L, D_{LS}$ are the angular diameter distances to the source, to the lens, and between lens and source.[^raw]
- **Non-Parametric 3D Density Inversion:**
  $$\Delta\rho(r) = \frac{1}{\pi}\int_r^{\infty} dR\,\frac{-\Sigma^{\prime}(R)}{\sqrt{R^2 - r^2}}, \qquad -\Sigma^{\prime}(R) = \Delta\Sigma^{\prime}(R) + \frac{2\Delta\Sigma(R)}{R}$$
  which relates the mean 3D excess density $\Delta\rho(r) = \bar{\rho}\,\xi_{cm}(r)$ to radial derivatives of the stacked $\Delta\Sigma(R)$ profile.[^raw]
- **Non-Parametric 3D Aperture Mass Inversion:**
  $$M(R) = \pi R^2 \Delta\Sigma(R) + 2\pi \int_R^{\infty} dr\,r\,\Delta\rho(r)\left[\frac{R^2}{\sqrt{r^2 - R^2}} - 2\left(r - \sqrt{r^2 - R^2}\right)\right]$$
  which recovers the enclosed 3D mass profile $M(R)$ from $\Delta\Sigma(R)$ and $\Delta\rho(r)$ (truncated at $R_{\max} = 30\,h^{-1}\,\mathrm{Mpc}$ in practice).[^raw]
- **NFW Profile & Virial Mass Definition:**
  $$\rho(r) = \frac{\rho_s}{(r/r_s)(1 + r/r_s)^2}, \qquad M_a = M(r_a) = \frac{4\pi}{3}\,r_a^3\,\Delta_a\,\rho_a$$
  where $c_a = r_a / r_s$ is the concentration parameter and $D_a \equiv \Delta_a \rho_a$ specifies the overdensity convention (e.g., $200\rho_{\mathrm{crit}}(z)$ or $180\bar{\rho}(z)$).[^raw]
- **Mass-Definition Conversion ($D_{180b}$ to $D_{200c}$):**
  $$\frac{D_{180b}}{D_{200c}} = \frac{9}{10}\,\Omega_m(z) = \frac{9}{10}\,\frac{\Omega_m(1+z)^3}{\Omega_m(1+z)^3 + (1-\Omega_m)}$$
  used to convert lensing $M_{200c}$ masses to $M_{180b}$ for universal halo bias comparisons.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Stacked excess surface mass density, $\overline{\Sigma}(<R) - \overline{\Sigma}(R)$ | $h\,M_{\odot}\,\mathrm{pc}^{-2}$ (physical $R$ in $h^{-1}\,\mathrm{Mpc}$) |
| $\gamma(R)$ | Azimuthally averaged tangential shear | dimensionless |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for lensing | $h\,M_{\odot}\,\mathrm{pc}^{-2}$ |
| $N_{200}$ | Optical richness (red-sequence galaxies $>0.4L_*$ within $r_{200}^{\mathrm{gals}}$) | dimensionless |
| $L_{200}$ | Total $i$-band cluster galaxy luminosity within $r_{200}^{\mathrm{gals}}$ | $10^{10}\,h^{-2}\,L_{\odot}$ |
| $r_{200}^{\mathrm{gals}}$ | Galaxy-defined cluster radius, $0.156\,N_{\mathrm{gal}}^{0.6}$ | $h^{-1}\,\mathrm{Mpc}$ (physical) |
| $\Delta\rho(r)$ | Mean 3D excess mass density, $\bar{\rho}\,\xi_{cm}(r)$ | $h^2\,M_{\odot}\,\mathrm{Mpc}^{-3}$ |
| $\xi_{cm}(r)$ | Cluster–mass two-point cross-correlation function | dimensionless |
| $M_{200}$ | Virial halo mass within $r_{200}$ ($D_{200c} = 200\rho_{\mathrm{crit}}$) | $h^{-1}\,M_{\odot}$ |
| $c_a$ | NFW concentration parameter, $r_a / r_s$ | dimensionless |
| $\Sigma_{\mathrm{mis}}(R)$ | Azimuthally averaged miscentered projected mass density | $h\,M_{\odot}\,\mathrm{pc}^{-2}$ |
| $p_c$ / $f_{\mathrm{cen}}$ | Fraction of clusters centered on the BCG | dimensionless |
| $R_s$ / $\sigma_{\mathrm{mis}}$ | Rayleigh miscentering offset scale | $h^{-1}\,\mathrm{Mpc}$ |
| $b_v$ | Galaxy-to-dark-matter velocity bias, $\sigma_v / \sigma_{\mathrm{DM}}$ | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Imaging and source/lens catalogs for $\sim 130{,}000$ clusters and background shear measurements.[^raw]
- [maxBCG](../entities/maxbcg.md) — Red-sequence optical cluster catalog providing BCG positions, $N_{200}$, and $L_{200}$ bins.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary survey providing the cluster and weak-lensing shear data.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster finder and catalog analyzed in this work.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited as a future wide-area optical survey where these stacked lensing methods will apply.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a next-generation optical survey for percent-level stacked cluster mass calibration.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Mentioned in context of X-ray hydrostatic equilibrium mass measurements.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Mentioned in context of complex X-ray temperature/luminosity structure in merging clusters.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Mentioned as an upcoming Sunyaev–Zel'dovich cluster survey.[^raw]

## Concepts Covered

- [Stacked Cluster Weak Lensing (ΔΣ)](../concepts/weak-lensing-deltasigma.md) — Core observable modeled across 12 $N_{200}$ and 16 $L_{200}$ bins and inverted to 3D $\Delta\rho(r)$ and $M(R)$.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Introduces the canonical miscentering convolution formalism ($\Sigma_{\mathrm{mis}}(R)$, centered fraction $p_c / f_{\mathrm{cen}}$, offset scale $R_s / \sigma_{\mathrm{mis}}$) for BCG offsets.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Calibrates $M_{200}(N_{200})$ and $M_{200}(L_{200})$ to $\sim 13\%$ precision over two orders of magnitude in mass.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Examines optical richness $N_{200}$ and luminosity $L_{200}$ defined within $r_{200}^{\mathrm{gals}}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Decomposes $\Delta\Sigma(R)$ into central BCG, NFW 1-halo, and 2-halo neighboring-structure terms.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Discussed as the primary cosmological application of the calibrated $P(O|M;z)$ relation.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates stacked lensing mass calibration for constraining $\sigma_8$, $\Omega_m$, and dark energy growth of structure.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Contrasts statistical cross-correlation lensing (insensitive to uncorrelated line-of-sight mass) with individual-cluster lensing.[^raw]

## Limitations & Caveats

- Non-parametric 3D density and mass inversions must be truncated at the maximum measurement radius ($R_{\max} = 30\,h^{-1}\,\mathrm{Mpc}$), introducing an uncertainty analogous to the mass-sheet degeneracy.[^raw]
- Inverted 3D profiles cannot be interpreted directly as single NFW halo profiles without forward-modeling BCG miscentering, non-linear shear, central BCG mass, and 2-halo neighboring structure.[^raw]
- Comparison with dynamical velocity-dispersion masses remains subject to systematic uncertainties in galaxy velocity bias $b_v$ and the $25\%$ bias noted in mock maxBCG dynamical estimators.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Johnston, David E. (2007). "Cross-correlation Weak Lensing of SDSS galaxy Clusters II: Cluster Density Profiles and the Mass--Richness Relation." 2007arXiv0709.1159J.
