---
type: Source
title: "Planck 2015 results. XIII. Cosmological parameters"
description: "Full-mission Planck 2015 temperature, polarization, and CMB lensing constraints on base Lambda-CDM cosmological parameters, including a lower reionization optical depth than WMAP9."
tags: ["cosmology", "cmb", "cosmological-parameters"]
aliases: ["2016A&A...594A..13P", "1502.01589"]
bibcode: "2016A&A...594A..13P"
arxiv: "1502.01589"
doi: "10.48550/arXiv.1502.01589"
year: 2016
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016A&A...594A..13P"
sources:
  - id: "raw"
    resource: "../../raw/2016A&A...594A..13P"
    title: "Planck 2015 results. XIII. Cosmological parameters"
    author: "human:planck"
    last_modified: "2016-01-01T00:00:00Z"
---

# Planck Collaboration (2016): Planck 2015 results. XIII. Cosmological parameters

## Summary
This paper presents cosmological parameter constraints from the full-mission [Planck Collaboration](../entities/planck.md) 2015 data release, extending over 29 months for the High Frequency Instrument (HFI) and 48 months for the Low Frequency Instrument (LFI) compared to the 15.5-month nominal 2013 mission.[^raw] Revisions to low-level data processing—including 4-K cooler line filtering, cosmic-ray deglitching, orbital-dipole absolute calibration, beam sidelobe models, and HFI polarization destriping—largely eliminate the calibration offset between 2013 Planck and [WMAP](../entities/wmap.md), shifting the HFI and LFI power spectra upward by approximately $2.0\%$ and $1.7\%$, respectively.[^raw]

The baseline 2015 high-multipole ($\ell \ge 30$) likelihood uses the **Plik** (`entities/plik`, candidate) cross-half-mission pipeline, matched at $\ell = 30$ to a map-based low-multipole ($\ell \le 29$) temperature-plus-polarization likelihood (`lowP` / `lowTEB`) constructed from **Commander** (`entities/commander`, candidate) temperature maps over $94\%$ of the sky and foreground-cleaned LFI 70-GHz polarization maps over $46\%$ of the sky.[^raw] Base $\Lambda$CDM parameters from `Planck TT+lowP` agree with the 2013 nominal-mission results within $0.7\,\sigma$ for all parameters except $\tau$ and $A_s e^{-2\tau}$, while adding the high-$\ell$ $TE$ and $EE$ spectra shifts base $\Lambda$CDM parameters by less than $0.2\,\sigma$.[^raw]

A central result is a lower reionization optical depth $\tau = 0.078 \pm 0.019$ from `Planck TT+lowP` (and $\tau = 0.066 \pm 0.013$ when combined with [CMB Lensing](../concepts/cmb-lensing.md) and [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md)), compared to the 2013 value using WMAP polarization ($\tau = 0.089 \pm 0.013$).[^raw] Cleaning WMAP Ka, Q, and V polarization maps with Planck 353-GHz dust templates yields $\tau = 0.071 \pm 0.013$ (with Planck $TT$), demonstrating statistical consistency between LFI and WMAP polarization and indicating that the WMAP9 value was biased slightly high by residual polarized dust emission.[^raw]

## Key Claims & Measurements
- **Base $\Lambda$CDM parameters (`Planck TT+lowP`, Plik 2015F(CHM)):** $100\theta_{\rm MC} = 1.04086 \pm 0.00048$, $\Omega_b h^2 = 0.02222 \pm 0.00023$, $\Omega_c h^2 = 0.1199 \pm 0.0022$, $H_0 = 67.26 \pm 0.98\ {\rm km\,s^{-1}\,Mpc^{-1}}$, $n_s = 0.9652 \pm 0.0062$, $\Omega_m = 0.316 \pm 0.014$, $\sigma_8 = 0.830 \pm 0.015$, $\tau = 0.078 \pm 0.019$, and $10^9 A_s e^{-2\tau} = 1.881 \pm 0.014$.[^raw]
- **Pipeline cross-check (`CamSpec` 2015F(CHM)):** The independent **CamSpec** (`entities/camspec`, candidate) likelihood yields $100\theta_{\rm MC} = 1.04094 \pm 0.00048$, $\Omega_b h^2 = 0.02225 \pm 0.00023$, $\Omega_c h^2 = 0.1194 \pm 0.0022$, $H_0 = 67.48 \pm 0.98\ {\rm km\,s^{-1}\,Mpc^{-1}}$, $n_s = 0.9682 \pm 0.0062$, $\Omega_m = 0.313 \pm 0.013$, $\sigma_8 = 0.829 \pm 0.015$, $\tau = 0.079 \pm 0.019$, and $10^9 A_s e^{-2\tau} = 1.875 \pm 0.014$, agreeing with `Plik` within $0.2\,\sigma$ except for $n_s$ ($0.48\,\sigma$).[^raw]
- **Stability of $\sigma_8$:** Although $10^9 A_s e^{-2\tau}$ increased by $\approx 3.5$--$4\,\sigma$ (from $1.836 \pm 0.013$ in 2013N(DS) to $1.881 \pm 0.014$ in 2015 `Plik`) due to revised HFI absolute calibration, the downward shift in $\tau$ compensates so $\sigma_8$ remains unchanged ($0.829 \pm 0.012$ in 2013N(DS) vs. $0.830 \pm 0.015$ in 2015 `Plik`).[^raw]
- **4-K cooler line systematic:** Residual 4-K cooler interference in the 2013 $217\times 217$ DetSet spectrum at $\ell \approx 1800$ shifted 2013 cosmological parameters by less than $0.5\,\sigma$.[^raw]
- **Consistency of $TT$ and $TT,TE,EE$:** Adding the high-$\ell$ $TE$ and $EE$ spectra to `Planck TT+lowP` shifts base $\Lambda$CDM parameters by less than $0.2\,\sigma$ and yields precision improvements comparable to adding BAO to `Planck TT+lowP`.[^raw]
- **Reionization optical depth without low-$\ell$ polarization:** Combining `Planck TT` (with low-$\ell$ temperature only) and Planck CMB lensing gives $\tau = 0.070 \pm 0.024$ ($z_{\rm re} = 9.0^{+2.5}_{-2.1}$), tightening to $\tau = 0.067 \pm 0.016$ ($z_{\rm re} = 8.9^{+1.7}_{-1.4}$) when BAO is added.[^raw]
- **Reionization optical depth with `lowP`:** `Planck TT+lowP+lensing` gives $\tau = 0.066 \pm 0.016$ ($z_{\rm re} = 8.8^{+1.7}_{-1.4}$), and `Planck TT+lowP+lensing+BAO` gives $\tau = 0.066 \pm 0.013$ ($z_{\rm re} = 8.8^{+1.3}_{-1.2}$), compared to $z_{\rm re} = 11.1 \pm 1.1$ in the 2013 Planck+WP analysis.[^raw]
- **Dust-cleaned WMAP comparison:** Cleaning WMAP Ka, Q, and V maps with Planck 353-GHz polarization gives $\tau = 0.071 \pm 0.013$ (with Planck $TT$ over $2 \le \ell \lesssim 2508$), while the combined `lowP+WP` likelihood with Planck $TT$ gives $\tau = 0.074^{+0.011}_{-0.013}$.[^raw]

## Key Equations & Formalism
- **Amplitude combination constrained by CMB temperature spectra:**
  $$10^9 A_s e^{-2\tau} = 1.881 \pm 0.014$$
  where $A_s$ is the primordial scalar perturbation amplitude and $\tau$ is the reionization optical depth; this degeneracy is broken by low-$\ell$ polarization or by CMB lensing ($C_\ell^{\phi\phi}$).[^raw]
- **Baseline `Planck TT+lowP` reionization constraints:**
  $$\tau = 0.078^{+0.019}_{-0.019}, \quad z_{\rm re} = 9.9^{+1.8}_{-1.6}$$
  where $z_{\rm re}$ is the midpoint redshift of a sharp reionization transition with width $\Delta z_{\rm re} = 0.5$ and flat prior $\tau > 0.01$.[^raw]
- **Combined `Planck TT+lowP+lensing+BAO` reionization constraints:**
  $$\tau = 0.066^{+0.013}_{-0.013}, \quad z_{\rm re} = 8.8^{+1.3}_{-1.2}$$
  demonstrating consistency with the low-$\ell$-polarization-independent `Planck TTonly+lensing+BAO` constraint ($\tau = 0.067 \pm 0.016$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $100\theta_{\rm MC}$ | 100 times the angular scale of the sound horizon at recombination | dimensionless |
| $\Omega_b h^2$ | Physical baryon density parameter | dimensionless |
| $\Omega_c h^2$ | Physical cold dark matter density parameter | dimensionless |
| $H_0$ | Hubble constant | ${\rm km\,s^{-1}\,Mpc^{-1}}$ |
| $n_s$ | Scalar spectral index of primordial perturbations | dimensionless |
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\,{\rm Mpc}$ spheres | dimensionless |
| $\tau$ | Thomson scattering optical depth to reionization | dimensionless |
| $A_s$ | Amplitude of primordial scalar power spectrum | dimensionless |
| $z_{\rm re}$ | Midpoint redshift of reionization (width $\Delta z_{\rm re} = 0.5$) | dimensionless |
| $C_\ell^{\phi\phi}$ | Power spectrum of the CMB gravitational lensing potential | dimensionless |
| $f_{\rm sky}^{\rm eff}$ | Apodized effective sky fraction | dimensionless |
| $\ell$ | Spherical harmonic multipole | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — 2015 full-mission HFI (29 months) and LFI (48 months) temperature and polarization maps, plus the 2015 CMB lensing likelihood.[^raw]
- [WMAP](../entities/wmap.md) — 9-year polarization maps (Ka, Q, V bands, with K-band synchrotron template) used for comparison and combined `lowP+WP` cross-checks.[^raw]
- **Plik** (`entities/plik`, candidate) — Baseline 2015 high-$\ell$ ($\ell \ge 30$) cross-half-mission likelihood pipeline.[^raw]
- **CamSpec** (`entities/camspec`, candidate) — Independent high-$\ell$ likelihood pipeline used for cross-checks against `Plik` and 2013 DetSet/cross-year comparisons.[^raw]
- **Commander** (`entities/commander`, candidate) — Component-separation algorithm providing the low-$\ell$ ($2 \le \ell \le 29$) temperature map over $94\%$ of the sky.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — Primary CMB mission providing the 2015 temperature, polarization, and lensing data sets.
- [WMAP](../entities/wmap.md) — Comparison CMB experiment for low-$\ell$ polarization and absolute calibration.
- **Plik** (`entities/plik`, candidate) — Baseline 2015 high-multipole likelihood code.
- **CamSpec** (`entities/camspec`, candidate) — Alternative high-multipole likelihood code.
- **Commander** (`entities/commander`, candidate) — Low-multipole temperature component-separation pipeline.

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Used via $C_\ell^{\phi\phi}$ to break the $A_s$--$\tau$ degeneracy independently of low-$\ell$ polarization.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Combined with Planck $TT$ and lensing to tighten $\tau$ and base $\Lambda$CDM constraints.
- [S_8 Tension](../concepts/s8-tension.md) — Context for the stability of $\sigma_8$ between the 2013 and 2015 Planck releases when comparing with low-redshift amplitude probes.
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation from hybrid low-$\ell$ pixel-based and high-$\ell$ cross-spectrum likelihoods.

## Limitations & Caveats
- **Unpropagated 2013 calibration error and simulation limits:** The 2013 analysis did not propagate absolute calibration uncertainty into cosmological parameters, and numerical simulations cannot model foregrounds, noise, and low-level data processing accurately enough to test high-$\ell$ $TE$/$EE$ likelihoods at the sub-$\sigma$ level.[^raw]
- **LFI survey exclusions:** LFI 70-GHz Surveys 2 and 4 were excluded from the `lowP` likelihood due to possible low-level residual systematics from unfavourable alignment with the CMB dipole.[^raw]
- **HFI low-$\ell$ polarization deferral:** Although HFI has higher signal-to-noise than LFI, HFI polarization maps at $\ell \lesssim 20$ were not used in this paper because low-multipole systematics were not yet verified to be negligible.[^raw]
- **High-$\ell$ polarization systematics:** Residual systematics are present in the Planck high-$\ell$ polarization spectra and are not included in the quoted statistical errors, though parameter shifts between $TT$ and $TT,TE,EE$ remain below $0.2\,\sigma$.[^raw]
- **Foreground sensitivity of $n_s$:** Small differences in foreground and dust modelling between `Plik` and `CamSpec` produce a systematic $\approx 0.5\,\sigma$ shift in $n_s$.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Planck Collaboration (2016). "Planck 2015 results. XIII. Cosmological parameters." 2016A&A...594A..13P.
