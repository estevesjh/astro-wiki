---
type: Source
title: "Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey"
description: "Forecasts DES Year 6 cosmological constraints from galaxy-galaxy lensing and galaxy clustering down to 0.3 h^-1 Mpc using a Gaussian process emulator built on AbacusCosmos N-body simulations and an extended HOD model."
tags: ["cosmology", "galaxy-galaxy-lensing", "halo-occupation-distribution"]
aliases: ["2022MNRAS.510.5376S", "2107.06314"]
bibcode: "2022MNRAS.510.5376S"
arxiv: "2107.06314"
doi: "10.1093/mnras/stab3793"
year: 2022
first_author: "Salcedo, Andrés N."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.510.5376S"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.510.5376S"
    title: "Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey"
    author: "human:salcedo"
    last_modified: "2022-01-01T00:00:00Z"
---

# Salcedo (2022): Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey

## Summary
This paper extends the N-body and halo occupation distribution (HOD) Gaussian process emulator methodology of Wibking et al. (2020) to model the galaxy-galaxy lensing (GGL) excess surface density profile $\Delta\Sigma(r_p)$ and projected galaxy correlation function $w_{p,gg}(r_p)$ of colour-selected passive redMaGiC galaxies in the Dark Energy Survey (DES) over scales $r_p = 0.3 - 30.0\, h^{-1}\,\mathrm{Mpc}$.[^raw] Using 40 $w\mathrm{CDM}$ simulations from the AbacusCosmos suite populated with a flexible HOD framework—incorporating central galaxy incompleteness ($f_{\mathrm{cen}}$), galaxy concentration deviations ($A_{\mathrm{con}}$), and environmental galaxy assembly bias ($Q_{\mathrm{cen}}, Q_{\mathrm{sat}}$)—the authors compute emulator derivatives for Fisher forecasts of the final DES Year 6 (Y6) data set across three redshift bins ($z = 0.3, 0.5, 0.7$).[^raw]

The forecasts demonstrate that extending GGL and clustering analyses into the non-linear regime ($r_p = 0.3 - 3.0\, h^{-1}\,\mathrm{Mpc}$) substantially tightens constraints on low-redshift matter clustering while breaking degeneracies between cosmological parameters and a scale-independent multiplicative lensing bias $A_{\mathrm{lens}}$ (representing photometric redshift and shear calibration uncertainties).[^raw] Marginalizing over all HOD parameters, $A_{\mathrm{lens}}$, and a point-mass contribution to $\Delta\Sigma$, the non-linear analysis achieves percent-level precision on $\Omega_m$, $\sigma_8$, and $S_8 \equiv \sigma_8\Omega_m^{0.5}$, offering a path to test reported 5–10% tensions between low-redshift lensing and CMB-normalized $\Lambda$CDM predictions.[^raw]

## Key Claims & Measurements
- With a $3\%$ prior on the multiplicative lensing bias $A_{\mathrm{lens}}$ and fixed $H_0$, $n_s$, and $w_0$, combining all three redshift bins ($z=0.3, 0.5, 0.7$) over $r_p = 0.3 - 30.0\, h^{-1}\,\mathrm{Mpc}$ yields forecast precisions of $1.9\%$ on $\Omega_m$, $2.0\%$ on $\sigma_8$, and $1.9\%$ on $S_8 \equiv \sigma_8\Omega_m^{0.5}$ after marginalizing over HOD parameters per bin and a point-mass contribution to $\Delta\Sigma$.[^raw]
- Including non-linear scales ($r_p = 0.3 - 3.0\, h^{-1}\,\mathrm{Mpc}$) improves $S_8$ precision by a factor of $\sim 1.6$ compared to a large-scale ($3.0 - 30.0\, h^{-1}\,\mathrm{Mpc}$) analysis, equivalent to increasing the survey area by a factor of $\sim 2.5 - 2.6$.[^raw]
- Tightening the $A_{\mathrm{lens}}$ prior from $3\%$ to $1\%$ improves the $S_8$ constraint by a factor of $1.7$ to $1.1\%$ precision, and increases the gain from including non-linear scales to a factor of $2.8$ in $S_8$ precision (equivalent to a factor of $7.7$ in survey area).[^raw]
- Point-mass marginalization in $\Delta\Sigma$ does not noticeably degrade cosmological parameter precision, whereas uncertainty $\ge 1\%$ in $A_{\mathrm{lens}}$ significantly degrades constraints.[^raw]
- The Gaussian process emulator achieves percent-level accuracy comparable to the projected DES Y6 statistical uncertainties.[^raw]
- In the $z=0.5$ redshift bin, using all scales in $w_{p,gg}$ yields nearly equal cosmological precision when restricting $\Delta\Sigma$ to $r_p > 3\, h^{-1}\,\mathrm{Mpc}$ versus $r_p < 3\, h^{-1}\,\mathrm{Mpc}$, providing an internal consistency check between regimes with different systematics.[^raw]

## Key Equations & Formalism
- Modified central and satellite HOD mean occupations with central incompleteness $f_{\mathrm{cen}}$:
  $$\langle N_{\mathrm{cen}}(M_h) \rangle = \frac{f_{\mathrm{cen}}}{2} \left[ 1 + \mathrm{erf} \left( \frac{\log M_h - \log M_{\mathrm{min}}}{\sigma_{\log M}} \right) \right]$$
  $$\langle N_{\mathrm{sat}}(M_h) \rangle = \frac{\langle N_{\mathrm{cen}}(M_h) \rangle}{f_{\mathrm{cen}}} \left( \frac{M_h - M_0}{M_1} \right)^\alpha$$
  where $M_h$ is the $M_{200b}$ host halo mass, $M_{\mathrm{min}}$ and $\sigma_{\log M}$ set the central mass threshold and cutoff width, and $M_0$, $M_1$, $\alpha$ parameterize the satellite occupation.[^raw]
- Environmental galaxy assembly bias parameterization:
  $$\log M_{\mathrm{min}} = \log M_{\mathrm{min},0} + Q_{\mathrm{cen}}(\tilde{\delta}^m_8 - 0.5), \qquad \log M_1 = \log M_{1,0} + Q_{\mathrm{sat}}(\tilde{\delta}^m_8 - 0.5)$$
  where $\tilde{\delta}^m_8 \in [0, 1]$ is the normalized rank of the matter overdensity in $8.0\, h^{-1}\,\mathrm{Mpc}$ top-hat spheres within a narrow mass bin, and $Q_{\mathrm{cen}}, Q_{\mathrm{sat}}$ govern central and satellite assembly bias strength.[^raw]
- Projected correlation function and GGL excess surface density:
  $$w_{p,AB}(r_p) = 2 \int_0^{\pi_{\mathrm{max}}} \xi_{AB}(r_p, \pi)\, d\pi$$
  $$\Delta\Sigma(r_p) = \Omega_m \rho_{\mathrm{crit}} \left[ \frac{2}{r_p^2} \int_0^{r_p} r' w_{p,gm}(r')\, dr' - w_{p,gm}(r_p) \right]$$
  where $\pi_{\mathrm{max}} = 100.0\, h^{-1}\,\mathrm{Mpc}$ and $\rho_{\mathrm{crit}}$ is the critical density.[^raw]
- Multiplicative lensing bias model for observational systematics:
  $$\Delta\Sigma_{\mathrm{obs}}(r_p) = A_{\mathrm{lens}} \times \Delta\Sigma_{\mathrm{true}}(r_p)$$
  where $A_{\mathrm{lens}}$ encapsulates scale-independent shear calibration and photometric redshift errors on $\Sigma_{\mathrm{crit}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_p$ | Projected comoving separation | $h^{-1}\,\mathrm{Mpc}$ |
| $\Delta\Sigma(r_p)$ | Excess surface mass density profile | $h\, M_\odot\,\mathrm{pc}^{-2}$ |
| $w_{p,gg}(r_p)$ | Projected galaxy autocorrelation function | $h^{-1}\,\mathrm{Mpc}$ |
| $S_8$ | Clustering amplitude parameter $\sigma_8\Omega_m^{0.5}$ | dimensionless |
| $n_{\mathrm{gal}}$ | Galaxy number density (fiducial $1.0 \times 10^{-3}$) | $h^3\,\mathrm{Mpc}^{-3}$ |
| $f_{\mathrm{cen}}$ | Central galaxy incompleteness factor (fiducial $0.6$) | dimensionless |
| $A_{\mathrm{con}}$ | Satellite NFW concentration scaling factor (fiducial $1.0$) | dimensionless |
| $Q_{\mathrm{cen}}, Q_{\mathrm{sat}}$ | Central and satellite environmental assembly bias parameters | dimensionless |
| $A_{\mathrm{lens}}$ | Scale-independent multiplicative lensing bias parameter | dimensionless |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for lensing | $h\, M_\odot\,\mathrm{pc}^{-2}$ |
| $M_{200b}$ | Spherical overdensity halo mass ($200\times$ mean matter density) | $h^{-1}\, M_\odot$ |
| $\tilde{\delta}^m_8$ | Normalized rank of $8.0\, h^{-1}\,\mathrm{Mpc}$ matter overdensity | dimensionless ($\in [0, 1]$) |

## Data, Mocks & Tools Used
- **AbacusCosmos** (`entities/abacuscosmos`, candidate) — 40 $w\mathrm{CDM}$ N-body simulation boxes ($1100.0\, (h^{-1}\,\mathrm{Mpc})^3$, mass resolution $10^{10}\, M_\odot$) used to build the emulator.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Halo finder (v0.99.9-RC3+) used to identify distinct halos using strict $M_{200b}$ spherical overdensity masses.[^raw]
- **Corrfunc** (`entities/corrfunc`, candidate) — Used to compute real-space $\xi_{gg}(r_p, \pi)$ and $\xi_{gm}(r_p, \pi)$ correlation functions.[^raw]
- [redMaGiC](../entities/redmagic.md) — Target colour-selected passive galaxy sample for the DES Year 6 forecast.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Target weak lensing and galaxy clustering survey for the Year 6 forecast.[^raw]
- [DES Year 3](../entities/des-y3.md) — Reference for existing $3\times 2\mathrm{pt}$ constraints and redMaGiC clustering systematics ($X_{\mathrm{lens}} \approx 0.9$).[^raw]
- [DES Year 6](../entities/des-y6.md) — Final DES data release targeted by the Fisher forecasts.[^raw]
- [redMaGiC](../entities/redmagic.md) — Colour-selected passive galaxy sample modeled with central incompleteness.[^raw]
- [Planck](../entities/planck.md) — Fiducial cosmology center for the AbacusCosmos Latin hypercube and CMB-normalized $\Lambda$CDM reference.[^raw]
- [SDSS](../entities/sdss.md) — Low-redshift benchmark for HOD parameter comparisons.[^raw]
- [BOSS](../entities/boss.md) — Source of BAO/clustering priors defining the AbacusCosmos parameter space.[^raw]
- [KiDS](../entities/kids.md) — Referenced for low-redshift cosmic shear and GGL clustering amplitude comparisons.[^raw]
- [HSC](../entities/hsc.md) — Referenced for low-redshift cosmic shear clustering amplitude comparisons.[^raw]

## Concepts Covered
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Extended with central incompleteness $f_{\mathrm{cen}}$ and concentration scaling $A_{\mathrm{con}}$ to model redMaGiC galaxies.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Modeled via environmental parameters $Q_{\mathrm{cen}}$ and $Q_{\mathrm{sat}}$ tied to $\tilde{\delta}^m_8$.[^raw]
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Primary GGL observable modeled down to $0.3\, h^{-1}\,\mathrm{Mpc}$ with point-mass and $A_{\mathrm{lens}}$ marginalization.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Used to distribute satellite galaxies with scaled concentration $A_{\mathrm{con}} c_{\mathrm{vir}}$.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — Motivation for percent-level low-redshift $S_8$ forecasts to test 5–10% discrepancies with CMB $\Lambda$CDM.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source of $\Sigma_{\mathrm{crit}}$ uncertainty parameterized by $A_{\mathrm{lens}}$ and motivation for redMaGiC selection.[^raw]
- [Covariance Estimation & Fisher Forecasts](../concepts/covariance-estimation.md) — Hybrid analytic/numerical covariances and Fisher matrix projections for DES Y6.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Complementary probe in DES $3\times 2\mathrm{pt}$ analyses.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w_0$ varied in the AbacusCosmos $w\mathrm{CDM}$ emulator space (held fixed in main Fisher forecasts).[^raw]

## Limitations & Caveats
- Forecasts assume that the unknown clustering systematic observed in DES Y3 redMaGiC galaxies ($X_{\mathrm{lens}} \approx 0.9$) is controlled in the final DES Y6 analysis at least to the level of the $A_{\mathrm{lens}}$ prior ($3\%$ fiducial, $1\%$ optimistic), and that $w_{p,gg}$ has negligible systematic uncertainty.[^raw]
- Main Fisher forecasts fix $H_0$, $n_s$, and $w_0$ while marginalizing over $\Omega_m$, $\sigma_8$, $A_{\mathrm{lens}}$, point-mass contribution, and per-bin HOD parameters.[^raw]
- Halo concentrations are assigned using Correa et al. (2015) fitting formulae rather than measured directly from AbacusCosmos due to simulation mass resolution ($10^{10}\, M_\odot$).[^raw]
- Magnitude-limited galaxy samples (used as fiducial in DES Y3 $3\times 2\mathrm{pt}$) are not explicitly modeled and would introduce larger photometric redshift uncertainties despite higher number density.[^raw]

## Key Figures
- `fig1.png` — Figure file in raw directory (caption/details in full source text).[^raw]
- `fig2.pdf` — Figure file in raw directory (caption/details in full source text).[^raw]
- `fig3.pdf` — Figure file in raw directory (caption/details in full source text).[^raw]
- `fig4d.pdf` — Figure file in raw directory (caption/details in full source text).[^raw]
- `fig5.pdf` — Figure file in raw directory (caption/details in full source text).[^raw]
- `fig6.pdf` — Figure file in raw directory (caption/details in full source text).[^raw]
- `fig7v2.pdf` — Forecast precision on $\ln \sigma_8$ as a function of minimum scale $r_{p,\mathrm{min}}$ across $z=0.3, 0.5, 0.7$, comparing fixed vs. $3\%$ $A_{\mathrm{lens}}$ prior and cluster lensing forecasts from Salcedo et al. (2020).[^raw]

[^raw]: Salcedo, Andrés N. (2022). "Exploiting non-linear scales in galaxy-galaxy lensing and galaxy clustering: A forecast for the dark energy survey." 2022MNRAS.510.5376S.
