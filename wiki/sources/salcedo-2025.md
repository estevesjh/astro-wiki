---
type: Source
title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
description: "Simulation-based forward-modeling analysis of DES-Y1 redMaPPer cluster abundances and weak lensing down to richness lambda >= 10 using AbacusSummit mocks and counts-in-cylinders selection."
tags: ["cluster-cosmology", "simulation-based-inference", "des-y1", "optical-selection-bias", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["Salcedo2025", "2025arXiv251025706S", "2510.25706"]
bibcode: "2025arXiv251025706S"
arxiv: "2510.25706"
doi: "10.48550/arXiv.2510.25706"
year: 2025
first_author: "Salcedo, Andrés N."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025arXiv251025706S"
sources:
  - id: "raw"
    resource: "../../raw/2025arXiv251025706S"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo"
    last_modified: "2025-01-01T00:00:00Z"
---

# Salcedo (2025): Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling

## Summary
This paper presents a simulation-based forward-modeling framework for cosmological inference from optically selected galaxy-cluster samples and applies it to the abundance and weak-lensing profiles of 24,616 [redMaPPer](../entities/redmapper.md) clusters in [DES Year 1](../entities/des-y1.md) ($1321 + 116 \, \mathrm{deg}^2$).[^raw] Rather than parameterizing [optical selection bias](../concepts/optical-selection-bias.md) and [projection effects](../concepts/projection-effects.md) analytically, the framework populates dark matter halos in 53 [AbacusSummit simulations](../entities/abacussummit.md) ($L_{\mathrm{box}} = 2.0 \, h^{-1} \, \mathrm{Gpc}$, $N_{\mathrm{part}} = 6192^3$, $M_{\mathrm{part}} \sim 2 \times 10^9 \, h^{-1} \, M_\odot$) with red-sequence galaxies using a Halo Occupation Distribution (HOD) model and identifies synthetic clusters via a cosmology-dependent counts-in-cylinders percolation algorithm.[^raw]

Because non-cluster contaminants and projection effects are self-consistently included in the forward model, the analysis lowers the richness threshold to $\lambda \geq 10$—half the $\lambda > 20$ threshold of standard redMaPPer cosmology analyses—across three redshift bins ($z \in [0.2, 0.35, 0.50, 0.65]$) and six richness bins ($\lambda \in [10, 14, 20, 30, 45, 60, \infty]$), while also modeling [cluster miscentering](../concepts/miscentering.md) and baryonic feedback down to small scales ($0.2 \, h^{-1} \, \mathrm{Mpc}$).[^raw] Assuming a flat $\Lambda\mathrm{CDM}$ cosmology, the resulting DES-Y1 cluster constraints achieve a goodness-of-fit of $\chi^2/\mathrm{dof} = 190.51/188$ and alleviate the strong tension with [Planck](../entities/planck.md) reported in the original DES-Y1 cluster analysis.[^raw]

## Key Claims & Measurements
- **DES-Y1 $\Lambda\mathrm{CDM}$ cosmological constraints (without the AbacusSummit prior):** $\Omega_m = 0.254^{+0.026}_{-0.020}$ (symmetric summary $\Omega_m = 0.254 \pm 0.023$), $\sigma_8 = 0.826^{+0.030}_{-0.034}$ (symmetric summary $\sigma_8 = 0.826 \pm 0.032$), and $S_8 = 0.758$ (reported in conclusions as $S_8 = 0.758 \pm 0.20$), with $\chi^2/\mathrm{dof} = 190.51/188$ down to $0.2 \, h^{-1} \, \mathrm{Mpc}$ and $\lambda = 10$.[^raw]
- **Joint DES-Y1 clusters + DES-Y1 $3\times2$pt constraints:** $\Omega_m = 0.266 \pm 0.016$, $\sigma_8 = 0.815 \pm 0.025$, and $S_8 = 0.768$ (reported in conclusions as $S_8 = 0.768 \pm 0.15$), with $\approx 99.3\%$ of MCMC chain points lying inside the AbacusSummit prior ellipsoid (compared to $\approx 90\%$ for clusters alone).[^raw]
- **Agreement with *Planck* CMB:** The discrepancy with *Planck* $\Lambda\mathrm{CDM}$ is reduced to $2.58\sigma$ (compared to $5.6\sigma$ in the original DES-Y1 analysis of Abbott et al. 2020), and the discrepancy with combined *Planck*, SPT, and ACT primary CMB data is $2.86\sigma$.[^raw]
- **Comparison with X-ray, SZ, $3\times2$pt, and full-shape probes:** Results agree with [SPT-SZ](../entities/spt-sz.md), eFEDS X-ray clusters, Stage-III $3\times2$pt ([DES Year 3](../entities/des-y3.md), KiDS-1000, [HSC-Y3](../entities/hsc-y3.md)), CMB-secondary cross-correlations, and most full-shape spectroscopic clustering analyses (with a $2.4\sigma$ tension against Philcox et al. 2022 BOSS EFT), but exhibit a $4.1\sigma$ tension with [eRASS1](../entities/erosita.md) X-ray clusters.[^raw]
- **AbacusSummit simulation grid:** Uses 52 emulator-grid cosmologies on a $6\text{--}8\sigma$ CMB+LSS ellipsoid (with $\sigma_8$ extended by $\pm 0.06$) plus 1 *Planck* cosmology simulation, all at fixed CMB acoustic scale $100 \times \theta_* = 1.041533$ and spline force softening $\epsilon_g = 7.2 \, h^{-1} \, \mathrm{kpc}$, evaluated at snapshots $z = 0.3, 0.4, 0.5$.[^raw]
- **Empirical projection depths:** Adopts fixed cosmology-independent cylinder projection depths $\sigma_z(0.3) = 0.065$, $\sigma_z(0.4) = 0.098$, and $\sigma_z(0.5) = 0.106$ measured from DES-Y1 clusters.[^raw]

## Key Equations & Formalism
- **Mean central galaxy occupation:**
  $$\langle N_\mathrm{cen} | M \rangle = \frac{1}{2} \left[ 1 + \mathrm{erf} \left( \frac{\log M - \log M_{\mathrm{min}}}{\sigma_{\log M}} \right) \right]$$
  where $M_{\mathrm{min}}$ is the characteristic halo mass for $\langle N_\mathrm{cen} | M_{\mathrm{min}} \rangle = 0.5$ and $\sigma_{\log M}$ sets the transition width.[^raw]
- **Mean satellite galaxy occupation:**
  $$\langle N_\mathrm{sat} | M \rangle = \langle N_\mathrm{cen} | M \rangle \left( \frac{M}{M_1} \right)^\alpha$$
  where $M_1$ is the characteristic mass for $\langle N_\mathrm{sat} | M_1 \rangle = 1.0$, $\alpha$ is the power-law slope, and $M_{20}$ (where $\langle N_\mathrm{sat} | M_{20} \rangle = 20$) is used as the cluster-scale HOD parameter.[^raw]
- **Counts-in-cylinders line-of-sight weight:**
  $$w(d_\mathrm{los}, d_{\rm cyl}) = \begin{cases} 1 - \left(\frac{d_\mathrm{los}}{d_{\rm cyl}}\right)^2 & \text{if } |d_\mathrm{los}| < d_{\rm cyl}, \\ 0 & \text{otherwise}, \end{cases}$$
  where $d_{\rm cyl}$ is the cylinder projection depth converted from $\sigma_z$ at each simulation cosmology.[^raw]
- **Cylinder richness aperture:**
  $$R_\lambda = \left( \frac{N_{\rm cyl}}{100} \right)^{0.2} \, \left[ h^{-1} \, \mathrm{physical} \, \mathrm{Mpc} \right]$$
  where $N_{\rm cyl}$ is the sum of galaxy weights $w(d_\mathrm{los}, d_{\rm cyl})$ within $R_\lambda$, matched to observed redMaPPer richness $\lambda$ via abundance matching.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_m$ | Cosmological matter density parameter | dimensionless |
| $\sigma_8$ | Amplitude of linear matter clustering at $8 \, h^{-1} \, \mathrm{Mpc}$ | dimensionless |
| $S_8$ | Lensing amplitude parameter ($\sigma_8 (\Omega_m / 0.3)^{0.5}$) | dimensionless |
| $\lambda$ | Observed redMaPPer optical cluster richness | dimensionless |
| $N_{\rm cyl}$ | Synthetic counts-in-cylinders cluster richness | dimensionless |
| $R_\lambda$ | Cluster aperture radius | $h^{-1} \, \mathrm{physical} \, \mathrm{Mpc}$ |
| $d_{\rm cyl}, \sigma_z$ | Cylinder line-of-sight projection depth (comoving / redshift) | $h^{-1} \, \mathrm{Mpc}$ / dimensionless |
| $M_{\mathrm{min}}, M_{20}$ | Characteristic HOD central and 20-satellite halo masses | $h^{-1} \, M_\odot$ |
| $\sigma_{\log M}, \alpha$ | HOD central transition width and satellite power-law slope | dimensionless |
| $\tau, f_{\mathrm{mis}}$ | Miscentering scale (in units of $R_\lambda$) and miscentered fraction | dimensionless |
| $\mathcal{A}_{m,i}$ | Shear and photo-$z$ calibration parameter in redshift bin $i$ | dimensionless |
| $B$ | Baryonification (BCM) feedback parameter | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — Source of the 24,616 redMaPPer clusters, {\sc{Metacalibration}} shape catalog, and BPZ photometric redshifts over $1321 + 116 \, \mathrm{deg}^2$.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster catalog analyzed down to $\lambda \geq 10$.[^raw]
- [AbacusSummit simulations](../entities/abacussummit.md) — Suite of 53 GPU-accelerated $N$-body simulations ($L_{\mathrm{box}} = 2.0 \, h^{-1} \, \mathrm{Gpc}$, $N_{\mathrm{part}} = 6192^3$) run with {\sc{abacus}} for forward modeling and emulation.[^raw]
- **CompaSO halo finder** (`entities/compaso`, candidate) — Cleaned halo catalogs at $z = 0.3, 0.4, 0.5$ centered on the most massive embedded subhalo.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent survey for DES-Y1 and DES-Y3 cluster and $3\times2$pt measurements.
- [DES Year 1](../entities/des-y1.md) — Primary observational cluster abundance and weak-lensing dataset.
- [DES Year 3](../entities/des-y3.md) — Comparison $4\times2$pt+N, $3\times2$pt, and CMB-secondary cross-correlation analyses.
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder modeled via counts-in-cylinders.
- [Planck Collaboration / CMB](../entities/planck.md) — Reference $\Lambda\mathrm{CDM}$ CMB cosmology ($2.58\sigma$ difference) and basis for AbacusSummit parameter ellipsoid.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Comparison SDSS redMaPPer + HSC lensing analysis.
- [HSC-Y3](../entities/hsc-y3.md) — Comparison Stage-III $3\times2$pt weak-lensing constraints and cluster mass calibration.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Comparison SZ cluster abundance and SPT+Planck+ACT CMB lensing constraints.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Comparison X-ray cluster constraints ($4.1\sigma$ tension with eRASS1; agreement with eFEDS).
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Historical motivation for characterizing cluster selection for dark energy constraints.
- [AbacusSummit simulations](../entities/abacussummit.md) — Primary $N$-body simulation suite used to build synthetic catalogs.
- **CompaSO halo finder** (`entities/compaso`, candidate) — Halo catalog used to populate HOD galaxies.
- [Dark Emulator](../entities/dark-emulator.md) — Comparison emulator-based BOSS full-shape clustering analysis.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future Stage-IV survey target for improved forward-modeling cluster cosmology.
- **KiDS-1000** (`entities/kids-1000`, candidate) — Comparison AMICO cluster and $3\times2$pt analyses.
- [DESI](../entities/desi.md) — Comparison DESI-DR1 full-shape spectroscopic clustering constraints.
- [ACT](../entities/act.md) — Comparison CMB lensing and shear–tSZ cross-correlation constraints.
- [Euclid](../entities/euclid.md) — Future Stage-IV survey target.
- [Roman Space Telescope](../entities/roman.md) — Future Stage-IV survey target.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter inference from joint cluster abundances and weak lensing.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ modeled down to $\lambda \geq 10$ via abundance matching to $N_{\rm cyl}$.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked cluster lensing profiles modeled down to $0.2 \, h^{-1} \, \mathrm{Mpc}$.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Cosmology-dependent selection embedded directly through counts-in-cylinders rather than analytical nuisance parameters.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight galaxy contamination modeled via empirical cylinder depth $\sigma_z$.
- [Cluster Miscentering](../concepts/miscentering.md) — Marginalized using priors on $\tau$ and $f_{\mathrm{mis}}$ from Zhang et al. (2019).
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Implicitly determined by HOD parameters and $\lambda\text{--}N_{\rm cyl}$ abundance matching, removing free mass-observable scatter.
- [Percolation](../concepts/percolation.md) — Rank-ordered halo percolation removing galaxies within $R_\lambda$ and $d_{\rm cyl}$ from lower-mass halos.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Discussed as a driver of eRASS1 tension (Tinker et al. 2008 vs. Tinker et al. 2010 / Despali et al. 2016).
- [$S_8$ Tension](../concepts/s8-tension.md) — Low-redshift structure growth comparison across clusters, $3\times2$pt, full-shape, and CMB probes.
- **Simulation-Based Forward Modeling** (`concepts/simulation-based-inference`, candidate) — Core methodology combining $N$-body mocks, HOD population, and emulation.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Five-parameter central/satellite model at $z=0.3$ and $z=0.5$.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Parameterized via a baryonification variable $B \in [-2.0, 0.0]$ in small-scale lensing.

## Limitations & Caveats
- **AbacusSummit cosmology prior & extrapolation:** All 53 simulations fix $100 \times \theta_* = 1.041533$ and sample a restricted CMB+LSS ellipsoid; without the AbacusSummit prior, $\approx 10\%$ of the cluster-only MCMC chain extrapolates outside the training ellipsoid toward lower $\Omega_m$.[^raw]
- **Single-seed cosmic variance:** All AbacusSummit simulations share the same initial-condition random seed (and HOD population seed) to improve interpolation, leaving model predictions subject to the cosmic variance of a $2.0 \, h^{-1} \, \mathrm{Gpc}$ box.[^raw]
- **Fixed auxiliary modeling assumptions:** The cylinder depth $\sigma_z$, NFW satellite concentration–mass relation, Poisson satellite variance, and percolation details are held fixed in the fiducial likelihood (verified in Appendix A to be subdominant at DES-Y1 precision).[^raw]
- **Unexplained tension with eRASS1:** The $4.1\sigma$ discrepancy with eRASS1 X-ray clusters remains unresolved, though sensitivity to the assumed halo mass function is noted.[^raw]

## Key Figures
- `fig1.png` — AbacusSummit cosmology sampling in the $\Omega_m$–$\sigma_8$ plane and the projected 6–$8\sigma$ prior ellipsoid.[^raw]
- `fig2.png` — Available in raw directory (caption not included in provided text excerpt).
- `fig3.png` — Available in raw directory (caption not included in provided text excerpt).
- `fig4.png` — Available in raw directory (caption not included in provided text excerpt).
- `fig5.png` — Available in raw directory (caption not included in provided text excerpt).
- `fig6.png` — Available in raw directory (caption not included in provided text excerpt).
- `fig7.png` — Available in raw directory (caption not included in provided text excerpt).
- `fig8.png` — 68% and 95% confidence contours in the $\sigma_8$–$\Omega_m$ plane comparing DES-Y1 cluster constraints (with and without the AbacusSummit prior) against CMB-secondary cross-correlations and CMB lensing.[^raw]
- `figA1.png` — Available in raw directory (caption not included in provided text excerpt).
- `figA2.png` — Available in raw directory (caption not included in provided text excerpt).

[^raw]: Salcedo, Andrés N. (2025). "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling." 2025arXiv251025706S.
