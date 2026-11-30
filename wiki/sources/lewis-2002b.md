---
type: Source
title: "Cosmological parameters from CMB and other data: A Monte Carlo approach"
description: "Presents a fast Markov Chain Monte Carlo (MCMC) cosmological parameter estimation framework using CAMB and applies it to CMB, LSS, Type Ia supernovae, HST, and BBN datasets."
tags: ["cosmology", "cmb", "mcmc"]
aliases: ["2002PhRvD..66j3511L", "astro-ph/0205436"]
bibcode: "2002PhRvD..66j3511L"
arxiv: "astro-ph/0205436"
doi: "10.48550/arXiv.astro-ph/0205436"
year: 2002
first_author: "Lewis, Antony"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002PhRvD..66j3511L"
sources:
  - id: "raw"
    resource: "../../raw/2002PhRvD..66j3511L"
    title: "Cosmological parameters from CMB and other data: A Monte Carlo approach"
    author: "human:lewis"
    last_modified: "2002-01-01T00:00:00Z"
---

# Lewis (2002): Cosmological parameters from CMB and other data: A Monte Carlo approach

## Summary
This paper introduces a fast Markov Chain Monte Carlo (MCMC) framework for exploring high-dimensional cosmological parameter spaces, computing theoretical CMB and matter power spectra numerically with [CAMB](../entities/camb.md). Because MCMC sampling scales approximately linearly with parameter count rather than exponentially like grid-based methods, the authors rapidly explore 6-, 7-, 9-, and 11-parameter cosmological models.[^raw]

The authors first derive constraints from Cosmic Microwave Background (CMB) temperature anisotropy measurements alone (COBE, BOOMERANG, MAXIMA, DASI, VSA, and CBI), identifying well-determined orthogonal parameter combinations and demonstrating the effect of priors on derived parameters. They then combine the CMB data with external probes—the [Hubble Space Telescope (HST)](../entities/hst.md) Key Project $h$ prior, the [2dF Galaxy Redshift Survey](../entities/2df.md) galaxy power spectrum, Type Ia supernovae, and Big Bang Nucleosynthesis (BBN)—to constrain spatial curvature, neutrino mass, the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md), and primordial tensor amplitudes.[^raw]

In addition to cosmological constraints, the paper details key statistical techniques for MCMC parameter estimation in cosmology: importance sampling for incorporating new data or changing priors, comparing mean likelihoods against marginalized posteriors to diagnose non-Gaussianity and prior sensitivity, hyperparameter-based dataset consistency tests, and analytic marginalization over nuisance calibration or normalization parameters.[^raw]

## Key Claims & Measurements
- **Spatial curvature (CMB + HST):** Combining CMB data with the HST Key Project Gaussian prior $h = 0.72 \pm 0.08$ yields $\Omega_K = 0.00 \pm 0.03$, consistent with a flat universe.[^raw]
- **Flat 6-parameter CMB-only constraints (+VSA+CBI):** Marginalizing over $[\Omega_b h^2, \Omega_c h^2, h, n_s, z_{\mathrm{re}}, A_s]$ gives $\Omega_b h^2 = 0.0216 \pm 0.0022$, $n_s = 0.982 \pm 0.050$, $v_1 \equiv \Omega_m h^{2.4} (\sigma_8 e^{-\tau}/0.7)^{-0.85} = 0.113 \pm 0.0048$, and $v_2 \equiv \sigma_8 e^{-\tau} (h/0.7)^{0.5} (\Omega_m/0.3)^{-0.08} = 0.70 \pm 0.06$.[^raw]
- **Combined dataset 6-parameter constraints (CMB + HST + 2dF + BBN + SNe Ia):** $\Omega_b h^2 = 0.0212 \pm 0.0014$, $n_s = 0.980 \pm 0.037$, $v_1 = 0.111 \pm 0.0038$, and $v_2 = 0.70 \pm 0.04$.[^raw]
- **CMB degeneracy direction:** Marginalizing over $\sigma_8$ and $z_{\mathrm{re}}$ in the flat 6-parameter CMB-only analysis yields the principal component $\Omega_m h^{2.9} = 0.096 \pm 9\%$.[^raw]
- **Correlated $\omega_b$–$n_s$ constraint (CMB-only):** The orthogonalized combinations are $n_s - (\omega_b - 0.022)/0.043 = 0.98 \pm 0.04$ and $n_s + (\omega_b - 0.022)/0.043 = 0.98 \pm 0.09$.[^raw]
- **Neutrino mass upper limit:** Joint analysis of CMB and external data constrains the neutrino mass to $m_\nu \lesssim 0.3\text{ eV}$.[^raw]
- **Prior sensitivity of weakly constrained parameters:** Using CMB data alone, the $95\%$ confidence limit on the Hubble parameter shifts from $h < 0.89$ (with a flat prior on $h$) to $h < 0.59$ (with a flat prior on $\Omega_\Lambda$).[^raw]

## Key Equations & Formalism
- **Prior transformation between $h$ and $\Omega_\Lambda$ as base parameters:**
  $$P(h,\Omega_{\mathrm{b}} h^2, \Omega_{\mathrm{c}} h^2,\Omega_K) = P(\Omega_\Lambda,\Omega_{\mathrm{b}} h^2, \Omega_{\mathrm{c}} h^2,\Omega_K) \frac{\partial\Omega_\Lambda}{\partial h} = 2\frac{\Omega_{\mathrm{m}}}{h}P(\Omega_\Lambda,\Omega_{\mathrm{b}} h^2, \Omega_{\mathrm{c}} h^2,\Omega_K)$$
  where $\Omega_{\mathrm{m}} \equiv \Omega_{\mathrm{c}} + \Omega_{\mathrm{b}}$ and $h = \sqrt{(\Omega_{\mathrm{b}} h^2 + \Omega_{\mathrm{c}} h^2)/(1 - \Omega_\Lambda - \Omega_K)}$.[^raw]

- **Posterior mean-likelihood goodness-of-fit estimator:**
  $$\text{`$P(D)$'} = \frac{\int \mathrm{d}\boldsymbol{\theta}\, P(D|\boldsymbol{\theta}) P(\boldsymbol{\theta}|D)}{\int \mathrm{d}\boldsymbol{\theta}\, P(\boldsymbol{\theta}|D)} \approx \frac{1}{N}\sum_{n=1}^N P(D|\boldsymbol{\theta}_n)$$
  where $\boldsymbol{\theta}_n$ are $N$ MCMC samples from the posterior $P(\boldsymbol{\theta}|D)$.[^raw]

- **Hyperparameter evidence ratio for dataset consistency:**
  $$\frac{P(D|\boldsymbol{\theta},H_1)}{P(D|\boldsymbol{\theta},H_0)} = \prod_k \frac{2^{n_k/2+1}\Gamma(n_k/2+1)}{(\chi^2_k +2) e^{-\chi_k^2/2}}$$
  where $k$ indexes independent datasets each containing $n_k$ data points, comparing hypothesis $H_1$ (hyperparameter weights needed) against $H_0$ (no hyperparameters).[^raw]

- **Analytic marginalization over a calibration or normalization parameter $\alpha$ with a flat prior:**
  $$-2\ln L = \mathbf{d}^T\left( \boldsymbol{N}^{-1} - \frac{\boldsymbol{N}^{-1} \mathbf{v} \mathbf{v}^T \boldsymbol{N}^{-1}}{\mathbf{v}^T \boldsymbol{N}^{-1} \mathbf{v}} \right)\mathbf{d} + \ln(\mathbf{v}^T \boldsymbol{N}^{-1} \mathbf{v}) + \text{const}$$
  where $\mathbf{d}$ is the residual vector, $\mathbf{v}$ is the template vector multiplied by $\alpha$, and $\boldsymbol{N}$ is the noise covariance matrix.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\omega_{\mathrm{b}} \equiv \Omega_{\mathrm{b}} h^2$ | Physical baryon density | dimensionless |
| $\omega_{\mathrm{c}} \equiv \Omega_{\mathrm{c}} h^2$ | Physical cold dark matter density | dimensionless |
| $\Omega_{\mathrm{m}} \equiv \Omega_{\mathrm{c}} + \Omega_{\mathrm{b}}$ | Total matter density parameter | dimensionless (critical units) |
| $\Omega_\Lambda$ | Dark energy density parameter | dimensionless (critical units) |
| $\Omega_K \equiv 1 - \Omega_{\mathrm{tot}}$ | Spatial curvature parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\text{ km s}^{-1}\text{ Mpc}^{-1})$ |
| $z_{\mathrm{re}}$ | Redshift where reionization fraction is $0.5$ | dimensionless |
| $\tau$ | Optical depth to reionization | dimensionless |
| $A_s$ | Initial scalar power spectrum amplitude | dimensionless |
| $n_s$ | Initial scalar spectral index | dimensionless |
| $\sigma_8$ | Linear rms mass fluctuation in $8\,h^{-1}\text{ Mpc}$ spheres | dimensionless |
| $m_\nu$ | Neutrino mass | $\text{eV}$ |
| $t_0$ | Age of the universe | $\text{Gyr}$ |

## Data, Mocks & Tools Used
- [CAMB](../entities/camb.md) — Parallelized Boltzmann code used to compute theoretical CMB and matter power spectra.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Predecessor Boltzmann code upon which CAMB is based.[^raw]
- **RADPACK** (`entities/radpack`, candidate) — Source of offset-lognormal band-powers and covariance matrix for COBE.[^raw]
- [COBE](../entities/cobe.md), **BOOMERANG** (`entities/boomerang`, candidate), **MAXIMA** (`entities/maxima`, candidate), **DASI** (`entities/dasi`, candidate), **VSA** (`entities/vsa`, candidate), and **CBI** (`entities/cbi`, candidate) — CMB temperature anisotropy band-power datasets.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Key Project Gaussian prior $h = 0.72 \pm 0.08$.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Galaxy power spectrum from the first 147,000 redshifts over $0.02 < k/(h\text{ Mpc}^{-1}) < 0.15$.[^raw]
- **Supernova Cosmology Project** (`entities/supernova-cosmology-project`, candidate) — 54 Type Ia supernovae (fit C) effective magnitudes and errors.[^raw]

## Entities Mentioned
- [CAMB](../entities/camb.md) — Numerical Boltzmann solver for theoretical predictions.
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Large-scale structure galaxy power spectrum constraint.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Hubble constant measurement prior.
- [COBE](../entities/cobe.md) — Large-scale CMB temperature anisotropy data.
- **BOOMERANG** (`entities/boomerang`, candidate) — Balloon-borne CMB temperature anisotropy data.
- **MAXIMA** (`entities/maxima`, candidate) — Balloon-borne CMB temperature anisotropy data.
- **DASI** (`entities/dasi`, candidate) — Ground-based interferometric CMB temperature anisotropy data.
- **VSA** (`entities/vsa`, candidate) — Very Small Array CMB temperature anisotropy data.
- **CBI** (`entities/cbi`, candidate) — Cosmic Background Imager mosaic CMB temperature anisotropy data ($\ell \lesssim 2000$).
- [CMBFAST](../entities/cmbfast.md) — Boltzmann solver reference.
- **RADPACK** (`entities/radpack`, candidate) — COBE likelihood and band-power package.
- **Supernova Cosmology Project** (`entities/supernova-cosmology-project`, candidate) — Type Ia supernova magnitude-redshift data.

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior sampling, importance sampling, prior sensitivity, and evidence-ratio hyperparameter tests.
- [Dark Energy](../concepts/dark-energy.md) — Constraints on $\Omega_\Lambda$ and dark energy density in flat and non-flat models.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Joint parameter constraints including the dark energy equation of state in extended parameterizations.
- **Markov Chain Monte Carlo (MCMC)** (`concepts/mcmc`, candidate) — Linearly scaling posterior sampling methodology for cosmological parameter estimation.
- **Importance Sampling** (`concepts/importance-sampling`, candidate) — Reweighting MCMC chains to incorporate new datasets, alter priors, or assess consistency.
- **Neutrino Mass** (`concepts/neutrino-mass`, candidate) — Upper bound $m_\nu \lesssim 0.3\text{ eV}$ from combined cosmological probes.

## Limitations & Caveats
- Models assume purely adiabatic Gaussian primordial perturbations in the growing mode, three neutrino species, non-interacting cold dark matter, and standard general relativity.[^raw]
- Small-scale CBI deep-pointing excess power is excluded; only the first 8 odd-binned mosaic points ($\ell \lesssim 2000$) are used because non-linear or non-standard small-scale effects are not modeled.[^raw]
- CBI and VSA are assumed to share a $10\%$ correlated calibration uncertainty (neglecting a $\sim 3\%$ uncorrelated difference), while all other CMB datasets are treated as independent.[^raw]
- Reionization is modeled with a rapid transition at $z_{\mathrm{re}}$, neglecting duration effects, Helium reionization, and inhomogeneities.[^raw]
- For 2dF, galaxy bias and evolution are assumed scale-independent over $0.02 < k/(h\text{ Mpc}^{-1}) < 0.15$ where non-linear effects are neglected.[^raw]
- Top-hat priors ($4 < z_{\mathrm{re}} < 20$, $0.4 < h < 1.0$, $-0.3 < \Omega_K < 0.3$, $\Omega_\Lambda > 0$, $10\text{ Gyr} < t_0 < 20\text{ Gyr}$) and the choice of base parameterization affect weakly constrained parameter tails.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Lewis, Antony (2002). "Cosmological parameters from CMB and other data: A Monte Carlo approach." 2002PhRvD..66j3511L.
