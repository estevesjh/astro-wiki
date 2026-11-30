---
type: Source
title: "Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses"
description: "Quantifies how optical cluster selection and richness estimation preferentially select prolate haloes aligned along the line of sight, biasing stacked weak-lensing mass estimates high by 3-6 per cent."
tags: ["cluster-cosmology", "optical-selection-bias", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["Dietrich2014", "2014MNRAS.443.1713D", "1405.2923"]
bibcode: "2014MNRAS.443.1713D"
arxiv: "1405.2923"
doi: "10.48550/arXiv.1405.2923"
year: 2014
first_author: "Dietrich, Jörg P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:08Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.443.1713D"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.443.1713D"
    title: "Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses"
    author: "human:dietrich"
    last_modified: "2014-01-01T00:00:00Z"
---

# Dietrich (2014): Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses

## Summary

Stacked weak-lensing analyses typically infer cluster masses by inverting or fitting projected shear profiles under the assumption that averaging over many clusters yields a spherically symmetric halo profile.[^raw] Using both analytic derivations for elliptical NFW haloes and mock galaxy catalogues populated via the ADDGALS algorithm on an $N$-body lightcone, this paper tests whether optical cluster selection and richness estimation preserve spherical symmetry in stacked clusters.[^raw] Four different optical cluster finders—including [redMaPPer](../entities/redmapper.md)—are run on the mock catalogues, and their detections are assigned optical richnesses using the $\lambda$ richness estimator.[^raw]

The study demonstrates that optical cluster finders preferentially detect prolate haloes whose major axes are aligned along the line of sight (LOS) because they appear more compact and higher contrast against the foreground and background galaxy populations.[^raw] When bijectively matched clusters are binned by estimated optical richness $\lambda$, the resulting cluster stacks are elongated along the LOS with an axis ratio of $q \sim 1.1$.[^raw] Analytically, the projected surface mass density of an elliptical profile aligned along the LOS is exactly degenerate with a rescaled spherical profile, meaning weak lensing alone cannot measure or break this orientation bias.[^raw]

For $q \sim 1.1$, assuming spherical symmetry in stacked weak-lensing mass estimates leads to an overestimation of true spherical overdensity cluster masses by $3\text{--}6\text{ per cent}$, depending on halo concentration.[^raw] While this systematic is subdominant to statistical uncertainties in earlier SDSS maxBCG cosmology constraints, it becomes a significant bias for large surveys such as the [Dark Energy Survey (DES)](../entities/des.md) if not calibrated with simulations or modeled simultaneously, and it also contributes partially to the observed discrepancy between predicted and observed Sunyaev-Zel'dovich signals in optically selected clusters.[^raw]

## Key Claims & Measurements

- **Stacked halo elongation:** Binning optically selected, halo-matched clusters by $\lambda$ richness produces stacked structures elongated along the line of sight with major-to-minor axis ratio $q \sim 1.1$.[^raw]
- **Weak-lensing mass overestimation:** An axis ratio of $q \sim 1.1$ causes stacked weak-lensing analyses assuming spherical symmetry to overestimate true spherical overdensity masses by $3\text{--}6\text{ per cent}$, depending on the NFW concentration parameter.[^raw]
- **Analytical projection degeneracy:** The surface mass density of a biaxial elliptical halo aligned along the LOS satisfies $\Sigma^\mathrm{ell}(r) = \Sigma^\mathrm{sph}(qr)$, making an elliptical NFW profile exactly degenerate with a spherical NFW profile of different mass and concentration in weak-lensing data alone.[^raw]
- **Mass definition agreement:** The spherical overdensity mass $M_{200}^\mathrm{SO}$ and the triaxial ellipsoid mass $M_{200}^\mathrm{CK}$ (Corless & King 2007) agree within $1\%\text{--}2\%$ across a wide range of realistic axis ratios, though the paper does not reproduce the $\sim 30\%$ difference reported in the Corless & King (2007) appendix for shell-fitted spherical NFW profiles.[^raw]
- **Cosmological parameter impact:** Under a $6\text{ per cent}$ mass calibration bias, the cluster abundance parameter $s_8 = \sigma_8(\Omega_\mathrm{m}/0.25)^\eta$ ($\eta \approx 0.4\text{--}0.5$) shifts by $+0.016$, which is a factor of two smaller than the statistical uncertainty of Rozo et al. (2010) ($\beta = 1.016 \pm 0.060$), but would dominate over statistical errors in [Dark Energy Survey (DES)](../entities/des.md) forecasts ($\sim 100\,000$ clusters out to $z \sim 1$).[^raw]
- **SZ scaling relation tension:** A $3\text{--}6\text{ per cent}$ upward bias in weak-lensing mass calibration pushes predicted $Y_\mathrm{SZ}$ values higher at fixed richness, contributing partially—though not fully—to the mismatch between early [Planck Collaboration](../entities/planck.md) $Y_\mathrm{SZ}$ measurements and optical scaling relation predictions.[^raw]

## Key Equations & Formalism

- **Biaxial elliptical radius** (parametrizing azimuthal symmetry around the LOS $z$-axis):
  $$\xi^2 = q^2 r^2 + z^2\;, \quad q > 0$$
  where $r$ is the projected radius in the plane of the sky, $z$ is the LOS coordinate, and $q$ is the ratio of the LOS axis to the transverse axes ($q > 1$ for prolate haloes along the LOS, $q < 1$ for oblate haloes).[^raw]

- **Elliptical overdensity mass**:
  $$M_{200}^\mathrm{ell} = \frac{800\pi}{3} q^{-2} \xi_{200}^3 \rho_\mathrm{crit}$$
  where $\xi_{200}$ is the elliptical radius enclosing an average density of $200\rho_\mathrm{crit}$.[^raw]

- **Abel spherical inversion and projection degeneracy**:
  $$\rho^\mathrm{inv}(r) = \frac{1}{\pi} \int_r^\infty \frac{-\Sigma^\prime(R)}{\sqrt{R^2 - r^2}}\,\mathrm{d}R\;, \qquad \Sigma^\mathrm{ell}(r) = \Sigma^\mathrm{sph}(qr)$$
  showing that Abel inversion of a LOS-aligned elliptical generalized NFW profile yields a rescaled spherical profile $\rho_\mathrm{gNFW}^\mathrm{inv}(r; q, r_\mathrm{s}) = q\,\rho_\mathrm{gNFW}(r; r_\mathrm{s}/q)$, which is indistinguishable from a spherical halo in weak lensing alone.[^raw]

- **Linearized cosmological $s_8$ bias**:
  $$s_8 = s_{8,0} + 0.024 \frac{\Delta \ln M_{200}}{0.09}$$
  where $s_8 = \sigma_8 (\Omega_\mathrm{m}/0.25)^\eta$ with $\eta \approx 0.4\text{--}0.5$, calibrated from Vikhlinin et al. (2009).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $q$ | Ratio of LOS ellipsoid axis to transverse axes | dimensionless ($q > 1$ prolate along LOS) |
| $\xi$ | Biaxial elliptical radial coordinate ($\xi^2 = q^2r^2 + z^2$) | $\mathrm{Mpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $M_{200}^\mathrm{SO}$ | Spherical overdensity mass within $R_{200}$ ($200\rho_\mathrm{crit}$) | $M_\odot$ |
| $M_{200}^\mathrm{ell}$ | Elliptical overdensity mass within $\xi_{200}$ | $M_\odot$ |
| $M_{200}^\mathrm{CK}$ | Triaxial overdensity mass in Corless & King (2007) convention | $M_\odot$ |
| $\Sigma(r)$ | Projected surface mass density | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $\rho^\mathrm{inv}(r)$ | 3D mass density recovered via Abel inversion | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $r_\mathrm{s}$ | Generalized NFW scale radius | $\mathrm{Mpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $\lambda$ | Optical cluster richness estimator (Rykoff et al. 2012) | dimensionless |
| $N_{200}$ | Optical richness estimator used in maxBCG | dimensionless |
| $s_8$ | Cluster abundance amplitude $\sigma_8(\Omega_\mathrm{m}/0.25)^\eta$ | dimensionless |
| $Y_\mathrm{SZ}$ | Integrated Sunyaev-Zel'dovich Compton-$y$ signal | $\mathrm{Mpc}^2$ or $\mathrm{arcmin}^2$ |
| $H_0$ | Hubble constant (fixed to $70\,\mathrm{km\,s}^{-1}\,\mathrm{Mpc}^{-1}$) | $\mathrm{km\,s}^{-1}\,\mathrm{Mpc}^{-1}$ |

## Data, Mocks & Tools Used

- **ADDGALS** (`entities/addgals`, candidate) — Populated dark matter lightcone particles with synthetic multiband galaxies reproducing observed luminosities, colours, and clustering.[^raw]
- **LasDamas Carmen Simulation** (`entities/lasdamas-carmen`, candidate) — $1\text{ Gpc}/h$ flat $\Lambda$CDM $N$-body simulation ($\Omega_\mathrm{m} = 0.25$, $\sigma_8 = 0.8$) used to construct a $220\text{ sq deg}$ lightcone out to $z = 1.33$ ($\sim 21\text{ million}$ galaxies out to $z = 1.35$ with DES $grizY$ noise).[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Phase-space halo finder used to identify dark matter haloes in the simulation.[^raw]
- [redMaPPer](../entities/redmapper.md) — Photometric red-sequence cluster finder run alongside three other optical cluster finders on the mock catalogues.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR5 spectroscopic galaxies and luminosity functions used as the training set for ADDGALS colour and SED assignment.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target survey depth ($5\sigma$ limits $\{26.0, 25.5, 24.8, 24.3, 22.5\}\text{ mag}$ in $grizY$) used for mock photometry and cosmological impact assessment.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Survey whose mock photometry and cosmological forecast sensitivity are evaluated.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of spectroscopic training galaxies and prior maxBCG cluster cosmology comparisons.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence photometric cluster finder tested on the mock catalogues.[^raw]
- [maxBCG](../entities/maxbcg.md) — Earlier optical cluster finder referenced in SDSS weak-lensing and Planck SZ comparisons.[^raw]
- [Planck Collaboration](../entities/planck.md) — Early SZ measurements compared against optically predicted $Y_\mathrm{SZ}$ scaling relations.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster follow-up observations noted in the context of DES mass calibration.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Observed similar SZ–optical richness discrepancies.[^raw]
- **ADDGALS** (`entities/addgals`, candidate) — Mock galaxy assignment algorithm.[^raw]
- **LasDamas Carmen Simulation** (`entities/lasdamas-carmen`, candidate) — Underlying $N$-body simulation.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Halo finder applied to the simulation.[^raw]

## Concepts Covered

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Core focus: preferential selection of LOS-aligned prolate haloes by optical cluster finders and richness estimators.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked weak-lensing mass estimation and the analytical degeneracy of projected density profiles under LOS elongation.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Richness estimation ($\lambda$ and $N_{200}$) and how binning by richness induces orientation bias.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Correlated scatter between weak-lensing mass and optical richness induced by orientation bias.[^raw]
- [Miscentering](../concepts/miscentering.md) — Excluded by restricting stacks to bijectively matched clusters to avoid LOS and sky-plane centring offsets.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — False positives and superpositions of multiple haloes along the LOS in unmatched cluster samples.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Spherical overdensity mass convention of Tinker et al. (2008) used to frame mass calibration bias.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Propagation of weak-lensing mass biases into $s_8$, $\Omega_\mathrm{m}$, and $\sigma_8$ constraints.[^raw]

## Limitations & Caveats

- **Bijective halo matching only:** The main analysis restricts stacks to clusters uniquely matched to single dark matter haloes to isolate orientation bias from [Miscentering](../concepts/miscentering.md) and false positives; stacking all clusters including unmatched superpositions yields slightly higher $q$ values that cannot be directly converted to lensing mass bias due to LOS miscentring in the 3D inertia tensor calculation.[^raw]
- **Larger intrinsic scatter in mocks:** The mock catalogues exhibit larger intrinsic scatter in the mass–richness relation than expected in the real Universe, meaning the measured $q \sim 1.1$ acts as an upper limit for uniquely matched haloes.[^raw]
- **Single richness estimator tested:** Only the $\lambda$ richness estimator (Rykoff et al. 2012) was tested on the mock detections, so exact quantitative biases for other estimators (such as $N_{200}$) are not directly measured.[^raw]
- **Approximate cosmology propagation:** The $s_8$ shift is estimated via a linear approximation around Rozo et al. (2010) rather than re-running a full MCMC with correlated scatter between mass and richness.[^raw]

## Key Figures

- `ck2nfw.pdf` — Conversion between the Corless & King (2007) triaxial mass definition and spherical overdensity mass $M_{200}^\mathrm{SO}$ across axis ratios $q$ and NFW concentrations, alongside a spherical NFW fit to spherical shells.[^raw]
- `mratio.pdf` — Ratio of best-fitting spherical NFW $M_{200}$ to true spherical overdensity mass of an elliptical NFW halo as a function of axis ratio $q$ and concentration.[^raw]
- `ell_lambda.pdf` — Figure in the raw paper directory (middle section truncated in provided text).[^raw]
- `ell_m200.pdf` — Figure in the raw paper directory (middle section truncated in provided text).[^raw]
- `section_both.pdf` — Figure in the raw paper directory (middle section truncated in provided text).[^raw]

[^raw]: Dietrich, Jörg P. (2014). "Orientation bias of optically selected galaxy clusters and its impact on stacked weak-lensing analyses." 2014MNRAS.443.1713D.
