---
type: Source
title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
description: "Joint configuration-space 3x2-pt cosmological analysis combining DESI-DR1 BGS and LRG full-shape clustering multipoles with cosmic shear and galaxy-galaxy lensing from DES-Y3, KiDS-1000, and HSC-Y3."
tags: ["cosmology", "weak-lensing", "galaxy-clustering"]
aliases: ["2026OJAp....962334S", "2512.15961"]
bibcode: "2026OJAp....962334S"
arxiv: "2512.15961"
doi: "10.48550/arXiv.2512.15961"
year: 2026
first_author: "Semenaite, A."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026OJAp....962334S"
sources:
  - id: "raw"
    resource: "../../raw/2026OJAp....962334S"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite"
    last_modified: "2026-01-01T00:00:00Z"
---

# Semenaite (2026): Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space

## Summary

This paper presents a joint configuration-space $3\times2$-pt cosmological analysis (denoted shear$\times$RSD) combining spectroscopic galaxy clustering from the Dark Energy Spectroscopic Instrument Data Release 1 (DESI-DR1) with weak gravitational lensing measurements from three overlapping imaging surveys: KiDS-1000, DES-Y3, and HSC-Y3.[^raw] The data vector combines cosmic shear two-point correlation functions ($\xi_\pm(\theta)$), the average tangential shear of source galaxies around DESI lens galaxies ($\gamma_t(\theta)$), and the full-shape two-point correlation function multipoles ($\xi^\ell(s)$ for $\ell = \{0, 2, 4\}$) of the DESI Bright Galaxy Survey (BGS) and Luminous Red Galaxy (LRG) samples.[^raw] This represents the first full-shape analysis of DESI-DR1 galaxy clustering in configuration space and a unified cross-survey consistency test across all three Stage-III weak lensing datasets.[^raw]

Rather than adopting a single unified power-spectrum model across all probes, the pipeline retains each observable's traditional modelling prescription in order to exploit the full range of scales available to each dataset: a halo-model-based power spectrum for weak lensing and galaxy-galaxy lensing, and a one-loop perturbation-theory (EFT-based) model for redshift-space galaxy clustering multipoles, coupled via an analytical covariance that includes cross-correlations between lensing and clustering.[^raw] Working within flat $\Lambda$CDM, the pipeline is validated on `Abacus` lightcone mocks and applied to the overlapping sky footprints of DESI-DR1 with KiDS-1000 ($447\,\mathrm{deg}^2$), DES-Y3 ($851\,\mathrm{deg}^2$), and HSC-Y3 ($441\,\mathrm{deg}^2$).[^raw]

## Key Claims & Measurements

- **Lensing amplitude constraints ($S_8$):** Joint shear$\times$RSD $\Lambda$CDM fits yield $S_{8}^{\mathrm{DESI\times HSC}} = 0.787 \pm 0.020$, $S_{8}^{\mathrm{DESI\times DES}} = 0.791 \pm 0.016$, and $S_{8}^{\mathrm{DESI\times KiDS}} = 0.771 \pm 0.017$, which are $1.9\sigma\text{--}2.9\sigma$ below the *Planck* value and consistent across all three weak lensing surveys, with each survey's fiducial $3\times2$-pt analysis, and with the companion projected-clustering $3\times2$-pt analysis.[^raw]
- **Precision gains from adding weak lensing:** Combining weak lensing with DESI-DR1 full-shape clustering improves constraints on the power spectrum amplitude parameters $\ln(10^{10} A_{\mathrm{s}})$ and $\sigma_{12}$ by $15\%$ and $36\%$, respectively, and tightens linear galaxy bias constraints by $15\text{--}20\%$ depending on the tracer, relative to clustering-only fits.[^raw]
- **Configuration-space DESI clustering-only constraints:** Full-shape fits to BGS ($0.1 < z < 0.4$, $M_r < -21.5$) and three LRG redshift bins ($0.4\text{--}0.6$, $0.6\text{--}0.8$, $0.8\text{--}1.1$) over $20 < s < 200\,h^{-1}\,\mathrm{Mpc}$ yield $\sigma_{12} = 0.750 \pm 0.036$ and $\ln(10^{10} A_{\mathrm{s}}) = 2.86 \pm 0.11$, corresponding to a $\sim 1.8\sigma$ lower amplitude than the DESI Fourier-space power spectrum fits, with the maximum posterior point lying $\sim 1.2\sigma$ higher in $\ln(10^{10} A_{\mathrm{s}})$ than the marginalised mean.[^raw]
- **Consistency with CMB and CMB lensing:** The best $\sigma_8$ constraint from DESI$\times$DES-Y3 is $\sigma_8 = 0.793 \pm 0.022$, within $1\sigma$ of SPT-3G+ACT DR6+*Planck* ($\sigma_8 = 0.8137 \pm 0.0038$) and DESI$\times$(Planck PR4 + ACT DR6) CMB lensing ($\sigma_8 = 0.803 \pm 0.017$, $\Omega_{\mathrm{m}} = 0.3037 \pm 0.0069$, $S_8 = 0.808 \pm 0.01$).[^raw]
- **Cross-covariance impact:** Analytical cross-covariance terms between weak lensing and galaxy clustering do not significantly alter the final cosmological contours.[^raw]

## Key Equations & Formalism

- **Lensing amplitude parameter ($S_8$):**
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\mathrm{m}}}{0.3}}$$
  where $\sigma_8$ is the RMS matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres and $\Omega_{\mathrm{m}}$ is the present-day matter density parameter.[^raw]
- **Combined configuration-space $3\times2$-pt data vector:**
  $$\mathbf{d} = \left\{ \xi_{\pm}(\theta),\; \gamma_t(\theta),\; \xi^\ell(s) \right\}, \quad \ell = \{0, 2, 4\}$$
  combining cosmic shear correlation functions $\xi_\pm(\theta)$, galaxy-galaxy tangential shear $\gamma_t(\theta)$, and redshift-space galaxy correlation function multipoles $\xi^\ell(s)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_{\pm}(\theta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $\gamma_t(\theta)$ | Average tangential shear of source galaxies around lens galaxies | dimensionless |
| $\xi^\ell(s)$ | Galaxy two-point correlation function multipoles ($\ell = \{0, 2, 4\}$) | dimensionless |
| $\theta$ | Angular separation between galaxy pairs | $\mathrm{arcmin}$ |
| $s$ | Comoving separation for clustering multipoles ($20 < s < 200\,h^{-1}\,\mathrm{Mpc}$) | $h^{-1}\,\mathrm{Mpc}$ |
| $S_8$ | Lensing amplitude parameter, $\sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3}$ | dimensionless |
| $\sigma_8$ | RMS matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\sigma_{12}$ | RMS matter fluctuation amplitude in $12\,\mathrm{Mpc}$ spheres | dimensionless |
| $\ln(10^{10} A_{\mathrm{s}})$ | Natural logarithm of primordial scalar amplitude | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day total matter density parameter | dimensionless |
| $M_r$ | $k$-corrected $r$-band absolute magnitude ($M_r < -21.5$ for BGS) | $\mathrm{mag}$ |
| $w_p$ | Projected galaxy clustering statistic (companion $3\times2$-pt analysis) | $h^{-1}\,\mathrm{Mpc}$ |

## Data, Mocks & Tools Used

- [DESI](../entities/desi.md) — DESI-DR1 Key Project BGS ($0.1 < z < 0.4$, $M_r < -21.5$) and LRG ($0.4 < z < 1.1$ in three bins) spectroscopic lens catalogues from 13.1M galaxies.[^raw]
- [DES-Y3](../entities/des-y3.md) — Weak lensing source catalogue ($4143\,\mathrm{deg}^2$, $5.6\,\mathrm{arcmin}^{-2}$, 4 tomographic bins; $851\,\mathrm{deg}^2$ overlap with DESI-DR1; $\xi_\pm$ in 20 bins over $2.5 < \theta < 250'$).[^raw]
- [KiDS](../entities/kids.md) — KiDS-1000 weak lensing source catalogue ($1006\,\mathrm{deg}^2$, $6.2\,\mathrm{arcmin}^{-2}$, 5 tomographic bins; $447\,\mathrm{deg}^2$ overlap with DESI-DR1; $\xi_\pm$ in 9 bins over $0.5 < \theta < 300'$).[^raw]
- [HSC-Y3](../entities/hsc-y3.md) — Weak lensing source catalogue ($433\,\mathrm{deg}^2$, $19.9\,\mathrm{arcmin}^{-2}$, 4 tomographic bins; $441\,\mathrm{deg}^2$ overlap with DESI-DR1; $\xi_+$ over $7.1 < \theta < 56.6'$ and $\xi_-$ over $31.2 < \theta < 248'$).[^raw]
- [HSC](../entities/hsc.md) — HSC-Y1 measurements used in constructing lightcone mocks for pipeline validation.[^raw]
- **Abacus** (`entities/abacus`, candidate) — Lightcone mocks matched to DESI and weak lensing survey properties for pipeline validation.[^raw]
- **pycorr** (`entities/pycorr`, candidate) & **Corrfunc** (`entities/corrfunc`, candidate) — Pair-counting tools used for DESI-DR1 correlation function multipole measurements.[^raw]
- [TreeCorr](../entities/treecorr.md) — Used to measure $\gamma_t(\theta)$ in 15 logarithmic bins over $0.3 < \theta < 300\,\mathrm{arcmin}$.[^raw]

## Entities Mentioned

- [DESI](../entities/desi.md) — Spectroscopic lens survey (DR1 BGS and LRG samples)
- [DES-Y3](../entities/des-y3.md) — Stage-III weak lensing survey
- [KiDS](../entities/kids.md) — KiDS-1000 Stage-III weak lensing survey
- [HSC-Y3](../entities/hsc-y3.md) — Stage-III weak lensing survey
- [HSC](../entities/hsc.md) — HSC-Y1 reference for lightcone mock construction
- [Planck](../entities/planck.md) — CMB reference for $S_8$ and $\sigma_8$ comparisons
- [ACT](../entities/act.md) — ACT DR6 CMB lensing and primary CMB comparison
- [SPT-3G](../entities/spt-3g.md) — SPT-3G+ACT DR6+*Planck* comparison
- [BOSS](../entities/boss.md) — BOSS+eBOSS comparison in KiDS$\times$BOSS+eBOSS
- **Abacus** (`entities/abacus`, candidate) — Lightcone mock suite
- **pycorr** (`entities/pycorr`, candidate) — Clustering multipole estimator
- **Corrfunc** (`entities/corrfunc`, candidate) — Underlying pair-counting library
- [TreeCorr](../entities/treecorr.md) — Tangential shear correlation estimator

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Configuration-space $\xi_\pm(\theta)$ auto-correlations of source galaxy shapes
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Anisotropic clustering multipoles $\xi^\ell(s)$ modelled with one-loop perturbation theory
- [S8 Tension](../concepts/s8-tension.md) — $1.9\sigma\text{--}2.9\sigma$ lower $S_8$ relative to *Planck* across DESI$\times$HSC-Y3, DESI$\times$DES-Y3, and DESI$\times$KiDS-1000
- [Halo Model](../concepts/halo-model.md) — Power-spectrum prescription used to model weak lensing and galaxy-galaxy lensing
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy-halo connection modelling in mocks and lensing
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — IA systematic affecting shear amplitude and projection effects (absent from current mock validation)
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Feature retained in configuration-space clustering multipoles
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w_0 w_a\mathrm{CDM}$ context noted as future/external-probe extension
- [Bayesian Inference](../concepts/bayesian-inference.md) — Marginalised posterior projection effects in $\ln(10^{10} A_{\mathrm{s}})$ and $\sigma_{12}$
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical joint covariance including shear–clustering cross-terms

## Limitations & Caveats

- Fits are restricted to flat $\Lambda$CDM; testing beyond-$\Lambda$CDM dark energy models at DESI-DR1 precision requires combining with external probes and is left to future work.[^raw]
- Retaining separate modelling prescriptions (halo model for lensing, perturbative EFT for clustering) sacrifices direct astrophysical and nuisance parameter self-calibration between probes.[^raw]
- Validation on `Abacus` lightcone mocks recovers marginalised posterior means for $\sigma_{12}$ and $\ln(10^{10} A_{\mathrm{s}})$ that are low by $1.5\text{--}1.8\sigma$; noiseless theory-data-vector tests attribute $0.76\sigma\text{--}1\sigma$ of this shift to parameter-space projection effects, and the low-redshift BGS bin exhibits a larger bias potentially linked to mock HOD modelling.[^raw]
- Intrinsic alignments are omitted from the current `Abacus` lightcone mock validation setup, even though IA affects $S_8$ recovery and can drive projection effects.[^raw]
- Small-scale PIP weights in $\xi^\ell(s)$, boost corrections in $\gamma_t(\theta)$, and DESI-based source redshift distribution calibration are not included in this analysis.[^raw]

## Key Figures

- `cartoon_figure.pdf` — Schematic illustration of the combined source and lens two-point correlation statistics ($\xi_+$, $\xi_-$, $\gamma_t$, and clustering multipoles $\xi_\ell$ for $\ell = \{0, 2\}$).[^raw]
- `desi_S8_2025.pdf` — Comparison of $S_8 = \sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3}$ constraints from DESI$\times$DES-Y3, DESI$\times$KiDS-1000, and DESI$\times$HSC-Y3 shear$\times$RSD fits against companion $w_p + \xi_\pm + \gamma_t$ ($3\times2$-pt), fiducial weak lensing $3\times2$-pt, Fourier-space HEFT, DESI full-shape + DES-Y3 $3\times2$-pt, and simulation-based $\Delta\Sigma$ results.[^raw]
- Additional figures present in the raw directory (captions in truncated sections): `3x2ptcompare_allrm.pdf`, `abacus_coevtest.png`, `abacus_des_valid.pdf`, `assigma12_nomap.pdf`, `bgs_fidvshere.pdf`, `crosscovtest.pdf`, `desi_bias_comparison_y3upd.pdf`, `desixWL_whscy3.png`, `desixdes2.png`, `desixwl_abacus.pdf`, `lrg1_herevsfid.png`, `lrg2_keyvshere.pdf`, `lrg3_keyvshere.pdf`.[^raw]

[^raw]: Semenaite, A. (2026). "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space." 2026OJAp....962334S.
