---
type: Source
title: "CFHTLenS tomographic weak lensing cosmological parameter constraints: Mitigating the impact of intrinsic galaxy alignments"
description: "First multi-bin tomographic weak lensing analysis of CFHTLenS that simultaneously fits cosmological parameters and an intrinsic galaxy alignment model to mitigate II and GI contamination."
tags: ["weak-lensing", "cosmic-shear", "intrinsic-alignments"]
aliases: ["2013MNRAS.432.2433H", "1303.1808"]
bibcode: "2013MNRAS.432.2433H"
arxiv: "1303.1808"
doi: "10.48550/arXiv.1303.1808"
year: 2013
first_author: "Heymans, Catherine"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.432.2433H"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.432.2433H"
    title: "CFHTLenS tomographic weak lensing cosmological parameter constraints: Mitigating the impact of intrinsic galaxy alignments"
    author: "human:heymans"
    last_modified: "2013-01-01T00:00:00Z"
---

# Heymans (2013): CFHTLenS tomographic weak lensing cosmological parameter constraints: Mitigating the impact of intrinsic galaxy alignments

## Summary

This paper presents a finely-binned tomographic [Cosmic Shear](../concepts/cosmic-shear.md) analysis of the 154 square degree Canada-France-Hawaii Telescope Lensing Survey ([CFHTLenS](../entities/cfhtlens.md)), observed in five optical bands ($u^*g'r'i'z'$) as part of [CFHTLS](../entities/cfhtls.md).[^raw] Using the 75 per cent subset of survey data verified as science-ready and free of significant systematic errors, the authors select galaxies with photometric redshifts $0.2 < z_{\rm BPZ} < 1.3$ (weighted mean $\bar{z} = 0.75$, weighted median $z_{\rm m} = 0.70$, and effective number density $n_{\rm eff} = 11\,{\rm arcmin}^{-2}$) and measure 21 sets of two-point shear correlation functions across six tomographic redshift bins over angular scales $1.5 < \theta < 35\,{\rm arcmin}$.[^raw]

To prevent astrophysical contamination from [Intrinsic Alignments](../concepts/intrinsic-alignments.md)—both intrinsic-intrinsic (II) correlations between physically nearby galaxies and gravitational-intrinsic (GI) shear-shape correlations along the line of sight—the authors perform a simultaneous fit of the cosmological model and a one-parameter non-linear intrinsic alignment model with amplitude $A$.[^raw] Covariance matrices for the large tomographic data vector are estimated from N-body lensing simulations to capture non-Gaussianity on small angular scales, and cosmological sampling is performed with a Population Monte Carlo method.[^raw]

Combining CFHTLenS tomographic weak lensing with cosmic microwave background data from [WMAP](../entities/wmap.md) (WMAP7), baryon acoustic oscillation measurements from [BOSS](../entities/boss.md) DR9, and an [HST](../entities/hst.md) distance-ladder prior on $H_0$ breaks parameter degeneracies and yields tight constraints on flat $\Lambda$CDM and $w$CDM cosmologies.[^raw] Splitting the sample by best-fit photometric spectral type reveals a clear galaxy-type dependence: early-type galaxies exhibit a significant non-zero intrinsic alignment signal, whereas late-type galaxies are consistent with zero intrinsic alignment.[^raw]

## Key Claims & Measurements

- **Flat $\Lambda$CDM cosmological constraints:** Combining CFHTLenS tomographic weak lensing with WMAP7, BOSS, and the HST $H_0$ prior yields $\sigma_8 = 0.799 \pm 0.015$ and $\Omega_{\rm m} = 0.271 \pm 0.010$.[^raw]
- **Flat $w$CDM dark energy constraint:** Combining CFHTLenS with WMAP7, BOSS, and the HST $H_0$ prior constrains the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) parameter to $w = -1.02 \pm 0.09$.[^raw]
- **Combined-sample intrinsic alignment amplitude:** For the full galaxy sample, the net intrinsic alignment amplitude is consistent with zero, $A \simeq -0.5 \pm 0.8$.[^raw]
- **Early-type intrinsic alignment detection:** For the 20 per cent of galaxies whose 5-band photometry is best-fit by an early-type SED, the authors detect a non-zero intrinsic alignment signal of $A \simeq 5 \pm 2$, roughly five times the fiducial model amplitude $A = 1$.[^raw]
- **Late-type intrinsic alignment null result:** For the late-type galaxy sample, the intrinsic alignment amplitude is consistent with zero, $A \simeq 0.2 \pm 0.8$ (within $1\sigma$ of the fiducial $A = 1$).[^raw]
- **Complementarity of probes:** CFHTLenS combined with WMAP7 and the HST $H_0$ prior generally yields tighter parameter constraints than BOSS with WMAP7 and the HST $H_0$ prior; adding BOSS to CFHTLenS+WMAP7+$H_0$ primarily improves constraints on $\Omega_{\rm m}$, and significantly improves other parameters only in a curved $w$CDM model.[^raw]
- **CFHTLenS sample properties:** Over $0.2 < z_{\rm BPZ} < 1.3$ in the 75 per cent science-ready subset of the 154 square degree survey, the galaxy sample has weighted mean redshift $\bar{z} = 0.75$, weighted median redshift $z_{\rm m} = 0.70$, and effective weighted number density $n_{\rm eff} = 11\,{\rm arcmin}^{-2}$.[^raw]

## Key Equations & Formalism

- **Observed galaxy ellipticity in the weak shear limit ($|\gamma| \ll 1$):**
  $$\epsilon_{\rm obs} = \epsilon_{\rm s} + \gamma$$
  where $\epsilon_{\rm obs}$ is the observed galaxy ellipticity, $\epsilon_{\rm s}$ is the intrinsic galaxy ellipticity, and $\gamma$ is the cosmological weak lensing shear.[^raw]

- **Decomposition of the observed angular two-point correlation function:**
  $$\langle \epsilon_{\rm obs}^a \epsilon_{\rm obs}^b \rangle = \langle \epsilon_{\rm s}^a \epsilon_{\rm s}^b \rangle + \langle \epsilon_{\rm s}^a \gamma^b \rangle + \langle \gamma^a \epsilon_{\rm s}^b \rangle + \langle \gamma^a \gamma^b \rangle$$
  where $(a, b)$ denote galaxy pairs separated by angle $\theta$, $\langle \gamma^a \gamma^b \rangle$ is the cosmological shear correlation function (GG), $\langle \epsilon_{\rm s}^a \epsilon_{\rm s}^b \rangle$ is the intrinsic-intrinsic (II) alignment term, and $\langle \epsilon_{\rm s}^a \gamma^b \rangle + \langle \gamma^a \epsilon_{\rm s}^b \rangle$ represents the gravitational-intrinsic (GI) shear-shape correlation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\epsilon_{\rm obs}$ | Observed galaxy ellipticity | dimensionless |
| $\epsilon_{\rm s}$ | Intrinsic galaxy ellipticity | dimensionless |
| $\gamma$ | Cosmological weak lensing shear | dimensionless |
| $\theta$ | Angular separation between galaxy pairs | arcmin |
| $z_{\rm BPZ}$ | Most probable BPZ photometric redshift estimate | dimensionless |
| $z_{\rm m}$ | Weighted median redshift of the galaxy sample | dimensionless |
| $n_{\rm eff}$ | Effective weighted galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $\sigma_8$ | Normalization of the matter power spectrum | dimensionless |
| $\Omega_{\rm m}$ | Matter density parameter | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $A$ | Amplitude scaling parameter of the intrinsic alignment model | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $D_V(z)/r_s$ | BAO volume-averaged distance to sound horizon ratio | dimensionless |

## Data, Mocks & Tools Used

- [CFHTLenS](../entities/cfhtlens.md) — 154 square degree five-band ($u^*g'r'i'z'$) weak lensing survey across four contiguous fields (W1–W4), providing shear and photometric redshift catalogues.[^raw]
- [THELI](../entities/theli.md) — Weak lensing data reduction pipeline used for CFHTLenS image processing.[^raw]
- [lensfit](../entities/lensfit.md) — Shear measurement code providing galaxy ellipticities $\epsilon_{\rm obs}$ and inverse-variance weights.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift code used to estimate $z_{\rm BPZ}$, redshift probability distributions $P(z)$, and best-fit spectral types $T_{\rm BPZ}$.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 cosmic microwave background temperature and temperature-polarization power spectra.[^raw]
- [BOSS](../entities/boss.md) — SDSS DR9 BAO reconstructed distance constraint $D_V(z=0.57)/r_s = 13.67 \pm 0.22$.[^raw]
- [HST](../entities/hst.md) — Distance ladder Gaussian prior $H_0 = 73.8 \pm 2.4\,{\rm km\,s^{-1}\,Mpc^{-1}}$.[^raw]
- **Clone N-body Lensing Simulations** (`entities/clone`, candidate) — High-resolution N-body lensing simulation suite used to estimate the non-Gaussian covariance matrix.[^raw]

## Entities Mentioned

- [CFHTLenS](../entities/cfhtlens.md) — Primary weak lensing survey analysed in this work.
- [CFHTLS](../entities/cfhtls.md) — Parent imaging survey on the 3.6m Canada-France-Hawaii Telescope.
- [WMAP](../entities/wmap.md) — CMB data set (WMAP7) combined with CFHTLenS.
- [BOSS](../entities/boss.md) — Spectroscopic BAO survey (DR9) combined with CFHTLenS.
- [SDSS](../entities/sdss.md) — Survey providing DR9 BOSS data and earlier LRG/Stripe 82 intrinsic alignment studies.
- [HST](../entities/hst.md) — Source of the $H_0$ distance-ladder prior and COSMOS lensing survey.
- [COSMOS](../entities/cosmos.md) — Earlier HST tomographic weak lensing survey discussed in context.
- [BPZ](../entities/bpz.md) — Photometric redshift estimation code used on CFHTLenS.
- [THELI](../entities/theli.md) — Image processing pipeline for CFHTLenS.
- [lensfit](../entities/lensfit.md) — Weak lensing shear measurement algorithm.
- **WiggleZ** (`entities/wigglez`, candidate) — Spectroscopic survey providing blue-galaxy intrinsic alignment constraints out to $z \sim 0.7$.
- **COMBO-17** (`entities/combo-17`, candidate) — Earlier multi-band weak lensing survey.
- **MegaZ-LRG** (`entities/megaz-lrg`, candidate) — Luminous Red Galaxy sample out to $z \sim 0.6$ used in prior intrinsic alignment measurements.

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic two-point shear correlation function measurements across six redshift bins.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Simultaneous modeling and marginalisation of II and GI contamination via a one-parameter non-linear alignment model, plus early/late-type split.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Six-bin tomographic selection over $0.2 < z_{\rm BPZ} < 1.3$ using $P(z)$ distributions.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Geometric distance constraint from BOSS DR9 combined with weak lensing.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constraints on $w$ in flat and curved $w$CDM cosmologies.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Simulation-based covariance estimation from N-body lensing lines of sight and matrix inversion noise biases.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Population Monte Carlo parameter estimation over cosmology and intrinsic alignment nuisance parameters.

## Limitations & Caveats

- **Single-parameter intrinsic alignment model:** The analysis assumes a simple one-parameter scaling $A$ of the II and GI contamination expected from a linear tidal field alignment model, which may not capture the full angular, redshift, or galaxy-type dependence (such as angular momentum-induced alignments in late-type galaxies).[^raw]
- **Finite simulation box and line-of-sight limits:** Estimating the covariance matrix from N-body lensing simulations truncates large-scale modes due to the finite simulated box size (limiting the maximum angular scale to $\theta < 35\,{\rm arcmin}$) and restricts the size of the data vector that can be inverted without noise bias due to the finite number of independent simulated lines of sight.[^raw]
- **Survey subset selection:** Only 75 per cent of the 154 square degree CFHTLenS area passed the systematic error tests and was used in the cosmological analysis.[^raw]

## Key Figures

- `newFig4.png` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `Fig5.png` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `Fig6.png` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `Fig7.png` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `Fig8.png` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `Fig11.png` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `nofz.pdf` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `xip_tomo.pdf` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `data_comp.pdf` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `data_red_blue_comp.pdf` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]
- `red_opt_comp.pdf` — Figure file in raw directory (caption omitted from truncated paper text).[^raw]

[^raw]: Heymans, Catherine (2013). "CFHTLenS tomographic weak lensing cosmological parameter constraints: Mitigating the impact of intrinsic galaxy alignments." 2013MNRAS.432.2433H.
