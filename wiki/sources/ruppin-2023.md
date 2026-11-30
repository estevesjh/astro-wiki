---
type: Source
title: "Redshift Evolution of the Feedback-Cooling Equilibrium in the Core of 48 SPT Galaxy Clusters: A Joint Chandra-SPT-ATCA Analysis"
description: "Constraints on the redshift evolution of AGN radio-mode feedback versus ICM radiative cooling across 0.4 < z < 1.3 in 48 progenitor-selected SPT galaxy clusters using Chandra, SPT, and ATCA data."
tags: ["cluster-astrophysics", "agn-feedback", "baryonic-physics"]
aliases: ["2023ApJ...948...49R", "2207.13351"]
bibcode: "2023ApJ...948...49R"
arxiv: "2207.13351"
doi: "10.48550/arXiv.2207.13351"
year: 2023
first_author: "Ruppin, F."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023ApJ...948...49R"
sources:
  - id: "raw"
    resource: "../../raw/2023ApJ...948...49R"
    title: "Redshift Evolution of the Feedback-Cooling Equilibrium in the Core of 48 SPT Galaxy Clusters: A Joint Chandra-SPT-ATCA Analysis"
    author: "human:ruppin"
    last_modified: "2023-01-01T00:00:00Z"
---

# Ruppin (2023): Redshift Evolution of the Feedback-Cooling Equilibrium in the Core of 48 SPT Galaxy Clusters: A Joint Chandra-SPT-ATCA Analysis

## Summary
Ruppin et al. (2023) investigate the evolution of the balance between active galactic nucleus (AGN) mechanical feedback and radiative cooling of the intracluster medium (ICM) in 48 galaxy clusters at $0.4 < z < 1.3$ selected from South Pole Telescope (SPT) catalogs to lie along a common progenitor evolutionary track.[^raw] Because direct X-ray cavity detections become infeasible beyond $z \sim 0.8$ due to cosmological surface brightness dimming, the authors bypass cavity imaging by estimating 1.4 GHz radio power at each brightest cluster galaxy (BCG) from Australia Telescope Compact Array (ATCA) observations at 2, 5, and 9 GHz and converting it to expected AGN cavity power $P_{\mathrm{cav}}$ using a low-redshift radio-to-cavity scaling relation.[^raw]

To measure the X-ray luminosity within the cooling radius $L_{\mathrm{cool}}$ (defined at a cooling time of $7.7~\mathrm{Gyr}$), the authors perform an X-ray-only spectral and surface brightness analysis for 36 clusters with deep Chandra X-ray Visionary Project (XVP) data ($\sim 1300$ counts in 0.7–2 keV) and a joint Chandra X-ray plus SPT Sunyaev-Zel'dovich (SZ) thermodynamic fit for 12 lower-count high-redshift systems ($\sim 180$ counts on average).[^raw] Combining their 27 cool core (CC) clusters with low-redshift cavity-selected samples, they constrain the redshift evolution of $P_{\mathrm{cav}} / L_{\mathrm{cool}}$ across more than $9~\mathrm{Gyr}$ of cluster growth and find no statistically significant evolution, indicating that radio-mode feedback was already established at early stages of cluster formation.[^raw]

## Key Claims & Measurements
- **Progenitor-selected sample:** Out of 73 SPT clusters matching the Fakhouri et al. (2010) mean mass growth track to $z=0$ masses of $M_{500} \in [6.3 \times 10^{14}, 1.3 \times 10^{15}]~\mathrm{M}_\odot$, 48 clusters at $0.4 < z < 1.3$ have ATCA radio coverage and are divided into 27 cool core (CC) and 21 non-cool core (NCC) systems.[^raw]
- **ATCA radio spectral index:** Across 11 clusters observed at 2, 5, and 9 GHz (5 CC, 6 NCC), power-law SED fitting yields a mean spectral index of $\alpha = 1.12 \pm 0.06$, which is applied to the remaining 37 clusters observed only at 2 GHz to derive rest-frame $1.4~\mathrm{GHz}$ radio powers $P_{1.4~\mathrm{GHz}}$.[^raw]
- **No redshift evolution in feedback-cooling equilibrium:** Modeling $P_{\mathrm{cav}} / L_{\mathrm{cool}}$ in CC clusters as $\mathrm{Log}\text{-}\mathcal{N}(\alpha + \beta z, \sigma^2)$ and combining the 27 SPT CC clusters with Rafferty et al. (2006) and Hlavacek-Larrondo et al. (2012) yields $\alpha = -0.39 \pm 0.26$, $\beta = -0.05 \pm 0.47$, and $\sigma^2 = 0.74 \pm 0.24$, compared to $\alpha = -0.60 \pm 0.36$, $\beta = 0.90 \pm 1.09$, and $\sigma^2 = 0.61 \pm 0.24$ from the low-redshift samples alone.[^raw]
- **Improved slope precision:** Including the high-redshift SPT sample improves the constraint on the evolution slope $\beta$ by more than a factor of two (factor of 2.3 quoted in the summary), consistent with $\beta = 0$ over $> 9~\mathrm{Gyr}$ of cluster growth.[^raw]
- **High $P_{\mathrm{cav}} / L_{\mathrm{cool}}$ in disturbed NCC clusters:** Several NCC clusters (such as SPT-CLJ2245-6206 and disturbed mergers) exhibit high $P_{\mathrm{cav}} / L_{\mathrm{cool}}$ ratios at the BCG location, suggesting that the AGN feedback cycle operates on a longer timescale than merger-induced CC-to-NCC core disruption.[^raw]

## Key Equations & Formalism
- **Rest-frame 1.4 GHz radio power:**
  $$P_{1.4~\mathrm{GHz}} = 4\pi D_L^2(1+z)^{\alpha - 1} S_{1.4~\mathrm{GHz}} \times (1.4~\mathrm{GHz})$$
  where $D_L$ is the cluster luminosity distance, $z$ is the cluster redshift, $\alpha$ is the radio spectral index, and $S_{1.4~\mathrm{GHz}}$ is the rest-frame 1.4 GHz flux density.[^raw]
- **Radio-to-cavity power scaling relation (Cavagnolo et al. 2010):**
  $$\log P_{\mathrm{cav}} = 0.75(\pm 0.14) \log P_{1.4~\mathrm{GHz}} + 1.91(\pm 0.18)$$
  with an intrinsic scatter $\sigma = 0.78~\mathrm{dex}$ and a slope-intercept correlation coefficient of $0.72$.[^raw]
- **Log-normal redshift evolution model for the feedback-cooling ratio:**
  $$P_{\mathrm{cav}} / L_{\mathrm{cool}} \sim \mathrm{Log}\text{-}\mathcal{N}(\alpha + \beta z, \sigma^2)$$
  where $\alpha$ is the $z=0$ log-mean intercept, $\beta$ is the redshift evolution slope, and $\sigma^2$ is the log-normal variance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $M_{500}$ | Mass enclosed within radius of mean density $500\rho_c(z)$ | $\mathrm{M}_\odot$ |
| $r_{\mathrm{cool}}$ | Cooling radius where cooling time equals $7.7~\mathrm{Gyr}$ | $\mathrm{kpc}$ |
| $L_{\mathrm{cool}}$ | X-ray luminosity within $r_{\mathrm{cool}}$ (also written $L_X(r < r_{\mathrm{cool}})$) | $10^{44}~\mathrm{erg\,s^{-1}}$ |
| $P_{\mathrm{cav}}$ | AGN mechanical cavity power (estimated $\hat{P}_{\mathrm{cav}}$) | $10^{44}~\mathrm{erg\,s^{-1}}$ |
| $P_{1.4~\mathrm{GHz}}$ | Rest-frame AGN radio power at $1.4~\mathrm{GHz}$ | $10^{40}~\mathrm{erg\,s^{-1}}$ |
| $S_{1.4~\mathrm{GHz}}$ | Rest-frame AGN flux density at $1.4~\mathrm{GHz}$ | flux density |
| $\alpha$ | Radio SED spectral index ($1.12 \pm 0.06$); also log-normal intercept in evolution fit | dimensionless |
| $\beta$ | Slope of the mean redshift evolution of $\log(P_{\mathrm{cav}}/L_{\mathrm{cool}})$ | dimensionless |
| $\sigma^2$ | Variance of the log-normal $P_{\mathrm{cav}}/L_{\mathrm{cool}}$ distribution | $\mathrm{dex}^2$ |
| $D_L$ | Cluster luminosity distance ($\Omega_m=0.3, \Omega_\Lambda=0.7, H_0=70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I X-ray observations for 48 SPT clusters (36 XVP/deep targets and 12 high-$z$ low-count targets).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) — Cluster catalog selection (Bleem et al. 2015; Huang et al. 2019) and integrated Compton-$y$ SZ constraints for joint X-ray/SZ profiling.[^raw]
- **Australia Telescope Compact Array (ATCA)** (`entities/atca`, candidate) — 2 GHz observations across all 48 clusters (6A configuration) and 5/9 GHz follow-up for 11 clusters.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reduction (v4.13, CALDB v4.9.5) and surface brightness/spectral extraction.[^raw]
- **MIRIAD** (`entities/miriad`, candidate) — Radio interferometric data reduction (05/21/2015 release).[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for ICM cooling profiles and spectral temperatures.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Source of SZ-selected cluster catalogs and SZ pressure constraints.
- [SPTpol](../entities/sptpol.md) — $100~\mathrm{deg}^2$ survey footprint providing high-$z$ clusters and ATCA 2 GHz survey coverage.
- [CIAO](../entities/ciao.md) — Chandra X-ray analysis software.
- **Australia Telescope Compact Array (ATCA)** (`entities/atca`, candidate) — Radio interferometer used to measure BCG AGN fluxes at 2, 5, and 9 GHz.
- **MIRIAD** (`entities/miriad`, candidate) — Radio data reduction package.
- **Athena** (`entities/athena`, candidate) — Next-generation X-ray observatory noted for future high-$z$ AGN feedback studies.

## Concepts Covered
- [AGN / Baryonic Feedback](../concepts/baryonic-feedback.md) — Radio-mode mechanical AGN feedback balancing ICM radiative cooling in cluster cores.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint Chandra X-ray, SPT SZ, and ATCA radio analysis to measure cooling and feedback without direct cavity detections.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cluster galaxies hosting the radio AGN and defining the deprojection center.
- [NFW / gNFW Profile](../concepts/nfw-profile.md) — Generalized NFW parametric model used for the ICM pressure profile in joint X-ray/SZ fits.
- [Bayesian Inference / MCMC](../concepts/bayesian-inference.md) — MCMC modeling of ATCA 2D Gaussian sources and Bayesian forward fitting of ICM density profiles.

## Limitations & Caveats
- **Non-evolving radio-to-cavity scaling:** The cavity power estimates assume that the low-redshift Cavagnolo et al. (2010) $P_{\mathrm{cav}}$–$P_{1.4~\mathrm{GHz}}$ relation does not evolve with redshift, and inherit its large intrinsic scatter ($\sigma = 0.78~\mathrm{dex}$).[^raw]
- **Single-band radio extrapolations:** Only 11 of 48 clusters have multi-frequency (2, 5, 9 GHz) ATCA data; the remaining 37 rely on the sample-mean spectral index $\alpha = 1.12 \pm 0.06$ applied to 2 GHz measurements or upper limits.[^raw]
- **Low X-ray counts at high redshift:** The 12 highest-redshift clusters average only $\sim 180$ ICM X-ray counts, preventing direct X-ray temperature measurements and requiring joint X-ray/SZ modeling with fixed metallicity $Z = 0.3~Z_\odot$.[^raw]
- **AGN vs. CC/NCC timescale interpretation:** Explaining high $P_{\mathrm{cav}}/L_{\mathrm{cool}}$ values in disturbed NCC clusters via differing feedback and core-disruption timescales requires deeper X-ray data and dedicated simulations to test.[^raw]

## Key Figures
- `M_z_plane.pdf` — Mass-redshift distribution of the 48 SPT clusters (27 CC, 21 NCC) compared with low-$z$ cavity samples and Fakhouri et al. (2010) progenitor selection tracks.[^raw]
- `ATCA_analysis.pdf` — 2, 5, and 9 GHz ATCA data, 2D Gaussian models, residuals, and best-fit power-law SED for SPT-CLJ0307-6225.[^raw]
- `redshift_evol.pdf` — Redshift evolution of $\log(P_{\mathrm{cav}}/L_{\mathrm{cool}})$ for the 27 CC clusters, NCC clusters, and low-$z$ comparison samples, with best-fit log-normal confidence regions.[^raw]
- `high_Pcav_Lcool.pdf` — Diagnostic figure illustrating high-$P_{\mathrm{cav}}/L_{\mathrm{cool}}$ systems in the sample.[^raw]
- `SPT_2245_CXO_ATCA_DES.pdf` — Multiwavelength Chandra, ATCA, and optical view of SPT-CLJ2245-6206, highlighted as the highest-$P_{\mathrm{cav}}/L_{\mathrm{cool}}$ system.[^raw]

[^raw]: Ruppin, F. (2023). "Redshift Evolution of the Feedback-Cooling Equilibrium in the Core of 48 SPT Galaxy Clusters: A Joint Chandra-SPT-ATCA Analysis." 2023ApJ...948...49R.
