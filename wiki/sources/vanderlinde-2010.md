---
type: Source
title: "Galaxy Clusters Selected with the Sunyaev-Zel'dovich Effect from 2008 South Pole Telescope Observations"
description: "Presents the first cosmologically significant catalog of 21 Sunyaev-Zel'dovich-selected galaxy clusters from 178 deg^2 of 2008 South Pole Telescope 150 GHz observations, along with its selection function and cosmological constraints on sigma_8 and w."
tags: ["cluster-cosmology", "sunyaev-zeldovich-effect", "spt-sz"]
aliases: ["2010ApJ...722.1180V", "1003.0003"]
bibcode: "2010ApJ...722.1180V"
arxiv: "1003.0003"
doi: "10.48550/arXiv.1003.0003"
year: 2010
first_author: "Vanderlinde, K."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010ApJ...722.1180V"
sources:
  - id: "raw"
    resource: "../../raw/2010ApJ...722.1180V"
    title: "Galaxy Clusters Selected with the Sunyaev-Zel'dovich Effect from 2008 South Pole Telescope Observations"
    author: "human:vanderlinde"
    last_modified: "2010-01-01T00:00:00Z"
---

# Vanderlinde (2010): Galaxy Clusters Selected with the Sunyaev-Zel'dovich Effect from 2008 South Pole Telescope Observations

## Summary

Vanderlinde et al. (2010) present a detection-significance-limited catalog of 21 optically confirmed galaxy clusters (plus 1 unconfirmed candidate) selected via the thermal [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) from $178\,\mathrm{deg}^2$ of sky observed at $150\,\mathrm{GHz}$ in 2008 with the [South Pole Telescope](../entities/spt-sz.md).[^raw] Optical follow-up imaging from the [Blanco Cosmology Survey (BCS)](../entities/bcs.md) and [Magellan](../entities/magellan.md) telescopes provides photometric and spectroscopic redshifts spanning $z = 0.15$ to $z > 1$, with a median redshift of $z = 0.74$.[^raw]

Using spatial matched filtering with a projected spherical $\beta$-model ($\beta = 1$) across 12 core-radius scales ($\theta_c = 0.25^\prime$–$3.0^\prime$) and simulated SPT observations, the authors characterize the survey selection function and calibrate a simulation-based scaling relation between SZ detection significance and cluster mass $M_{200}$.[^raw] Combining this cluster sample with [WMAP](../entities/wmap.md) 7-year data in a spatially flat $w$CDM cosmology yields improved constraints on $\sigma_8$ and the dark energy equation of state $w$, demonstrating the utility of SZ-selected cluster samples for [Cluster Cosmology](../concepts/cluster-cosmology.md).[^raw]

## Key Claims & Measurements

- **Catalog size and composition:** 22 SZ candidates were identified in $178\,\mathrm{deg}^2$ ($82.4\,\mathrm{deg}^2$ in the $5^{\rm h}$ field and $95.1\,\mathrm{deg}^2$ in the $23^{\rm h}$ field after point-source masking); 21 are optically confirmed as clusters, comprising 3 previously known Abell clusters, 3 SPT discoveries from Staniszewski et al. (2009), 3 clusters first identified in BCS data by Menanteau et al. (2010), and 12 newly discovered clusters.[^raw]
- **Survey depth and calibration:** The $150\,\mathrm{GHz}$ maps reach a white-noise depth of $18\,\mu\mathrm{K}\text{-arcmin}$ from $\sim 1500$ hours of observing time, with an absolute calibration uncertainty of $3.6\%$ tied to [WMAP](../entities/wmap.md) 5-year maps.[^raw]
- **Redshift distribution:** Confirmed clusters span $z = 0.15$ to $z > 1$, with a median redshift of $z = 0.74$.[^raw]
- **Selection function and mass threshold:** Simulated observations predict the sample is nearly $100\%$ complete above $M_{200} \approx 5 \times 10^{14}\,M_\odot\,h^{-1}$ at $z = 0.6$, pushing down to $\sim 4 \times 10^{14}\,M_\odot\,h^{-1}$ at $z = 1$.[^raw]
- **SZ significance–mass scatter:** Simulation calibration indicates that SPT SZ detection significance traces cluster mass with $\sim 20\%$ intrinsic scatter.[^raw]
- **Cosmological constraints ($w$CDM):** Combining the SPT cluster catalog with [WMAP](../entities/wmap.md) 7-year data gives $\sigma_8 = 0.81 \pm 0.09$ and $w = -1.07 \pm 0.29$, a $\sim 50\%$ (factor of $\sim 1.5$) improvement in precision over WMAP7 alone; adding [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) and supernovae improves precision on these parameters by $\sim 10\%$.[^raw]
- **Point-source contamination:** Masking $\sim 150$ bright sources per field ($> 7\,\mathrm{mJy}$ or $5\sigma$, $90$–$95\%$ radio sources) within $4^\prime$ leaves residual radio-source contamination expected to reduce significance by $\Delta(\mathrm{S/N}) \ge 1$ in only $\sim 1\%$ of clusters, while infrared emission is constrained to $< 10\%$ of the cluster SZ signal.[^raw]

## Key Equations & Formalism

- **Spatial matched filter (Fourier domain):**
  $$\psi(k_x,k_y) = \frac{B(k_x,k_y) S(|\vec{k}|)}{B(k_x,k_y)^2 N_{\rm astro}(|\vec{k}|) + N_{\rm noise}(k_x,k_y)}$$
  where $\psi$ is the optimal matched filter, $B$ is the SPT instrument response after timestream processing, $S$ is the assumed cluster source template, $N_{\rm astro}$ is the astrophysical noise power spectrum (primary and lensed CMB, SZ background, and point sources), and $N_{\rm noise}$ is the atmospheric and instrumental noise power spectrum.[^raw]
- **Projected spherical $\beta$-model template ($\beta = 1$):**
  $$\Delta T = \Delta T_0 \left(1 + \theta^2 / \theta_c^2\right)^{-1}$$
  where $\Delta T_0$ is the central SZ temperature decrement normalization and $\theta_c$ is the cluster core radius (sampled across 12 values from $0.25^\prime$ to $3.0^\prime$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Cluster mass within spherical overdensity $200\times\rho_{\rm mean}$ | $M_\odot\,h^{-1}$ |
| $z$ | Cluster redshift | dimensionless |
| $\sigma_8$ | Amplitude of matter power spectrum on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\psi(k_x, k_y)$ | Spatial matched filter in Fourier space | $\mathrm{K}^{-1}$ |
| $B(k_x, k_y)$ | Instrument and timestream-filtering transfer function | dimensionless |
| $S(\lvert\vec{k}\rvert)$ | Fourier-space cluster SZ profile template | dimensionless |
| $N_{\rm astro}(\lvert\vec{k}\rvert)$ | Astrophysical noise power spectrum | $\mu\mathrm{K}^2\,\mathrm{sr}$ |
| $N_{\rm noise}(k_x, k_y)$ | Atmospheric and instrumental noise power spectrum | $\mu\mathrm{K}^2\,\mathrm{sr}$ |
| $\Delta T_0$ | Central SZ temperature decrement normalization | $\mu\mathrm{K}$ (CMB equivalent) |
| $\theta_c$ | Projected $\beta$-model core radius | arcmin ($0.25^\prime$–$3.0^\prime$) |
| $\mathrm{S/N}$ | Detection signal-to-noise ratio in filtered maps | dimensionless |

## Data, Mocks & Tools Used

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $150\,\mathrm{GHz}$ maps of the $5^{\rm h}$ and $23^{\rm h}$ fields from 2008 observations.[^raw]
- [WMAP](../entities/wmap.md) — 5-year maps for absolute flux calibration and 7-year MCMC chains for joint $w$CDM cosmological constraints.[^raw]
- [Magellan](../entities/magellan.md) — Baade (IMACS) and Clay (LDSS2) optical follow-up imaging and spectroscopy for cluster confirmation and redshifts.[^raw]
- [Blanco Cosmology Survey (BCS)](../entities/bcs.md) — Blanco (MOSAIC II) optical imaging for photometric redshifts.[^raw]

## Entities Mentioned

- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary millimeter-wave survey instrument ($95$, $150$, $220\,\mathrm{GHz}$).
- [WMAP](../entities/wmap.md) — CMB satellite used for calibration and cosmological parameter combination.
- [Magellan](../entities/magellan.md) — Optical follow-up telescope (IMACS, LDSS2).
- [Blanco Cosmology Survey (BCS)](../entities/bcs.md) — Optical imaging survey used for cluster confirmation and photo-$z$.
- **AT20G** (`entities/at20g`, candidate) — Radio source catalog used for $\sim 5^{\prime\prime}$ SPT pointing corrections.
- **BLAST** (`entities/blast`, candidate) — Submillimeter balloon experiment referenced for dusty star-forming galaxy contamination bounds.

## Concepts Covered

- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift-independent CMB spectral distortion used to select clusters.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\sigma_8$ and $w$ from SZ cluster abundance and selection.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical mass abundance prediction (e.g., Tinker et al. 2008) compared against the SPT catalog.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$ constraints in a spatially flat $w$CDM model.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Optical redshift estimation for SZ-selected cluster candidates.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — External probe combined with SPT + WMAP7 + SNe for parameter constraints.
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation combining WMAP7 chains with the SPT catalog.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Identified as a future multi-wavelength mass-calibration path to reduce scaling-relation uncertainty.

## Limitations & Caveats

- **Mass scaling-relation uncertainty:** Cosmological parameter precision is limited by theoretical uncertainties in modeling intracluster medium physics (e.g., potential non-thermal pressure support at high redshift), which enter the simulation-calibrated SZ significance–mass relation.[^raw]
- **Single-frequency selection:** Only $150\,\mathrm{GHz}$ data were used because $95\,\mathrm{GHz}$ detector noise was high and $220\,\mathrm{GHz}$ data suffered atmospheric contamination on large scales.[^raw]
- **Gravitational lensing of background sources:** Lensing magnification of background dusty/radio sources by clusters is not explicitly modeled, though its extra variance is expected to be small relative to intrinsic mass-scaling scatter.[^raw]
- **Sample size:** The 2008 catalog covers $178\,\mathrm{deg}^2$ ($\sim 1/10$ of the full SPT survey), yielding weaker constraints than larger X-ray cluster samples of the era.[^raw]

## Key Figures

- `cont_s8w.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `false_rate.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `paperrcores.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `paperthumbs.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `scaling_relation.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `sigma8_scale_A.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `sz_completeness.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `wcdm_sanity.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]
- `zeta_xi.pdf` — Figure file from the raw paper directory (caption not included in the provided text excerpt).[^raw]

[^raw]: Vanderlinde, K. (2010). "Galaxy Clusters Selected with the Sunyaev-Zel'dovich Effect from 2008 South Pole Telescope Observations." 2010ApJ...722.1180V.
