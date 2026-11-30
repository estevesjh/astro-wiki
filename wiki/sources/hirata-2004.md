---
type: Source
title: "Intrinsic alignment-lensing interference as a contaminant of cosmic shear"
description: "Demonstrates that correlations between intrinsic galaxy alignments and the local tidal field induce a gravitational-intrinsic (GI) interference term that can dominate cosmic shear contamination even across widely separated redshift bins."
tags: ["weak-lensing", "intrinsic-alignments", "cosmic-shear"]
aliases: ["2004PhRvD..70f3526H", "astro-ph/0406275"]
bibcode: "2004PhRvD..70f3526H"
arxiv: "astro-ph/0406275"
doi: "10.48550/arXiv.astro-ph/0406275"
year: 2004
first_author: "Hirata, Christopher M."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004PhRvD..70f3526H"
sources:
  - id: "raw"
    resource: "../../raw/2004PhRvD..70f3526H"
    title: "Intrinsic alignment-lensing interference as a contaminant of cosmic shear"
    author: "human:hirata"
    last_modified: "2004-01-01T00:00:00Z"
---

# Hirata (2004): Intrinsic alignment-lensing interference as a contaminant of cosmic shear

## Summary

Cosmic shear surveys have traditionally assumed that intrinsic galaxy ellipticities and gravitational lensing shear are statistically independent, so that intrinsic-intrinsic ($II$) alignment correlations can be removed by cross-correlating galaxies in distinct redshift slices.[^raw] This paper demonstrates that if galaxy shapes correlate with the large-scale tidal quadrupole field in which they form, the intrinsic shear of a foreground galaxy correlates with the gravitational lensing shear acting on a more distant background galaxy, producing a nonzero gravitational-intrinsic ($GI$) interference term.[^raw] Unlike the $II$ signal, this $GI$ contamination persists—and can even be enhanced—when pairs at similar redshifts are rejected, and it also affects cross-correlations between galaxy cosmic shear and [CMB Lensing](../concepts/cmb-lensing.md).[^raw]

The authors derive the Limber-approximated $E$- and $B$-mode shear cross-spectra and evaluate the $GI$ contamination under two analytic models: a linear alignment model (motivated by elliptical galaxies) and a quadratic tidal-torque model (motivated by spiral galaxies).[^raw] In the linear alignment model, the $GI$ term is purely $E$-mode, cannot be diagnosed via $B$-mode null tests, and suppresses the cosmic shear power spectrum when galaxies align along the tidal stretching axis ($C_1 > 0$).[^raw] To mitigate this systematic, the paper proposes two strategies: constraining the density-intrinsic shear cross-spectrum $P_{\delta,\tilde\gamma^I}(k)$ directly from low-redshift galaxy surveys, and geometrically projecting out the known redshift scaling of the $GI$ signal in narrow tomographic bins.[^raw]

## Key Claims & Measurements

- In the linear alignment model normalized to claimed intrinsic alignment detections, the $GI$ interference term can exceed the $II$ term by $>1$ order of magnitude and the intrinsic-alignment-induced $B$-mode power spectrum by $>2$ orders of magnitude.[^raw]
- For a single broad redshift bin under the linear alignment model, $GI$ interference suppresses the lensing $E$-mode power spectrum by $\sim 10\%$ at source redshift $z_s = 1$ and by $\sim 30\%$ at $z_s = 0.5$.[^raw]
- In the linear alignment model, the tidal quadrupole field is a pure $E$-mode, so $P_{\tilde\gamma^I}^{BB}(k)$ contains no $\mathcal{O}(P_\delta^{\rm lin})$ contribution; $B$-modes are generated only through modulation by galaxy clustering ($1 + \delta_g$).[^raw]
- In the simplest quadratic alignment model with a Gaussian density field, the lowest-order $GI$ cross-spectrum vanishes ($P_{\delta,\tilde\gamma^I}(k) = 0$) because third-order statistics in $\delta$ vanish, though non-Gaussianity from nonlinear evolution and higher-order terms can generate nonzero $GI$, and the model predicts a nonzero $GGI$ bispectrum ($B_{\delta,\delta,\tilde\gamma^I}$).[^raw]
- Numerical calculations adopt a flat $\Lambda$CDM cosmology ($n_s = 1$, $\sigma_8 = 0.966$, $\Omega_b = 0.0475$, $\Omega_m = 0.293$, $H_0 = 70.8~\mathrm{km\,s^{-1}\,Mpc^{-1}}$) with linear galaxy bias $b_g = 1$ and a Fourier cutoff $k_{\rm cutoff} = 1\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- Existing low-redshift galaxy-intrinsic shear correlation measurements cover $0.02\text{--}1\,h^{-1}\,\mathrm{Mpc}$ scales; extending them to linear scales in wide-angle shallow surveys such as [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) can directly constrain $P_{\delta,\tilde\gamma^I}(k, z \ll 1)$.[^raw]

## Key Equations & Formalism

- **Decomposition of the tomographic $E$-mode shear cross-spectrum** between redshift slices $\alpha$ and $\beta$:
  $$C^{EE}_\ell(\alpha\beta) = C^{EE,GG}_\ell(\alpha\beta) + C^{EE,II}_\ell(\alpha\beta) + C^{EE,GI}_\ell(\alpha\beta)$$
  where $GG$ is the pure gravitational lensing signal, $II$ is the intrinsic alignment autopower, and $GI$ is the gravitational-intrinsic interference term.[^raw]

- **Limber integral for the $GI$ interference cross-spectrum**:
  $$C^{EE,GI}_\ell(\alpha\beta) = \int_0^\infty \frac{W_\alpha(\chi) f_\beta(\chi) + W_\beta(\chi) f_\alpha(\chi)}{\sin_K^2\chi} P_{\delta,\tilde\gamma^I}\left(\frac{\ell}{\sin_K\chi}\right) d\chi$$
  where $W_\alpha(\chi)$ is the integrated lensing window function, $f_\alpha(\chi)$ is the comoving distance distribution of slice $\alpha$, $\sin_K\chi$ is the comoving angular diameter distance factor for curvature $K$, and $P_{\delta,\tilde\gamma^I}$ is the 3D density-weighted intrinsic shear cross-spectrum.[^raw]

- **Linear alignment model** for the intrinsic shear $\gamma^I$:
  $$\gamma^I = -\frac{C_1}{4\pi G}(\nabla_x^2-\nabla_y^2, 2\nabla_x\nabla_y)\mathcal{S}[\Psi_P]$$
  where $\Psi_P$ is the Newtonian potential at galaxy formation, $\mathcal{S}$ is a galactic-scale smoothing filter, $\nabla$ denotes comoving derivatives, and $C_1$ is a normalization constant ($C_1 > 0$ for alignment along the tidal stretching axis).[^raw]

- **Density-intrinsic shear cross-spectrum** in the linear alignment model:
  $$P_{\delta,\tilde\gamma^I}(k) = -\frac{C_1\bar\rho}{\bar D}a^2 P_\delta^{\rm lin}(k)$$
  where $\bar\rho(z)$ is the mean matter density, $\bar D(z) \propto (1+z)D(z)$ is the rescaled growth factor normalized to unity during matter domination, $a$ is the scale factor, and $P_\delta^{\rm lin}(k)$ is the linear matter power spectrum.[^raw]

- **Redshift scaling of the $GI$ tomographic signal** for $z_\alpha < z_\beta$ (with narrow foreground slice $z_\alpha$):
  $$C_\ell^{EE,GI}(z_\alpha,\beta) \propto \int \frac{D_A(z_\alpha,z)}{D_A(0,z)}[1+\zeta(z)] \left(\frac{dn}{dz}\right)_\beta dz$$
  where $D_A$ is the comoving angular diameter distance, $\zeta(z)$ is the redshift-dependent shear calibration error, and $(dn/dz)_\beta$ is the redshift distribution of slice $\beta$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma^G_i, \gamma^I_i$ | Gravitational and intrinsic shear of galaxy $i$ | dimensionless |
| $\tilde\gamma^I$ | Density-weighted intrinsic shear, $(1+\delta_g)\gamma^I$ | dimensionless |
| $\delta, \delta_g$ | Matter and galaxy fractional overdensity | dimensionless |
| $\chi$ | Comoving radial distance | $\mathrm{Mpc}$ (or $h^{-1}\,\mathrm{Mpc}$) |
| $W(\chi,\chi_i), W_\alpha(\chi)$ | Lensing window function (single source and slice-integrated) | $\mathrm{Mpc}^{-1}$ |
| $f_\alpha(\chi)$ | Comoving distance distribution of galaxies in slice $\alpha$ | $\mathrm{Mpc}^{-1}$ |
| $C_\ell^{EE,GG}, C_\ell^{EE,II}, C_\ell^{EE,GI}$ | $E$-mode shear power spectra ($GG$, $II$, and $GI$ components) | dimensionless |
| $P_{\delta,\tilde\gamma^I}(k)$ | 3D cross-power spectrum of matter density and $\tilde\gamma^I$ | $(\mathrm{Mpc}/h)^3$ |
| $\Psi_P$ | Newtonian gravitational potential at galaxy formation | $(\mathrm{km\,s^{-1}})^2$ / dimensionless ($c=1$) |
| $C_1$ | Linear alignment normalization constant | $G\,\mathrm{Mpc}^2\,M_\odot^{-1}$ |
| $\bar D(z)$ | Rescaled linear growth factor, $\propto (1+z)D(z)$ | dimensionless (unity in matter era) |
| $b_g$ | Linear galaxy bias | dimensionless |
| $D_A(z_1,z_2)$ | Comoving angular diameter distance between $z_1$ and $z_2$ | $\mathrm{Mpc}$ |
| $\zeta(z)$ | Multiplicative shear calibration error at redshift $z$ | dimensionless |

## Data, Mocks & Tools Used

- No observational datasets or $N$-body simulations were directly analyzed; the paper presents analytic and numerical power-spectrum calculations using a flat $\Lambda$CDM transfer function and nonlinear matter power spectrum correction.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited as a wide-angle, shallow survey suitable for measuring $P_{\delta,\tilde\gamma^I}(k, z \ll 1)$ using lensing shear estimators.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Mentioned as an upcoming percent-level cosmic shear survey.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Mentioned as a future precision cosmic shear survey potentially vulnerable to $GI$ contamination.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Mentioned as a future precision weak-lensing survey potentially affected by $GI$ contamination.[^raw]
- **SNAP** (`entities/snap`, candidate) — Mentioned as a proposed space-based weak-lensing survey aiming for percent-level precision.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological observable analyzed for $GG$, $II$, and $GI$ power-spectrum and bispectrum contributions.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Core physical systematic modeled via linear and quadratic tidal-alignment prescriptions.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Noted as also suffering from $GI$ contamination when cross-correlated with galaxy cosmic shear.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Required for tomographic redshift slicing and geometric de-projection of the $GI$ signal.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Target cosmological parameter alongside $\sigma_8$ and neutrino mass for cosmic shear surveys.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Enters via density weighting $(1 + \delta_g)$ of the intrinsic shear field and linear-scale tracer interpretation.[^raw]
- [Halo Model](../concepts/halo-model.md) — Discussed as a potential framework for predicting intrinsic alignments if supplemented with a galaxy-alignment prescription.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Noted among observational shear systematics (seeing, optical distortions, selection, and noise-rectification biases).[^raw]

## Limitations & Caveats

- Both the linear and quadratic alignment models are "toy" models whose theoretical motivation breaks down on highly nonlinear scales and which lack strong observational calibration.[^raw]
- $N$-body dark matter halo alignments are not definitive predictors of galaxy alignments because of potential misalignment between dark matter halos and the galaxies they host.[^raw]
- The geometric $GI$ de-projection method removes cosmological information and places stringent requirements on photometric redshift accuracy so that the effective redshift $z_\alpha$ for intrinsic alignments matches that for cosmography.[^raw]
- In the bispectrum, every tomographic triplet $z_\alpha \le z_\beta \le z_\gamma$ is potentially contaminated by $GGI$, $GII$, or $III$, and even the simplest quadratic alignment model predicts a nonzero $GGI$ bispectrum.[^raw]

## Key Figures

- `figshear.eps` — Schematic illustrating how density fluctuations in a nearby plane induce a tidal field that aligns foreground galaxies along the stretching axis while tangentially shearing background galaxies, producing an anti-correlation ($C_\ell^{EE,GI} < 0$).[^raw]
- `broad.eps` — Shows the $GI$ contamination relative to the $GG$ and $B$-mode signals for a broad redshift distribution (panel c cited as an example where $|\Delta C_\ell^{EE}|$ exceeds $C_\ell^{BB}$ by $>2$ orders of magnitude).[^raw]
- `dgr.eps` — Included in the raw manuscript figures.[^raw]

[^raw]: Hirata, Christopher M. (2004). "Intrinsic alignment-lensing interference as a contaminant of cosmic shear." 2004PhRvD..70f3526H.
