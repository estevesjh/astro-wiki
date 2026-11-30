---
type: Source
title: "Constraints on Ω<SUB>m</SUB>, Ω<SUB>Λ</SUB>, and σ<SUB>8</SUB> from Galaxy Cluster Redshift Distributions"
description: "Forecasts constraints on Ω_m, Ω_Λ, and σ_8 from galaxy cluster redshift distributions in future Sunyaev-Zel'dovich effect surveys using Monte Carlo and Fisher matrix analyses."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "cosmological-parameters"]
aliases: ["2001ApJ...560L.111H", "astro-ph/0105396"]
bibcode: "2001ApJ...560L.111H"
arxiv: "astro-ph/0105396"
doi: "10.48550/arXiv.astro-ph/0105396"
year: 2001
first_author: "Holder, Gilbert"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001ApJ...560L.111H"
sources:
  - id: "raw"
    resource: "../../raw/2001ApJ...560L.111H"
    title: "Constraints on Ω<SUB>m</SUB>, Ω<SUB>Λ</SUB>, and σ<SUB>8</SUB> from Galaxy Cluster Redshift Distributions"
    author: "human:holder"
    last_modified: "2001-01-01T00:00:00Z"
---

# Holder (2001): Constraints on Ω<SUB>m</SUB>, Ω<SUB>Λ</SUB>, and σ<SUB>8</SUB> from Galaxy Cluster Redshift Distributions

## Summary

Holder, Haiman, and Mohr (2001) investigate the constraining power of galaxy cluster redshift distributions ($dN/dz$) from future Sunyaev-Zel'dovich effect (SZE) surveys on the matter density $\Omega_m$, vacuum energy density $\Omega_\Lambda$ (assuming $w = -1$ in general non-flat cosmologies), and matter power spectrum normalization $\sigma_8$.[^raw] By assuming a constant mass threshold $M_{\rm lim}$ independent of redshift and cosmology, and fixing the matter power spectrum shape to a fiducial flat $\Lambda$CDM model ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.65$, $\sigma_8 = 1.0$, $n = 1$, $\Omega_b h^2 = 0.02$), the authors isolate the cosmological sensitivity arising from the linear growth factor $D(z)$ and comoving volume element $dV/dz\,d\Omega$.[^raw]

Using both a 3000-realization Monte Carlo likelihood analysis with the Poisson Cash $C$-statistic and a Fisher matrix formalism binned at $\Delta z = 0.01$, they demonstrate that cluster counts produce parameter degeneracies orthogonal to those from high-redshift Type Ia supernovae, cosmic microwave background (CMB) anisotropies, and local massive cluster abundances.[^raw] While cluster counts out to $z \sim 0.5$ tightly constrain $\Omega_m$ and $\sigma_8$, clusters at $z > 0.5$ are essential for breaking degeneracies and constraining $\Omega_\Lambda$, because at lower redshifts volume and growth-rate effects largely offset each other.[^raw]

The authors evaluate three representative SZE survey regimes: a deep small-area survey ($M_{\rm lim} = 10^{14}\,h^{-1}\,{\rm M_\odot}$ over $12\,{\rm deg}^2$), a wide ground-based bolometer array survey ($M_{\rm lim} = 2.5 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$ over $4000\,{\rm deg}^2$), and an all-sky *Planck*-like survey ($M_{\rm lim} = 8 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$ over $50\%$ of the sky).[^raw] They conclude that realizing the statistical precision of these surveys will require calibrating the halo mass function to better than $10\%$ and determining the survey limiting mass to better than $5\%$ via multi-wavelength follow-up.[^raw]

## Key Claims & Measurements

- **Deep, small-area SZE survey ($M_{\rm lim} = 10^{14}\,h^{-1}\,{\rm M_\odot}$, $12\,{\rm deg}^2$):** Yields $\sim 400$ clusters and marginalized uncertainties (with complete redshift information) of $6\%$ on $\Omega_m$, $15\%$ on $\Omega_\Lambda$, and $3\%$ on $\sigma_8$.[^raw]
- **Wide ground-based bolometer array ($M_{\rm lim} = 2.5 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$, $4000\,{\rm deg}^2$):** Achieves single-parameter uncertainties of $\sim 0.7\%$ on $\Omega_m$, $\sim 2\%$ on $\Omega_\Lambda$, and $\sim 0.5\%$ on $\sigma_8$ with complete redshifts; without redshifts beyond $z = 0.5$, these degrade to $3\%$, $23\%$, and $3\%$, respectively.[^raw]
- **All-sky SZE survey like *Planck* ($M_{\rm lim} = 8 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$, $50\%$ sky coverage, $\sim 1\,{\rm deg}^{-2}$):** Yields single-parameter uncertainties of $1\%$ on $\Omega_m$, $4\%$ on $\Omega_\Lambda$, and $0.9\%$ on $\sigma_8$ with complete redshifts, degrading to $2\%$, $26\%$, and $2\%$ if redshift information is limited to $z < 0.5$ (e.g., via SDSS overlap).[^raw]
- **Fisher matrix vs. Monte Carlo agreement:** Confidence contours in the $\Omega_m$–$\Omega_\Lambda$ plane agree closely between Monte Carlo and Fisher matrix methods, whereas contours involving $\sigma_8$ show non-negligible differences due to non-Gaussianity in the $\sigma_8$ likelihood direction.[^raw]
- **Systematic error sensitivity:** Testing a mass function tilt ($\times \sigma(M)^{0.1}$), a $-10\%$ mass function amplitude shift, and a $+5\%$ offset in $M_{\rm lim}$ for the $4000\,{\rm deg}^2$ survey produces biases in $\Omega_m$ and $\Omega_\Lambda$ comparable to the $1\sigma$ statistical uncertainties, while also biasing $\sigma_8$.[^raw]
- **Calibration requirements:** Achieving unbiased constraints requires theoretical halo mass functions accurate to better than $10\%$ (compared to the $30\%$ uncertainty in Jenkins et al. 2001) and limiting mass calibration to better than $5\%$ using multi-wavelength (e.g., X-ray and SZE) follow-up.[^raw]

## Key Equations & Formalism

- **Jenkins et al. (2001) halo mass function:**
  $$\frac{dn}{dM} = 0.315 \frac{\rho_\circ}{M^2} \frac{d \ln \sigma^{-1}}{d\ln M} \exp \left[-|\ln \sigma^{-1} + 0.61|^{3.8}\right]$$
  where $\rho_\circ$ is the present-day mean matter density and $\sigma(M,z) = \sigma(M,z=0) D(z)$ is the linear density-field variance smoothed with a top-hat filter at mass $M$, evolved via the linear growth factor $D(z)$.[^raw]

- **Poisson Cash $C$-statistic for Monte Carlo likelihoods:**
  $$-2 \ln \mathcal{L} = -2 \sum_{a=1}^{N} n_a \ln e_a - e_a - \ln n_a !$$
  where $n_a$ and $e_a$ are the observed and expected cluster counts in redshift bin $a$ ($\Delta z = 0.01$), and $N$ is the total number of bins.[^raw]

- **Poisson Fisher matrix:**
  $$-\frac{\partial^2 \ln \mathcal{L}}{\partial p_i \partial p_j} = \sum_{a=1}^{N} \frac{\partial e_a}{\partial p_i} \frac{\partial e_a}{\partial p_j} \frac{1}{m_a}$$
  where $m_a$ is the expected count in bin $a$ for the fiducial model and $p_i \in \{\Omega_m, \Omega_\Lambda, \sigma_8\}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\Omega_\Lambda$ | Vacuum energy density parameter ($w = -1$) | dimensionless |
| $\sigma_8$ | Linear matter power spectrum normalization at $8\,h^{-1}\,{\rm Mpc}$ | dimensionless |
| $M_{\rm lim}$ | Minimum observable cluster mass threshold | $h^{-1}\,{\rm M_\odot}$ |
| $dn/dM$ | Comoving differential halo number density | $h^3\,{\rm Mpc}^{-3}\,{\rm M_\odot}^{-1}$ |
| $\sigma(M,z)$ | RMS linear density fluctuation on mass scale $M$ at redshift $z$ | dimensionless |
| $D(z)$ | Linear growth factor | dimensionless |
| $\rho_\circ$ | Present-day mean matter density of the universe | $M_\odot\,{\rm Mpc}^{-3}$ |
| $dV/dz\,d\Omega$ | Comoving volume per unit redshift and solid angle | ${\rm Mpc}^3\,{\rm sr}^{-1}$ |
| $n_a, e_a, m_a$ | Observed, expected, and fiducial cluster counts in redshift bin $a$ | counts |
| $\Delta z$ | Redshift bin width ($\Delta z = 0.01$) | dimensionless |

## Data, Mocks & Tools Used

- **Monte Carlo Mock Catalogs** — 3000 Poisson realizations of cluster redshift distributions generated from the fiducial flat $\Lambda$CDM model to validate Fisher matrix confidence regions.[^raw]
- **Eisenstein & Hu (1999) Transfer Function** — Used to compute the fiducial matter power spectrum for $\sigma(M, z=0)$.[^raw]
- **Jenkins et al. (2001) Mass Function** — Fitting formula from cosmological simulations used to predict comoving cluster number densities.[^raw]
- [Planck](../entities/planck.md) — Modeled as a benchmark all-sky SZE survey ($M_{\rm lim} = 8 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$, $50\%$ sky coverage).[^raw]
- [SDSS](../entities/sdss.md) — Cited as a wide-field optical survey for obtaining $z < 0.5$ cluster redshifts via cross-correlation with *Planck*.[^raw]

## Entities Mentioned

- [Planck](../entities/planck.md) — Benchmark all-sky SZE cluster survey.
- [SDSS](../entities/sdss.md) — Wide-field optical survey for $z < 0.5$ cluster redshift follow-up.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter forecasting from cluster redshift distributions $dN/dz$.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — SZE cluster detection motivating redshift-independent mass thresholds.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Jenkins et al. (2001) mass function and sensitivity to amplitude/tilt systematics.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Poisson Fisher matrix and Cash $C$-statistic likelihood forecasting.
- [Dark Energy](../concepts/dark-energy.md) — Constraints on vacuum energy density $\Omega_\Lambda$ in non-flat universes.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Specialized to $w \equiv dp/d\rho = -1$ (extending Haiman, Mohr, & Holder 2000).
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray and SZE follow-up needed to calibrate $M_{\rm lim}$ to $<5\%$.

## Limitations & Caveats

- Assumes a constant mass threshold $M_{\rm lim}$ independent of redshift and cosmology, neglecting realistic instrument selection functions and cosmological scaling of SZE detectability.[^raw]
- Fixes the matter power spectrum shape ($h = 0.65$, $n = 1$, $\Omega_b h^2 = 0.02$) to the fiducial model across all parameter variations to isolate growth and volume effects.[^raw]
- Assumes pure Poisson errors in redshift bins, neglecting sample variance and systematic uncertainties from cluster evolution or scatter in the mass-observable relation.[^raw]
- Does not exploit the observed cluster mass distribution (only total counts above $M_{\rm lim}$ per redshift bin are used).[^raw]

## Key Figures

- `fig1.eps` — Differential and cumulative cluster counts vs. redshift and 68%/95% confidence contours in $\Omega_m$–$\Omega_\Lambda$, $\Omega_m$–$\sigma_8$, and $\Omega_\Lambda$–$\sigma_8$ for $M_{\rm lim} = 10^{14}\,h^{-1}\,{\rm M_\odot}$ ($12\,{\rm deg}^2$), comparing Monte Carlo and Fisher matrix results with SNe, CMB flatness, and local massive cluster degeneracies.[^raw]
- `fig2.eps` — Fisher matrix 68%/95% confidence contours for $M_{\rm lim} = 2.5 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$ ($4000\,{\rm deg}^2$), showing parameter shifts from systematic mass-function tilt ($\sigma^{0.1}$), amplitude reduction ($-10\%$), and limiting-mass offset ($+5\%$).[^raw]
- `fig3.eps` — Fisher matrix 95% confidence contours for a *Planck*-like survey ($M_{\rm lim} = 8 \times 10^{14}\,h^{-1}\,{\rm M_\odot}$, $50\%$ sky), comparing constraints from $z < 0.5$, $z > 0.5$, and the full redshift sample.[^raw]

[^raw]: Holder, Gilbert (2001). "Constraints on Ω<SUB>m</SUB>, Ω<SUB>Λ</SUB>, and σ<SUB>8</SUB> from Galaxy Cluster Redshift Distributions." 2001ApJ...560L.111H.
