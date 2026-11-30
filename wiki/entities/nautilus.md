---
type: Entity
title: "NAUTILUS"
description: "Open-source Python implementation of neural-network-boosted dynamic importance nested sampling for Bayesian posterior and evidence estimation."
tags: ["code", "bayesian-inference"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:24:22Z }
sources:
  - id: "euclid-2026c"
    resource: "../sources/euclid-2026c.md"
    title: "Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "lange-2023"
    resource: "../sources/lange-2023.md"
    title: "NAUTILUS: boosting Bayesian importance nested sampling with deep learning"
    author: "human:lange-johannes-u"
    last_modified: 2023-01-01T00:00:00Z
---

# NAUTILUS

## Overview
`nautilus` is an open-source, MIT-licensed Python implementation of a neural-network-boosted importance nested sampling (INS) algorithm for Bayesian posterior and evidence estimation.[^lange-2023] Unlike standard nested sampling and Markov chain Monte Carlo (MCMC) samplers that discard rejected proposals, `nautilus` retains all likelihood evaluations by partitioning shrinking bounding volumes into non-overlapping shells and weighting each sample with a pseudo-importance sampling density.[^lange-2023] During the exploration phase, it trains neural network regressors on previously evaluated points to construct tighter proposal volumes inside multi-ellipsoidal bounds around the live set, and then executes a dynamic sampling phase to reach a target effective sample size.[^lange-2023]

In contrast to the earlier INS implementation in **MultiNest** (`entities/multinest`, candidate), which assumed strictly nested bounding volumes, `nautilus` tracks all shells explicitly.[^lange-2023] In cosmological inference, it has been integrated with **cobaya** (`entities/cobaya`, candidate) and **CLOE** (`entities/cloe`, candidate) to perform high-dimensional parameter forecasting and Bayesian model selection for [Euclid](../entities/euclid.md).[^euclid-2026c]

## Key Facts
- **Subtype:** code[^lange-2023]
- **Domain:** Bayesian inference, nested sampling, and high-dimensional cosmological parameter estimation[^lange-2023][^euclid-2026c]
- **Key Specifications:** MIT-licensed Python package implementing neural-network-boosted dynamic INS; default exploration stopping criterion $f_{\rm live} = \mathcal{Z}_{\rm live} / \mathcal{Z} < 0.01$ ($<1\%$); default dynamic sampling target $N_{\rm eff} > 10,000$ corresponding to $\Delta \log \mathcal{Z} \approx N_{\rm eff}^{-1/2} \approx 0.01$ ($\sim 1\%$ relative scatter in evidence); achieves sampling efficiencies of $\eta \sim 0.1\text{--}1$ ($25\%$ to near $100\%$) after exploration.[^lange-2023]

## Relevance
`nautilus` enables accurate posterior recovery and $\sim 1\%$ Bayesian evidence precision with substantially fewer likelihood evaluations—often improving sampling efficiency by more than an order of magnitude over [emcee](../entities/emcee.md), **dynesty** (`entities/dynesty`, candidate), **UltraNest** (`entities/ultranest`, candidate), and **pocoMC** (`entities/pocomc`, candidate) across synthetic likelihoods, exoplanet radial-velocity fitting, galaxy spectral energy distribution fitting, and cosmology.[^lange-2023] In [Euclid](../entities/euclid.md) preparation studies, it serves as the nested sampler for joint photometric $3\times 2\mathrm{pt}$ and spectroscopic galaxy clustering forecasts over 58–61 dimensional parameter spaces in flat $\Lambda$CDM, $w_0 w_a$CDM, non-flat ($\Omega_K$), and modified growth index ($\gamma_{\mathrm{MG}}$) models.[^euclid-2026c]

## Related
- [emcee](../entities/emcee.md) — MCMC sampler benchmarked against `nautilus`[^lange-2023]
- **MultiNest** (`entities/multinest`, candidate) — earlier INS sampler assuming strictly nested bounding volumes[^lange-2023]
- **dynesty** (`entities/dynesty`, candidate) — nested sampler benchmarked against `nautilus`[^lange-2023]
- **UltraNest** (`entities/ultranest`, candidate) — nested sampler benchmarked against `nautilus`[^lange-2023]
- **pocoMC** (`entities/pocomc`, candidate) — sampler benchmarked against `nautilus`[^lange-2023]
- **CLOE** (`entities/cloe`, candidate) — [Euclid](../entities/euclid.md) likelihood framework paired with `nautilus` for inference and forecasts[^euclid-2026c]
- **cobaya** (`entities/cobaya`, candidate) — cosmological inference framework interfacing `nautilus` with **CLOE** (`entities/cloe`, candidate)[^euclid-2026c]
- **ESA datalabs** (`entities/esa-datalabs`, candidate) — platform used for reproducible deployment of `nautilus` runs in [Euclid](../entities/euclid.md) forecasts[^euclid-2026c]
- **Bayesian Inference** (`concepts/bayesian-inference`, candidate) — statistical paradigm of posterior and evidence estimation implemented by `nautilus`[^lange-2023][^euclid-2026c]

## Source History
- [lange-2023](../sources/lange-2023.md) — Introduces the neural-network-boosted dynamic INS algorithm, `nautilus` Python implementation, default convergence targets, and multi-domain benchmarks.[^lange-2023]
- [euclid-2026c](../sources/euclid-2026c.md) — Applies `nautilus` within **cobaya** (`entities/cobaya`, candidate) and **CLOE** (`entities/cloe`, candidate) for 58–61 dimensional [Euclid](../entities/euclid.md) cosmological forecasts and Bayesian model selection.[^euclid-2026c]

[^euclid-2026c]: Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts. human:euclid-collaboration. 2026.
[^lange-2023]: NAUTILUS: boosting Bayesian importance nested sampling with deep learning. human:lange-johannes-u. 2023.
