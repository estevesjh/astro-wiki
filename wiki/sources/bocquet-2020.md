---
type: Source
title: "The Mira-Titan Universe. III. Emulation of the Halo Mass Function"
description: "Constructs a Gaussian process emulator for the halo mass function over group and cluster mass scales across an 8D nu w0 wa CDM parameter space using 111 Mira-Titan Universe N-body simulations."
tags: ["cosmology", "halo-mass-function", "simulations"]
aliases: ["2020ApJ...901....5B", "2003.12116"]
bibcode: "2020ApJ...901....5B"
arxiv: "2003.12116"
doi: "10.48550/arXiv.2003.12116"
year: 2020
first_author: "Bocquet, Sebastian"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJ...901....5B"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJ...901....5B"
    title: "The Mira-Titan Universe. III. Emulation of the Halo Mass Function"
    author: "human:bocquet"
    last_modified: "2020-01-01T00:00:00Z"
---

# Bocquet (2020): The Mira-Titan Universe. III. Emulation of the Halo Mass Function

## Summary
This paper presents a publicly available emulator (`MiraTitanHMFemulator`) for the halo mass function over galaxy group and cluster mass scales, incorporating the effects of dynamical dark energy and massive neutrinos.[^raw] The emulator is built from the *Mira-Titan Universe* suite of gravity-only cosmological $N$-body simulations run with the HACC code, spanning 111 design cosmologies (M001–M111) across an eight-dimensional spatially flat parameter space ($\Omega_\mathrm{m}h^2$, $\Omega_\mathrm{b}h^2$, $\Omega_\nu h^2$, $\sigma_8$, $h$, $n_s$, $w_0$, $w_a$).[^raw]

Halo catalogs are extracted at 8 snapshots within $0 \leq z \leq 2.02$ for spherical overdensity (SO) masses $M_{200\mathrm{c}} \geq 10^{13}\,M_\odot/h$, ensuring at least 1000 particles per halo.[^raw] Smooth halo mass functions are obtained by fitting piecewise second-order polynomials to binned halo catalogs, and Gaussian process regression is used to emulate the mass function while tracking statistical noise from $4^3$ spatial jackknife sub-volumes and regression uncertainties.[^raw]

The resulting emulator achieves better than $2\%$ typical precision for $10^{13}$–$10^{14}\,M_\odot/h$ and $<10\%$ precision at $M \simeq 10^{15}\,M_\odot/h$ for $z \lesssim 1$, whereas traditional universal fitting functions can be biased by up to $30\%$ at $M \simeq 10^{14}\,M_\odot/h$ at $z=0$.[^raw] The authors also evaluate four additional off-design test models (T001–T004) and a fiducial $\Lambda$CDM model (M000) to verify emulator accuracy.[^raw]

## Key Claims & Measurements
- **Emulator precision ($z \lesssim 1$):** Typical precision is better than $2\%$ for $10^{13}$–$10^{14}\,M_\odot/h$ and $<10\%$ for $M \simeq 10^{15}\,M_\odot/h$.[^raw]
- **Bias of universal fitting functions:** Traditional fitting functions assuming a universal form for the halo mass function can be biased by up to $30\%$ at $M \simeq 10^{14}\,M_\odot/h$ for $z=0$.[^raw]
- **Simulation suite scope:** 111 design cosmologies (M001–M010 massless neutrinos; M011–M111 massive neutrinos in nested designs of 26, 55, and 101 models), plus 4 off-design test models (T001–T004) and 1 fiducial $\Lambda$CDM run (M000).[^raw]
- **Box sizes and resolution:** $2.100\,\mathrm{Gpc}$ boxes with $3200^3$ particles and $6.6\,\mathrm{kpc}$ force resolution (except M006 at $2.091\,\mathrm{Gpc}$, M023 at $2.085\,\mathrm{Gpc}$, and M046 at $1.865\,\mathrm{Gpc}$), yielding particle masses between $7.23\times 10^9\,M_\odot$ and $1.22\times 10^{10}\,M_\odot$.[^raw]
- **Mass and redshift coverage:** SO halo masses $M_{200\mathrm{c}} \geq 10^{13}\,M_\odot/h$ ($N_\mathrm{particle} > 1000$) across 8 snapshots at $z \in \{0.00, 0.10, 0.24, 0.43, 0.66, 1.01, 1.61, 2.02\}$.[^raw]
- **Neutrino mass range:** $0.0 \leq \Omega_\nu h^2 \leq 0.01$, corresponding to $0 \leq \sum m_\nu \leq 0.94\,\mathrm{eV}$.[^raw]
- **Halo finder and binning:** FOF linking length $b = 0.168$ followed by SO masses at $\Delta = 200\rho_\mathrm{crit}$; default bin width $\Delta\log_{10}M = 0.1$ with high-mass bins merged to contain at least 20 halos, and covariances estimated from $4^3$ spatial jackknife sub-volumes.[^raw]

## Key Equations & Formalism
- **Dynamical dark energy equation of state:**
  $$w(a) = w_0 + w_a(1-a)$$
  where $a$ is the cosmic scale factor, $w_0$ is the present-day dark energy equation-of-state parameter, and $w_a$ parameterizes its time evolution.[^raw]
- **Design hypercube dark energy parameter:**
  $$w_b \equiv (-w_0 - w_a)^{1/4}$$
  used in place of $w_a$ when constructing the 8D sampling hypercube to ensure better coverage of models with $w_0 + w_a$ close to zero (yielding $-2.16 \leq w_a \leq 1.29$).[^raw]
- **Cosmological parameter hypercube bounds (spatially flat $\Omega_k = 0$):**
  $$0.12 \le \Omega_\mathrm{m}h^2 \le 0.155, \quad 0.0215 \le \Omega_\mathrm{b}h^2 \le 0.0235, \quad 0.0 \le \Omega_\nu h^2 \le 0.01, \quad 0.7 \le \sigma_8 \le 0.9$$
  $$0.55 \le h \le 0.85, \quad 0.85 \le n_s \le 1.05, \quad -1.3 \le w_0 \le -0.7, \quad 0.3 \le w_b \le 1.3$$
  defining the 8D $\nu w_0 w_a$CDM parameter space covered by the emulator.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200\mathrm{c}}$ | Spherical overdensity halo mass within $\Delta = 200\rho_\mathrm{crit}$ | $M_\odot/h$ |
| $z$ | Redshift | dimensionless |
| $a$ | Cosmic scale factor | dimensionless |
| $\Omega_\mathrm{m}h^2$ | Physical total matter density parameter | dimensionless |
| $\Omega_\mathrm{b}h^2$ | Physical baryon density parameter | dimensionless |
| $\Omega_\nu h^2$ | Physical massive neutrino density parameter | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | eV |
| $\sigma_8$ | RMS linear matter fluctuation in $8\,h^{-1}\mathrm{Mpc}$ spheres at $z=0$ | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 / 100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | dimensionless |
| $n_s$ | Scalar spectral index | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters in $w(a) = w_0 + w_a(1-a)$ | dimensionless |
| $w_b$ | Transformed dark energy design parameter $(-w_0 - w_a)^{1/4}$ | dimensionless |
| $b$ | Friends-of-friends (FOF) linking length | dimensionless ($b = 0.168$) |

## Data, Mocks & Tools Used
- **Mira-Titan Universe** (`entities/mira-titan-universe`, candidate) — Suite of 111+5 gravity-only $N$-body simulations ($3200^3$ particles, $2.1\,\mathrm{Gpc}$ boxes) used to construct and test the emulator.[^raw]
- **HACC** (`entities/hacc`, candidate) — Hardware/Hybrid Accelerated Cosmology Code used to run the *Mira-Titan Universe* simulations.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — External emulator whose input mass functions were shared for cross-checking purposes.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — `Planck TTTEEE+lowl+lowE` constraints plotted alongside BAO and Pantheon in the parameter-space comparison.[^raw]
- [Astropy](../entities/astropy.md), [GetDist](../entities/getdist.md), **matplotlib** (`entities/matplotlib`, candidate), **NumPy** (`entities/numpy`, candidate), [PolyChord](../entities/polychord.md), **pyGTC** (`entities/pygtc`, candidate), [MultiNest](../entities/multinest.md), and **SciPy** (`entities/scipy`, candidate) — Software packages used in the analysis and plotting.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Referenced as a near-future large cluster abundance survey.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Referenced for SZ cluster observations and CMB cosmological contours.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Referenced as an existing emulator and used for input mass function cross-checks.[^raw]
- [MultiNest](../entities/multinest.md) — Referenced in the software stack (`(py)MultiNest`).[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Primary quantity emulated across mass, redshift, and 8D $\nu w_0 w_a$CDM cosmology, including tests of cosmological universality.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating science application requiring percent-level theoretical mass function accuracy.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Dynamical dark energy $w(a) = w_0 + w_a(1-a)$ modeled across the simulation suite.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Discussed as the empirical link connecting observable cluster properties to theoretical halo masses.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Noted as an omitted physical effect in the gravity-only simulations that must be modeled separately or in post-processing.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — External cosmological probe plotted in the `Planck+BAO` comparison contours.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — $4^3$ spatial jackknife covariance matrices between mass bins to track sample variance and shot noise.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Emulation framework combining Gaussian process regression with statistical noise tracking.[^raw]

## Limitations & Caveats
- **Gravity-only simulations:** The suite does not include hydrodynamical baryonic physics; direct modeling or post-processing of baryonic effects must be added separately.[^raw]
- **Background-level neutrino treatment:** Massive neutrinos are included in the homogeneous background evolution and initial-condition transfer function, but nonlinear neutrino clustering is not evolved as a separate particle species; at $\sum m_\nu \sim 1\,\mathrm{eV}$ the neglected nonlinear clustering is of the order of the overall emulator accuracy.[^raw]
- **Spatial flatness assumed:** All 111 design models and 5 test models assume $\Omega_k = 0$.[^raw]
- **Accidental box-size variations:** Models M006 ($2.091\,\mathrm{Gpc}$), M023 ($2.085\,\mathrm{Gpc}$), and M046 ($1.865\,\mathrm{Gpc}$) were run with slightly smaller box sizes than $2.100\,\mathrm{Gpc}$, which is accounted for by emulating spatial halo number density.[^raw]
- **Uncorrelated snapshot noise assumption:** Correlations between different redshift snapshots are ignored in the noise model.[^raw]

## Key Figures
- `Mira-Titan_Planck_GTC.pdf` — Corner plot of the 111 *Mira-Titan Universe* design cosmologies (M001–M010 massless neutrinos, M011–M111 massive neutrinos), M000, and test models T001–T004 overlaid with *Planck*+BAO and *Planck*+BAO+Pantheon constraints.[^raw]
- `design_HMF_vir.pdf` — Binned halo mass functions from the 111 *Mira-Titan Universe* simulations using adaptive high-mass binning with at least 20 halos per bin.[^raw]
- `HMF_rel_err.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `M042_err.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `PC_z0.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `compare_literature.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `compare_uni_2panel.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `hold-out.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `residual_PCA.pdf` — Present in the raw directory (figure from the paper).[^raw]
- `test_additional.pdf` — Present in the raw directory (figure from the paper).[^raw]

[^raw]: Bocquet, Sebastian (2020). "The Mira-Titan Universe. III. Emulation of the Halo Mass Function." 2020ApJ...901....5B.
