---
type: Source
title: "AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing"
description: "Joint cosmological and mass-richness scaling analysis of 3652 AMICO galaxy clusters in KiDS-DR3 using cluster number counts and stacked weak-lensing masses."
tags: ["cluster-cosmology", "weak-lensing", "kids-dr3", "author-selection"]
author_selection: true
aliases: ["2022A&A...659A..88L", "2012.12273"]
bibcode: "2022A&A...659A..88L"
arxiv: "2012.12273"
doi: "10.1051/0004-6361/202040194"
year: 2022
first_author: "Lesci, G. F."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022A&A...659A..88L"
sources:
  - id: "raw"
    resource: "../../raw/2022A&A...659A..88L"
    title: "AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing"
    author: "human:lesci"
    last_modified: "2022-01-01T00:00:00Z"
---

# Lesci (2022): AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing

## Summary
This paper presents a joint cosmological analysis of galaxy cluster number counts and stacked weak-lensing mass estimates using the AMICO cluster catalogue constructed from the third data release of the Kilo Degree Survey (**KiDS-DR3**). The full **AMICO KiDS-DR3** catalogue contains 7988 cluster detections with $S/N > 3.5$ over an effective area of $377\,\mathrm{deg}^2$ (from $438\,\mathrm{deg}^2$ total before masking image artifacts and secondary/tertiary halos) in $z \in [0.1, 0.8]$. Excluding $z > 0.6$ due to insufficient shear signal-to-noise ratio and imposing an intrinsic richness threshold $\lambda^* \geq 20$ to avoid severe incompleteness and impurities, the cosmological counts sample comprises 3652 clusters across three redshift bins ($z \in [0.1, 0.3]$, $[0.3, 0.45]$, and $[0.45, 0.6]$) and four logarithmically spaced bins in $\lambda^* \in [20, 137]$.[^raw]

Using the **CosmoBolognaLib** (`CBL` V5.4) framework within a flat $\Lambda$CDM cosmology with massive neutrinos ($m_\nu = 0.06\,\mathrm{eV}$), the authors simultaneously model the cluster abundance and the scaling relation between intrinsic richness $\lambda^*$ and $M_{200}$ calibrated via stacked weak lensing in 14 $(z, \lambda^*)$ bins without a $\lambda^*$ cut. Sample purity and completeness are quantified using mock catalogues, and super-survey mode fluctuations in the background matter density ($\boldsymbol{\delta}_{\rm b}$) are included in the counts likelihood alongside Tinker halo mass function correction parameters ($q, s$) and systematic uncertainties ($\sigma_{\rm sys} = 0.076$).[^raw]

The joint Bayesian MCMC analysis yields $\Omega_{\rm m} = 0.24^{+0.03}_{-0.04}$, $\sigma_8 = 0.86^{+0.07}_{-0.07}$, and $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5} = 0.78^{+0.04}_{-0.04}$. The $S_8$ constraint agrees within $1\sigma$ with [Planck](../entities/planck.md), **WMAP**, [SDSS](../entities/sdss.md)-DR8, [SPT-SZ](../entities/spt-sz.md), [DES-Y1](../entities/des-y1.md) cosmic shear, **HSC-Y1**, and **KiDS-DR4**, while remaining inconsistent with the lower $S_8 = 0.65^{+0.04}_{-0.04}$ reported by the [DES](../entities/des.md) cluster counts and weak-lensing joint analysis ([Abbott et al. 2020](../sources/abbott-2020.md)).[^raw]

## Key Claims & Measurements
- **Cluster counts sample:** 3652 galaxy clusters with $\lambda^* \geq 20$ over $377\,\mathrm{deg}^2$ in $z \in [0.1, 0.6]$, drawn from 7988 $S/N > 3.5$ detections in $z \in [0.1, 0.8]$ (from $\sim 32$ million galaxies with $r < 24$ for cluster detection and $\sim 15$ million source galaxies for shear).[^raw]
- **Baseline flat $\Lambda$CDM constraints:** $\Omega_{\rm m} = 0.24^{+0.03}_{-0.04}$, $\sigma_8 = 0.86^{+0.07}_{-0.07}$, and $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5} = 0.78^{+0.04}_{-0.04}$ (median, 16th, and 84th percentiles).[^raw]
- **Conservative $\lambda^* \geq 20$ weak-lensing check:** Restricting the weak-lensing mass bins to $\lambda^* \geq 20$ gives $\Omega_{\rm m} = 0.27^{+0.04}_{-0.05}$, $\sigma_8 = 0.83^{+0.06}_{-0.07}$, and $S_8 = 0.78^{+0.04}_{-0.04}$, consistent within $1\sigma$ with the baseline analysis.[^raw]
- **Intrinsic scatter of mass-richness relation:** $\sigma_{\rm intr,0} = 0.18^{+0.08}_{-0.10}$ and $\sigma_{\rm intr,\lambda^*} = 0.11^{+0.19}_{-0.22}$, confirming $\lambda^*$ as a reliable mass proxy and consistent within $1\sigma$ with previous weak-lensing-only results.[^raw]
- **Scaling relation consistency:** Jointly constrained scaling parameters ($\alpha, \beta, \gamma$) agree within $1\sigma$ with weak-lensing-only fits, with cluster counts tightening constraints on the richness slope $\beta$ and redshift evolution $\gamma$.[^raw]
- **External $S_8$ and $\Omega_{\rm m}$ comparisons:** $S_8$ and $\sigma_8$ agree within $1\sigma$ with **WMAP** and [Planck](../entities/planck.md), while $\Omega_{\rm m}$ agrees within $1\sigma$ with **WMAP** and shows a $2\sigma$ tension with [Planck](../entities/planck.md); $S_8$ also agrees within $1\sigma$ with [SDSS](../entities/sdss.md)-DR8, [SPT-SZ](../entities/spt-sz.md), [DES-Y1](../entities/des-y1.md) cosmic shear, **HSC-Y1**, and **KiDS-DR4**, but is inconsistent with [DES](../entities/des.md) cluster counts + weak lensing ($S_8 = 0.65^{+0.04}_{-0.04}$).[^raw]
- **Stacked weak-lensing mass range:** Mean cluster masses $\log[\bar{M}_{200}/(10^{14}\,\text{M}_\odot\,h^{-1})]$ span from $-0.73 \pm 0.07$ ($N_{\rm cl}=1246$, $\lambda^* \in [0, 15]$, $z \in [0.10, 0.30]$) to $0.68 \pm 0.07$ ($N_{\rm cl}=45$, $\lambda^* \in [60, 150]$, $z \in [0.30, 0.45]$) under a fiducial flat $\Lambda$CDM cosmology ($\Omega_{\rm m}=0.3$, $h=0.7$).[^raw]

## Key Equations & Formalism
- **Intrinsic richness ($\lambda^*$):**
  $$\lambda^*_j=\sum\limits_{i=1}^{N_{\rm gal}} P_i(j)\;\;\;\;\text{with}\;\;\;\; \begin{cases} m_i<m^*(z_j)+1.5 \\ R_i(j)<{R_{\rm max}(z_j)} \end{cases}$$
  where $P_i(j)$ is the AMICO membership probability of the $i$-th galaxy belonging to detection $j$, $m_i$ is its magnitude relative to the Schechter characteristic magnitude $m^*(z_j)$, and $R_i(j)$ is its projected distance from the cluster centre within $R_{\rm max}(z_j)$ enclosing $M_{200} = 10^{14}\,M_\odot/h$.[^raw]
- **Weak-lensing mass covariance matrix:**
  $$\boldsymbol{C}_{M,kl}=\delta_{kl}E^2_k+[\sigma_{\rm sys}/\ln(10)]^2+\delta_{kl}(\sigma_{\rm intr}/\sqrt{N_{\rm cl}})^2$$
  where $E_k$ is the statistical error on $\log\bar{M}_{\rm ob}$ in bin $k$, $\sigma_{\rm sys} = 0.076$ is the quadrature sum of systematic uncertainties (background selection, photo-$z$s, shear measurements, halo model, orientation, and projections), $\sigma_{\rm intr}$ is the intrinsic scatter, and $N_{\rm cl}$ is the number of clusters in the bin.[^raw]
- **Cluster normalisation parameter:**
  $$S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$$
  defined along the $\sigma_8$–$\Omega_{\rm m}$ degeneracy direction of cluster abundance constraints.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda^*$ | Cluster intrinsic richness from summed membership probabilities | dimensionless |
| $P_i(j)$ | AMICO probability that galaxy $i$ belongs to cluster $j$ | dimensionless |
| $M_{200}$ | Halo mass within radius enclosing 200 times critical density | $M_\odot\,h^{-1}$ |
| $\bar{M}_{200}$, $\bar{M}_{\rm ob}$ | Mean stacked weak-lensing cluster mass in a $(z, \lambda^*)$ bin | $10^{14}\,M_\odot\,h^{-1}$ |
| $R_{\rm max}(z_j)$ | Cluster radius enclosing $M_{200} = 10^{14}\,M_\odot/h$ at redshift $z_j$ | physical / comoving length |
| $m^*(z_j)$ | Characteristic Schechter magnitude in the AMICO cluster model | mag |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude on $8\,\mathrm{Mpc}/h$ scale at $z=0$ | dimensionless |
| $S_8$ | Cluster normalisation parameter $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\sigma_{\rm intr}$ | Intrinsic scatter of the mass-richness scaling relation ($\sigma_{\rm intr,0}, \sigma_{\rm intr,\lambda^*}$) | dex / log-mass |
| $\sigma_{\rm sys}$ | Total systematic uncertainty in stacked weak-lensing mass calibration ($0.076$) | $\ln M$ |
| $\boldsymbol{\delta}_{\rm b}$ | Background matter density fluctuation from super-survey modes | dimensionless |
| $\alpha, \beta, \gamma$ | Normalization, richness slope, and redshift evolution parameters of the mass-richness scaling relation | dimensionless |

## Data, Mocks & Tools Used
- [Kilo Degree Survey DR3](../entities/kids-dr3.md) — Optical $u,g,r,i$ imaging and photometric redshifts over $438\,\mathrm{deg}^2$ ($377\,\mathrm{deg}^2$ effective), providing $\sim 32$ million galaxies ($r<24$) for cluster detection and $\sim 15$ million galaxies for weak-lensing shear.[^raw]
- [AMICO](../entities/amico.md) — Linear matched optimal filter cluster finder used to construct the 7988-cluster KiDS-DR3 catalogue and membership probabilities without colour/red-sequence selection.[^raw]
- **CosmoBolognaLib** (`entities/cosmobolognalib`, candidate) — `CBL` V5.4 C++/Python library suite used to run the cosmological modelling and MCMC analysis.[^raw]
- [Planck](../entities/planck.md) — Provides TT,TE,EE+lowE+lensing Gaussian priors ($5\sigma$ widths) on $\Omega_{\rm b}$, $\tau$, and $n_{\rm s}$, baseline $m_\nu = 0.06\,\mathrm{eV}$, and external CMB comparison constraints.[^raw]

## Entities Mentioned
- [KiDS-DR3](../entities/kids-dr3.md) — Primary survey dataset for cluster counts and weak-lensing shear.[^raw]
- [AMICO](../entities/amico.md) — Cluster detection algorithm applied to KiDS-DR3 and adopted for Euclid.[^raw]
- **CosmoBolognaLib** (`entities/cosmobolognalib`, candidate) — Numerical cosmology library (`CBL` V5.4) used for the joint analysis.[^raw]
- [Planck](../entities/planck.md) — CMB experiment providing cosmological priors and $S_8$/$\Omega_{\rm m}$ comparison.[^raw]
- [WMAP](../entities/wmap.md) — Nine-year CMB constraints compared against KiDS-DR3 cluster results.[^raw]
- [DES](../entities/des.md) — External optical survey compared for cluster counts and weak lensing.[^raw]
- [DES-Y1](../entities/des-y1.md) — Cosmic shear $S_8$ comparison dataset.[^raw]
- [SDSS](../entities/sdss.md) — SDSS-DR8 cluster counts comparison dataset.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — $2500\,\mathrm{deg}^2$ SZ cluster counts comparison dataset.[^raw]
- **HSC-Y1** (`entities/hsc-y1`, candidate) — Cosmic shear $S_8$ comparison dataset.[^raw]
- **KiDS-DR4** (`entities/kids-dr4`, candidate) — Cosmic shear $S_8$ comparison dataset and future cluster-analysis upgrade ($1000\,\mathrm{deg}^2$ with VIKING near-IR).[^raw]
- [Euclid](../entities/euclid.md) — Future wide-field survey that officially adopted AMICO for cluster identification.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future survey mentioned for upcoming cluster catalogues.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Future X-ray cluster survey mentioned in introduction.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint MCMC cosmological inference of $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ from cluster abundances and weak-lensing masses.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Intrinsic richness $\lambda^*$ defined from summed AMICO membership probabilities.[^raw]
- [Mass-Richness Scaling Relation](../concepts/mass-richness-relation.md) — Simultaneous calibration of $\alpha, \beta, \gamma$ and intrinsic scatter $\sigma_{\rm intr}$ with stacked weak lensing.[^raw]
- [Stacked Weak Lensing (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Stacked shear profile modelling in 14 $(z, \lambda^*)$ bins to estimate mean $M_{200}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker halo mass function with nuisance correction parameters $q$ and $s$.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Sample purity and completeness quantified via mock catalogues and $\lambda^* \geq 20$ cut.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Comparison of $S_8 = 0.78^{+0.04}_{-0.04}$ with CMB, cosmic shear, and external cluster surveys.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Orientation and projection uncertainties included in the weak-lensing systematic error budget $\sigma_{\rm sys} = 0.076$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Halo model systematic uncertainty included in $\sigma_{\rm sys}$.[^raw]

## Limitations & Caveats
- Redshift range is restricted to $z \in [0.1, 0.6]$ because the stacked weak-lensing shear signal-to-noise ratio in $z \in [0.6, 0.8]$ is too low for mass calibration.[^raw]
- Cluster counts are restricted to $\lambda^* \geq 20$ to exclude regimes affected by detection impurities and severe incompleteness.[^raw]
- Cluster clustering contribution to the intrinsic-scatter covariance term $(\sigma_{\rm intr}/\sqrt{N_{\rm cl}})^2$ is neglected in the weak-lensing likelihood.[^raw]
- Analysis assumes a flat $\Lambda$CDM cosmology with fixed neutrino mass sum $m_\nu = 0.06\,\mathrm{eV}$ and $5\sigma$ [Planck](../entities/planck.md) priors on $\Omega_{\rm b}$, $\tau$, and $n_{\rm s}$ (and $\sigma_h = 0.1$).[^raw]
- Results show a $2\sigma$ tension in $\Omega_{\rm m}$ with [Planck](../entities/planck.md) and are inconsistent with the lower $S_8 = 0.65^{+0.04}_{-0.04}$ from [DES](../entities/des.md) cluster counts + weak lensing ([Abbott et al. 2020](../sources/abbott-2020.md)).[^raw]

## Key Figures
- `Nz.pdf` — Redshift distribution of the AMICO KiDS-DR3 cluster sample, with excluded $z > 0.6$ objects shaded in grey.[^raw]
- `modelled_masses.pdf` — Logarithm of mean stacked weak-lensing masses $\log\bar{M}_{200}$ versus intrinsic richness $\lambda^*$ across $z \in [0.10, 0.30]$, $[0.30, 0.45]$, and $[0.45, 0.60]$ with weak-lensing-only scaling relation fits and 68% confidence bands.[^raw]
- `comparison_ext.pdf` — Comparison of $S_8$ constraints from AMICO KiDS-DR3 against Planck, WMAP, SDSS-DR8, SPT-SZ, DES-Y1, HSC-Y1, and KiDS-DR4.[^raw]
- `common.pdf` — Figure included in raw directory (caption not in provided excerpt).[^raw]
- `common2.pdf` — Figure included in raw directory (caption not in provided excerpt).[^raw]
- `completezza2.pdf` — Figure included in raw directory (caption not in provided excerpt).[^raw]
- `modelled_counts.pdf` — Figure included in raw directory (caption not in provided excerpt).[^raw]
- `purezza2.pdf` — Figure included in raw directory (caption not in provided excerpt).[^raw]
- `results_final.pdf` — Figure included in raw directory (caption not in provided excerpt).[^raw]

[^raw]: Lesci, G. F. (2022). "AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing." 2022A&A...659A..88L.
