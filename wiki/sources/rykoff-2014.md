---
type: Source
title: "redMaPPer. I. Algorithm and SDSS DR8 Catalog"
description: "Introduces the red-sequence Matched-filter Probabilistic Percolation (redMaPPer) optical cluster finder and applies it to 10,400 deg^2 of SDSS DR8 imaging to produce a catalog of 25,325 clusters over 0.08 <= z <= 0.55."
tags: ["cluster-cosmology", "cluster-finding", "redmapper", "sdss", "author-selection"]
author_selection: true
aliases: ["Rykoff2014", "2014ApJ...785..104R", "1303.3562"]
bibcode: "2014ApJ...785..104R"
arxiv: "1303.3562"
doi: "10.1088/0004-637X/785/2/104"
year: 2014
first_author: "Rykoff, E. S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014ApJ...785..104R"
sources:
  - id: "raw"
    resource: "../../raw/2014ApJ...785..104R"
    title: "redMaPPer. I. Algorithm and SDSS DR8 Catalog"
    author: "human:rykoff"
    last_modified: "2014-01-01T00:00:00Z"
---

# Rykoff (2014): redMaPPer. I. Algorithm and SDSS DR8 Catalog

## Summary

Rykoff et al. (2014) introduce **redMaPPer** (red-sequence Matched-filter Probabilistic Percolation), a multi-band red-sequence optical galaxy cluster finder designed for large photometric surveys such as [SDSS](../entities/sdss.md), [DES](../entities/des.md), and [LSST](../entities/rubin-lsst.md). Building on the optimized matched-filter richness estimator $\lambda$ of Rykoff et al. (2012, R12), the algorithm replaces single-color Gaussian filtering with a multi-color $\chi^2$ red-sequence model that uses all available photometric bands simultaneously ($\ge 3$ bands spanning the $4000\,\mathrm{\AA}$ break) and iteratively self-trains its red-sequence zero-point, tilt, and intrinsic covariance matrix from a minimal spectroscopic seed sample.[^raw]

The algorithm operates via nested iterative loops: an outer calibration loop that refines the empirical red-sequence model using high-probability cluster members ($L \ge 0.2 L_*$), and a cluster-finding stage that evaluates photometric redshifts ($\zred$, $z_\lambda$, and full $P(z)$), probabilistic central-galaxy assignments ($P_{\rm cen}$ for up to five candidate centrals), and richness $\lambda$ through likelihood-sorted percolation. It also accounts for survey masks and variable depth via a statistical richness correction factor $S = (1 - C)^{-1}$ and generates cluster-appropriate random points for large-scale structure studies.[^raw]

Applied to $10,400\,\mathrm{deg}^2$ of [SDSS](../entities/sdss.md) DR8 photometry ($56.5\times 10^6$ galaxies at $i < 21.0$), [redMaPPer](../entities/redmapper.md) produces a catalog of $25,325$ clusters ($\sim 25,000$ above $\lambda/S(z) \ge 20$) across $z \in [0.08, 0.55]$, achieving tight photometric redshift precision and low projection contamination while remaining computationally efficient ($\sim 500\,\mathrm{CPU\,hr}$ for the full DR8 run).[^raw]

## Key Claims & Measurements

- **DR8 catalog size and footprint:** Over $10,400\,\mathrm{deg}^2$ of SDSS DR8 imaging ($56.5$ million input galaxies with $i < 21.0$, after removing an extra $36\,\mathrm{deg}^2$ around 70 bright stars from the Yale Bright Star Catalog and 63 bright $V < 10$ NGC galaxies), the full DR8 catalog contains $25,325$ clusters ($\lambda/S(z) \ge 20$, roughly $M_{200} \gtrsim 10^{14}\,M_\odot$) over $z \in [0.08, 0.55]$.[^raw]
- **Photometric redshift accuracy:** Cluster photometric redshifts $z_\lambda$ are nearly Gaussian, with scatter $\sigma_z \approx 0.006$ at $z \approx 0.1$ increasing to $\sigma_z \approx 0.02$ at $z \approx 0.5$, and a median $|\Delta z|/(1+z) = 0.006$ across the full sample.[^raw]
- **Minimal spectroscopic training requirement:** Unbiased richness and photometric redshift calibration requires only $\approx 40$ spectroscopic training clusters per redshift bin of width $\pm 0.025$ (in DR8, only $\approx 20\%$ of the DR9 spectroscopic sample over $2000\,\mathrm{deg}^2$ is used for training).[^raw]
- **Low projection incidence:** The incidence of line-of-sight projection effects in the DR8 catalog is $\le 5\%$.[^raw]
- **Comparison of multi-color $\lambda$ to single-color $\lambda_{\rm col}$:** Across all redshifts, the median bias between $\lambda$ and the redshift-appropriate single-color richness ($\lambda_{g-r}$ for $z < 0.35$, $\lambda_{r-i}$ for $z > 0.35$) is $\lesssim 10\%$ ($\sim 1\sigma$ high for $\lambda_{g-r}$ at low $z$ and $0.2\sigma$ low for $\lambda_{r-i}$ at high $z$), with scatter $\lesssim 15\%$ except at the $z \sim 0.35$ $4000\,\mathrm{\AA}$ break transition where multi-color $\lambda$ provides the largest gain.[^raw]
- **Computational runtime:** Full DR8 calibration over $2000\,\mathrm{deg}^2$ takes $\sim 30\,\mathrm{CPU\,hr}$ ($\sim 13\,\mathrm{CPU\,hr}$ for the minimal 40-cluster/bin sample), and the full $10,400\,\mathrm{deg}^2$ cluster-finding run takes $\sim 500\,\mathrm{CPU\,hr}$ on 2.8 GHz AMD Opteron 8389 cores.[^raw]
- **Cosmology and distance convention:** All distances are computed assuming a flat $\Lambda$CDM cosmology with $\Omega_m = 0.27$ and $h = 1.0$ (units of $h^{-1}\,\mathrm{Mpc}$).[^raw]

## Key Equations & Formalism

- **Matched-filter richness self-consistency equation:**
  $$\lambda = \sum_{R < R_c(\lambda)} p(\mathbf{x}|\lambda) = \sum_{R < R_c(\lambda)} \frac{\lambda\, u(\mathbf{x}|\lambda)}{\lambda\, u(\mathbf{x}|\lambda) + b(\mathbf{x})}$$
  where $\mathbf{x}$ denotes galaxy observables (projected radius $R$, $i$-band magnitude $m_i$, and color distance $\chi^2$), $u(\mathbf{x}|\lambda)$ is the normalized cluster galaxy density filter, $b(\mathbf{x})$ is the background galaxy density, and $p(\mathbf{x}|\lambda) = p_{\rm mem}$ is the galaxy membership probability, with variance $\mathrm{Var}(\lambda) = \sum p(\mathbf{x}|\lambda)[1 - p(\mathbf{x}|\lambda)]$.[^raw]

- **Richness-dependent aperture radius:**
  $$R_c(\lambda) = R_0 \left(\frac{\lambda}{100}\right)^\beta, \qquad R_0 = 1.0\,h^{-1}\,\mathrm{Mpc},\quad \beta = 0.2$$
  where $R_c(\lambda)$ is the optimal signal-to-noise aperture for richness estimation (distinct from halo overdensity radii such as $R_{200c} \approx 1.5\,R_c(\lambda)$ used for percolation masking), evaluated above $L_{\rm cut} = 0.2 L_*$ ($m_* + 1.75\,\mathrm{mag}$).[^raw]

- **Separable matched-filter profile:**
  $$u(\mathbf{x}) = [2\pi R\,\Sigma(R)]\,\phi(m_i)\,r_\nu(\chi^2)$$
  where $\Sigma(R)$ is a projected NFW radial surface-density profile, $\phi(m_i) \propto 10^{-0.4(m_i - m_*)(\alpha+1)}\exp(-10^{-0.4(m_i - m_*)})$ with fixed Schechter faint-end slope $\alpha = 1.0$, and $r_\nu(\chi^2)$ is the $\chi^2$ distribution with $\nu$ degrees of freedom (number of colors).[^raw]

- **Multi-color $\chi^2$ red-sequence distance:**
  $$\chi^2(z) = (\mathbf{c} - \mathbf{c}_{\rm mod})^{T}\,[\mathbf{C}_{\rm int}(z) + \mathbf{C}_{\rm err}]^{-1}\,(\mathbf{c} - \mathbf{c}_{\rm mod})$$
  where $\mathbf{c}$ is the observed galaxy color vector, $\mathbf{c}_{\rm mod} = \langle\mathbf{c}|z, m_i\rangle$ is the self-trained red-sequence model mean color, $\mathbf{C}_{\rm int}(z)$ is the intrinsic red-sequence color covariance matrix, and $\mathbf{C}_{\rm err}$ is the galaxy photometric error covariance matrix.[^raw]

- **Mask and depth completeness correction:**
  $$S = \frac{1}{1 - C} = \frac{\lambda_{\rm scaled}}{\lambda_{\rm raw}}$$
  where $C$ accounts for the unobservable fraction of cluster members lost to survey masks or magnitude limits brighter than $0.2 L_*$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Multi-color matched-filter cluster richness | dimensionless |
| $\lambda_{\rm col}$ | Single-color richness estimator from R12 ($\lambda_{g-r}$, $\lambda_{r-i}$) | dimensionless |
| $p_{\rm mem}$ | Galaxy cluster membership probability $p(\mathbf{x}|\lambda)$ | dimensionless |
| $R_c(\lambda)$ | Richness-dependent cluster aperture radius ($R_0 = 1.0\,h^{-1}\,\mathrm{Mpc}$, $\beta = 0.2$) | $h^{-1}\,\mathrm{Mpc}$ |
| $u(\mathbf{x})$ | Normalized cluster galaxy density filter in observable space | $\mathrm{Mpc}^{-2}\,\mathrm{mag}^{-1}$ |
| $b(\mathbf{x})$ | Mean background galaxy density in $(m_i, \chi^2)$ space | $\mathrm{Mpc}^{-2}\,\mathrm{mag}^{-1}$ |
| $\chi^2(z)$ | Mahalanobis color-distance from the red-sequence model | dimensionless |
| $\mathbf{C}_{\rm int}(z)$ | Intrinsic red-sequence color covariance matrix | $\mathrm{mag}^2$ |
| $\mathbf{C}_{\rm err}$ | Galaxy photometric color-error covariance matrix | $\mathrm{mag}^2$ |
| $z_\lambda$ | Cluster photometric redshift estimate | dimensionless |
| $P(z)$ | Full cluster photometric redshift probability distribution | $\mathrm{redshift}^{-1}$ |
| $P_{\rm cen}$ | Probability that a candidate galaxy is the true cluster center | dimensionless |
| $S$ | Richness scale factor $(1 - C)^{-1}$ correcting for masks and depth | dimensionless |
| $L_*$ | Characteristic galaxy luminosity ($L_{\rm cut} = 0.2 L_* = m_* + 1.75\,\mathrm{mag}$) | $L_*$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric galaxy catalog ($10,400\,\mathrm{deg}^2$, $56.5\times 10^6$ galaxies at $i < 21.0$, `CMODEL_MAG` and `MODEL_MAG` in $u,g,r,i,z$, SFD extinction-corrected) and DR9 spectroscopic catalog ($>1.3\times 10^6$ spectra including $>500,000$ BOSS CMASS LRGs; $\sim 20\%$ used for training and $\sim 80\%$ for photo-$z$ validation).[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm developed and validated in this work, parallelized via [Mangle](../entities/mangle.md) pixelization with $1.5^\circ$ overlap borders.[^raw]
- **Tycho-2 / Yale Bright Star / NGC Catalogs** (`entities/tycho-yale-ngc`, candidate) — Used to construct the BOSS-based bright-star and bright-galaxy mask, removing an additional $36\,\mathrm{deg}^2$ around 70 bright stars and 63 $V < 10$ NGC galaxies.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric (DR8) and spectroscopic (DR9) data source.[^raw]
- [redMaPPer](../entities/redmapper.md) — Subject cluster-finding algorithm and DR8 cluster/member catalogs.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target near-future survey motivating minimal-spectroscopy self-training and $\sim 500\,\mathrm{CPU\,hr}$ runtime design.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target future survey requiring smooth multi-band $4000\,\mathrm{\AA}$-break tracking and cluster-random masks.[^raw]
- [BOSS](../entities/boss.md) — Target-selection footprint ($\sim 10,500\,\mathrm{deg}^2$), bright-star mask baseline, and DR9 CMASS LRG spectroscopy.[^raw]
- [Hyper-Suprime Camera (HSC)](../entities/hsc.md) — Cited as an upcoming photometric cluster survey.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Cited as an ongoing/upcoming photometric survey.[^raw]

## Concepts Covered

- [Cluster Richness](../concepts/cluster-richness.md) — Defines the multi-color $\chi^2$ matched-filter richness estimator $\lambda$, its variance, and mask/depth correction $S = (1-C)^{-1}$.[^raw]
- [Percolation](../concepts/percolation.md) — Likelihood-ranked iterative masking of claimed member galaxies within $R_{200c} \approx 1.5\,R_c(\lambda)$ to prevent double-counting and blended clusters.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Introduces probabilistic centering with multiple candidate centrals per cluster and assigned centering probabilities $P_{\rm cen}$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Estimates line-of-sight projection incidence ($\le 5\%$ in DR8) and notes uniform-background underestimation in overdense environments.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Motivates $L \ge 0.2 L_*$, NFW radial filtering, and $R_c(\lambda)$ aperture scaling to minimize richness–mass scatter.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates cluster-appropriate random catalogs, $P(z)$ distributions, and low-scatter richness estimators for Dark Energy constraints.[^raw]

## Limitations & Caveats

- **Uniform background assumption:** The background galaxy density $b(\mathbf{x}|z) = 2\pi R\,\bar\Sigma_g(m_i, \chi^2|z)$ is assumed spatially uniform at the global survey mean; because clusters sit in overdense environments, this slightly underestimates the local background (degenerate with the overall richness–mass amplitude) and does not eliminate variable-background catastrophic projections.[^raw]
- **Symmetric $\chi^2$ color filter:** Collapsing the multi-color vector to $\chi^2$ discards the sign of color offsets (too red vs. too blue), causing a $\lesssim 10\%$ systematic offset relative to single-color $\lambda_{\rm col}$ due to asymmetric background populations.[^raw]
- **Overestimated uncertainty on large mask/depth corrections:** At the largest $S = (1-C)^{-1}$ corrections (tested via an artificial $i < 19.6$ cut), the predicted scale factor matches the data on average, but the estimated correction and its uncertainty are slightly overestimated.[^raw]
- **Reliance on the red sequence:** The algorithm assumes a well-populated red sequence spanning the $4000\,\mathrm{\AA}$ break across at least three photometric bands; at high redshifts where the red sequence disappears, photometric-redshift methods are expected to perform better.[^raw]
- **Photometric flag sensitivity in cluster cores:** Aggressive SDSS flag cuts (`SATURATED`, `NOTCHECKED`, `PEAKCENTER`) can inadvertently mask true cluster central galaxies in dense deblended cores and must be retained.[^raw]

## Key Figures

- `corrfactor_plot.pdf` — Validation of the mask/depth correction factor $S = (1-C)^{-1}$ using a restricted $i < 19.6$ magnitude cut ($0.2 L_*$ at $z = 0.2$) on $0.15 < z < 0.3$ clusters, comparing $\lambda_{19.6}$ vs. $\lambda_{0.2}$ and predicted vs. measured $S(z)$.[^raw]
- `lambda_col_ratio_vs_z.pdf` — Comparison of single-color $\lambda_{g-r}$ and $\lambda_{r-i}$ to multi-color $\lambda$ as a function of redshift, showing median ratio ($< 10\%$ bias), distribution width ($\lesssim 15\%$ scatter outside the $z \sim 0.35$ transition), and error-normalized offset.[^raw]
- `dr8_catalog_footprint.pdf` — Sky footprint of the $10,400\,\mathrm{deg}^2$ SDSS DR8 redMaPPer cluster catalog.[^raw]
- `mask_arcturus_illustration.pdf` — Illustration of custom bright-star masking around Arcturus recovered via Yale Bright Star Catalog cross-matching.[^raw]
- `completeness_purity.pdf` — Estimated completeness and purity of the SDSS DR8 redMaPPer cluster catalog.[^raw]
- `completeness_purity_illustration.pdf` — Schematic illustration of the data-driven completeness and purity estimation method.[^raw]
- `photoz_bias_z20.pdf` — Photometric redshift $z_\lambda$ bias and scatter validation at $\lambda \ge 20$.[^raw]
- `photoz_bias_z40.pdf` — Photometric redshift $z_\lambda$ bias and scatter validation at $\lambda \ge 40$.[^raw]
- `lambda_vs_zlambda.pdf` — Distribution of cluster richness $\lambda$ versus photometric redshift $z_\lambda$ in the DR8 catalog.[^raw]
- `cluster_a1835_illustration.pdf` — Diagnostic illustration of redMaPPer detection and membership on Abell 1835.[^raw]
- `cluster_j0023_illustration.pdf` — Diagnostic illustration of redMaPPer detection and membership on cluster J0023.[^raw]
- `cluster_3_p_illustration_panel1.pdf` — Multi-panel illustration (panel 1) of redMaPPer probabilistic cluster detection and centering.[^raw]
- `cluster_3_p_illustration_panel2.pdf` — Multi-panel illustration (panel 2) of redMaPPer probabilistic cluster detection and centering.[^raw]
- `cluster_3_p_illustration_panel3.pdf` — Multi-panel illustration (panel 3) of redMaPPer probabilistic cluster detection and centering.[^raw]
- `cluster_3_p_illustration_panel4.pdf` — Multi-panel illustration (panel 4) of redMaPPer probabilistic cluster detection and centering.[^raw]

[^raw]: Rykoff, E. S. (2014). "redMaPPer. I. Algorithm and SDSS DR8 Catalog." 2014ApJ...785..104R.
