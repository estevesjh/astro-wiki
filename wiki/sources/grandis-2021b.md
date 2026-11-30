---
type: Source
title: "Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing"
description: "Presents a simulation-based framework using paired hydrodynamical and gravity-only simulations to calibrate the bias, scatter, and systematic uncertainty posterior of weak-lensing cluster mass measurements for cosmological number counts."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["Grandis2021", "2021MNRAS.507.5671G", "2103.16212"]
bibcode: "2021MNRAS.507.5671G"
arxiv: "2103.16212"
doi: "10.1093/mnras/stab2414"
year: 2021
first_author: "Grandis, Sebastian"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.507.5671G"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.507.5671G"
    title: "Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing"
    author: "human:grandis"
    last_modified: "2021-01-01T00:00:00Z"
---

# Grandis (2021): Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing

## Summary

Cosmological inference from galaxy cluster number counts is systematically limited by the accuracy of cluster mass calibration.[^raw] This work presents a framework to quantitatively determine the bias, scatter, and systematic uncertainty of weak-lensing mass measurements ($M_\mathrm{WL}$) by extracting libraries of projected surface matter density profiles $\Sigma(\vec{x})$ from cosmological hydrodynamical simulations and matching each halo to its counterpart in a gravity-only simulation with identical initial conditions.[^raw] By relating $M_\mathrm{WL}$ extracted from hydrodynamical profiles directly to the gravity-only halo mass $M_\mathrm{halo}$, the method folds baryonic feedback and hydrodynamical effects into the weak-lensing to halo mass relation while allowing cosmological analyses to continue using accurate gravity-only halo mass function emulators.[^raw]

To emulate realistic observations, the projected matter density maps are converted into scaled shear maps via the Kaiser-Squires algorithm and re-binned in polar coordinates around both the true center and isotropically distributed mis-centered positions.[^raw] Combining these maps with survey-specific calibrations—including shear multiplicative bias and shape noise, photometric redshift uncertainties on $\Sigma_\mathrm{crit}$, cluster member contamination, mis-centering distributions, halo morphological diversity, and line-of-sight projections—yields a library of realistic shear profiles to which a one-parameter mis-centered NFW model (with fixed concentration or concentration-mass relation) is fit.[^raw] Repeating this library construction across $\sim 1000$ realizations of the systematic parameters produces a posterior distribution on the weak-lensing to halo mass relation parameters that serves directly as a prior in cosmological likelihoods, scaling efficiently to $O(10{,}000)$ clusters.[^raw]

## Key Claims & Measurements

- **Paired hydro/gravity-only mass calibration:** Matching halos between Magneticum Box1 hydrodynamical and gravity-only runs within $R_\mathrm{offset} < 2 R_\mathrm{vir}$ removes $< 0.5\%$ of halos, with $\sim 30\%$ scatter in $M_{200c}$ and an average hydro-to-gravity-only mass ratio of $0.99 \pm 0.03$ at $z = 0.25$.[^raw]
- **Systematic posterior generation:** Varying cluster and weak-lensing survey systematics over $\sim 1000$ realizations produces $\sim 1000$ shear profile libraries and a corresponding posterior distribution on the weak-lensing to halo mass parameters suitable as a cosmological prior.[^raw]
- **Inner fitting radius trade-off:** Smaller inner fitting radii (closer to the cluster core) increase systematic uncertainties in $M_\mathrm{WL}$ by a fraction larger than the statistical precision gain from including more strongly sheared background galaxies, favoring exclusion of the core region in systematics-dominated large cluster samples.[^raw]
- **Outer fitting radius for 2-halo exclusion:** Inspecting the logarithmic slope of the shear profile determines an outer fitting radius of $R_\mathrm{max} = 3.2\,(1+z)^{-1}\,h^{-1}\,\mathrm{Mpc}$ to exclude the 2-halo signal from correlated neighboring structures.[^raw]
- **Hydrodynamical systematics floor:** Uncertainties in hydrodynamical modeling introduce a $\sim 2\%$ systematics floor in weak-lensing mass calibration—comparable to other Stage III survey systematics, but above the $1\%$ target for Stage IV surveys.[^raw]
- **Computational scalability:** Fitting a one-parameter NFW-inspired shear model with fixed concentration (or concentration-mass relation) avoids slow marginalization over concentration and keeps the pipeline fast enough for $O(10{,}000)$ clusters with individual weak-lensing measurements.[^raw]

## Key Equations & Formalism

- **Kaiser-Squires scaled shear from projected surface matter density:**
  $$\Gamma_i = \mathcal{F}^{-1}\big[ \chi_i(\vec{k}) ~ \mathcal{F}[\Sigma] \big], \quad \text{with } \vec{\chi}(\vec{k}) = \frac{-1}{|\vec{k}|^2} \begin{pmatrix} k_1^2 - k_2^2 \\ k_1 k_2 \end{pmatrix}$$
  where $\Sigma$ is the cylindrically projected surface matter density, $\mathcal{F}[\cdot]$ and $\mathcal{F}^{-1}[\cdot]$ denote the 2D Fourier transform and its inverse, $\vec{k}$ is the 2D wave vector, and $\Gamma_i$ ($i=1,2$) are the scaled shear components prior to division by the critical surface density $\Sigma_\mathrm{crit}$.[^raw]

- **Mis-centered scaled tangential shear:**
  $$\Gamma_\mathrm{t}(\vec{x}) = -\Gamma_1(\vec{x})\cos(2\phi) - \Gamma_2(\vec{x})\cos(2\phi)$$
  where $\phi$ is the polar angle of $\vec{x}$ around the offset center.[^raw]

- **Outer fitting radius excluding the 2-halo term:**
  $$R_\mathrm{max} = 3.2\,(1+z)^{-1}\,h^{-1}\,\mathrm{Mpc}$$
  adopted to exclude the lensing signal from correlated neighboring structures.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\mathrm{WL}$ | Weak-lensing mass inferred from 1-parameter shear fit | $h^{-1}\,M_\odot$ |
| $M_\mathrm{halo}$ | True halo mass from gravity-only simulation | $h^{-1}\,M_\odot$ |
| $M_{200c}$ | Spherical overdensity mass within $r_{200c}$ | $h^{-1}\,M_\odot$ |
| $\Sigma(\vec{x})$ | Projected surface matter density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Sigma_\mathrm{crit}$ | Critical surface mass density for lensing | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Gamma_{1,2}$ | Scaled Cartesian shear components ($\Sigma_\mathrm{crit}\gamma_{1,2}$) | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Gamma_\mathrm{t}$ | Scaled tangential shear around an offset or true center | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $l_\mathrm{proj}$ | Cylindrical line-of-sight projection depth ($\pm 20\,h^{-1}\,\mathrm{Mpc}$) | $h^{-1}\,\mathrm{Mpc}$ |
| $R_\mathrm{max}$ | Outer radial fitting limit excluding 2-halo structures | $h^{-1}\,\mathrm{Mpc}$ |
| $\sigma_\mathrm{WL}$ | Intrinsic/statistical scatter in the $M_\mathrm{WL}$–$M_\mathrm{halo}$ relation | dimensionless |
| $R_\mathrm{offset}$ | 3D/2D offset between hydro and gravity-only halo centers | $h^{-1}\,\mathrm{Mpc}$ or $R_\mathrm{vir}$ |
| $\phi$ | Azimuthal polar angle around the cluster center | radians |

## Data, Mocks & Tools Used

- [Magneticum Pathfinder](../entities/magneticum.md) — Box1 ($896\,h^{-1}\,\mathrm{Mpc}$, $2\times 1526^3$ particles, WMAP7 cosmology) full-physics hydrodynamical and paired gravity-only runs across snapshots at $z = 1.18, 0.78, 0.47, 0.25, 0.00$ form the primary simulation suite.[^raw]
- **IllustrisTNG (TNG300-1)** (`entities/illustris-tng`, candidate) — $302.6\,\mathrm{Mpc}$ box ($2\times 2500^3$ elements, Planck2015 cosmology) hydrodynamical and TNG300-1-Dark gravity-only runs at $z = 0.95$ and $0.01$ used for cross-checking hydrodynamical model dependence.[^raw]
- [DES Year 1](../entities/des-y1.md) — Survey properties and weak-lensing calibration products used as the baseline template for a generic Stage III lensing survey.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Cluster catalog properties used to model the Stage III cluster selection function in the proof-of-concept calibration.[^raw]
- **g3read** (`entities/g3read`, candidate) — Python package used to read Gadget simulation snapshot files from Magneticum.[^raw]

## Entities Mentioned

- [Magneticum Pathfinder](../entities/magneticum.md) — Primary paired hydrodynamical/gravity-only simulation suite.[^raw]
- **IllustrisTNG (TNG300-1)** (`entities/illustris-tng`, candidate) — Secondary paired simulation suite for cross-checks.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Stage III weak-lensing survey applying this calibration framework (e.g., DES + SPT).[^raw]
- [DES Year 1](../entities/des-y1.md) — Reference Stage III weak-lensing survey configuration.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Reference SZ cluster sample for Stage III calibration and application.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — Equatorial field X-ray cluster sample noted as an application with HSC weak lensing.[^raw]
- [HSC Y3](../entities/hsc-y3.md) — Hyper Suprime-Cam weak-lensing survey noted for eROSITA cluster mass calibration.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage IV weak-lensing survey to which the framework can be extended.[^raw]
- [Euclid](../entities/euclid.md) — Upcoming Stage IV weak-lensing survey noted for future extension.[^raw]
- [Planck](../entities/planck.md) — Source of the Planck2015 $\Lambda$CDM cosmology adopted in IllustrisTNG.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — DESC-Clusters working group acknowledged for discussions.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Weak-lensing mass calibration of cluster number counts for cosmological inference.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Preserved in its gravity-only definition so gravity-only HMF emulators can be combined with hydrodynamical weak-lensing profiles.[^raw]
- [Miscentering](../concepts/miscentering.md) — Azimuthally anisotropic mis-centered shear profiles computed at 15 log-spaced offsets $(0.01, 1)\,h^{-1}\,\mathrm{Mpc}$ and weighted by the mis-centering distribution.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Correlated large-scale structure captured via $\pm 20\,h^{-1}\,\mathrm{Mpc}$ cylindrical projections and uncorrelated line-of-sight structure.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-parameter projected NFW profile with fixed concentration/mass-concentration relation; outer radius $R_\mathrm{max}$ chosen to exclude the 2-halo term.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Observable-mass scaling relation and weak-lensing to halo mass ($M_\mathrm{WL}$–$M_\mathrm{halo}$) bias and scatter calibration.[^raw]
- [Stacked Cluster Weak Lensing (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Tangential shear and reduced shear profile modeling, $\Sigma_\mathrm{crit}$, shape noise, and cluster member contamination.[^raw]

## Limitations & Caveats

- **Abstract gravity-only mass reference:** Calibrating $M_\mathrm{WL}$ against the matched gravity-only halo mass $M_\mathrm{halo}$ simplifies cosmological number-count inference but reduces the direct astrophysical interpretability of inferred scaling relations compared to physical hydrodynamical masses.[^raw]
- **Hydrodynamical modeling floor:** Differences between hydrodynamical sub-grid physics models induce a $\sim 2\%$ systematics floor, which exceeds the $1\%$ accuracy goal required for Stage IV surveys unless constrained by an ensemble of simulations weighted against observations.[^raw]
- **Fixed concentration assumption:** Fixing the concentration-mass relation avoids slow likelihood evaluation and flat-prior concentration biases in low-SNR individual cluster fits, but relies on the fidelity of the assumed concentration-mass relation.[^raw]
- **2-halo exclusion:** The outer fitting radius $R_\mathrm{max} = 3.2\,(1+z)^{-1}\,h^{-1}\,\mathrm{Mpc}$ is explicitly chosen to exclude the 2-halo term because of its complex cosmological and baryonic dependencies.[^raw]
- **Sub-sampled halo catalogs:** Low-mass halos are randomly sub-sampled to at most $\sim 100$ halos per $\Delta \log_{10} M_{200c} = 0.1$ bin to balance computational cost against mass-trend fidelity.[^raw]

## Key Figures

- `diagram_paper.pdf` — Flow diagram of the method combining hydrodynamical $\Sigma(\vec{x})$ maps, survey WL calibrations, and sample priors into a posterior on the $M_\mathrm{WL}$–$M_\mathrm{halo}$ relation.[^raw]
- `mass_ratio.pdf` — Hydro-to-gravity-only mass ratio as a function of center offset $R_\mathrm{offset}$ at $z = 0.25$ for halos with $M_{200c}(\text{gravity-only}) > 1.56 \times 10^{14}\,h^{-1}\,M_\odot$.[^raw]
- `Sigma_map.pdf` — Example projected surface matter density map $\Sigma(\vec{x})$ ($\pm 20\,h^{-1}\,\mathrm{Mpc}$ depth) around a Magneticum halo.[^raw]
- `Gamma_map.pdf` — Example mis-centered scaled tangential shear map $\Gamma_\mathrm{t}(\vec{x})$ showing azimuthal anisotropy around an offset center.[^raw]
- `Sigma_map_polar.pdf` — Polar-rebinned surface matter density map in log-radius $R \in (0.01, 10)\,h^{-1}\,\mathrm{Mpc}$ and 24 azimuthal $\phi$ bins.[^raw]
- `Gamma_map_polar.pdf` — Polar-rebinned scaled tangential shear map preserving azimuthal anisotropy for reduced shear computation.[^raw]
- `MWLvsM.pdf` — Comparison of weak-lensing mass $M_\mathrm{WL}$ versus gravity-only halo mass $M_\mathrm{halo}$.[^raw]
- `M_DeltaSigma.pdf` — Weak-lensing mass calibration and excess surface density profile diagnostics.[^raw]
- `M_DeltaSigma18.pdf` — Excess surface density / mass calibration comparison.[^raw]
- `Rmin25_posterior.pdf` — Posterior distribution on the $M_\mathrm{WL}$–$M_\mathrm{halo}$ relation parameters for an inner fitting radius choice.[^raw]
- `correlations_025.pdf` — Correlations between $M_\mathrm{WL}$–$M_\mathrm{halo}$ parameters and cluster/WL systematic uncertainties.[^raw]
- `mass_residuals.pdf` — Residuals of the weak-lensing to halo mass relation.[^raw]
- `profile_slope.pdf` — Logarithmic slope of the shear profile used to determine the outer fitting radius $R_\mathrm{max}$.[^raw]
- `results.pdf` — Summary constraints on the weak-lensing bias and scatter parameters.[^raw]
- `results_hydrovsgo_DeltaSigma18.pdf` — Comparison of hydrodynamical versus gravity-only shear/surface density calibration results.[^raw]

[^raw]: Grandis, Sebastian (2021). "Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing." 2021MNRAS.507.5671G.
