---
type: Source
title: "Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results"
description: "Final nine-year WMAP cosmological parameter constraints alone and combined with high-l CMB, BAO, H0, and SNLS3 data, confirming the six-parameter flat LCDM model and bounding extensions."
tags: ["cosmology", "cosmic-microwave-background", "cosmological-parameters"]
aliases: ["2013ApJS..208...19H", "1212.5226"]
bibcode: "2013ApJS..208...19H"
arxiv: "1212.5226"
doi: "10.1088/0067-0049/208/2/19"
year: 2013
first_author: "Hinshaw, G."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJS..208...19H"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJS..208...19H"
    title: "Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results"
    author: "human:hinshaw"
    last_modified: "2013-01-01T00:00:00Z"
---

# Hinshaw (2013): Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results

## Summary
This paper presents the final nine-year cosmological parameter constraints from the [WMAP](../entities/wmap.md) mission, analyzed both independently and in combination with external cosmological data sets.[^raw] Compared to the seven-year release, the nine-year likelihood code replaces the MASTER $l>32$ TT spectrum estimate with an optimally estimated quadratic-estimator power spectrum from template-cleaned V- and W-band maps outside the KQ85y9 sky mask, while retaining the Blackwell-Rao Gibbs estimator for $l \le 32$ TT and the MASTER/pixel-space likelihoods for TE, EE, and BB polarization.[^raw] External data sets incorporated into the Markov Chain Monte Carlo (MCMC) parameter analyses include small-scale CMB temperature and lensing measurements from [ACT](../entities/act.md) and [SPT](../entities/spt-sz.md) (denoted `eCMB`), [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) (BAO) measurements from 6dFGS, [SDSS](../entities/sdss.md), [BOSS](../entities/boss.md), and WiggleZ, the local Hubble constant measurement from [HST](../entities/hst.md) Cepheids and Type Ia supernovae, and (for dark energy equation-of-state models) the SNLS3 supernova sample.[^raw]

The nine-year [WMAP](../entities/wmap.md) data alone and all tested external combinations remain well fit by the minimal six-parameter flat $\Lambda$CDM model with Gaussian, adiabatic initial perturbations.[^raw] Combining [WMAP](../entities/wmap.md) with `eCMB`, BAO, and $H_0$ determines $\Omega_b h^2$, $\Omega_c h^2$, and $\Omega_\Lambda$ each to $\sim 1.5\%$ precision, measures the primordial spectrum amplitude to within $3\%$, and establishes a $5\sigma$ detection of primordial spectral tilt.[^raw] Extensions beyond the six-parameter model—including tensor modes, spatial curvature, summed neutrino mass, effective relativistic species, primordial helium abundance, and cosmological birefringence—yield no significant evidence for deviations from $\Lambda$CDM, and the nine-year [WMAP](../entities/wmap.md) data reduce the allowable six-dimensional $\Lambda$CDM parameter volume by a factor of $68,000$ relative to pre-WMAP CMB measurements (and by an additional factor of $27$ when combined with `eCMB`, BAO, and $H_0$).[^raw]

## Key Claims & Measurements
- **Six-parameter $\Lambda$CDM volume compression:** The nine-year [WMAP](../entities/wmap.md) data decrease the allowable volume of the six-dimensional $\Lambda$CDM parameter space by a factor of $68,000$ relative to pre-WMAP CMB measurements; adding `eCMB`, BAO, and $H_0$ reduces the volume by an additional factor of $27$.[^raw]
- **Matter and dark energy densities:** Combining [WMAP](../entities/wmap.md) with `eCMB`, BAO, and $H_0$ determines $\Omega_b h^2$, $\Omega_c h^2$, and $\Omega_\Lambda$ each to a precision of $\sim 1.5\%$.[^raw]
- **Primordial power spectrum:** The amplitude of the primordial spectrum is measured to within $3\%$, and a tilt in the primordial spectrum is detected at the $5\sigma$ level.[^raw]
- **Matter fluctuation amplitude ($\sigma_8$):** Within the minimal $\Lambda$CDM model, [WMAP](../entities/wmap.md) alone yields $\sigma_8 = 0.821 \pm 0.023$ ($68\%$ CL), and [WMAP](../entities/wmap.md)+`eCMB`+BAO+$H_0$ yields $\sigma_8 = 0.820^{+0.013}_{-0.014}$ ($68\%$ CL), consistent with cluster abundances, peculiar velocities, and gravitational lensing.[^raw]
- **Tensor-to-scalar ratio:** The fractional contribution of primordial tensor modes is constrained to $r < 0.13$ ($95\%$ CL), consistent with Starobinsky's $R^2$ inflation model and non-minimally coupled Higgs inflation ($n_s - 1 = -2/N$, $r = 12/N^2$).[^raw]
- **Spatial curvature:** The spatial curvature parameter is constrained to $\Omega_k = -0.0027^{+0.0039}_{-0.0038}$, consistent with a flat universe.[^raw]
- **Neutrino mass:** Without relying on growth-of-structure information, the summed mass of neutrinos is bounded at $\sum m_\nu < 0.44\ \mathrm{eV}$ ($95\%$ CL).[^raw]
- **Relativistic species and primordial helium:** Analyzing the full data gives $N_{\rm eff} = 3.84 \pm 0.40$; a joint fit to $N_{\rm eff}$ and $Y_{\rm He}$ yields $N_{\rm eff} = 3.55^{+0.49}_{-0.48}$ and $Y_{\rm He} = 0.278^{+0.034}_{-0.032}$ ($68\%$ CL), in agreement with standard Big Bang nucleosynthesis.[^raw]
- **Polarization around temperature extrema:** The polarization pattern around temperature hot and cold spots is detected at $10\sigma$, confirming acoustic oscillations and adiabatic scalar initial conditions.[^raw]
- **Cosmological birefringence:** No rotation of the CMB polarization plane is detected, with a nine-year bound of $\Delta\alpha = -0.36^\circ \pm 1.24^\circ\ (\mathrm{stat.}) \pm 1.5^\circ\ (\mathrm{syst.})$ ($68\%$ CL), now dominated by systematic uncertainty.[^raw]
- **SZ comparison with [Planck](../entities/planck.md):** Seven-year [WMAP](../entities/wmap.md) measurements of the [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) agree closely with [Planck](../entities/planck.md) measurements.[^raw]

## Key Equations & Formalism
- **Effective BAO distance scale:** Combines the angular diameter distance $D_A(z)$ and Hubble parameter $H(z)$ into an isotropic distance measure compared against the comoving sound horizon $r_s$ at the end of the drag era:
  $$D_V(z) \equiv \left[(1+z)^2 \, D_A^2(z) \, cz \, /H(z)\right]^{1/3}$$
  where $z$ is redshift and $c$ is the speed of light.[^raw]
- **BAO and supernova Gaussian likelihoods:** Both the combined 6-point BAO likelihood and the SNLS3 Type Ia supernova likelihood take the quadratic form:
  $$-2\ln L = ({\bf x-d})^T{\bf C}^{-1}({\bf x-d}), \qquad -2\ln L = ({\bf m}_B - {\bf m}_{B}^{\rm th})^T {\bf C}^{-1} ({\bf m}_B - {\bf m}_{B}^{\rm th})$$
  where ${\bf C}$ is the data covariance matrix (for SNLS3, ${\bf C} = {\bf D}_{\rm stat} + {\bf C}_{\rm stat} + {\bf C}_{\rm sys}$), ${\bf m}_B$ is the peak rest-frame B-band apparent magnitude, and ${\bf m}_{B}^{\rm th} = 5\log[d_L(z)/\mathrm{Mpc}] - \alpha(s-1) + \beta C + \mathcal{M}$ models the luminosity distance $d_L(z)$, stretch $s$, and color $C$.[^raw]
- **Starobinsky $R^2$ inflation scalar potential and slow-roll predictions:** Under a conformal transformation of $I = \frac{1}{2}\int d^4x\sqrt{-g}(R + \alpha R^2)$ (with $8\pi G = 1$), the canonically normalized scalaron $\Psi$ has potential:
  $$V(\Psi) = \frac{1}{8\alpha}\left(1 - e^{-\sqrt{2/3}\Psi}\right)^2$$
  yielding slow-roll parameters $\epsilon = \frac{3}{4N^2}$ and $\eta = -\frac{1}{N}$ in terms of $e$-folds $N$, and observable predictions $n_s - 1 \simeq -\frac{2}{N}$ and $r = \frac{12}{N^2}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_b h^2$ | Physical baryon density parameter | dimensionless |
| $\Omega_c h^2$ | Physical cold dark matter density parameter | dimensionless |
| $\Omega_\Lambda$ | Dark energy density parameter | dimensionless |
| $\Omega_k$ | Spatial curvature density parameter | dimensionless |
| $\sigma_8$ | RMS matter fluctuation amplitude in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $n_s$ | Scalar spectral index (primordial tilt) | dimensionless |
| $r$ | Tensor-to-scalar ratio | dimensionless |
| $N_{\rm eff}$ | Effective number of relativistic neutrino species | dimensionless |
| $Y_{\rm He}$ | Primordial helium mass fraction | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $H_0$ | Hubble constant at $z=0$ | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$ |
| $D_V(z)$ | Effective volume-averaged BAO distance | $\mathrm{Mpc}$ |
| $r_s$ | Comoving sound horizon at the end of the drag era | $\mathrm{Mpc}$ |
| $\Delta\alpha$ | Cosmological birefringence polarization rotation angle | degrees |

## Data, Mocks & Tools Used
- [WMAP](../entities/wmap.md) — Nine-year temperature and polarization sky maps (Ka, Q, V, W bands, ILC map, KQ85y9 mask) and likelihood code.[^raw]
- [ACT](../entities/act.md) — 148 GHz temperature power spectrum ($500 < l < 10000$) and CMB lensing deflection likelihood (`eCMB`).[^raw]
- [SPT](../entities/spt-sz.md) — 150 GHz temperature power spectrum ($600 < l < 3000$, 47 band-powers) and CMB lensing deflection likelihood (`eCMB`).[^raw]
- [SDSS](../entities/sdss.md) — Reconstructed DR7 BAO scale at $z=0.35$ ($D_V/r_s = 8.88 \pm 0.17$) and 93 SDSS SNe Ia in SNLS3.[^raw]
- [BOSS](../entities/boss.md) — DR9 CMASS reconstructed BAO scale at $z=0.57$ ($D_V/r_s = 13.67 \pm 0.22$).[^raw]
- [WiggleZ](../entities/wigglez.md) — Correlated BAO distance measurements at $z=0.44$, $0.60$, and $0.73$.[^raw]
- [6dFGS](../entities/6dfgs.md) — Low-redshift BAO measurement at $z=0.1$ ($r_s/D_V = 0.336 \pm 0.015$).[^raw]
- [HST](../entities/hst.md) — Local Hubble constant prior $H_0 = 73.8 \pm 2.4\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ from Cepheids/SNe Ia and 14 $z>1$ SNe Ia.[^raw]
- **SNLS3** (`entities/snls3`, candidate) — Combined 472 Type Ia supernovae sample (`SALT2` and `SiFTO` light-curve fitters) used for dark energy equation-of-state tests.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used to compute theoretical CMB power spectra and distances.[^raw]
- [HEALPix](../entities/healpix.md) — Spherical pixelization scheme (r3, r4, r5, r9, r10 resolutions) for maps and masks.[^raw]
- [CMBFAST](../entities/cmbfast.md) — Boltzmann package acknowledged alongside CAMB.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — Primary CMB mission providing the nine-year temperature and polarization data.
- [ACT](../entities/act.md) — High-$l$ CMB temperature and lensing data included in `eCMB`.
- [SPT](../entities/spt-sz.md) — High-$l$ CMB temperature and lensing data included in `eCMB`.
- [Planck](../entities/planck.md) — CMB mission whose Sunyaev-Zel'dovich measurements are compared against seven-year WMAP results.
- [SDSS](../entities/sdss.md) — Optical survey providing DR7 BAO and supernova data.
- [BOSS](../entities/boss.md) — Spectroscopic survey providing DR9 CMASS BAO data.
- [2dFGRS](../entities/2df.md) — Galaxy redshift survey previously combined with SDSS-DR7 for BAO.
- [HST](../entities/hst.md) — Space telescope providing Cepheid-calibrated $H_0$ and high-$z$ SNe Ia.
- **QUIET** (`entities/quiet`, candidate) — Ground-based CMB polarization experiment whose $l \gtrsim 50$ TE/EE spectra agree with WMAP predictions.
- [CAMB](../entities/camb.md) — Boltzmann solver used in MCMC likelihood evaluations.
- [HEALPix](../entities/healpix.md) — Sky pixelization framework for WMAP maps and masks.

## Concepts Covered
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Geometric standard ruler $D_V(z)/r_s$ from $z=0.1$ to $z=0.73$ breaking CMB geometric degeneracies.
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing deflection power spectra from ACT and SPT included in `eCMB`.
- [Dark Energy](../concepts/dark-energy.md) — Cosmological constant $\Lambda$ density $\Omega_\Lambda$ and cosmic acceleration constraints.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constant-$w$ and extended dark energy constraints incorporating SNLS3 supernova data.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Foreground marginalization in `eCMB` and comparison between seven-year WMAP and Planck SZ measurements.
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation, nuisance-parameter marginalization, and likelihood evaluation.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Treatment of correlated beam, point-source, BAO, and SNLS3 statistical/systematic covariance matrices.
- **Inflation** (`concepts/inflation`, candidate) — Primordial tilt $n_s$, tensor-to-scalar ratio $r$, adiabaticity, and Starobinsky $R^2$ / Higgs inflation predictions.
- **Big Bang Nucleosynthesis** (`concepts/big-bang-nucleosynthesis`, candidate) — Consistency test of joint $(N_{\rm eff}, Y_{\rm He})$ constraints with standard BBN.

## Limitations & Caveats
- **Supernova systematics:** Because SNLS3 supernova observations retain significant systematic uncertainties (increasing $\sigma_w$ from $0.05$ to $0.08$ in a flat universe when ${\bf C}_{\rm sys}$ is included), the authors restrict SNLS3 usage exclusively to models examining the dark energy equation of state.[^raw]
- **High-$l$ polarization:** Small-scale CMB polarization measurements (e.g., from QUIET at $l \gtrsim 50$) do not yet substantially improve parameter constraints and are therefore excluded from the nine-year chains.[^raw]
- **Birefringence systematics:** The nine-year constraint on cosmological birefringence ($\Delta\alpha = -0.36^\circ \pm 1.24^\circ\ \mathrm{stat.} \pm 1.5^\circ\ \mathrm{syst.}$) is dominated by instrumental systematic uncertainty rather than statistical noise.[^raw]
- **Local $H_0$ uncertainty propagation:** The authors adopt the Riess et al. (2011) $H_0$ measurement ($3.3\%$ uncertainty) over Freedman et al. (2012) ($3.5\%$) because uncertainties across all rungs of the distance ladder were not fully propagated in the latter.[^raw]

## Key Figures
- `f01.pdf` — Compilation of CMB temperature power spectra used in the nine-year analysis, showing WMAP (black), SPT (blue), and ACT (orange) at 150 GHz alongside the best-fit $\Lambda$CDM model to WMAP alone (grey).[^raw]
- `f02.pdf`, `f03.pdf`, `f04.pdf`, `f05.pdf`, `f06.pdf`, `f07.pdf`, `f08.pdf`, `f09.pdf`, `f10.pdf`, `f11.pdf`, `f12.pdf` — Additional figures present in the raw archive (captions omitted in the provided text excerpt).[^raw]

[^raw]: Hinshaw, G. (2013). "Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results." 2013ApJS..208...19H.
