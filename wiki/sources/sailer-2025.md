---
type: Source
title: "Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6"
description: "Cross-correlation analysis of four DESI Legacy Survey DR9 Luminous Red Galaxy redshift bins with Planck PR4 and ACT DR6 CMB lensing maps using a Hybrid EFT model to constrain late-time structure growth."
tags: ["cosmology", "cmb-lensing", "galaxy-clustering"]
aliases: ["2025JCAP...06..008S", "2407.04607"]
bibcode: "2025JCAP...06..008S"
arxiv: "2407.04607"
doi: "10.48550/arXiv.2407.04607"
year: 2025
first_author: "Sailer, Noah"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...06..008S"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...06..008S"
    title: "Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6"
    author: "human:sailer"
    last_modified: "2025-01-01T00:00:00Z"
---

# Sailer (2025): Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6

## Summary
This paper presents a tomographic cross-correlation analysis of photometric Luminous Red Galaxies (LRGs) from the DESI Legacy Imaging Survey DR9 with CMB lensing convergence maps from [Planck](../entities/planck.md) PR4 and [ACT](../entities/act.md) DR6, complementing a companion measurements paper.[^raw] Motivated by an earlier DESI LRG $\times$ *Planck* PR3 study that reported $S_8 = 0.725 \pm 0.030$ ($\sim 3\sigma$ below *Planck* 2018 primary CMB), this work incorporates lower-noise CMB lensing reconstructions, an updated LRG sample with spectroscopically calibrated redshift distributions, improved treatment of mask-induced mode couplings, and a Hybrid Effective Field Theory (HEFT) emulator.[^raw]

The LRG sample spans four photometric redshift bins ($z_1$–$z_4$) covering $0.4 \lesssim z \lesssim 1$ across $18200\text{ deg}^2$ ($16600\text{ deg}^2$ overlap with *Planck* PR4 and $7900\text{ deg}^2$ with ACT DR6).[^raw] The paper cross-validates the fiducial power spectra and hybrid covariance from the companion paper against an independent pseudo-$C_\ell$ pipeline, implements analytic marginalization over linear nuisance parameters (shot noise and counterterms) and Bayesian Probability-to-Exceed (PTE) goodness-of-fit diagnostics, and performs systematics checks on imaging weights, Galactic extinction, and redshift distribution variations.[^raw]

## Key Claims & Measurements
- **Scale and redshift sensitivity:** For $\ell_{\rm max} = 600$, the data probe $0.4 \lesssim z \lesssim 1$, with $70\%$ of the raw signal-to-noise ratio (SNR) originating from $k < 0.3\,h\,{\rm Mpc}^{-1}$; after marginalizing over higher-order astrophysical uncertainties in HEFT, the $S_8$ constraint is predominantly sensitive to linear scales ($k < 0.1\,h\,{\rm Mpc}^{-1}$).[^raw]
- **LRG footprint and overlap:** The binary LRG footprint covers $18200\text{ deg}^2$ at a surface density of $500\text{ deg}^{-2}$, overlapping over approximately $16600\text{ deg}^2$ with *Planck* PR4 and $7900\text{ deg}^2$ with ACT DR6.[^raw]
- **Sample purity and spectroscopic calibration:** Only $0.3\%$ of the photometric LRG sample is classified as stars by DESI spectroscopic data.[^raw] Redshift distributions are calibrated using $2.3$ million LRG spectra from DESI Survey Validation and Y1, which have a $1.3\%$ redshift failure rate and $0.2\%$ catastrophic failure rate ($>1000\text{ km/s}$).[^raw]
- **Tomographic bin properties and best-fit linear bias (PR4+DR6):**
  - $z_1$: $z_{\rm eff} = 0.470$, $b_1^E = 1.8$, $\bar{z} = 0.470$, $\Delta z = 0.063$, $s_\mu = 0.972$, $\bar{n}_\theta = 81.9\text{ deg}^{-2}$, $10^6\,{\rm SN}^{\rm 2D} = 4.07$.[^raw]
  - $z_2$: $z_{\rm eff} = 0.625$, $b_1^E = 2.0$, $\bar{z} = 0.628$, $\Delta z = 0.074$, $s_\mu = 1.044$, $\bar{n}_\theta = 148.1\text{ deg}^{-2}$, $10^6\,{\rm SN}^{\rm 2D} = 2.25$.[^raw]
  - $z_3$: $z_{\rm eff} = 0.785$, $b_1^E = 2.2$, $\bar{z} = 0.791$, $\Delta z = 0.078$, $s_\mu = 0.974$, $\bar{n}_\theta = 162.4\text{ deg}^{-2}$, $10^6\,{\rm SN}^{\rm 2D} = 2.05$.[^raw]
  - $z_4$: $z_{\rm eff} = 0.914$, $b_1^E = 2.4$, $\bar{z} = 0.924$, $\Delta z = 0.096$, $s_\mu = 0.988$, $\bar{n}_\theta = 148.3\text{ deg}^{-2}$, $10^6\,{\rm SN}^{\rm 2D} = 2.25$.[^raw]
- **Systematic weight stability:** Imaging systematic weights affect the galaxy auto-spectra $C^{gg}_\ell$ by less than $1\%$ on the scales used in the analysis.[^raw]
- **Pipeline consistency:** Linear-theory $S_8$ constraints from *Planck* PR4 + ACT DR6 obtained with the independent ancillary pseudo-$C_\ell$ pipeline and analytic covariance are identical to three decimal places to those from the companion paper's fiducial measurements and hybrid covariance.[^raw]
- **Monte-Carlo normalization correction:** Anisotropic filtering in *Planck* PR4 introduces $\mathcal{O}(10\%)$ variations in the Monte-Carlo normalization correction across different LRG sub-footprints (North, DECaLS, DES).[^raw]

## Key Equations & Formalism
- **Limber approximation for angular power spectra:**
  $$C^{ab}_\ell \simeq \int d\chi \frac{W^a(\chi) W^b(\chi)}{\chi^2} P_{ab}(\ell\chi^{-1}) = \ell^{-1}\int dk \, W^a(k^{-1}\ell) \, W^b(k^{-1}\ell) \, P_{ab}(k)$$
  where $\chi$ is comoving distance, $W^a(\chi)$ and $W^b(\chi)$ are projection kernels, and $P_{ab}(k)$ is the 3D cross-power spectrum.[^raw]
- **Monte-Carlo normalization correction for CMB lensing cross-correlations:**
  $$(\text{MC correction})_L = \frac{\sum_{\ell} W_{L\ell} \sum_{i=1}^{N_\text{sim}} \sum_{m=-\ell}^\ell \{M^\kappa \kappa^i\}_{\ell m}\{M^g \kappa^i\}^*_{\ell m}}{\sum_{\ell} W_{L\ell} \sum_{i=1}^{N_\text{sim}} \sum_{m=-\ell}^\ell \{M^\kappa \hat{\kappa}^i\}_{\ell m}\{M^g \kappa^i\}^*_{\ell m}}$$
  where $M^\kappa$ and $M^g$ are the CMB lensing and galaxy masks, $\kappa^i$ and $\hat{\kappa}^i$ are the input and reconstructed CMB lensing convergence in simulation $i$, and $W_{L\ell}$ is the bandpower window function.[^raw]
- **Analytic marginalization over linear nuisance parameters $\bm{\phi}$:**
  $$P_m(\bm{\theta}|\bm{d}) \equiv \int d\bm{\phi}\,\,P(\bm{\theta},\bm{\phi}|\bm{d}) \propto e^{-\frac{1}{2}\bm{\delta}^T \bm{C}^{-1}_d \bm{\delta}} \,\, e^{\frac{1}{2} \bm{V}^{T} \bm{M}\bm{V}} \,\, \sqrt{{\rm det}(\bm{M})} \,\, P(\bm{\theta})$$
  for theory $\bm{t}(\bm{\theta},\bm{\phi}) = \bm{A}(\bm{\theta}) + \sum_i \phi_i \bm{B}_i(\bm{\theta})$, $\bm{\delta} \equiv \bm{A}-\bm{d}$, $(\bm{M}^{-1})_{ij} \equiv \bm{B}_i^T \bm{C}^{-1}_d\bm{B}_j + (\bm{C}^{-1}_\phi)_{ij}$, and $V_i \equiv \bm{B}^T_i \bm{C}^{-1}_d \bm{\delta} - (\bm{C}_\phi^{-1} \bm{\mu})_i$.[^raw]
- **Bayesian Probability to Exceed (PTE):**
  $${\rm PTE} = \int d\bm{\theta} \,\, d\bm{\phi} \left[ 1 - \frac{1}{\Gamma(N_d/2)} \gamma \left( \frac{N_d}{2}, \frac{\chi^2(\bm{\theta},\bm{\phi},\bm{d})}{2} \right) \right] P(\bm{\theta},\bm{\phi}|\bm{d})$$
  where $N_d$ is the number of data points, $\gamma(s,x)$ is the incomplete gamma function, and $\chi^2(\bm{\theta},\bm{\phi},\bm{d}) = (\bm{t}-\bm{d})^T \bm{C}_d^{-1} (\bm{t}-\bm{d})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Amplitude of structure growth parameter, $\sigma_8\sqrt{\Omega_m/0.3}$ | dimensionless |
| $S_8^\times$ | Best-constrained parameter combination, $\sigma_8(\Omega_m/0.3)^{0.4}$ | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}\,{\rm Mpc}$ spheres | dimensionless |
| $C_\ell^{\kappa g}, C_\ell^{gg}, C_\ell^{\kappa\kappa}$ | Angular CMB lensing–galaxy cross-, galaxy auto-, and lensing auto-spectra | dimensionless |
| $z_{\rm eff}, \bar{z}, \Delta z$ | Effective redshift, mean redshift, and redshift standard deviation | dimensionless |
| $b_1^E, b_1^L$ | Eulerian ($b_1^E = 1 + b_1^L$) and Lagrangian linear galaxy bias | dimensionless |
| $s_\mu$ | Number count magnification slope | dimensionless |
| $\bar{n}_\theta$ | Projected galaxy surface number density | $\mathrm{deg}^{-2}$ |
| ${\rm SN}^{\rm 2D}$ | Two-dimensional galaxy shot noise power | dimensionless ($\mathrm{sr}$) |
| $k_{\rm nl}, k_{\rm HEFT}$ | Nonlinear scale and maximum scale of percent-level HEFT validity | $h\,\mathrm{Mpc}^{-1}$ |
| $\bm{\theta}, \bm{\phi}$ | Generic non-linear model parameters and linear nuisance parameters | vector |
| $\bm{C}_d, \bm{C}_\phi$ | Data covariance matrix and Gaussian prior covariance on $\bm{\phi}$ | matrix |

## Data, Mocks & Tools Used
- [DESI](../entities/desi.md) — Legacy Imaging Survey DR9 Main LRG sample ($18200\text{ deg}^2$) and Survey Validation / Y1 spectroscopic redshifts for photo-$z$ calibration.[^raw]
- [Planck](../entities/planck.md) — PR4 (and PR3 for reanalysis/comparison) CMB lensing convergence maps and simulations.[^raw]
- [ACT](../entities/act.md) — DR6 CMB lensing convergence maps ($7900\text{ deg}^2$ overlap with LRGs) and simulations.[^raw]
- [DECaLS](../entities/decals.md) and [DES](../entities/des.md) — Southern optical ($g, r, z$) imaging surveys contributing to Legacy Survey DR9.[^raw]
- **BASS** (`entities/bass`, candidate) and **MzLS** (`entities/mzls`, candidate) — Northern optical ($g, r, z$) imaging surveys in Legacy Survey DR9.[^raw]
- [WISE](../entities/wise.md) and **unWISE** (`entities/unwise`, candidate) — Mid-infrared ($W1$–$W4$) photometry for LRG selection and veto masks.[^raw]
- [Gaia](../entities/gaia.md) — Stellar density map ($>2500\text{ deg}^{-2}$ cut) and veto masking.[^raw]
- [Buzzard](../entities/buzzard.md) — Mock galaxy catalogs used for model validation (as indicated in the figure set).[^raw]
- [HEALPix](../entities/healpix.md) — Pixelization (`nSide = 2048`) of LRG density contrast and weighted random maps.[^raw]

## Entities Mentioned
- [DESI](../entities/desi.md) — Spectroscopic and imaging survey providing the LRG sample and redshift calibration.[^raw]
- [Planck](../entities/planck.md) — Primary CMB and PR3/PR4 CMB lensing datasets.[^raw]
- [ACT](../entities/act.md) — DR6 CMB lensing dataset.[^raw]
- [DECaLS](../entities/decals.md) — Southern Legacy Survey imaging component.[^raw]
- [DES](../entities/des.md) — Southern Legacy Survey imaging component and external $S_8$ comparison probe ([DES Y1](../entities/des-y1.md), [DES Y3](../entities/des-y3.md)).[^raw]
- [BOSS](../entities/boss.md) — External galaxy clustering / RSD $S_8$ literature comparison.[^raw]
- [KiDS](../entities/kids.md), [HSC](../entities/hsc.md), [SPT-SZ](../entities/spt-sz.md), [HST](../entities/hst.md), and [eROSITA](../entities/erosita.md) — External weak-lensing and cluster cosmology $S_8$ comparisons.[^raw]
- [WISE](../entities/wise.md) and [Gaia](../entities/gaia.md) — Photometric selection, extinction/star masking, and veto masks.[^raw]
- [Buzzard](../entities/buzzard.md) — Simulation suite for mock validation.[^raw]

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Primary gravitational lensing observable cross-correlated with LRG positions.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Central cosmological context comparing late-time $S_8$ measurements against *Planck* primary CMB.[^raw]
- **Hybrid Effective Field Theory (HEFT)** (`concepts/hybrid-effective-field-theory`, candidate) — Fiducial forward model marginalizing over small-scale astrophysical uncertainties up to $k_{\rm HEFT} \simeq 0.6\,h\,{\rm Mpc}^{-1}$.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Eulerian and Lagrangian linear bias ($b_1^E = 1 + b_1^L$) and higher-order bias parameters.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Four tomographic LRG bins ($z_1$–$z_4$) calibrated with DESI spectroscopy.[^raw]
- **Magnification Bias** (`concepts/magnification-bias`, candidate) — Modeled using the number count slopes $s_\mu$ of each LRG bin.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytic vs. hybrid covariance matrices and consistency checks.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Analytic marginalization over linear parameters and Bayesian PTE evaluation.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Combined with LRG $\times$ CMB lensing for cosmological constraints.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md), [Cosmic Shear](../concepts/cosmic-shear.md), [Intrinsic Alignments](../concepts/intrinsic-alignments.md), and [Cluster Cosmology](../concepts/cluster-cosmology.md) — External $S_8$ probes discussed in the introduction.[^raw]

## Limitations & Caveats
- **Mask-induced mode couplings:** Standard MASTER pseudo-$C_\ell$ estimation does not forward-model mode couplings from masks and anisotropic filtering in CMB lensing cross-correlations, requiring a simulation-based Monte-Carlo normalization correction that varies at the $\mathcal{O}(10\%)$ level across LRG sub-footprints for *Planck* PR4.[^raw]
- **Image quality and stellar/extinction cuts:** Pixels with $E(B-V) \geq 0.15$, Gaia stellar density $> 2500\text{ deg}^{-2}$, fewer than two exposures in $g, r, z$, or weighted random density below $1/5$ of the mean are masked, while unapodized LRG masks are used.[^raw]
- **Scale and nuisance-parameter sensitivity:** Marginalizing over higher-order astrophysical counterterms and bias parameters in HEFT restricts the cosmological $S_8$ constraining power predominantly to linear scales ($k < 0.1\,h\,{\rm Mpc}^{-1}$), even though $70\%$ of raw SNR extends to $k < 0.3\,h\,{\rm Mpc}^{-1}$.[^raw]
- **Text excerpt completeness:** The middle sections of the source text provided for compilation (modeling details, full systematics tables, and final cosmological constraint sections) are truncated in the input extract, so final $S_8$/$\sigma_8$ posterior values from \S\ref{sec:results} are not directly transcribed here.[^raw]

## Key Figures
- `dNdz_variations.pdf` — Spectroscopically calibrated normalized redshift distributions $\phi(z)$ for the four LRG bins ($z_1$–$z_4$) and variations $\Delta\phi(z)$ across the North, DECaLS, and DES imaging regions.[^raw]
- `cgg_variations_compilation.pdf` — Compilation of systematic variations in the galaxy auto-spectra $C^{gg}_\ell$, illustrating that imaging systematic weights alter $C^{gg}_\ell$ by less than $1\%$ on analysis scales.[^raw]
- `analytic_marg.pdf` — Comparison of analytic versus brute-force marginalization over shot noise and counterterms for a $z_3$ HEFT model prediction with a *Planck* PR4-like covariance.[^raw]
- `S8_sig8_compilation_vertical.pdf`, `S8z_sigma8z.pdf`, `beyondLimber.pdf`, `cgg_ngc-decals_vs_sgc-decals.pdf`, `cgg_vs_decpm15.pdf`, `cgg_vs_imaging_footprint.pdf`, `cgigj.pdf`, `corr_ebv_sysweights.pdf`, `data_and_best_fit.pdf`, `dr6_alternates.pdf`, `fit_to_buzzard.pdf`, `fit_to_buzzard_MI.pdf` — Additional extracted figure files present in the raw directory for this paper.[^raw]

[^raw]: Sailer, Noah (2025). "Cosmological constraints from the cross-correlation of DESI Luminous Red Galaxies with CMB lensing from Planck PR4 and ACT DR6." 2025JCAP...06..008S.
