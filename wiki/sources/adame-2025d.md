---
type: Source
title: "DESI 2024 VII: cosmological constraints from the full-shape modeling of clustering measurements"
description: "Cosmological constraints on LCDM, time-varying dark energy, neutrino mass, and modified gravity from combining DESI DR1 full-shape clustering with BAO and external CMB, supernova, and DES Y3 data."
tags: ["cosmology", "full-shape-clustering", "desi-dr1"]
aliases: ["2025JCAP...07..028A", "2411.12022"]
bibcode: "2025JCAP...07..028A"
arxiv: "2411.12022"
doi: "10.1088/1475-7516/2025/07/028"
year: 2025
first_author: "Adame, A. G."
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:29Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...07..028A"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...07..028A"
    title: "DESI 2024 VII: cosmological constraints from the full-shape modeling of clustering measurements"
    author: "human:adame"
    last_modified: "2025-01-01T00:00:00Z"
---

# Adame (2025): DESI 2024 VII: cosmological constraints from the full-shape modeling of clustering measurements

## Summary

This paper presents the key cosmological parameter constraints from the full-shape (FS) modeling of galaxy and quasar clustering in Data Release 1 (DR1) of the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md), combined with DESI DR1 baryon acoustic oscillation (BAO) measurements including the $\mathrm{Ly}\alpha$ forest (`DESI (FS+BAO)`).[^raw] The analysis uses over 4.7 million unique galaxies and quasars across a $\sim 7{,}500\;\mathrm{deg}^2$ footprint over $0.1 < z < 2.1$ (split into six redshift bins covering BGS, LRG, ELG, and QSO tracers), modeling the monopole and quadrupole of the pre-reconstruction power spectrum over $0.02 < k / (h\,\mathrm{Mpc}^{-1}) < 0.20$ with $\Delta k = 0.005\;h\,\mathrm{Mpc}^{-1}$.[^raw] Unlike BAO-only measurements that probe background expansion geometry, adding the full-shape broadband signal makes DESI DR1 directly sensitive to the temporal growth of cosmic structure, the amplitude of mass fluctuations $\sigma_8$, neutrino masses, and modified gravity.[^raw]

The authors evaluate `DESI (FS+BAO)` both alone (supplemented by a Big Bang Nucleosynthesis prior on $\Omega_b h^2$ and a loose prior on $n_s$) and in combination with external datasets: [Planck Collaboration / CMB](../entities/planck.md) PR3/PR4 temperature, polarization, and [Planck](../entities/planck.md)+[Atacama Cosmology Telescope (ACT)](../entities/act.md) DR6 CMB lensing; Type Ia supernova (SN Ia) compilations (PantheonPlus, Union3, and DES-SN5YR); and [DES Year 3](../entities/des-y3.md) $3\times 2$-pt and $6\times 2$-pt angular clustering and weak-lensing measurements.[^raw] To prevent confirmation bias, the analysis applies catalog-level blinding to both the BAO peak position and the redshift-space distortion growth rate $f$.[^raw]

In flat $\Lambda$CDM, `DESI (FS+BAO)` + BBN + $n_s$ yields $\sim 3\%$ precision on $\Omega_m$ and tight constraints on $\sigma_8$, $S_8$, and $H_0$ in agreement with CMB and previous clustering analyses.[^raw] In extended models, adding full-shape information tightens the $w_0$–$w_a$ dark energy parameter space area by $\sim 20\%$ relative to BAO-only combinations while preserving a $2.5\sigma$–$3.8\sigma$ preference for $w_0 w_a$CDM over $\Lambda$CDM when combined with CMB and SN Ia data, strengthens the 95% upper bound on $\sum m_\nu$, and constrains the modified-gravity parameter $\mu_0$ to be consistent with general relativity.[^raw]

## Key Claims & Measurements

- **DESI DR1 discrete tracer sample:** Over 4.7 million unique galaxies and quasars over $\sim 7{,}500\;\mathrm{deg}^2$ in $0.1 < z < 2.1$, comprising 300,017 BGS ($0.1 < z < 0.4$), 2,138,600 LRG ($0.4 < z < 0.6$, $0.6 < z < 0.8$, $0.8 < z < 1.1$), 1,415,707 ELG ($1.1 < z < 1.6$, excluding 1,016,365 lower-$z$ ELGs that failed systematics checks), and 856,652 QSO ($0.8 < z < 2.1$), plus $\mathrm{Ly}\alpha$ forest BAO measurements out to $z < 4$.[^raw]
- **$\Lambda$CDM constraints (`DESI (FS+BAO)` + BBN + loose $n_s$ prior):** $\Omega_m = 0.2962 \pm 0.0095$, $\sigma_8 = 0.842 \pm 0.034$, $S_8 = 0.836 \pm 0.035$, and $H_0 = 68.56 \pm 0.75\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^raw]
- **$\Lambda$CDM with external probes:** Adding [DES Year 3](../entities/des-y3.md) ($6\times 2$-pt) shifts $\sigma_8$ and $S_8$ downward by $\sim 1\sigma$ and tightens uncertainties by factors of $\sim 2$ and $\sim 3$, respectively; combining `DESI (FS+BAO)` + CMB + DESY3 ($6\times 2$-pt) achieves $1\%$ precision on $\Omega_m$, $0.6\%$ on $\sigma_8$ and $S_8$, and $0.4\%$ on $H_0$.[^raw]
- **Time-varying dark energy ($w_0 w_a$CDM):** Adding full-shape to BAO + CMB + SN Ia shrinks the $w_0$–$w_a$ contour area by $\sim 20\%$, with preferences for $w_0 w_a$CDM over $\Lambda$CDM ($w_0=-1, w_a=0$) of $\Delta\chi^2_{\mathrm{MAP}} = -8.8$ ($2.5\sigma$, PantheonPlus), $\Delta\chi^2_{\mathrm{MAP}} = -14.5$ ($3.4\sigma$, Union3), and $\Delta\chi^2_{\mathrm{MAP}} = -17.5$ ($3.8\sigma$, DES-SN5YR).[^raw]
- **Neutrino mass upper limits (95% confidence):** $\sum m_\nu < 0.409\;\mathrm{eV}$ from `DESI (FS+BAO)` + BBN + loose $n_s$ prior, tightening to $\sum m_\nu < 0.071\;\mathrm{eV}$ when combined with CMB ($\sim 15\%$ stronger than DESI BAO + CMB).[^raw]
- **Modified gravity ($\mu_0, \Sigma_0$):** `DESI (FS+BAO)` alone constrains $\mu_0 = 0.11^{+0.45}_{-0.54}$ (consistent with GR $\mu_0 = 0$) while being insensitive to $\Sigma_0$; combining DESI + CMB + DESY3 ($3\times 2$-pt) + DES-SN5YR yields $\mu_0 = 0.04 \pm 0.22$ and $\Sigma_0 = 0.044 \pm 0.047$ (a factor of $4.7$ tighter on $\Sigma_0$ than $\mu_0$, consistent with GR).[^raw]

## Key Equations & Formalism

- **BBN joint prior covariance:** In analyses without CMB data, a joint BBN prior on $(\Omega_b h^2, N_{\mathrm{eff}})$ with mean $(0.02196, 3.034)$ is adopted from `PRyMordial` (with $N_{\mathrm{eff}}$ fixed to $3.044$ in models without extra light relics):
  $$\mathbf{C} = \begin{bmatrix} 4.03112260\times 10^{-7} & 7.30390042\times 10^{-5}\\ 7.30390042\times 10^{-5} & 4.52831584\times 10^{-2} \end{bmatrix}$$
  where $\Omega_b h^2$ is the physical baryon density and $N_{\mathrm{eff}}$ is the effective number of relativistic species.[^raw]
- **Full-shape Fourier-space clustering:** The pre-reconstruction tracer power spectrum $P(k, z)$ monopole and quadrupole moments are measured using the Yamamoto estimator over $0.02 < k / (h\,\mathrm{Mpc}^{-1}) < 0.20$ with $\Delta k = 0.005\;h\,\mathrm{Mpc}^{-1}$, related to theory predictions via a rotated window matrix and corrected for angular and radial integral constraints.[^raw]
- **Dark energy and modified gravity parameterizations:** Deviations from flat $\Lambda$CDM ($w_0 = -1, w_a = 0$) are tested via the $(w_0, w_a)$ dark energy equation-of-state model, and departures from general relativity ($\mu_0 = 0, \Sigma_0 = 0$) via the $(\mu_0, \Sigma_0)$ modified-gravity parameterization governing massive-particle clustering and massless-particle lensing, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift of tracers or BAO/FS bins | dimensionless |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $P(k, z)$ | Tracer power spectrum (monopole and quadrupole) | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $\xi(r, z)$ | Two-point correlation function at comoving separation $r$ | dimensionless |
| $D_A(z)$ | Angular diameter distance | $\mathrm{Mpc}$ |
| $H(z), H_0$ | Hubble parameter and Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $f$ | Linear growth rate of cosmic structure | dimensionless |
| $\Omega_m$ | Total matter density parameter today | dimensionless |
| $\Omega_b h^2$ | Physical baryon density | dimensionless |
| $\sigma_8$ | RMS amplitude of linear matter fluctuations in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $S_8$ | Lensing-weighted clustering amplitude parameter | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters ($w_0 = -1, w_a = 0$ in $\Lambda$CDM) | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $\mu_0, \Sigma_0$ | Modified-gravity parameters for massive clustering and lensing ($\mu_0 = \Sigma_0 = 0$ in GR) | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DR1 spectroscopic galaxy/quasar clustering (BGS, LRG, ELG, QSO) and $\mathrm{Ly}\alpha$ forest BAO measurements.[^raw]
- **EZmocks** (`entities/ezmocks`, candidate) — 1000 fast approximate mock catalogs used to estimate the power spectrum covariance matrix.[^raw]
- **RascalC** (`entities/rascalc`, candidate) — Semi-empirical two-point correlation function covariance prediction used to rescale the `EZmocks` covariance matrix.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — PR3 (`simall`, `Commander`, `plik`), PR4 (`CamSpec`, `LoLLiPoP`/`HiLLiPoP`), and `NPIPE` PR4 CMB lensing likelihoods.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6 CMB lensing reconstruction combined with `NPIPE` PR4.[^raw]
- [DES Year 3](../entities/des-y3.md) — $3\times 2$-pt (`MagLim` lenses + source shear) and $6\times 2$-pt (including CMB lensing) datavectors.[^raw]
- **PRyMordial** (`entities/prymordial`, candidate) — BBN code providing the $(\Omega_b h^2, N_{\mathrm{eff}})$ prior.[^raw]
- **PantheonPlus** (`entities/pantheonplus`, candidate), **Union3** (`entities/union3`, candidate), and **DES-SN5YR** (`entities/des-sn5yr`, candidate) — Type Ia supernova compilations.[^raw]

## Entities Mentioned

- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Primary Stage-IV spectroscopic survey providing DR1 full-shape and BAO data.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Source of DES-SN5YR supernovae and Y3 weak lensing/clustering data.[^raw]
- [DES Year 3](../entities/des-y3.md) — External $3\times 2$-pt and $6\times 2$-pt galaxy clustering, cosmic shear, and CMB lensing data.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB temperature, polarization, and lensing data.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6 CMB lensing reconstruction.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Predecessor SDSS-III/IV spectroscopic surveys compared against DESI DR1.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Parent survey of BOSS/eBOSS.[^raw]
- [DECaLS](../entities/decals.md) — Part of the DESI Legacy Imaging Surveys.[^raw]

## Concepts Covered

- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard-ruler distance information combined with full-shape clustering.[^raw]
- [Redshift-space distortions (RSD)](../concepts/redshift-space-distortions.md) — Anisotropic clustering multipoles sensitive to the growth rate $f$ and $\sigma_8$.[^raw]
- [Dark energy equation of state](../concepts/dark-energy-equation-of-state.md) — $(w_0, w_a)$ parameterization tested against $\Lambda$CDM.[^raw]
- [Cosmic shear](../concepts/cosmic-shear.md) — Weak lensing component of DES Y3 $3\times 2$-pt and $6\times 2$-pt data.[^raw]
- [Intrinsic alignments](../concepts/intrinsic-alignments.md) — Nuisance parameter marginalized in DES Y3 weak-lensing likelihoods.[^raw]
- [Photometric redshifts](../concepts/photometric-redshifts.md) — Used to define DES Y3 tomographic source and lens bins.[^raw]
- [S_8 tension](../concepts/s8-tension.md) — Consistency of DESI DR1 $\sigma_8$ and $S_8$ with CMB and weak-lensing probes.[^raw]
- [Baryonic feedback](../concepts/baryonic-feedback.md) — Mitigated via scale cuts in the DES Y3 $3\times 2$-pt likelihood.[^raw]
- [CMB lensing](../concepts/cmb-lensing.md) — Planck PR4 + ACT DR6 lensing reconstruction and DES Y3 $6\times 2$-pt cross-correlations.[^raw]
- [Covariance estimation](../concepts/covariance-estimation.md) — `EZmocks` covariance rescaled to match `RascalC`.[^raw]

## Limitations & Caveats

- The lower-redshift ELG sample ($1{,}016{,}365$ objects) failed systematics checks and is excluded from the cosmological analysis.[^raw]
- The full-shape analysis restricts to the power spectrum monopole and quadrupole over $0.02 < k / (h\,\mathrm{Mpc}^{-1}) < 0.20$ (excluding the hexadecapole and smaller scales), and $\mathrm{Ly}\alpha$ forest data contribute only BAO geometry rather than growth.[^raw]
- DES Y3 ($3\times 2$-pt) data are assumed uncorrelated with `DESI (FS+BAO)`, and SN Ia data are omitted from the modified-gravity external combination because DESI and SN Ia values of $\Omega_m$ are in tension in a $\Lambda$CDM background.[^raw]
- The 95% upper limit on $\sum m_\nu$ is anti-correlated with the amount of lensing in CMB data and weakens when using CMB likelihoods with less excess lensing.[^raw]
- Marginalizing high-dimensional posteriors onto lower-dimensional parameter spaces can introduce projection effects, which are studied in supporting papers and summarized in the analysis.[^raw]

## Key Figures

- `Omegam_sigma8_H0_sample.pdf` — Constraints in the $\Omega_m$–$\sigma_8$–$H_0$ parameter space in $\Lambda$CDM.[^raw]
- `S8_whisker_4.pdf` — Whisker plot comparing $S_8$ constraints across DESI and external probes.[^raw]
- `Whisker_projection_effect.pdf` — Whisker plot illustrating the impact of prior/projection effects on parameter constraints.[^raw]
- `lss_all.pdf` — Summary of large-scale structure cosmological constraints across datasets.[^raw]
- `sig_8_lss.pdf` — Comparison of $\sigma_8$ constraints from LSS probes.[^raw]
- `mnu_all.pdf` — Constraints on the sum of neutrino masses $\sum m_\nu$ across dataset combinations.[^raw]
- `muSigmaFSCMB.pdf` — Modified-gravity $(\mu_0, \Sigma_0)$ constraints from DESI full-shape and CMB.[^raw]
- `muSigmaCompareFSCMBDESY3.pdf` — Comparison of $(\mu_0, \Sigma_0)$ constraints adding DES Y3 $3\times 2$-pt data.[^raw]
- `w0wa-DESI+CMB+SN.pdf` — Constraints on $(w_0, w_a)$ from DESI (FS+BAO) + CMB + SN Ia.[^raw]
- `w0waCDM-Om-sigma8-constraints.pdf` — Constraints on $(\Omega_m, \sigma_8)$ in the $w_0 w_a$CDM model.[^raw]
- `w0waCDM_triangle_plot_DESI+CMB+SN.pdf` — Posterior triangle plot for $w_0 w_a$CDM from DESI + CMB + SN Ia.[^raw]

[^raw]: Adame, A. G. (2025). "DESI 2024 VII: cosmological constraints from the full-shape modeling of clustering measurements." 2025JCAP...07..028A.
