---
type: Source
title: "Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data"
description: "Weak-lensing mass and concentration measurements of 136 X-ray-selected XXL-N galaxy groups and clusters using first-year Subaru HSC data, establishing the concentration--mass and temperature--mass scaling relations."
tags: ["cluster-cosmology", "weak-lensing", "x-ray-clusters"]
aliases: ["2020ApJ...890..148U", "1909.10524"]
bibcode: "2020ApJ...890..148U"
arxiv: "1909.10524"
doi: "10.3847/1538-4357/ab6bca"
year: 2020
first_author: "Umetsu, Keiichi"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJ...890..148U"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJ...890..148U"
    title: "Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data"
    author: "human:umetsu"
    last_modified: "2020-01-01T00:00:00Z"
---

# Umetsu (2020): Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data

## Summary
This paper presents a weak-lensing analysis of 136 spectroscopically confirmed, X-ray-selected galaxy groups and clusters (83 C1 and 53 C2 systems) at $0.031 \le z \le 1.033$ from the XXL DR2 catalog in the 25\,deg$^2$ XXL-N field, using first-year optical imaging from the Hyper Suprime-Cam (HSC) Subaru Strategic Program.[^raw] The overlap between the XXL-N footprint and the HSC-XMM field covers $21.4\,\mathrm{deg}^2$, enabling individual and stacked excess surface mass density ($\Delta\Sigma$) measurements over the comoving radial range $R \in [0.3, 3]\,h^{-1}\,\mathrm{Mpc}$ assuming an NFW density profile and a fiducial flat $\Lambda$CDM cosmology ($\Omega_m = 0.28$, $\Omega_\Lambda = 0.72$, $h = 0.7$, $\sigma_8 = 0.817$).[^raw]

Using Bayesian population modeling that accounts for selection bias, statistical effects, and overall mass calibration uncertainty, the authors constrain the concentration--mass ($c_{200}$--$M_{200}$) relation for the full 136-cluster sample and the temperature--mass ($T_\mathrm{X}$--$M_{500}$) relation for a subset of 105 clusters with measured X-ray temperatures ($0.6 \le T_\mathrm{X}/\mathrm{keV} \le 6.0$).[^raw] The weak-lensing $c_{200}$--$M_{200}$ relation agrees with dark-matter-only $\Lambda$CDM predictions with no statistical evidence for redshift evolution, while the $T_\mathrm{X}$--$M_{500}$ relation is consistent with self-similar expectations and exhibits a steeper mass trend than XXL DR1 CFHTLenS results, implying a smaller cluster-regime mass scale, a higher gas mass fraction, and a lower hydrostatic mass bias.[^raw]

## Key Claims & Measurements
- **Sample selection and overlap:** 136 spectroscopically confirmed XXL-N systems (83 C1 at $0.044 \le z \le 1.002$ and 53 C2 at $0.031 \le z \le 1.033$) overlap with the HSC footprint within $R_\mathrm{min} = 0.3\,h^{-1}\,\mathrm{Mpc}$ across a $21.4\,\mathrm{deg}^2$ region.[^raw]
- **Stacked NFW mass and concentration (C1+C2, $N_\mathrm{cl} = 136$):** Median $z = 0.30$ ($\langle z \rangle_\mathrm{wl} = 0.25$), median $T_\mathrm{X} = 1.9\,\mathrm{keV}$ ($\langle T_\mathrm{X} \rangle_\mathrm{wl} = 2.0\,\mathrm{keV}$, $N_T = 105$), $c_{200} = 3.5 \pm 0.9$, $M_{200} = (8.7 \pm 0.8) \times 10^{13}\,h^{-1}\,M_\odot$, $\langle M_{200} \rangle_\mathrm{wl} = (8.0 \pm 0.8) \times 10^{13}\,h^{-1}\,M_\odot$, $\langle M_{200} \rangle_\mathrm{g} = (9.8 \pm 0.8) \times 10^{13}\,h^{-1}\,M_\odot$, linear $\mathrm{SNR} = 15.6$, and quadratic $(\mathrm{SNR})_\mathrm{q} = 20.5$.[^raw]
- **Stacked C1 subsample ($N_\mathrm{cl} = 83$, $N_T = 76$):** Median $z = 0.29$, median $T_\mathrm{X} = 2.1\,\mathrm{keV}$, $c_{200} = 3.6 \pm 1.1$, $M_{200} = (9.7 \pm 1.0) \times 10^{13}\,h^{-1}\,M_\odot$, $\mathrm{SNR} = 14.0$, $(\mathrm{SNR})_\mathrm{q} = 18.4$.[^raw]
- **Stacked C2 subsample ($N_\mathrm{cl} = 53$, $N_T = 29$):** Median $z = 0.43$, median $T_\mathrm{X} = 1.7\,\mathrm{keV}$, $c_{200} = 3.4 \pm 1.8$, $M_{200} = (6.4 \pm 1.2) \times 10^{13}\,h^{-1}\,M_\odot$, $\mathrm{SNR} = 7.2$, $(\mathrm{SNR})_\mathrm{q} = 9.5$.[^raw]
- **Mass recovery and systematic bias tests:** Synthetic analytical NFW lens simulations recover the overall mass scale within $3.3\%$ accuracy (smaller than the $\simeq 9\%$ statistical precision at $M_{200} \sim 9 \times 10^{13}\,h^{-1}\,M_\odot$), whereas DM-only BAHAMAS simulations indicate a $\sim -20\%$ mass bias for low-mass groups ($M_\mathrm{true} \lesssim 4 \times 10^{13}\,h^{-1}\,M_\odot$) due to deviations from the projected NFW profile, which remains $\lesssim 1\sigma$ given the $\sim 140\%$ per-cluster and $\gtrsim 20\%$ ensemble statistical uncertainties in that regime.[^raw]
- **Concentration--mass relation:** The $c_{200}$--$M_{200}$ relation at pivot $M_{200} = 10^{14}\,h^{-1}\,M_\odot$ and $z = 0.3$ shows no statistical evidence for redshift evolution, agrees with DM-only $\Lambda$CDM calibrations, and has a $99.7\%$ CL upper limit on lognormal intrinsic scatter $\sigma(\ln c_{200})$ smaller than the $\sim 33\%$ predicted for the full $\Lambda$CDM halo population (likely due in part to X-ray selection bias toward cool-core or relaxed systems).[^raw]
- **Temperature--mass relation and DR1 comparison:** For the 105 clusters with X-ray temperatures ($0.6$--$6.0\,\mathrm{keV}$), the $T_\mathrm{X}$--$M_{500}$ relation (pivoted at $M_{500} = 10^{14}\,M_\odot$, $z = 0.3$) is consistent with self-similar predictions and has a steeper mass trend than XXL DR1 (CFHTLenS), with an overall $\sim 1.5\sigma$ offset; this yields $f_\mathrm{gas,500} = 0.053 \pm 0.015$ at $M_{500} = 5 \times 10^{13}\,M_\odot$ and $z = 0.3$, and hydrostatic mass bias $b_\mathrm{HE} = (9 \pm 17)\%$.[^raw]

## Key Equations & Formalism
- **Critical density and dimensionless Hubble parameter:**
  $$\rho_\mathrm{c}(z) = \frac{3H^2(z)}{8\pi G}, \qquad E(z) = \frac{H(z)}{H_0}$$
  where $H(z)$ is the redshift-dependent Hubble parameter and $M_\Delta$ is the mass enclosed within radius $r_\Delta$ of mean overdensity $\Delta \times \rho_\mathrm{c}(z)$.[^raw]
- **Weak-lensing covariance matrix decomposition:**
  $$C = C^{\mathrm{shape}} + C^{\mathrm{lss}} + C^{\mathrm{int}}$$
  accounting for galaxy shape noise ($C^{\mathrm{shape}}$), uncorrelated large-scale structure ($C^{\mathrm{lss}}$), and intrinsic cluster profile variance ($C^{\mathrm{int}}$) over $R \in [0.3, 3]\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- **NFW central density cusp:**
  $$\rho(r) \propto \frac{1}{r}$$
  characterizing the inner spherically averaged dark matter density profile whose logarithmic slope $d\ln\rho(r)/d\ln r$ steepens continuously toward the outskirts.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\Delta$ | Spherical overdensity mass within $r_\Delta$ | $h^{-1}\,M_\odot$ or $M_\odot$ |
| $c_{200}$ | NFW halo concentration at $\Delta = 200$ | dimensionless |
| $r$ | Three-dimensional cluster-centric radius | $h^{-1}\,\mathrm{Mpc}$ |
| $R$ | Projected cluster-centric transverse distance | comoving $h^{-1}\,\mathrm{Mpc}$ |
| $\Delta\Sigma(R)$ | Weak-lensing excess surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $T_\mathrm{X}$ | Core-included X-ray temperature ($300\,\mathrm{kpc}$ aperture) | $\mathrm{keV}$ |
| $f_{60}$ | X-ray flux | $\mathrm{erg}\,\mathrm{s}^{-1}\,\mathrm{cm}^{-2}$ |
| $\rho_\mathrm{c}(z)$ | Critical density of the universe at redshift $z$ | mass density |
| $E(z)$ | Dimensionless expansion function $H(z)/H_0$ | dimensionless |
| $C$ | Total $\Delta\Sigma$ covariance matrix | $(h\,M_\odot\,\mathrm{pc}^{-2})^2$ |
| $b_\mathrm{HE}$ | X-ray hydrostatic mass bias | dimensionless |
| $f_\mathrm{gas,500}$ | Gas mass fraction within $r_{500}$ | dimensionless |

## Data, Mocks & Tools Used
- [XXL Survey](../entities/xxl.md) — source of the 136 C1+C2 X-ray-selected galaxy groups and clusters from XXL DR2 in the XXL-N field.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — first-year HSC-SSP wide-field $grizy$ optical imaging in the HSC-XMM field for weak-lensing shear measurements.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observations for cluster detection and $300\,\mathrm{kpc}$ aperture spectral temperature measurements.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting in the $0.4$--$11.0\,\mathrm{keV}$ band using APEC v2.0.2 with $Z = 0.3\,Z_\odot$.[^raw]
- [BAHAMAS](../entities/bahamas.md) — dark-matter-only simulations used to test weak-lensing mass bias from deviations from projected NFW profiles.[^raw]

## Entities Mentioned
- [Subaru Telescope](../entities/subaru.md) — 8.2\,m telescope hosting HSC.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — optical wide-field imager and SSP survey.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory for the XXL survey.
- [XXL Survey](../entities/xxl.md) — 50\,deg$^2$ X-ray cluster survey (XXL-N and XXL-S).
- [CFHTLenS](../entities/cfhtlens.md) — weak-lensing shear catalog used in the earlier XXL DR1 mass calibration.
- [BAHAMAS](../entities/bahamas.md) — cosmological simulation suite used for systematic mass-bias tests.
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package.
- [Planck](../entities/planck.md) — referenced for cluster cosmology and SZ cluster catalogs.
- [WMAP](../entities/wmap.md) — WMAP9 fiducial $\sigma_8 = 0.817$ normalization.
- [Pan-STARRS1](../entities/pan-starrs.md) — photometric/astrometric reference in HSC data processing.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — LSST software stack used in HSC processing.

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — stacked and individual cluster $\Delta\Sigma(R)$ profiles over $R \in [0.3, 3]\,h^{-1}\,\mathrm{Mpc}$.
- [NFW Profile](../concepts/nfw-profile.md) — parametric halo density profile used to infer $M_{200}$ and $c_{200}$.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological interpretation of cluster abundance and clustering.
- [Halo Mass Function](../concepts/halo-mass-function.md) — exponential tail sensitivity to cosmological parameters.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — constraint $b_\mathrm{HE} = (9 \pm 17)\%$ from HSC weak-lensing mass calibration.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint X-ray temperature and weak-lensing mass calibration ($T_\mathrm{X}$--$M_{500}$).
- [Bayesian Inference](../concepts/bayesian-inference.md) — Bayesian population modeling of $c$--$M$ and $T_\mathrm{X}$--$M$ scaling relations with selection and calibration marginalization.
- [Covariance Estimation](../concepts/covariance-estimation.md) — combined shape noise, LSS, and intrinsic profile variance covariance matrix.

## Limitations & Caveats
- X-ray selection bias toward cool-core or dynamically relaxed systems likely suppresses the inferred intrinsic scatter $\sigma(\ln c_{200})$ below the $\sim 33\%$ $\Lambda$CDM full-population prediction, though overestimated individual $c_{200}$ errors could also contribute.[^raw]
- Deviations from a projected NFW profile in DM-only BAHAMAS simulations produce a $\sim -20\%$ negative mass bias for low-mass groups ($M_\mathrm{true} \lesssim 4 \times 10^{13}\,h^{-1}\,M_\odot$), though individual uncertainties ($\sim 140\%$) and ensemble uncertainties ($\gtrsim 20\%$) in this regime keep the effect $\lesssim 1\sigma$.[^raw]
- C2 clusters are deeper than C1 systems and suffer $\sim 50\%$ initial contamination prior to a posteriori optical spectroscopic and X-ray/optical cleaning.[^raw]
- X-ray temperatures could not be measured for 31 of the 136 clusters, restricting the $T_\mathrm{X}$--$M_{500}$ analysis to 105 systems.[^raw]

## Key Figures
- `f1.pdf` — Spatial distribution of the 136 spectroscopically confirmed XXL-N C1+C2 groups and clusters in the $21.4\,\mathrm{deg}^2$ HSC-XMM overlap footprint, color-coded by redshift.[^raw]
- `f10.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f11a.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f11b.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f12a.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f12b.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f12c.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f13a.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f13b.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f13c.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f14.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f15a.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f15b.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f16a.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]
- `f16b.pdf` — Additional figure included in raw source archive (caption in truncated middle sections).[^raw]

[^raw]: Umetsu, Keiichi (2020). "Weak-lensing Analysis of X-Ray-selected XXL Galaxy Groups and Clusters with Subaru HSC Data." 2020ApJ...890..148U.
