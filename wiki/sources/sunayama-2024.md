---
type: Source
title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
description: "Blind joint cosmological analysis of SDSS redMaPPer cluster abundance, projected clustering, and HSC-Y3 weak lensing that resolves the optical cluster S_8 tension via forward modeling of the anisotropic boost."
tags: ["cluster-cosmology", "weak-lensing", "projection-effects", "author-selection"]
author_selection: true
aliases: ["Sunayama2023", "2024PhRvD.110h3511S", "2309.13025"]
bibcode: "2024PhRvD.110h3511S"
arxiv: "2309.13025"
doi: "10.1103/PhysRevD.110.083511"
year: 2024
first_author: "Sunayama, Tomomi"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024PhRvD.110h3511S"
sources:
  - id: "raw"
    resource: "../../raw/2024PhRvD.110h3511S"
    title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
    author: "human:sunayama"
    last_modified: "2024-01-01T00:00:00Z"
---

# Sunayama (2024): Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements

## Summary

This paper presents a blind joint cosmological analysis of galaxy cluster abundance $N_c$, projected cluster auto-clustering $w_{\rm p}(R)$, and stacked weak gravitational lensing $\Delta\Sigma(R)$ using 8,379 optically selected clusters from the SDSS DR8 redMaPPer v6.3 catalog ($20 \leq \lambda \leq 200$, $0.1 \leq z_\lambda \leq 0.33$) combined with the Hyper Suprime-Cam Year 3 (HSC-Y3) galaxy shape catalog.[^raw] Previous optical cluster analyses—including those using SDSS shape catalogs—favored anomalously low $\Omega_{\rm m}$ and $S_8$ relative to cosmic microwave background (CMB) and large-scale structure (LSS) probes, raising concerns about unmodeled optical selection and projection systematics.[^raw] By replacing SDSS source shapes with deeper, higher-quality HSC-Y3 imaging ($i \sim 26$ at $5\sigma$, $i < 24.5$ mag cut, $\sim 16\text{ arcmin}^{-2}$ effective source density after $z_{s,\min}=0.6$ selection), the authors obtain nearly correction-free cluster lensing measurements.[^raw]

Using a full-forward model built on the Dark Emulator (`darkemu`) at effective redshift $z_{\rm eff} = 0.251$ and incorporating an empirical scale-dependent anisotropic boost factor $\Pi(R)$, cluster miscentering, photometric redshift dilution, and residual photo-$z$ calibration, the authors constrain flat $\Lambda$CDM without informative mass-calibration priors.[^raw] The pipeline is validated against mock cluster catalogs incorporating projection effects and baryonic feedback, demonstrating unbiased recovery of cosmological parameters.[^raw] Upon unblinding, the analysis yields $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.816^{+0.041}_{-0.039}$, in agreement within $1\sigma$ with *Planck* 2018 primary CMB and other LSS and multiwavelength cluster analyses.[^raw]

## Key Claims & Measurements

- **Flat $\Lambda$CDM cosmological constraints:** The blind joint analysis of abundance, projected clustering, and HSC-Y3 weak lensing yields $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.816^{+0.041}_{-0.039}$, $\Omega_{\rm m} = 0.301^{+0.039}_{-0.034}$, and $\sigma_8 = 0.815^{+0.043}_{-0.041}$ at $z_{\rm eff} = 0.251$.[^raw]
- **Consistency with *Planck* 2018 and other probes:** The inferred $S_8$ agrees within $1\sigma$ with *Planck* 2018 primary CMB ($S_8 = 0.832 \pm 0.013$) as well as SZ (SPT), X-ray (eFEDS), and DES+SPT multiwavelength cluster cosmology results.[^raw]
- **Goodness of fit:** Evaluating the maximum a posteriori (MAP) model on 65 noisy mock realizations yields effective degrees of freedom $\nu_{\rm eff} = 48.4$ (compared to $\nu = 68 - 21 = 47$), with an observed $\chi^2 = 34.8$ ($p$-value $= 0.919$).[^raw]
- **SDSS redMaPPer sample and completeness:** Across $10{,}401\text{ deg}^2$ in $0.1 \leq z_\lambda \leq 0.33$, 8,379 clusters are used across four richness bins ($\lambda \in [20,30), [30,40), [40,55), [55,200)$), with mask-correction ratios $N_{\rm raw}/N_{\rm corr}$ of 92.7%, 98.4%, 98.5%, and 98.6%, respectively.[^raw]
- **HSC-Y3 source catalog:** Covering $433.48\text{ deg}^2$ (35.7 million galaxies total, $19.9\text{ arcmin}^{-2}$), the `dNNz` $z_{s,\min}=0.6$ selection retains an effective source density of $\sim 16\text{ arcmin}^{-2}$ at mean redshift $\langle z_s \rangle \sim 1.21$, with multiplicative shear bias calibration uncertainty $< 10^{-2}$.[^raw]
- **Baryonic feedback impact:** Mock tests show baryonic effects suppress cluster lensing amplitudes by $\sim 10\%$ at $R \leq 1\,h^{-1}\text{Mpc}$, which has negligible impact on the resulting cosmological constraints.[^raw]

## Key Equations & Formalism

- **Intrinsic mass-richness relation ($P(\ln\lambda \mid M) = \mathcal{N}(\mu_M, \sigma_M^2)$):**
  $$\mu_M = A + B \ln\left(\frac{M}{M_{\rm piv}}\right), \qquad \sigma_M = \sigma_0 + q \ln\left(\frac{M}{M_{\rm piv}}\right)$$
  where $M_{\rm piv} = 3 \times 10^{14}\,h^{-1}M_\odot$ and $M$ is defined within $r_{200m}$.[^raw]
- **Anisotropic boost factor $\Pi(R)$ acting on projected clustering and surface mass density:**
  $$w_{\rm p}(R) = \Pi^2(R)\,w_{\rm p}^{\rm iso}(R), \qquad \Sigma(R) = \Pi(R)\,\Sigma^{\rm iso}(R)$$
  $$\Pi(R) = \begin{cases} \Pi_0 \left(\dfrac{R}{R_0}\right), & R \le R_0, \\ \Pi_0 + c \ln\left(\dfrac{R}{R_0}\right), & R > R_0, \end{cases}$$
  where $\Pi_0$, $R_0$, and $c$ are shared across all richness bins, and $\Delta\Sigma(R) = \bar{\Sigma}(<R) - \Sigma(R)$ is computed from the boosted $\Sigma(R)$.[^raw]
- **Cluster miscentering in 2D Fourier space:**
  $$C_{cm}^{\rm tot}(K) = (1 - f_{\rm mis})\,C_{cm}(K) + f_{\rm mis}\,C_{cm}(K)\exp\left(-\frac{1}{2}K^2 R_{\rm mis}^2\right)$$
  where $f_{\rm mis}$ is the miscentered fraction and $R_{\rm mis}$ is the Rayleigh scale radius per richness bin.[^raw]
- **Stacked weak lensing estimator:**
  $$\Delta\Sigma(R) = \frac{\sum_{ls} w_{ls} e_{t,ls} \langle \Sigma_{\rm crit}^{-1} \rangle_{ls}^{-1}}{2\mathcal{R}\,(1+\hat{m}(R))\sum_{ls} w_{ls}}$$
  where $w_{ls} = w_l w_s \langle \Sigma_{\rm crit}^{-1} \rangle_{ls}^2$, $\mathcal{R}$ is the shear responsivity, and $\hat{m}(R)$ is the multiplicative shear bias.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Cluster-lensing amplitude parameter $\sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude in $8\,h^{-1}\text{Mpc}$ spheres | dimensionless |
| $\lambda$ | Optical cluster richness from redMaPPer | dimensionless |
| $N_c$ | Corrected cluster abundance in a richness bin | counts |
| $w_{\rm p}(R)$ | Projected cluster auto-correlation function ($\pi_{\max} = 100\,h^{-1}\text{Mpc}$) | $h^{-1}\text{Mpc}$ |
| $\Delta\Sigma(R)$ | Excess surface mass density around clusters | $h\,M_\odot\,\text{pc}^{-2}$ (comoving) |
| $\Sigma_{\rm crit}$ | Critical surface mass density for lensing | $h\,M_\odot\,\text{pc}^{-2}$ (comoving) |
| $\Pi(R)$ | Scale-dependent anisotropic boost factor | dimensionless |
| $\Pi_0, R_0, c$ | Amplitude, transition scale, and logarithmic slope of $\Pi(R)$ | dimensionless, $h^{-1}\text{Mpc}$, dimensionless |
| $f_{\rm mis}, R_{\rm mis}$ | Miscentered cluster fraction and Rayleigh offset scale | dimensionless, $h^{-1}\text{Mpc}$ |
| $\sigma_{\rm ph}$ | Line-of-sight cluster photo-$z$ scatter | $h^{-1}\text{Mpc}$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric catalog ($10{,}401\text{ deg}^2$, $ugriz$) used for the redMaPPer v6.3 cluster catalog.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — v6.3 cluster and random catalogs ($20 \leq \lambda \leq 200$, $0.1 \leq z_\lambda \leq 0.33$, 8,379 clusters).[^raw]
- [Hyper Suprime-Cam Year 3 (HSC-Y3)](../entities/hsc-y3.md) — `hscPipe` v7 re-Gaussianization galaxy shape catalog ($433.48\text{ deg}^2$, `dNNz` fiducial photo-$z$ with `DEMPz` and `MIZUKI` cross-checks) and 800 ray-traced mock catalogs for lensing covariance.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Emulates $\mathrm{d}n/\mathrm{d}\ln M$, $\xi_{hm}(r\mid M)$, and $\xi_{hh}(r\mid M,M')$ for flat $\Lambda$CDM with $\Omega_\nu h^2 = 0.00064$.[^raw]
- [Rockstar](../entities/rockstar.md) — Halo finder applied to full-sky $N$-body light-cone simulations to construct mock cluster catalogs.[^raw]
- [CosmoSIS / MultiNest](../entities/cosmosis.md) — Bayesian likelihood sampling over 20–21 cosmological and nuisance parameters.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Parent imaging survey for the redMaPPer cluster catalog and earlier shape catalogs.
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical red-sequence cluster finder providing cluster positions, richness $\lambda$, $p_{\rm cen}$, and $z_\lambda$.
- [Hyper Suprime-Cam Year 3 (HSC-Y3)](../entities/hsc-y3.md) — Deep weak-lensing shape survey providing background galaxy ellipticities and photo-$z$ posteriors.
- [Planck Collaboration](../entities/planck.md) — 2018 primary CMB cosmology benchmark compared against the unblinded $S_8$ constraint.
- [Dark Energy Survey (DES)](../entities/des.md), [DES Year 1](../entities/des-y1.md), and [DES Year 3](../entities/des-y3.md) — Optical cluster and cosmic shear cosmology benchmarks.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster cosmology and DES+SPT multiwavelength calibration comparison.
- [SRG/eROSITA](../entities/erosita.md) — eFEDS X-ray cluster cosmology comparison.
- [Hubble Space Telescope (HST)](../entities/hst.md) — COSMOS imaging used to calibrate HSC-Y3 multiplicative and additive shear biases.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field optical survey for cluster cosmology; `lsst` software stack heritage acknowledged.
- [Dark Emulator](../entities/dark-emulator.md) — Simulation-based emulator for halo mass function and clustering/lensing correlation functions.
- [KiDS](../entities/kids.md), [Euclid](../entities/euclid.md), and [Nancy Grace Roman Space Telescope](../entities/roman.md) — Current and upcoming weak-lensing and cluster cosmology surveys.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Blind joint inference of $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ from abundance, clustering, and weak lensing.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked $\Delta\Sigma(R)$ estimator with responsivity, shear bias, boost, and random corrections.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Anisotropic boost $\Pi(R)$ absorbing excess large-scale clustering and lensing around optically selected clusters.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight interloper galaxies and filament alignment distorting richness and large-scale observables.
- [Cluster Miscentering](../concepts/miscentering.md) — Rayleigh-distributed BCG offset $P_{\rm mis}(R' \mid R_{\rm mis})$ modeled in 2D Fourier space.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Log-normal $P(\ln\lambda \mid M)$ with mass-dependent scatter $\sigma_M$.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ binning across $[20, 200)$.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Emulated $\mathrm{d}n/\mathrm{d}\ln M$ integrated over the richness selection function.
- [Halo Model](../concepts/halo-model.md) — Emulator-based $\xi_{hm}$ and $\xi_{hh}$ predictions replacing analytic 1-halo/2-halo approximations.
- [$S_8$ Tension](../concepts/s8-tension.md) — Resolution of the optical cluster low-$S_8$ discrepancy with *Planck* 2018 CMB.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Comparison against SZ (SPT) and X-ray (eROSITA eFEDS) cluster cosmology constraints.

## Limitations & Caveats

- **Single redshift bin limits $\Omega_{\rm m}$:** Evaluating clusters in a single effective redshift bin ($z_{\rm eff} = 0.251$, $0.1 \leq z_\lambda \leq 0.33$) prevents tracking the redshift evolution of cluster abundance, limiting constraining power on $\Omega_{\rm m}$.[^raw]
- **Small HSC-Y3 overlap area:** Because HSC-Y3 covers $433.48\text{ deg}^2$ (versus $10{,}401\text{ deg}^2$ for SDSS), the large-scale lensing covariance is not shape-noise-dominated and cannot break the degeneracy between cluster bias and richness-dependent $\Pi(R)$ parameters, requiring shared $(\Pi_0, R_0, c)$ across all richness bins.[^raw]
- **External photo-$z$ residual prior:** Unlike cosmic shear analyses, single-redshift cluster lensing cannot self-calibrate residual source photo-$z$ biases, requiring informative priors sampled from the HSC-Y3 cosmic shear analysis.[^raw]
- **Fixed neutrino mass:** Forward-model predictions assume a fixed massive neutrino density $\Omega_\nu h^2 = 0.00064$ in flat $\Lambda$CDM.[^raw]

## Key Figures

- `boost_hscs19a.pdf` — Measured lensing boost factor $B(R)$ for SDSS redMaPPer clusters and HSC-Y3 `dNNz` sources with mock error bars.[^raw]
- `delta_cross_hscs19a.pdf` — 45-degree rotated cross-shear component $R\,\Delta\Sigma_\times(R)$ consistency check for the HSC-Y3 `dNNz` lensing measurement.[^raw]
- `boost_hscs19a_demp.pdf`, `boost_hscs19a_dnnz.pdf`, `boost_hscs19a_mizuki.pdf`, `boost_sdss.pdf` — Boost factor comparisons across HSC-Y3 photo-$z$ codes (`DEMPz`, `dNNz`, `MIZUKI`) and SDSS.[^raw]
- `delta_cross_hscs19a_demp.pdf`, `delta_cross_hscs19a_dnnz.pdf`, `delta_cross_hscs19a_mizuki.pdf` — Cross-shear systematic checks across HSC-Y3 photo-$z$ methods.[^raw]
- `cov_hscs19a_l20to30.pdf` and `cov_hsc19a_l20to30.png` — Lensing covariance matrix for the $\lambda \in [20, 30)$ richness bin.[^raw]
- `correlation_coeff_all.pdf` and `correlation_coeff_shear.pdf` — Correlation coefficient matrices for the full data vector and shear sector.[^raw]
- `corner2d_internal_comparison_cluster.pdf` — 68% and 95% confidence regions comparing the fiducial cluster result against other HSC-Y3 cosmological analyses.[^raw]
- `cluster_cosmology_om-s8.pdf` — 68% and 95% confidence contours in $\Omega_{\rm m}$–$S_8$ comparing this work with eFEDS X-ray, DES+SPT multiwavelength, and SPT-SZ cluster analyses.[^raw]

[^raw]: Sunayama, Tomomi (2024). "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements." 2024PhRvD.110h3511S.
