---
type: Source
title: "cosmolike - cosmological likelihood analyses for photometric galaxy surveys"
description: "Introduces the CosmoLike framework for joint non-Gaussian multi-probe likelihood analyses of cosmic shear, galaxy-galaxy lensing, galaxy clustering, photometric BAOs, cluster number counts, and cluster weak lensing in an LSST-like survey."
tags: ["cosmology", "multi-probe", "weak-lensing", "cluster-cosmology", "forecasting"]
aliases: ["2017MNRAS.470.2100K", "1601.05779"]
bibcode: "2017MNRAS.470.2100K"
arxiv: "1601.05779"
doi: "10.1093/mnras/stx1261"
year: 2017
first_author: "Krause, Elisabeth"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.470.2100K"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.470.2100K"
    title: "cosmolike - cosmological likelihood analyses for photometric galaxy surveys"
    author: "human:krause"
    last_modified: "2017-01-01T00:00:00Z"
---

# Krause (2017): cosmolike - cosmological likelihood analyses for photometric galaxy surveys

## Summary
Krause (2017) presents **CosmoLike**, a software framework for simulated cosmological likelihood analyses that jointly models cosmic shear, galaxy-galaxy lensing, galaxy clustering, photometric Baryon Acoustic Oscillations (BAO), galaxy cluster number counts, and cluster weak lensing for photometric galaxy surveys such as LSST.[^raw] Unlike earlier multi-probe forecasts that relied on Gaussian covariances, the framework computes analytical non-Gaussian covariances incorporating connected higher-order moments of the density field and accounts for all cross-correlations within and across probes.[^raw]

Using an LSST-like baseline survey ($\Omega_{\mathrm{s}} = 18,000\text{ deg}^2$) and evaluating performance in the $w_{\mathrm{p}}$–$w_a$ dark energy plane, the paper jointly models cosmological parameters alongside up to 54 total parameters covering shear calibration, photometric redshift uncertainties, galaxy bias, cluster mass-observable relations, and intrinsic galaxy alignments (IA).[^raw] The analysis compares individual versus joint probe combinations, explores lens and source selection criteria, tests scale cuts from linear to Halo Occupation Distribution (HOD) regimes, and assesses sensitivity to galaxy blending and IA model misspecification.[^raw]

Two central strategic conclusions emerge: first, increasing the source galaxy number density by $\sim 30\%$ (comparable to resolving blending in LSST) yields little additional cosmological information because constraints are systematics-limited; second, incorporating small-scale clustering and galaxy-galaxy lensing via HOD modeling—or adding cluster weak lensing—substantially boosts cosmological constraining power.[^raw]

## Key Claims & Measurements
- **Baseline LSST-like survey configuration:** Assumes $\Omega_{\mathrm{s}} = 18,000\text{ deg}^2$, shape noise $\sigma_\epsilon = 0.26$, source number density $\bar{n}_{\mathrm{source}} \approx 26\text{ galaxies/arcmin}^2$ up to $z_{\mathrm{max}} = 3.5$ in 10 equal-number tomographic bins (55 auto/cross-spectra across 21 $l$-bins from $l_{\mathrm{min}} = 30$ to $l_{\mathrm{max}} = 5000$), and lens density $n_{\mathrm{lens}} = 0.25\text{ galaxies/arcmin}^2$ in 4 redshift bins ($0.2\text{--}0.4, 0.4\text{--}0.6, 0.6\text{--}0.8, 0.8\text{--}1.0$) across 25 $l$-bins ($30\text{--}15000$) with a baseline scale cut $R_{\mathrm{min}} = 10\text{ Mpc}/h$.[^raw]
- **Cluster & BAO data vector:** Includes 4 photometric BAO measurements at $z = \{1.25, 1.5, 1.75, 2.0\}$ with $\sigma_{\mathrm{BAO}} = 0.03$, cluster number counts in 4 redshift bins ($0.2\text{--}1.0$) and 7 richness bins above $\lambda_{\mathrm{min}} = 10$, and 1-halo cluster weak lensing power spectra over $3000 < l < 15000$.[^raw]
- **High-dimensional parameter & covariance scale:** Jointly samples cosmological and systematic nuisance parameters (up to 54 parameters total) using an analytical non-Gaussian multi-probe correlation matrix with $\sim 5.8\text{ million}$ entries in the baseline ($R_{\mathrm{min}} = 10\text{ Mpc}/h$) and $\sim 7.4\text{ million}$ entries at the smallest scales ($R_{\mathrm{min}} = 0.1\text{ Mpc}/h$).[^raw]
- **Multi-probe synergy:** Joint analysis of multiple LSS probes nonlinearly increases cosmological information relative to single-probe analyses, even when systematics dominate the error budget.[^raw]
- **Blending / source density:** Increasing $\bar{n}_{\mathrm{source}}$ by $\sim 30\%$ (equivalent to solving blending for LSST) produces only a small gain in cosmological constraining power; a smaller, well-characterized galaxy sample over a large area is favored.[^raw]
- **Small-scale information:** Extending clustering and galaxy-galaxy lensing to small scales ($R_{\mathrm{min}} = 0.1\text{ Mpc}/h$) via HODs—or including 1-halo cluster weak lensing—substantially improves dark energy constraints.[^raw]
- **Intrinsic alignment robustness:** Marginalizing over 10 IA nuisance parameters (4 IA + 6 luminosity function parameters) using a non-linear alignment + Halofit model on a data vector contaminated with a DEEP2-based tidal alignment model introduces negligible bias in multi-probe (3x2pt) constraints.[^raw]

## Key Equations & Formalism
- **Expected cluster number counts** in richness bin $\alpha$ and redshift bin $i$:
  $$\mathcal{N}^i(\lambda_\alpha) = \Omega_{\mathrm{s}}\int_{z^i_{\lambda,\mathrm{min}}}^{z^i_{\lambda,\mathrm{max}}}dz \frac{d^2V}{dz d\Omega} \int dM \frac{dn}{dM}\int_{\lambda_{\alpha,\mathrm{min}}}^{\lambda_{\alpha,\mathrm{max}}} d\lambda\, p(M | \lambda,z)$$
  where $\Omega_{\mathrm{s}}$ is the survey area, $d^2V/dzd\Omega$ is the comoving volume element, $dn/dM$ is the Tinker halo mass function ($\Delta = 200\bar{\rho}$), and $p(M|\lambda,z)$ is modeled as a log-normal distribution with scatter $\sigma_{\ln M|\lambda}$ around the mean mass-richness relation $\ln[\bar{M}(\lambda)/(M_\odot/h)] = C_\lambda + a_\lambda \ln[\lambda/60] + b_\lambda \ln[1+z]$.[^raw]
- **Limber-approximated angular (cross) power spectrum** between observables $A, B \in \{\kappa, \delta_{\mathrm{g}}, \delta_{\lambda_\alpha}\}$ in redshift bins $i, j$:
  $$C_{AB}^{ij}(l) = \int d\chi \frac{q_A^i(\chi)q_B^j(\chi)}{\chi^2}P_{AB}(l/\chi,z(\chi))$$
  where $\chi$ is the comoving distance, $q_A^i(\chi)$ are the observable weight functions (lens efficiency $q_\kappa^i$, normalized lens redshift distribution $q_{\delta_{\mathrm{g}}}^i$, or step-function cluster volume weight $q_{\delta_{\lambda_\alpha}}^i$), and $P_{AB}(k,z)$ is the 3D power spectrum.[^raw]
- **Cluster-matter cross power spectrum** in the halo model:
  $$P_{\delta_{\lambda_\alpha} m}(k,z) \approx b_{\lambda_\alpha}(z) P_{\mathrm{lin}}(k,z) + \frac{\int dM \frac{dn}{dM}\frac{M}{\bar{\rho}} \tilde{u}_{\mathrm{m}}(k,M) \int_{\lambda_{\alpha,\mathrm{min}}}^{\lambda_{\alpha,\mathrm{max}}} d\lambda \,p(M | \lambda,z)}{\int dM \frac{dn}{dM} \int_{\lambda_{\alpha,\mathrm{min}}}^{\lambda_{\alpha,\mathrm{max}}} d\lambda\, p(M | \lambda,z)}$$
  where $b_{\lambda_\alpha}(z)$ is the mean linear cluster bias, $P_{\mathrm{lin}}(k,z)$ is the linear matter power spectrum, and $\tilde{u}_{\mathrm{m}}(k,M)$ is the Fourier-transformed NFW density profile.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{s}}$ | Survey footprint solid angle | $\text{deg}^2$ ($\text{fiducial } 18,000\text{ deg}^2$) |
| $\kappa$ | Weak lensing convergence field | dimensionless |
| $\delta_{\mathrm{g}}, \delta_{\lambda_\alpha}$ | Projected density contrast of lens galaxies and clusters in richness bin $\alpha$ | dimensionless |
| $C_{AB}^{ij}(l)$ | Angular (cross) power spectrum between observables $A,B$ in redshift bins $i,j$ | dimensionless |
| $q_A^i(\chi)$ | Radial projection weight function for observable $A$ in bin $i$ | $\text{Mpc}^{-1}$ or $\text{Mpc}^2\,\text{sr}^{-1}$ |
| $\lambda$ | Cluster optical richness | dimensionless |
| $\mathcal{N}^i(\lambda_\alpha)$ | Expected cluster count in richness bin $\alpha$ and redshift bin $i$ | count |
| $C_\lambda, a_\lambda, b_\lambda$ | Normalization, richness slope, and redshift slope of $\ln \bar{M}(\lambda)$ | dimensionless |
| $\sigma_{\ln M|\lambda}$ | Log-normal scatter in cluster mass at fixed richness | dimensionless |
| $b_{\mathrm{g}}^i$ | Effective linear galaxy bias in lens redshift bin $i$ | dimensionless |
| $R_{\mathrm{min}}$ | Minimum comoving scale cut ($k_{\mathrm{max}}/2\pi$) for clustering and galaxy-galaxy lensing | $\text{Mpc}/h$ |
| $w_{\mathrm{p}}, w_a$ | Dark energy equation of state at pivot redshift $z_{\mathrm{p}}$ and its time derivative | dimensionless |

## Data, Mocks & Tools Used
- [CosmoLike](../entities/cosmolike.md) — Primary software package developed and used to compute non-Gaussian multi-probe covariances and simulated likelihood analyses.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Recommended modular cosmological inference framework for interfacing with CosmoLike.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target survey configuration ($\Omega_{\mathrm{s}} = 18,000\text{ deg}^2$, $\bar{n}_{\mathrm{source}} \approx 26\text{ arcmin}^{-2}$) modeled in the simulated likelihood forecasts.[^raw]

## Entities Mentioned
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Primary forecast survey baseline.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing Stage-III photometric imaging survey motivating multi-probe LSS methods.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Ongoing photometric weak lensing survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Ongoing deep photometric imaging survey.[^raw]
- [Euclid Mission](../entities/euclid.md) — Next-generation space-based photometric/spectroscopic survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Next-generation space-based wide-field infrared survey.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation framework.[^raw]
- [CosmoLike](../entities/cosmolike.md) — Multi-probe likelihood and covariance code introduced in this work.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Jointly models cluster number counts and 1-halo cluster weak lensing alongside 3x2pt probes.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Modeled via 55 tomographic $\kappa\kappa$ auto- and cross-power spectra over $30 \le l \le 5000$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical mass proxy $\lambda$ divided into 7 bins above $\lambda_{\mathrm{min}} = 10$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Power-law mean relation with log-normal scatter $\sigma_{\ln M|\lambda}$ calibrated by cluster weak lensing.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008, 2010) fitting function at $\Delta = 200\bar{\rho}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — 1-halo + 2-halo decomposition for cluster-matter cross power spectra $P_{\delta_{\lambda_\alpha} m}(k,z)$.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Radial matter profile $\tilde{u}_{\mathrm{m}}(k,M)$ used in the 1-halo cluster lensing term.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Used to extend clustering and galaxy-galaxy lensing down to $R_{\mathrm{min}} = 0.1\text{ Mpc}/h$.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Included via 4 high-$z$ photometric BAO measurements ($z = 1.25\text{--}2.0$).[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Tests NLA + Halofit marginalization (10 nuisance parameters) against a DEEP2-based tidal alignment contamination.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Parameterized via per-bin shift $\Delta_{z}^i$ and scatter $\sigma_z$ priors for both lens and source samples.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Formulated in Fourier space as cluster-convergence angular cross-power spectra $C_{\delta_{\lambda_\alpha}\kappa}^{ij}(l)$ in the 1-halo regime ($3000 < l < 15000$).[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical non-Gaussian multi-probe covariance matrices ($\sim 5.8\text{--}7.4\times 10^6$ entries).[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Forecast performance evaluated in the $w_{\mathrm{p}}$–$w_a$ plane.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Identified as a key factor limiting the minimum angular scale $l_{\mathrm{max}}$ / $R_{\mathrm{min}}$ that can be reliably modeled.[^raw]

## Limitations & Caveats
- **Axis values omitted:** Plots omit numerical axis values intentionally so that relative performance differences across analysis choices are not over-interpreted as absolute survey forecasts.[^raw]
- **Optimistic baseline priors:** Fiducial systematic priors in Table 1 (e.g., $\sigma(\Delta_{z,\mathrm{source}}^i) = 0.002$, $\sigma(m_i) = 0.004$) are not yet achievable and assume substantial algorithmic improvements by the end of LSST.[^raw]
- **Cluster selection & redshift simplifications:** Forecasts neglect variations of the cluster selection function within redshift bins and uncertainties in cluster redshift estimates, and exclude large-scale cluster lensing/clustering due to unmodeled assembly bias and stochasticity.[^raw]
- **Photometric BAO independence:** High-$z$ photometric BAO measurements ($z = 1.25\text{--}2.0$) are treated as independent of the lower-$z$ clustering data vector ($z = 0.2\text{--}1.0$).[^raw]
- **Flat-sky and Limber approximations:** All angular power spectra rely on Limber and flat-sky approximations without spatial curvature.[^raw]

## Key Figures
- `cor_R10.pdf` — Non-Gaussian multi-probe correlation matrix ($\sim 5.8\text{ million}$ entries in the baseline $R_{\mathrm{min}} = 10\text{ Mpc}/h$ configuration) for cosmic shear, galaxy-galaxy lensing, galaxy clustering, cluster number counts, and cluster weak lensing.[^raw]
- `LSST_IA_noaxis.pdf` — 2D $w_{\mathrm{p}}$–$w_a$ constraint comparison between baseline cosmic shear / 3x2pt analyses and intrinsic alignment mitigation scenarios.[^raw]
- `LSST_IA_1D_noaxis.pdf` — 1D marginalized posterior comparison for baseline cosmic shear / 3x2pt analyses versus intrinsic alignment mitigation scenarios.[^raw]
- `LSST_indi_vs_multi_noaxis.pdf` — Comparison of individual versus joint multi-probe cosmological constraints in the $w_{\mathrm{p}}$–$w_a$ plane.[^raw]
- `LSST_2pt_RMIN_noaxis.pdf` — Impact of varying the minimum scale cut $R_{\mathrm{min}}$ ($0.1, 10, 20, 50\text{ Mpc}/h$) on 2-point clustering and galaxy-galaxy lensing constraints.[^raw]
- `LSST_2pt_vs_2ptcluster_RMIN_noaxis.pdf` — Comparison of small-scale 2-point HOD constraints against adding cluster number counts and cluster weak lensing.[^raw]
- `LSST_galsample_noaxis.pdf` — Impact of varying lens/source galaxy sample selection criteria and source number density ($\sim 30\%$ blending test) on constraints.[^raw]
- `LSST_cov_vary_noaxis.pdf` — Impact of varying the assumed cosmological model in the multi-probe covariance matrix.[^raw]

[^raw]: Krause, Elisabeth (2017). "cosmolike - cosmological likelihood analyses for photometric galaxy surveys." 2017MNRAS.470.2100K.
