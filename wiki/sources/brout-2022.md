---
type: Source
title: "The Pantheon+ Analysis: Cosmological Constraints"
description: "Joint cosmological and distance-ladder constraints from 1701 Type Ia supernova light curves in the Pantheon+ sample extending from z = 0.001 to 2.26."
tags: ["cosmology", "supernovae", "hubble-constant"]
aliases: ["2022ApJ...938..110B", "2202.04077"]
bibcode: "2022ApJ...938..110B"
arxiv: "2202.04077"
doi: "10.48550/arXiv.2202.04077"
year: 2022
first_author: "Brout, Dillon"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJ...938..110B"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJ...938..110B"
    title: "The Pantheon+ Analysis: Cosmological Constraints"
    author: "human:brout"
    last_modified: "2022-01-01T00:00:00Z"
---

# Brout (2022): The Pantheon+ Analysis: Cosmological Constraints

## Summary

The Pantheon+ analysis presents cosmological constraints from 1701 light curves of Type Ia supernovae (SNe Ia) spanning $z = 0.001$ to $2.26$, succeeding the original 1048-SN Pantheon compilation.[^raw] By incorporating cross-calibrated photometric systems, extending the sample down to $z = 0.001$ to overlap with primary distance indicators in Cepheid host galaxies (SH0ES), and introducing an unbinned covariance matrix, the analysis enables simultaneous constraints on the cosmic expansion history ($\Omega_M$, $w_0$, $w_a$) and the local Hubble constant ($H_0$).[^raw]

Light curves are standardized using an updated SALT2 model (SALT2-B22) within `SNANA` and converted to distance moduli via the BEAMS with Bias Corrections (BBC) framework with multi-dimensional simulation-based bias corrections and a physical dust- and color-dependent host-galaxy mass step model (BS21).[^raw] Combined with unbinned statistical and systematic covariance propagation, Pantheon+ achieves a factor of $2\times$ improvement in cosmological constraining power over the original Pantheon analysis, transitioning SN Ia cosmology from systematics-limited toward statistics-dominated.[^raw]

## Key Claims & Measurements

- **Sample scope:** 1701 cosmologically viable SN Ia light curves spanning $z = 0.001$ to $2.26$, including 277 Hubble-flow SNe Ia ($0.023 < z < 0.15$) and 42 SNe Ia in SH0ES Cepheid-calibrator host galaxies.[^raw]
- **Flat$w$CDM uncertainties (SNe Ia alone):** Statistical-plus-systematic uncertainties are $^{+0.058}_{-0.063}$ on $\Omega_M$ and $0.13$ on $w$, compared to $0.072$ and $0.22$ in the original Pantheon analysis ($w = -1.090 \pm 0.220$), representing a $2\times$ overall improvement in constraining power.[^raw]
- **Unbinned covariance impact:** Adopting an unbinned Hubble diagram and unbinned covariance matrix (rather than redshift-binned/smoothed covariance) improves cosmological uncertainty budgets by a factor of $\sim 1.5$ through systematic self-calibration.[^raw]
- **Dark energy constraints:** Constraints on $w_0$ in Flat$w_0$CDM from SNe Ia alone and from SNe Ia combined with [Planck Collaboration / CMB](../entities/planck.md) and [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) are consistent with a cosmological constant; Flat$w_0w_a$CDM constraints on $w_a$ are also reported.[^raw]
- **Hubble tension & SN systematics:** SN-related systematic uncertainties along the distance ladder are at the level of $0.3\text{ km s}^{-1}\text{ Mpc}^{-1}$, comprising less than one third of the total uncertainty in $H_0$, and cannot explain the tension between local $H_0$ measurements and early-Universe predictions.[^raw]
- **Host-galaxy sSFR step:** In the $z < 0.2$ subset with specific star-formation rate (sSFR) measurements, the sSFR step across the median is $0.031 \pm 0.011\text{ mag}$ without bias corrections, dropping to $0.008 \pm 0.011\text{ mag}$ (consistent with zero) after applying the nominal BS21 dust- and mass-based bias corrections.[^raw]
- **Redshift-subset stability:** Varying the minimum and maximum redshift bounds in Flat$\Lambda$CDM (nominal $z_{\min} = 0.01$ without SH0ES, $z_{\max} = 2.4$) yields stable $\Omega_M$ values with no evidence of the low-$z$ underdensity reported in earlier Pantheon reanalyses.[^raw]
- **Public simulation release:** 10 realistic `SNANA` simulations of the Pantheon+ dataset are released publicly to enable validation of alternative cosmological inference pipelines.[^raw]

## Key Equations & Formalism

- **Modified Tripp distance estimator (BBC):**
  $$\mu = m_B + \alpha x_1 - \beta c - M - \delta_{\rm bias} + \delta_{\rm host}$$
  where $m_B \equiv -2.5\log_{10}(x_0)$ is the SALT2 peak apparent magnitude, $x_1$ is stretch, $c$ is color, $\alpha$ and $\beta$ are global nuisance parameters, $M$ is the fiducial SN Ia absolute magnitude, $\delta_{\rm bias}$ is the simulation-derived selection bias correction, and $\delta_{\rm host}$ is the host-galaxy stellar mass step.[^raw]
- **Host-galaxy stellar mass step:**
  $$\delta_{\rm host} = \gamma \times \left(1 + e^{(M_\star - S)/\tau_{M_\star}}\right)^{-1} - \frac{\gamma}{2}$$
  where $\gamma$ is the luminosity step amplitude, $M_\star$ is the host stellar mass, $S = 10^{10}\,M_\odot$ is the nominal step location, and $\tau_{M_\star}$ is the step width.[^raw]
- **Total distance modulus uncertainty:**
  $$\sigma_{\mu,i}^2 = f(z_i,c_i,M_{\star,i})\sigma^2_{{\rm meas},i} + \sigma^2_{\rm floor}(z_i,c_i,M_{\star,i}) + \sigma^2_{{\rm lens},i} + \sigma^2_{z,i} + \sigma^2_{{\rm vpec},i}$$
  where $f(z_i,c_i,M_{\star,i})$ scales the SALT2 measurement uncertainty $\sigma_{\rm meas}$ for selection effects, $\sigma_{\rm lens} = 0.055z$ accounts for gravitational lensing, and $\sigma_z$ and $\sigma_{\rm vpec}$ propagate redshift and peculiar-velocity uncertainties.[^raw]
- **Intrinsic scatter floor:**
  $$\sigma^2_{\rm floor}(z_i,c_i,M_{\star,i}) = \sigma^2_{\rm scat}(z_i,c_i,M_{\star,i}) + \sigma^2_{\rm gray}$$
  where $\sigma_{\rm scat}$ captures modeled intrinsic brightness fluctuations and $\sigma_{\rm gray}$ is a color-independent floor tuned to bring the Hubble diagram reduced $\chi^2$ to unity.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $\mu$ | Distance modulus | mag |
| $m_B$ | SALT2 rest-frame $B$-band peak apparent magnitude ($-2.5\log_{10} x_0$) | mag |
| $x_1$ | SALT2 light-curve stretch parameter | dimensionless |
| $c$ | SALT2 light-curve color parameter (intrinsic color + dust) | mag |
| $\alpha$ | Global stretch-luminosity nuisance parameter | dimensionless |
| $\beta$ | Global color-luminosity nuisance parameter | dimensionless |
| $M$ | Fiducial SN Ia absolute magnitude | mag |
| $\delta_{\rm bias}$ | Simulation-based selection bias correction (subtracted in $\mu$) | mag |
| $\delta_{\rm host}$ | Host-galaxy stellar mass luminosity step | mag |
| $\gamma$ | Amplitude of the host-galaxy stellar mass step | mag |
| $M_\star$ | Host-galaxy stellar mass ($S = 10^{10}\,M_\odot$ nominal step) | $M_\odot$ |
| $\Omega_M$ | Present-day matter density parameter | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters ($w = P/(\rho c^2)$) | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — High-redshift SN Ia sample component.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Intermediate-redshift SN Ia sample component.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — SN Ia sample component.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-redshift SNe Ia and Cepheid host observations within $\sim 40\text{ Mpc}$.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB cosmological likelihood combined with Pantheon+.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation framework paired with BBC.[^raw]
- **SNANA** (`entities/snana`, candidate) — Light-curve fitting (SALT2-B22) and realistic survey/astrophysical simulations.[^raw]
- **Pippin** (`entities/pippin`, candidate) — Automated end-to-end SN Ia cosmology analysis pipeline.[^raw]
- **SH0ES** (`entities/shoes`, candidate) — Cepheid host distances and covariance for joint $H_0$ calibration.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — SN Ia survey sample (`DES.png`).
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SN Ia survey sample (`SDSS.png`).
- [Pan-STARRS](../entities/pan-starrs.md) — SN Ia survey sample (`PS1.png`).
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-$z$ SNe and Cepheid calibrator hosts (`HST.png`).
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB constraints.
- [CosmoSIS](../entities/cosmosis.md) — Cosmological likelihood sampler.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future large-volume SN Ia survey.
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Future space-based SN Ia survey.
- **SNANA** (`entities/snana`, candidate) — Light-curve fitter and simulation engine.
- **SH0ES** (`entities/shoes`, candidate) — Local distance-ladder Cepheid calibration.
- **Pippin** (`entities/pippin`, candidate) — Automated cosmology workflow manager.

## Concepts Covered

- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constraints on $w_0$ and $w_a$ in Flat$w_0$CDM and Flat$w_0w_a$CDM models.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Combined with Pantheon+ and CMB to tighten dark energy constraints.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Unbinned statistical and systematic covariance matrices ($C_{\rm stat} + C_{\rm syst}$) extending to $z = 0.001$.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Comparison of BBC + CosmoSIS against Bayesian Hierarchical Models (BHM).

## Limitations & Caveats

- Dominant systematic uncertainties arise from (1) SALT2 training and survey flux calibration, (2) potential redshift measurement bias floors, and (3) Milky Way dust extinction systematics, because the low-$z$ sample spans $\text{MWEBV} \le 0.2$ across the sky while high-$z$ surveys target $\text{MWEBV} < 0.05$ fields.[^raw]
- Redshift uncertainties are fixed during light-curve fitting and propagated into $\sigma_z$ in $\sigma_\mu$, which is accurate at low redshift ($z < 0.1$) rather than floating $z$ with a prior at high redshift ($z > 0.3$).[^raw]
- Improving $H_0$ precision via Cepheid-calibrated SNe Ia is limited by the $\sim 40\text{ Mpc}$ *HST* Cepheid discovery horizon, yielding only $\sim 1$ calibrator SN Ia per year.[^raw]
- Alternative Bayesian Hierarchical Model (BHM) likelihood frameworks have not yet been validated on large realistic simulations comparable to BBC + CosmoSIS.[^raw]
- Several central cosmological parameter values in the provided LaTeX source appear as unexpanded macros (e.g., `\fLCDMOMPan`, `\wPanSH`, `\HPanSH`, `\wPanPlanckBAO`, `\wwawaPan`, `\wwaHPanSH`, `\wwawaPanPlanckBAO`, `\nunique`, `\fomimprov`).[^raw]

## Key Figures

- `ommzmax.png` — Flat$\Lambda$CDM $\Omega_M$ constraints as the maximum redshift cutoff is varied (nominal $z_{\max} = 2.4$).[^raw]
- `COVMAT.pdf`, `DES.png`, `FOUND.png`, `HST.png`, `LOWZ.png`, `OMOL.png`, `PS1.png`, `SDSS.png`, `SNLS.png`, `changemudif.png`, `dipole_vs_z_20-deg-of-cold-dipole2M++.png`, `dipole_vs_z_20-deg-of-neg-dipole2M++.png`, `hd_wsh0es.png`, `hdres.png` — Additional figure files present in the raw figure bundle (captions not included in the provided text excerpt).[^raw]

[^raw]: Brout, Dillon (2022). "The Pantheon+ Analysis: Cosmological Constraints." 2022ApJ...938..110B.
