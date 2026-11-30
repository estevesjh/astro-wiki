---
type: Source
title: "KiDS+VIKING-450 and DES-Y1 combined: Mitigating baryon feedback uncertainty with COSEBIs"
description: "Joint tomographic cosmic shear analysis of KV450 and DES-Y1 using COSEBIs, demonstrating reduced sensitivity to baryon feedback and finding S_8 = 0.755^{+0.019}_{-0.021} in 3.2sigma tension with Planck."
tags: ["cosmology", "cosmic-shear", "baryonic-feedback"]
aliases: ["2020A&A...634A.127A", "1910.05336"]
bibcode: "2020A&A...634A.127A"
arxiv: "1910.05336"
doi: "10.48550/arXiv.1910.05336"
year: 2020
first_author: "Asgari, Marika"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020A&A...634A.127A"
sources:
  - id: "raw"
    resource: "../../raw/2020A&A...634A.127A"
    title: "KiDS+VIKING-450 and DES-Y1 combined: Mitigating baryon feedback uncertainty with COSEBIs"
    author: "human:asgari"
    last_modified: "2020-01-01T00:00:00Z"
---

# Asgari (2020): KiDS+VIKING-450 and DES-Y1 combined: Mitigating baryon feedback uncertainty with COSEBIs

## Summary
This paper presents the first tomographic cosmic shear analysis using Complete Orthogonal Sets of E/B-Integrals (COSEBIs) applied to the Kilo-Degree Survey plus VIKING-450 (KV450) and the Dark Energy Survey Year 1 (DES-Y1) datasets, both individually and in combination.[^raw] COSEBIs cleanly separate E- and B-modes over a finite angular range while capturing cosmological information in a compact set of discrete modes (the first five logarithmic modes, $n = 1\text{--}5$, are used here), allowing B-mode systematics tests to confirm that no significant B-modes are present in the data.[^raw]

By comparing the Fourier-space window functions $W_n(\ell)$ of COSEBIs against the Bessel kernels of the standard shear two-point correlation functions (2PCFs) $\xi_\pm(\theta)$, the authors demonstrate that COSEBIs are substantially less sensitive to high-$\ell$ (small physical scale) power where uncertain baryon feedback processes operate.[^raw] This reduced sensitivity permits the inclusion of smaller angular scales ($[0.5', 250']$ for DES-Y1 and $[0.5', 300']$ for KV450) than in the fiducial DES-Y1 2PCF analysis, tightening DES-Y1 constraints while marginalising over baryon feedback.[^raw] Adopting homogeneous priors, non-linear modelling, and spectroscopically calibrated (DIR) redshift distributions across both surveys, the joint flat $\Lambda$CDM analysis yields $S_8 = 0.755^{+0.019}_{-0.021}$, representing a $3.2\sigma$ tension with the Planck Legacy cosmic microwave background measurement.[^raw]

## Key Claims & Measurements
- **Joint KV450 + DES-Y1 constraint:** Under a flat $\Lambda$CDM model with DIR spectroscopically calibrated redshift distributions and harmonised priors, the combined COSEBIs analysis gives $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5} = 0.755^{+0.019}_{-0.021}$, in $3.2\sigma$ tension with Planck Legacy (TT,TE,EE+lowE, $S_8 = 0.834 \pm 0.016$).[^raw]
- **Comparison with joint 2PCF analysis:** The joint COSEBIs constraint agrees with the earlier KV450 + DES-Y1 2PCF analysis of Joudaki et al. (2019), $S_8 = 0.762^{+0.025}_{-0.024}$ ($2.5\sigma$ tension with Planck), with tighter uncertainties and a stronger preference for lower $\Omega_{\rm m}$ in DES-Y1 due to the inclusion of smaller angular scales and the COSEBIs weighting.[^raw]
- **DES-Y1 constraint improvement:** Including angular scales down to $[0.5', 250']$ with COSEBIs tightens the DES-Y1 $S_8$ confidence region by $17\%$ relative to Troxel et al. (2018a) (T18), and improves the joint $(S_8, \Omega_{\rm m})$ constraints by $20\%$.[^raw]
- **KV450 constraint comparison:** Using the same $[0.5', 300']$ angular range as Hildebrandt et al. (2020) (H20), COSEBIs yield a $3\%$ reduction in the $S_8$ confidence region for KV450.[^raw]
- **DES-Y1 setup sensitivity:** Exploring three DES-Y1 analysis configurations yields $S_8 = 0.779^{+0.018}_{-0.038}$ (T18 setup with DES `BPZ` redshifts), $S_8 = 0.784^{+0.025}_{-0.024}$ (H20 setup with DES `BPZ` redshifts), and $S_8 = 0.755 \pm 0.023$ (fiducial H20 setup with DIR spectroscopically calibrated redshifts).[^raw]
- **B-mode null test:** No significant B-modes are detected in the COSEBIs measurements, confirming the robustness of the cosmological E-mode signal.[^raw]
- **Baryon feedback mitigation:** Over $[0.5', 300']$, an extreme feedback model ($A_{\rm bar} = 1$ in HMCode, relative to dark-matter-only $A_{\rm bar} = 3.13$) alters COSEBIs by only $3\%$, compared to up to $30\%$ ($\xi_+$) and $55\%$ ($\xi_-$).[^raw] For medium feedback ($A_{\rm bar} = 2$), the maximum signal-to-noise impact is $\Delta\nu = 12\%$ for COSEBIs versus $\Delta\nu = 46\%$ for $\xi_\pm$ over $[0.5', 300']$ (or $\Delta\nu = 18\%$ with T18 scale cuts).[^raw] Marginalising over $A_{\rm bar}$ in the fiducial COSEBIs analysis shifts $S_8$ by $+0.4\sigma$ relative to dark-matter-only, while fixing OWLS-like feedback shifts $S_8$ by $+0.7\sigma$ (comparable to $+0.6\sigma$ in T18).[^raw]

## Key Equations & Formalism
- **Shear two-point correlation function estimator:**
  $$\hat\xi_\pm(\theta)=\frac{\sum_{ab} w_a w_b \left[\epsilon_{\rm t}({\pmb x}_a)\epsilon_{\rm t}({\pmb x}_b) \pm \epsilon_{\times}({\pmb x}_a)\epsilon_{\times}({\pmb x}_b)\right]}{\sum_{ab} w_a w_b (1+m_a)(1+m_b)}$$
  where $\epsilon_{\rm t}, \epsilon_\times$ are tangential and cross ellipticities for galaxy pairs at separation $\theta$, $w$ are galaxy weights, and $m$ is multiplicative shear bias.[^raw]
- **Modified Limber convergence power spectrum:**
  $$P_\kappa^{ij}(\ell)= \frac{9H_0^4\Omega_\mathrm{m}^2}{4c^4} \int_0^{\chi_\mathrm{h}}\mathrm{d}\chi\:\frac{g^i(\chi)g^j(\chi)}{a^2}\:P_\delta \left(\frac{\ell+1/2}{f_\mathrm{K}(\chi)},\chi\right)$$
  where $g^i(\chi)$ is the lensing efficiency kernel for tomographic bin $i$, $f_{\rm K}(\chi)$ is the comoving angular diameter distance, $a$ is the scale factor, and $P_\delta$ is the 3D matter power spectrum.[^raw]
- **COSEBIs real-space definition:**
  $$E_n^{ij} = \frac{1}{2} \int_{\theta_{\rm min}}^{\theta_{\rm max}} \mathrm{d}\theta\,\theta\: [T_{+n}(\theta)\,\xi^{ij}_+(\theta) + T_{-n}(\theta)\,\xi^{ij}_-(\theta)], \quad B_n^{ij} = \frac{1}{2} \int_{\theta_{\rm min}}^{\theta_{\rm max}}\mathrm{d}\theta\,\theta\: [T_{+n}(\theta)\,\xi^{ij}_+(\theta) - T_{-n}(\theta)\,\xi^{ij}_-(\theta)]$$
  where $T_{\pm n}(\theta)$ are filter functions with compact support on $[\theta_{\rm min}, \theta_{\rm max}]$ that cleanly separate E- and B-modes.[^raw]
- **COSEBIs Fourier-space relation:**
  $$E_n^{ij} = \int_0^{\infty} \frac{\mathrm{d}\ell\,\ell}{2\pi}P^{ij}_{\mathrm{E}}(\ell)\,W_n(\ell), \quad B_n^{ij} = \int_0^{\infty} \frac{\mathrm{d}\ell\,\ell}{2\pi}P^{ij}_{\mathrm{B}}(\ell)\,W_n(\ell)$$
  where $W_n(\ell)$ are the Hankel transforms of $T_{\pm n}(\theta)$ peaking near $2\pi/\theta_{\rm max}$ and vanishing at both low and high $\ell$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Matter density parameter | dimensionless |
| $E_n^{ij}, B_n^{ij}$ | Logarithmic COSEBIs E-mode and B-mode statistics for redshift bins $i, j$ | dimensionless |
| $T_{\pm n}(\theta)$ | Real-space COSEBIs filter functions for mode $n$ | $\mathrm{arcmin}^{-2}$ (on $[\theta_{\min}, \theta_{\max}]$) |
| $W_n(\ell)$ | Fourier-space COSEBIs weight functions (Hankel transforms of $T_{\pm n}$) | dimensionless |
| $\xi_\pm(\theta)$ | Shear two-point correlation functions (2PCFs) | dimensionless |
| $P_\kappa^{ij}(\ell)$ | 2D convergence power spectrum between tomographic bins $i, j$ | dimensionless |
| $P_{\rm E}(\ell), P_{\rm B}(\ell)$ | E-mode and B-mode convergence power spectra | dimensionless |
| $A_{\rm bar}$ | HMCode baryon feedback amplitude parameter ($3.13$ = dark-matter-only) | dimensionless |
| $\Delta\nu$ | Signal-to-noise shift from baryon feedback, $\lvert\mathrm{Signal}_{\rm DM} - \mathrm{Signal}_{\rm FB}\rvert/\mathrm{Error}$ | dimensionless |
| $m$ | Multiplicative shear calibration bias | dimensionless |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — First $450\,\mathrm{deg}^2$ optical+NIR cosmic shear dataset, **KiDS+VIKING-450 (KV450)** (`entities/kv450`, candidate), analysed over $[0.5', 300']$ with DIR redshift calibration.[^raw]
- [DES Year 1](../entities/des-y1.md) — First-year Dark Energy Survey cosmic shear catalog calibrated with [Metacalibration](../entities/metacalibration.md) and analysed over $[0.5', 250']$.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter inference framework hosting the integrated COSEBIs pipeline.[^raw]
- [HMCode](../entities/hmcode.md) — Halo-model non-linear matter power spectrum and single-parameter ($A_{\rm bar}$) baryon feedback model calibrated against [OWLS](../entities/owls.md).[^raw]
- [BPZ](../entities/bpz.md) — Bayesian Photometric Redshift code used in the comparison DES-Y1 setups.[^raw]

## Entities Mentioned
- [KiDS](../entities/kids.md) — Source of the KV450 cosmic shear dataset.[^raw]
- [DES](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — Source of the DES-Y1 cosmic shear dataset.[^raw]
- [Planck](../entities/planck.md) — Planck Legacy CMB results ($S_8 = 0.834 \pm 0.016$) compared against joint cosmic shear constraints.[^raw]
- [OWLS](../entities/owls.md) — Hydrodynamical simulations used to calibrate HMCode baryon feedback ($2.1 \lesssim A_{\rm bar} \lesssim 2.5$).[^raw]
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam survey referenced for pseudo-$C_\ell$ cosmic shear analysis and single-parameter baryon fits.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Earlier cosmic shear survey that applied non-tomographic COSEBIs and 2PCFs.[^raw]
- [SDSS](../entities/sdss.md) — Earlier survey that applied non-tomographic COSEBIs.[^raw]
- [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [WFIRST](../entities/wfirst.md) — Future weak lensing surveys motivating robust small-scale mitigation.[^raw]
- [Metacalibration](../entities/metacalibration.md), [BPZ](../entities/bpz.md), [CosmoSIS](../entities/cosmosis.md) — Shear calibration, photo-$z$, and likelihood inference tools.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe analysed via tomographic 2PCFs and COSEBIs.[^raw]
- **COSEBIs** (`concepts/cosebis`, candidate) — Complete Orthogonal Sets of E/B-Integrals used for clean E/B-mode separation, data compression ($n = 1\text{--}5$), and small-scale filtering.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale suppression of the matter power spectrum modelled via $A_{\rm bar}$ in HMCode and mitigated by COSEBIs.[^raw]
- [$S_8$ Tension](../concepts/s8-tension.md) — $3.2\sigma$ discrepancy in $S_8$ between joint KV450+DES-Y1 COSEBIs and Planck Legacy.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Sensitivity of $S_8$ to `BPZ` versus spectroscopically calibrated DIR redshift distributions.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic mimicking cosmic shear and potentially generating B-modes in tidal models.[^raw]
- [Halo Model](../concepts/halo-model.md) — Analytical framework underlying HMCode baryon feedback modelling.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical COSEBIs covariance matrix accounting for survey geometry/masks (Appendix A).[^raw]

## Limitations & Caveats
- The joint KV450 and DES-Y1 likelihood assumes zero cross-covariance between the two surveys because their footprints do not overlap.[^raw]
- Constraints on $\Omega_{\rm m}$ and $\sigma_8$ individually depend on the choice of cosmological priors (adopted here following H20).[^raw]
- Even though COSEBIs reduce sensitivity to high-$\ell$ baryon feedback, marginalising over $A_{\rm bar}$ still shifts $S_8$ by $+0.4\sigma$ compared to dark-matter-only, making feedback marginalisation necessary in the fiducial analysis.[^raw]
- Redshift distribution calibration remains a dominant systematic: switching DES-Y1 from `BPZ` to DIR spectroscopic calibration shifts $S_8$ downward from $0.784^{+0.025}_{-0.024}$ to $0.755 \pm 0.023$.[^raw]
- While masks uncorrelated with the matter distribution do not bias COSEBIs expectation values, they do affect the COSEBIs covariance matrix.[^raw]

## Key Figures
- `Integ2PCFS_vs_COSEBIs.pdf` — Normalised integrands translating $P_\kappa(\ell)$ into $\xi_+$, $\xi_-$, and COSEBIs $E_n$ ($n=1,2,5$) over $[0.5', 300']$, showing narrower $\ell$-support for COSEBIs.[^raw]
- `BaryonFeedBack_bin5_bin5.pdf` — Fractional sensitivity of $\xi_+$, $\xi_-$, and $E_n$ to HMCode baryon feedback ($A_{\rm bar}=1,2,3$ relative to dark-matter-only $A_{\rm bar}=3.13$) for the highest-redshift KV450 bin autocorrelation.[^raw]
- `KV450_0p50-300p00.pdf` — KV450 COSEBIs measurements over $[0.5', 300']$.[^raw]
- `DESy1_0p50-250p00.pdf` — DES-Y1 COSEBIs measurements over $[0.5', 250']$.[^raw]
- `KiDS_banana.pdf` — KV450 posterior constraints in the $(\Omega_{\rm m}, S_8)$ plane.[^raw]
- `DES_S8.pdf` — DES-Y1 $S_8$ constraints across analysis setups.[^raw]
- `Joint_banana.pdf` — Joint KV450 + DES-Y1 posterior contours in the $(\Omega_{\rm m}, S_8)$ plane compared with Planck.[^raw]
- `Joint_cosmo.pdf` — Full cosmological parameter constraints from the joint analysis.[^raw]
- `S8_both.pdf` — Comparison of $S_8$ constraints across KV450, DES-Y1, their combination, and Planck.[^raw]

[^raw]: Asgari, Marika (2020). "KiDS+VIKING-450 and DES-Y1 combined: Mitigating baryon feedback uncertainty with COSEBIs." 2020A&A...634A.127A.
