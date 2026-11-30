---
type: Source
title: "Stellar property statistics of massive haloes from cosmological hydrodynamics simulations: common kernel shapes"
description: "Compares halo mass-conditioned stellar property statistics and conditional kernel shapes for massive haloes across the BAHAMAS + MACSIS, IllustrisTNG (TNG300), and Magneticum Pathfinder simulations using localized linear regression."
tags: ["cluster-cosmology", "hydrodynamical-simulations", "halo-occupation-distribution"]
aliases: ["2020MNRAS.495..686A", "2001.02283"]
bibcode: "2020MNRAS.495..686A"
arxiv: "2001.02283"
doi: "10.1093/mnras/staa1147"
year: 2020
first_author: "Anbajagane, Dhayaa"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.495..686A"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.495..686A"
    title: "Stellar property statistics of massive haloes from cosmological hydrodynamics simulations: common kernel shapes"
    author: "human:anbajagane"
    last_modified: "2020-01-01T00:00:00Z"
---

# Anbajagane (2020): Stellar property statistics of massive haloes from cosmological hydrodynamics simulations: common kernel shapes

## Summary

This paper investigates the statistical properties of stellar components in massive dark matter haloes ($M_{200c} > 10^{13.5}\,M_\odot$) across three independent cosmological hydrodynamics simulation suites: BAHAMAS + MACSIS (BM), IllustrisTNG TNG300-1 (TNG300), and the 500 Mpc box 2b of Magneticum Pathfinder (MGTM), supplemented by a higher-resolution BAHAMAS volume (B100) for resolution tests.[^raw] Collectively, the simulations provide nearly 15,000 massive haloes at $z \approx 0$ realized with independent sub-grid astrophysical prescriptions and spatial softening lengths spanning $1.48$ to $5.96\,\mathrm{kpc}$.[^raw]

Using localized linear regression (LLR) at $z = 0, 0.5, 1, 1.5,$ and $2$, the authors extract halo mass-conditioned normalizations, slopes, and intrinsic covariances for a three-element stellar property vector $\mathbf{S} = \{N_{\rm sat}, M_\star, M_{\star,\rm BCG}\}$: the satellite galaxy count with $M_\star > 10^{10}\,M_\odot$ within $R_{200c}$, the total stellar mass within $R_{200c}$, and the gravitationally bound stellar mass of the central galaxy within $100\,\mathrm{kpc}$.[^raw] Marginalizing over halo mass allows the authors to characterize the shape of the conditional likelihood $\Pr(\ln \mathbf{S} \mid M_{\rm halo}, z)$ across all three simulations.[^raw]

While the derived LLR scaling parameters show mild statistical tensions across simulations due to differences in numerical resolution and feedback models, all three suites exhibit strong qualitative agreement on property correlations and kernel shapes.[^raw] In particular, the conditional satellite count kernel $p(\ln N_{\rm sat} \mid M_{\rm halo}, z)$ is consistently left-skewed ($\gamma = -0.91 \pm 0.02$), whereas $\ln M_\star$ is much closer to log-normal ($|\gamma| < 0.3$), and haloes with smaller-than-average central galaxies tend to host more satellites and have lower total stellar mass, consistent with central galaxy growth via satellite cannibalization.[^raw]

## Key Claims & Measurements

- The three primary $z \approx 0$ halo samples above $M_{200c} > 10^{13.5}\,M_\odot$ comprise $9430$ haloes in BM ($z=0$, $\approx 4400$ above $10^{13.8}\,M_\odot$, with MACSIS extending LLR fits up to $M_{20} = 10^{15.6}\,M_\odot$), $4207$ haloes in MGTM ($z=0.03$), and $1146$ haloes in TNG300 ($z=0$), plus $96$ haloes in B100 ($z=0.12$).[^raw]
- Simulation resolutions span gravitational softening lengths $\epsilon_{\rm DM}^{z=0}$ from $1.48\,\mathrm{kpc}$ (TNG300) to $5.96\,\mathrm{kpc}$ (BM) and initial stellar particle masses $m_\star$ from $1.1 \times 10^7\,M_\odot$ (TNG300) to $1.2 \times 10^9\,M_\odot$ (BM).[^raw]
- Marginalized over halo mass, the conditional satellite galaxy count kernel $p(\ln N_{\rm sat} \mid M_{\rm halo}, z)$ is consistently negatively skewed across all three simulations with skewness $\gamma = -0.91 \pm 0.02$, and is well described at $z \le 1$ by a two-component Gaussian mixture model (GMM) whose narrow component has roughly a factor of two smaller variance in satellite count at fixed halo mass.[^raw]
- The conditional kernel of total stellar mass $\ln M_\star$ is close to Gaussian ($|\gamma| < 0.3$) in all three simulations, with a sub-linear mass scaling and a fractional scatter below $10\%$ for haloes more massive than $2 \times 10^{14}\,M_\odot$ ($10^{14.3}\,M_\odot$) in the highest-resolution runs.[^raw]
- The $z=0$ conditional kernel of central galaxy stellar mass $p(\ln M_{\star,\rm BCG} \mid M_{\rm halo}, z)$ is also negatively skewed, with both MGTM and TNG300 finding $\gamma \simeq -0.8$.[^raw]
- The scatter in $\ln N_{\rm sat}$ depends on halo mass and is slightly super-Poissonian across the simulations.[^raw]
- At fixed halo mass, residuals in $N_{\rm sat}$ and $M_{\star,\rm BCG}$ are anti-correlated, while residuals in $M_{\star,\rm BCG}$ and $M_\star$ are positively correlated; in TNG300 at $z=0$, conditioning on halo formation redshift $z_{\rm form}$ yields a $0.8\sigma$ rms shift in the $M_{\star,\rm BCG}$ CDF (with the tail below $-1\sigma$ almost exclusively late-forming haloes) compared to a $0.16$ shift in the $M_\star$ CDF.[^raw]
- In the satellite galaxy stellar mass function within $R_{200c}$ of haloes with $M_{200c} > 10^{13.5}\,M_\odot$, the simulations agree fairly well for $10^{10} < M_\star / M_\odot < 10^{11}$, but MGTM produces nearly seven times as many galaxies per unit volume as TNG300 at $10^{12}\,M_\odot$.[^raw]

## Key Equations & Formalism

- **Spherical overdensity halo mass convention**:
  $$\frac{3 M(<R_{200c})}{4 \pi R_{200c}^3} = 200 \rho_{\rm crit}(z), \quad M_{200c} \equiv M(<R_{200c})$$
  where $R_{200c}$ is the radius enclosing a mean density of $200$ times the critical density $\rho_{\rm crit}(z)$ of the Universe.[^raw]

- **Cosmic mean baryon fraction**:
  $$f_b \equiv \frac{\Omega_b}{\Omega_m}$$
  where $\Omega_b$ and $\Omega_m$ are the cosmic baryon and matter density parameters; satellite stellar mass thresholds are adjusted across simulations to normalize to the MGTM baryon fraction ($f_b = 0.167$).[^raw]

- **Mass-conditioned stellar property kernel**:
  $$\Pr(\ln \mathbf{S} \mid M_{\rm halo}, z), \quad \mathbf{S} = \{N_{\rm sat}, M_\star, M_{\star,\rm BCG}\}$$
  where $N_{\rm sat}$ is the count of satellite galaxies with $M_\star > 10^{10}\,M_\odot$ within $R_{200c}$, $M_\star$ is the total stellar mass within $R_{200c}$, and $M_{\star,\rm BCG}$ is the gravitationally bound stellar mass of the central galaxy within $100\,\mathrm{kpc}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200c}$ | Total halo mass within $R_{200c}$ | $M_\odot$, $200\rho_{\rm crit}(z)$ overdensity |
| $R_{200c}$ | Spherical overdensity radius enclosing $200\rho_{\rm crit}(z)$ | physical/comoving length |
| $N_{\rm sat}$ | Satellite galaxy count with $M_\star > 10^{10}\,M_\odot$ within $R_{200c}$ | dimensionless integer |
| $M_\star$ | Total stellar mass within $R_{200c}$ | $M_\odot$, normalized to MGTM $f_b$ |
| $M_{\star,\rm BCG}$ | Gravitationally bound central galaxy stellar mass within $100\,\mathrm{kpc}$ | $M_\odot$ |
| $\mathbf{S}$ | Three-element halo stellar property vector $\{N_{\rm sat}, M_\star, M_{\star,\rm BCG}\}$ | mixed |
| $\gamma$ | Skewness parameter of the mass-conditioned log-property kernel | dimensionless |
| $f_b$ | Cosmic mean baryon fraction $\Omega_b / \Omega_m$ | dimensionless |
| $\Omega_m$ | Cosmic matter density parameter | dimensionless ($\in [0.2726, 0.3175]$) |
| $\sigma_8$ | RMS linear matter fluctuation amplitude on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $\epsilon_{\rm DM}^{z=0}$ | Dark matter gravitational softening length at $z=0$ | $\mathrm{kpc}$ |
| $m_\star$ | Initial stellar particle mass | $M_\odot$ |
| $z_{\rm form}$ | Halo formation redshift | dimensionless |

## Data, Mocks & Tools Used

- [BAHAMAS](../entities/bahamas.md) — Combined with the MACSIS zoom-in ensemble (BM) to supply $9430$ haloes above $10^{13.5}\,M_\odot$ at $z=0$ up to $10^{15.6}\,M_\odot$, plus the higher-resolution B100 run ($96$ haloes at $z=0.12$).[^raw]
- [IllustrisTNG](../entities/illustristng.md) — TNG300-1 ($303\,\mathrm{Mpc}$ box), providing $1146$ haloes above $10^{13.5}\,M_\odot$ at $z=0$ with $\epsilon_{\rm DM}^{z=0} = 1.48\,\mathrm{kpc}$.[^raw]
- [Magneticum](../entities/magneticum.md) — Magneticum Pathfinder $500\,\mathrm{Mpc}$ box 2b (MGTM), providing $4207$ haloes above $10^{13.5}\,M_\odot$ at $z=0.03$.[^raw]
- [SUBFIND](../entities/subfind.md) — Subhalo and galaxy identification algorithm used across all simulations to define bound galaxy stellar masses and centers.[^raw]
- [Gadget-2](../entities/gadget-2.md) — Base SPH solver (and variants) underlying both the BAHAMAS/MACSIS and Magneticum simulations.[^raw]
- [AREPO](../entities/arepo.md) — Deformable-mesh hydrodynamics solver used for IllustrisTNG.[^raw]

## Entities Mentioned

- [BAHAMAS](../entities/bahamas.md) — Cosmological hydrodynamical simulation suite (paired with MACSIS zoom-ins).
- [IllustrisTNG](../entities/illustristng.md) — Magnetohydrodynamical simulation suite (TNG300-1).
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamical simulation suite (500 Mpc box 2b).
- [SUBFIND](../entities/subfind.md) — Substructure and galaxy finder.
- [Gadget-2](../entities/gadget-2.md) — Smoothed particle hydrodynamics simulation code.
- [AREPO](../entities/arepo.md) — Moving-mesh hydrodynamics simulation code.
- [SDSS](../entities/sdss.md) — Optical survey referenced in cluster cosmology and spectroscopic richness follow-up.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder discussed in the context of richness-occupation likelihoods.
- [DES](../entities/des.md) — Dark Energy Survey (and [DES Year 1](../entities/des-y1.md)) referenced for cluster mass calibration and scaling relations.
- [SPT-SZ](../entities/spt-sz.md) — Sunyaev-Zel'dovich cluster survey cited for mass-property relation studies.
- [LoCuSS](../entities/locuss.md) — Cluster sample cited for observational scaling relations.
- [Euclid](../entities/euclid.md) — Next-generation cluster survey cited in motivation.
- [SRG/eROSITA](../entities/erosita.md) — X-ray cluster survey cited in motivation.
- [WFIRST](../entities/wfirst.md) — Near-future survey cited in motivation.
- [Simons Observatory](../entities/simons-observatory.md) — Millimeter-wave survey cited in motivation.

## Concepts Covered

- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Form and skewness of the satellite galaxy occupation kernel $p(\ln N_{\rm sat} \mid M_{\rm halo}, z)$ and its mass dependence.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Satellite galaxy stellar mass function within $R_{200c}$ compared across simulations.
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Central galaxy stellar mass $M_{\star,\rm BCG}$ scaling, negative skewness, and anti-correlation with $N_{\rm sat}$ via satellite cannibalization.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Generalized as the mass-property relation (MPR) and its implications for optical cluster richness likelihoods.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Role of intrinsic property kernels and secondary selection in cosmological cluster abundance analyses.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Dark matter halo abundance above $10^{13.5}\,M_\odot$ compared across the simulation cosmologies.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN/SMBH and stellar feedback prescriptions driving differences in stellar mass normalization across simulations.
- [Assembly Bias](../concepts/assembly-bias.md) — Dependence of $M_{\star,\rm BCG}$, $N_{\rm sat}$, and $M_\star$ residuals on halo formation redshift $z_{\rm form}$.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection confounding optical richness relative to intrinsic $1 + N_{\rm sat}$.
- [Miscentering](../concepts/miscentering.md) — Observational systematic noted as a required bridge from intrinsic simulation statistics to data.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Stacked weak lensing mass calibration potentially aided by secondary selection on the narrow $N_{\rm sat}$ GMM component.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ modeled as a mixture of halo contributions to intrinsic $1 + N_{\rm sat}$.

## Limitations & Caveats

- Derived LLR scaling parameters (normalizations, slopes, covariances) exhibit mild statistical tensions among BM, MGTM, and TNG300, representing a convolution of numerical resolution and sub-grid physics differences (e.g., BM models $10^{10}\,M_\odot$ galaxies with as few as nine star particles, increasing $N_{\rm sat}$ variance).[^raw]
- The simulations adopt slightly different cosmological parameters ($\Omega_m \in [0.2726, 0.3175]$, $f_b \in [0.154, 0.167]$, $\sigma_8 \in [0.809, 0.834]$) and output redshifts ($z=0$ for BM/TNG300, $z=0.03$ for MGTM, $z=0.12$ for B100), requiring baryon-fraction normalization of stellar mass thresholds.[^raw]
- The two-component GMM fit to $p(N_{\rm sat} \mid M, z)$ is mildly sensitive to the $M_{200c} > 10^{13.5}\,M_\odot$ halo mass threshold.[^raw]
- This work performs a simulation-to-simulation verification using intrinsic 3D properties ($N_{\rm sat}$, $M_\star$, $M_{\star,\rm BCG}$) and does not model observational systematics such as sample selection, miscentering, line-of-sight projection, or galaxy color evolution.[^raw]

## Key Figures

- `CDF_Nsat_MGTM_Split_MStar_BCG100_z_form.pdf`, `CDF_MStar_Split_MStar_BCG100_z_form.pdf`, `CDF_MStar_BCG100_Split_z_form.pdf` — Cumulative distribution functions of residuals in $N_{\rm sat}$, $M_\star$, and $M_{\star,\rm BCG}$ conditioned on halo formation redshift $z_{\rm form}$ and $M_{\star,\rm BCG}$ for the TNG300 $z=0$ sample.[^raw]
- `2D_Residuals_MStar_MStar_BCG100.pdf` — Normalized residuals in the $M_\star$–$M_{\star,\rm BCG}$ plane colored by formation redshift $z_{\rm form}$ for TNG300 at $z=0$.[^raw]
- `2D_Residuals_MStar_Nsat_MGTM_BM.pdf`, `2D_Residuals_MStar_Nsat_MGTM_MGTM.pdf`, `2D_Residuals_MStar_Nsat_MGTM_TNG300.pdf` — Two-dimensional mass-conditioned residuals between $M_\star$ and $N_{\rm sat}$ in BM, MGTM, and TNG300.[^raw]
- `CDF_MStar_Split.pdf`, `CDF_Nsat_MGTM_Split.pdf` — Split cumulative distribution functions for $M_\star$ and $N_{\rm sat}$ residuals.[^raw]
- `Cutoff_func_Skew_Nsat_MGTM.pdf` — Skewness and cutoff-function behavior of the $N_{\rm sat}$ kernel.[^raw]
- `LLR_Fit_MStar_All_sims_Z0.pdf`, `LLR_Fit_MStar_BCG100_All_sims_Z0.pdf`, `LLR_Fit_MStar_BCG100_BM_Z0.pdf`, `LLR_Fit_MStar_BCG100_MGTM_Z0.pdf`, `LLR_Fit_MStar_BCG100_TNG300_Z0.pdf` — Localized linear regression (LLR) fits at $z=0$ for $M_\star$ across all simulations and for $M_{\star,\rm BCG}$ across all simulations and individually for BM, MGTM, and TNG300.[^raw]

[^raw]: Anbajagane, Dhayaa (2020). "Stellar property statistics of massive haloes from cosmological hydrodynamics simulations: common kernel shapes." 2020MNRAS.495..686A.
