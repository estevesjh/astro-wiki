---
type: Source
title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
description: "Presents the AMICO galaxy cluster catalog of 7988 candidates at 0.1 < z < 0.8 in KiDS-DR3 without color selection, along with data-driven mock catalogs for model-independent purity, completeness, and uncertainty characterization."
tags: ["cluster-cosmology", "optical-cluster-finder", "selection-function", "author-selection"]
author_selection: true
aliases: ["2019MNRAS.485..498M", "1810.02811"]
bibcode: "2019MNRAS.485..498M"
arxiv: "1810.02811"
doi: "10.1093/mnras/stz294"
year: 2019
first_author: "Maturi, Matteo"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.485..498M"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.485..498M"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi"
    last_modified: "2019-01-01T00:00:00Z"
---

# Maturi (2019): AMICO galaxy clusters in KiDS-DR3: sample properties and selection function

## Summary

This paper presents the first galaxy cluster catalog constructed from the third data release of the Kilo Degree Survey (**KiDS-DR3**) using the Adaptive Matched Identifier of Clustered Objects (**AMICO**) linear optimal matched-filter algorithm.[^raw] Applied to $\sim 32$ million galaxies with $r < 24$ across an effective unmasked area of $377\ \mathrm{deg}^2$ (out of $\sim 440\ \mathrm{deg}^2$), AMICO uses only galaxy angular positions, $r$-band magnitudes, and full BPZ photometric redshift probability distribution functions $p_i(z)$, deliberately omitting galaxy colors to avoid selection biases tied to the presence or absence of a red sequence.[^raw] The resulting catalog contains $7988$ cluster candidates over $0.1 < z < 0.8$ down to $S/N > 3.5$, accompanied by probabilistic cluster membership associations $P_i(j)$ for all galaxies.[^raw]

To quantify uncertainties on cluster properties (position, redshift, amplitude $A$, apparent richness $\lambda$, and intrinsic richness $\lambda_*$) as well as sample purity and completeness, the authors generate mock galaxy catalogs directly from the real KiDS-DR3 data using the AMICO probabilistic membership associations.[^raw] This data-driven approach preserves survey masks, photo-$z$ uncertainties, missing data, and galaxy/cluster spatial correlations without relying on N-body simulations or semi-analytic galaxy formation models, yielding a model-independent selection function in observable space.[^raw] The catalog is cross-checked against **SDSS-DR8** [redMaPPer](../entities/redmapper.md), [Planck](../entities/planck.md) SZ clusters, **MCXC** X-ray clusters, and **GAMA-I** ($G^3\mathrm{C}$) spectroscopic groups.[^raw]

## Key Claims & Measurements

- **Catalog size and footprint:** $7988$ candidate galaxy clusters detected in KiDS-DR3 over $0.1 < z < 0.8$ with $S/N > 3.5$ across an effective unmasked area of $377\ \mathrm{deg}^2$ (from $\sim 440\ \mathrm{deg}^2$ total survey area containing $\sim 32$ million $r < 24$ galaxies).[^raw]
- **Purity:** Sample purity approaches $95\%$ over the full redshift range as stated in the abstract (reported as approaching $90\%$ in the conclusions).[^raw]
- **Redshift uncertainty and bias calibration:** The cluster redshift scatter is $\Delta z / (1+z) \sim 0.02$ (smaller than the individual galaxy photo-$z$ scatter $\Delta_{\rm gal} z / (1+z) \sim 0.044$); comparison with GAMA-I ($G^3\mathrm{C}$) motivates the external user correction $z_{\rm corrected} = z - 0.02\,(1+z)$.[^raw]
- **Mass proxy behavior:** Intrinsic richness $\lambda_*$ and apparent richness $\lambda$ are unbiased at all redshifts in the mock tests, whereas amplitude $A$ exhibits Malmquist bias near the completeness limit at $z > 0.3$ and an unexplained high bias in the lowest redshift bin.[^raw]
- **External catalog cross-matches:** AMICO detects all $19$ [Planck](../entities/planck.md) SZ-selected clusters in the KiDS-DR3 footprint, providing redshift estimates for $10$ of them for the first time, and shows clear correlations with **MCXC** X-ray masses and [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) detections.[^raw]
- **Filter calibration parameters:** The cluster template uses a Schechter luminosity function with faint-end slope $\beta = -1.06$ and an NFW radial profile with concentration $c = 3.59$, $R_{200}$ corresponding to $M_{200} = 10^{14}\ M_\odot/h$, and $N_{200} = 22.9$ galaxies brighter than $m_\star + 2$ inside $R_{200}$, assuming $\Omega_\Lambda = 0.7$, $\Omega_m = 0.3$, $h = 0.7$.[^raw]

## Key Equations & Formalism

- **Matched-filter signal amplitude** evaluated on a 3D grid ($\vec{\theta}_c, z_c$) of resolution $0.3'$ and $\Delta z = 0.01$:
  $$A(\vec{\theta}_c,z_c) = \alpha^{-1}(z_c) \sum_{i=1}^{N_{\rm gal}}\frac{C(z_c;\vec{\theta}_i-\vec{\theta}_c,m_i)p_i(z_c)}{N(m_i,z_c)} - B(z_c)$$
  where $C$ is the cluster galaxy model, $N(m_i, z_c)$ is the field galaxy distribution, $p_i(z_c)$ is the galaxy photo-$z$ posterior, $\alpha(z_c)$ is the filter normalization, and $B(z_c)$ is the average field background term.[^raw]
- **Amplitude uncertainty** (reported in the paper as the expected r.m.s. of $A$):
  $$\sigma_A(\vec{\theta}_c,z_c) = \alpha(z_c)^{-1} + A(\vec{\theta}_c,z_c)\frac{\gamma(z_c)}{\alpha(z_c)^{2}}$$
  where the first term captures stochastic background fluctuations and the second captures Poisson fluctuations of cluster member galaxies.[^raw]
- **Probabilistic galaxy-cluster membership association** for detection $j$:
  $$P_i(j) = P_{f,i} \frac{A_j C_j(\vec{\theta}_i-\vec{\theta}_j, m_i)p_i(z_j)}{A_j C(\vec{\theta}_i-\vec{\theta}_j, m_i) p_i(z_j) + N(m_i,z_j)}, \qquad P_{f,i} \equiv 1 - \sum_j P_i(j)$$
  where $P_{f,i}$ is the field probability of galaxy $i$, enabling overlapping clusters and iterative signal subtraction ("cleaning") down to $(S/N)_{\rm min} = 3.0$.[^raw]
- **Apparent and intrinsic richness** mass proxies:
  $$\lambda_j = \sum_{i=1}^{N_{\rm gal}} P_i(j), \qquad \lambda_{*j} = \sum_{i=1}^{N_{\rm gal}} P_i(j) \quad \text{with } m_i < m_*(z_j) + 1.5,\; r_i(j) < R_{200}(z_j)$$
  where $\lambda_j$ counts visible associated members and $\lambda_{*j}$ provides a nearly redshift-independent mass proxy.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $A$ | Matched-filter cluster signal amplitude | dimensionless |
| $\sigma_A$ | Expected r.m.s. uncertainty of amplitude $A$ | dimensionless |
| $S/N$ | Detection signal-to-noise ratio, $A/\sigma_A$ | dimensionless |
| $C(z_c; r, m)$ | Cluster galaxy model $\Phi(m)\Psi(r)$ | $\mathrm{deg}^{-2}\ \mathrm{mag}^{-1}$ |
| $N(m, z_c)$ | Field galaxy density distribution | $\mathrm{deg}^{-2}\ \mathrm{mag}^{-1}$ |
| $p_i(z)$ | Individual galaxy photo-$z$ posterior PDF | $\mathrm{redshift}^{-1}$ |
| $\alpha(z_c), \gamma(z_c)$ | Filter normalization and Poisson variance integrals | dimensionless |
| $B(z_c)$ | Average field background subtraction term | dimensionless |
| $P_i(j)$ | Membership probability of galaxy $i$ in cluster $j$ | dimensionless |
| $P_{f,i}$ | Field membership probability of galaxy $i$ | dimensionless |
| $\lambda_j$ | Apparent richness (sum of all $P_i(j)$) | dimensionless |
| $\lambda_{*j}$ | Intrinsic richness ($m_i < m_* + 1.5$, $r_i < R_{200}$) | dimensionless |
| $m_\star$ | Characteristic Schechter luminosity-function magnitude | mag ($r$-band) |
| $R_{200}$ | Virial radius for $M_{200} = 10^{14}\ M_\odot/h$ | physical distance |

## Data, Mocks & Tools Used

- [KiDS-DR3](../entities/kids-dr3.md) — $u,g,r,i$ imaging and $\sim 32$ million $r < 24$ galaxies over $377\ \mathrm{deg}^2$ effective area observed with **OmegaCAM** (`entities/omegacam`, candidate) on **VST** (`entities/vst`, candidate).[^raw]
- [AMICO](../entities/amico.md) — linear optimal matched-filter cluster finder with magnitude-dependent $q_1, q_2$ photo-$z$ statistics and iterative cleaning.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian template-fitting photometric redshift code supplying full $p(z)$ posteriors.[^raw]
- **Data-driven KiDS-DR3 mock catalogs** — generated directly from real data using AMICO membership probabilities $P_i(j)$ to preserve masks, photo-$z$ errors, and large-scale clustering.[^raw]

## Entities Mentioned

- [KiDS-DR3](../entities/kids-dr3.md) — primary optical imaging and galaxy catalog dataset.[^raw]
- [AMICO](../entities/amico.md) — cluster detection and probabilistic membership algorithm.[^raw]
- [BPZ](../entities/bpz.md) — photometric redshift estimator used for $p_i(z)$.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — source of SZ-cluster luminosity function ($\beta = -1.06$) and NFW concentration ($c = 3.59$) priors.[^raw]
- [redMaPPer](../entities/redmapper.md) — matched against SDSS-DR8 detections and contrasted on internal vs. external redshift calibration.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-DR8 redMaPPer cluster catalog used for cross-comparison.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — SZ-selected cluster sample ($19$ clusters matched in the footprint).[^raw]
- [MCXC](../entities/mcxc.md) — X-ray cluster catalog used to test mass proxy correlations.[^raw]
- [GAMA-I](../entities/gama.md) — $G^3\mathrm{C}$ spectroscopic group catalog used to validate and calibrate cluster redshifts.[^raw]

## Concepts Covered

- [Optical Richness Estimator](../concepts/cluster-richness.md) — defines both apparent richness $\lambda$ and nearly redshift-independent intrinsic richness $\lambda_*$.[^raw]
- [Optical Cluster Selection Bias](../concepts/optical-selection-bias.md) — avoids red-sequence color cuts and quantifies a model-independent selection function (purity and completeness) in observable space.[^raw]
- [Mass-Richness Scaling Relation](../concepts/mass-richness-relation.md) — evaluates $A$, $\lambda$, and $\lambda_*$ as mass proxies and tests correlation with MCXC X-ray masses.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — motivates photometrically selected cluster samples and observable-space selection functions for cosmological inference.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — noted as required only if translating observable completeness into a model-dependent mass-threshold completeness.[^raw]

## Limitations & Caveats

- Completeness is evaluated as a function of observable thresholds ($A$, $\lambda$, $\lambda_*$) rather than a fixed halo mass threshold, because halos below the data depth are inaccessible without assuming a halo mass function and galaxy-halo connection.[^raw]
- Individual cluster redshifts inherit the underlying KiDS-DR3 BPZ photo-$z$ bias; no correction is applied in the catalog itself, leaving $z_{\rm corrected} = z - 0.02\,(1+z)$ to the user.[^raw]
- Amplitude $A$ is biased high in the lowest redshift bin for reasons not completely understood (verified not to be caused by survey masks) and suffers Malmquist bias near the detection limit at $z > 0.3$.[^raw]
- Apparent and intrinsic richness definitions adopt a fixed fiducial cosmology ($\Omega_\Lambda = 0.7$, $\Omega_m = 0.3$, $h = 0.7$) and a fixed model $R_{200}$ (corresponding to $M_{200} = 10^{14}\ M_\odot/h$) to avoid adding stochastic scatter from scaling $R_{200}$ with noisy per-cluster proxies.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Maturi, Matteo (2019). "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function." 2019MNRAS.485..498M.
