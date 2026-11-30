---
type: Source
title: "μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses"
description: "Blinded stacked weak-lensing mass calibration of the stellar-mass-based proxy μ_⋆ for 6,124 DES Y1 redMaPPer clusters over 0.1 ≤ z < 0.65."
tags: ["cluster-cosmology", "weak-lensing", "stellar-mass", "author-selection"]
author_selection: true
aliases: ["2020MNRAS.498.5450P", "2006.10162"]
bibcode: "2020MNRAS.498.5450P"
arxiv: "2006.10162"
doi: "10.48550/arXiv.2006.10162"
year: 2020
first_author: "Pereira, M. E. S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.498.5450P"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.498.5450P"
    title: "μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses"
    author: "human:pereira"
    last_modified: "2020-01-01T00:00:00Z"
---

# Pereira (2020): μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses

## Summary

This paper presents a blinded stacked weak-lensing mass calibration of the stellar-mass-based cluster mass proxy $\mu_\star$ for redMaPPer galaxy clusters in the Dark Energy Survey Year 1 (DES Y1) SPT region.[^raw] Using 6,124 clusters with optical richness $\lambda > 20$, redshift $0.1 \leqslant z < 0.65$, and $\mu_\star < 5.5 \times 10^{13}\,\mathrm{M}_\odot$ split into 12 $(\mu_\star, z)$ subsets, the analysis extends $\mu_\star$ calibration beyond the $z = 0.33$ limit of earlier SDSS Stripe 82 work.[^raw]

For each cluster, $\mu_\star$ is computed via the modular `vt-clustertools` pipeline by summing Bayesian Model Averaging (BMA) stellar masses $M_{\star, i}$ weighted by membership probabilities $P_{\mathrm{mem}} = P_z P_r$ within $3\,\mathrm{Mpc}$.[^raw] Stacked weak-lensing profiles are measured with the DES Y1 METACALIBRATION shear catalogue and BPZ photometric redshifts, while accounting for shear and photo-$z$ errors, miscentring, boost factors, deviations from the NFW profile, halo triaxiality, and projection effects.[^raw]

The resulting joint mass–$\mu_\star$–$z$ scaling relation yields $M_0 = (1.14 \pm 0.07) \times 10^{14}\,\mathrm{M}_\odot$ (combining statistical and systematic errors), slope $F_{\mu_\star} = 0.76 \pm 0.06$, and redshift evolution $G_z = -1.14 \pm 0.37$.[^raw] The authors discuss $\mu_\star$ as a colour-independent complement to richness $\lambda$ for probing low-mass/low-$z$ ($\lambda < 20$) and high-redshift ($z \sim 1$) regimes and for testing projection effects in cluster cosmology.[^raw]

## Key Claims & Measurements

- **Cluster sample:** 6,124 DES Y1 redMaPPer v6.4.17 volume-limited clusters in the SPT region ($1,321\,\mathrm{deg}^2$) with $\lambda > 20$, $0.1 \leqslant z < 0.65$, and $\mu_\star < 5.5 \times 10^{13}\,\mathrm{M}_\odot$, binned into 12 $(\mu_\star, z)$ subsets.[^raw]
- **Shear and photo-$z$ data:** DES Y1 METACALIBRATION shape catalogue with effective source density $6.28\,\mathrm{arcmin}^{-2}$, paired with single-epoch METACALIBRATION and multi-epoch MOF BPZ photometric redshift catalogues.[^raw]
- **Mass–$\mu_\star$–$z$ scaling relation (abstract combined errors):** $M_0 = (1.14 \pm 0.07) \times 10^{14}\,\mathrm{M}_\odot$, $F_{\mu_\star} = 0.76 \pm 0.06$, and $G_z = -1.14 \pm 0.37$ at pivot $\mu_{\star,0} = 5.16 \times 10^{12}\,\mathrm{M}_\odot$ and $z_{\mathrm{piv}} = 0.35$ (assuming flat $\Lambda$CDM with $\Omega_m = 0.3$ and $h = 1$).[^raw]
- **Statistical vs. systematic error budget:** $M_0 = (1.14 \pm 0.05\,\mathrm{stat.} \pm 0.05\,\mathrm{sys.}) \times 10^{14}\,h^{-1}\mathrm{M}_\odot$, $F_{\mu_\star} = 0.76 \pm 0.01\,\mathrm{stat.} \pm 0.06\,\mathrm{sys.}$, and $G_z = -1.14 \pm 0.04\,\mathrm{stat.} \pm 0.38\,\mathrm{sys.}$.[^raw]
- **Consistency with previous low-$z$ calibration:** Consistent within $\sim 2\sigma$ with the SDSS Stripe 82 + CS82 redMaPPer calibration ($230$ clusters at $0.1 < z < 0.33$), which found a slope of $1.74 \pm 0.62$ without redshift evolution.[^raw]
- **Redshift evolution interpretation:** The difference in $\mu_\star$ at fixed halo mass between the lowest and highest redshift bins is $\sim 0.1\text{--}0.2\,\mathrm{dex}$, which is comparable to the intrinsic scatter in stellar mass at fixed halo mass and suggests the inferred $G_z$ evolution may not be physically significant.[^raw]
- **Richness selection effects:** Tests on DES Buzzard mock catalogues and refitting the DES Y1 data after removing the lowest $\mu_\star$ bin show that selection effects from the $\lambda > 20$ cut are negligible for the recovered scaling relation.[^raw]

## Key Equations & Formalism

- **Membership probability** for a galaxy within $3\,\mathrm{Mpc}$ of a cluster centre:
  $$P_{\mathrm{mem}} = P_z P_r$$
  where $P_z$ is the galaxy photometric redshift probability integrated within $\Delta z = 0.1$ around the cluster redshift and $P_r$ assumes a projected NFW radial profile with fixed concentration $c = 3$.[^raw]

- **Stellar-mass-based proxy $\mu_\star$**:
  $$\mu_{\star} = \sum_{i} P_{\mathrm{mem},i} M_{\star,i}$$
  where $M_{\star,i}$ is the BMA stellar mass of galaxy $i$ evaluated at the host cluster redshift $z_j$.[^raw]

- **Joint mass–$\mu_\star$–$z$ scaling relation**:
  $$\langle M_{200c} | \mu_{\star}, z \rangle = M_0 \left(\frac{\mu_{\star}}{5.16\times 10^{12}\,\mathrm{M_{\odot}}}\right)^{F_{\mu_{\star}}} \left(\frac{1+z}{1.35}\right)^{G_z}$$
  where $M_0$ is the halo mass normalization at the pivot $\mu_\star = 5.16 \times 10^{12}\,\mathrm{M}_\odot$ and $z = 0.35$, $F_{\mu_\star}$ is the $\mu_\star$ slope, and $G_z$ is the redshift-evolution exponent.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mu_\star$ | Membership-weighted total cluster stellar mass proxy | $\mathrm{M}_\odot$ |
| $\lambda$ | redMaPPer optical richness (sum of red-sequence membership probabilities) | dimensionless |
| $M_{200c}$ | Spherical overdensity halo mass within $r_{200}$ ($200\,\rho_{\mathrm{crit}}$) | $h^{-1}\mathrm{M}_\odot$ (with $h=1$) |
| $M_0$ | Normalization of the $\langle M_{200c} \mid \mu_\star, z \rangle$ relation at pivot | $10^{14}\,\mathrm{M}_\odot$ |
| $F_{\mu_\star}$ | Power-law slope of halo mass with $\mu_\star$ | dimensionless |
| $G_z$ | Power-law exponent of $(1+z)/1.35$ redshift evolution | dimensionless |
| $P_{\mathrm{mem}}$ | Galaxy cluster membership probability ($P_z P_r$) | dimensionless |
| $M_{\star,i}$ | Individual member galaxy stellar mass from BMA at host $z_j$ | $\mathrm{M}_\odot$ |
| $z_\lambda$ | redMaPPer cluster photometric redshift | dimensionless |
| $R_\lambda$ | redMaPPer richness-dependent projected aperture $(\lambda/100)^{0.2}$ | $h^{-1}\mathrm{Mpc}$ |
| $c$ | NFW concentration parameter (fixed at $c=3$ for $P_r$) | dimensionless |
| $\sigma_{\mu_\star|\lambda}$ | Scatter in $\mu_\star$ at fixed richness ($\sim 0.25\,\mathrm{dex}$ for $\lambda > 5$) | $\mathrm{dex}$ |

## Data, Mocks & Tools Used

- [DES Year 1](../entities/des-y1.md) — Provided the SPT-region ($1,321\,\mathrm{deg}^2$) imaging, BPZ photometric redshift catalogues, and METACALIBRATION weak-lensing shape catalogue.[^raw]
- [redMaPPer](../entities/redmapper.md) — Version 6.4.17 volume-limited cluster catalogue ($\lambda > 20$, $0.1 \leqslant z < 0.65$) used as the input cluster sample.[^raw]
- [Buzzard](../entities/buzzard.md) — Mock galaxy catalogues used to test $\lambda > 20$ selection effects on the $\mu_\star$ mass calibration.[^raw]
- **vt-clustertools** (`entities/vt-clustertools`, candidate) — Modular pipeline used to assign $P_{\mathrm{mem}}$, compute BMA stellar masses, and evaluate $\mu_\star$.[^raw]
- [METACALIBRATION](../entities/metacalibration.md) — Shear estimation algorithm applied to $riz$ DES Y1 images to construct the lensing source catalogue.[^raw]
- [ngmix](../entities/ngmix.md) — Single-Gaussian model-fitting code underlying the DES Y1 METACALIBRATION shear estimates.[^raw]
- [BPZ](../entities/bpz.md) — Template-based photometric redshift code used for source selection, weighting, and $P(z)$ distributions.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent 5,000 $\mathrm{deg}^2$ optical imaging survey using DECam on the 4m Blanco Telescope.[^raw]
- [DES Year 1](../entities/des-y1.md) — Primary observational dataset for cluster selection, photo-$z$, and shear measurements.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder providing the input catalogue and $\lambda$, $z_\lambda$, and $P_{\mathrm{cen}}$.[^raw]
- [Buzzard](../entities/buzzard.md) — DES synthetic mock catalogues used to assess selection bias and stellar-mass scaling slopes.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 cluster sample used in the prior low-$z$ ($0.1 < z < 0.33$) $\mu_\star$ calibration.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Footprint overlapping the $1,321\,\mathrm{deg}^2$ DES Y1 SPT region analyzed here.[^raw]

## Concepts Covered

- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Extended to a joint mass–$\mu_\star$–$z$ scaling relation calibrated via stacked weak lensing.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Stacked tangential weak-lensing signal modelled across 12 $(\mu_\star, z)$ bins to infer mean cluster masses.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer $\lambda$, used to select the $\lambda > 20$ sample and compared against the colour-independent $\mu_\star$ proxy.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Tested for $\lambda$-selected clusters binned in $\mu_\star$ using Buzzard mocks and low-$\mu_\star$ bin removal.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Motivated as a key systematic in $\lambda$-selected samples that $\mu_\star$ can help test and mitigate.[^raw]
- [Miscentring](../concepts/miscentering.md) — Included as a systematic component in the stacked weak-lensing mass model.[^raw]
- [Halo Model](../concepts/halo-model.md) — Weak-lensing halo modelling accounting for deviations from NFW, triaxiality, and projection effects.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological context for calibrating alternative, colour-independent mass proxies.[^raw]

## Limitations & Caveats

- **Intra-cluster light (ICL) excluded:** The $\mu_\star$ proxy sums individual member galaxy stellar masses and does not include diffuse ICL, which can contribute up to 40% of total cluster stellar mass in simulations.[^raw]
- **Fixed NFW concentration in membership:** The radial membership probability $P_r$ assumes a projected NFW profile with fixed $c = 3$ within $3\,\mathrm{Mpc}$.[^raw]
- **Red-sequence pre-selection:** Although $\mu_\star$ includes both red and blue galaxies, the underlying DES Y1 sample is still pre-selected with redMaPPer $\lambda > 20$ and $0.1 \leqslant z < 0.65$ (set by the spectroscopic training limit), leaving $\lambda < 20$ and $z \sim 1$ regimes for future work.[^raw]
- **Simple redshift-evolution parameterization:** A single power-law $(1+z)^{G_z}$ model is used given current statistical uncertainties; larger DES datasets will require testing redshift-dependent slope and scatter.[^raw]

## Key Figures

- `mu_x_z_nomucut.pdf` — Redshift–$\mu_\star$ distribution and normalized projected histograms for the full DES Y1 $\lambda > 5$ catalogue and the $\lambda > 20$, $0.1 \leqslant z < 0.65$ analysis subsample.[^raw]
- `N_x_z_SDSS_x_DES_nomucut.pdf` — Comparison of the normalized redshift distributions of the 230 SDSS Stripe 82 clusters ($z < 0.33$) and the 6,124 DES Y1 clusters ($0.1 \leqslant z < 0.65$).[^raw]
- `DS_rm_mu_star_final_newmucut_withBF.pdf` — Stacked weak-lensing $\Delta\Sigma$ measurements and model fits with boost factors across the $(\mu_\star, z)$ bins.[^raw]
- `Boost_Factor_zlow_m0.pdf` — Cluster-member contamination boost-factor profile for the low-redshift, lowest-$\mu_\star$ bin.[^raw]
- `photo_z_bias.pdf` — Photometric redshift bias correction diagnostic for the lensing source sample.[^raw]
- `C_calibration_with_intrinsic_scatter_lnV_range0-2_2-5_colored.pdf` — Model calibration and intrinsic scatter validation.[^raw]
- `C_mass_sims.pdf` — Simulation-based calibration check of weak-lensing mass recovery.[^raw]
- `cross_corr_mustary1.pdf` — Cross-correlation / selection check for the DES Y1 $\mu_\star$ sample.[^raw]
- `mass_calchain_flatprior_corner_zpivot035_C_Full_logM0.pdf` — Posterior corner plot for the joint mass–$\mu_\star$–$z$ scaling relation parameters at $z_{\mathrm{piv}} = 0.35$.[^raw]
- `final_unblinded_mass_calibration_mu_star_m200m.pdf` — Final unblinded weak-lensing mass calibration scaling relation.[^raw]

[^raw]: Pereira, M. E. S. (2020). "μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses." 2020MNRAS.498.5450P.
