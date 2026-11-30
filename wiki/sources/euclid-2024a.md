---
type: Source
title: "Euclid preparation. XXXII. Evaluating the weak-lensing cluster mass biases using the Three Hundred Project hydrodynamical simulations"
description: "Quantifies weak-lensing cluster mass biases, triaxiality-driven scatter, and redshift evolution for Euclid using projected truncated NFW fits to The Three Hundred hydrodynamical simulations."
tags: ["weak-lensing", "cluster-cosmology", "hydrodynamical-simulations", "author-selection"]
author_selection: true
aliases: ["2024A&A...681A..67E", "2302.00687"]
bibcode: "2024A&A...681A..67E"
arxiv: "2302.00687"
doi: "10.1051/0004-6361/202346058"
year: 2024
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...681A..67E"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...681A..67E"
    title: "Euclid preparation. XXXII. Evaluating the weak-lensing cluster mass biases using the Three Hundred Project hydrodynamical simulations"
    author: "human:euclid"
    last_modified: "2024-01-01T00:00:00Z"
---

# Euclid Collaboration (2024): Euclid preparation. XXXII. Evaluating the weak-lensing cluster mass biases using the Three Hundred Project hydrodynamical simulations

## Summary
This paper presents a systematic analysis of weak-lensing galaxy cluster mass biases expected for the ESA Euclid wide-field survey using clusters from The Three Hundred Project hydrodynamical simulations across a range of dynamical states and redshifts ($z = 0.12$ to $z = 0.94$).[^raw] Simulated excess surface mass density profiles are constructed assuming a Euclid-like background source density normalized to $30\text{ galaxies arcmin}^{-2}$ and modeled with a projected truncated Navarro–Frenk–White (NFW) halo profile, consistent with the Euclid Consortium's dedicated processing function.[^raw]

Jointly fitting cluster mass and concentration yields weak-lensing masses $M_{\rm wl}$ that are biased low on average relative to the true $M_{200}$ mass, with the negative bias growing toward higher redshift as the weak-lensing signal-to-noise ratio ($S/N$) decreases.[^raw] Cluster triaxiality dominates the intrinsic scatter across projections, whereas fixing the concentration parameter to $c_{200} = 3$ reduces both the average bias and its redshift dependence.[^raw]

## Key Claims & Measurements
- When jointly modeling halo mass and concentration with a projected truncated NFW profile, weak-lensing masses are biased low on average by $5\text{--}10\%$ (typically $\sim 5\%$ lower than true $M_{200}$ for individual clusters).[^raw]
- Different line-of-sight projections of the same cluster produce recovered weak-lensing masses differing by up to $30\%$, making cluster triaxiality the largest source of intrinsic scatter.[^raw]
- Clusters oriented along the major (minor) axis of their mass tensor ellipsoid have weak-lensing masses overestimated (underestimated) by approximately $+25\%$ ($-25\%$).[^raw]
- Relaxed clusters are better described by a 1-halo projected density profile and are less biased than unrelaxed clusters by approximately $3\%$.[^raw]
- Varying the NFW truncation radius from $t = 1$ to $t = 9$ (relative to $R_{200}$, where the reference model uses $t = 3$) shifts the mass bias at $z = 0.22$ from $-30\%$ to a few percent.[^raw]
- Fixing the concentration to $c_{200} = 3$ for clusters with $M_{200} > 10^{14}\,M_{\odot}$ recovers weak-lensing masses biased by no more than $5\%$ up to $z = 0.7$ (positive for $z < 0.4$ and negative at higher redshift).[^raw]
- Linear regression parameters $(\alpha, \beta)$ for the reference mass-bias relation across snapshots for $M_{200} > 10^{14}\,M_{\odot}$ evolve from $\alpha = 0.090 \pm 0.028$, $\beta = 0.883 \pm 0.598$ at $z = 0.12$ to $\alpha = 0.292 \pm 0.024$, $\beta = 0.836 \pm 0.488$ at $z = 0.70$, and $\alpha = 0.255 \pm 0.024$, $\beta = 0.790 \pm 0.498$ at $z = 0.94$ (for $c_{200} = 3$: $\alpha = -0.017 \pm 0.035$, $\beta = 1.053 \pm 0.736$ at $z = 0.12$; $\alpha = 0.314 \pm 0.032$, $\beta = 0.920 \pm 0.653$ at $z = 0.94$).[^raw]

## Key Equations & Formalism
- Note: The middle sections of the source text containing explicit equation definitions were truncated in the provided excerpt; only equations and parameterizations explicitly referenced in the available text are recorded below.[^raw]
- Linear mass-bias regression (`Eq. eqlin`, parameterized in Table `tab_lin`):
  $$\text{parameterized by slope } \alpha \text{ and intercept } \beta$$
  evaluated across nine redshift snapshots ($z \in [0.12, 0.94]$) for both the reference joint mass–concentration fit and the fixed-$c_{200} = 3$ fit on clusters with $M_{200} > 10^{14}\,M_{\odot}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | True cluster halo mass within $R_{200}$ | $M_{\odot}$ (sample cut $M_{200} > 10^{14}\,M_{\odot}$) |
| $M_{\rm wl}$ | Recovered weak-lensing cluster mass | $M_{\odot}$ |
| $R_{200}$ | Halo radius enclosing $200\times$ critical/reference density | length (reference for truncation) |
| $c_{200}$ | NFW halo concentration parameter | dimensionless (fixed tests at $3, 4$) |
| $t$ | NFW truncation radius in units of $R_{200}$ | dimensionless (reference $t = 3$; range $1\text{--}9$) |
| $z$ | Lens cluster redshift | dimensionless ($0.12 \le z \le 0.94$) |
| $S/N$ | Weak-lensing signal-to-noise ratio | dimensionless |
| $\alpha$ | Slope of the linear mass-bias regression | dimensionless |
| $\beta$ | Intercept of the linear mass-bias regression | dimensionless |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Target wide-field survey setup, with background source density normalized to $30\text{ galaxies arcmin}^{-2}$ and modeling consistent with the Euclid Consortium processing function.[^raw]
- **The Three Hundred Project** (`entities/the-three-hundred`, candidate) — Hydrodynamical cluster simulations providing simulated halos across dynamical states and redshifts $z = 0.12\text{--}0.94$.[^raw]
- **pygtc** (`entities/pygtc`, candidate) — Python package used to produce corner plots of posterior distributions.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — ESA wide-field survey and Euclid Consortium weak-lensing cluster pipeline context.
- **The Three Hundred Project** (`entities/the-three-hundred`, candidate) — Hydrodynamical galaxy cluster simulation suite.
- **pygtc** (`entities/pygtc`, candidate) — Posterior corner-plot visualization package.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates accurate weak-lensing mass calibration and scatter characterization for cosmological likelihoods.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Simulated observable profile used to infer cluster masses.
- [Halo Model](../concepts/halo-model.md) — Projected truncated NFW 1-halo profile modeling of cluster lensing signals.
- **Weak-Lensing Mass Bias** (`concepts/weak-lensing-mass-bias`, candidate) — Ratio/offset between recovered $M_{\rm wl}$ and true $M_{200}$ as a function of redshift, concentration prior, and truncation.
- **Cluster Triaxiality** (`concepts/cluster-triaxiality`, candidate) — Orientation-dependent projection scatter ($\pm 25\%$ along major/minor axes, up to $30\%$ across projections).

## Limitations & Caveats
- The $S/N$ dependence of the negative mass bias at high redshift arises when mass scatter is not separated into an intrinsic component (density profile variations and substructures) and a shape-noise component.[^raw]
- Mass bias depends on the choice of modeling function (e.g., truncation radius $t$ and whether $c_{200}$ is fixed or mass-dependent).[^raw]
- Results are derived from a single hydrodynamical simulation suite (The Three Hundred); robustness against variations in subgrid astrophysical processes is deferred to future work.[^raw]

## Key Figures
- `massbias_z.png` — Average cluster weak-lensing mass bias as a function of lens redshift for $M_{200} > 10^{14}\,M_{\odot}$, comparing random projections (free $c_{200}$, fixed $c_{200}=3$, and fixed $c_{200}=4$), minor/intermediate/major-axis projections, and the full sample without a minimum mass cut.[^raw]
- `SNR_119.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `c_119.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `chain_halo4_3proj_119.pdf` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `chain_halo4_proj0_diffrt_119_1h.pdf` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `diff_c_119.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `exampleDsigma_halo4_3proj_119_noxlabel.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `examplepost_halo4_proj0_119_cM.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `halo4_convergence.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `mass_bias_119.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `mass_bias_allz.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `massbias_119.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `massbias_119_cM.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `massbias_119_praxis.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]
- `pdfZ_SN.png` — Present in the raw figure directory (caption not included in the truncated text excerpt).[^raw]

[^raw]: Euclid Collaboration (2024). "Euclid preparation. XXXII. Evaluating the weak-lensing cluster mass biases using the Three Hundred Project hydrodynamical simulations." 2024A&A...681A..67E.
