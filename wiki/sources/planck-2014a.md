---
type: Source
title: "Planck 2013 results. XVI. Cosmological parameters"
description: "Joint analysis of Planck temperature power spectra with high-resolution ACT and SPT data, establishing consistency of the high-multipole CMB with the base six-parameter LCDM model and calibrating unresolved extragalactic foregrounds."
tags: ["cosmology", "cmb", "foregrounds"]
aliases: ["2014A&A...571A..16P", "1303.5076"]
bibcode: "2014A&A...571A..16P"
arxiv: "1303.5076"
doi: "10.1051/0004-6361/201321591"
year: 2014
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014A&A...571A..16P"
sources:
  - id: "raw"
    resource: "../../raw/2014A&A...571A..16P"
    title: "Planck 2013 results. XVI. Cosmological parameters"
    author: "human:planck"
    last_modified: "2014-01-01T00:00:00Z"
---

# Planck Collaboration (2014): Planck 2013 results. XVI. Cosmological parameters

## Summary

This paper presents cosmological parameter constraints from the 2013 Planck temperature power spectra, focusing in the provided text on the combination of Planck with high-resolution CMB experiments—the Atacama Cosmology Telescope (ACT) and the South Pole Telescope (SPT)—to test the base six-parameter $\Lambda$CDM model and break degeneracies among unresolved extragalactic foregrounds.[^raw] While Planck alone has limited angular resolution for separating minor foreground components such as the kinetic Sunyaev-Zel'dovich (kSZ) effect, combining Planck ($100$, $143$, and $217\ \mathrm{GHz}$) with small-scale ACT ($148$ and $218\ \mathrm{GHz}$) and SPT ($95$, $150$, and $220\ \mathrm{GHz}$) data constrains the multi-parameter foreground model using experiment-specific effective frequencies and relative calibration factors.[^raw]

The authors demonstrate that the reconstructed primary CMB temperature spectrum is compatible with the predictions of the base six-parameter $\Lambda$CDM cosmology to high accuracy across high multipoles, while noting a lower observed amplitude at $\ell \lesssim 30$ and a systematic dip near $\ell \sim 1800$ in the $217\times 217$ spectrum traced to incomplete removal of $4\ \mathrm{K}$ cooler lines.[^raw] Furthermore, mean $TE$ and $EE$ polarization spectra constructed from Planck HFI cross-spectra agree well with the theoretical polarization spectra predicted solely from the $TT$-fitted $\Lambda$CDM model, providing independent evidence that unresolved foreground modeling in the $TT$ likelihood does not strongly bias the inferred cosmological parameters.[^raw]

## Key Claims & Measurements

- **Primary $TT$ Goodness-of-Fit:** The reconstructed best-fit Planck primary CMB $TT$ spectrum (band-averaged in bins of width $\Delta\ell \sim 31$) is compatible with the base six-parameter $\Lambda$CDM cosmology to within $1.6\,\sigma$.[^raw]
- **Planck Data Coverage:** The Planck temperature likelihood uses $100\ \mathrm{GHz}$ ($23846\ \mathrm{deg}^2$, $50 \le \ell \le 1200$), $143\ \mathrm{GHz}$ ($15378\ \mathrm{deg}^2$, $50 \le \ell \le 2000$), and $217\ \mathrm{GHz}$ ($15378\ \mathrm{deg}^2$, $500 \le \ell \le 2500$) spectra, neglecting $100\times 143$ and $100\times 217$ cross-spectra.[^raw]
- **High-$\ell$ Data Selection:** The joint Planck+highL analysis incorporates ACT (D13, $600\ \mathrm{deg}^2$, $S_{\rm cut}=15.0\ \mathrm{mJy}$) at $\ell \ge 1000$ ($148\times 148$) and $\ell \ge 1500$ ($148\times 218$ and $218\times 218$), and SPT (R12, $800\ \mathrm{deg}^2$, $S_{\rm cut}=6.4\ \mathrm{mJy}$) at $\ell > 2000$ ($95$, $150$, and $220\ \mathrm{GHz}$); earlier SPT spectra (K11, S12 at $650 < \ell < 3000$) are excluded from the combination due to tension between *WMAP*-7+S12 and Planck.[^raw]
- **Relative Calibration Offset with WMAP:** All ACT, SPT, and Planck $100$ and $217\ \mathrm{GHz}$ channels are recalibrated to the Planck $143\times 143\ \mathrm{GHz}$ spectrum, which lies $2.5\%$ lower in power than the *WMAP*-9 combined V+W power spectrum.[^raw]
- **Effective Frequency & Bandpass Corrections:** Bandpass correction factors for the tSZ and CIB amplitudes are accurate to better than $5\%$; for the CIB dust-like component at $217\ \mathrm{GHz}$ ($\nu_{\rm IR}=225.7\ \mathrm{GHz}$), the measured amplitude in the Planck $217\ \mathrm{GHz}$ band is $1.33\,A^{\rm CIB}_{217}$.[^raw]
- **CIB Spectral Parameters:** The CIB dust spectrum is fixed at $\beta_{\rm d} = 2.20$ and $T_{\rm d} = 9.7\ \mathrm{K}$, with a Gaussian prior on the power-law slope $\gamma^{\rm CIB} = 0.7 \pm 0.2$; CIB contributions are neglected at $100\ \mathrm{GHz}$ (Planck) and $95\ \mathrm{GHz}$ (SPT).[^raw]
- **tSZ Null & Residuals:** The tSZ signal is neglected in spectra involving Planck $217\ \mathrm{GHz}$, ACT $218\ \mathrm{GHz}$, and SPT $220\ \mathrm{GHz}$ (Planck $217\ \mathrm{GHz}$ bandpasses see $<0.1\%$ of the $143\ \mathrm{GHz}$ tSZ power).[^raw] Across SPT spectra, the $150\times 220$ spectrum exhibits the largest $\chi^2$ ($\sim 1.8\,\sigma$ excess, with positive residuals of a few $\mu\mathrm{K}^2$).[^raw]
- **Systematics & Polarization Consistency:** An extended dip around $\ell \sim 1800$ (initially $2.4$--$3.1\,\sigma$) is traced to incomplete removal of $4\ \mathrm{K}$ cooler lines in the $217\times 217$ spectrum.[^raw] Meanwhile, mean $TE$ ($32$ cross-spectra) and $EE$ ($6$ cross-spectra) HFI polarization spectra agree closely at high multipoles with the base $\Lambda$CDM model fitted purely to $TT$ data.[^raw]

## Key Equations & Formalism

- **Map Calibration Rescaling (SPT/ACT):**
  $$C_\ell^{\nu_i \times \nu_j} \rightarrow y_{\nu_i}^{\rm SPT} y_{\nu_j}^{\rm SPT} C_\ell^{\nu_i \times \nu_j}$$
  where $y_{\nu_i}^{\rm SPT}$ are map calibration parameters for frequencies $\nu_i$ (analogous map factors $y^{\rm ACTe}_{\nu}$, $y^{\rm ACTs}_{\nu}$ are used for ACT, and power-spectrum factors $c_{100}$, $c_{217}$ for Planck).[^raw]

- **Thermal Sunyaev-Zel'dovich Frequency Scaling:**
  $${\cal D}_\ell^{\mathrm{tSZ}_{\nu_i\times \nu_j}} = A^{\rm tSZ}_{143}\frac{f(\nu_i)f(\nu_j)}{f^2(\nu_0)} \frac{{\cal D}_{\ell}^{\rm tSZ\, template}}{{\cal D}_{3000}^{\rm tSZ\, template}}, \qquad f(\nu) = \left ( x\frac{e^x + 1}{e^x - 1} - 4 \right ), \quad x = \frac{h\nu}{k_{\rm B} T_{\rm CMB}}$$
  where $\nu_0 = 143\ \mathrm{GHz}$ is the reference frequency and $A^{\rm tSZ}_{143}$ is the template amplitude in $\mu\mathrm{K}^2$ at $\ell = 3000$.[^raw]

- **Cosmic Infrared Background Power-Law & Bandpass Scaling:**
  $${\cal D}^{{\rm CIB}_{\nu_i\times \nu_j}}_\ell = {\cal D}^{{\rm CIB}_{\nu_{i0}\times \nu_{j0}}}_{3000} \left ( \frac{g(\nu_i) g(\nu_j)}{g(\nu_{i0}) g(\nu_{j0})} \right ) \left(\frac{\nu_i\nu_j}{\nu_{i0}\nu_{j0}}\right)^{\beta_{\rm d}} \frac{B_{\nu_i}(T_{\rm d})}{B_{\nu_{i0}}(T_{\rm d})}\frac{B_{\nu_j}(T_{\rm d})}{B_{\nu_{j0}}(T_{\rm d})}$$
  where $B_\nu(T_{\rm d})$ is the Planck function at $T_{\rm d}=9.7\ \mathrm{K}$, $\beta_{\rm d}=2.20$, and $g(\nu) = [\partial B_\nu(T)/\partial T]^{-1}|_{T_{\rm CMB}}$ converts antenna temperature to thermodynamic temperature.[^raw]

- **Likelihood Goodness-of-Fit Statistic:**
  $$\chi^2 = \sum_{\ell \ell^{\prime}} (C_\ell^{\rm data} - C_\ell^{\rm CMB} - C_\ell^{\rm fg}) {\cal M}^{-1}_{\ell \ell^\prime} (C_{\ell^\prime}^{\rm data} - C_{\ell^\prime}^{\rm CMB} - C_{\ell^\prime}^{\rm fg})$$
  where ${\cal M}_{\ell \ell^\prime}$ is the spectrum covariance matrix including beam eigenmode and calibration corrections.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\ell$ | Spherical harmonic multipole | dimensionless |
| $C_\ell^{\nu_i\times\nu_j}$ | Angular power spectrum between frequencies $\nu_i$ and $\nu_j$ | $\mu\mathrm{K}^2$ |
| ${\cal D}_\ell$ | Bandpower $\ell(\ell+1)C_\ell / (2\pi)$ | $\mu\mathrm{K}^2$ |
| $y_\nu^{\rm SPT}, y_\nu^{\rm ACT}$ | Map-level relative calibration factors for SPT and ACT | dimensionless |
| $c_{100}, c_{217}$ | Power-spectrum calibration factors for Planck $100$ and $217\ \mathrm{GHz}$ | dimensionless |
| $A^{\rm PS}_\nu$ | Poisson point-source power amplitude at $\ell=3000$ | $\mu\mathrm{K}^2$ |
| $r^{\rm PS}_{\nu_i\times\nu_j}$ | Cross-frequency Poisson point-source correlation coefficient | dimensionless |
| $A^{\rm kSZ}$ | Kinetic Sunyaev-Zel'dovich power amplitude at $\ell=3000$ | $\mu\mathrm{K}^2$ |
| $A^{\rm tSZ}_{143}$ | Thermal Sunyaev-Zel'dovich power amplitude at $143\ \mathrm{GHz}$, $\ell=3000$ | $\mu\mathrm{K}^2$ |
| $A^{\rm CIB}_{143}, A^{\rm CIB}_{217}$ | Clustered CIB power amplitudes at $\ell=3000$ | $\mu\mathrm{K}^2$ |
| $\gamma^{\rm CIB}$ | Power-law spectral index of the clustered CIB template | dimensionless |
| $\beta_{\rm d}, T_{\rm d}$ | CIB dust emissivity index and effective dust temperature | $\beta_{\rm d}=2.20$, $T_{\rm d}=9.7\ \mathrm{K}$ |
| $\xi^{\rm tSZ\times CIB}$ | tSZ--CIB anti-correlation amplitude parameter | dimensionless |
| ${\cal M}_{\ell\ell^\prime}$ | Power spectrum covariance matrix (including beam and foreground errors) | $\mu\mathrm{K}^4$ |

## Data, Mocks & Tools Used

- [Planck Collaboration / CMB](../entities/planck.md) — Primary $100$, $143$, and $217\ \mathrm{GHz}$ temperature power spectra and HFI $TE$/$EE$ cross-spectra analyzed via the `CamSpec` likelihood.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — D13 $148$ and $218\ \mathrm{GHz}$ temperature spectra ($\ell \ge 1000$ and $\ell \ge 1500$) used to constrain high-$\ell$ extragalactic foregrounds.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — R12 $95$, $150$, and $220\ \mathrm{GHz}$ spectra ($\ell > 2000$) used in joint foreground fitting; S12 ($150\ \mathrm{GHz}$) examined for tension diagnostics.[^raw]
- [WMAP](../entities/wmap.md) — *WMAP* polarization (WP) likelihood combined with Planck+highL, and *WMAP*-9 V+W spectrum used for calibration comparison.[^raw]

## Entities Mentioned

- [Planck Collaboration / CMB](../entities/planck.md) — Primary CMB temperature and polarization experiment and likelihood analysis.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — High-resolution CMB experiment (ACTe and ACTs fields, D13).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — High-resolution CMB experiment (R12, S12, K11).[^raw]
- [WMAP](../entities/wmap.md) — Auxiliary large-scale CMB polarization likelihood (WP) and *WMAP*-7/*WMAP*-9 comparison dataset.[^raw]

## Concepts Covered

- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Modeled via fixed thermal (tSZ) and kinetic (kSZ) templates plus tSZ$\times$CIB anti-correlation, with tSZ vanishing near $217\ \mathrm{GHz}$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation combining Planck, WP, and high-$\ell$ CMB likelihoods with nuisance foreground and calibration priors.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Full covariance matrices incorporating beam eigenmode uncertainties and foreground curvature corrections.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Detector bandpass variations, beam uncertainties, $4\ \mathrm{K}$ cooler line residuals at $\ell \sim 1800$, and low-$\ell$ HFI polarization gain/bandpass systematics.[^raw]

## Limitations & Caveats

- Correlations between Planck and ACT/SPT power spectra over overlapping multipole ranges, as well as correlations between broad ACT and SPT bandpowers in $\chi^2$ diagnostics, are neglected.[^raw]
- The CIB power spectrum is approximated by a single power law over $500 \lesssim \ell \lesssim 3000$ rather than modeling the transition between two-halo and one-halo clustering, and is assumed perfectly correlated across neighboring frequencies.[^raw]
- HFI polarization spectra at $\ell \lesssim 200$ suffer from non-linear gain-like variations and residual bandpass mismatches, preventing their inclusion in the 2013 likelihood; only high-multipole $TE$ and $EE$ spectra are shown as consistency checks.[^raw]
- A $2.4$--$3.1\,\sigma$ dip near $\ell \sim 1800$ in the $217\times 217$ spectrum is identified as an instrumental systematic from incomplete removal of $4\ \mathrm{K}$ cooler lines, and the observed power spectrum at $\ell \lesssim 30$ sits below the best-fit base $\Lambda$CDM prediction.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Planck Collaboration (2014). "Planck 2013 results. XVI. Cosmological parameters." 2014A&A...571A..16P.
