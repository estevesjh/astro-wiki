---
type: Source
title: "Large-scale galaxy bias"
description: "Comprehensive review of perturbative galaxy bias on quasi-linear scales, connecting local gravitational observables, peak-background split, halo models, and beyond-LCDM extensions to observed large-scale structure."
tags: ["large-scale-structure", "galaxy-bias", "perturbation-theory"]
aliases: ["2018PhR...733....1D", "1611.09787"]
bibcode: "2018PhR...733....1D"
arxiv: "1611.09787"
doi: "10.48550/arXiv.1611.09787"
year: 2018
first_author: "Desjacques, Vincent"
journal: "Phys. Rep."
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PhR...733....1D"
sources:
  - id: "raw"
    resource: "../../raw/2018PhR...733....1D"
    title: "Large-scale galaxy bias"
    author: "human:desjacques"
    last_modified: "2018-01-01T00:00:00Z"
---

# Desjacques (2018): Large-scale galaxy bias

## Summary
This review provides a comprehensive theoretical treatment of galaxy bias—the statistical relation between the spatial distribution of galaxies (and other tracers such as groups, clusters, voids, quasars, the Lyman-$\alpha$ forest, line intensity maps, and the cosmic infrared background) and the underlying matter distribution—focusing on quasi-linear scales where cosmological perturbation theory applies.[^raw] Under General Relativity and Gaussian, adiabatic initial conditions, the authors derive a general perturbative bias expansion in which the complex physics of galaxy formation is absorbed into a finite set of bias parameters at each order in perturbations and at fixed time.[^raw] Crucially, the definition of local bias is broadened beyond powers of the matter density contrast to include all leading local gravitational observables, specifically tidal fields and their convective time derivatives.[^raw]

The review connects this perturbative operator basis to the peak-background split in its general form, clarifying the physical meaning of bias parameters and their relation to tracer abundances and $n$-point statistics.[^raw] It also surveys predictive frameworks for halo bias—excursion-set theory and peak theory—alongside halo-finding definitions (Friends-of-Friends and Spherical Overdensity) used to test bias models in gravity-only $N$-body simulations.[^raw] Finally, the review extends the bias formalism beyond pressureless matter with adiabatic, Gaussian initial conditions to incorporate primordial non-Gaussianity, massive neutrinos, baryon-CDM isocurvature perturbations, dark energy, modified gravity, and the mapping from the galaxy rest frame to observed angular positions and redshifts.[^raw]

## Key Claims & Measurements
- On quasi-linear scales, all astrophysical complexities of galaxy formation can be absorbed at each order in perturbation theory and at fixed time into a finite number of bias parameters multiplying local gravitational operators ($O$), with linear bias $\delta_g = b_1 \delta$ (plus stochastic noise) being complete at first order for Gaussian, adiabatic initial conditions.[^raw]
- Dark matter makes up approximately $80\%$ of all matter, so the potential wells of halos hosting galaxies are dark-matter dominated, making dark matter halo clustering a physically motivated intermediate step toward modeling galaxy clustering.[^raw]
- Galaxy clustering tests of General Relativity operate on scales of $30\text{--}150\ \mathrm{Mpc}$, while departures from Gaussian initial conditions leave distinct scale-dependent signatures in large-scale biased tracers complementary to CMB constraints.[^raw]
- For Lagrangian local-in-matter-density (LIMD) bias, the third-order nonlocal bias parameter entering the next-to-leading-order (1-loop) galaxy power spectrum is $b_{3\mathrm{nl}} = -\frac{32}{21}(b_{K^2} + \frac{2}{5}b_{\mathrm{td}}) = \frac{32}{315} b_1^L$.[^raw]
- In $N$-body halo catalogs, Spherical Overdensity (SO) halo finders commonly adopt an interior density threshold $\Delta_{\rm SO} = \Delta_{\rm vir}(z) \approx 200$ (corresponding to a mean effective linear spherical-collapse threshold $\delta_c = 1.686$) or $\Delta_{\rm SO} = 500\text{--}2500$ for closer correspondence with X-ray and weak-lensing mass proxies, whereas Friends-of-Friends (FoF) finders typically use a linking length $\lambda \sim 0.15\text{--}0.2$ in units of the mean interparticle distance.[^raw]

## Key Equations & Formalism
- Linear bias relation between comoving galaxy density contrast $\delta_g$ and matter density contrast $\delta$:
  $$\delta_g(\mathbf{x}) \equiv \frac{n_g(\mathbf{x})}{\bar{n}_g} - 1 = b_1\,\delta(\mathbf{x}) = b_1 \left(\frac{\rho_m(\mathbf{x})}{\bar{\rho}_m} - 1\right)$$
  where $n_g$ and $\rho_m$ are comoving galaxy and matter densities, $\bar{n}_g$ and $\bar{\rho}_m$ are their background means, and $b_1$ is the linear bias parameter.[^raw]
- General perturbative bias expansion in local gravitational operators $O(\mathbf{x},\tau)$:
  $$\delta_g(\mathbf{x},\tau) = \sum_O b_O(\tau)\, O(\mathbf{x},\tau)$$
  where $b_O(\tau)$ are time-dependent bias coefficients, with local-in-matter-density parameters defined as $b_N \equiv N!\, b_{\delta^N}$.[^raw]
- Conformal-Newtonian gauge perturbed FRW metric for scalar perturbations:
  $$ds^2 = a^2(\tau)\left[-(1+2\Phi)\,d\tau^2 + (1-2\Psi)\,\delta_{ij}\,dx^i dx^j\right]$$
  where $a(\tau)$ is the scale factor, $\tau$ is conformal time, and $\Phi = \Psi$ in General Relativity without anisotropic stress.[^raw]
- Second-order convective tidal tensor operator $\Pi^{[2]}_{ij}$ in real space:
  $$\Pi^{[2]}_{ij}(\mathbf{x},\tau) = \frac{10}{21}\frac{\partial_i\partial_j}{\nabla^2}\left[\delta^2 - \frac{3}{2} K^2\right] + \partial_i\partial_k\hat{\Phi}\,\partial^k\partial_j\hat{\Phi}$$
  where $K_{ij}$ is the tidal shear tensor and $\hat{\Phi}$ is the rescaled gravitational potential.[^raw]
- Third-order nonlocal bias combination $b_{3\mathrm{nl}}$ in the 1-loop galaxy power spectrum:
  $$b_{3\mathrm{nl}} = -\frac{32}{21}\left(b_{K^2} + \frac{2}{5} b_{\mathrm{td}}\right)$$
  relating the review's third-order tidal and time-derivative bias parameters ($b_{K^2}$, $b_{\mathrm{td}}$) to the basis of McDonald & Roy (2009).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta_g(\mathbf{x},\tau)$ | Galaxy number density contrast ($n_g/\bar{n}_g - 1$) | dimensionless, comoving |
| $\delta(\mathbf{x},\tau)$ | Matter density contrast ($\rho_m/\bar{\rho}_m - 1$) | dimensionless, synchronous-comoving gauge |
| $b_1$ | Linear galaxy bias parameter | dimensionless |
| $b_O(\tau)$ | Bias parameter multiplying operator $O$ | dimensionless (or inverse units of $O$) |
| $b_N$ | Local-in-matter-density bias ($N!\, b_{\delta^N}$) | dimensionless |
| $K_{ij}$ | Tidal shear tensor | dimensionless |
| $\Pi^{[2]}_{ij}$ | Second-order convective tidal operator | dimensionless |
| $O_{\mathrm{td}}^{(3)}$ | Third-order time-derivative tidal operator ($-2\,st$) | dimensionless |
| $b_{3\mathrm{nl}}$ | Nonlocal third-order bias combination in NLO $P(k)$ | dimensionless |
| $\mathcal{H}$ | Conformal Hubble parameter ($aH$) | $\mathrm{Mpc}^{-1}$ (comoving) |
| $\nu_c$ | Halo peak significance ($\delta_c / \sigma(M)$) | dimensionless |
| $\Delta_{\rm SO}$ | Spherical overdensity interior threshold ($\rho(<R)/\bar{\rho}_m$) | dimensionless |

## Data, Mocks & Tools Used
- [Millennium](../entities/millennium.md) — gravity-only $N$-body simulation populated with semi-analytical galaxies to illustrate $\Lambda$CDM large-scale structure against redshift surveys.[^raw]
- Friends-of-Friends (FoF) and Spherical Overdensity (SO) halo finders — algorithms used to define dark matter halo catalogs in $N$-body simulations for testing bias models.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — galaxy redshift survey used for BAO and large-scale clustering measurements.[^raw]
- [2dF](../entities/2df.md) — galaxy redshift survey providing early two-point clustering and BAO power spectrum constraints.[^raw]
- [DES](../entities/des.md) — ongoing optical imaging survey probing large-scale structure and cosmology.[^raw]
- [HSC](../entities/hsc.md) — ongoing wide-field imaging survey for galaxy clustering and lensing.[^raw]
- [KiDS](../entities/kids.md) — ongoing weak-lensing and galaxy clustering survey.[^raw]
- [DESI](../entities/desi.md) — next-generation spectroscopic survey for BAO, RSD, and primordial non-Gaussianity.[^raw]
- [Euclid](../entities/euclid.md) — next-generation space mission for galaxy clustering and weak lensing.[^raw]
- [4MOST](../entities/4most.md) — next-generation spectroscopic survey facility.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — next-generation imaging survey for large-scale structure.[^raw]
- [WFIRST](../entities/wfirst.md) — next-generation space mission for cosmology and galaxy clustering.[^raw]
- [WMAP](../entities/wmap.md) — CMB experiment constraining the standard flat $\Lambda$CDM model.[^raw]
- [Planck](../entities/planck.md) — CMB mission providing cosmological parameter constraints consistent with large-scale galaxy clustering.[^raw]
- [Millennium](../entities/millennium.md) — $N$-body simulation for mock galaxy distributions.[^raw]
- **CfA Redshift Survey** (`entities/cfa`, candidate) — early galaxy redshift survey establishing galaxy clustering and bias requirements.[^raw]
- [APM Galaxy Survey](../entities/apm.md) — angular galaxy survey used to rule out the Einstein-de Sitter model via clustering shape.[^raw]
- **eBOSS** (`entities/eboss`, candidate) — ongoing spectroscopic survey for BAO and RSD.[^raw]
- **HETDEX** (`entities/hetdex`, candidate) — ongoing spectroscopic survey targeting Lyman-$\alpha$ emitters.[^raw]
- [PFS](../entities/pfs.md) — Prime Focus Spectrograph next-generation survey.[^raw]
- [COBE](../entities/cobe.md) — CMB mission measuring primordial temperature fluctuations.[^raw]

## Concepts Covered
- [Galaxy Bias](../concepts/galaxy-bias.md) — core subject of the review, formulated as a general perturbative expansion in local gravitational observables.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — standard ruler feature in the galaxy correlation function and power spectrum.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — anisotropic clustering probe of the linear growth rate of structure.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — halo abundance and multiplicity $\nu_c f(\nu_c)$ connected to bias via the peak-background split.[^raw]
- [Halo Model](../concepts/halo-model.md) — framework linking dark matter halos to galaxy clustering statistics.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — dependence of halo bias on properties beyond mass (addressed within halo bias models).[^raw]
- [Dark Energy](../concepts/dark-energy.md) — cosmological constant and dynamical dark energy effects on bias and expansion history.[^raw]
- **Perturbative Bias Expansion** (`concepts/perturbative-bias-expansion`, candidate) — systematic expansion of $\delta_g$ in density, tidal shear $K_{ij}$, and convective time derivatives $\Pi^{[n]}_{ij}$.[^raw]
- **Peak-Background Split** (`concepts/peak-background-split`, candidate) — response of tracer abundance to long-wavelength perturbations determining bias parameters.[^raw]
- **Primordial Non-Gaussianity** (`concepts/primordial-non-gaussianity`, candidate) — scale-dependent bias signatures in large-scale galaxy clustering.[^raw]

## Limitations & Caveats
- The perturbative bias framework is restricted to large, quasi-linear scales where cosmological perturbation theory converges; smaller nonlinear scales require numerical simulations or heuristic models.[^raw]
- On scales comparable to the comoving horizon $\mathcal{H} \equiv aH$, the matter density contrast $\delta$ is gauge-dependent and not by itself a local observable, requiring careful definition in synchronous-comoving gauge and relativistic projection corrections.[^raw]
- Mapping between Spherical Overdensity (SO) and Friends-of-Friends (FoF) halo mass definitions remains ambiguous and directly affects the peak significance $\nu_c \equiv \delta_c/\sigma(M)$ and multiplicity $\nu_c f(\nu_c)$ in Lagrangian halo bias models.[^raw]

## Key Figures
- `pie_highres_red.jpg` — Two-dimensional slice projection comparing observed galaxies in CfA2, 2dF, and SDSS with semi-analytical galaxies in the Millennium simulation.[^raw]
- `Bk_fNL_shape.pdf` — Extracted figure in raw directory.[^raw]
- `Bk_shape.pdf` — Extracted figure in raw directory.[^raw]
- `CFC_sketch.pdf` — Extracted figure in raw directory.[^raw]
- `ESPmf.pdf` — Extracted figure in raw directory.[^raw]
- `GR_fNL.pdf` — Extracted figure in raw directory.[^raw]
- `MOOcomp.pdf` — Extracted figure in raw directory.[^raw]
- `MR_sigma.pdf` — Extracted figure in raw directory.[^raw]
- `Pk_vcb_lin.pdf` — Extracted figure in raw directory.[^raw]
- `Pkg_1loop_ratio.pdf` — Extracted figure in raw directory.[^raw]
- `QZeta_shape.pdf` — Extracted figure in raw directory.[^raw]
- `b1_comp_deg5.pdf` — Extracted figure in raw directory.[^raw]
- `b2_comp_deg5.pdf` — Extracted figure in raw directory.[^raw]
- `b2overb1_of_b1_zdep.pdf` — Extracted figure in raw directory.[^raw]
- `b3_comp_deg5.pdf` — Extracted figure in raw directory.[^raw]
- `b3overb1_of_b1_zdep.pdf` — Extracted figure in raw directory.[^raw]

[^raw]: Desjacques, Vincent (2018). "Large-scale galaxy bias." 2018PhR...733....1D.
