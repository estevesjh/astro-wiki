---
type: Source
title: "Euclid preparation. XXXIX. The effect of baryons on the halo mass function"
description: "Presents a two-parameter quasi-adiabatic baryonic correction model for cluster virial masses that achieves 1% relative accuracy and forecasts its impact on Euclid cluster count constraints."
tags: ["cluster-cosmology", "baryonic-feedback", "halo-mass-function", "author-selection"]
author_selection: true
aliases: ["2024A&A...685A.109E", "2311.01465"]
bibcode: "2024A&A...685A.109E"
arxiv: "2311.01465"
doi: "10.48550/arXiv.2311.01465"
year: 2024
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...685A.109E"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...685A.109E"
    title: "Euclid preparation. XXXIX. The effect of baryons on the halo mass function"
    author: "human:euclid"
    last_modified: "2024-01-01T00:00:00Z"
---

# Euclid Collaboration (2024): Euclid preparation. XXXIX. The effect of baryons on the halo mass function

## Summary
This paper models the impact of baryonic feedback on the virial masses of galaxy clusters to determine whether baryonic effects on the halo mass function (HMF) will limit cosmological constraints from the Euclid wide photometric cluster survey.[^raw] Assuming that feedback effects on the intracluster gas behave quasi-adiabatically, the authors construct a phenomenological model parameterized by only two free parameters—one governing the minimum baryonic depletion in non-radiative simulations and another governing the deviation from adiabatic behavior—using the mean baryon fraction inside the virial radius $\langle f_{\rm b, vir}(M, z) \rangle$ as input.[^raw]

Calibrated against a set of non-radiative hydrodynamic simulations and a single full-physics simulation realization, the model recovers the virial dark-matter-only (DMO) equivalent mass of simulated clusters to $1\%$ relative accuracy.[^raw] Its performance remains resilient across variations in subresolution physics and cosmological parameters when tested against independent simulations from the Magneticum suite and TNG300, without relying on a single baryonic physics prescription or assuming HMF universality.[^raw]

Forecasting an idealized Euclid cluster number count experiment in the $(\Omega_{\rm m}, \sigma_8)$ plane, the authors show that ignoring baryonic effects introduces significant posterior tension, particularly under tight ($1\%$) priors on the richness--mass scaling relation.[^raw] Conversely, applying and marginalizing over the baryonic correction model reduces this bias, leaving model uncertainties subdominant to both expected Euclid mass--observable calibration precision and current observational uncertainties on the cluster baryon fraction.[^raw]

## Key Claims & Measurements
- The two-parameter quasi-adiabatic baryonic correction model achieves $1\%$ relative accuracy in determining the virial DMO-equivalent mass of simulated galaxy clusters.[^raw]
- Ignoring baryonic effects in an idealized Euclid cluster count forecast yields Index of Inconsistency (IOI) posterior tensions of $1.8 \pm 0.1$ (TNG300) and $4.1 \pm 0.2$ (Magneticum) for a $1\%$ richness--mass relation prior, and $0.9 \pm 0.1$ (TNG300) and $2.0 \pm 0.2$ (Magneticum) for a $3\%$ richness--mass prior.[^raw]
- When marginalizing over model accuracy ($\beta$, Gaussian prior $\mathcal{N}(0, 0.01^2)$) with perfect knowledge of the Magneticum baryon fraction relation ($\alpha$), the Figure of Merit ratio $\mathrm{FOM}_{\mathrm{corrected}} / \mathrm{FOM}$ in $(\Omega_{\rm m}, \sigma_8)$ is $0.85 \pm 0.02$ ($15\%$ degradation) for a $1\%$ richness--mass prior and $0.89 \pm 0.03$ ($11\%$ degradation) for a $3\%$ richness--mass prior.[^raw]
- Adding a $1\%$ prior on $\alpha$ yields $\mathrm{FOM}_{\mathrm{corrected}} / \mathrm{FOM} = 0.78 \pm 0.02$ (a further $7\%$ reduction) for the $1\%$ richness--mass prior and $0.90 \pm 0.03$ for the $3\%$ richness--mass prior.[^raw]
- Adopting an observationally motivated $10\%$ prior on $\alpha$ (consistent with the $(12.8 \pm 1.3)\%$ baryon fraction inside $R_{500{\rm c}}$ at $M_{500{\rm c}} = 4.8 \times 10^{14}\,M_\odot$ and $z = 0.6$ from 91 SPT-SZ clusters) degrades the FOM to $0.33 \pm 0.01$ ($\sim 70\%$ reduction) and $0.61 \pm 0.02$ ($\sim 40\%$ reduction) for $1\%$ and $3\%$ richness--mass priors, respectively.[^raw]
- Correlations between $(\alpha, \beta)$ and $(\Omega_{\rm m}, \sigma_8)$ are weaker than the correlations among the cosmological parameters themselves.[^raw]

## Key Equations & Formalism
- Figure of Merit attenuation ratio used to evaluate the loss in constraining power after marginalizing over baryon content ($\alpha$) and model accuracy ($\beta$) uncertainties:
  $$\frac{\mathrm{FOM}_{\mathrm{corrected}}}{\mathrm{FOM}}$$
  evaluated in the $(\Omega_{\rm m}, \sigma_8)$ plane under $1\%$ and $3\%$ richness--mass scaling relation priors and $0\%$, $1\%$, and $10\%$ priors on $\alpha$.[^raw]
- Cluster baryon fraction input to the quasi-adiabatic mass correction model:
  $$\langle f_{\rm b, vir}(M, z) \rangle$$
  representing the mean baryon mass fraction inside the virial radius as a function of halo mass and redshift (the explicit equations defining $\alpha$, $\beta$, and the quasi-adiabatic mass mapping appear in the truncated middle sections of the provided text).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | Amplitude of linear matter density fluctuations at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\langle f_{\rm b, vir}(M, z) \rangle$ | Mean baryon mass fraction inside the virial radius | dimensionless |
| $\alpha$ | Parameter controlling uncertainty on the baryon fraction relation | dimensionless |
| $\beta$ | Parameter controlling accuracy of the baryonic correction model | dimensionless |
| $C_\lambda$ | Normalization parameter of the richness--mass scaling relation | dimensionless |
| $M_{500{\rm c}}$ | Halo mass enclosed within $R_{500{\rm c}}$ | $M_\odot$ |
| $R_{500{\rm c}}$ | Radius enclosing a mean density of $500$ times critical density | length |
| $z$ | Redshift | dimensionless |
| $\mathrm{IOI}$ | Index of Inconsistency quantifying posterior tension | dimensionless |
| $\mathrm{FOM}$ | Figure of Merit in the $(\Omega_{\rm m}, \sigma_8)$ plane | dimensionless |

## Data, Mocks & Tools Used
- [Magneticum](../entities/magneticum.md) — independent hydrodynamic simulation suite used to test model robustness across subresolution physics and cosmology and to provide $\langle f_{\rm b, vir}(M, z) \rangle$ for forecasts[^raw]
- **TNG300** (`entities/tng300`, candidate) — cosmological hydrodynamic simulation used to test model resilience and provide an alternative $\langle f_{\rm b, vir}(M, z) \rangle$ relation in IOI forecasts[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 91 clusters from the $2500\,\mathrm{deg}^2$ survey cited for observational context on the $10\%$ baryon fraction prior and $C_\lambda$--$w$ degeneracy[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — wide photometric galaxy cluster survey targeted by the cosmological forecasts
- [Magneticum](../entities/magneticum.md) — hydrodynamic simulation suite used for validation and forecasts
- **TNG300** (`entities/tng300`, candidate) — hydrodynamic simulation used for validation and forecasts
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster survey referenced for baryon fraction calibration and scaling-relation degeneracies
- [Dark Energy Survey (DES)](../entities/des.md) — collaboration cited for the SPT-SZ cluster baryon fraction measurement

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — impact of baryonic feedback on virial halo masses without assuming HMF universality
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — idealized Euclid cluster number count forecasts for $(\Omega_{\rm m}, \sigma_8)$
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — sensitivity of baryonic bias and FOM degradation to $1\%$ vs. $3\%$ richness--mass priors and $C_\lambda$
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — quasi-adiabatic modeling of intracluster gas depletion and AGN feedback

## Limitations & Caveats
- The model assumes that AGN feedback acts in a quasi-adiabatic manner; other AGN feedback prescriptions and additional non-thermal processes not explored in the calibration simulation suite remain to be tested.[^raw]
- The forecast uses a simplified functional form for the uncertainty on the baryon fraction relation ($\alpha$), which contributes to the weak correlation between $\alpha$ and cosmological parameters; more flexible parametrizations are left for future work.[^raw]
- The idealized forecast does not vary the dark energy equation-of-state parameter $w$, whereas in SPT-SZ analyses $C_\lambda$ is strongly degenerate with $w$ and absorbing baryonic effects into $C_\lambda$ could bias dark energy constraints.[^raw]

## Key Figures
- `adiabatic-fb.png` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `adiabatic-mbias.png` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `fb-sims.png` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `fit-q.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `hmf-rec.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `hydro-bias-Box2b-pdf.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `hydro-bias-mc-median.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `hydro-bias-mc-pdf.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `hydro-bias-ph-pdf.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]
- `hydro-bias-tng-pdf.pdf` — figure present in raw directory (caption not included in provided text excerpt).[^raw]

[^raw]: Euclid Collaboration (2024). "Euclid preparation. XXXIX. The effect of baryons on the halo mass function." 2024A&A...685A.109E.
