---
type: Source
title: "Localized massive halo properties in Bahamas and Macsis simulations: scalings, log-normality, and covariance"
description: "Uses local linear regression on combined BAHAMAS and MACSIS hydrodynamical simulations to measure mass- and redshift-dependent scalings, log-normality, and negative star-gas covariance in massive halos, validating the Evrard et al. (2014) population model to sub-percent accuracy."
tags: ["cluster-cosmology", "hydrodynamical-simulations", "scaling-relations"]
aliases: ["2018MNRAS.478.2618F", "1711.04922"]
bibcode: "2018MNRAS.478.2618F"
arxiv: "1711.04922"
doi: ""
year: 2018
first_author: "Arya Farahi"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.478.2618F"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.478.2618F"
    title: "Localized massive halo properties in Bahamas and Macsis simulations: scalings, log-normality, and covariance"
    author: "human:farahi"
    last_modified: "2018-01-01T00:00:00Z"
---

# Arya Farahi (2018): Localized massive halo properties in Bahamas and Macsis simulations: scalings, log-normality, and covariance

## Summary

This paper investigates the multi-property conditional statistics $p(M_{\mathrm{star}}, M_{\mathrm{gas}} \mid M_{\mathrm{halo}}, z)$ of galaxy groups and clusters using tens of thousands of halos from the [BAHAMAS](../entities/bahamas.md) $400\,h^{-1}\,\mathrm{Mpc}$ cosmological hydrodynamical simulation combined with 390 high-mass zoom-in halos from the **MACSIS** (`entities/macsis`, candidate) project.[^raw] Both simulation suites share consistent sub-grid astrophysics—including metal-dependent radiative cooling, star formation, and calibrated supernova and AGN feedback—covering halos with $M_{500} > 10^{13}\,\mathrm{M}_{\odot}$ at $z = 0$, $0.5$ ($0.46$ for MACSIS), and $1.0$ within spherical density contrasts $\Delta = 500$ and $200$ relative to $\rho_{\mathrm{crit}}(z)$.[^raw]

To capture smooth scale dependence without imposing an arbitrary broken power-law break mass, the author introduces a non-parametric local linear regression (LLR) method with a Gaussian kernel in log-mass ($\sigma_{\mathrm{LLR}} = 0.46$, or $0.2\,$dex) to measure local intercepts, slopes, scatters, and the off-diagonal star–gas covariance across $M_{500} \in [10^{13}, 10^{15}]\,\mathrm{M}_{\odot}$.[^raw] The conditional distribution of residuals about the local regression is shown to be accurately described by a multivariate log-normal form, and the star–gas correlation coefficient is generally negative in massive halos, reflecting a partially closed baryon box.[^raw]

Finally, the paper tests the closed-form analytical population model of Evrard et al. (2014; E14) against the simulated halo ensemble.[^raw] When scale-dependent LLR parameters are used, the E14 model recovers the log-mean halo mass of property-selected samples, $\langle \ln M_{\mathrm{halo}} \mid M_{\mathrm{gas}} \rangle$ and $\langle \ln M_{\mathrm{halo}} \mid M_{\mathrm{star}} \rangle$, to sub-percent accuracy, underscoring the importance of allowing running slopes and scatters in cosmological cluster-count analyses.[^raw]

## Key Claims & Measurements

- **Combined halo sample sizes ($M_{500} > 10^{13}\,\mathrm{M}_{\odot}$):** [BAHAMAS](../entities/bahamas.md) contributes $21,987$ ($z=0$), $17,668$ ($z=0.5$), and $11,387$ ($z=1$) halos, while **MACSIS** (`entities/macsis`, candidate) contributes $385$ ($z=0$), $377$ ($z=0.46$), and $377$ ($z=1$) halos.[^raw]
- **Cosmology & mass definitions:** [BAHAMAS](../entities/bahamas.md) adopts a flat $\Lambda$CDM [Planck](../entities/planck.md) 2013 cosmology ($\Omega_m = 0.3175$, $\Omega_b = 0.049$, $\Omega_{\Lambda} = 0.6825$, $\sigma_8 = 0.834$, $n_s = 0.9624$, $h = 0.6711$), spatial resolution of $4\,h^{-1}\,\mathrm{kpc}$, and resolves a $10^{14}\,\mathrm{M}_{\odot}$ halo with $\sim 30,000$ particles.[^raw] MACSIS baryonic masses are re-normalized by $<2\%$ to match the BAHAMAS global baryon fraction $\omega_b / \Omega_m$.[^raw]
- **Running slopes and scatters:** Both the local slope and rms log-scatter of $M_{\mathrm{gas}}$ and $M_{\mathrm{star}}$ run primarily with halo mass and secondarily with redshift; for $M_{\mathrm{gas}}$, the slope exhibits a non-monotonic peak near $M_{500} \sim 3 \times 10^{13}\,\mathrm{M}_{\odot}$, and both slope and scatter increase at lower redshift.[^raw] For $M_{\mathrm{star}}$, the slope runs approximately linearly in $\ln M_{\mathrm{halo}}$ with modest redshift sensitivity.[^raw]
- **High-mass vs. group-scale scatter:** Above $5 \times 10^{14}\,\mathrm{M}_{\odot}$, the scalings approach self-similarity with slopes approaching unity and fractional scatters of $0.04$ in $M_{\mathrm{gas}}$ and $0.08$ in $M_{\mathrm{star}}$.[^raw] Near group scales ($\sim 3 \times 10^{13}\,\mathrm{M}_{\odot}$), the fractional scatter rises to $0.2$ in $M_{\mathrm{gas}}$ and $0.3$ in $M_{\mathrm{star}}$.[^raw]
- **Baryon budget & irreducible scatter at $10^{15}\,\mathrm{M}_{\odot}$ ($z=0$):** A typical $10^{15}\,\mathrm{M}_{\odot}$ halo converts $10\%$ of its baryons into stars and retains $75\%$ in hot gas within $R_{500}$, with fractional deviations of $0.1$ and $0.05$ contributing $\sim 0.01$ and $\sim 0.04$ to the baryon fraction scatter (compared to $0.02$ and $0.07$ at $10^{14}\,\mathrm{M}_{\odot}$).[^raw]
- **Log-normality & E14 validation:** Residuals of $M_{\mathrm{gas}}$ and $M_{\mathrm{star}}$ about the LLR fits closely follow a log-normal distribution, with deviations too small to bias cluster-count cosmology.[^raw] Using scale-dependent LLR parameters, the E14 analytical model predicts $\langle \ln M_{\mathrm{halo}} \mid M_{\mathrm{gas}} \rangle$ and $\langle \ln M_{\mathrm{halo}} \mid M_{\mathrm{star}} \rangle$ with sub-percent accuracy.[^raw]
- **Negative star–gas covariance:** The correlation coefficient $r_{\mathrm{gas,star}}$ at fixed halo mass is generally negative in massive clusters (indicating a partially closed baryon box that closes tighter at later times), but weakens toward zero both in low-mass groups (where feedback ejects baryons beyond $R_{500}$) and at the highest masses (where the small stellar mass fraction and scatter leave little lever arm for coupling).[^raw]
- **Cosmological insensitivity:** Repeating the analysis on the [WMAP](../entities/wmap.md)9 cosmology suite of [BAHAMAS](../entities/bahamas.md) at $z=0$, $0.5$, and $1.0$ yields consistent log-normal residuals and LLR scaling and covariance trends.[^raw]

## Key Equations & Formalism

- **Locally linear log-mean scaling relation:**
  $$\langle s_a \, | \, \mu, z \rangle = \pi_a(\mu, z) + \alpha_a(\mu, z)\,\mu$$
  where $s_a = \ln S_a$ is the natural logarithm of halo property $a \in \{\mathrm{gas}, \mathrm{star}\}$, $\mu = \ln M_{\Delta}$, $\pi_a(\mu,z)$ is the local intercept (normalization $e^{\pi_a}$), and $\alpha_a(\mu,z)$ is the local slope.[^raw]

- **Weighted square error and Gaussian kernel:**
  $$\epsilon_a^2(\mu) = \sum_{i=1}^{n} w_i^2 \left(s_{a,i} - \alpha_a(\mu)\mu_i - \pi_a(\mu)\right)^2, \qquad w_i = \frac{1}{\sqrt{2\pi}\sigma_{\mathrm{LLR}}} \exp\left\{-\frac{\mu_i^2}{2\sigma_{\mathrm{LLR}}^2}\right\}$$
  where $\mu_i \equiv \ln(M_{\mathrm{halo},i}/M)$ relative to filter scale $M \equiv e^{\mu}$ and $\sigma_{\mathrm{LLR}} = 0.46$ ($0.2\,$dex).[^raw]

- **Unbiased weighted local property covariance estimator:**
  $$C_{a,b} = A \sum_{i=1}^{n} w_i \, \delta s_{a,i} \, \delta s_{b,i}, \qquad A = \frac{\sum_{i=1}^{n} w_i}{\left(\sum_{i=1}^{n} w_i\right)^2 - \sum_{i=1}^{n} w_i^2}$$
  where $\delta s_{a,i} \equiv s_{a,i} - \alpha_a \mu_i - \pi_a$ is the residual from the local best fit.[^raw]

- **Star–gas correlation coefficient:**
  $$r_{\mathrm{gas,star}} = \frac{C_{\mathrm{gas,star}}}{\sqrt{C_{\mathrm{gas,gas}} \, C_{\mathrm{star,star}}}}$$
  measuring the off-diagonal coupling between hot gas mass and stellar mass at fixed halo mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\Delta}$ | Total halo mass within average density $\Delta \rho_{\mathrm{crit}}(z)$ ($\Delta = 500, 200$) | $\mathrm{M}_{\odot}$ (not $h^{-1}\mathrm{M}_{\odot}$) |
| $M_{\mathrm{gas}}$ | Hot phase gas mass ($T > 10^5\,\mathrm{K}$) within $R_{\Delta}$ | $\mathrm{M}_{\odot}$ |
| $M_{\mathrm{star}}$ | Aggregate stellar mass of all star particles within $R_{\Delta}$ | $\mathrm{M}_{\odot}$ |
| $\rho_{\mathrm{crit}}(z)$ | Critical density of the universe at redshift $z$ | mass density |
| $R_{\Delta}$ | Characteristic spherical radius enclosing $\Delta \rho_{\mathrm{crit}}(z)$ | physical/comoving length |
| $\mu$ | Natural logarithm of halo mass, $\ln M_{\Delta}$ ($\mu_i \equiv \ln(M_{\mathrm{halo},i}/M)$) | dimensionless |
| $s_a$ | Natural logarithm of halo property $S_a$ ($a \in \{\mathrm{gas}, \mathrm{star}\}$) | dimensionless |
| $\pi_a(\mu, z)$ | Local LLR intercept (property normalization $e^{\pi_a}$) | dimensionless |
| $\alpha_a(\mu, z)$ | Local LLR slope of property $s_a$ with respect to $\mu$ | dimensionless |
| $\sigma_a(\mu)$ | Intrinsic rms natural-log scatter of property $a$ at fixed halo mass | dimensionless |
| $\sigma_{\mathrm{LLR}}$ | Gaussian log-mass kernel width for LLR ($0.46 \equiv 0.2\,$dex) | dimensionless |
| $w_i$ | Gaussian LLR weight for halo $i$ centered on mass scale $M$ | dimensionless |
| $C_{a,b}$ | Unbiased weighted local property covariance matrix | dimensionless |
| $r_{\mathrm{gas,star}}$ | Local Pearson correlation coefficient between $M_{\mathrm{gas}}$ and $M_{\mathrm{star}}$ | dimensionless |

## Data, Mocks & Tools Used

- [BAHAMAS](../entities/bahamas.md) — Volume-complete $400\,h^{-1}\,\mathrm{Mpc}$ hydrodynamical simulation suite (Planck 2013 and WMAP9 cosmologies) providing the main halo sample at $z=0, 0.5, 1.0$.[^raw]
- **MACSIS** (`entities/macsis`, candidate) — Ensemble of 390 hydrodynamical zoom-in cluster simulations drawn from a $3.2\,\mathrm{Gpc}$ parent N-body volume to extend [BAHAMAS](../entities/bahamas.md) above $3 \times 10^{14}\,\mathrm{M}_{\odot}$.[^raw]
- [Gadget-3](../entities/gadget-3.md) — Smoothed particle hydrodynamics (SPH) code used to run [BAHAMAS](../entities/bahamas.md) and **MACSIS** (`entities/macsis`, candidate) with [OWLS](../entities/owls.md) sub-grid physics.[^raw]

## Entities Mentioned

- [BAHAMAS](../entities/bahamas.md) — Primary $400\,h^{-1}\,\mathrm{Mpc}$ cosmological hydrodynamical simulation suite.[^raw]
- **MACSIS** (`entities/macsis`, candidate) — High-mass zoom-in simulation extension using BAHAMAS sub-grid physics.[^raw]
- [OWLS](../entities/owls.md) — OverWhelmingly Large Simulations project providing the sub-grid cooling, star formation, and feedback prescriptions.[^raw]
- [Gadget-3](../entities/gadget-3.md) — SPH simulation code.[^raw]
- [Planck](../entities/planck.md) — Source of the fiducial 2013 flat $\Lambda$CDM cosmological parameters.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmology suite of BAHAMAS used to test cosmological parameter sensitivity.[^raw]
- **Rhapsody-G** (`entities/rhapsody-g`, candidate) — Zoom-in cluster simulation of ten $10^{15}\,\mathrm{M}_{\odot}$ halos compared for $M_{\mathrm{star}}$ scatter and $r_{\mathrm{gas,star}}$.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — TNG100 and TNG300 simulations compared for $M_{\mathrm{star}}$ scatter at $\sim 10^{14}\,\mathrm{M}_{\odot}$.[^raw]
- [SDSS](../entities/sdss.md) — Observational cluster sample compared for central galaxy stellar mass scatter.[^raw]
- [LoCuSS](../entities/locuss.md) — Multi-wavelength cluster survey cited as a near-term observational testbed for star–gas covariance.[^raw]
- [XXL](../entities/xxl.md) — X-ray cluster survey cited for future empirical tests.[^raw]
- [DES](../entities/des.md) — Optical survey cited for future multi-wavelength empirical tests.[^raw]

## Concepts Covered

- [Mass-Richness / Scaling Relations](../concepts/mass-richness-relation.md) — Mass-localized power-law parameterizations of $M_{\mathrm{gas}}$ and $M_{\mathrm{star}}$ vs. $M_{\mathrm{halo}}$.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Unbiased weighted local covariance matrix $C_{a,b}$ and off-diagonal star–gas correlation $r_{\mathrm{gas,star}}$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova and AGN feedback driving baryon ejection in groups and shaping the closed-box transition.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Impact of running MPR slopes/scatters and log-normality on cluster-count likelihoods and E14 population modeling.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Mass function shape entering the E14 analytical population statistics.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint optical ($M_{\mathrm{star}}$) and X-ray/SZ ($M_{\mathrm{gas}}$) property covariance.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Noted as an observational source of additional scatter beyond the 3D intrinsic halo scatter measured here.[^raw]

## Limitations & Caveats

- **Model dependence of higher-order statistics:** While [BAHAMAS](../entities/bahamas.md) and **MACSIS** (`entities/macsis`, candidate) are calibrated to match the local galaxy stellar mass function and group/cluster hot gas fractions, the running of slopes, scatters, and star–gas covariance remain model-dependent predictions of the specific sub-grid physics.[^raw]
- **3D intrinsic properties vs. projected observables:** The study measures 3D spherically integrated $M_{\mathrm{star}}$ and $M_{\mathrm{gas}}$ ($T > 10^5\,\mathrm{K}$) within $R_{\Delta}$ rather than projected observational proxies, which carry additional projection scatter and selection effects.[^raw]
- **Cosmology and redshift offset between suites:** **MACSIS** (`entities/macsis`, candidate) differs slightly from [BAHAMAS](../entities/bahamas.md) in cosmology ($<2\%$ baryon fraction re-normalization applied) and in the intermediate redshift slice ($z = 0.46$ vs. $z = 0.5$, left uncorrected due to weak redshift evolution).[^raw]

## Key Figures

- `regression_M_Mgas__500_gaussian.png` — LLR fits to $M_{\mathrm{gas}}$ versus total halo mass at $\Delta = 500$ across $z = 0$, $0.5$, and $1.0$.[^raw]
- `regression_M_Mgas__200_gaussian.png` — LLR fits to $M_{\mathrm{gas}}$ versus total halo mass at $\Delta = 200$ across $z = 0$, $0.5$, and $1.0$.[^raw]
- `regression_M_Mstar__500_gaussian.png` — LLR fits to $M_{\mathrm{star}}$ versus total halo mass at $\Delta = 500$ across $z = 0$, $0.5$, and $1.0$.[^raw]
- `regression_M_Mstar__200_gaussian.png` — LLR fits to $M_{\mathrm{star}}$ versus total halo mass at $\Delta = 200$ across $z = 0$, $0.5$, and $1.0$.[^raw]
- `mass_evolution_M_Mgas__500_gaussian.png` — Mass and redshift dependence of the LLR slope and rms natural-log scatter of $M_{\mathrm{gas}}$ at $\Delta = 500$ with $1\sigma$ bootstrap errors.[^raw]
- `mass_evolution_M_Mstar__500_gaussian.png` — Mass and redshift dependence of the LLR slope and rms natural-log scatter of $M_{\mathrm{star}}$ at $\Delta = 500$ with $1\sigma$ bootstrap errors.[^raw]
- `f-norm.png` — LLR normalizations of hot gas mass and stellar mass expressed as mass fractions $f_a = e^{\pi_a(\mu,z)}/M$.[^raw]
- `residuals_M_Mgas__500_gaussian.png` — Residual distribution of $M_{\mathrm{gas}}$ about the LLR fit at $\Delta = 500$.[^raw]
- `residuals_M_Mstar__500_gaussian.png` — Residual distribution of $M_{\mathrm{star}}$ about the LLR fit at $\Delta = 500$.[^raw]
- `qq_M_Mgas__500_gaussian.png` — Quantile-quantile diagnostic of log-normality for $M_{\mathrm{gas}}$ residuals at $\Delta = 500$.[^raw]
- `qq_M_Mstar__500_gaussian.png` — Quantile-quantile diagnostic of log-normality for $M_{\mathrm{star}}$ residuals at $\Delta = 500$.[^raw]
- `correlation_500_gaussian.png` — Star–gas correlation coefficient $r_{\mathrm{gas,star}}$ as a function of halo mass and redshift at $\Delta = 500$.[^raw]
- `MF.png` — Halo mass function of the combined simulation sample.[^raw]
- `E14-Mgas.png` — Validation of the Evrard et al. (2014) analytical model for $\langle \ln M_{\mathrm{halo}} \mid M_{\mathrm{gas}} \rangle$.[^raw]
- `E14-Mstar.png` — Validation of the Evrard et al. (2014) analytical model for $\langle \ln M_{\mathrm{halo}} \mid M_{\mathrm{star}} \rangle$.[^raw]

[^raw]: Arya Farahi (2018). "Localized massive halo properties in Bahamas and Macsis simulations: scalings, log-normality, and covariance." 2018MNRAS.478.2618F.
