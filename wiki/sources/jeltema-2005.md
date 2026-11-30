---
type: Source
title: "The Evolution of Structure in X-Ray Clusters of Galaxies"
description: "Quantifies the redshift evolution of X-ray cluster substructure out to z = 0.89 using multipole power ratios on 40 archival Chandra clusters, finding significantly higher P_3/P_0 and P_4/P_0 at z > 0.5."
tags: ["cluster-morphology", "x-ray-clusters", "substructure", "author-selection"]
author_selection: true
aliases: ["Jeltema2005", "2005ApJ...624..606J", "astro-ph/0501360"]
bibcode: "2005ApJ...624..606J"
arxiv: "astro-ph/0501360"
doi: "10.48550/arXiv.astro-ph/0501360"
year: 2005
first_author: "Jeltema, Tesla E."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:12:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005ApJ...624..606J"
sources:
  - id: "raw"
    resource: "../../raw/2005ApJ...624..606J"
    title: "The Evolution of Structure in X-Ray Clusters of Galaxies"
    author: "human:jeltema"
    last_modified: "2005-01-01T00:00:00Z"
---

# Jeltema (2005): The Evolution of Structure in X-Ray Clusters of Galaxies

## Summary

Jeltema et al. (2005) measure the evolution of galaxy cluster morphology with redshift using 40 X-ray selected, luminous clusters ($0.11 \le z \le 0.89$) from the [Chandra](../entities/chandra.md) archive.[^raw] Cluster substructure is quantified in the 0.3–7.0 keV band within a physical aperture of radius $R = 0.5\text{ Mpc}$ centered on the X-ray emission centroid using the multipole power ratio method of Buote & Tsai (1995, 1996), specifically $P_2/P_0$, $P_3/P_0$, and $P_4/P_0$ (with $P_1 = 0$ by centering on the centroid).[^raw]

Splitting the sample at $z = 0.5$ into 14 high-redshift clusters ($\langle z \rangle = 0.71$) and 26 low-redshift clusters ($\langle z \rangle = 0.24$), the authors find that high-redshift clusters exhibit significantly higher average third- and fourth-order power ratios ($P_3/P_0$ and $P_4/P_0$) than low-redshift clusters, consistent qualitatively with hierarchical structure formation.[^raw] Of these statistics, $P_3/P_0$ is the most unambiguous indicator of asymmetric substructure; after analytically subtracting Poisson background and source noise, a linear fit of $P_3/P_0$ against redshift yields a positive slope at greater than 99% confidence.[^raw]

## Key Claims & Measurements

- **Sample composition:** 40 X-ray selected clusters spanning $0.11 \le z \le 0.89$, reduced from an initial ~50-cluster selection after excluding observations with high soft X-ray background or background flares.[^raw]
- **Subsample properties:** The high-redshift subsample ($z > 0.5$) contains 14 clusters with $\langle z \rangle = 0.71$ and average 0.3–7.0 keV luminosity $7.4 \times 10^{44}\text{ erg s}^{-1}$ within $R = 0.5\text{ Mpc}$; the low-redshift subsample ($z < 0.5$) contains 26 clusters with $\langle z \rangle = 0.24$ and average luminosity $9.1 \times 10^{44}\text{ erg s}^{-1}$.[^raw]
- **Luminosity range:** Measured *Chandra* 0.3–7.0 keV luminosities within $0.5\text{ Mpc}$ span $2.0 \times 10^{44}\text{ erg s}^{-1}$ to $2.3 \times 10^{45}\text{ erg s}^{-1}$ (assuming $H_0 = 70\,h_{70}\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_m = 0.3$, $\Lambda = 0.7$).[^raw]
- **Substructure evolution ($z > 0.5$ vs. $z < 0.5$):** Clusters at $z > 0.5$ have significantly higher average $P_3/P_0$ and $P_4/P_0$ than clusters at $z < 0.5$, and the $P_3/P_0$ difference remains significant after accounting for noise and systematics.[^raw]
- **Redshift trend in $P_3/P_0$:** After noise correction, a linear fit to $P_3/P_0$ versus redshift gives a slope greater than zero at better than 99% confidence.[^raw]

## Key Equations & Formalism

- **Two-dimensional gravitational potential multipole expansion:**
  $$\Psi(R,\phi) = -2Ga_0\ln\left(\frac{1}{R}\right) - 2G\sum_{m=1}^{\infty} \frac{1}{m R^m}\left(a_m\cos m\phi + b_m\sin m\phi\right)$$
  where $\Psi(R,\phi)$ is the 2D potential, $G$ is the gravitational constant, $(R, \phi)$ are polar coordinates, and $a_m, b_m$ are the multipole moments.[^raw]
- **Multipole moments of the surface brightness:**
  $$a_m(R) = \int_{R^{\prime}\le R} \Sigma(\vec{x}^{\prime}) \left(R^{\prime}\right)^m \cos m\phi^{\prime}\, d^2x^{\prime}, \qquad b_m(R) = \int_{R^{\prime}\le R} \Sigma(\vec{x}^{\prime}) \left(R^{\prime}\right)^m \sin m\phi^{\prime}\, d^2x^{\prime}$$
  where $\Sigma(\vec{x}^{\prime})$ is the projected surface mass density, replaced in X-ray analyses by the X-ray surface brightness (proportional to gas density squared) within circular aperture radius $R$.[^raw]
- **Multipole powers and flux normalization:**
  $$P_0 = \left[a_0 \ln(R)\right]^2, \qquad P_m = \frac{1}{2m^2 R^{2m}}\left(a_m^2 + b_m^2\right)$$
  where $P_m(R) = \frac{1}{2\pi}\int_0^{2\pi} \Psi_m(R,\phi)^2\,d\phi$ (ignoring factors of $2G$), and $P_m/P_0$ normalizes out the total cluster flux; $P_1 = 0$ when centered on the emission centroid.[^raw]
- **Poisson noise bias in squared multipole moments:**
  $$\langle a_m^2 \rangle = \sum_{i,j=1}^{n} C_i C_j \left(R_i^{\prime}\right)^m \left(R_j^{\prime}\right)^m \cos m\phi_i \cos m\phi_j + \sum_{i=1}^{n} \left(C_i + B_i + \frac{B_i}{A}\right)\left(R_i^{\prime}\right)^{2m} \cos^2 m\phi_i$$
  where $C_i$ and $B_i$ are the true cluster and background surface brightnesses in pixel $i$ (summed over $n$ pixels inside radius $R$), and $A$ is the exposure normalization between the cluster image and the background image (with an analogous expression for $\langle b_m^2 \rangle$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_m / P_0$ | Normalized $m$-th order multipole power ratio | dimensionless; $P_1 = 0$ at centroid |
| $P_2 / P_0$ | Quadrupole power ratio (ellipticity / equal-mass double) | dimensionless |
| $P_3 / P_0$ | Octupole power ratio (asymmetric substructure indicator) | dimensionless |
| $P_4 / P_0$ | Hexadecapole power ratio (smaller-scale structure) | dimensionless |
| $a_m, b_m$ | Cosine and sine multipole moments inside aperture $R$ | surface-brightness $\times\text{ Mpc}^{m+2}$ |
| $R$ | Circular aperture radius centered on emission centroid | $0.5\text{ Mpc}$ (physical) |
| $\Sigma(\vec{x}^{\prime})$ | Projected surface mass density (proxied by X-ray surface brightness) | projected density / flux per area |
| $\Psi(R,\phi)$ | Two-dimensional gravitational potential | $\text{km}^2\text{ s}^{-2}$ (factors of $2G$ dropped in $P_m$) |
| $C_i, B_i$ | True cluster and background surface brightness in pixel $i$ | counts / surface brightness |
| $A$ | Exposure normalization factor between cluster and background images | dimensionless |
| $L_X$ | X-ray cluster luminosity (0.3–7.0 keV within $0.5\text{ Mpc}$) | $\text{erg s}^{-1}$ |

## Data, Mocks & Tools Used

- [Chandra](../entities/chandra.md) — Archival ACIS-I and ACIS-S imaging in the 0.3–7.0 keV band for 40 luminous clusters ($0.11 \le z \le 0.89$).[^raw]
- [CIAO](../entities/ciao.md) — Used for standard event filtering, `lc_clean` flare removal, `wavdetect` point-source detection, `dmfilth` source filling, and `csmooth` image visualization.[^raw]
- **Raymond-Smith thermal plasma model** (`entities/raymond-smith`, candidate) — Used with $N_H = 3 \times 10^{20}\text{ atoms cm}^{-2}$, $kT = 5\text{ keV}$, and $0.3\,Z_\odot$ abundance to weight exposure maps and estimate 0.3–7.0 keV luminosities.[^raw]

## Entities Mentioned

- [Chandra](../entities/chandra.md) — Primary X-ray observatory providing the 40-cluster archival sample.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Cited for follow-up temperature observations of CLJ1226.9+3332 (Maughan et al. 2004).[^raw]
- [ROSAT](../entities/rosat.md) — Parent surveys (BCS, RDCS, WARPS, NEP, 160 deg$^2$) supplying target clusters and earlier low-$z$ power-ratio benchmarks.[^raw]
- **Einstein Observatory** (`entities/einstein`, candidate) — Provided the EMSS parent survey and earlier morphological classification studies (Jones & Forman 1992).[^raw]

## Concepts Covered

- **Cluster Substructure / Power Ratios** (`concepts/power-ratios`, candidate) — Quantifies dynamical state and asymmetric merging structure via multipole moments of X-ray surface brightness.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Connects the redshift evolution of cluster dynamical state to $\Omega_m$ and $\Lambda$, and notes merger-induced scatter in mass-observable proxies ($L_X$, $T_X$, $\sigma_v$).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discusses 2D projection degeneracy, noting power ratios act as a lower limit on true 3D structure and can be matched consistently in simulated projections.[^raw]
- [Miscentering](../concepts/miscentering.md) — Notes centroid variation methods and centers the power-ratio aperture on the X-ray emission centroid so $P_1 = 0$.[^raw]

## Limitations & Caveats

- **2D projection degeneracy:** Only projected two-dimensional X-ray surface brightness is observable, so individual clusters can appear more relaxed in projection than in 3D; power ratios effectively provide a lower limit on true 3D substructure.[^raw]
- **Photon noise and background contamination:** Higher-order moments ($m \ge 3$) and faint high-redshift clusters are increasingly sensitive to Poisson photon noise and background moments, requiring analytical noise subtraction and uncertainty propagation.[^raw]
- **Instrumental and calibration choices:** Charge transfer inefficiency (CTI) correction was not applied (tested on a subset with negligible flux impact in 0.3–7.0 keV), and VFAINT 5×5 background cleaning was omitted for ACIS-S and $-110^{\circ}\text{C}$ focal-plane observations lacking matching background files.[^raw]
- **Aperture and chip-gap effects:** For low-$z$ clusters, the $0.5\text{ Mpc}$ physical aperture can span multiple ACIS-I CCDs (e.g., A1914, A2034, A2218, RXJ1720.1+2638), and external structures near the aperture boundary (e.g., A2034's southern excess) can shift $P_3/P_0$ and $P_4/P_0$.[^raw]
- **Cosmological calibration pending:** Observational evolution alone requires calibration against hydrodynamic simulations (noted for future work) to place quantitative bounds on $\Omega_m$ and $\Lambda$.[^raw]

## Key Figures

- `f1.eps`, `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f6a.eps`, `f6b.eps`, `f6c.eps` — Figures present in the raw LaTeX directory (captions not included in the truncated source excerpt; Appendix C notes smoothed *Chandra* cluster images approximately $1.4\text{ Mpc}$ on a side ordered by increasing redshift).[^raw]

[^raw]: Jeltema, Tesla E. (2005). "The Evolution of Structure in X-Ray Clusters of Galaxies." 2005ApJ...624..606J.
