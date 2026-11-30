---
type: Source
title: "Probing baryonic feedback using fast radio bursts and galaxy surveys"
description: "Explores using fast radio burst dispersion measures cross-correlated with spectroscopic galaxy surveys, modeled within Hybrid Effective Field Theory (HEFT), to place priors on baryonic feedback for Stage IV cosmic shear surveys."
tags: ["cosmology", "baryonic-feedback", "fast-radio-bursts"]
aliases: ["2026arXiv261118512E", "2611.18512"]
bibcode: "2026arXiv261118512E"
arxiv: "2611.18512"
doi: "10.48550/arXiv.2611.18512"
year: 2026
first_author: "Ebina, Haruki"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv261118512E"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv261118512E"
    title: "Probing baryonic feedback using fast radio bursts and galaxy surveys"
    author: "human:ebina"
    last_modified: "2026-01-01T00:00:00Z"
---

# Ebina (2026): Probing baryonic feedback using fast radio bursts and galaxy surveys

## Summary

Stage IV cosmic shear surveys—including Euclid, Rubin Observatory's LSST, and the Nancy Grace Roman Space Telescope—will achieve high statistical precision that makes them susceptible to biases from baryonic feedback on the matter power spectrum.[^raw] To avoid both cosmological parameter bias and inflated uncertainties from overly flexible feedback models, external probes of ionized gas are needed on the intermediate scales relevant to weak lensing.[^raw] This paper investigates how dispersion measures (DMs) from Fast Radio Bursts (FRBs), which integrate the line-of-sight free electron density, can provide priors on baryonic feedback when cross-correlated with galaxy surveys.[^raw]

The authors cast the FRB DM auto-power spectrum ($C_\ell^{DD}$) and DM-galaxy cross-power spectrum ($C_\ell^{Dg}$) into the same large-scale structure modeling framework as galaxy clustering ($P_\ell^{gg}$), using Hybrid Effective Field Theory (HEFT) extended with a Padé damping term $k^2 P_{\rm lin}/[1+(kR)^2]$ to capture baryonic suppression up to $k \approx 1\,h\,\mathrm{Mpc}^{-1}$.[^raw] Because free electrons trace the diffuse ionized phase hosting nearly $90\%$ of low-redshift baryons with linear Eulerian bias $b_{1,e}^E \approx 1$ and small higher-order biases, HEFT allows the electron, galaxy, and cosmic shear observables to share a common set of nuisance parameters and theoretical basis while accounting for electron-matter decorrelation ($r_{em}$).[^raw] Using Fisher forecasts alongside DESI-like spectroscopic galaxy samples (BGS and LGE) and FLAMINGO hydrodynamical simulations, the paper evaluates the requirements on FRB number densities, redshift distributions, and small-scale modeling needed to constrain the matter power spectrum suppression $S(k) = P_{\rm full}(k)/P_{\rm dmo}(k)$.[^raw]

## Key Claims & Measurements

- Next-generation FRB surveys (DSA, CHORD, SKA) are projected to detect $\mathcal{O}(10^4)$ localized FRBs per year, up from $\mathcal{O}(100)$ per year in current surveys.[^raw]
- The fiducial FRB redshift distribution is modeled as $dN/dz \propto z^2 \exp[-z/z_0]$ with $z_0 = 0.2$, yielding a mean redshift $\langle z \rangle = 3 z_0 = 0.6$, a median $z_{\rm med} \simeq 2.67406\,z_0 \simeq 0.535$, and a tail extending past $z \sim 2$.[^raw]
- At $z \lesssim 3$, diffuse ionized gas hosts nearly $90\%$ of baryons, and at $z < 1$ the ionized baryon fraction satisfies $f_e(z)/f_{e,0} \approx 1$.[^raw]
- Adopting a per-burst DM noise rms of $\sigma_D = 100\,\mathrm{pc\,cm^{-3}}$ (dominated by host-galaxy and circumburst plasma), FRB shot noise $N_\ell^{DD}$ exceeds the auto-power signal $C_\ell^{DD}$ above $\ell \approx 400$ even for an effective FRB density of $\bar{n}_{\rm FRB} = 10\,\mathrm{deg}^{-2}$.[^raw]
- For DESI BGS ($z = 0.2$) and LGE ($z = 0.5$), the scale $k = 0.3\,h\,\mathrm{Mpc}^{-1}$ where $\bar{n}P_0 \simeq 1$ corresponds to $\ell \approx 200$ and $\ell \approx 400$, respectively; both regimes remain FRB-noise dominated for $\bar{n}_{\rm eff} \lesssim 10\,\mathrm{deg}^{-2}$, while the galaxy samples themselves are sample-variance limited on clustering scales.[^raw]
- In HEFT, the lowest-order decorrelation factors $P_{i1}P_{j1}/P_{11}^2 - P_{ij}/P_{11}$ reach $\mathcal{O}(0.1\text{--}1)$ by $k \simeq 0.3\,h\,\mathrm{Mpc}^{-1}$, meaning $r_{em} \approx 1$ places tight limits on electron bias parameters $b_{i,e}$.[^raw]
- A Gaussian high-$k$ cutoff at $k_d = 2\,h\,\mathrm{Mpc}^{-1}$ mimics the $P_{ee}/P_{mm}$ suppression in the fiducial FLAMINGO `L1_m9` model at $z = 0.2$ and $0.5$ and damps $C_\ell^{DD}$ by tens of percent at $\ell = 100$, whereas the fiducial conservative damping scale $\Lambda = 10\,h\,\mathrm{Mpc}^{-1}$ suppresses $C_\ell^{DD}$ by $\sim 10\%$ ($>10\%$) at $\ell \approx 1000$.[^raw]

## Key Equations & Formalism

- **FRB Dispersion Measure (DM) Field:**
  $$D(\hat{\mathbf{n}}) = \int_0^{\chi_f} d\chi \, \bar{n}_e^{\rm com}(z)\,(1+z)(1 + \delta_e(\hat{\mathbf{n}}, z)) = \int_0^{\chi_f} d\chi \, W_D(\chi)(1 + \delta_e(\hat{\mathbf{n}}, z))$$
  where $\hat{\mathbf{n}}$ is the line-of-sight direction, $\chi$ is comoving distance ($\chi_f$ to the FRB), $\bar{n}_e^{\rm com}(z)$ is the comoving mean free electron density, $\delta_e$ is the free electron overdensity, and $W_D(\chi)$ is the DM kernel.[^raw]

- **DM Angular Auto-Power Spectrum (Single FRB Redshift, Limber Approximation):**
  $$C_\ell^{DD} = \bar{n}_{e,0}^2 \int_0^{\chi_f} d\chi \, \frac{(1+z)^2}{\chi^2} \, \left(\frac{f_e(z)}{f_{e,0}}\right)^2 P_{ee}\left(k=\frac{\ell+1/2}{\chi}, z\right)$$
  where $\bar{n}_{e,0} = \bar{n}_e^{\rm com}(z=0)$, $f_e(z)$ is the fraction of baryons in diffuse ionized gas, and $P_{ee}(k,z)$ is the 3D electron auto-power spectrum; shot noise is $N_\ell^{DD} = \sigma_D^2 / \bar{n}_{\rm FRB}$.[^raw]

- **DM–Galaxy Cross-Power Spectrum (Narrow Galaxy Shell at $z_g$):**
  $$C_\ell^{Dg} = \bar{n}_{e}^{\rm com}(z_g) \, \frac{1 + z_g}{\chi_g^2} \, P_{ge}\left(k=\frac{\ell+1/2}{\chi_g}, z_g\right)$$
  where $\chi_g$ is the comoving distance to $z_g$ and $P_{ge}$ is the 3D galaxy–electron cross-spectrum.[^raw]

- **HEFT Tracer Power Spectrum with Padé Baryonic Suppression:**
  $$P^{AB}(k) = P_{11} + \sum_i (b_i^A+b_i^B) P_{1i} + \sum_{ij} b_i^Ab_j^B P_{ij} - \frac{1}{4}\left(b_\nabla^A+b_\nabla^B\right) \frac{k^2 P_{\rm lin}}{1+(kR)^2} + \cdots$$
  where $i,j \in \{\delta, \delta^2, s\}$ index Lagrangian bias operators, $P_{ij}(k)$ are N-body component spectra, $b_\nabla$ captures the leading baryonic feedback response, and $R$ is the Padé scale parameter.[^raw]

- **Matter Power Spectrum Suppression from Electron–Matter Cross-Spectrum:**
  $$S(k) \equiv \frac{P_{\rm full}(k)}{P_{\rm dmo}(k)} \simeq (1-f_b)^2 + 2\tilde{f}_b\frac{P_{em}}{P_{\rm dmo}} - \tilde{f}_b^2 \left( \frac{P_{em}}{P_{\rm dmo}} \right)^2$$
  where $f_b \simeq 0.16$ is the cosmic baryon fraction, $f_\star$ is the stellar fraction, and $\tilde{f}_b = f_b / (1 - f_\star)$ ($\tilde{f}_b^2 \approx 0.025$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $D(\hat{\mathbf{n}})$ | FRB dispersion measure along direction $\hat{\mathbf{n}}$ | $\mathrm{pc\,cm^{-3}}$ |
| $\bar{n}_e^{\rm com}(z)$ | Comoving mean free electron density | $\mathrm{cm^{-3}}$ (comoving) |
| $\delta_e$ | Free electron density contrast | dimensionless |
| $f_e(z)$ | Fraction of baryons in diffuse ionized gas | dimensionless |
| $\sigma_D$ | Per-burst DM noise rms (host/circumburst dominated) | $\mathrm{pc\,cm^{-3}}$ |
| $\bar{n}_{\rm FRB}$ | Effective angular number density of FRBs | $\mathrm{deg}^{-2}$ |
| $C_\ell^{DD}, N_\ell^{DD}$ | FRB DM angular auto-power spectrum and white shot noise | $(\mathrm{pc\,cm^{-3}})^2\,\mathrm{sr}$ |
| $C_\ell^{Dg}$ | FRB DM–galaxy angular cross-power spectrum | $\mathrm{pc\,cm^{-3}}\,\mathrm{sr}$ |
| $b_i^X$ | Lagrangian bias parameters ($i \in \{\delta, \delta^2, s\}$) for tracer $X$ | dimensionless |
| $b_\nabla^X$ | Derivative / baryonic feedback bias parameter | $h^{-2}\,\mathrm{Mpc}^2$ |
| $R$ | Padé damping scale for baryonic feedback | $h^{-1}\,\mathrm{Mpc}$ |
| $r_{em}$ | Electron–matter cross-correlation coefficient | dimensionless |
| $S(k)$ | Matter power spectrum suppression ratio $P_{\rm full}(k)/P_{\rm dmo}(k)$ | dimensionless |
| $f_b, f_\star$ | Cosmic baryon fraction and stellar fraction | dimensionless |

## Data, Mocks & Tools Used

- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulation suite (including fiducial `L1_m9` and feedback variants) used to fit $P_{ee}$ with HEFT and compare $P_{ee}/P_{mm}$ suppression at $z = 0.2$ and $0.5$.[^raw]
- [DESI](../entities/desi.md) — Bright Galaxy Survey (BGS) and Luminous Galaxy Sample (LGE) redshift distributions and number densities used as representative spectroscopic galaxy samples for DM–galaxy cross-correlations.[^raw]
- **velocileptors** (`entities/velocileptors`, candidate) — Lagrangian perturbation theory code used in HEFT basis for galaxy clustering modeling.[^raw]
- [HaloFit](../entities/halofit.md) — Used to extrapolate non-linear matter spectra beyond $k = 3.5\,h\,\mathrm{Mpc}^{-1}$.[^raw]

## Entities Mentioned

- [Euclid](../entities/euclid.md) — Stage IV cosmic shear survey motivating external baryonic feedback priors.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV cosmic shear survey motivating external baryonic feedback priors.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Stage IV cosmic shear survey motivating external baryonic feedback priors.[^raw]
- [DESI](../entities/desi.md) — Source of spectroscopic galaxy samples (BGS and LGE) for cross-correlation forecasts.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulations used to calibrate and test the HEFT electron power spectrum model.[^raw]
- **CHIME** (`entities/chime`, candidate) — Current-generation FRB survey.[^raw]
- **Deep Synoptic Array (DSA)** (`entities/dsa`, candidate) — Next-generation localized FRB survey.[^raw]
- **CHORD** (`entities/chord`, candidate) — Next-generation localized FRB survey.[^raw]
- **Square Kilometre Array (SKA)** (`entities/ska`, candidate) — Next-generation localized FRB survey.[^raw]
- **velocileptors** (`entities/velocileptors`, candidate) — Perturbation theory code for Lagrangian bias modeling.[^raw]
- [HaloFit](../entities/halofit.md) — Non-linear matter power spectrum fitting formula used for high-$k$ extrapolation.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Suppression of the matter power spectrum $S(k)$ due to AGN/supernova feedback, modeled via $b_\nabla$ and Padé scale $R$ and constrained via FRB DMs.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary Stage IV weak-lensing observable requiring external priors on baryonic feedback.[^raw]
- [Halo Model](../concepts/halo-model.md) — Perturbative/N-body Hybrid Effective Field Theory (HEFT) framework and `HaloFit` extrapolation used to model $P_{ee}$, $P_{ge}$, and $P_{gg}$.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Mentioned in joint galaxy clustering/lensing analyses and counterterm analogies ($C_\ell^{D\kappa}$).[^raw]
- [Covariance Estimation and Fisher Forecasts](../concepts/covariance-estimation.md) — Fisher forecasting methodology and optimal redshift weighting for $C_\ell^{Dg}$ variance minimization.[^raw]
- **Fast Radio Burst Dispersion Measure** (`concepts/frb-dispersion-measure`, candidate) — Integrated line-of-sight electron density observable $D(\hat{\mathbf{n}})$ and its angular auto- and cross-spectra.[^raw]
- **Kinematic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — Complementary ionized-gas probe of baryonic feedback discussed alongside FRBs.[^raw]

## Limitations & Caveats

- The FRB redshift distribution $dN/dz$ for next-generation surveys is highly uncertain and parameterized by a single fiducial form ($z_0 = 0.2$).[^raw]
- The per-burst DM scatter $\sigma_D \approx 100\,\mathrm{pc\,cm^{-3}}$ carries sizeable sample-dependent uncertainties and may evolve with redshift.[^raw]
- Because of the $\chi^{-2}$ weighting in the Limber integral, $C_\ell^{DD}$ is strongly sensitive to poorly known small-scale (high-$k$, low-$z$) electron clustering; the analysis relies on `HaloFit` extrapolation above $k = 3.5\,h\,\mathrm{Mpc}^{-1}$ and a conservative Gaussian damping at $\Lambda = 10\,h\,\mathrm{Mpc}^{-1}$, while setting non-linear electron biases and shot noise $N_{ee}$ to zero.[^raw]
- Converting $P_{em}$ constraints to matter power spectrum suppression $S(k)$ assumes ionized electrons trace baryons up to a stellar fraction correction $f_\star$ and that $r_{bc} \simeq 1$ with negligible feedback impact on CDM.[^raw]

## Key Figures

- `survey_overview.pdf` — Compares DESI BGS/LGE and fiducial FRB $dN/dz$, galaxy $P_0$ signal-to-noise vs. shot noise, and $C_\ell^{DD}$ vs. FRB shot noise $N_\ell^{DD}$ at $\bar{n}_{\rm eff} = 1$ and $10\,\mathrm{deg}^{-2}$.[^raw]
- `heft_basis_decorrelation_z.pdf` — Shows the lowest-order HEFT contributions to the electron–matter cross-correlation coefficient $r_{em}$ as a function of $k$ and $z$.[^raw]
- `flamingo_pee_over_pmm.pdf` — Compares $P_{ee}/P_{mm}$ across FLAMINGO feedback variants at $z = 0.2$ and $0.5$ against the fiducial HEFT joint fit and a $k_d = 2\,h\,\mathrm{Mpc}^{-1}$ Gaussian damping curve.[^raw]
- `dm_cdd_combined.pdf` — Illustrates the damping of $C_\ell^{DD}$ from high-$k$ filtering of $P_{ee}$ and shows $(1/C_\ell)dC_\ell/dz$ and $(1/C_\ell)dC_\ell/d\ln k$ for $z_F = 0.3$.[^raw]
- `dm_cl_kcontent_bgsdz0p2.pdf` — Compares scale information content across $C_\ell^{D\kappa}$, $C_\ell^{Dg}$, and $C_\ell^{DD}$ (referenced in the raw directory).[^raw]
- `dm_kappa_pmm_case1_kmatch3p5_nsrc27.pdf` — Forecast figure from the raw directory.[^raw]
- `dm_ksz_gal_kz_kernel_fisher_combined.pdf` — Combined FRB/kSZ/galaxy Fisher forecast figure from the raw directory.[^raw]
- `srd_ladder_shotlast_bgsdef_pt_pmm_compact.pdf` — Survey requirements / shot-noise ladder forecast figure from the raw directory.[^raw]

[^raw]: Ebina, Haruki (2026). "Probing baryonic feedback using fast radio bursts and galaxy surveys." 2026arXiv261118512E.
