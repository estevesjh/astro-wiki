---
type: Source
title: "Cosmological Constraints from Galaxy Clustering and the Mass-to-number Ratio of Galaxy Clusters"
description: "Combines SDSS DR7 projected galaxy clustering with weak-lensing-calibrated maxBCG cluster mass-to-number ratios within an HOD framework to constrain Omega_m and sigma_8 independently of cluster abundances."
tags: ["cluster-cosmology", "halo-occupation-distribution", "weak-lensing"]
aliases: ["2012ApJ...745...16T", "1104.1635"]
bibcode: "2012ApJ...745...16T"
arxiv: "1104.1635"
doi: "10.1088/0004-637X/745/1/16"
year: 2012
first_author: "Tinker, Jeremy L."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012ApJ...745...16T"
sources:
  - id: "raw"
    resource: "../../raw/2012ApJ...745...16T"
    title: "Cosmological Constraints from Galaxy Clustering and the Mass-to-number Ratio of Galaxy Clusters"
    author: "human:tinker"
    last_modified: "2012-01-01T00:00:00Z"
---

# Tinker (2012): Cosmological Constraints from Galaxy Clustering and the Mass-to-number Ratio of Galaxy Clusters

## Summary

Tinker (2012) constrains the matter density parameter $\Omega_m$ and clustering amplitude $\sigma_8$ by combining two complementary measurements from the Sloan Digital Sky Survey (SDSS): the projected galaxy two-point correlation function $w_p(r_p)$ from Data Release 7 (DR7) and the mass-to-galaxy-number ratio $M/N$ of galaxy clusters in the maxBCG catalog.[^raw] Within the Halo Occupation Distribution (HOD) framework, models tuned to match the same galaxy two-point clustering predict distinct satellite galaxy counts $N$ in massive halos as $\Omega_m$ or $\sigma_8$ varies, breaking the degeneracy between galaxy bias and cosmology without relying on cluster abundance information.[^raw]

Cluster masses for maxBCG systems ($N_{200} \ge 9$ across $0.1 \le z \le 0.3$) are calibrated via stacked weak gravitational lensing measurements from Sheldon et al. (2009), while satellite counts $N$ are measured by stacking galaxies brighter than three volume-limited luminosity thresholds ($^{0.1}M_r < -19.5, -20.5, -21.0$) with random-pointing background subtraction.[^raw] The analysis incorporates theoretical and observational systematics—including weak-lensing mass bias, cluster miscentering, halo mass function and halo bias uncertainties, scale-dependent bias, and redshift evolution of the HOD—demonstrating that $M/N$ provides competitive cosmological constraints that are insensitive to halo mass function and mass-richness scatter uncertainties.[^raw]

## Key Claims & Measurements

- **Cosmological constraints from $w_p(r_p) + M/N$ alone:** $\Omega_m^{0.5}\sigma_8 = 0.465 \pm 0.026$, with marginalized $1\sigma$ constraints of $\Omega_m = 0.29 \pm 0.03$ and $\sigma_8 = 0.85 \pm 0.06$.[^raw]
- **Combined constraints with CMB data:** $\Omega_m = 0.290 \pm 0.016$ and $\sigma_8 = 0.826 \pm 0.020$ ($1\sigma$).[^raw]
- **SDSS DR7 clustering sample:** Measured over $7300\ \mathrm{deg}^2$ across three volume-limited samples ($^{0.1}M_r < -19.5$, $-20.5$, and $-21.0$), restricted to $r_p < 3\,h^{-1}\mathrm{Mpc}$ with $\pi_{\rm max} = 40\,h^{-1}\mathrm{Mpc}$ and covariance estimated from 104 jackknife subsamples.[^raw]
- **maxBCG cluster sample:** Drawn from $6325\ \mathrm{deg}^2$ of SDSS imaging over $0.1 \le z \le 0.3$, restricted to richness $N_{200} \ge 9$ in 6 richness bins.[^raw]
- **Weak-lensing mass bias and miscentering:** Stacked weak-lensing masses from Sheldon et al. (2009) are estimated to be biased low by $18 \pm 6\%$, and BCG miscentering occurs in $\sim 10\%$ of maxBCG clusters (increasing monotonically toward lower richness), though $M/N$ is less sensitive to miscentering than cluster abundances because mass and galaxy occupation shift in similar directions.[^raw]
- **Dominant systematics:** Constraints are most sensitive to the amplitude of the dark matter halo bias function and potential redshift evolution of the HOD between the SDSS Main sample ($z \sim 0.1$) and the maxBCG cluster sample ($z \sim 0.25$); semi-analytic modeling indicates a $5\text{--}10\%$ variation in $\langle N \rangle_M$ across this baseline, leading to an adopted $10\%$ HOD evolution uncertainty and a $15\%$ uncertainty on the deviation of scale-dependent halo bias.[^raw]
- **Systematics insensitivity:** Derived constraints are insensitive to current theoretical uncertainties in the halo mass function and to uncertainties in the cluster mass-richness relation and its scatter.[^raw]

## Key Equations & Formalism

- **Projected two-point galaxy autocorrelation function:**
  $$w_p(r_p) = 2\int_0^{\pi_{\rm max}}\xi(r_p, \pi)\,d\pi$$
  where $r_p$ is the projected galaxy separation, $\pi$ is the line-of-sight separation, $\xi(r_p, \pi)$ is the 2D redshift-space correlation function, and $\pi_{\rm max} = 40\,h^{-1}\mathrm{Mpc}$.[^raw]

- **Jackknife covariance matrix for $w_p(r_p)$:**
  $$\sigma^2_{ij} = \frac{N-1}{N}\sum_{l=1}^N\left(w_{p,i}^l-\bar{w}_p\right)\left(w_{p,j}^l-\bar{w}_p\right)$$
  where $i, j$ index $r_p$ bins, $l$ indexes the $N = 104$ equal-area sky subsamples, and $\bar{w}_p$ is the mean across subsamples.[^raw]

- **Modified scale-dependent halo bias (for spherical overdensity halos):**
  $$b^2(M,r)= \begin{cases} b^2(M)\, \dfrac{[1+1.17\,\xi_m(r)]^{1.49}}{[1+0.69\,\xi_m(r)]^{2.09}} & \text{if } r \ge 2R_{\rm halo} \\ b^2(M)\, \dfrac{[1+1.17\,\xi_m(2R_{\rm halo})]^{1.49}}{[1+0.69\,\xi_m(2R_{\rm halo})]^{2.09}} & \text{if } r < 2R_{\rm halo} \end{cases}$$
  where $b(M)$ is the large-scale halo bias, $\xi_m(r)$ is the nonlinear matter correlation function, and $R_{\rm halo}$ is the halo virial radius (with $b(M,r)=0$ enforced inside $r < R_{\rm halo}$ via halo exclusion).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_m$ | Mean matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $w_p(r_p)$ | Projected two-point galaxy correlation function | $h^{-1}\mathrm{Mpc}$ |
| $r_p, \pi$ | Projected and line-of-sight pair separations | $h^{-1}\mathrm{Mpc}$ |
| $M/N$ | Cluster mass-to-satellite-galaxy-number ratio | $h^{-1} M_\odot$ |
| $P(N \mid M)$ | Halo occupation probability distribution | dimensionless |
| $\langle N \rangle_M$ | Mean galaxy occupation at halo mass $M$ | dimensionless |
| $N_{200}$ | maxBCG optical richness estimator | dimensionless |
| $R_{200c}$ | Spherical overdensity radius at $200\rho_{\rm crit}$ | $h^{-1}\mathrm{Mpc}$ |
| $\Delta\Sigma$ | Stacked weak-lensing projected surface mass density contrast | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $b(M, r)$ | Scale-dependent dark matter halo bias | dimensionless |
| $\xi_m(r)$ | Nonlinear matter two-point correlation function | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 Main galaxy sample ($7300\ \mathrm{deg}^2$) for $w_p(r_p)$ and DR4-era imaging ($6325\ \mathrm{deg}^2$) for maxBCG cluster and weak-lensing measurements.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster catalog ($N_{200} \ge 9$, $0.1 \le z \le 0.3$) providing cluster targets binned by richness.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Hosts the Bower et al. (2006) semi-analytic galaxy formation model used to quantify HOD evolution between $z = 0.25$ and $z = 0.1$.[^raw]
- **L1000W and H384 N-body simulations** — High-resolution spherical-overdensity halo catalogs ($384\,h^{-1}\mathrm{Mpc}$ box with $1024^3$ particles for H384) used to calibrate scale-dependent halo bias and test the $w_p + M/N$ pipeline on mock galaxies.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary spectroscopic and imaging survey providing $w_p(r_p)$ and maxBCG clusters.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optically selected cluster catalog used for $M/N$ measurements.[^raw]
- [WMAP](../entities/wmap.md) — CMB anisotropy measurements compared and combined with clustering and $M/N$ constraints.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Earlier galaxy redshift survey used in prior $M/L$ + clustering studies.[^raw]
- [BOSS](../entities/boss.md) — Near-future spectroscopic survey noted for extending $M/N$ with higher-density luminous red galaxies.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Future wide-field photometric survey highlighted for $z \gtrsim 1$ cluster $M/N$ and weak-lensing cosmology.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Future photometric survey cited for optical cluster and weak-lensing applications.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep photometric survey noted for extending $M/N$ to high redshift.[^raw]
- [Millennium Simulation](../entities/millennium.md) — N-body simulation underlying the Bower et al. (2006) semi-analytic HOD evolution check.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_m$ and $\sigma_8$ from cluster $M/N$ combined with galaxy clustering.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — $P(N \mid M)$ modeling linking $w_p(r_p)$ and cluster satellite counts $N$.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked $\Delta\Sigma$ measurements used to calibrate mean cluster masses per richness bin.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Spherical-overdensity halo abundance relation included in the theoretical model and systematic error budget.[^raw]
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo clustering formalism with halo exclusion and scale-dependent bias.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling and scatter between maxBCG $N_{200}$ and halo mass $M$.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — BCG offset from the true halo potential minimum biasing weak-lensing masses low.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight contamination motivating the $N_{200} \ge 9$ cut and random-pointing subtraction.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift uncertainties impacting weak-lensing mass calibration.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Line-of-sight velocity anisotropies motivating the $r_p < 3\,h^{-1}\mathrm{Mpc}$ scale cut.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — 104-region jackknife covariance matrix for $w_p(r_p)$.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Complementary sensitivity of $M/N$ (growth) versus cluster counts (growth + volume) to dark energy and modified gravity.[^raw]

## Limitations & Caveats

- **Redshift baseline mismatch:** The SDSS DR7 Main galaxy clustering sample is centered at $z \sim 0.1$, whereas the maxBCG cluster sample spans $0.1 \le z \le 0.3$ ($z \sim 0.25$), requiring luminosity-function evolution corrections and an assumed $10\%$ systematic uncertainty on HOD evolution.[^raw]
- **Halo bias sensitivity:** Cosmological constraints depend strongly on the theoretical calibration of the dark matter halo bias amplitude and scale-dependent bias at quasi-linear scales ($15\%$ systematic error adopted on scale-dependent bias deviations).[^raw]
- **Small-scale restriction:** Clustering fits are restricted to $r_p < 3\,h^{-1}\mathrm{Mpc}$ to avoid residual redshift-space distortions from $\pi_{\rm max} = 40\,h^{-1}\mathrm{Mpc}$ and inaccuracies in the Smith et al. (2003) nonlinear matter correlation function.[^raw]
- **Weak-lensing calibration systematics:** Cluster masses depend on external corrections for the $18 \pm 6\%$ low bias in Sheldon et al. (2009) weak-lensing masses arising from BCG miscentering and background photometric redshift errors.[^raw]

## Key Figures

- `b06_hodevo.eps` — Evolution of the HOD $\langle N \rangle_M$ between $z = 0.25$, $z = 0.1$, and $z = 0$ in the Bower et al. (2006) semi-analytic model across the three number-density thresholds ($^{0.1}M_r < -21$, $-20.5$, and $-19.5$), showing $5\text{--}10\%$ variation at cluster masses.[^raw]

[^raw]: Tinker, Jeremy L. (2012). "Cosmological Constraints from Galaxy Clustering and the Mass-to-number Ratio of Galaxy Clusters." 2012ApJ...745...16T.
