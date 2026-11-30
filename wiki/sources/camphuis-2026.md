---
type: Source
title: "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field"
description: "Measurement of the CMB TT, TE, and EE power spectra from 2019–2020 SPT-3G Main field observations, delivering the tightest constraints to date on high-l EE and TE polarization and Planck-comparable ground-based LCDM cosmology."
tags: ["cmb", "cosmology", "polarization", "spt-3g"]
aliases: ["2026PhRvD.113h3504C", "2506.20707"]
bibcode: "2026PhRvD.113h3504C"
arxiv: "2506.20707"
doi: "10.1103/7wt3-9v2y"
year: 2026
first_author: "Camphuis, E."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026PhRvD.113h3504C"
sources:
  - id: "raw"
    resource: "../../raw/2026PhRvD.113h3504C"
    title: "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field"
    author: "human:camphuis"
    last_modified: "2026-01-01T00:00:00Z"
---

# Camphuis (2026): SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field

## Summary

This paper presents measurements of the cosmic microwave background (CMB) temperature ($TT$), temperature-polarization cross ($TE$), and E-mode polarization ($EE$) angular power spectra from 2019 and 2020 austral winter observations of the $1500\,\mathrm{deg}^2$ SPT-3G Main field (~4% of the sky), designated SPT-3G D1.[^raw] Utilizing the full ~16,000-detector focal plane of the SPT-3G camera at 95, 150, and 220 GHz, the resulting maps are the deepest high-resolution CMB data used in a $TT$/$TE$/$EE$ analysis to date, with coadded white noise levels of $3.3\,\mu\mathrm{K\text{-}arcmin}$ in temperature and $5.1\,\mu\mathrm{K\text{-}arcmin}$ in polarization.[^raw]

To handle this sensitivity, the analysis introduces a curved-sky spherical-harmonic pipeline using HEALPix, fast end-to-end simulations (`quickmock`), Gaussian constrained-realization point-source inpainting (`cork`), a semi-analytical covariance matrix, a differentiable JAX-based likelihood (`candl`) paired with machine-learning emulators (`OLE` and `CosmoPower`), and a CMB-only foreground-marginalized likelihood (`SPT-lite`).[^raw] Combining the SPT-3G D1 band powers with previously published SPT-3G D1 CMB lensing measurements yields $\Lambda\mathrm{CDM}$ constraints consistent with Planck and ACT DR6, marking the first time combined ground-based CMB experiments (SPT+ACT) reach Planck's constraining power on key parameters such as $H_0$.[^raw]

While CMB data alone show no preference for physics beyond $\Lambda\mathrm{CDM}$, the combination of SPT-3G, ACT DR6, and Planck exhibits a $2.8\,\sigma$ discrepancy in $\Lambda\mathrm{CDM}$ with DESI DR2 baryon acoustic oscillation (BAO) measurements in the $\Omega_m$–$h r_d$ plane.[^raw] Extending $\Lambda\mathrm{CDM}$ relieves this CMB–BAO tension and yields $2$–$3\,\sigma$ shifts from $\Lambda\mathrm{CDM}$ in spatial curvature, CMB lensing amplitude, or the dark energy equation of state, as well as mild preferences for modified recombination or varying electron mass in a non-flat universe.[^raw]

## Key Claims & Measurements

- **Deepest $TT$/$TE$/$EE$ CMB maps to date:** Coadded white noise levels in the 2019–2020 SPT-3G Main field ($1500\,\mathrm{deg}^2$, ~4% of the sky) reach $3.3\,\mu\mathrm{K\text{-}arcmin}$ in temperature and $5.1\,\mu\mathrm{K\text{-}arcmin}$ in polarization, with ~60% observing efficiency.[^raw]
- **Record high-$\ell$ polarization precision:** The SPT-3G D1 band powers provide the most precise measurements to date of the lensed $EE$ spectrum at $\ell = 1800$–$4000$ and the lensed $TE$ spectrum at $\ell = 2200$–$4000$ (with $TT$ measured over $\ell = 400$–$3000$ and $TE$/$EE$ over $\ell = 400$–$4000$), achieving uncertainties comparable to ACT DR6 in $TE$ at $\ell = 1800$–$2200$.[^raw]
- **SPT-3G $H_0$ constraint and Hubble tension:** Combining SPT-3G D1 $TT$/$TE$/$EE$ band powers with SPT-3G CMB lensing yields $H_0 = 66.66 \pm 0.60\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ (within ~25% of Planck's constraining power), in agreement with Planck and ACT DR6 and $6.2\,\sigma$ away from local SH0ES distance-ladder measurements.[^raw]
- **Ground-based milestone (SPT+ACT):** Combining ground-based SPT-3G and ACT DR6 primary and lensing data yields $H_0 = 66.59 \pm 0.46\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, matching Planck's constraining power on several $\Lambda\mathrm{CDM}$ and extended-model parameters for the first time.[^raw]
- **Tightest combined CMB constraints (SPT+ACT+Planck):** Jointly analyzing SPT-3G, ACT DR6, and Planck yields $H_0 = 67.19 \pm 0.38\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($6.4\,\sigma$ from SH0ES), $\sigma_8 = 0.8137 \pm 0.0037$, and $n_s = 0.9679 \pm 0.0033$ ($9.9\,\sigma$ from a scale-invariant $n_s = 1$ primordial spectrum).[^raw]
- **CMB lensing consistency ($A_{\mathrm{lens}}$):** From ground-based SPT+ACT $TT$/$TE$/$EE$ data alone, the lensing amplitude implied by primary CMB peak smoothing is $A_{\mathrm{lens}} = 1.016^{+0.048}_{-0.054}$, consistent with the $\Lambda\mathrm{CDM}$ expectation ($A_{\mathrm{lens}} = 1$) and differing at $\sim 2\,\sigma$ from the mild $A_{\mathrm{lens}}$ anomaly in Planck.[^raw]
- **CMB vs. DESI DR2 BAO tension:** The combined SPT+ACT+Planck $\Lambda\mathrm{CDM}$ fit differs from DESI DR2 BAO results at $2.8\,\sigma$ in the $\Omega_m$–$h r_d$ plane; combining CMB and BAO drives $2$–$3\,\sigma$ deviations from $\Lambda\mathrm{CDM}$ in curvature, $A_{\mathrm{lens}}$, or the dark energy equation of state.[^raw]

## Key Equations & Formalism

*(Note: Detailed power-spectrum estimator, covariance, and likelihood equations reside in the unexpanded `\input` source files; the relations below are directly defined in the provided main-paper text.)*

- **Reduced Hubble parameter:**
  $$h \equiv \frac{H_0}{100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}}$$
  where $H_0$ is the Hubble constant today, used alongside the sound horizon at the drag epoch $r_d$ to parameterize the $\Omega_m$–$h r_d$ plane for CMB–BAO comparisons.[^raw]
- **Scale-invariant primordial spectrum reference:**
  $$n_s = 1$$
  where $n_s$ is the scalar spectral index; combined SPT+ACT+Planck data exclude $n_s = 1$ at $9.9\,\sigma$ ($n_s = 0.9679 \pm 0.0033$).[^raw]
- **$\Lambda\mathrm{CDM}$ lensing amplitude consistency:**
  $$A_{\mathrm{lens}} = 1$$
  where $A_{\mathrm{lens}}$ scales the amplitude of CMB lensing inferred from its smoothing effect on the primary $TT$/$TE$/$EE$ spectra; ground-based SPT+ACT data yield $A_{\mathrm{lens}} = 1.016^{+0.048}_{-0.054}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\ell$ | Spherical harmonic multipole | dimensionless ($\ell \in [400, 3000]$ for $TT$; $[400, 4000]$ for $TE$/$EE$) |
| $TT, TE, EE$ | CMB temperature auto-, temperature–polarization cross-, and E-mode polarization auto-power spectra | $\mu\mathrm{K}^2$ (band powers) |
| $\phi\phi$ | CMB lensing potential auto-power spectrum | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $h$ | Reduced Hubble parameter ($H_0 / 100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | Amplitude of matter density perturbations today | dimensionless |
| $n_s$ | Scalar spectral index of primordial perturbations | dimensionless |
| $\tau_{\mathrm{reio}}$ | Optical depth to reionization | dimensionless (prior from Planck PR4) |
| $A_{\mathrm{lens}}$ | Amplitude of CMB lensing in primary power spectra | dimensionless ($\Lambda\mathrm{CDM} = 1$) |
| $r_d$ | Sound horizon at the drag epoch | $\mathrm{Mpc}$ (appears in $h r_d$) |
| $r$ | Tensor-to-scalar ratio | dimensionless ($r < 0.25$ at 95% CL from D1 B-modes) |

## Data, Mocks & Tools Used

- [SPT-3G](../entities/spt-3g.md) — 2019 and 2020 Main field ($1500\,\mathrm{deg}^2$) observations at 95, 150, and 220 GHz, plus previously published SPT-3G D1 CMB lensing ($\phi\phi$).[^raw]
- [Planck](../entities/planck.md) — PR3 $TT$/$TE$/$EE$ likelihood, PR4 $\phi\phi$ CMB lensing, and PR4 $\tau_{\mathrm{reio}}$ prior used for comparison and joint CMB constraints.[^raw]
- [ACT](../entities/act.md) — ACT DR6 $TT$/$TE$/$EE$ band powers and $\phi\phi$ CMB lensing combined into the `ground` (SPT+ACT) and `CMB-all` datasets.[^raw]
- [DESI](../entities/desi.md) — DESI DR2 BAO measurements compared against and combined with CMB datasets.[^raw]
- [HEALPix](../entities/healpix.md) — Curved-sky pixelization and spherical-harmonic pipeline replacing the flat-sky approximation.[^raw]
- **quickmock** (`entities/quickmock`, candidate) — Fast end-to-end simulation code used to validate the SPT-3G D1 pipeline.[^raw]
- **cork** (`entities/cork`, candidate) — Point-source mask inpainting algorithm using Gaussian constrained realizations.[^raw]
- **candl** (`entities/candl`, candidate) — JAX-based differentiable CMB likelihood framework.[^raw]
- **CosmoPower** (`entities/cosmopower`, candidate) — Machine-learning cosmological emulator used in parameter estimation alongside `OLE`.[^raw]
- **SPT-lite** (`entities/spt-lite`, candidate) — CMB-only foreground-marginalized likelihood for SPT-3G D1.[^raw]
- [GetDist](../entities/getdist.md) — Posterior chain analysis and contour plotting package.[^raw]

## Entities Mentioned

- [SPT-3G](../entities/spt-3g.md) — Primary instrument and dataset (2019–2020 Main field, 95/150/220 GHz).
- [SPT-SZ](../entities/spt-sz.md) — First-generation SPT intensity camera (2007).
- [SPTpol](../entities/sptpol.md) — Second-generation polarization-sensitive SPT camera (2012).
- [Planck](../entities/planck.md) — Space-based CMB benchmark (PR3 primary spectra, PR4 lensing and $\tau_{\mathrm{reio}}$).
- [ACT](../entities/act.md) — Ground-based CMB experiment (ACT DR6) combined with SPT-3G.
- [DESI](../entities/desi.md) — Spectroscopic BAO survey (DESI DR2).
- [DES](../entities/des.md) — Dark Energy Survey $3\times 2$-point large-scale structure comparison.
- [KiDS](../entities/kids.md) — Kilo-Degree Survey cosmic shear comparison.
- **SH0ES** (`entities/sh0es`, candidate) — Local Cepheid-calibrated Type Ia supernova $H_0$ measurement ($6.2$–$6.4\,\sigma$ tension).
- **BICEP/Keck** (`entities/bicep-keck`, candidate) — Referenced for ground-based B-mode $r$ constraints.

## Concepts Covered

- [CMB Lensing](../concepts/cmb-lensing.md) — Jointly analyzed via SPT-3G D1 $\phi\phi$ spectra and constrained via primary-spectrum smoothing ($A_{\mathrm{lens}}$).
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — DESI DR2 BAO measurements compared with CMB $\Lambda\mathrm{CDM}$ predictions in the $\Omega_m$–$h r_d$ plane.
- [S8 Tension](../concepts/s8-tension.md) — Agreement between SPT-3G $\sigma_8$ and $\Omega_m$ and recent LSS probes (KiDS, DES $3\times 2$pt, CMB lensing, clusters).
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Evolving dark energy $(w_0, w_a)$ preferences when combining CMB with DESI DR2 BAO.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Referenced via KiDS and DES $3\times 2$pt comparisons.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Referenced via galaxy cluster statistics comparison (Bocquet et al. 2024).
- [Bayesian Inference](../concepts/bayesian-inference.md) — Differentiable JAX likelihood (`candl`), emulators, and MCMC posterior estimation.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Semi-analytical curved-sky band-power covariance matrix.

## Limitations & Caveats

- **Post-unblinding pipeline changes:** Although the analysis was kept blind until cosmology-independent consistency tests passed pre-determined thresholds, effects missed during blind validation required non-trivial post-unblinding modifications.[^raw]
- **Sky-coverage vs. depth tradeoff:** The SPT-3G Main field covers ~4% of the sky ($1500\,\mathrm{deg}^2$), leaving ACT DR6 more sensitive on larger angular scales while SPT-3G dominates at small angular scales ($\ell \gtrsim 1800$–$2200$) due to lower noise; $TT$ band powers are restricted to $\ell \in [400, 3000]$ and $TE$/$EE$ to $\ell \in [400, 4000]$.[^raw]
- **External $\tau_{\mathrm{reio}}$ prior:** Because SPT-3G D1 does not measure the large-scale reionization bump in $EE$, cosmological constraints adopt an external prior on $\tau_{\mathrm{reio}}$ from Planck PR4.[^raw]

## Key Figures

- `experiments.pdf` — Foreground- and nuisance-parameter-cleaned $TT$, $TE$, and $EE$ band powers from SPT-3G D1 compared against ACT DR6, Planck PR3, and the best-fit $\Lambda\mathrm{CDM}$ model, with a zoomed-in linear panel for $TE$ at $\ell > 2000$.[^raw]
- `lcdm_main.pdf` — 1D marginalized posteriors and 2D 68%/95% confidence contours for $\Lambda\mathrm{CDM}$ parameters across SPT-3G, ACT DR6, Planck, `ground` (SPT+ACT), and `CMB-all`.[^raw]

[^raw]: Camphuis, E. (2026). "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field." 2026PhRvD.113h3504C.
