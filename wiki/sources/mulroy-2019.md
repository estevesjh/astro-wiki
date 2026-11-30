---
type: Source
title: "LoCuSS: Scaling relations between galaxy cluster mass, gas, and stellar content"
description: "Hierarchical Bayesian calibration of 10 multiwavelength gas and stellar scaling relations against Subaru weak-lensing masses for 41 X-ray-selected LoCuSS clusters at 0.15 < z < 0.30."
tags: ["cluster-cosmology", "scaling-relations", "weak-lensing"]
aliases: ["2019MNRAS.484...60M", "1901.11276"]
bibcode: "2019MNRAS.484...60M"
arxiv: "1901.11276"
doi: ""
year: 2019
first_author: "Sarah L. Mulroy"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.484...60M"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.484...60M"
    title: "LoCuSS: Scaling relations between galaxy cluster mass, gas, and stellar content"
    author: "human:mulroy"
    last_modified: "2019-01-01T00:00:00Z"
---

# Sarah L. Mulroy (2019): LoCuSS: Scaling relations between galaxy cluster mass, gas, and stellar content

## Summary
This paper presents a simultaneous hierarchical Bayesian analysis of galaxy cluster scaling relations between weak-lensing mass ($M_{500}$) and 10 multiwavelength observables probing both the intracluster medium (ICM) and stellar content.[^raw] Applied to a sample of 41 X-ray-luminous clusters at $0.15 < z < 0.30$ from the Local Cluster Substructure Survey (LoCuSS) "High-$L_X$" sample, the model explicitly incorporates the RASS X-ray luminosity ($L_{X,\mathrm{RASS}}$) selection function alongside intrinsic property covariance and full measurement error covariance.[^raw]

The dataset combines Subaru/Suprime-Cam weak-lensing masses as the reference mass scale with X-ray measurements from *Chandra* and *XMM-Newton* ($L_X$, $T_X$, $M_{\rm gas}$, $Y_X$), Sunyaev-Zel'dovich (SZ) measurements from SZA and *Planck* ($Y_{\rm SZA}$, $Y_{\rm Pl}$), and optical/near-infrared observables from UKIRT, SDSS, and Subaru ($L_{\rm BCG}$, $L_K$, and optical richness).[^raw] All gas-probing scaling relations are found to be slightly shallower than self-similar expectations at the $1\text{--}2\sigma$ level, while the stellar fraction decreases with halo mass and shows a modest dependence on central cluster entropy.[^raw]

## Key Claims & Measurements
- **Sample & Cosmology:** 41 clusters at $0.15 < z < 0.30$ ($\langle z \rangle = 0.22$) selected from RASS (BCS, eBCS, REFLEX) with $n_H < 7 \times 10^{20}\,\mathrm{cm}^{-2}$, $-25^\circ < \delta < +65^\circ$, $L_{X,\mathrm{RASS}} E(z)^{-1} > 4.4 \times 10^{44}\,\mathrm{erg\,s^{-1}}$ ($0.15 < z \le 0.24$), and $L_{X,\mathrm{RASS}} E(z)^{-1} > 7.0 \times 10^{44}\,\mathrm{erg\,s^{-1}}$ ($0.24 < z < 0.30$), assuming $\Omega_{\rm M} = 0.3$, $\Omega_\Lambda = 0.7$, and $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^raw]
- **Scaling Relation Parameters:** Reports 30 scaling relation parameters (intercepts, slopes, and intrinsic scatters) for 10 properties, as well as posterior mass estimates ($M_{\rm post}$) for all 41 clusters.[^raw]
- **Gas Scaling Slopes:** All relations probing the intracluster gas ($L_{X,\mathrm{RASS}}$, $L_X$, $T_X$, $M_{\rm gas}$, $Y_X$, $Y_{\rm SZA}$, $Y_{\rm Pl}$) are slightly shallower than self-similar predictions at the $1\text{--}2\sigma$ level, in moderate tension with prior measurements.[^raw]
- **Lowest-Scatter Probes:** $K$-band luminosity ($L_K$) has the lowest intrinsic scatter with a 95th percentile of $0.16$, while gas mass ($M_{\rm gas}$) is the lowest-scatter gas probe with a fractional intrinsic scatter of $0.16 \pm 0.03$.[^raw]
- **Stellar Fraction vs. Mass:** Integrated optical observables ($L_K$ and optical richness) agree well with slopes of $\sim 0.75$, indicating that the stellar fraction and star-forming efficiency decrease with increasing cluster halo mass.[^raw]
- **Central Entropy & Dynamical State:** No distinction is found between core-excised X-ray ($L_X$, $T_X$) or high-resolution SZ ($Y_{\rm SZA}$) scaling relations for clusters with different central entropy $K(<20\,\mathrm{kpc})$.[^raw] However, higher-entropy clusters show higher stellar fractions (positive residuals in $L_K$ and richness) at modest significance, and *Planck* $Y_{\rm Pl}$ residuals correlate with $K(<20\,\mathrm{kpc})$ and gas morphology indicators due to profile-assumption overestimation in disturbed non-cool-core clusters.[^raw]
- **Selection-Variable Correlations ($r_{a, L_{X,\mathrm{RASS}}}$):** Intrinsic correlation coefficients with $L_{X,\mathrm{RASS}}$ are $0.43^{+0.15}_{-0.19}$ ($L_X$), $0.33^{+0.21}_{-0.25}$ ($T_X$), $0.24^{+0.21}_{-0.24}$ ($M_{\rm gas}$), $0.44^{+0.16}_{-0.21}$ ($Y_X$), $0.57^{+0.17}_{-0.24}$ ($Y_{\rm SZA}$), $0.18^{+0.20}_{-0.23}$ ($Y_{\rm Pl}$), $0.12^{+0.21}_{-0.23}$ ($L_{\rm BCG}$), $-0.07^{+0.58}_{-0.47}$ ($L_K$), and $-0.30^{+0.24}_{-0.21}$ (richness).[^raw]
- **Selection & Error-Covariance Validation:** Tests on 1000 mock datasets (generated with `hmf`) demonstrate that neglecting selection effects (e.g., Ordinary Least Squares or Kelly 2007) biases the selection-variable slope shallow ($L_{X,\mathrm{RASS}}$ slope drops to $0.47^{+0.23}_{-0.23}$ under Kelly 2007) and underestimates intrinsic scatter, while omitting off-diagonal error covariance degrades accuracy on non-selection observables.[^raw]

## Key Equations & Formalism
- **Hubble Parameter Evolution:**
  $$E(z) \equiv \frac{H(z)}{H_0} = \sqrt{\Omega_{\rm M}(1+z)^3 + \Omega_\Lambda}$$
  used to scale the RASS luminosity selection thresholds across $0.15 < z < 0.30$.[^raw]
- **RASS Selection Thresholds:**
  $$L_{X,\mathrm{RASS}} E(z)^{-1} > 4.4 \times 10^{44}\,\mathrm{erg\,s^{-1}} \quad (0.15 < z \le 0.24), \qquad L_{X,\mathrm{RASS}} E(z)^{-1} > 7.0 \times 10^{44}\,\mathrm{erg\,s^{-1}} \quad (0.24 < z < 0.30)$$
  defining the sole physical selection criterion of the sample.[^raw]
- **SZ Generalized NFW Pressure Profile Scale Radius:**
  $$r_{\rm s} = \frac{r_{500}}{c_{500}}, \qquad c_{500} = 1.81$$
  where weak-lensing $r_{500,\rm WL}$ values and uncertainties define a Gaussian prior on $r_{\rm s}$ when fitting SZA interferometric visibilities with the Nagai et al. (2007) / Planck (2013) pressure profile.[^raw]
- **Observable Parameterization:** Each observable $S_a$ is characterized by an intercept $\exp(\pi_a)$, slope $\alpha_a$, intrinsic scatter $\sigma_{a|\mu}$, and correlation coefficient $r_{a, L_{X,\mathrm{RASS}}}$ with the selection variable.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$, $r_{500}$ | Spherical mass and radius enclosing $500\,\rho_{\rm crit}(z)$ | $10^{14}\,M_\odot$, $\mathrm{Mpc}$ |
| $M_{\rm WL}$, $r_{500,\rm WL}$ | Subaru/Suprime-Cam weak-lensing mass and radius | $10^{14}\,M_\odot$, $\mathrm{Mpc}$ |
| $M_{\rm post}$ | Posterior cluster mass from hierarchical Bayesian model | $10^{14}\,M_\odot$ |
| $L_{X,\mathrm{RASS}}$ | RASS [0.1–2.4] keV soft-band X-ray luminosity (non-core-excised) | $10^{44}\,\mathrm{erg\,s^{-1}}$ |
| $L_X$ | Core-excised [0.15–1]$r_{500,\rm WL}$ bolometric [0.7–10] keV luminosity | $\mathrm{erg\,s^{-1}}$ |
| $T_X$ | Core-excised [0.15–1]$r_{500,\rm WL}$ average ICM gas temperature | $\mathrm{keV}$ |
| $M_{\rm gas}$ | ICM gas mass within $r_{500,\rm WL}$ | $M_\odot$ |
| $Y_X$ | X-ray integrated pressure proxy ($M_{\rm gas} T_X$) | $M_\odot\,\mathrm{keV}$ |
| $Y_{\rm SZA}$, $Y_{\rm Pl}$ | SZ Comptonization parameter from SZA and *Planck* | $\mathrm{Mpc}^2$ |
| $L_{\rm BCG}$, $L_K$ | BCG luminosity and total cluster $K$-band luminosity | $L_\odot$ |
| $\exp(\pi_a)$, $\alpha_a$, $\sigma_{a|\mu}$ | Scaling relation intercept, slope, and intrinsic scatter for observable $S_a$ | dimensionless |
| $r_{a, L_{X,\mathrm{RASS}}}$ | Intrinsic correlation coefficient between $S_a$ and $L_{X,\mathrm{RASS}}$ | dimensionless |
| $K(<20\,\mathrm{kpc})$ | Central ICM entropy within 20 kpc | $\mathrm{keV\,cm^2}$ |
| $c_{\rm SB}$, $\langle w \rangle$, $\Delta M_{1,2}$ | Surface brightness concentration, centroid shift, and magnitude gap | dimensionless / $r_{500}$ / mag |

## Data, Mocks & Tools Used
- [LoCuSS](../entities/locuss.md) — 41-cluster "High-$L_X$" sample ($0.15 < z < 0.30$) providing the multiwavelength dataset.[^raw]
- [RASS](../entities/rass.md) / [ROSAT](../entities/rosat.md) — BCS, eBCS, and REFLEX catalogs used for [0.1–2.4] keV $L_{X,\mathrm{RASS}}$ selection.[^raw]
- [Subaru](../entities/subaru.md) — Suprime-Cam weak-lensing shear profiles and NFW masses ($M_{500}$).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) & [XMM-Newton](../entities/xmm-newton.md) — ACIS-I/S and EPIC observations for $L_X$, $T_X$, $M_{\rm gas}$, and $Y_X$.[^raw]
- **Sunyaev-Zel'dovich Array (SZA)** (`entities/sza`, candidate) — 27–35 GHz interferometric SZ measurements ($Y_{\rm SZA}$) for 30 clusters.[^raw]
- [Planck Collaboration](../entities/planck.md) — SZ Comptonization measurements ($Y_{\rm Pl}$) and generalized NFW pressure profile parameters ($c_{500} = 1.81$).[^raw]
- **United Kingdom Infrared Telescope (UKIRT)** (`entities/ukirt`, candidate), [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), and **Multiple Mirror Telescope (MMT)** (`entities/mmt`, candidate) — optical/NIR photometry and spectroscopy ($L_K$, $L_{\rm BCG}$, optical richness).[^raw]
- **NVSS** (`entities/nvss`, candidate) & **FIRST** (`entities/first`, candidate) — 1.4 GHz radio catalogs used to model point-source contamination within 2 arcmin of SZA cluster centers.[^raw]
- **hmf** (`entities/hmf`, candidate) — used to generate 1000 mock datasets for validating the hierarchical Bayesian regression.[^raw]

## Entities Mentioned
- [LoCuSS](../entities/locuss.md) — parent cluster survey
- [ROSAT](../entities/rosat.md) — X-ray observatory
- [RASS](../entities/rass.md) — selection survey (BCS, eBCS, REFLEX)
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up observatory
- [XMM-Newton](../entities/xmm-newton.md) — X-ray follow-up observatory
- [Subaru](../entities/subaru.md) — Suprime-Cam weak-lensing and optical observations
- **Sunyaev-Zel'dovich Array (SZA)** (`entities/sza`, candidate) — 30 GHz interferometric SZ facility
- [Planck Collaboration](../entities/planck.md) — all-sky SZ measurements and pressure profile prior
- **United Kingdom Infrared Telescope (UKIRT)** (`entities/ukirt`, candidate) — WFCAM near-infrared $K$-band imaging
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical photometry
- **Multiple Mirror Telescope (MMT)** (`entities/mmt`, candidate) — Hectospec spectroscopy
- **NVSS** (`entities/nvss`, candidate) — 1.4 GHz radio point-source catalog
- **FIRST** (`entities/first`, candidate) — 1.4 GHz radio point-source catalog
- **hmf** (`entities/hmf`, candidate) — halo mass function mock-generation code

## Concepts Covered
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — simultaneous joint calibration of X-ray, SZ, and optical observables against weak-lensing mass
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — optical richness and $L_K$ scaling with $M_{500}$ (slope $\sim 0.75$)
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness as an integrated stellar mass/light proxy
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — NFW shear-profile weak-lensing masses ($M_{\rm WL}$) as unbiased reference masses
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — comparison of weak-lensing mass calibration against hydrostatic $Y_X - M_{500}$ relations
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — general selection-bias modeling (applied here to X-ray $L_{X,\mathrm{RASS}}$ selection)
- [Halo Mass Function](../concepts/halo-mass-function.md) — underlying mass distribution in the hierarchical Bayesian likelihood and `hmf` mock tests
- [NFW Profile](../concepts/nfw-profile.md) — mass profile for weak-lensing fits and generalized NFW profile for SZA SZ fits
- [Bayesian Inference](../concepts/bayesian-inference.md) — hierarchical Bayesian regression with full error covariance and selection modeling
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — $L_{\rm BCG}$ scaling and correlation with magnitude gap $\Delta M_{1,2}$

## Limitations & Caveats
- **Small Sample Size:** Results are limited by the 41-cluster sample size, particularly for SZA measurements where 9 fields are contaminated by extended 30 GHz radio sources and 2 low-mass clusters are non-detections.[^raw]
- **Weak-Lensing Mass Assumption:** Weak-lensing masses from Okabe & Smith (2016) have $\sim 4$ per cent ensemble calibration systematics and are assumed unbiased in the mean relative to true halo mass.[^raw]
- **$Y_X$ Iteration Dependence:** $Y_X$ is evaluated iteratively using hydrostatic $Y_X\text{--}M_{500}$ relations (Arnaud et al. 2010 for *XMM-Newton*, Vikhlinin et al. 2009 for *Chandra*) rather than within $r_{500,\rm WL}$, so any bias in those relations propagates into $Y_X$, and two ACIS-S clusters lack $Y_X$ measurements.[^raw]
- **High-Mass Regime:** The sample probes only X-ray-luminous, massive clusters ($L_{X,\mathrm{RASS}} E(z)^{-1} > 4.4 \times 10^{44}\,\mathrm{erg\,s^{-1}}$); lower-mass clusters are needed to fully establish how stellar fraction depends on dynamical state.[^raw]

## Key Figures
- `plot_LxE-1_z_distribution.pdf` — $L_{X,\mathrm{RASS}} E(z)^{-1}$ vs. redshift distribution of the 41 selected LoCuSS clusters alongside (e)BCS and REFLEX completeness limits.[^raw]
- `normY.pdf`, `normZ.pdf` — posterior distributions of best-fit normalization parameters across 1000 mock datasets comparing OLS, Kelly (2007), full hierarchical Bayesian, and diagonal-error-covariance hierarchical Bayesian methods.[^raw]
- `res_Lxrass_appendix.pdf`, `res_Lx_appendix.pdf`, `res_Mgas_appendix.pdf`, `res_Lbcg_appendix.pdf`, `res_Lk_appendix.pdf` — normalized scaling-relation residuals versus surface brightness concentration ($c_{\rm SB}$), centroid shift ($\langle w \rangle$), BCG–centroid separation ($\Delta^{\rm BCG}_{\rm centroid}$), and magnitude gap ($\Delta M_{1,2}$), colored by central entropy $K(<20\,\mathrm{kpc})$.[^raw]
- `res_Lxrass_entropy.pdf`, `res_Lx_entropy.pdf`, `res_Lbcg_entropy.pdf`, `res_Lk_entropy.pdf` — scaling-relation residuals versus central entropy $K(<20\,\mathrm{kpc})$ for $L_{X,\mathrm{RASS}}$, $L_X$, $L_{\rm BCG}$, and $L_K$.[^raw]
- `individual_cluster_deviations.pdf` — unstacked normalized residuals across observables for all 41 clusters ordered by increasing $M_{\rm WL}$ and colored by $K(<20\,\mathrm{kpc})$.[^raw]
- `mass-posterior.pdf`, `pdf_Lk_sigma.pdf` — posterior mass comparison and $L_K$ intrinsic scatter probability distribution extracted in the raw directory.[^raw]

[^raw]: Sarah L. Mulroy (2019). "LoCuSS: Scaling relations between galaxy cluster mass, gas, and stellar content." 2019MNRAS.484...60M.
