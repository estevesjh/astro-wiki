---
type: Source
title: "Validation of selection function, sample contamination and mass calibration in galaxy cluster samples"
description: "Constructs and validates the joint X-ray and optical selection function of the MARD-Y3 cluster sample via SPT-SZ cross-calibration, multi-observable number counts, and binomial match-probability modeling."
tags: ["cluster-cosmology", "selection-function", "multiwavelength-calibration", "author-selection"]
author_selection: true
aliases: ["2020MNRAS.498..771G", "2002.10834"]
bibcode: "2020MNRAS.498..771G"
arxiv: "2002.10834"
doi: "10.1093/mnras/staa2333"
year: 2020
first_author: "Grandis, S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.498..771G"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.498..771G"
    title: "Validation of selection function, sample contamination and mass calibration in galaxy cluster samples"
    author: "human:grandis"
    last_modified: "2020-01-01T00:00:00Z"
---

# Grandis (2020): Validation of selection function, sample contamination and mass calibration in galaxy cluster samples

## Summary
This paper constructs and validates the selection function of the MARD-Y3 galaxy cluster sample, which is built by performing automated optical follow-up of the 2nd ROSAT faint source catalog (2RXS) using Dark Energy Survey Year 3 ([DES-Y3](../entities/des-y3.md)) photometric data via the Multi-wavelength Matched Filter (MCMF) algorithm.[^raw] Because strict optical cleaning cuts are required to suppress contamination in 2RXS down to $2.5\%$, the resulting catalog suffers from optical incompleteness that must be modeled jointly with the X-ray selection function.[^raw] The authors combine an empirical X-ray selection model—calibrated directly from the scaling and exposure-time-dependent scatter between measured X-ray flux and detection significance—with an analytical optical follow-up incompleteness model in a Bayesian hierarchical forward-modeling framework.[^raw]

To validate the joint selection function, the paper compares constraints on the X-ray flux–mass and optical richness–mass scaling relations obtained from two methods with different sensitivities to selection: (1) cross-calibration against Sunyaev–Zel'dovich ([SPT-SZ](../entities/spt-sz.md)) cluster masses via matched objects, which is largely independent of the MARD-Y3 selection function, and (2) MARD-Y3 number counts in X-ray, optical, and joint X-ray–optical spaces marginalized over cosmological parameters, which depend strongly on the selection function.[^raw] Consistency between the scaling relation parameters inferred from both approaches—and with published analyses—demonstrates that the selection function modeling is adequate.[^raw] In addition, the authors extend cross-matching probability-tree methods using binomial statistics to constrain MARD-Y3 contamination, SPT-SZ incompleteness, and scaling-relation outlier fractions in a largely cosmology-independent way.[^raw]

## Key Claims & Measurements
- Strict optical cleaning cuts ($f_\text{cont} < 0.05$) applied during MCMF follow-up of 2RXS with [DES-Y3](../entities/des-y3.md) data reduce the final MARD-Y3 contamination to $2.5\%$ at the expense of a redshift-dependent optical completeness threshold $\lambda_\text{min}(z)$.[^raw]
- Constraints on the X-ray flux–mass and richness–mass scaling relation parameters from MARD-Y3 number counts (X-ray, optical, and joint X-ray–optical) agree with those from [SPT-SZ](../entities/spt-sz.md) cross-calibration and published studies, validating the joint selection function.[^raw]
- Cross-matching detection-probability tests between MARD-Y3 and [SPT-SZ](../entities/spt-sz.md) using binomial statistics and probability trees find no clear evidence for MARD-Y3 contamination, SPT-SZ incompleteness, or a significant outlier fraction, while identifying a population of clusters with unusually high X-ray flux or unusually low SZE signal.[^raw]
- The empirical X-ray selection function is derived directly from the data without assuming cluster morphology, marginalizing over selection uncertainty via nuisance parameters.[^raw]

## Key Equations & Formalism
- Differential cluster number in halo mass $M$ (denoting $M_{500\text{c}}$) and redshift $z$, using the [Tinker et al. (2008)](../sources/tinker-2008.md) halo mass function:
  $$\frac{\text{d}N}{\text{d}M} \Big|_{M, z} = \frac{\text{d}n}{\text{d}M}\Big|_{M, z} \frac{\text{d}^2 V}{\text{d}z\text{d}\Omega} \text{d}z \text{d}\Omega$$
  where $\frac{\text{d}n}{\text{d}M}|_{M,z}$ is the halo mass function and $\frac{\text{d}^2 V}{\text{d}z\text{d}\Omega}\text{d}z\text{d}\Omega$ is the cosmological volume element.[^raw]
- Mean intrinsic scaling relations for X-ray flux $\langle f_\text{X} \rangle$, optical richness $\langle \lambda \rangle$, and reference SZE signal-to-noise $\langle \zeta \rangle$:
  $$\langle f_\text{X} \rangle = \frac{L_0\, A_\text{X}}{4 \pi d_L^2(z)}\left(\frac{M\,h}{M_{0,\text{X}}}\right)^{B_\text{X}} \left(\frac{E(z)}{E(z_{0,\text{X}})}\right)^2 \left(\frac{1+z}{1+z_{0,\text{X}}}\right)^{C_\text{X}}$$
  $$\langle \lambda \rangle = A_\lambda \left(\frac{M\,h}{M_{0,\lambda}}\right)^{B_\lambda} \left(\frac{E(z)}{E(z_{0,\lambda})}\right)^{C_\lambda}, \qquad \langle \zeta \rangle = A_\text{SZ} \left(\frac{M\,h}{M_{0,\text{SZ}}}\right)^{B_\text{SZ}} \left(\frac{E(z)}{E(z_{0,\text{SZ}})}\right)^{C_\text{SZ}}$$
  with pivots $L_0 = 10^{44}\,\text{erg}\,\text{s}^{-1}$, $M_{0,\text{X}} = 6.35\times 10^{14}\,h\,M_\odot h^{-1}$, $M_{0,\lambda} = M_{0,\text{SZ}} = 3\times 10^{14}\,M_\odot h^{-1}$, $z_{0,\text{X}} = 0.45$, and $z_{0,\lambda} = z_{0,\text{SZ}} = 0.6$, where $A_\aleph, B_\aleph, C_\aleph$ ($\aleph \in \{\text{X}, \lambda, \text{SZ}\}$) are free amplitude, mass-slope, and redshift-evolution parameters.[^raw]
- Correlated log-normal intrinsic scatter of $(f_\text{X}, \lambda, \zeta)$ at fixed $(M, z)$:
  $$P(f_\text{X}, \lambda, \zeta|M, z) = \frac{1}{\sqrt{(2\pi)^3 \det \mathbf{C}}} \frac{1}{f_\text{X} \lambda \zeta} \exp\left\{ -\frac{1}{2} \mathbf{\Delta x}^T \mathbf{C}^{-1} \mathbf{\Delta x} \right\}$$
  where $\mathbf{\Delta x}^T = (\ln f_\text{X} - \ln \langle f_\text{X} \rangle, \ln \lambda - \ln \langle \lambda \rangle, \ln \zeta - \ln \langle \zeta \rangle)$ and $\mathbf{C}$ is parameterized by scatters $\sigma_\text{X}, \sigma_\lambda, \sigma_\text{SZ}$ and correlation coefficients $\rho_{\text{X},\lambda}, \rho_{\text{X},\text{SZ}}, \rho_{\lambda,\text{SZ}}$.[^raw]
- Measurement uncertainty models for richness (Poisson in the Gaussian limit) and SZE signal-to-noise (with field depth $\gamma_\text{f}$):
  $$P(\hat{\lambda} | \lambda) = \frac{1}{\sqrt{2\pi\lambda}} \exp\left\{ -\frac{1}{2}\frac{(\hat{\lambda} - \lambda)^2}{\lambda} \right\}, \qquad P(\xi|\zeta, \gamma_\text{f}) = \frac{1}{\sqrt{2\pi}}\exp\left\{-\frac{1}{2}\left( \xi - \sqrt{\gamma^2_\text{f} \zeta^2 + 3} \right)^2 \right\}$$
  with optical follow-up selection $P(\text{DES}|\lambda, z) = \int_{\lambda_\text{min}(z)}^\infty \text{d}\hat{\lambda}\,P(\hat{\lambda}|\lambda)$ and SPT-SZ selection $P(\text{SPT}|\zeta, \gamma_\text{f}) = \int_{4.5}^\infty \text{d}\xi\,P(\xi|\zeta, \gamma_\text{f})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ ($M_{500\text{c}}$) | Cluster halo mass within $500\,\rho_\text{crit}$ | $M_\odot h^{-1}$ |
| $z$ | Cluster redshift | dimensionless |
| $f_\text{X}, \hat{f}_\text{X}$ | Intrinsic and measured X-ray flux | $\text{erg}\,\text{s}^{-1}\,\text{cm}^{-2}$ |
| $\xi_\text{X}$ | 2RXS X-ray detection significance ($\xi_\text{X} > 6.5$ cut) | dimensionless |
| $\lambda, \hat{\lambda}$ | Intrinsic and measured optical richness | dimensionless |
| $\lambda_\text{min}(z)$ | Redshift-dependent minimum richness from $f_\text{cont} < 0.05$ | dimensionless |
| $\zeta, \xi$ | Intrinsic (reference) and measured SZE signal-to-noise | dimensionless |
| $\gamma_\text{f}$ | Effective SPT-SZ field depth | dimensionless |
| $A_\aleph, B_\aleph, C_\aleph$ | Scaling relation amplitude, mass slope, and $z$-evolution ($\aleph \in \{\text{X}, \lambda, \text{SZ}\}$) | dimensionless |
| $\sigma_\aleph$ | Intrinsic log-normal scatter of observable $\aleph$ at fixed mass | dimensionless |
| $\rho_{\aleph,\aleph'}$ | Correlation coefficient between intrinsic scatters of observables | dimensionless |
| $\hat{\sigma}_\text{X}$ | Relative X-ray flux measurement uncertainty | dimensionless |
| $t_\text{exp}$ | X-ray exposure time | $\text{s}$ |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Deep wide-field optical imaging (August 2013 – February 2016) used for MCMF follow-up of 2RXS candidates and richness measurements in MARD-Y3.[^raw]
- **2nd ROSAT Faint Source Catalog (2RXS)** (`entities/2rxs`, candidate) — X-ray source catalog selected at $\xi_\text{X} > 6.5$ forming the parent candidate list for MARD-Y3.[^raw]
- **MARD-Y3** (`entities/mard-y3`, candidate) — X-ray selected, optically cleaned cluster catalog constructed from 2RXS + [DES-Y3](../entities/des-y3.md) via MCMF.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter SZE-selected cluster catalog ($\xi > 4.5$) used for mass cross-calibration and cross-matching selection tests.[^raw]
- [Multi-wavelength Matched Filter (MCMF)](../entities/mcmf.md) — Automated spatial and color filter tool used for optical confirmation, redshift estimation, and richness measurement.[^raw]
- Numerical and statistical Python stack (`numpy`, `scipy`, `matplotlib`, `pyGTC`, `emcee`) used for likelihood evaluation, posterior sampling, and visualization.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical survey collaboration and photometric survey.[^raw]
- [DES Year 3](../entities/des-y3.md) — Three-year DES dataset used in MARD-Y3 follow-up.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE cluster survey used for cross-calibration and match-probability validation.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming wide photometric survey cited for future automated optical follow-up.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space survey cited for future automated optical/NIR follow-up.[^raw]
- **2nd ROSAT Faint Source Catalog (2RXS)** (`entities/2rxs`, candidate) — Parent X-ray catalog for MARD-Y3.[^raw]
- [Multi-wavelength Matched Filter (MCMF)](../entities/mcmf.md) — Automated optical follow-up tool.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Forward-modeling framework linking halo mass function, scaling relations, and selection functions.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — [Tinker et al. (2008)](../sources/tinker-2008.md) HMF used to predict differential cluster counts $\text{d}N/\text{d}M$.[^raw]
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Log-normal correlated scaling relations for $f_\text{X}$, $\lambda$, and $\zeta$ with mass and redshift.[^raw]
- [Optical richness estimator](../concepts/cluster-richness.md) — MCMF-derived richness $\hat{\lambda}$ with Poisson-Gaussian measurement error and $\lambda_\text{min}(z)$ cut.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Cross-calibration of X-ray and optical observables using SPT-SZ clusters and multi-observable number counts.[^raw]
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Noted as a primary source of contamination in purely optical cluster selections compared to X-ray/SZE.[^raw]
- **Selection function** (`concepts/selection-function`, candidate) — Empirical X-ray completeness combined with analytical optical follow-up incompleteness.[^raw]

## Limitations & Caveats
- Optical cleaning ($f_\text{cont} < 0.05$) reduces contamination to $2.5\%$ but introduces a redshift-dependent richness threshold $\lambda_\text{min}(z)$ and optical incompleteness that must be modeled alongside X-ray selection.[^raw]
- The adopted $E(z)^{C_\lambda}$ and $E(z)^{C_\text{SZ}}$ redshift-evolution forms in equations (3) and (4) introduce explicit cosmological dependence that is not physically well motivated, though retained for consistency with earlier studies.[^raw]
- The log-normal scatter assumption is adopted for analytical simplicity and correlated-scatter modeling, though deviations from log-normality are tested in the consistency framework.[^raw]
- Identifying whether the outlier population of high-X-ray-flux or low-SZE-signal clusters reflects genuine physical properties or residual systematics requires more accurate, independent mass information.[^raw]

## Key Figures
- `Xcompl_data.pdf` — Measured X-ray flux $\hat{f}_\text{X}$ versus X-ray detection significance $\xi_\text{X}$, color-coded by exposure time, illustrating the $\xi_\text{X} > 6.5$ selection threshold and exposure-dependent scatter.[^raw]
- `Xcompl_fit_trends.pdf` — Fitted trends of the empirical X-ray completeness model.[^raw]
- `compl_params.pdf` — Posterior constraints on the empirical X-ray selection function nuisance parameters.[^raw]
- `1d_nc_2_compr.pdf` — Comparison of 1D number-count distributions.[^raw]
- `1d_nc_opt.pdf` — 1D optical richness number-count distribution.[^raw]
- `2dNC.pdf` — 2D joint X-ray and optical number-count distribution.[^raw]
- `SPT_flux_calibr.pdf` — Cross-calibration of X-ray flux scaling relation using SPT-SZ clusters.[^raw]
- `SPT_lambda_calibr.pdf` — Cross-calibration of optical richness scaling relation using SPT-SZ clusters.[^raw]
- `SR_params_all.pdf` — Comparison of scaling relation parameter constraints across number counts, SPT-SZ cross-calibration, and published analyses.[^raw]
- `LX-M_comparison.pdf` — Comparison of the X-ray luminosity–mass scaling relation with literature results.[^raw]
- `doublespt_des.png` — DES optical image from the visual-inspection multi-wavelength gallery.[^raw]
- `doublespt_rass.png` — ROSAT X-ray image from the visual-inspection multi-wavelength gallery.[^raw]
- `doublespt_spt.png` — SPT SZE map from the visual-inspection multi-wavelength gallery.[^raw]
- `gal1_des.png` — DES optical image of an inspected cluster candidate.[^raw]
- `gal1_gd.png` — Multi-wavelength diagnostic image from the visual-inspection gallery.[^raw]

[^raw]: Grandis, S. (2020). "Validation of selection function, sample contamination and mass calibration in galaxy cluster samples." 2020MNRAS.498..771G.
