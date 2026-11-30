---
type: Source
title: "Core Cosmology Library: Precision Cosmological Predictions for LSST"
description: "Introduces and validates version 1.0.0 of the LSST DESC Core Cosmology Library (CCL), a C/Python software package for precision cosmological predictions."
tags: ["cosmology", "software", "weak-lensing", "galaxy-clustering", "author-selection"]
author_selection: true
aliases: ["2019ApJS..242....2C", "1812.05995"]
bibcode: "2019ApJS..242....2C"
arxiv: "1812.05995"
doi: "10.3847/1538-4365/ab1658"
year: 2019
first_author: "Chisari, Nora Elisa"
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJS..242....2C"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJS..242....2C"
    title: "Core Cosmology Library: Precision Cosmological Predictions for LSST"
    author: "human:chisari"
    last_modified: "2019-01-01T00:00:00Z"
---

# Chisari (2019): Core Cosmology Library: Precision Cosmological Predictions for LSST

## Summary

The [Core Cosmology Library (CCL)](../entities/ccl.md) is an open-source software library developed by the [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) to provide numerically validated theoretical predictions for cosmological observables[^raw]. Written in C with a `python` interface and released under a BSD 3-Clause license, version `1.0.0` of CCL computes background quantities (Hubble parameter, cosmological distances, density parameters), linear growth functions, matter power spectra, halo mass functions, halo bias, halo-model predictions, 2-point angular power spectra (including beyond-Limber calculations), and correlation functions[^raw].

CCL supports spatially flat and curved $\Lambda$CDM cosmologies, $w$CDM cosmologies with the Chevallier-Polarski-Linder (CPL) time-dependent dark energy equation of state, extra relativistic species ($N_{\rm eff}$), multiple massive neutrino species (with normal hierarchy, inverted hierarchy, equal-mass, or individual-mass specifications), and user-defined modified growth functions or external modified gravity codes such as `hi_class`[^raw]. It also includes fiducial specifications for expected [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) galaxy distributions and user-defined photometric redshift models[^raw].

Rather than evaluating the *physical* accuracy of each underlying model, this paper documents the implementation and *numerical* accuracy of CCL by benchmarking each prediction against independent stand-alone software packages and the Theory and Joint Probes Code Comparison Project[^raw]. Through these comparisons, correlation function predictions for galaxy clustering, galaxy-galaxy lensing, and cosmic shear are shown to agree with independent implementations to within a fraction of the expected LSST statistical uncertainties over the scales of interest[^raw].

## Key Claims & Measurements

- **Software release and architecture:** Describes CCL version `1.0.0`, implemented in C with a `python` wrapper and licensed under BSD 3-Clause at `https://github.com/LSSTDESC/CCL`[^raw].
- **Validation benchmark:** Predictions for galaxy clustering, galaxy-galaxy lensing, and cosmic shear correlation functions are demonstrated to agree with independent software packages to within a fraction of the expected LSST statistical uncertainty across the models and scales of interest to LSST[^raw].
- **Model-observable support matrix (Table 1):**
  - Distances and the matter power spectrum $P_m(k,z)$ are supported across flat $\Lambda$CDM, $\Lambda$CDM+$K$, $\Lambda$CDM+$m_\nu$, and $w$CDM[^raw].
  - Linear growth function, halo mass function, and the halo model are supported for flat $\Lambda$CDM, $\Lambda$CDM+$K$, and $w$CDM, but not $\Lambda$CDM+$m_\nu$[^raw].
  - Weak/CMB lensing angular power spectra $C_l$ and correlation functions are supported for flat $\Lambda$CDM, $\Lambda$CDM+$m_\nu$, and $w$CDM, but not $\Lambda$CDM+$K$ (due to unimplemented hyperspherical Bessel functions)[^raw].
  - Number-counts angular power spectra $C_l$ are supported for flat $\Lambda$CDM and $w$CDM, but not $\Lambda$CDM+$K$ or $\Lambda$CDM+$m_\nu$ (due to scale-dependent growth affecting redshift-space distortions)[^raw].
- **Primordial power spectrum convention:** Initial perturbations are parameterized as a power law with spectral index $n_s$ and amplitude $A_s$ at pivot scale $k_0 = 0.05\,{\rm Mpc}^{-1}$, or alternatively normalized via $\sigma_8$ at $z=0$[^raw].

## Key Equations & Formalism

- **CPL dark energy equation of state:**
  $$w(a) = w_0 + w_a(1 - a)$$
  where $a$ is the scale factor, $w_0$ is the present-day equation-of-state parameter, and $w_a$ parameterizes its time evolution ($w_a = 0$ recovers constant-$w$ models)[^raw].
- **Background Hubble expansion rate:**
  $$\frac{H(a)}{H_0} = a^{-3/2}\Big(\Omega_{m}+\Omega_{\Lambda} a^{-3(w_0+w_a)} \exp[3 w_a (a-1)] + \Omega_{K} a + (\Omega_{\gamma} + \Omega_{\nu, {\rm rel}}) a^{-1} + \tilde\Omega_{\nu, {\rm m}}(a)a^3\Big)^{\frac{1}{2}}$$
  where $H_0 = 100~h~{\rm km}~{\rm s}^{-1}~{\rm Mpc}^{-1}$ is the Hubble constant, $\Omega_m = \Omega_b + \Omega_c$ is the present matter density parameter, $\Omega_\Lambda$ is the dark energy density parameter, $\Omega_K = 1 - \sum_i \Omega_i$ is the curvature density parameter, $\Omega_\gamma$ is the photon density, $\Omega_{\nu,{\rm rel}}$ is the massless neutrino density, and $\tilde\Omega_{\nu,{\rm m}}(a) \equiv \rho_{\rm crit}^{-1} \rho_{\nu,{\rm m}}(a)$ is the time-dependent fractional energy density of massive neutrinos[^raw].
- **Critical density at scale factor $a$:**
  $$\rho_{\rm crit}(a) = (8\pi G)^{-1} 3c^2 H^2(a) = \rho_{\rm crit} H_0^{-2} H^2(a)$$
  where $\rho_{\rm crit}$ is the critical density today, $G$ is the gravitational constant, and $c$ is the speed of light[^raw].
- **Fractional energy density of massive neutrinos:**
  $$\tilde\Omega_{\nu, {\rm m}}(a) = \frac{7}{8}\sum_{i=1}^{N_\nu} \frac{4 \sigma_{B}}{c \rho_{{\rm crit}}} \left(\frac{T_{\nu}^{\rm eff}}{a}\right)^4 \int_0^{\infty} dx \, x^2 \frac{\sqrt{x^2 + \left(\tilde{m}^i\right)^2}}{\exp(x) + 1}$$
  where $\sigma_B$ is the Stefan-Boltzmann constant, $T_\nu^{\rm eff}$ is the present effective temperature of massive neutrinos, and $N_\nu$ is the number of massive neutrino species with dimensionless masses $\tilde{m}^i$[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a$ | Cosmological scale factor | dimensionless |
| $H_0$ | Hubble constant today ($100\,h\,{\rm km\,s^{-1}\,Mpc^{-1}}$) | ${\rm km\,s^{-1}\,Mpc^{-1}}$ |
| $H(a)$ | Hubble parameter as a function of scale factor | ${\rm km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_m$ | Present matter density parameter ($\Omega_b + \Omega_c$) | dimensionless |
| $\Omega_\Lambda$ | Present dark energy density parameter | dimensionless |
| $\Omega_K$ | Present spatial curvature density parameter ($1 - \sum_i \Omega_i$) | dimensionless |
| $\Omega_\gamma$ | Present radiation density parameter (excluding neutrinos) | dimensionless |
| $\Omega_{\nu,{\rm rel}}, \Omega_{\nu,{\rm m}}$ | Present density parameters of massless and massive neutrinos | dimensionless |
| $w_0, w_a$ | CPL dark energy equation-of-state parameters | dimensionless |
| $n_s, A_s$ | Primordial scalar spectral index and amplitude at $k_0 = 0.05\,{\rm Mpc}^{-1}$ | dimensionless |
| $\sigma_8$ | RMS linear density variance in spheres of $8\,h\,\text{Mpc}^{-1}$ today | dimensionless |
| $\Sigma m_\nu$ | Sum of neutrino masses | eV |
| $N_{\rm eff}$ | Effective number of relativistic neutrino species | dimensionless |
| $\rho_{\rm crit}(a)$ | Critical density of the Universe at scale factor $a$ | mass/energy density |
| $P_m(k,z)$ | Matter power spectrum | volume units |
| $C_l$ | Angular power spectrum at multipole $l$ | dimensionless |

## Data, Mocks & Tools Used

- [Core Cosmology Library (CCL)](../entities/ccl.md) — Primary software package (`v1.0.0`) documented and validated in this work[^raw].
- `CLASS` and `hi_class` — External Boltzmann solver used by CCL to compute matter power spectra and extended modified-gravity predictions, and used in `VARRIC` comparisons[^raw].
- `Cosmic Emulator` — Emulator of Lawrence et al. (2017) integrated into CCL for nonlinear matter power spectrum predictions[^raw].
- `Angpow` — Beyond-Limber angular power spectrum integration code interfaced with and benchmarked against CCL[^raw].
- `astropy`, `NumCosmo`, `CAMB`, `CosmoSIS`, `CosmoLike`, `CosmoLSS`, `CosmoMC`, `Monte Python`, and `VARRIC` — Existing cosmology prediction, inference, and comparison tools referenced for context or benchmarking[^raw].

## Entities Mentioned

- [Core Cosmology Library (CCL)](../entities/ccl.md) — Software library presented and benchmarked in this paper[^raw].
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Primary target survey for which CCL provides fiducial galaxy redshift distributions and precision-validated predictions[^raw].
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration that developed and internally reviewed CCL[^raw].
- [Dark Energy Survey (DES)](../entities/des.md) — Existing weak lensing and galaxy clustering survey cited as a precursor using `CosmoSIS` and `CosmoLike`[^raw].

## Concepts Covered

- [Halo mass function](../concepts/halo-mass-function.md) — Computed in CCL for flat $\Lambda$CDM, $\Lambda$CDM+$K$, and $w$CDM cosmologies[^raw].
- [1-halo + 2-halo + halo-matter correlation model](../concepts/halo-model.md) — Implemented in CCL for matter power spectrum predictions (excluding massive-neutrino cosmologies)[^raw].
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Identified as a key cosmological probe, with cluster cosmology predictions noted as ongoing future work in CCL[^raw].

## Limitations & Caveats

- The paper validates *numerical* accuracy via agreement between independent pipelines rather than the *physical* accuracy of the underlying astrophysical or cosmological models[^raw].
- Angular power spectra $C_l$ and correlation functions are not currently supported for non-flat ($\Lambda$CDM+$K$) cosmologies because hyperspherical Bessel functions are not implemented in `v1.0.0`[^raw].
- Number-counts $C_l$ and the linear growth function are not supported for $\Lambda$CDM+$m_\nu$ cosmologies due to scale-dependent growth affecting redshift-space distortions[^raw].
- The halo model and halo mass function should not be used with massive neutrino models in `v1.0.0` because the implementation does not distinguish between cold matter and total matter[^raw].
- Galaxy-matter bias, intrinsic alignments, magnification, and perturbation-theory treatments are flagged for more complete and consistent modeling in future releases[^raw].

## Key Figures

- `CCL_Flowchart5.pdf` — Structure flowchart of CCL (`v1.0.0`) showing the C core, `python` interface, background/growth/power-spectrum modules (`CLASS`, Cosmic Emulator, approximations), and 2-point angular power spectrum and correlation function pipelines[^raw].
- `distances.pdf` — Distance validation benchmark figure[^raw].
- `growth.pdf` — Growth function validation benchmark figure[^raw].
- `dNdz_codecomp.pdf` — Redshift distribution $dN/dz$ code comparison figure[^raw].
- `Cl_dd.pdf` — Number-counts angular power spectrum $C_l$ validation figure[^raw].
- `Cl_ll.pdf` — Weak lensing shear angular power spectrum $C_l$ validation figure[^raw].
- `Cl_dl.pdf` — Galaxy-galaxy lensing cross-spectrum $C_l$ validation figure[^raw].
- `Cl_dc.pdf` — Number-counts–CMB lensing cross-spectrum $C_l$ validation figure[^raw].
- `Cl_lc.pdf` — Weak lensing–CMB lensing cross-spectrum $C_l$ validation figure[^raw].
- `angpow1.pdf` — `Angpow` non-Limber angular power spectrum comparison figure[^raw].
- `angpow3.pdf` — `Angpow` angular power spectrum comparison figure[^raw].
- `benchmark_xi_abs.pdf` — Absolute correlation function benchmark comparison figure[^raw].
- `benchmark_xi_rel.pdf` — Relative correlation function benchmark comparison figure[^raw].
- `3dcorr_analytic.pdf` — 3D correlation function analytic benchmark figure[^raw].
- `halo_model_benchmark.pdf` — Halo model matter power spectrum benchmark figure[^raw].

[^raw]: Chisari, Nora Elisa (2019). "Core Cosmology Library: Precision Cosmological Predictions for LSST." 2019ApJS..242....2C.
