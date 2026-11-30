---
type: Source
title: "The structural and scaling properties of nearby galaxy clusters.  II. The M-T relation"
description: "Calibrates the local galaxy cluster M-T and R-T scaling relations at four density contrasts (delta = 2500, 1000, 500, 200) using XMM-Newton hydrostatic mass profiles of ten relaxed clusters."
tags: ["cluster-cosmology", "x-ray-clusters", "scaling-relations"]
aliases: ["2005A&A...441..893A", "astro-ph/0502210"]
bibcode: "2005A&A...441..893A"
arxiv: "astro-ph/0502210"
doi: "10.1051/0004-6361:20052856"
year: 2005
first_author: "Arnaud, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005A&A...441..893A"
sources:
  - id: "raw"
    resource: "../../raw/2005A&A...441..893A"
    title: "The structural and scaling properties of nearby galaxy clusters.  II. The M-T relation"
    author: "human:arnaud"
    last_modified: "2005-01-01T00:00:00Z"
---

# Arnaud (2005): The structural and scaling properties of nearby galaxy clusters.  II. The M-T relation

## Summary

This paper establishes the local cluster mass–temperature ($M_{\delta}$–$T$) and radius–temperature ($R_{\delta}$–$T$) scaling relations at four overdensity contrasts ($\delta = 2500, 1000, 500, 200$) using a sample of ten nearby ($z \lesssim 0.15$), relaxed galaxy clusters observed with [XMM-Newton](../entities/xmm-newton.md) over the temperature range $[2\text{--}9]~\mathrm{keV}$.[^raw] Building on the PSF- and projection-corrected hydrostatic mass profiles from Paper I, the authors fit [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) models to derive $M_{\delta}$ and $R_{\delta}$ without data extrapolation down to $\delta = 1000$ for nearly all clusters, and via NFW extrapolation out to $\delta = 500$ and $\delta = 200$.[^raw] Global cluster temperatures $kT$ are measured spectroscopically within the $0.1 \leq r/R_{200} \leq 0.5$ annulus to excise the cooling core while remaining directly comparable to numerical simulations and high-redshift observations.[^raw]

The logarithmic slope of the $M_{\delta}$–$T$ relation is invariant across all four density contrasts, reflecting the self-similarity of the underlying mass profiles.[^raw] For the hot subsample ($kT > 3.5~\mathrm{keV}$, six clusters), the slope $\alpha \approx 1.49\text{--}1.51$ agrees with the standard self-similar virial expectation ($\alpha = 3/2$), whereas including the four cooler systems ($2\text{--}3.5~\mathrm{keV}$) steepens the slope to $\alpha \approx 1.70\text{--}1.72$ (at $\sim 85\%$ confidence).[^raw] At all overdensities, the measured normalization is $\sim 30\%$ lower than predictions from purely gravitational (adiabatic) simulations, while simulations incorporating radiative cooling and feedback agree well at $\delta = 2500$ and show larger discrepancies at $\delta = 500$ when spectroscopic-like temperatures ($T_{\rm sl}$) are used—an offset the authors attribute primarily to overly steep simulated temperature profiles at large radii rather than a large X-ray hydrostatic mass bias.[^raw]

## Key Claims & Measurements

- **Sample and cosmology:** Ten relaxed nearby clusters ($0.0382 \leq z \leq 0.1523$) spanning $kT = 2.18 \pm 0.09~\mathrm{keV}$ (A1983) to $8.26 \pm 0.22~\mathrm{keV}$ (A2204), analyzed under a flat $\Lambda$CDM cosmology with $H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_{\rm m} = 0.3$, and $\Omega_\Lambda = 0.7$.[^raw]
- **Radial coverage and NFW consistency:** Eight of ten clusters have spectroscopic temperature profiles reaching at least $\delta = 1000$ ($R_{1000} = (0.47 \pm 0.02)\,R_{200}$ on average), with only A1983 ($\delta_{\rm obs} = 1455$, $0.38\,R_{200}$) and MKW9 ($\delta_{\rm obs} = 1401$, $0.41\,R_{200}$) stopping slightly short; at $\delta = 2500$ ($[0.29 \pm 0.02]\,R_{200}$), NFW-fitted masses agree with direct log-log interpolation with a median ratio of $0.99$ and no mass trend.[^raw]
- **Whole-sample $M_{\delta}$–$T$ and $R_{\delta}$–$T$ fits ($2\text{--}9~\mathrm{keV}$):**
  - $\delta = 200$: $A_{200} = (5.34 \pm 0.22) \times 10^{14}~M_\odot$, $\alpha = 1.72 \pm 0.10$, $\sigma_{\log,\mathrm{raw}} = 0.077$, $\sigma_{\log,\mathrm{int}} = 0.051$, $\chi^2(\mathrm{dof}) = 14.49(8)$, $B_{200} = 1674 \pm 23~\mathrm{kpc}$, $\beta = 0.57 \pm 0.02$.[^raw]
  - $\delta = 500$: $A_{500} = (3.84 \pm 0.14) \times 10^{14}~M_\odot$, $\alpha = 1.71 \pm 0.09$, $\sigma_{\log,\mathrm{raw}} = 0.064$, $\sigma_{\log,\mathrm{int}} = 0.039$, $\chi^2(\mathrm{dof}) = 12.65(8)$, $B_{500} = 1104 \pm 13~\mathrm{kpc}$, $\beta = 0.57 \pm 0.02$.[^raw]
  - $\delta = 1000$: $A_{1000} = (2.82 \pm 0.09) \times 10^{14}~M_\odot$, $\alpha = 1.71 \pm 0.08$, $\sigma_{\log,\mathrm{raw}} = 0.053$, $\sigma_{\log,\mathrm{int}} = 0.027$, $\chi^2(\mathrm{dof}) = 10.74(8)$, $B_{1000} = 791 \pm 8~\mathrm{kpc}$, $\beta = 0.57 \pm 0.02$.[^raw]
  - $\delta = 2500$: $A_{2500} = (1.69 \pm 0.05) \times 10^{14}~M_\odot$, $\alpha = 1.70 \pm 0.07$, $\sigma_{\log,\mathrm{raw}} = 0.041$, $\sigma_{\log,\mathrm{int}} = 0.016$, $\chi^2(\mathrm{dof}) = 9.33(8)$, $B_{2500} = 491 \pm 4~\mathrm{kpc}$, $\beta = 0.56 \pm 0.02$.[^raw]
- **Hot-cluster subsample ($kT > 3.5~\mathrm{keV}$, 6 clusters):**
  - $\delta = 200$: $A_{200} = (5.74 \pm 0.30) \times 10^{14}~M_\odot$, $\alpha = 1.49 \pm 0.17$, $B_{200} = 1714 \pm 30~\mathrm{kpc}$, $\beta = 0.50 \pm 0.05$.[^raw]
  - $\delta = 500$: $A_{500} = (4.10 \pm 0.19) \times 10^{14}~M_\odot$, $\alpha = 1.49 \pm 0.15$, $B_{500} = 1129 \pm 17~\mathrm{kpc}$, $\beta = 0.50 \pm 0.05$.[^raw]
  - $\delta = 1000$: $A_{1000} = (3.00 \pm 0.12) \times 10^{14}~M_\odot$, $\alpha = 1.49 \pm 0.14$, $B_{1000} = 807 \pm 10~\mathrm{kpc}$, $\beta = 0.50 \pm 0.04$.[^raw]
  - $\delta = 2500$: $A_{2500} = (1.79 \pm 0.06) \times 10^{14}~M_\odot$, $\alpha = 1.51 \pm 0.11$, $B_{2500} = 500 \pm 5~\mathrm{kpc}$, $\beta = 0.50 \pm 0.03$.[^raw]
- **Normalization offset vs. simulations:** Measured normalization is constrained to better than $\pm 5\%$ and lies $\sim 30\%$ below adiabatic simulation predictions at all $\delta$; at $\delta = 500$, simulations using $T_{\rm sl}$ overpredict the normalization by a factor of $\sim 1.8$ ($7.2 \pm 0.5 \times 10^{14}~M_\odot$ vs. $4.2 \pm 0.2 \times 10^{14}~M_\odot$ for mock X-ray hydrostatic $\beta$-model estimates).[^raw]

## Key Equations & Formalism

- **NFW integrated mass profile** used to fit each cluster's hydrostatic mass profile and evaluate $M_\delta$:
  $$M_{\rm NFW}(r) = M_{200} \frac{\ln(1+c_{200} x) - c_{200}x/(1+c_{200}x)}{\ln(1+c_{200}) - c_{200}/(1+c_{200})}$$
  where $x = r/R_{200}$, $c_{200}$ is the concentration parameter, and $M_{200}/R_{200}^3 = (4\pi/3)\,200\,\rho_{\rm c}(z)$.[^raw]

- **Power-law $M_\delta$–$T$ scaling relation** fitted via `FITEXY` linear regression in the $\log$–$\log$ plane:
  $$h(z) M_{\delta} = A_{\delta} \left[\frac{kT}{5~\mathrm{keV}}\right]^{\alpha}$$
  where $h(z)$ is the Hubble parameter normalized to its local value ($h(z) = 1.07$ at $z = 0.15$), $A_\delta$ is the normalization at $5~\mathrm{keV}$, and $\alpha$ is the logarithmic slope ($\alpha = 3/2$ in the standard self-similar model).[^raw]

- **Power-law $R_\delta$–$T$ scaling relation**:
  $$h(z) R_{\delta} = B_{\delta} \left[\frac{kT}{5~\mathrm{keV}}\right]^{\beta}$$
  where $R_\delta$ is the radius enclosing mean overdensity $\delta \rho_{\rm c}(z)$, $B_\delta$ is the characteristic radius at $5~\mathrm{keV}$, and $\beta$ is the slope ($\beta = 0.50$ in the self-similar model).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta$ | Overdensity contrast relative to critical density $\rho_{\rm c}(z)$ | dimensionless ($\delta \in \{2500, 1000, 500, 200\}$) |
| $M_\delta$ | Total cluster mass enclosed within $R_\delta$ | $10^{14}~M_\odot$ ($H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $R_\delta$ | Radius within which mean mass density is $\delta\,\rho_{\rm c}(z)$ | $\mathrm{kpc}$ |
| $kT$ / $T_{\rm s}$ | Overall spectroscopic temperature in $0.1 \leq r/R_{200} \leq 0.5$ | $\mathrm{keV}$ |
| $T_{\rm m}$ | Mass-weighted gas temperature from simulations | $\mathrm{keV}$ |
| $T_{\rm em}$ | Emission-weighted gas temperature from simulations | $\mathrm{keV}$ |
| $T_{\rm sl}$ | Spectroscopic-like temperature weighting for multi-temperature ICM | $\mathrm{keV}$ |
| $c_{200}$ | NFW concentration parameter at $\delta = 200$ | dimensionless |
| $h(z)$ | Normalized Hubble parameter $H(z)/H_0$ | dimensionless |
| $\rho_{\rm c}(z)$ | Critical density of the Universe at redshift $z$ | $\mathrm{g\,cm^{-3}}$ or $M_\odot\,\mathrm{kpc}^{-3}$ |
| $A_\delta, \alpha$ | Normalization and logarithmic slope of the $h(z)M_\delta$–$T$ relation | $10^{14}~M_\odot$ (at $5~\mathrm{keV}$), dimensionless |
| $B_\delta, \beta$ | Normalization and logarithmic slope of the $h(z)R_\delta$–$T$ relation | $\mathrm{kpc}$ (at $5~\mathrm{keV}$), dimensionless |
| $\sigma_{\log,\mathrm{raw}}, \sigma_{\log,\mathrm{int}}$ | Raw and intrinsic log-log scatter about the best-fit $M_\delta$–$T$ relation | $\mathrm{dex}$ ($\log_{10}$) |

## Data, Mocks & Tools Used

- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory providing spatially resolved gas density and temperature profiles for all ten relaxed clusters.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Used for cross-comparison at $\delta = 2500$ via four published hot lensing clusters from Allen et al. (2001).[^raw]

## Entities Mentioned

- [XMM-Newton](../entities/xmm-newton.md) — Source of the ten-cluster relaxed sample and hydrostatic mass profiles.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Literature $M_{2500}$–$T$ comparison sample.[^raw]
- [ROSAT](../entities/rosat.md) — Referenced in context of pre-Chandra/XMM local $M$–$T$ studies.[^raw]
- [ASCA](../entities/asca.md) — Referenced for earlier X-ray $M$–$T$ normalizations falling $\sim 40\%$ below adiabatic simulations.[^raw]
- **BeppoSAX** (`entities/bepposax`, candidate) — Referenced for earlier $M$–$T$ studies with large uncertainties.[^raw]

## Concepts Covered

- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Parametric mass profile model fitted to hydrostatic data to determine $M_\delta$ and $R_\delta$.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Evaluated by comparing X-ray NFW hydrostatic masses against lensing/X-ray bounds ($< 20\%$ systematic uncertainty at $R_{2500}$) and simulated $T_{\rm sl}$ biases at $R_{500}$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivated by the fact that $\sigma_8$ uncertainties from X-ray cluster counts are dominated by $M$–$T$ calibration.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Radiative cooling and galaxy feedback invoked in simulations to explain the $\sim 30\%$ normalization offset relative to adiabatic models.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combined lensing and X-ray comparisons cited at $\delta = 2500$ to bound mass systematics.[^raw]

## Limitations & Caveats

- **Extrapolation beyond $\delta = 1000$:** While $M_{2500}$ and $M_{1000}$ are directly constrained by the data (except A1983 and MKW9), $M_{500}$ and $M_{200}$ rely on extrapolating the best-fit NFW profile beyond the outermost spectroscopic radius $R_{\rm obs}$.[^raw]
- **Small sample and cool-cluster leverage:** The sample contains only ten relaxed clusters, with just four cool systems ($kT < 3.5~\mathrm{keV}$) and a gap at intermediate temperatures; the steepening from $\alpha \approx 1.5$ to $\alpha \approx 1.7$ is significant at most at $\sim 85\%$ confidence and could reflect sample selection or scatter.[^raw]
- **Relaxed-only selection:** Because only dynamically relaxed clusters are included, the impact of dynamical state on the $M$–$T$ normalization and scatter is not assessed.[^raw]
- **ICM thermal-structure mismatch in simulations:** Simulated temperature profiles decline by nearly a factor of 2 out to $\delta = 500$ whereas observed profiles are much flatter, complicating direct comparisons of $M_{500}$–$T_{\rm sl}$ normalizations.[^raw]

## Key Figures

- `MS2856fig1.eps` — Radial temperature profiles normalized to the $[0.1\text{--}0.5]\,R_{200}$ spectroscopic temperature $kT$ and scaled by $R_{200}$, corrected for PSF and projection effects.[^raw]
- `MS2856fig4.eps` — Additional figure included in the raw directory (caption not present in the provided text excerpt).[^raw]

[^raw]: Arnaud, M. (2005). "The structural and scaling properties of nearby galaxy clusters.  II. The M-T relation." 2005A&A...441..893A.
