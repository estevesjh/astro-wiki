---
type: Source
title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
description: "First weak-lensing mass calibration of AMICO-detected galaxy clusters in KiDS-DR3 data across 0.1 <= z < 0.6, establishing scaling relations for both AMICO amplitude A and richness lambda*."
tags: ["weak-lensing", "cluster-cosmology", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2019MNRAS.484.1598B", "1810.02827"]
bibcode: "2019MNRAS.484.1598B"
arxiv: "1810.02827"
doi: "10.48550/arXiv.1810.02827"
year: 2019
first_author: "Bellagamba, Fabio"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.484.1598B"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.484.1598B"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba"
    last_modified: "2019-01-01T00:00:00Z"
---

# Bellagamba (2019): AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration

## Summary
Bellagamba et al. (2019) present the first weak-lensing mass calibration of galaxy clusters detected by the Adaptive Matched Identifier of Clustered Objects (AMICO) algorithm in the third Data Release of the Kilo-Degree Survey (KiDS-DR3). Starting from 8092 candidate detections at $z < 0.8$ over $440\ \mathrm{deg}^2$, the authors analyze 6962 clusters in the redshift range $0.1 \le z < 0.6$ (split into three redshift bins: $0.1 \le z < 0.3$, $0.3 \le z < 0.45$, and $0.45 \le z < 0.6$) using `lensfit` $r$-band shear measurements over an effective area of $360.3\ \mathrm{deg}^2$ and `BPZ` four-band ($ugri$) photometric redshifts.[^raw]

Because individual cluster weak-lensing signal-to-noise ratios are low, the authors stack tangential shear profiles to measure the excess surface mass density $\Delta\Sigma(R)$ across bins of redshift and two optical mass proxies: the AMICO amplitude $A$ (galaxy abundance in units of the input cluster model) and the richness $\lambda^*$ (sum of AMICO membership probabilities within $R < R_{200}$ and $m < m_* + 1.5$). Background galaxies ($n_{\mathrm{eff}} \sim 3.15\ \mathrm{arcmin}^{-2}$) are selected using a combination of photo-$z$ quality cuts and colour cuts to minimize foreground and cluster-member dilution.[^raw]

For each stacked bin, the $\Delta\Sigma(R)$ profile is fitted over $0.2 \le R \le 3\ \mathrm{Mpc}/h$ using a truncated NFW profile plus a 2-halo term, marginalizing over concentration and miscentring via `MultiNest` nested sampling while propagating systematic uncertainties from background contamination, photo-$z$ errors, and multiplicative shear bias. The resulting power-law scaling relations extend down to $M_{200,\mathrm{c}} \sim 2 \times 10^{13}\,M_\odot/h$ at $z=0.2$ and $\sim 5 \times 10^{13}\,M_\odot/h$ at $z=0.5$, with steeper logarithmic slopes ($\sim 2.0$ for $A$ and $\sim 1.7$ for $\lambda^*$) than typical red-sequence richness finders due to AMICO's fixed-aperture kernel.[^raw]

## Key Claims & Measurements
- **Cluster and shear sample:** 6962 AMICO clusters at $0.1 \le z < 0.6$ (with a $-0.02(1+z)$ redshift bias correction applied) are calibrated against $\sim 15$ million galaxies with `lensfit` $r$-band shapes ($n_{\mathrm{eff}} = 8.53\ \mathrm{arcmin}^{-2}$ total; $\sim 3.15\ \mathrm{arcmin}^{-2}$ after background selection) over $360.3\ \mathrm{deg}^2$ effective area.[^raw]
- **Mass-amplitude ($A$–$M_{200,\mathrm{c}}$) scaling relation:** With pivots $A_{\mathrm{piv}} = 2$ and $z_{\mathrm{piv}} = 0.35$, the fitted parameters are $\alpha = 0.114 \pm 0.038$, $\beta = 1.99 \pm 0.10$, and $\gamma = 0.73 \pm 0.63$, consistent with prior AMICO mock expectations.[^raw]
- **Mass-richness ($\lambda^*$–$M_{200,\mathrm{c}}$) scaling relation:** With pivots $\lambda^*_{\mathrm{piv}} = 30$ and $z_{\mathrm{piv}} = 0.35$, the fitted parameters are $\alpha = 0.004 \pm 0.038$, $\beta = 1.71 \pm 0.08$, and $\gamma = -1.33 \pm 0.64$.[^raw]
- **Mass reach:** The calibration spans over an order of magnitude in mass, reaching down to $M_{200,\mathrm{c}} \sim 0.2 \times 10^{14}\,M_\odot/h$ at $z = 0.2$ and $M_{200,\mathrm{c}} \sim 0.5 \times 10^{14}\,M_\odot/h$ at $z = 0.5$ (assuming flat $\Lambda$CDM with $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_{\mathrm{m}} = 0.3$).[^raw]
- **Comparison of mass proxies:** $\lambda^*$ exhibits a flatter mass slope ($\beta = 1.71 \pm 0.08$) than $A$ ($\beta = 1.99 \pm 0.10$) and is less sensitive to the assumed cluster model normalization, whereas $A$ has a simpler selection function because catalog detection is thresholded in $\mathrm{S/N} = A/\sigma_A$.[^raw]

## Key Equations & Formalism
- **AMICO amplitude estimator:**
  $$A(\vec{\theta}_{\mathrm{c}}, z_{\mathrm{c}}) \equiv \alpha^{-1}(z_{\mathrm{c}}) \sum_{i=1}^{N_{\mathrm{gal}}} \frac{M_{\mathrm{c}}(\vec{\theta}_i - \vec{\theta}_{\mathrm{c}}, m_i)\, p_i(z_{\mathrm{c}})}{N(m_i, z_{\mathrm{c}})} - B(z_{\mathrm{c}})$$
  where $M_{\mathrm{c}}$ is the cluster model density per unit magnitude and solid angle, $N$ is the noise distribution, $p_i(z)$, $\vec{\theta}_i$, and $m_i$ are the galaxy photo-$z$ PDF, sky coordinates, and $r$-band magnitude, and $\alpha(z_{\mathrm{c}}), B(z_{\mathrm{c}})$ handle normalization and background subtraction.[^raw]

- **AMICO galaxy membership probability:**
  $$P(i \in j) \equiv P_{\mathrm{f},i} \times \frac{A_j\, M_j(\vec{\theta}_i - \vec{\theta}_j, m_i)\, p_i(z_j)}{A_j\, M_j(\vec{\theta}_i - \vec{\theta}_j, m_i)\, p_i(z_j) + N(m_i, z_j)}$$
  where $P_{\mathrm{f},i}$ is the field probability of galaxy $i$ prior to defining detection $j$.[^raw]

- **Stacked excess surface mass density estimator:**
  $$\Delta\Sigma(R_j) = \left( \frac{\sum_{i \in j} (w_i \Sigma_{\mathrm{crit},i}^{-2})\, \gamma_{+,i}\, \Sigma_{\mathrm{crit},i}}{\sum_{i \in j} (w_i \Sigma_{\mathrm{crit},i}^{-2})} \right) \frac{1}{1 + K(R_j)}$$
  where $w_i$ is the `lensfit` ellipticity weight, $\gamma_{+,i}$ is the tangential shear, $\Sigma_{\mathrm{crit},i} = \frac{c^2}{4\pi G} \frac{D_{\mathrm{s}}}{D_{\mathrm{l}} D_{\mathrm{ls}}}$ is the critical surface mass density, and $K(R_j)$ corrects for multiplicative shear bias.[^raw]

- **Mass-observable scaling relation (for $O \in \{A, \lambda^*\}$):**
  $$\log \frac{M_{200}}{10^{14}\,M_\odot/h} = \alpha + \beta \log \frac{O}{O_{\mathrm{piv}}} + \gamma \log \frac{E(z)}{E(z_{\mathrm{piv}})}$$
  with $z_{\mathrm{piv}} = 0.35$, $A_{\mathrm{piv}} = 2$, and $\lambda^*_{\mathrm{piv}} = 30$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $A$ | AMICO cluster amplitude (galaxy abundance in model units) | dimensionless |
| $\lambda^*$ | AMICO richness (sum of membership probabilities within $R < R_{200}$, $m < m_* + 1.5$) | dimensionless |
| $M_{200,\mathrm{c}}$ | Halo mass enclosed within $r_{200,\mathrm{c}}$ (200 times critical density) | $M_\odot/h$ |
| $\Delta\Sigma(R)$ | Excess surface mass density $\bar{\Sigma}(<R) - \Sigma(R)$ | $M_\odot\,\mathrm{pc}^{-2}$ (or comoving/physical $h$) |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for lensing | $M_\odot\,\mathrm{pc}^{-2}$ |
| $\gamma_+$ | Tangential shear component | dimensionless |
| $P(i \in j)$ | Probability that galaxy $i$ is a member of cluster detection $j$ | dimensionless |
| $z_{\mathrm{l}}, z_{\mathrm{s}}$ | Lens (cluster) and source (background galaxy) redshifts | dimensionless |
| $w_i$ | `lensfit` galaxy ellipticity weight | dimensionless |
| $K(R_j)$ | Average multiplicative shear calibration bias correction in radial bin $j$ | dimensionless |
| $\alpha, \beta, \gamma$ | Normalization, logarithmic mass slope, and $E(z)$ evolution exponent of scaling relation | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used
- [KiDS-DR3](../entities/kids-dr3.md) — $440\ \mathrm{deg}^2$ four-band ($ugri$) optical imaging survey ($360.3\ \mathrm{deg}^2$ effective shear area) providing both the cluster catalog and weak-lensing source shapes.[^raw]
- [AMICO](../entities/amico.md) — Optimal matched-filtering cluster finder used to detect 8092 clusters and compute $A$ and $P(i \in j)$.[^raw]
- [lensfit](../entities/lensfit.md) — Likelihood-based $r$-band shape measurement pipeline producing galaxy ellipticities and weights.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian template-fitting photometric redshift code calibrated against GAMA spectroscopy ($\sigma_z \sim 0.04(1+z)$).[^raw]
- [MultiNest](../entities/multinest.md) — Bayesian nested sampling algorithm used to fit the stacked $\Delta\Sigma(R)$ profiles.[^raw]

## Entities Mentioned
- [KiDS-DR3](../entities/kids-dr3.md) — Primary optical imaging and weak-lensing dataset.[^raw]
- [AMICO](../entities/amico.md) — Cluster detection and membership probability algorithm (also selected for Euclid).[^raw]
- [Euclid](../entities/euclid.md) — Upcoming space mission for which AMICO is an official cluster detection algorithm.[^raw]
- **VLT Survey Telescope (VST) / OmegaCAM** (`entities/vst-omegacam`, candidate) — Telescope and wide-field camera conducting KiDS.[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic survey in the KiDS-N footprint used to validate `BPZ` photo-$z$ accuracy.[^raw]
- [COSMOS](../entities/cosmos.md) — Reference catalog used to motivate the colour-based background galaxy selection.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Weak-lensing survey referenced for `lensfit` and colour-cut validation.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Compared for redMaPPer weak-lensing mass calibration down to $M_{200,\mathrm{c}} \sim 0.55 \times 10^{14}\,M_\odot/h$.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder compared for richness definition and mass-richness slope ($\sim 1.12$–$1.33$).[^raw]
- **RedGOLD** (`entities/redgold`, candidate) — Optical cluster finder on CFHTLS/NGVS compared for mass-richness slope ($1.02 \pm 0.21$) and mass reach.[^raw]
- **SpARCS** (`entities/sparcs`, candidate) — Cluster sample compared for fixed-aperture richness ($N_{\mathrm{red}}$ within $500\ \mathrm{kpc}$) exhibiting a similarly steep slope.[^raw]
- **RCS2** (`entities/rcs2`, candidate) — Cluster survey compared for $N_{200}$ weak-lensing calibration down to $\sim 0.4 \times 10^{14}\,M_\odot/h$.[^raw]

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Primary stacked observable $\Delta\Sigma(R)$ measured from tangential shear.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Empirical calibration of $M_{200,\mathrm{c}}$ against both $A$ and $\lambda^*$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Definition and comparison of AMICO's model-based amplitude $A$ and probability-summed richness $\lambda^*$ without colour cuts.[^raw]
- [Halo Model](../concepts/halo-model.md) — Truncated NFW 1-halo profile plus 2-halo correlated matter term fitted over $0.2$–$3\ \mathrm{Mpc}/h$.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Marginalized in the weak-lensing profile model with wide conservative priors on the miscentred fraction.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Correlated large-scale structure enhances fixed-aperture observables for smaller clusters, steepening the mass-observable slope.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Discussed via the $\mathrm{S/N} = A/\sigma_A$ catalog detection threshold.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for empirical mass calibration of photometric cluster catalogs.[^raw]

## Limitations & Caveats
- **Redshift range restriction:** Clusters at $z < 0.1$ are excluded due to low lensing efficiency, and clusters at $z \ge 0.6$ are excluded because KiDS background source density is insufficient for robust lensing measurements.[^raw]
- **Photo-$z$ and background contamination:** Using 4-band ($ugri$) `BPZ` photo-$z$s ($\sigma_z \sim 0.04(1+z)$) requires strict photo-$z$ and colour cuts that reduce background source density from $8.53$ to $\sim 3.15\ \mathrm{arcmin}^{-2}$, while residual contamination, photo-$z$ bias, and multiplicative shear bias must be propagated as systematic uncertainties.[^raw]
- **Fixed-aperture model dependence:** Because AMICO filters with a fixed cluster-scale kernel, large clusters are truncated and small clusters receive enhanced contributions from correlated LSS, producing steeper mass-observable slopes ($\sim 1.7$–$2.0$) than adaptive-$r_{200}$ red-sequence richnesses.[^raw]
- **Wide nuisance priors:** Conservative, wide priors on halo concentration and miscentred fraction are adopted to marginalize over modelling uncertainties rather than tightly constraining structural parameters.[^raw]

## Key Figures
- `det_z_distr_wl_clean.pdf` — Redshift distribution of the AMICO KiDS-DR3 cluster sample, highlighting the excluded $z < 0.1$ and $z \ge 0.6$ bins.[^raw]
- `det_amp_distr_wl_clean.pdf` — Amplitude $A$ distribution of the analyzed cluster sample, showing the effect of the redshift-dependent $\mathrm{S/N}$ detection threshold.[^raw]
- `background_sel_hist.pdf` — Effective number density versus source redshift $z_{\mathrm{s}}$ for the full shear catalog and the photo-$z$-selected and colour-selected background samples.[^raw]
- Additional extracted figures in `raw/`: `amp_lambda_clean.pdf`, `background_lens_ratio_distr_array.pdf`, `background_lens_ratio_distr_cosmos_array.pdf`, `background_red_distr_array.pdf`, `background_red_distr_cosmos_array.pdf`, `cosmos_cont_frac.pdf`, `cross-correlation_phys.pdf`, `deltasigma_model.pdf`, `shear_prof_cross_total_clean.pdf`, `shear_prof_nov17_noh_01z03z045z06_corrz_clean_array.pdf`, `shear_prof_nov17_noh_newobs_01z03z045z06_corrz_clean_array.pdf`, `shear_prof_nov17_noh_newobs_clean_01z03_corrz_backsel.pdf`.[^raw]

[^raw]: Bellagamba, Fabio (2019). "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration." 2019MNRAS.484.1598B.
