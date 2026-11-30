---
type: Source
title: "Baryonification II: constraining feedback with X-ray and kinematic Sunyaev-Zel'dovich observations"
description: "Jointly constrains the updated component-wise baryonification model using ACT kinematic Sunyaev-Zel'dovich measurements and eROSITA X-ray gas fractions, finding consistent evidence for strong baryonic feedback."
tags: ["cosmology", "baryonic-feedback", "ksz-xray"]
aliases: ["2025JCAP...11..046K", "2507.07991"]
bibcode: "2025JCAP...11..046K"
arxiv: "2507.07991"
doi: "10.1088/1475-7516/2025/11/046"
year: 2025
first_author: "Kovač, Michael"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...11..046K"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...11..046K"
    title: "Baryonification II: constraining feedback with X-ray and kinematic Sunyaev-Zel'dovich observations"
    author: "human:kovac"
    last_modified: "2025-01-01T00:00:00Z"
---

# Kovač (2025): Baryonification II: constraining feedback with X-ray and kinematic Sunyaev-Zel'dovich observations

## Summary

This paper applies the updated, component-wise baryonification code (BFC) introduced in Paper I to constrain baryonic feedback directly from observational data without calibrating against hydrodynamical simulations.[^raw] By displacing dark matter and baryonic particles in gravity-only $N$-body simulations according to analytic density profiles for dark matter, hot gas, cold gas, central galaxies, and satellite galaxies, the model links multi-wavelength gas observables to small-scale matter clustering.[^raw]

The authors jointly fit the kinematic Sunyaev-Zel'dovich (kSZ) signal measured by the Atacama Cosmology Telescope (ACT) and X-ray gas fraction measurements from both eROSITA and a compilation of pre-eROSITA datasets.[^raw] The ACT kSZ and eROSITA gas fraction probes—covering different halo mass, redshift, and radial regimes—yield mutually consistent constraints that favor a strong-feedback scenario, whereas pre-eROSITA gas fractions prefer weaker feedback and exhibit tension with the kSZ signal.[^raw]

Using the best-fit kSZ + eROSITA parameters, the model predicts a suppression of the matter power spectrum exceeding $1\%$ at $k > 0.3\;h/\mathrm{Mpc}$ and reaching up to $25\%$ at $k = 5\;h/\mathrm{Mpc}$, matching strong-feedback hydrodynamical simulations such as the FLAMINGO $f_{\rm gas}-8\sigma$ run.[^raw] The same best-fit model also reproduces the gas density and thermal pressure profiles of massive clusters in the X-COP sample.[^raw]

## Key Claims & Measurements

- **Fiducial cosmology:** Assumes a flat universe with massless neutrinos and FLAMINGO fiducial parameters $\Omega_\mathrm{m}=0.306$, $\Omega_\mathrm{b}=0.0486$, $\sigma_8=0.807$, $H_0=68.1\:\mathrm{km\:s^{-1}\:Mpc^{-1}}$, and $n_\mathrm{s}=0.967$.[^raw]
- **kSZ + eROSITA consistency & strong feedback:** ACT kSZ and eROSITA X-ray gas fractions give mutually consistent posteriors for the gas-profile parameters ($M_\mathrm{c}$, $\mu$, $\delta$), with $\mu$ primarily constrained by gas fractions and $\delta$ more tightly determined by kSZ.[^raw] Lower-mass kSZ groups show stronger gas suppression while higher-mass eROSITA clusters show a comparatively milder effect.[^raw]
- **Matter power spectrum suppression:** The joint kSZ + eROSITA best-fit model predicts matter power spectrum suppression exceeding $1\%$ at $k > 0.3\;h/\mathrm{Mpc}$ and reaching up to $25\%$ at $k = 5\;h/\mathrm{Mpc}$, consistent with the FLAMINGO $f_{\rm gas}-8\sigma$ simulation.[^raw]
- **Pre-eROSITA tension:** Pre-eROSITA gas fractions favor higher gas fractions (lower $M_\mathrm{c}$) in tension with ACT kSZ; fitting pre-eROSITA gas fractions alone reproduces the fiducial $m8$ FLAMINGO suppression, while the joint kSZ + pre-eROSITA fit lies between $m8$ and $f_{\rm gas}-8\sigma$.[^raw]
- **X-COP validation:** The joint kSZ + eROSITA best-fit model successfully reproduces the gas density and pressure profiles of massive clusters in the X-COP sample.[^raw]
- **Parameter reduction ($\mathrm{BFC8} \to \mathrm{BFC3}$):** Starting from 9 free parameters ($\mathrm{BFC8} + M_{200,\mathrm{kSZ}}$), fixing the stellar parameters ($\eta$, $d\eta$, $N_{\mathrm{star}}$), cold gas fraction ($c_{\mathrm{iga}}$), and core radius ($\theta_{\mathrm{co}} = 0.3$) leaves 4 free parameters ($M_\mathrm{c}$, $\mu$, $\delta$, and $M_{200,\mathrm{kSZ}}$) without significantly altering the inferred constraints.[^raw]
- **Satellite kSZ sensitivity:** Rescaling the modeled kSZ signal to include satellite galaxies down to $M_{\rm min,\,sat} = 10^{11.2}\,\mathrm{M}_\odot/h$ shifts parameter posteriors and power spectrum suppression only slightly, remaining well within the $68\%$ confidence interval of the fiducial centrals-only fit.[^raw]

## Key Equations & Formalism

- **Component-wise particle displacements and cumulative mass:** Dark matter and baryonic particles are displaced radially from initial (gravity-only) to final (baryonified) cumulative mass profiles:
  $$d_{\mathrm{dm}}(\pmb{r}_\mathrm{i,dm}|M_{200},c_{200},\pmb{\theta}_\mathrm{bfc}) = \pmb{r}_\mathrm{f,dm}(M_{\mathrm{dm}}) - \pmb{r}_\mathrm{i,dm}(M_{\mathrm{dm}}), \qquad d_{\mathrm{bar}}(\pmb{r}_\mathrm{i,bar}|M_{200},c_{200},\pmb{\theta}_\mathrm{bfc}) = \pmb{r}_\mathrm{f,bar}(M_{\mathrm{bar}}) - \pmb{r}_\mathrm{i,bar}(M_{\mathrm{bar}})$$
  with $M_{\mathrm{i,f}}(r) = \int_0^r \mathrm{d}s\, s^2 \rho_{\mathrm{i},\mathrm{f}}(s)$, where $\pmb{\theta}_\mathrm{bfc}$ are the BFC parameters and $M_{200}$, $c_{200}$ are the halo mass and concentration.[^raw]

- **Hot gas density profile and mass-dependent slope:** The hot gas component is modeled as:
  $$\rho_{\rm hga}(r) = \rho_{\rm hga,0}\left[1 + x_{\mathrm{c}}^\alpha\right]^{-\beta(M_{200})/\alpha}\left[1 + x_{\mathrm{t}}^\gamma\right]^{-\delta/\gamma}, \qquad \beta(M_{200}) = \frac{3(M_{200}/M_{\mathrm{c}})^\mu}{1 + (M_{200}/M_{\mathrm{c}})^\mu}$$
  where $x_\mathrm{c} = r/(\theta_\mathrm{c} r_{200})$, $x_\mathrm{t} = r/(\varepsilon r_{200})$ with $\varepsilon = 4.0 + 0.5\nu$, $M_\mathrm{c}$ is the pivot mass, $\mu$ is the transition steepness, and $\alpha, \delta, \gamma$ control the profile slopes and transition.[^raw]

- **Baryonic component mass fractions:** Total stellar, central galaxy, inner cold gas, and hot gas fractions at $r = \infty$ are given by:
  $$f_{\rm star} = N_{\rm star} \left(\left( \frac{M_{200}}{M_{\rm star}} \right)^{-\zeta_\mathrm{star}} + \left( \frac{M_{200}}{M_{\rm star}} \right)^{-\eta}\right)^{-1}, \qquad f_{\rm iga} = c_{\rm iga} f_{\rm cga}, \qquad f_{\rm gas} = f_{\rm bar} - f_{\rm star} - f_{\rm iga}$$
  with $M_{\rm star} = 2.5 \times 10^{11}\,M_\odot/h$, $\zeta_\mathrm{star} = 1.376$, and $f_{\rm bar} = \Omega_\mathrm{b}/\Omega_\mathrm{m}$.[^raw]

- **Hydrostatic pressure and non-thermal fraction:** Total halo pressure is obtained from hydrostatic equilibrium and decomposed into thermal and non-thermal components ($P_{\rm tot} = P_{\rm th} + P_{\rm nt}$):
  $$\frac{\mathrm{d}P_\mathrm{tot}}{\mathrm{d}r}=-\rho_\mathrm{gas}(r)G\frac{M(r)}{r^2}, \qquad \frac{P_\mathrm{nt}}{P_\mathrm{tot}}(z)=\alpha(z)\left(\frac{r}{R_{500}}\right)^{n_\mathrm{nt}}$$
  where $\alpha(z) = \alpha_{\rm 0,nt} f(z)$ with $f(z) = \min[(1+z)^\beta, (f_{\rm max}-1)\tanh(\beta z)+1]$, $\beta = 0.5$, and $P_{\rm nt}$ is capped at $P_{\rm tot}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Halo mass enclosed within $r_{200}$ ($200\rho_{\rm crit}$) | $M_\odot/h$ |
| $c_{200}$ | Halo concentration ($r_{200}/r_\mathrm{s}$) | dimensionless |
| $\rho_{\rm hga}(r)$ | Hot gas density profile | mass density |
| $M_\mathrm{c}$ | Pivot mass for mass-dependent hot gas slope $\beta(M_{200})$ | $M_\odot/h$ |
| $\mu$ | Transition steepness of $\beta(M_{200})$ | dimensionless |
| $\delta$ | Outer slope / transition parameter of the hot gas profile | dimensionless |
| $\theta_{\mathrm{co}}$ | Core radius of the gas profile relative to $r_{200}$ (fixed to $0.3$) | dimensionless |
| $f_{\rm gas}$ | Hot gas mass fraction ($f_{\rm bar} - f_{\rm star} - f_{\rm iga}$) | dimensionless |
| $f_{\rm bar}$ | Cosmic baryon fraction ($\Omega_\mathrm{b}/\Omega_\mathrm{m}$) | dimensionless |
| $c_{\rm iga}$ | Cold inner gas fraction relative to central galaxy fraction | dimensionless |
| $P_{\rm tot}, P_{\rm th}, P_{\rm nt}$ | Total, thermal, and non-thermal halo gas pressure | pressure units |
| $\alpha_{\rm 0,nt}, n_{\rm nt}$ | Amplitude at $z=0$ and radial slope of non-thermal pressure | dimensionless |
| $M_{200,\mathrm{kSZ}}$ | Effective halo mass parameter for the kSZ measurement | $M_\odot/h$ |

## Data, Mocks & Tools Used

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — source of the stacked kSZ signal measurements used in the joint fit.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — source of the primary X-ray gas fraction measurements.[^raw]
- [FLAMINGO](../entities/flamingo.md) — hydrodynamical simulation suite (fiducial $m8$ and strong-feedback $f_{\rm gas}-8\sigma$ runs) used for fiducial cosmology and power spectrum / kSZ comparisons.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — hydrodynamical simulation used in Paper I to validate the updated BFC model.[^raw]
- **Baryonification Code (BFC)** (`entities/bfc`, candidate) — component-wise gravity-only post-processing model used to predict gas, pressure, kSZ, and matter power spectrum suppression.[^raw]
- **X-COP** (`entities/x-cop`, candidate) — massive cluster sample used to validate the best-fit gas density and pressure profiles.[^raw]

## Entities Mentioned

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — provides kSZ measurements of galaxy groups.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — provides X-ray cluster gas fraction measurements.[^raw]
- [FLAMINGO](../entities/flamingo.md) — reference hydrodynamical simulations ($m8$ and $f_{\rm gas}-8\sigma$).[^raw]
- [IllustrisTNG](../entities/illustristng.md) — hydrodynamical simulation used to validate BFC in Paper I.[^raw]
- [BAHAMAS](../entities/bahamas.md) — hydrodynamical simulation cited for baryonic feedback studies.[^raw]
- [Magneticum](../entities/magneticum.md) — hydrodynamical simulation cited for baryonic feedback studies.[^raw]
- [Euclid](../entities/euclid.md) — upcoming large-scale structure survey motivated by small-scale baryonic modeling.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming large-scale structure survey.[^raw]
- [Roman Space Telescope](../entities/roman.md) — upcoming large-scale structure survey.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — cited for weak-lensing scale-cut mitigation strategies.[^raw]
- **Baryonification Code (BFC)** (`entities/bfc`, candidate) — primary theoretical modeling framework.[^raw]
- **X-COP** (`entities/x-cop`, candidate) — X-ray cluster sample for density and pressure profile validation.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — central physical process constrained via kSZ and X-ray gas fractions and propagated to matter power spectrum suppression.[^raw]
- [Halo Model](../concepts/halo-model.md) — 1-halo + 2-halo density profile decomposition underlying the baryonification model.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — truncated NFW profile used as the initial dark matter distribution.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — modeled through non-thermal pressure support $P_{\rm nt}/P_{\rm tot}$ when deriving thermal pressure from hydrostatic equilibrium.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint combination of kSZ momentum probes and X-ray thermal gas fractions to break parameter degeneracies.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — group and cluster gas observables used to calibrate baryonic physics for cosmology.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing application motivating small-scale matter power spectrum modeling.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter inference and stepwise parameter reduction ($\mathrm{BFC8} \to \mathrm{BFC3}$).[^raw]

## Limitations & Caveats

- **Hydrostatic equilibrium assumption:** Deriving total pressure from Eq. (2.11) assumes spherical symmetry and virialization, which breaks down in merging or low-mass halos and requires an empirical non-thermal pressure correction capped at $P_{\rm nt} \le P_{\rm tot}$.[^raw]
- **Unconstrained nuisance parameters:** Neither the kSZ signal nor X-ray gas fractions directly constrain the stellar parameters ($\eta$, $d\eta$, $N_{\mathrm{star}}$), cold gas fraction ($c_{\mathrm{iga}}$), or core scale ($\theta_{\mathrm{co}}$), requiring them to be fixed in the reduced $\mathrm{BFC3}$ parameterization.[^raw]
- **Central-only kSZ approximation:** The fiducial analysis neglects satellite galaxy contributions to the kSZ signal; while acceptable at current signal-to-noise (within $68\%$ uncertainties), explicit satellite modeling will be required for future high-precision kSZ datasets.[^raw]
- **Dataset tension with pre-eROSITA X-ray data:** Pre-eROSITA gas fractions prefer weaker feedback and conflict with ACT kSZ constraints, leaving open systematic differences between X-ray sample selections and calibrations.[^raw]

## Key Figures

- `ksz_all_params_L.pdf` — parameter dependence of the predicted kSZ signal around the fiducial kSZ + eROSITA best-fit model.[^raw]
- `fgas_all_params_L.pdf` — parameter dependence of the predicted X-ray gas fractions around the fiducial kSZ + eROSITA best-fit model.[^raw]
- `param_reduction_eksz.pdf` — corner plot showing the stepwise parameter reduction from $\mathrm{BFC8} + M_{200,\mathrm{kSZ}}$ to $\mathrm{BFC3} + M_{200,\mathrm{kSZ}}$ in the joint kSZ + eROSITA fit.[^raw]
- `corner_3p_comparison_eksz.pdf` — marginalized posterior distributions for the individual and joint kSZ + eROSITA fits.[^raw]
- `corner_3p_comparison_sksz.pdf` — marginalized posterior distributions for the individual and joint kSZ + pre-eROSITA fits.[^raw]
- `bfc_pk_sksz.pdf` — predicted matter power spectrum suppression from the joint kSZ + pre-eROSITA fit compared to FLAMINGO $m8$ and $f_{\mathrm{gas}}-8\sigma$.[^raw]
- `eksz_satellites.pdf` — impact of satellite galaxies ($M_{\rm min,\,sat} = 10^{11.2}\,\mathrm{M}_\odot/h$) on the predicted kSZ signal and parameter posteriors.[^raw]
- `bfc_pk_eksz_satellites.pdf` — matter power spectrum suppression comparison between the fiducial centrals-only fit and the satellite-corrected fit.[^raw]
- `bfc_pk_eksz.pdf` — matter power spectrum suppression from the joint kSZ + eROSITA fit.[^raw]
- `joint_ksz_erosita.pdf` — joint fit to ACT kSZ and eROSITA X-ray gas fractions.[^raw]
- `joint_ksz_pre_erosita.pdf` — joint fit to ACT kSZ and pre-eROSITA X-ray gas fractions.[^raw]
- `3D_gas_low_mass.pdf` — 3D gas density profiles in the low-mass regime.[^raw]
- `3D_gas_pressure_high_mass.pdf` — 3D gas density and pressure profiles in the high-mass cluster regime.[^raw]
- `two_halo_comparison.pdf` — comparison of two-halo profile treatments.[^raw]
- `two_halo_exclusion.pdf` — two-halo exclusion modeling comparison.[^raw]

[^raw]: Kovač, Michael (2025). "Baryonification II: constraining feedback with X-ray and kinematic Sunyaev-Zel'dovich observations." 2025JCAP...11..046K.
