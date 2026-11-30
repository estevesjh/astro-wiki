---
type: Source
title: "Beyond linear galaxy alignments"
description: "Develops a perturbative expansion for galaxy intrinsic alignments up to second order in density and tidal fields—unifying tidal alignment, tidal torquing, and density weighting—and forecasts cosmological parameter biases for Stage IV weak lensing surveys."
tags: ["weak-lensing", "intrinsic-alignments", "perturbation-theory"]
aliases: ["2019PhRvD.100j3506B", "1708.09247"]
bibcode: "2019PhRvD.100j3506B"
arxiv: "1708.09247"
doi: "10.1103/PhysRevD.100.103506"
year: 2019
first_author: "Blazek, Jonathan A."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:16:26Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019PhRvD.100j3506B"
sources:
  - id: "raw"
    resource: "../../raw/2019PhRvD.100j3506B"
    title: "Beyond linear galaxy alignments"
    author: "human:blazek"
    last_modified: "2019-01-01T00:00:00Z"
---

# Blazek (2019): Beyond linear galaxy alignments

## Summary
Blazek et al. (2019) formulate a perturbative expansion for galaxy intrinsic alignments (IA) analogous to perturbative galaxy biasing, constructing all symmetric, traceless tensor contributions up to second order in the matter density and tidal fields.[^raw] The model simultaneously captures linear tidal alignment (relevant for pressure-supported galaxies), quadratic tidal torquing (relevant for rotation-supported galaxies), density-weighted alignment ($\delta s_{ij}$), and their cross-correlations, as well as a velocity-shear term ($t_{ij}$) that enters at second order in Eulerian perturbation theory.[^raw] Because each operator carries an effective amplitude that absorbs small-scale physics through renormalization, the framework serves both as an astrophysical model and as an effective field theory description of IA on large scales.[^raw]

The authors project the 3D intrinsic shape tensor onto the sky in the flat-sky approximation, decompose it into $E$- and $B$-mode components, and compute two-point intrinsic-intrinsic (II) and gravitational-intrinsic (GI) power spectra at one-loop order, providing a public implementation in the `FAST-PT` code.[^raw] Using idealized cosmic shear forecasts for a Stage IV LSST-like survey, they demonstrate that neglecting quadratic and cross-correlation IA terms—by fitting with the standard nonlinear alignment (NLA) model—induces severe biases in inferred dark energy and cosmological parameters, even when allowing a free power-law redshift evolution in NLA.[^raw]

## Key Claims & Measurements
- For fiducial IA parameter amplitudes ($A_1 = A_2 = 1$), quadratic alignment and linear-quadratic cross terms can contribute order-unity corrections to the total IA signal at $k \sim 0.1\,h^{-1}\mathrm{Mpc}$ (depending on the source redshift distribution).[^raw]
- In an idealized LSST-like 5-bin cosmic shear forecast over $100 < \ell < 1000$ with photo-$z$ scatter $\sigma(z) = 0.05(1+z)$ and shape-noise marginalization, the baseline no-IA case yields $w(a_{\mathrm{piv}}) = -1.01 \pm 0.06$ (68% credible interval) at pivot scale factor $a_{\mathrm{piv}} = 0.75$ ($z = 0.33$, true value $-1$).[^raw]
- When a data vector contaminated with the full IA model ($A_1 = A_2 = 1$) is fit using the standard NLA model ($-5 < A_1 < 5$), the inferred dark energy equation of state is heavily biased to $w(a_{\mathrm{piv}}) = -2.13 \pm 0.13$.[^raw]
- Extending NLA with a power-law redshift dependence $A_1(z) = (1+z)^\alpha A_1(0)$ reduces the bias to $w(a_{\mathrm{piv}}) = -1.13 \pm 0.13$, leaving a systematic offset roughly equal to the statistical uncertainty.[^raw]
- Fitting the contaminated data vector with the full perturbative IA model (marginalizing over $-5 < A_1, A_2 < 5$) recovers unbiased constraints with $w(a_{\mathrm{piv}}) = -1.03 \pm 0.08$, increasing the uncertainty on $w(a_{\mathrm{piv}})$ by $2\%$ relative to the case without IA marginalization.[^raw]
- Applying this model to [DES Year 1](../entities/des-y1.md) cosmic shear data (via Troxel et al.) yielded indications of non-zero $C_1$ and $C_2$ at the $82\%$ and $84\%$ confidence levels, respectively.[^raw]
- Nonlinear IA correlations generate $k \to 0$ contributions that decouple the effective shape-noise term from the zero-lag ellipticity variance, motivating marginalization over a free constant shape-noise parameter per redshift bin pair in Fourier-space analyses.[^raw]

## Key Equations & Formalism
- Perturbative expansion of the 3D intrinsic shape tensor to second order in density and tidal fields:
  $$\gamma^I_{ij}(\mathbf{x}) = C_1 s_{ij} + C_2 \left(s_{ik} s_{kj} - \frac{1}{3} \delta_{ij} s^2\right) + C_{1\delta} \left( \delta s_{ij} \right) + C_{t} t_{ij} + \cdots$$
  where $s_{ij} = \hat{S}_{ij}[\delta]$ is the normalized tidal tensor, $\delta$ is the matter overdensity, $t_{ij} = \hat{S}_{ij}[\theta - \delta]$ is the velocity-shear tensor, and $C_1, C_2, C_{1\delta}, C_t$ are effective IA amplitude parameters.[^raw]
- Fourier-space projection into $E$- and $B$-mode shape components in the flat-sky approximation:
  $$\gamma_{(E,B)} (\mathbf{k}) = C_1 f_{(E,B)}(\hat{k}) \delta(k) + C_{1\delta} \int \frac{d^3\mathbf{k}_1}{(2\pi)^3} f_{(E,B)}(\hat{k}_1) \delta(k_1) \delta(k_2) + C_2 \int \frac{d^3\mathbf{k}_1}{(2\pi)^3} h_{(E,B)}(\hat{k}_1,\hat{k}_2) \delta(k_1) \delta(k_2) + \cdots$$
  where $\mathbf{k}_1 + \mathbf{k}_2 = \mathbf{k}$, and $f_{(E,B)}$ and $h_{(E,B)}$ are angular projection operators.[^raw]
- Total observed two-point shear power spectrum between tomographic source bins $i$ and $j$:
  $$P_{ij}^{\rm obs} = P_{ij}^{\rm GG} + P_{ij}^{\rm GI} + P_{ij}^{\rm IG} + P_{ij}^{\rm II}$$
  combining gravitational lensing (GG), gravitational-intrinsic (GI/IG), and intrinsic-intrinsic (II) contributions.[^raw]
- Two-parameter dark energy equation of state used in the LSST-like forecast:
  $$w(a) = w_0 + w_a(1-a)$$
  where $a$ is the cosmological scale factor normalized to unity today.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma^I_{ij}$ | 3D intrinsic galaxy shape / shear tensor | dimensionless, traceless symmetric |
| $\gamma_E, \gamma_B$ | Projected $E$- and $B$-mode intrinsic shape components | dimensionless, Fourier space |
| $s_{ij}$ | Normalized tidal tensor, $(\hat{k}_i\hat{k}_j - \frac{1}{3}\delta_{ij})\delta(\mathbf{k})$ | dimensionless |
| $t_{ij}$ | Velocity-shear tensor, $\hat{S}_{ij}[\theta - \delta]$ | dimensionless |
| $\delta, \theta$ | Matter overdensity and velocity divergence fields | dimensionless |
| $C_1, C_2, C_{1\delta}, C_t$ | Effective IA expansion amplitudes | dimensionless |
| $A_1, A_2$ | Normalized linear and quadratic IA amplitudes in forecasts | dimensionless |
| $P_{ij}^{\rm GG}, P_{ij}^{\rm GI}, P_{ij}^{\rm II}$ | Lensing, gravitational-intrinsic, and intrinsic-intrinsic power spectra | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $C_\ell$ | Angular shear power spectrum | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters | dimensionless |
| $a_{\mathrm{piv}}$ | Pivot scale factor where $w(a)$ is best constrained | dimensionless ($a_{\mathrm{piv}} = 0.75$) |

## Data, Mocks & Tools Used
- **FAST-PT** (`entities/fast-pt`, candidate) — Public perturbation-theory code in which the perturbative IA model is implemented for fast evaluation of one-loop power spectra.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Modeled as an idealized Stage IV photometric weak lensing survey (5 tomographic bins, $100 < \ell < 1000$) for cosmological parameter bias forecasts.[^raw]
- [DES Year 1](../entities/des-y1.md) — Cited as the first cosmic shear dataset to apply this perturbative IA model.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Current-generation photometric weak lensing survey referenced for IA modeling context.[^raw]
- [DES Year 1](../entities/des-y1.md) — Cosmic shear analysis applying this model and finding hints of non-zero $C_1$ and $C_2$.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Photometric weak lensing survey using NLA-based IA models in prior analyses.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Deep photometric weak lensing survey listed among current experiments requiring IA mitigation.[^raw]
- [Euclid Mission](../entities/euclid.md) — Stage IV weak lensing survey requiring accurate IA modeling.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV survey used as the baseline for the cosmic shear forecast.[^raw]
- [WFIRST](../entities/wfirst.md) — Future space-based weak lensing survey noted in the introduction.[^raw]
- **FAST-PT** (`entities/fast-pt`, candidate) — Software package hosting the public implementation of the IA model.[^raw]

## Concepts Covered
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Core subject of the paper, modeled perturbatively to second order in density and tidal fields.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary two-point weak lensing observable impacted by GG, GI, and II IA terms.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Perturbative bias expansion used as the theoretical template for the IA expansion and renormalization.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Probe affected by the $gI$ (galaxy density–intrinsic shape) cross-correlation.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmological sector whose constraints are biased when quadratic IA terms are neglected.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameterized via $(w_0, w_a)$ and evaluated at $w(a_{\mathrm{piv}})$ in the LSST-like forecast.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Modeled with Gaussian scatter $\sigma(z) = 0.05(1+z)$ to construct tomographic bins.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Uses a Gaussian covariance approximation with analytical marginalization over free additive shape-noise terms.[^raw]

## Limitations & Caveats
- The velocity-shear tensor $t_{ij}$ is omitted from the explicit two-point calculations (deferred to separate work), meaning the computed correlations are not formally equivalent between Eulerian and Lagrangian treatments.[^raw]
- Third-order contributions to the intrinsic shape field (e.g., $C_{2\delta}$ and other cubic operators) are not included, so the two-point correlations are not formally complete at one-loop order $\mathcal{O}(P_{\mathrm{lin}}^2)$.[^raw]
- Shape projection is performed in the flat-sky approximation and assumes measured 2D shapes correspond linearly to projected 3D shapes, neglecting nonlinearities in shape measurement estimators.[^raw]
- The LSST-like forecast uses a Gaussian covariance without survey-geometry or super-sample covariance effects and omits other systematic nuisance parameters (e.g., photo-$z$ uncertainties), serving as an idealized demonstration rather than a full survey forecast.[^raw]

## Key Figures
- `corner_lmax1000.pdf` — Forecasted 68% and 95% credible contours on cosmological ($\Omega_m, \sigma_8, w_0, w_a$) and IA parameters for an idealized LSST-like survey ($\ell_{\max} = 1000$), comparing no-IA, NLA, redshift-evolving NLA, and full perturbative IA models.[^raw]
- `cls_all.pdf` — Extracted figure in raw directory (angular power spectra; details not shown in provided excerpt).[^raw]
- `pk.pdf` — Extracted figure in raw directory (3D power spectra; details not shown in provided excerpt).[^raw]

[^raw]: Blazek, Jonathan A. (2019). "Beyond linear galaxy alignments." 2019PhRvD.100j3506B.
