---
type: Source
title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
description: "Joint analysis of DES Y3 cosmic shear and ACT DR5 + BOSS CMASS kinetic Sunyaev-Zel'dovich measurements using baryonification to constrain S8, matter power spectrum suppression, and halo baryon/gas fractions."
tags: ["cosmology", "baryonic-feedback", "weak-lensing"]
aliases: ["2024MNRAS.534..655B", "2404.06098"]
bibcode: "2024MNRAS.534..655B"
arxiv: "2404.06098"
doi: "10.48550/arXiv.2404.06098"
year: 2024
first_author: "Bigwood, L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.534..655B"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.534..655B"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood"
    last_modified: "2024-01-01T00:00:00Z"
---

# Bigwood (2024): Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback

## Summary

Extracting unbiased cosmological constraints from weak gravitational lensing requires modelling the non-linear matter power spectrum on small scales ($k > 0.1\,h\,\mathrm{Mpc}^{-1}$), where baryonic feedback—primarily driven by active galactic nuclei (AGN) heating and ejecting gas—suppresses power by up to $\sim 30\%$ relative to dark-matter-only predictions.[^raw] Because hydrodynamical simulations make widely varying predictions for this suppression depending on sub-grid physics, box size, and resolution, this work first evaluates four baryon mitigation strategies on both mock and [DES Year 3](../entities/des-y3.md) cosmic shear data: scale cuts, a simulation-calibrated halo model (`HMCode2020`), a hydrodynamical simulation emulator (`SP(k)`), and the analytical `baryonification` model (`BCEmu`).[^raw]

Using the flexible `BCEmu7` baryonification model, the authors then perform a joint analysis of [DES Year 3](../entities/des-y3.md) weak lensing (WL) with **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) kinetic Sunyaev-Zel'dovich (kSZ) measurements stacked on **BOSS CMASS** (`entities/boss-cmass`, candidate) galaxies.[^raw] Adding kSZ breaks degeneracies between cosmology and baryonic feedback, shifting $S_8$ upward relative to WL-only analyses and tightening constraints on the small-scale matter power spectrum suppression and halo baryon/gas fractions.[^raw] The resulting WL + kSZ constraints prefer a stronger mean baryonic feedback scenario than predicted by most hydrodynamical simulations and lie lower than X-ray-inferred gas and baryon fractions in $M_{500} \approx 10^{13}\,M_\odot$ groups, pointing toward a tension between WL + kSZ and X-ray-calibrated feedback models.[^raw]

## Key Claims & Measurements

- **Mock baryon model comparison:** Restrictive modelling choices that cannot capture the input matter power spectrum suppression can underestimate the recovered $S_8$, while model flexibility degrades the $S_8$ uncertainty by up to a factor of $\sim 2$.[^raw]
- **DES Y3 WL-only model comparison:** All tested baryon models provide a good fit to [DES Year 3](../entities/des-y3.md) cosmic shear, but the inferred $S_8$ varies by $\sim 0.5\text{--}2\sigma$ and its uncertainty varies by a factor of $\sim 1.5$ across choices.[^raw]
- **WL-only power spectrum suppression:** Without informative simulation priors, all three tested feedback models (`HMCode2020`, `SP(k)`, `BCEmu`) yield a mean [DES Year 3](../entities/des-y3.md) WL suppression of the matter power spectrum that is more extreme than the hydrodynamical simulations considered.[^raw]
- **Joint WL + kSZ cosmology (`BCEmu7`):** Combining [DES Year 3](../entities/des-y3.md) cosmic shear with **ACT DR5** (`entities/act-dr5`, candidate) kSZ yields $S_8 = 0.823^{+0.019}_{-0.020}$, higher than obtained from the WL-only analysis.[^raw]
- **Joint WL + X-ray cosmology (`SP(k)`):** Combining [DES Year 3](../entities/des-y3.md) cosmic shear with X-ray baryon fraction constraints using `SP(k)` yields $S_8 = 0.806^{+0.015}_{-0.013}$.[^raw]
- **WL + kSZ matter power spectrum suppression:** Including kSZ significantly tightens constraints and prefers a more extreme mean suppression than WL-only, exceeding predictions from fiducial [BAHAMAS](../entities/bahamas.md), **MillenniumTNG** (`entities/millenniumtng`, candidate), fiducial [FLAMINGO](../entities/flamingo.md), and **FABLE** (`entities/fable`, candidate); at $k \gtrsim 1\,h\,\mathrm{Mpc}^{-1}$, only **SIMBA** (`entities/simba`, candidate) falls within the $1\sigma$ bound.[^raw]
- **Halo baryon and gas mass fractions:** WL + kSZ reduces the uncertainty on $M_{\mathrm{gas}}/M_{500}$ at $M_{500} \approx 10^{13}\,M_\odot$ by a factor of $\sim 2$ compared to WL-only. At $M_{500} \approx 10^{14}\,M_\odot$, constraints agree with Akino et al. (2022) X-ray data within 68% CL, whereas at $M_{500} \approx 10^{13}\,M_\odot$ the WL + kSZ baryon fraction is $\sim 1.4\sigma$ lower and the gas fraction is $\sim 1.6\sigma$ lower than X-ray data.[^raw]
- **Comparison of $M_{\mathrm{gas},500}/M_{500}$ with simulations:** At $M_{500} \sim 4 \times 10^{13}\,M_\odot$, fiducial [BAHAMAS](../entities/bahamas.md) is in best agreement with WL + kSZ, while fiducial [FLAMINGO](../entities/flamingo.md) is $\sim 2.3\sigma$ higher, **MillenniumTNG** (`entities/millenniumtng`, candidate) is $\sim 7.2\sigma$ higher, and **FABLE** (`entities/fable`, candidate) is $\sim 2.1\sigma$ higher.[^raw]

## Key Equations & Formalism

- **Cosmic shear two-point correlation functions** decomposed into E- and B-mode convergence power spectra:
  $$\xi_{\pm}(\theta) = \sum_{\ell} \frac{2\ell+1}{4\pi} G^\pm_\ell(\cos \theta) [C_{\kappa,\textrm{EE}}^{ij}(\ell) \pm C_{\kappa, \textrm{BB}}^{ij}(\ell)]$$
  where $\theta$ is the angular separation, $i,j$ index tomographic redshift bins, and $G_\ell^\pm$ are computed from Legendre polynomials.[^raw]

- **Convergence angular power spectrum** under the Limber and flat-sky approximations:
  $$C_{\kappa}^{ij}(\ell) = \int_0^{\chi_{\rm H}} d\chi  \frac{W_i(\chi)W_j(\chi)}{\chi^2}  P\left(k=\frac{\ell+0.5}{\chi(z)}, z\right)$$
  where $\chi$ is the comoving angular diameter distance, $\chi_{\rm H}$ is the horizon distance, and $P(k,z)$ is the 3D non-linear matter power spectrum.[^raw]

- **Weak lensing efficiency kernel** for redshift bin $i$:
  $$W_i(\chi)= \frac{3H_0^2\Omega_{\rm m}}{2c^2}\frac{\chi}{a(\chi)} \int_{\chi}^{\chi_{\rm H}} d\chi' \, n_i(\chi') \frac{\chi'-\chi}{\chi'}$$
  where $a(\chi)$ is the scale factor and $n_i(\chi)d\chi$ is the normalized effective galaxy number density.[^raw]

- **Clustering amplitude parameter** $S_8$:
  $$S_8 = \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.5}$$
  combining the linear matter fluctuation amplitude $\sigma_8$ and total matter density parameter $\Omega_{\rm m}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing clustering amplitude parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $\xi_\pm(\theta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $C_\kappa^{ij}(\ell)$ | Convergence angular power spectrum for redshift bins $i,j$ | dimensionless |
| $W_i(\chi)$ | Weak lensing efficiency kernel for bin $i$ | $\mathrm{Mpc}^{-1}$ |
| $P(k, z)$ | 3D non-linear matter power spectrum | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $P(k)/P_{\mathrm{DM\,only}}$ | Baryonic suppression ratio of the matter power spectrum | dimensionless |
| $M_{500}$ | Halo mass within radius enclosing $500\times$ critical density | $M_\odot$ |
| $M_{\mathrm{gas},500}/M_{500}$ | Halo gas mass fraction within $R_{500}$ | dimensionless |
| $\Theta_{\rm AGN}$ | BAHAMAS AGN heating temperature parameter ($\log_{10}(T_{\rm heat}/\mathrm{K})$) | dimensionless |
| $m_\nu$ | Sum of neutrino masses (fixed to $0.06\,\mathrm{eV}$ with 1 massive species) | $\mathrm{eV}$ |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — cosmic shear $\xi_\pm(\theta)$ measurements over $4143\,\mathrm{deg}^2$ ($5.59\,\mathrm{galaxies\,arcmin}^{-2}$, $i \sim 23.5$, $>100$ million METACALIBRATION galaxies in 4 redshift bins and 20 angular bins from $2.5$ to $250.0\,\mathrm{arcmin}$).[^raw]
- **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) — coadded CMB temperature maps ($2008\text{--}2018$, $\sim 18000\,\mathrm{deg}^2$) at $98\,\mathrm{GHz}$ (f90) and $150\,\mathrm{GHz}$ (f150) combined with [Planck Collaboration / CMB](../entities/planck.md) for stacked kSZ measurements from Schaan et al. (2021).[^raw]
- **BOSS CMASS** (`entities/boss-cmass`, candidate) — spectroscopic galaxy catalog ($0.4 < z < 0.7$, median $z = 0.55$, $\log_{10}(M_{\rm star}/M_\odot) \approx 11.3$, assumed mean halo mass $\sim 10^{13}\,M_\odot$) used for velocity reconstruction in the kSZ stack.[^raw]
- [CAMB](../entities/camb.md) — computes the linear matter power spectrum.[^raw]
- **HMCode2020** (`entities/hmcode2020`, candidate) — non-linear matter power spectrum and BAHAMAS-calibrated halo-model baryon feedback model.[^raw]
- **BCEmu** (`entities/bcemu`, candidate) — analytical baryonification model (`BCEmu7`) used for WL-only and joint WL + kSZ constraints.[^raw]
- **SP(k)** (`entities/spk`, candidate) — baryonic suppression emulator trained on the 400-simulation **ANTILLES** (`entities/antilles`, candidate) suite.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — parent optical imaging survey using the 4-m Blanco telescope.[^raw]
- [DES Year 3](../entities/des-y3.md) — primary weak lensing cosmic shear dataset.[^raw]
- **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) — primary CMB temperature dataset for kSZ measurements.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference and co-added map input for ACT DR5 kSZ.[^raw]
- **BOSS CMASS** (`entities/boss-cmass`, candidate) — spectroscopic galaxy sample for kSZ velocity reconstruction.[^raw]
- [BAHAMAS](../entities/bahamas.md) — hydrodynamical simulation suite ($\Theta_{\rm AGN} = 7.6\text{--}8.0$) calibrating `HMCode2020` and serving as a benchmark.[^raw]
- [FLAMINGO](../entities/flamingo.md) — $(1\,\mathrm{Gpc})^3$ hydrodynamical simulation benchmark.[^raw]
- **SIMBA** (`entities/simba`, candidate) — $(100\,\mathrm{Mpc}/h)^3$ hydrodynamical simulation benchmark.[^raw]
- **MillenniumTNG** (`entities/millenniumtng`, candidate) — $740\,\mathrm{Mpc}^3$ hydrodynamical simulation benchmark.[^raw]
- **FABLE** (`entities/fable`, candidate) — $(100\,\mathrm{Mpc}/h)^3$ hydrodynamical simulation benchmark.[^raw]
- [OWLS / cosmo-OWLS](../entities/owls.md) — hydrodynamical simulations informing DES Y3 scale cuts and mock feedback scenarios.[^raw]
- **ANTILLES** (`entities/antilles`, candidate) — 400-simulation suite calibrating `SP(k)`.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — next-generation weak lensing survey cited in conclusions.[^raw]
- [Euclid](../entities/euclid.md) — next-generation weak lensing survey cited in conclusions.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — next-generation weak lensing survey cited in conclusions.[^raw]
- [DESI](../entities/desi.md), **PFS** (`entities/pfs`, candidate), and [Simons Observatory](../entities/simons-observatory.md) — future spectroscopic and CMB facilities for kSZ measurements.[^raw]

## Concepts Covered

- [Baryonic feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback redistributing gas and suppressing the small-scale matter power spectrum.[^raw]
- [Cosmic shear](../concepts/cosmic-shear.md) — tomographic weak lensing two-point correlation functions $\xi_\pm(\theta)$ probing $P(k,z)$.[^raw]
- **Kinetic Sunyaev-Zel'dovich effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) — temperature-independent probe of free electron density in galaxy group/cluster outskirts via CMB Thomson scattering.[^raw]
- **Baryonification** (`concepts/baryonification`, candidate) — analytical displacement of gravity-only simulation particles to model baryonic profiles (`BCEmu`).[^raw]
- [Halo Model](../concepts/halo-model.md) — halo-based modelling of the non-linear matter power spectrum and baryonic effects (`HMCode2020`).[^raw]
- [$S_8$ Tension](../concepts/s8-tension.md) — discrepancy between low-redshift weak lensing $S_8$ and CMB predictions, potentially linked to non-linear power suppression.[^raw]
- [Intrinsic alignments](../concepts/intrinsic-alignments.md) — modelled via the non-linear linear-alignment (NLA) model.[^raw]
- **Halo baryon and gas fractions** (`concepts/baryon-fraction`, candidate) — $M_{\mathrm{gas},500}/M_{500}$ and total baryon fraction relations constrained by WL + kSZ and compared to X-ray data.[^raw]

## Limitations & Caveats

- **CMASS host halo mass uncertainty:** The stacked kSZ modelling depends sensitively on the assumed mean halo mass of the **BOSS CMASS** (`entities/boss-cmass`, candidate) sample ($\sim 10^{13}\,M_\odot$), which carries substantial uncertainty.[^raw]
- **Model flexibility vs. precision tradeoff:** Adopting flexible baryon models prevents $S_8$ bias when true feedback is strong, but degrades $S_8$ precision by up to a factor of $\sim 1.5\text{--}2$ without external gas probes.[^raw]
- **X-ray vs. WL + kSZ radial sensitivity:** X-ray observations primarily probe hot gas in inner cluster regions, whereas kSZ is sensitive to lower-density, lower-temperature gas in the outskirts and lower-mass halos, which may underlie the observed $\sim 1.4\text{--}1.6\sigma$ tension at $M_{500} \approx 10^{13}\,M_\odot$.[^raw]
- **Fixed neutrino mass:** The cosmological analysis fixes $m_\nu = 0.06\,\mathrm{eV}$ (one massive and two massless neutrino species).[^raw]

## Key Figures

- `1d_sss_mock_omsig8s8.pdf` — 1D mock posterior comparisons for $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ across baryon mitigation strategies.[^raw]
- `BCEmuModels.pdf` — Baryonic suppression predictions from the `BCEmu` baryonification model.[^raw]
- `BCemuconstraints.pdf` — Parameter constraints obtained with `BCEmu`.[^raw]
- `DV.pdf` — Data vector measurements used in the analysis.[^raw]
- `HM20.pdf` — `HMCode2020` model predictions and constraints.[^raw]
- `Models.pdf` — Comparison of baryonic feedback models.[^raw]
- `bfc_int_ksz.pdf` — Baryon fraction constraints from kSZ.[^raw]
- `bfc_int_ksz_avmass.pdf` — kSZ baryon fraction constraints as a function of average halo mass.[^raw]
- `bfc_int_pk.pdf` — Matter power spectrum suppression constraints linked to baryon fraction.[^raw]
- `bfcfinal.pdf` — Final joint constraints on the halo baryon fraction.[^raw]
- `data_s8_summary.pdf` — Summary of $S_8$ constraints across data and baryon modelling choices.[^raw]
- `fb_cosmo.pdf` — Cosmological parameter constraints with baryon fraction / feedback priors.[^raw]
- `fb_cosmo_spk.pdf` — Cosmological constraints from `SP(k)` with baryon fraction information.[^raw]
- `fgas.pdf` — Constraints on the halo gas mass fraction $M_{\mathrm{gas}}/M_{500}$ compared with X-ray data and simulations.[^raw]
- `ksz_constraints.pdf` — Constraints from the ACT DR5 + CMASS kSZ measurements.[^raw]

[^raw]: Bigwood, L. (2024). "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback." 2024MNRAS.534..655B.
