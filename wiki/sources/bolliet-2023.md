---
type: Source
title: "Projected-field kinetic Sunyaev-Zel'dovich Cross-correlations: halo model and forecasts"
description: "First halo-model formulation and implementation (`class_sz`) of the projected-field kinetic Sunyaev-Zel'dovich (kSZ) cross-power spectrum with galaxy density, galaxy weak lensing, and CMB lensing, with forecasts for AdvACT, Simons Observatory, and CMB-S4."
tags: ["cosmology", "ksz", "halo-model", "cross-correlations"]
aliases: ["2023JCAP...03..039B", "2208.07847"]
bibcode: "2023JCAP...03..039B"
arxiv: "2208.07847"
doi: "10.1088/1475-7516/2023/03/039"
year: 2023
first_author: "Bolliet, Boris"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023JCAP...03..039B"
sources:
  - id: "raw"
    resource: "../../raw/2023JCAP...03..039B"
    title: "Projected-field kinetic Sunyaev-Zel'dovich Cross-correlations: halo model and forecasts"
    author: "human:bolliet"
    last_modified: "2023-01-01T00:00:00Z"
---

# Bolliet (2023): Projected-field kinetic Sunyaev-Zel'dovich Cross-correlations: halo model and forecasts

## Summary
This paper presents the first halo-model computation of the "projected-field" kinetic Sunyaev-Zel'dovich (kSZ) cross-power spectrum with large-scale structure (LSS) tracers, implemented in the `class_sz` code.[^raw] Because the kSZ temperature anisotropy is proportional to the line-of-sight electron momentum and cancels in a direct two-point cross-correlation with LSS, the projected-field estimator squares a Wiener-filtered CMB temperature map before cross-correlating with a projected LSS tracer (forming a hybrid bispectrum $\langle T T X \rangle$, where $X \in \{\delta_\mathrm{g}, \kappa_\mathrm{g}, \kappa_\mathrm{cmb}\}$).[^raw]

The authors validate their halo-model and effective-approach calculations against previous $N$-body-calibrated effective formulas and demonstrate good agreement ($\approx 10\%$ relative difference) for *Planck* $\times$ *WISE* and AdvACT $\times$ *WISE*.[^raw] Using an AGN feedback gas density profile as the fiducial baryon model under a *Planck* 2018 cosmology, they forecast detection significances and gas-profile constraints for CMB experiments (AdvACT, Simons Observatory, CMB-S4) combined with galaxy and lensing surveys (*unWISE*, DES, Vera C. Rubin Observatory, and *Euclid*).[^raw]

## Key Claims & Measurements
- **AdvACT $\times$ *unWISE*:** Forecasts an $18\sigma$ projected-field kSZ detection using data already in hand.[^raw]
- **Simons Observatory (SO) $\times$ *unWISE*:** Forecasts a $62\sigma$ detection, enabling precise measurements of the radial slopes of the ionized gas density profile.[^raw]
- **kSZ $\times$ galaxy weak lensing ($\kappa_\mathrm{g}$):** Forecasts a first detection at $6\sigma$ for AdvACT $\times$ Rubin Observatory/*Euclid*.[^raw]
- **kSZ $\times$ CMB weak lensing ($\kappa_\mathrm{cmb}$):** Forecasts a first detection at $16\sigma$ for SO, and $\approx 10\text{--}20\%$ precision measurements of the gas density profile shape with CMB-S4 without external LSS datasets.[^raw]
- **Wiener filter optimality:** Replacing the previous filter $w^\mathrm{prev.}(\ell) = b(\ell) C_\ell^\mathrm{kSZ}/C_\ell^\mathrm{tot}$ with $w_\ell \sim \sqrt{C_\ell^\mathrm{kSZ}}/C_\ell^\mathrm{tot}$ (motivated by the 1-halo limit of the optimal bispectrum estimator) improves the signal-to-noise ratio by $\approx 3\text{--}5\%$.[^raw]
- **Comparison with Ferraro et al. (2016):** Under matched settings ($b_\mathrm{g}^\mathrm{eff}=1.13$, $C_\ell^\mathrm{SN}=1.26\times 10^{-7}$, $10\,\mu\mathrm{K}$-arcmin noise, effective approach), `class_sz` obtains an SNR on $f_\mathrm{free}$ of $223$ for AdvACT $\times$ *WISE* (compared to $232$ in Ferraro et al. 2016); the paper's fiducial AdvACT $\times$ *unWISE* forecast is roughly $6\times$ lower due to using a realistic $20\,\mu\mathrm{K}$-arcmin ILC noise level and the AGN feedback gas profile.[^raw]

## Key Equations & Formalism
- **Halo-model mass ensemble average:**
  $$\langle X \rangle_n = \langle \hat{u}^X_k \rangle_n = \int_{\ln m_\mathrm{min}}^{\ln m_\mathrm{max}} \hat{u}^X_k \frac{\mathrm{d}n}{\mathrm{d}\ln m}\mathrm{d}\ln m$$
  where $\hat{u}^X_k$ is the Fourier transform of tracer $X$'s radial profile and $\mathrm{d}n/\mathrm{d}\ln m$ is the comoving halo mass function integrated from $m_\mathrm{min}=10^{10}\,M_\odot/h$ to $m_\mathrm{max}=3.5\times 10^{15}\,M_\odot/h$.[^raw]
- **CMB and galaxy weak lensing projection kernels:**
  $$W^{\kappa_\mathrm{CMB}}(\chi) = \frac{3}{2}\frac{\Omega_\mathrm{m}(H_0/c)^2}{\chi^2}(1+z)\chi\frac{\chi_\star-\chi}{\chi_\star}, \qquad W^{\kappa_\mathrm{g}}(\chi) = \frac{3}{2}\frac{\Omega_\mathrm{m}(H_0/c)^2}{\chi^2}(1+z)\chi\int_z^{+\infty}\mathrm{d}z_\mathrm{s}\,\varphi^\prime_s(z_\mathrm{s})\frac{\chi_s-\chi}{\chi_s}$$
  where $\chi$ is comoving distance, $\chi_\star$ is the comoving distance to last scattering, and $\varphi^\prime_s(z_\mathrm{s})$ is the normalized source galaxy redshift distribution.[^raw]
- **Galaxy number density and lensing magnification kernels:**
  $$W^{\delta_\mathrm{g}}(\chi) = \frac{H}{\chi^2 c}\varphi_\mathrm{g}^\prime(z), \qquad W^{\mu_\mathrm{g}}(\chi) = \frac{3}{2}\frac{\Omega_\mathrm{m}(H_0/c)^2}{\chi^2}(1+z)\chi\int_z^{+\infty}\mathrm{d}z_\mathrm{g}\,\varphi^\prime_\mathrm{g}(z_\mathrm{g})\frac{\chi_\mathrm{g}-\chi}{\chi_\mathrm{g}}$$
  with $\delta_\mathrm{g}^\mathrm{obs} = \delta_\mathrm{g} + (5s-2)\delta_\mathrm{m}$ where $s \equiv \mathrm{d}\log_{10} N / \mathrm{d}\mathcal{M}$ is the number-count magnitude slope.[^raw]
- **Optimal projected-field Wiener filter:**
  $$w_{\ell_1} \sim \frac{1}{C_{\ell_1}^\mathrm{tot}}\int \mathrm{d}n_1\,\hat{u}^\mathrm{e}_{\ell_1}(m_1)\hat{u}^\mathrm{e}_{\ell_2}(m_1)\hat{u}^X_{\ell_3}(m_1) \sim \frac{\sqrt{C_{\ell_1}^\mathrm{kSZ}}}{C_{\ell_1}^\mathrm{tot}}$$
  where $C_\ell^\mathrm{tot} = C_\ell^{\Theta\Theta} + C_\ell^\mathrm{kSZ} + N_\ell^{\Theta\Theta}$ and $\hat{u}^\mathrm{e}_\ell$ is the Fourier-transformed electron density profile.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\delta_\mathrm{g}$ | Galaxy number overdensity field | dimensionless |
| $\kappa_\mathrm{g}$ | Galaxy weak lensing convergence | dimensionless |
| $\kappa_\mathrm{cmb}$ | CMB weak lensing convergence | dimensionless |
| $W^X(\chi)$ | Redshift-dependent projection kernel for tracer $X$ | $\mathrm{Mpc}^{-3}$ or $\mathrm{Mpc}^{-2}$ (tracer-dependent) |
| $\hat{u}^X_k$ | Fourier transform of tracer $X$ radial profile | tracer-dependent |
| $\mathrm{d}n/\mathrm{d}m$ | Comoving halo mass function | $h^4\,\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $\chi$ | Comoving radial distance | $\mathrm{Mpc}$ |
| $f_\mathrm{b}$ | Cosmological baryon fraction ($\Omega_\mathrm{b}/\Omega_\mathrm{m}$) | dimensionless ($0.156$ fiducial) |
| $f_\mathrm{free}$ | Free electron fraction | dimensionless ($1$ fiducial) |
| $w_\ell$ | Wiener filter applied to CMB temperature map | dimensionless |
| $\mu_\mathrm{g}$ | Galaxy lensing magnification contribution | dimensionless |
| $b_\mathrm{g}$ | Linear galaxy bias | dimensionless |

## Data, Mocks & Tools Used
- **class_sz** (`entities/class-sz`, candidate) — Halo-model Boltzmann/LSS code used to compute all kSZ, lensing, and galaxy power spectra, hybrid bispectra, and covariances.[^raw]
- [CLASS](../entities/class.md) — Background cosmology and `halofit` reference CMB lensing spectra.[^raw]
- [halofit](../entities/halofit.md) — Non-linear matter power spectrum benchmark compared against halo-model predictions.[^raw]
- **unWISE** (`entities/unwise`, candidate) — Infrared galaxy catalog used for *WISE*/*unWISE* projected-field kSZ cross-correlation forecasts.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — AdvACT CMB specifications for projected-field kSZ forecasts.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — SO CMB noise and beam specifications for kSZ $\times$ *unWISE*, Rubin, and $\kappa_\mathrm{cmb}$ forecasts.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — CMB-S4 specifications for kSZ $\times$ $\kappa_\mathrm{cmb}$ and galaxy cross-correlation forecasts.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — LSS survey configuration included in cross-correlation forecasts.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Galaxy and weak-lensing survey forecasts.[^raw]
- [Euclid Mission](../entities/euclid.md) — Galaxy weak-lensing survey forecasts.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — AdvACT CMB temperature maps and noise curves.
- [Simons Observatory](../entities/simons-observatory.md) — Future CMB survey forecast configuration.
- [CMB-S4](../entities/cmb-s4.md) — Next-generation CMB survey forecast configuration.
- [Planck Collaboration / CMB](../entities/planck.md) — Fiducial 2018 cosmology and *Planck* $\times$ *WISE* comparison.
- [WMAP](../entities/wmap.md) — Historical CMB data combined with *Planck* in prior projected-field detections.
- [WISE](../entities/wise.md) — Galaxy catalog used in prior projected-field kSZ detections and comparisons.
- **unWISE** (`entities/unwise`, candidate) — Galaxy sample for AdvACT and SO forecasts.
- [Dark Energy Survey (DES)](../entities/des.md) — DES and [DES Year 1](../entities/des-y1.md) LSS/kSZ context.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — VRO/LSST weak-lensing and galaxy forecasts.
- [Euclid Mission](../entities/euclid.md) — *Euclid* weak-lensing forecasts.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [BOSS / eBOSS](../entities/boss.md) — Referenced for prior pairwise-momentum and velocity-stacking kSZ measurements.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced for kSZ power spectrum and pairwise kSZ measurements.
- [IllustrisTNG simulations](../entities/illustristng.md) — Hydrodynamical simulation benchmark for CGM gas density and pressure.
- **class_sz** (`entities/class-sz`, candidate) — Primary halo-model computation code.

## Concepts Covered
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) — Doppler-shifted CMB anisotropy from bulk electron momentum and its projected-field estimator.
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — Contrasted with kSZ as a pressure probe and foreground contaminant.
- [Halo Model](../concepts/halo-model.md) — 1-halo, 2-halo, and 3-halo decomposition of power spectra and hybrid bispectra.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) $m_\mathrm{200c}$ mass function and mass integration.
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Dark matter halo profile for lensing and comparison gas profiles.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Modeling of central and satellite galaxy overdensity $\delta_\mathrm{g}$.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback electron gas density profile vs. NFW gas profile.
- [CMB Lensing](../concepts/cmb-lensing.md) — Convergence $\kappa_\mathrm{cmb}$ kernel and kSZ $\times$ $\kappa_\mathrm{cmb}$ cross-correlation.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Galaxy weak lensing convergence $\kappa_\mathrm{g}$ cross-correlation with kSZ.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Gaussian and non-Gaussian covariance terms for projected-field kSZ cross-spectra.

## Limitations & Caveats
- The projected-field kSZ estimator does not use external line-of-sight velocity information, making thorough foreground removal from small-scale mm-wave CMB maps essential to avoid contamination.[^raw]
- The fiducial model assumes a fully ionized ICM ($f_\mathrm{free} = 1$), whereas in reality some baryons reside in stars and neutral gas ($f_\mathrm{free} < 1$).[^raw]
- The high-$k$ approximation for $C_\ell^\mathrm{kSZ}$ slightly underestimates the total kSZ power spectrum on large angular scales, and the reionization kSZ contribution is omitted from the halo-model forecast analysis.[^raw]
- Forecasts are sensitive to the assumed ILC pixel noise level (e.g., $20\,\mu\mathrm{K}$-arcmin vs. $10\,\mu\mathrm{K}$-arcmin) and to the choice of gas density profile (AGN feedback vs. effective $N$-body-calibrated approach).[^raw]

## Key Figures
- `bk_ttg_z1_agn.pdf`, `bk_ttg_z1_agn_nob2.pdf`, `bk_ttg_z1_nfw.pdf`, `bk_z1_wct_matter.pdf` — Hybrid bispectrum and matter-weighted components at $z=1$ comparing AGN feedback and NFW gas profiles.[^raw]
- `SO_unWISE_covmat_terms_both.pdf`, `SO_Rubin_covmat_terms_both.pdf`, `S4_covmat_terms_both.pdf` — Covariance matrix term decompositions for SO $\times$ *unWISE*, SO $\times$ Rubin, and CMB-S4 forecasts.[^raw]
- `SO_unWISE_everything_plot_both.pdf`, `SO_Rubin_everything_plot_both.pdf`, `S4_everything_plot_both.pdf` — Summary forecast plots for SO $\times$ *unWISE*, SO $\times$ Rubin, and CMB-S4.[^raw]
- `advact_des_lsst_fb_prior.pdf`, `advact_so_lsst_fb_prior_vs_no_prior.pdf`, `advact_s4_lsst_fb_prior_vs_no_prior.pdf`, `advact_so_s4_lsst_fb_prior.pdf`, `advact_so_s4_unwise_blue_fb_prior.pdf` — Parameter constraint forecasts (with and without $f_\mathrm{b}$ priors) across AdvACT, SO, CMB-S4, DES, LSST, and *unWISE* blue.[^raw]

[^raw]: Bolliet, Boris (2023). "Projected-field kinetic Sunyaev-Zel'dovich Cross-correlations: halo model and forecasts." 2023JCAP...03..039B.
