---
type: Source
title: "KiDS-1000: Combined halo-model cosmology constraints from galaxy abundance, galaxy clustering, and galaxy-galaxy lensing"
description: "Joint 2x2pt+SMF halo-model cosmological analysis of KiDS-1000 galaxy-galaxy lensing, galaxy clustering, and the stellar mass function, constraining S_8 and Omega_m down to non-linear scales."
tags: ["cosmology", "weak-lensing", "halo-model"]
aliases: ["2023A&A...675A.189D", "2210.03110"]
bibcode: "2023A&A...675A.189D"
arxiv: "2210.03110"
doi: "10.1051/0004-6361/202245158"
year: 2023
first_author: "Dvornik, Andrej"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023A&A...675A.189D"
sources:
  - id: "raw"
    resource: "../../raw/2023A&A...675A.189D"
    title: "KiDS-1000: Combined halo-model cosmology constraints from galaxy abundance, galaxy clustering, and galaxy-galaxy lensing"
    author: "human:dvornik"
    last_modified: "2023-01-01T00:00:00Z"
---

# Dvornik (2023): KiDS-1000: Combined halo-model cosmology constraints from galaxy abundance, galaxy clustering, and galaxy-galaxy lensing

## Summary
This paper presents flat $\Lambda$CDM cosmological constraints from a joint `2x2pt+SMF` analysis combining galaxy abundance (the stellar mass function), galaxy clustering, and galaxy-galaxy lensing in the fourth data release of the Kilo-Degree Survey ([KiDS](../entities/kids.md), KiDS-1000)[^raw]. The foreground lens sample is the magnitude-limited KiDS-Bright galaxy sample ($r < 19.8$), which combines 9-band optical-to-near-infrared photometry with `ANNz2` neural-network photometric redshifts and stellar masses trained on the $180\ \mathrm{deg}^2$ overlap with the spectroscopic [GAMA](../entities/gama.md) survey, while the faint KiDS-1000 source sample provides calibrated weak-lensing measurements[^raw].

To extract cosmological information from non-linear scales typically excluded in linear-bias analyses, the authors combine a flexible conditional stellar mass function halo occupation distribution (HOD) framework with an $N$-body simulation-calibrated [Halo Model](../concepts/halo-model.md)[^raw]. The model incorporates scale-dependent non-linear halo bias and halo exclusion calibrated on [Dark Emulator](../entities/dark-emulator.md), free halo concentration parameters to marginalize over [Baryonic Feedback](../concepts/baryonic-feedback.md), nuisance parameters for [Assembly Bias](../concepts/assembly-bias.md), and a full analytical covariance matrix including cross-covariances between the stellar mass function and two-point statistics[^raw].

The resulting constraints on $S_8$ and $\Omega_{\mathrm{m}}$ are comparable in precision to, and consistent with, `3x2pt` analyses that include [Cosmic Shear](../concepts/cosmic-shear.md), demonstrating the constraining power of non-linear scales when modelled with an improved halo model[^raw]. The authors also show that allowing non-Poissonian scatter in the satellite galaxy occupation distribution significantly improves the goodness of fit and reveals sensitivity of $S_8$ at the $\sim 1\sigma$ level to the mass dependence of satellite stochasticity[^raw].

## Key Claims & Measurements
- In the fiducial flat $\Lambda$CDM `2x2pt+SMF` analysis, the authors constrain $S_8 = \sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3} = 0.773^{+0.028}_{-0.030}$ and $\Omega_{\mathrm{m}} = 0.290^{+0.021}_{-0.017}$[^raw].
- Using the Hellinger distance as a tension metric, the fiducial $S_8$ constraint exhibits a $1.9\sigma$ tension with [Planck](../entities/planck.md) 2018 CMB measurements[^raw].
- Varying the width of the satellite galaxy distribution via a free Poisson parameter $\mathcal{P}$ reveals a strong preference for sub-Poissonian variance, improving the reduced $\chi^2$ by $0.18$ and increasing the $p$-value by $0.25$ compared to a fixed Poisson distribution ($\mathcal{P} = 1$)[^raw].
- Fitting a power-law mass-dependent satellite Poisson parameter $\mathcal{P}(M) = A (M / M_{\mathrm{piv}})^B$ to GAMA group data (using dynamical mass $M = M_{\mathrm{dyn}}$) yields $A = 0.43$, $B = 0.39$, and $M_{\mathrm{piv}} = 12.54$[^raw].
- Adopting this extended $\mathcal{P}(M)$ model in the `2x2pt+SMF` analysis (with $A$ and $B$ fixed to the GAMA fit and $M_{\mathrm{piv}}$ free) yields $p(\chi^2 | \nu_{\mathrm{eff}}) = 0.19$, $S_8 = 0.718^{+0.045}_{-0.040}$ ($1.3\sigma$ lower than fiducial), and $\Omega_{\mathrm{m}} = 0.276^{+0.024}_{-0.021}$ ($0.7\sigma$ lower than fiducial)[^raw].

## Key Equations & Formalism
- **Central/satellite decomposition of galaxy-galaxy and galaxy-matter power spectra**:
  $$P_{\mathrm{gg}}(k) = A^{2}_{\mathrm{c}} P_{\mathrm{cc}}(k) + 2 A_{\mathrm{c}} A_{\mathrm{s}} P_{\mathrm{cs}}(k) + A^{2}_{\mathrm{s}} P_{\mathrm{ss}}(k)$$
  $$P_{\mathrm{gm}}(k) = A_{\mathrm{c}} P_{\mathrm{cm}}(k) + A_{\mathrm{s}} P_{\mathrm{sm}}(k)$$
  where $A_{\mathrm{c}} = \overline{n}_{\mathrm{c}}/\overline{n}_{\mathrm{g}}$ and $A_{\mathrm{s}} = \overline{n}_{\mathrm{s}}/\overline{n}_{\mathrm{g}} = 1 - A_{\mathrm{c}}$ are the central and satellite galaxy fractions, and $P_{\mathrm{xy}}(k)$ are the central (`c`), satellite (`s`), and matter (`m`) power spectra[^raw].
- **Halo mass function**:
  $$n(M) = \frac{\overline{\rho}_{\mathrm{m}}}{M^{2}} \nu f(\nu) \frac{\mathrm{d} \ln \nu}{\mathrm{d} \ln M}$$
  where $\nu = \delta_{\mathrm{c}} / \sigma(M)$ is the peak height, $\delta_{\mathrm{c}}$ is the spherical-collapse critical overdensity, $\sigma(M)$ is the mass variance, $\overline{\rho}_{\mathrm{m}} = \Omega_{\mathrm{m},0} \rho_{\mathrm{crit}}$ is the mean matter density, and $f(\nu)$ follows the Tinker et al. (2010) fitting function[^raw].
- **1-halo satellite-satellite power spectrum with satellite stochasticity**:
  $$P^{\mathrm{1h}}_{\mathrm{ss}}(k) = \mathcal{P} \int_{0}^{\infty} \mathcal{H}_{\mathrm{s}}^{2}(k, M) \, n(M) \, \mathrm{d} M$$
  where $\mathcal{H}_{\mathrm{s}}(k, M) = (\langle N_{\mathrm{s}} \vert M \rangle / \overline{n}_{\mathrm{s}}) \tilde{u}_{\mathrm{s}}(k \vert M)$ is the normalized satellite profile in Fourier space and $\mathcal{P}$ parameterizes deviations from Poisson satellite variance[^raw].
- **Mass-dependent satellite Poisson parameter (extended model)**:
  $$\mathcal{P}(M) = A \left(\frac{M}{M_{\mathrm{piv}}} \right)^{B}$$
  where $A$ and $B$ are calibrated from GAMA group measurements and $M_{\mathrm{piv}}$ accounts for the relation between dynamical mass and lensing halo mass[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Structure growth parameter, $\sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3}$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\ h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $h$ | Dimensionless Hubble parameter, $H_0 / (100\ \mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $M$ | Halo mass enclosed within $r_{\Delta}$ at $\Delta = 200$ times $\overline{\rho}_{\mathrm{m}}$ | $h^{-1}\,M_\odot$ |
| $\overline{\rho}_{\mathrm{m}}$ | Present-day mean matter density of the Universe | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $n(M)$ | Halo mass function | $h^3\,\mathrm{Mpc}^{-3}\,M^{-1}$ |
| $\nu$ | Peak height, $\delta_{\mathrm{c}} / \sigma(M)$ | dimensionless |
| $\langle N_{\mathrm{x}} \vert M \rangle$ | Mean occupation of centrals (`c`), satellites (`s`), or all galaxies (`g`) at mass $M$ | dimensionless |
| $A_{\mathrm{c}}, A_{\mathrm{s}}$ | Central and satellite galaxy fractions ($\overline{n}_{\mathrm{c}}/\overline{n}_{\mathrm{g}}$, $\overline{n}_{\mathrm{s}}/\overline{n}_{\mathrm{g}}$) | dimensionless |
| $P_{\mathrm{gg}}(k), P_{\mathrm{gm}}(k)$ | 3D galaxy-galaxy and galaxy-matter power spectra | $h^{-3}\,\mathrm{Mpc}^3$ |
| $\mathcal{P}$ | Satellite Poisson variance parameter ($\mathcal{P}=1$ for Poisson) | dimensionless |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — KiDS-1000 ($>1000\ \mathrm{deg}^2$, 9-band optical-to-NIR imaging) provides both the KiDS-Bright lens sample and the faint background source sample for galaxy-galaxy lensing[^raw].
- [GAMA](../entities/gama.md) — $180\ \mathrm{deg}^2$ spectroscopic overlap ($r < 19.8$) used to train `ANNz2` photometric redshifts and stellar masses for KiDS-Bright and to measure $\mathcal{P}(M_{\mathrm{dyn}})$[^raw].
- [Dark Emulator](../entities/dark-emulator.md) — $N$-body simulation suite used to calibrate the non-linear halo bias and halo exclusion prescriptions in the analytical halo model[^raw].
- `ANNz2`, `hmf`, `astropy`, `numpy`, `scipy`, `matplotlib`, `chainconsumer`, and `CosmoHub` — software and data-validation infrastructure used for photo-$z$ estimation, halo mass function calculations, MCMC plotting, and covariance matrix validation[^raw].

## Entities Mentioned
- [KiDS](../entities/kids.md) — Primary imaging survey (KiDS-1000) supplying lens and source samples[^raw].
- [GAMA](../entities/gama.md) — Spectroscopic calibration survey for KiDS-Bright redshifts, stellar masses, and group satellite statistics[^raw].
- [Dark Emulator](../entities/dark-emulator.md) — Simulation-based emulator providing the non-linear halo bias and halo exclusion calibration[^raw].
- [Planck](../entities/planck.md) — CMB reference dataset used to quantify the $1.9\sigma$ $S_8$ tension[^raw].
- [DES](../entities/des.md) — Cited via [DES Y1](../entities/des-y1.md) and [DES Y3](../entities/des-y3.md) `3x2pt` cosmological analyses for comparison[^raw].
- [HSC](../entities/hsc.md) — Cited for complementary emulator-based `2x2pt` halo-model cosmology constraints[^raw].
- [BOSS / eBOSS](../entities/boss.md) — Cited for spectroscopic galaxy clustering and BAO/cosmological concordance constraints[^raw].

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Core analytical framework upgraded with non-linear halo bias and halo exclusion[^raw].
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Conditional stellar mass function HOD connecting galaxies to dark matter haloes, including non-Poisson satellite scatter $\mathcal{P}$[^raw].
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2010) mass function used to weight central and satellite occupations[^raw].
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing observable combined with clustering and SMF in `2x2pt+SMF`[^raw].
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — One-point galaxy abundance observable used to break galaxy-halo degeneracy[^raw].
- [NFW Profile](../concepts/nfw-profile.md) — Spherical dark matter halo density profile adopted in the 1-halo and 2-halo terms[^raw].
- [S8 Tension](../concepts/s8-tension.md) — $1.9\sigma$ discrepancy in $S_8$ relative to Planck 2018[^raw].
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Accounted for by leaving the dark matter halo concentration parameter free[^raw].
- [Assembly Bias](../concepts/assembly-bias.md) — Marginalized over via nuisance parameters in the halo model[^raw].
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Discussed as a systematic for future joint combinations with cosmic shear[^raw].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — GAMA-trained `ANNz2` redshifts for KiDS-Bright lenses and calibrated source redshifts[^raw].
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior sampling of cosmological and HOD parameters[^raw].
- [Covariance Estimation](../concepts/covariance-estimation.md) — Full analytical covariance matrix including cross-covariance between SMF and two-point statistics[^raw].
- [Cosmic Shear](../concepts/cosmic-shear.md) — Discussed as a complementary probe in `3x2pt` analyses[^raw].

## Limitations & Caveats
- The fiducial model assumes a mass-independent satellite Poisson parameter $\mathcal{P}$; introducing a GAMA-calibrated mass dependence $\mathcal{P}(M)$ shifts $S_8$ downward by $1.3\sigma$ (to $0.718^{+0.045}_{-0.040}$), demonstrating $\sim 1\sigma$ sensitivity to satellite stochasticity modelling[^raw].
- The empirical $\mathcal{P}(M_{\mathrm{dyn}})$ relation measured in GAMA is sensitive to the group membership selection threshold (e.g., groups with $\ge 5$ members), and may also depend on stellar mass[^raw].
- Baryonic feedback is absorbed solely by freeing the halo concentration parameter rather than explicitly modelling gas physics or joint Sunyaev-Zel'dovich observables[^raw].
- The analysis assumes a flat $\Lambda$CDM cosmology with fixed negligible neutrino mass and dark-matter-only NFW base profiles modulated by nuisance parameters[^raw].

## Key Figures
- `smf_data.pdf` — Stellar mass function measurements and halo-model fits[^raw].
- `esd_data.pdf` — Galaxy-galaxy lensing excess surface density measurements and model fits[^raw].
- `corner_S8.pdf` — Posterior contours for $S_8$ and $\Omega_{\mathrm{m}}$[^raw].
- `corner_S8_summary_1.pdf` — Comparison summary of $S_8$ constraints across probes and literature[^raw].
- `corner_S8_summary_2.pdf` — Extended comparison summary of $S_8$ constraints across model variants[^raw].
- `corner.pdf` — Full posterior parameter corner plot including extended $\mathcal{P}(M)$ model results[^raw].
- `poisson_gama.pdf` — GAMA-measured satellite Poisson parameter $\mathcal{P}(M_{\mathrm{dyn}})$ showing sub-Poisson to super-Poisson transition and sensitivity to group selection criteria[^raw].
- `smhm.pdf` — Stellar-to-halo mass relation constraints from the conditional stellar mass function[^raw].
- `mag_ia_alt.pdf` — Systematic checks for magnification and intrinsic alignment variants[^raw].
- `selection_update.pdf` — Sample selection and calibration diagnostic[^raw].
- `chi_dist.pdf` — Goodness-of-fit $\chi^2$ distribution diagnostic[^raw].
- `chi_dist_parts_2.pdf` — Breakdown of $\chi^2$ contributions across observables[^raw].
- `corner_S8_d.pdf` — $S_8$ posterior comparison for data-vector/scale variants[^raw].
- `corner_S8_prior.pdf` — Sensitivity of $S_8$ constraints to prior choices[^raw].
- `random3.pdf` — Random-catalogue / systematic null test diagnostic[^raw].

[^raw]: Dvornik, Andrej (2023). "KiDS-1000: Combined halo-model cosmology constraints from galaxy abundance, galaxy clustering, and galaxy-galaxy lensing." 2023A&A...675A.189D.
