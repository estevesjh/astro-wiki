---
type: Source
title: "Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections"
description: "Empirical Bayesian calibration of the DES Year 3 redMaPPer cluster selection function, projection effects, and unvirialized contamination by cross-matching with SPT-SZ, SPTpol-ECS, and SPTpol-500d detections."
tags: ["cluster-cosmology", "selection-function", "projection-effects", "author-selection"]
author_selection: true
aliases: ["Grandis2025", "2025A&A...700A..15G", "2502.12914"]
bibcode: "2025A&A...700A..15G"
arxiv: "2502.12914"
doi: "10.48550/arXiv.2502.12914"
year: 2025
first_author: "Grandis, S."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...700A..15G"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...700A..15G"
    title: "Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections"
    author: "human:grandis"
    last_modified: "2025-01-01T00:00:00Z"
---

# Grandis (2025): Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections

## Summary

Grandis et al. (2025) empirically constrain the selection function, line-of-sight projection effects, and potential contamination by unvirialized structures in the [DES Year 3](../entities/des-y3.md) [redMaPPer cluster finder](../entities/redmapper.md) catalog ($\hat{\lambda} > 20$) by cross-matching it against thermal Sunyaev–Zel'dovich effect (SZe) cluster detections from three [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) surveys: SPTpol-500d ($\xi > 4.25$), SPT-SZ ($\xi > 4.5$), and SPTpol-ECS ($\xi > 5$). Out of 13,354 `redMaPPer` clusters at $z > 0.25$ falling within the SPT footprints, 418 have a consistent SZe counterpart (378 of 11,687 in the photometrically complete range $0.25 < z < 0.65$), while unmatched clusters provide upper limits on their SZe signal via the local SPT detection threshold.[^raw]

Using a Bayesian population model anchored by the calibrated SPT SZe–mass relation and evaluated with Akaike and Deviance Information Criteria (AIC and DIC), the authors test a hierarchy of optical richness–mass models: pure log-normal scatter, contamination by unvirialized objects, and simulation-calibrated or generalized projection models. A simple log-normal scatter model is decisively rejected ($\Delta\mathrm{AIC} \approx 85$, $\Delta\mathrm{DIC} \approx 78$), and significant contamination by unvirialized structures is ruled out at high richness ($\hat{\lambda} > 100$). Simulation-calibrated projection models provide a substantially better fit to the multiwavelength data, though the data reveal residual redshift-dependent trends—stronger projections at low redshift/high richness and weaker projections at high redshift—not captured by simulations, underscoring the need to fit projection strength jointly with cosmological data.[^raw]

## Key Claims & Measurements

- **DES Y3–SPT cross-matched sample:** Out of 13,354 DES Y3 `redMaPPer` clusters ($\hat{\lambda} > 20$, $0 \le \texttt{maskfrac} < 0.2$, $0.25 < z < 0.85$) observed by SPT ($8.9\%$ in SPTpol-500d, $37.3\%$ in SPT-SZ outside pol-500d, $24.8\%$ in SPTpol-ECS), 423 have positional SPT matches within $\max(0.6 R_\lambda, 2\,\text{arcmin})$; removing 5 redshift-mismatched line-of-sight blends leaves 418 confirmed matches (378 out of 11,687 in $0.25 < z < 0.65$).[^raw]
- **Negligible false-match rate:** SPT false-detection surface densities ($0.22\,\text{deg}^{-2}$ in SPTpol-500d, $0.073\,\text{deg}^{-2}$ in SPT-SZ, $0.019\,\text{deg}^{-2}$ in SPTpol-ECS) yield random match probabilities at least an order of magnitude below the measured confirmation fractions.[^raw]
- **Rejection of pure log-normal scatter:** The baseline log-normal richness–mass scatter model is decisively disfavored compared to projection models, with $\Delta\mathrm{AIC} \approx 85$ and $\Delta\mathrm{DIC} \approx 78$.[^raw]
- **Mean richness–mass normalization:** At pivot mass $M_\text{piv} = 3 \times 10^{14}\,h^{-1}\text{M}_\odot$ (in $M_{200c}$) and pivot redshift $z_\text{piv} = 0.6$, the mean richness lies between $\exp\langle\ln\lambda \mid M_\text{piv}, z_\text{piv}\rangle = 39.45 \pm 9.1\%$ and $45.38 \pm 6.8\%$ depending on the selection model, with a mass slope slightly below unity and a redshift trend consistent with zero.[^raw]
- **Richness scatter:** The intrinsic richness scatter ranges from $\sigma_\lambda = 0.194 \pm 0.056$ to $\sigma_\lambda = 0.253 \pm 0.043$ across models, with no strong mass dependence in the cluster regime ($\log_{10} M > 14$).[^raw]
- **SPT detection threshold & contamination:** The minimal detectable SZe signal-to-noise is $\zeta_\text{min} \sim 1.4$, consistent with values $1$–$2$ explored in SPT cosmological analyses; the contamination fraction by unvirialized objects is consistent with zero for $\hat{\lambda} > 100$ and weakly constrained at low richness.[^raw]
- **Projection parameters (`prjplus`):** The generalized projection model constrains a pivot projection scale $\tau_0 = 12.4 \pm 2.1$ and redshift evolution exponent $\gamma_\tau = 1.35 \pm 0.42$, indicating redshift-dependent projection behavior that differs from simulation calibrations.[^raw]

## Key Equations & Formalism

- **Bayesian posterior for population parameters $\vec{p}$ given data $D$:**
  $$p(\vec{p}|D) = \frac{\mathcal{L}(D|\vec{p}) p(\vec{p})}{\mathcal{E}(D)}$$
  where $\mathcal{L}(D|\vec{p})$ is the multiwavelength population likelihood, $p(\vec{p})$ is the prior, and $\mathcal{E}(D)$ is the evidence.[^raw]

- **Optical cluster selection function and SPT matching fraction:**
  $$S_{\rm opt}(M, z) \equiv P(\hat{\lambda} \ge \lambda_{\rm cut} \mid M, z) = \int_{\lambda_{\rm cut}}^\infty d\hat{\lambda} \, P(\hat{\lambda} \mid M, z)$$
  $$f_{\rm match}(\hat{\lambda}, z) = \frac{\int dM \frac{dn}{dM}(M, z) P(\hat{\lambda} \mid M, z) P(\xi \ge \xi_{\rm cut} \mid M, z)}{\int dM \frac{dn}{dM}(M, z) P(\hat{\lambda} \mid M, z)}$$
  where $dn/dM$ is the halo mass function, $\hat{\lambda}$ is observed richness, and $\xi$ is the SPT SZe detection significance.[^raw]

- **Costanzi projection model (`prj`):**
  $$P_{\rm prj}(\hat{\lambda} \mid M, z) = (1 - f_{\rm prj}) P_0(\hat{\lambda} \mid M, z) + f_{\rm prj} \int d(\Delta\lambda) \, \frac{1}{\tau_{\rm prj}} \exp\!\left(-\frac{\Delta\lambda}{\tau_{\rm prj}}\right) P_0(\hat{\lambda} - \Delta\lambda \mid M, z)$$
  where $f_{\rm prj}$ is the projection probability and $\tau_{\rm prj}$ sets the exponential richness boost $\Delta\lambda$.[^raw]

- **Generalized redshift- and richness-dependent projection extensions (`prjplus`):**
  $$\tau_{\rm G}(z) = \tau_0 \left(\frac{1+z}{1+z_0}\right)^{\gamma_\tau}, \qquad f_{\rm prj}(\lambda) = f_0 \left(\frac{\lambda}{40}\right)^{-\alpha_{\rm prj}}$$
  parameterizing the evolution of the projection scale $\tau_{\rm G}(z)$ and projection fraction $f_{\rm prj}(\lambda)$ alongside correlated optical–SZ scatter $\rho = \mathrm{Corr}(\ln\zeta, \ln\lambda_{\rm tr})$.[^raw]

- **Model selection information criteria:**
  $$\mathrm{AIC} \equiv 2k - 2\ln \mathcal{L}_{\rm max}, \qquad \mathrm{DIC} \equiv D(\bar{\boldsymbol{\theta}}) + 2 p_D = 2 \overline{D(\boldsymbol{\theta})} - D(\bar{\boldsymbol{\theta}})$$
  where $k$ is the number of free parameters, $D(\boldsymbol{\theta}) = -2\ln\mathcal{L}(\boldsymbol{\theta})$ is the deviance, and $p_D$ is the effective number of parameters.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\hat{\lambda}$ | Observed optical cluster richness | dimensionless |
| $\lambda_{\rm tr}$ | Intrinsic (true) cluster richness | dimensionless |
| $\xi$ | Observed SPT SZe detection significance | dimensionless |
| $\zeta$ | Unbiased (true) SPT SZe signal-to-noise | dimensionless |
| $\zeta_{\rm min}$ | Minimal detectable SZe signal-to-noise | dimensionless |
| $M$ | Halo mass ($M_{200c}$, 200 times critical density) | $h^{-1}\text{M}_\odot$ |
| $R_\lambda$ | `redMaPPer` cluster radius $(\hat{\lambda}/100)^{0.2}\,h^{-1}\text{Mpc}$ | $h^{-1}\text{Mpc}$ |
| $\gamma_{\rm f}$ | SPT field depth scaling factor | dimensionless |
| $\texttt{maskfrac}$ | Fraction of masked area within richness aperture | dimensionless |
| $\sigma_\lambda$ | Intrinsic log-normal richness scatter | dimensionless |
| $f_{\rm prj}$ | Projection fraction | dimensionless |
| $\tau_{\rm G}(z)$ | Redshift-dependent projection boost scale | richness units |
| $\rho$ | Correlation between $\ln\zeta$ and $\ln\lambda_{\rm tr}$ | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — Source of the photometric galaxy catalog ($4,143$–$5,000\,\text{deg}^2$ footprint) for `redMaPPer` cluster selection.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder producing the $\hat{\lambda} > 20$ cluster catalog used as the primary sample.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Wide $2,500\,\text{deg}^2$ millimeter survey ($\xi > 4.5$) providing SZe detections and upper limits across $37.3\%$ of DES Y3 clusters.[^raw]
- [SPTpol](../entities/sptpol.md) — Deep SPTpol-500d ($\xi > 4.25$, $8.9\%$ of DES Y3) and SPTpol-ECS ($\xi > 5$, $24.8\%$ of DES Y3) SZe cluster catalogs.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-component matched filter optical confirmation tool used to identify high-$z$ ($z > 0.9$) SPT clusters and diagnose the 5 blended line-of-sight matches.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical imaging survey.
- [DES Year 3](../entities/des-y3.md) — Optical cluster catalog data release analyzed in this work.
- [DES Year 1](../entities/des-y1.md) — Earlier DES cluster catalog compared against and superseded in sample size and depth.
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster-finding algorithm whose selection function is calibrated.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter-wave SZe cluster survey used for cross-matching.
- [SPTpol](../entities/sptpol.md) — Deeper SPT polarization surveys (SPTpol-500d and SPTpol-ECS) included in the master SZe catalog.

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivation for calibrating optical cluster selection to enable unbiased cosmological inference.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Performance and scatter of $\hat{\lambda}$ as a mass proxy across richness and redshift.
- [Optical cluster selection bias (b_sel / DeltaSigma boost)](../concepts/optical-selection-bias.md) — Empirical calibration of $S_{\rm opt}(M, z)$ and low-mass halo leakage.
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Dominant driver of deviations from log-normal richness scatter along $\pm 100\,\text{Mpc}$ sightlines.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Parameterized models (`base`, `prj`, `prjplus`) constrained via Bayesian population modeling.
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Cross-matching optical `redMaPPer` clusters with SZe SPT detections and upper limits.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Latent halo population prior integrating over $M_{200c}$.
- [Weak gravitational lensing](../concepts/weak-lensing-deltasigma.md) — Context for SPT mass calibration and impact of projection bias on optical cluster WL profiles.
- [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) — Historical DES Y1 $S_8$ bias motivating accurate optical selection modeling.

## Limitations & Caveats

- **Low-richness contamination remains weakly constrained:** While unvirialized contamination is consistent with zero at $\hat{\lambda} > 100$, the data cannot definitively exclude a non-zero unvirialized fraction at low richness ($\hat{\lambda} \gtrsim 20$).[^raw]
- **Redshift-dependent projection mismatch with simulations:** Simulation-calibrated projection models fail to capture the empirical redshift trend (stronger projections at low $z$ / high $\hat{\lambda}$, weaker at high $z$), cautioning against relying on fixed simulation calibrations without on-the-fly data fitting.[^raw]
- **Photometric completeness boundary:** DES Y3 `redMaPPer` is photometrically complete only for $0.2 < z < 0.65$; above $z = 0.65$, fainter cluster members drop below the magnitude limit, increasing richness noise.[^raw]
- **Line-of-sight blending:** Five positional matches exhibit inconsistent redshifts due to secondary optical structures along the sightline, illustrating blending effects where fainter halos are masked by brighter foreground/background structures.[^raw]
- **Unmodeled WL and clustering impact:** Cross-matching constrains the richness–mass distribution $P(\hat{\lambda} \mid M, z)$, but future cosmological analyses still require characterizing how projection effects bias weak-lensing profiles and cluster–matter correlations.[^raw]

## Key Figures

- `realdata_w_model.pdf` — Distribution of SPT-matched `redMaPPer` clusters in $(\hat{\lambda}, \xi, z)$ across SPTpol-ECS, SPT-SZ, and SPTpol-500d (upper) and measured confirmation fractions with false-detection upper limits (lower).[^raw]
- `AICs.pdf` — Akaike Information Criterion comparison across tested selection models, showing decisive rejection of pure log-normal scatter.[^raw]
- `DICs.pdf` — Deviance Information Criterion comparison across selection models accounting for effective parameter dimensionality.[^raw]
- `goodness_of_fit_compr.pdf` — Residuals between observed and predicted SPT confirmation fractions across richness and redshift bins.[^raw]
- `masking.pdf` — Impact of optical aperture masking cuts ($\texttt{maskfrac}$) and survey geometry on the recovered confirmation fraction.[^raw]
- `maxlikess.pdf` — Maximum-likelihood model comparisons across the tested selection parameterizations.[^raw]
- `post_massdep.pdf` — Posterior constraints on mass-dependent richness scatter in the cluster regime.[^raw]
- `post_richness_mass_rev.pdf` — Posterior parameter constraints on the DES Y3 richness–mass scaling relation.[^raw]
- `posterior_prjplus.pdf` — Joint posterior distributions for the generalized projection model (`prjplus`) parameters ($f_0$, $\tau_0$, $\gamma_\tau$, $\rho$).[^raw]
- `posterior_scont.pdf` — Posterior constraints on contamination by unvirialized structures.[^raw]
- `pred_cont.pdf` — Model predictions for the contamination fraction as a function of richness and redshift.[^raw]
- `prjprc.pdf` — Inferred projection fraction $f_{\rm prj}(\hat{\lambda}, z)$ as a function of richness and redshift.[^raw]
- `deltaprj_pred.pdf` — Predicted richness boost from projection effects across redshift and richness.[^raw]

[^raw]: Grandis, S. (2025). "Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections." 2025A&A...700A..15G.
