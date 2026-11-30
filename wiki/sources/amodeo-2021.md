---
type: Source
title: "Atacama Cosmology Telescope: Modeling the gas thermodynamics in BOSS CMASS galaxies from kinematic and thermal Sunyaev-Zel'dovich measurements"
description: "Jointly models stacked ACT DR5 + Planck kSZ and tSZ profiles around BOSS CMASS galaxies to constrain feedback energetics, non-thermal pressure, baryonic corrections to galaxy-galaxy lensing, and sub-grid feedback in cosmological simulations."
tags: ["cgm-icm", "sunyaev-zeldovich", "baryonic-feedback"]
aliases: ["2021PhRvD.103f3514A", "2009.05558"]
bibcode: "2021PhRvD.103f3514A"
arxiv: "2009.05558"
doi: "10.1103/PhysRevD.103.063514"
year: 2021
first_author: "Amodeo, Stefania"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021PhRvD.103f3514A"
sources:
  - id: "raw"
    resource: "../../raw/2021PhRvD.103f3514A"
    title: "Atacama Cosmology Telescope: Modeling the gas thermodynamics in BOSS CMASS galaxies from kinematic and thermal Sunyaev-Zel'dovich measurements"
    author: "human:amodeo"
    last_modified: "2021-01-01T00:00:00Z"
---

# Amodeo (2021): Atacama Cosmology Telescope: Modeling the gas thermodynamics in BOSS CMASS galaxies from kinematic and thermal Sunyaev-Zel'dovich measurements

## Summary

This paper models the thermodynamic properties of the circumgalactic and intracluster medium (CGM and ICM) around [BOSS](../entities/boss.md) CMASS (``constant stellar mass'') galaxies ($0.4 < z < 0.7$, median $z = 0.55$) using stacked kinematic and thermal Sunyaev-Zel'dovich (kSZ and tSZ) radial profiles measured in a companion paper from combined [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR5 and [Planck](../entities/planck.md) temperature maps at f090 ($\sim 98\ \mathrm{GHz}$) and f150 ($\sim 150\ \mathrm{GHz}$).[^raw] To interpret the observations, the authors forward-model three-dimensional gas density and thermal pressure profiles—including both one-halo and two-halo contributions, mass weighting, ACT beam convolution, aperture photometry filtering, and frequency band-pass responses—using the publicly available **Mop-c GT** (`entities/mop-c-gt`, candidate) projection code.[^raw] They also model and subtract thermal dust emission from CMASS galaxies using stacked ACT DR5 and **Herschel / H-ATLAS** (`entities/herschel`, candidate) data at $250\,\mu\mathrm{m}$, $350\,\mu\mathrm{m}$, and $500\,\mu\mathrm{m}$.[^raw]

By fitting both a polytropic Ostriker-Bode-Babul (OBB) gas model and generalized Navarro-Frenk-White (GNFW) parametric profiles, the study constrains the energy injected by astrophysical feedback and places an upper limit on non-thermal pressure support within $R_{\rm 200}$.[^raw] Using the best-fit kSZ gas density profile, the authors estimate the baryonic correction to galaxy-galaxy lensing predictions and test whether baryons resolve the low lensing tension reported for CMASS galaxies.[^raw] Finally, they forward-model halo-mass-weighted profiles from the [IllustrisTNG](../entities/illustristng.md) and Battaglia et al. (2010) cosmological hydrodynamical simulations through the same projection pipeline to test sub-grid stellar and AGN feedback models in $10^{13}\,M_\odot$ group-scale halos.[^raw]

## Key Claims & Measurements

- **Feedback energy injection efficiency:** Combining kSZ and tSZ measurements within the OBB model yields a thermal energy injection amplitude $\epsilon M_\star c^2$ with $\epsilon = (40 \pm 9) \times 10^{-6}$ ($1\sigma$, $23\%$ relative uncertainty), corresponding to $30\%$ of the total binding energy of the system (consistent with $25\%$ in the Battaglia et al. 2010 simulations).[^raw]
- **Non-thermal pressure support:** The joint kSZ+tSZ fit constrains the amplitude of the non-thermal pressure profile to $\alpha_{\rm Nth} < 0.2$ ($2\sigma$), indicating that less than $20\%$ of the total electron pressure within $R_{\rm 200}$ is non-thermal.[^raw]
- **GNFW density and pressure fits:** Fitting a GNFW gas density profile to the $8\sigma$ kSZ data yields $\log_{10}\rho_0 = 2.6^{+0.4}_{-0.3}$ (with shape parameters constrained across the one-halo and two-halo regimes), while fitting a GNFW thermal pressure profile to the tSZ(+dust) data yields $P_0 = 2.0^{+2.0}_{-0.8}$ ($1\sigma$ uncertainties).[^raw]
- **Impact on galaxy-galaxy lensing:** Incorporating the kSZ-derived baryon density profile into the HOD model for CMASS galaxy-galaxy lensing reduces the discrepancy with [BOSS](../entities/boss.md) weak-lensing measurements by at most $50\%$ (half), but does not fully reconcile the tension.[^raw]
- **Comparison with cosmological simulations (tSZ):** At smaller radii ($\lesssim 2\,R_{\rm vir}$, the first four angular bins below $3\ \mathrm{arcmin}$), simulations match the signal reasonably well or slightly over-predict the pressure, whereas at larger radii both [IllustrisTNG](../entities/illustristng.md) and Battaglia et al. (2010) significantly underestimate the CGM thermal pressure, with $\chi^2 = 12.7$ ($\mathrm{PTE} = 0.03$) for Battaglia et al. (2010) and $\chi^2 = 20.2$ ($\mathrm{PTE} = 0.00$) and $\chi^2 = 23.1$ ($\mathrm{PTE} = 0.00$) for TNG S and TNG H, respectively.[^raw]
- **Comparison with cosmological simulations (kSZ):** Simulations fare better against the kSZ gas density measurements, with total $\chi^2$ values ranging from $8.2$ to $10.1$ and $\mathrm{PTE}$ values of $0.07$ to $0.15$.[^raw]

## Key Equations & Formalism

*(Note: The detailed kSZ/tSZ projection integrals, OBB polytropic equations, and GNFW functional forms reside in the truncated middle sections of the source excerpt; only expressions explicitly present in the provided text are listed below.)*

- **Critical density at halo redshift $z$:**
  $$\rho_{\rm cr}(z) \equiv \frac{3H_0^2 \left[\Omega_m (1+z)^3 + \Omega_\Lambda\right]}{8\pi G}$$
  used to define halo mass $M_{\rm 200}$ within radius $R_{\rm 200}$ under the fiducial flat $\Lambda$CDM cosmology ($\Omega_m = 0.25$, $\Omega_b = 0.044$, $\Omega_\Lambda = 0.75$, $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]
- **Feedback energy injection:**
  $$E_{\rm fb} = \epsilon M_\star c^2$$
  where $\epsilon$ is the dimensionless feedback efficiency parameter and $M_\star$ is the galaxy stellar mass.[^raw]
- **Linear-theory peculiar velocity for kSZ projection:**
  $$v_r = 1.06 \times 10^{-3} c$$
  computed in the linear approximation at the CMASS median redshift $z = 0.55$ and used to project simulated and modeled electron density profiles into kSZ temperature profiles.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\epsilon$ | Feedback thermal energy injection efficiency ($\epsilon M_\star c^2$) | dimensionless |
| $M_\star$ | Galaxy stellar mass | $M_\odot$ |
| $\alpha_{\rm Nth}$ | Amplitude of the non-thermal pressure profile | dimensionless |
| $M_{\rm 200}$ | Halo mass enclosing $200\rho_{\rm cr}(z)$ | $M_\odot$ |
| $R_{\rm 200}$ | Halo radius enclosing $200\rho_{\rm cr}(z)$ | $\mathrm{Mpc}$ |
| $\rho_{\rm cr}(z)$ | Critical density of the universe at redshift $z$ | $\mathrm{g\,cm^{-3}}$ |
| $v_r$ | Line-of-sight peculiar velocity at $z=0.55$ | units of $c$ ($1.06\times 10^{-3}c$) |
| $T_{\rm tSZ}$ | Thermal Sunyaev-Zel'dovich temperature signal | $\mu\mathrm{K}$ |
| $\rho_0$ | Amplitude parameter of the GNFW gas density profile ($\log_{10}\rho_0$) | model units |
| $P_0$ | Amplitude parameter of the GNFW thermal pressure profile | model units |
| $z$ | Redshift (CMASS range $0.4 < z < 0.7$, median $0.55$) | dimensionless |
| $H_0$ | Hubble constant ($70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR5 temperature maps in the f090 ($\sim 98\ \mathrm{GHz}$) and f150 ($\sim 150\ \mathrm{GHz}$) bands combined with Planck for stacked kSZ, tSZ, and dust measurements.[^raw]
- [Planck](../entities/planck.md) — Combined with ACT DR5 temperature maps and used as a cluster pressure-profile benchmark (Planck 2013 best fit).[^raw]
- [BOSS](../entities/boss.md) — DR10 CMASS spectroscopic galaxy catalog ($0.4 < z < 0.7$, median $z = 0.55$) providing galaxy positions and reconstructed peculiar velocities.[^raw]
- **Herschel / H-ATLAS** (`entities/herschel`, candidate) — Sub-millimeter maps at $250\,\mu\mathrm{m}$ ($1200\ \mathrm{GHz}$), $350\,\mu\mathrm{m}$ ($857\ \mathrm{GHz}$), and $500\,\mu\mathrm{m}$ ($600\ \mathrm{GHz}$) stacked to constrain thermal dust contamination in the tSZ signal.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Cosmological hydrodynamical simulation compared against stacked kSZ density and tSZ pressure profiles using stellar-mass-weighted (TNG S) and halo-mass-weighted (TNG H) red-galaxy samples.[^raw]
- **Mop-c GT** (`entities/mop-c-gt`, candidate) — Publicly available forward-modeling projection code developed in this work to project 3D gas density and pressure profiles into beam-convolved, aperture-photometry-filtered kSZ and tSZ observables.[^raw]

## Entities Mentioned

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary CMB survey providing high-resolution f090 and f150 temperature maps.[^raw]
- [Planck](../entities/planck.md) — Space-based CMB mission combined with ACT DR5 maps and referenced for cluster pressure profiles.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic survey supplying the CMASS galaxy sample and lensing/clustering context.[^raw]
- **Herschel / H-ATLAS** (`entities/herschel`, candidate) — Far-infrared/sub-millimeter survey used to model dust emission.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation tested against CGM density and pressure measurements.[^raw]
- **Mop-c GT** (`entities/mop-c-gt`, candidate) — Forward-modeling projection software package introduced by the authors.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Mentioned as a next-generation cosmological survey sensitive to baryonic effects in weak lensing.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Mentioned as a weak-lensing survey requiring accurate baryonic modeling.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Mentioned as a future large-scale-structure survey.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Mentioned as a future space-based cosmological survey.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Mentioned as a future CMB experiment for higher-precision kSZ/tSZ studies.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Mentioned as a future CMB experiment.[^raw]
- [DESI](../entities/desi.md) — Mentioned as a future spectroscopic survey for larger galaxy samples.[^raw]
- [Euclid](../entities/euclid.md) — Mentioned as a future spectroscopic and weak-lensing survey.[^raw]

## Concepts Covered

- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — Probes free-electron momentum and gas density profiles out to large radii independent of gas temperature.[^raw]
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/tsz-effect`, candidate) — Probes integrated electron thermal pressure in the CGM and ICM.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Constrained via the energy injection parameter $\epsilon$ and tested against sub-grid stellar and AGN feedback prescriptions in simulations.[^raw]
- **Non-Thermal Pressure Support** (`concepts/non-thermal-pressure`, candidate) — Bounded at $< 20\%$ ($\alpha_{\rm Nth} < 0.2$, $2\sigma$) within $R_{\rm 200}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Used to model one-halo and two-halo contributions to the gas density and pressure profiles.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Used both as a dark-matter-only baseline (showing missing baryons) and generalized to GNFW profiles for gas density and pressure.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Baryonic corrections from the kSZ density profile reduce, but do not fully resolve, the CMASS galaxy-galaxy lensing tension.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Provides the baseline clustering-calibrated CMASS lensing model to which the baryon correction is applied.[^raw]

## Limitations & Caveats

- **Thermal dust contamination:** Thermal emission from dust in CMASS galaxies is the main measurement systematic in interpreting the tSZ signal, requiring joint modeling with ACT and Herschel sub-millimeter data.[^raw]
- **Baryonic correction does not fully resolve lensing tension:** Including the kSZ-measured baryon distribution reduces the discrepancy with CMASS galaxy-galaxy lensing measurements by at most $50\%$, leaving part of the tension unexplained.[^raw]
- **HOD and sample selection sensitivity:** As kSZ/tSZ signal-to-noise increases in future datasets, precise modeling of the HOD and galaxy sample selection will be critical for meaningful comparisons with hydrodynamical simulations.[^raw]
- **Sub-grid feedback uncertainties in $10^{13}\,M_\odot$ halos:** Simulations under-predict CGM thermal pressure beyond $\sim 2\,R_{\rm vir}$, highlighting sensitivity to how sub-grid feedback energy is injected and propagated in shallower group-scale potential wells without unbinding the CGM.[^raw]

## Key Figures

- `250IT.pdf` — Stacked Herschel/H-ATLAS $250\,\mu\mathrm{m}$ dust intensity profile/measurement around CMASS galaxies.[^raw]
- `250ITrdn.pdf` — Stacked $250\,\mu\mathrm{m}$ dust measurement with random-subtraction/radial-profile variant.[^raw]
- `350IT.pdf` — Stacked Herschel/H-ATLAS $350\,\mu\mathrm{m}$ dust measurement around CMASS galaxies.[^raw]
- `350ITrdn.pdf` — Stacked $350\,\mu\mathrm{m}$ dust measurement with random-subtraction/radial-profile variant.[^raw]
- `500IT.pdf` — Stacked Herschel/H-ATLAS $500\,\mu\mathrm{m}$ dust measurement around CMASS galaxies.[^raw]
- `500ITrdn.pdf` — Stacked $500\,\mu\mathrm{m}$ dust measurement with random-subtraction/radial-profile variant.[^raw]
- `ACT150_Pth_dust.pdf` — ACT f150 tSZ thermal pressure and dust model comparison.[^raw]
- `ACT90_Pth_dust.pdf` — ACT f090 tSZ thermal pressure and dust model comparison.[^raw]
- `GNFW_kSZ_correct.pdf` — GNFW gas density profile fit to the stacked ACT+CMASS kSZ measurement.[^raw]
- `GNFW_tSZ.pdf` — GNFW thermal pressure profile fit to the stacked ACT+CMASS tSZ measurement.[^raw]
- `GNFW_tSZ_2h.pdf` — GNFW thermal pressure profile fit including the two-halo term.[^raw]
- `OBB5.pdf` — Ostriker-Bode-Babul (OBB) model constraints on feedback and non-thermal pressure.[^raw]
- `Te_profile_obb_new.pdf` — Electron temperature profile derived from the OBB model fit.[^raw]
- `baryon_contribution_L17.pdf` — Estimated baryonic correction to the Leauthaud et al. (2017) CMASS galaxy-galaxy lensing measurement using the best-fit kSZ density profile.[^raw]
- `contours_GNFW_tSZ+dust.pdf` — Posterior parameter contours for the joint GNFW tSZ plus dust model.[^raw]

[^raw]: Amodeo, Stefania (2021). "Atacama Cosmology Telescope: Modeling the gas thermodynamics in BOSS CMASS galaxies from kinematic and thermal Sunyaev-Zel'dovich measurements." 2021PhRvD.103f3514A.
