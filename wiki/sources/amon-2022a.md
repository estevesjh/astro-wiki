---
type: Source
title: "A non-linear solution to the S<SUB>8</SUB> tension?"
description: "Investigates whether the S8 tension between cosmic shear surveys and Planck Lambda-CDM can be resolved by stronger-than-expected suppression of the matter power spectrum on non-linear scales due to baryonic feedback or new dark matter physics."
tags: ["cosmology", "s8-tension", "cosmic-shear", "baryonic-feedback"]
aliases: ["2022MNRAS.516.5355A", "2206.11794"]
bibcode: "2022MNRAS.516.5355A"
arxiv: "2206.11794"
doi: "10.48550/arXiv.2206.11794"
year: 2022
first_author: "Amon, Alexandra"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:19:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.516.5355A"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.516.5355A"
    title: "A non-linear solution to the S<SUB>8</SUB> tension?"
    author: "human:amon"
    last_modified: "2022-01-01T00:00:00Z"
---

# Amon (2022): A non-linear solution to the S<SUB>8</SUB> tension?

## Summary
Weak galaxy lensing surveys consistently measure a lower amplitude of the matter fluctuation spectrum, parameterized by $S_8 = \sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5}$, than predicted by the *Planck* base $\Lambda\mathrm{CDM}$ cosmology, whereas background expansion probes, CMB gravitational lensing, and linear-scale redshift space distortions (RSD) remain broadly consistent with *Planck* $\Lambda\mathrm{CDM}$[^raw]. Because the signal-to-noise of cosmic shear constraints is dominated by non-linear scales, this paper tests whether *Planck* $\Lambda\mathrm{CDM}$ can be reconciled with KiDS-1000 weak lensing measurements by suppressing the matter power spectrum on non-linear scales while leaving linear growth, expansion history, and General Relativistic photon propagation unchanged[^raw].

Fitting a one-parameter phenomenological model ($A_{\mathrm{mod}}$) characterizing non-linear power spectrum suppression to the KiDS-1000 shear two-point correlation functions $\xi_{\pm}$ yields acceptable fits to the *Planck* $\Lambda\mathrm{CDM}$ cosmology with $A_{\mathrm{mod}} \approx 0.69$[^raw]. Comparing the required suppression to cosmological hydrodynamical simulations shows that reconciling *Planck* with KiDS-1000 requires power suppression extending to wavenumbers $k \sim 0.2\,h\,\mathrm{Mpc}^{-1}$ that is more extreme than predicted by most simulations, including the fiducial BAHAMAS model ($\Theta_{\mathrm{AGN}} = 7.8$), unless baryonic feedback is stronger than conventionally modelled or new dark-sector physics is responsible[^raw].

## Key Claims & Measurements
- **KiDS-1000 $S_8$ constraints (COSEBIs):** $S_8 = 0.759^{+0.024}_{-0.021}$ for cosmic shear and $S_8 = 0.766^{+0.020}_{-0.014}$ for $3\times 2\mathrm{pt}$, roughly $9\%$ lower than *Planck* TTTEEE+Plens ($\sim 2.4$–$2.7\sigma$ discrepancy)[^raw].
- **DES Y3 $S_8$ constraints ($\Lambda\mathrm{CDM}$-optimised):** $S_8 = 0.772^{+0.018}_{-0.017}$ for cosmic shear and $S_8 = 0.779^{+0.014}_{-0.015}$ for $3\times 2\mathrm{pt}$, roughly $7\%$ lower than *Planck* ($\sim 2.3$–$2.6\sigma$ discrepancy)[^raw].
- ***Planck* $\Lambda\mathrm{CDM}$ $S_8$ baseline:** $S_8 = 0.828 \pm 0.016$ (TTTEEE) and $S_8 = 0.829 \pm 0.012$ (TTTEEE+Plens)[^raw].
- ***Planck* CMB lensing consistency:** Under base $\Lambda\mathrm{CDM}$ with conservative `lenspriors`, *Planck* lensing gives $\sigma_8 \Omega_{\mathrm{m}}^{0.25} = 0.589 \pm 0.020$, within $1\sigma$ of the TTTEEE constraint $\sigma_8 \Omega_{\mathrm{m}}^{0.25} = 0.6057 \pm 0.0081$ (and an updated lensing likelihood gives $0.599 \pm 0.016$, within $0.4\sigma$)[^raw].
- **RSD consistency on linear scales:** Consensus BOSS/eBOSS, SDSS MGS, and low-$z$ peculiar velocity $f\sigma_8$ measurements combined with BAO and Pantheon SNe (with a *Planck* prior $r_{\mathrm{d}} = 147.31 \pm 0.31\,\mathrm{Mpc}$) are consistent with *Planck* TTTEEE, though they also overlap substantially with KiDS and DES contours[^raw].
- **EFTofLSS full-shape BOSS/eBOSS:** BOSS power spectrum EFT analyses with *Planck*-fixed $n_{\mathrm{s}}$ find $\sigma_8 = 0.721 \pm 0.43$, $0.729 \pm 0.040$, and $0.738 \pm 0.048$ ($1.6$–$2\sigma$ below *Planck* $\sigma_8 = 0.8095 \pm 0.0074$), while adding the bispectrum with prior-volume corrections gives $\sigma_8 = 0.794 \pm 0.037$; an eBOSS ELG EFT analysis gives $f\sigma_8(z_{\mathrm{eff}} = 0.85) = 0.309^{+0.029}_{-0.041}$ ($\sim 4.7\sigma$ outlier)[^raw].
- **Non-linear power suppression:** Reconciling *Planck* $\Lambda\mathrm{CDM}$ with KiDS-1000 $\xi_{\pm}$ requires $A_{\mathrm{mod}} \approx 0.69$, corresponding to power suppression extending to $k \sim 0.2\,h\,\mathrm{Mpc}^{-1}$ and exceeding the range of `HMCode2020` calibrated on BAHAMAS ($7.3 < \Theta_{\mathrm{AGN}} < 8.3$, fiducial $\Theta_{\mathrm{AGN}} = 7.8$), with only high-AGN C-OWLS models reaching comparable suppression at $z = 1$ (at the expense of failing local group/cluster gas fractions)[^raw].

## Key Equations & Formalism
- **Lensing amplitude parameter ($S_8$):**
  $$S_8 = \sigma_8 \left(\frac{\Omega_{\mathrm{m}}}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the present-day RMS linear matter fluctuation amplitude in spheres of radius $8\,h^{-1}\,\mathrm{Mpc}$ and $\Omega_{\mathrm{m}}$ is the present-day matter density in units of the critical density[^raw].
- **Linear growth rate ($f$):**
  $$f = \frac{\mathrm{d}\ln D}{\mathrm{d}\ln a}$$
  where $D$ is the linear growth factor and $a = (1+z)^{-1}$ is the scale factor; in $\Lambda\mathrm{CDM}$, $f \approx \Omega_{\mathrm{m}}(z)^{0.55}$[^raw].
- **CMB lensing parameter combination:**
  $$\sigma_8 \Omega_{\mathrm{m}}^{0.25} = 0.589 \pm 0.020 \quad (\mathrm{Plens}), \qquad \sigma_8 \Omega_{\mathrm{m}}^{0.25} = 0.6057 \pm 0.0081 \quad (\mathrm{TTTEEE})$$
  demonstrating consistency between *Planck* CMB lensing and primary CMB temperature/polarization anisotropies[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter $\sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5}$ | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres at $z=0$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day matter density in units of the critical density | dimensionless |
| $h$ | Dimensionless Hubble constant $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $\xi_{\pm}$ | Shear two-point correlation functions | dimensionless |
| $f$ | Logarithmic derivative of linear growth rate $\mathrm{d}\ln D/\mathrm{d}\ln a$ | dimensionless |
| $f\sigma_8$ | Growth rate–amplitude combination probed by RSD | dimensionless |
| $D$ | Linear growth factor | dimensionless |
| $a$ | Cosmic scale factor $(1+z)^{-1}$ | dimensionless |
| $k$ | Comoving wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $r_{\mathrm{d}}$ | Sound horizon at the drag epoch | $\mathrm{Mpc}$ |
| $A_{\mathrm{mod}}$ | Phenomenological non-linear matter power spectrum suppression parameter | dimensionless |
| $\Theta_{\mathrm{AGN}}$ | `HMCode2020` AGN subgrid heating parameter $\log_{10}(\Delta T_{\mathrm{heat}}/\mathrm{K})$ | $\mathrm{dex}$ |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — KiDS-1000 cosmic shear two-point correlation functions $\xi_{\pm}$, COSEBIs, and publicly released MCMC chains analyzed using the fiducial **KCAP (KiDS Cosmology Analysis Pipeline)** (`entities/kcap`, candidate)[^raw].
- [Planck](../entities/planck.md) — *Planck* TTTEEE primary CMB and CMB lensing (`Plens`) likelihoods providing the baseline $\Lambda\mathrm{CDM}$ cosmology[^raw].
- [BOSS / eBOSS](../entities/boss.md) and [SDSS](../entities/sdss.md) — Completed BOSS/eBOSS consensus and EFTofLSS RSD/BAO measurements plus SDSS MGS $f\sigma_8$ measurements[^raw].
- [HMCode](../entities/hmcode.md) — `HMCode2020` baryonic feedback model parameterized by $\Theta_{\mathrm{AGN}}$[^raw].
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter inference framework[^raw].
- [BAHAMAS](../entities/bahamas.md), [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), [Horizon-AGN](../entities/horizon-agn.md), and **C-OWLS** (`entities/c-owls`, candidate) — Hydrodynamical simulations used to compare baryonic feedback power spectrum suppression[^raw].

## Entities Mentioned
- [KiDS](../entities/kids.md) — Primary weak lensing dataset (KiDS-1000) analyzed in this work.
- [DES](../entities/des.md) and [DES Y3](../entities/des-y3.md) — Comparison cosmic shear and $3\times 2\mathrm{pt}$ survey results.
- [Planck](../entities/planck.md) — Baseline $\Lambda\mathrm{CDM}$ CMB and CMB lensing constraints.
- [BOSS / eBOSS](../entities/boss.md) — Galaxy/quasar redshift survey providing RSD and BAO constraints.
- [SDSS](../entities/sdss.md) — Main Galaxy Sample $f\sigma_8$ measurement.
- [DESI](../entities/desi.md) — Forthcoming redshift survey highlighted as a decisive linear-scale RSD test.
- [ACT](../entities/act.md) — Kinetic and thermal Sunyaev-Zeldovich measurements used in external baryonic feedback cross-correlations.
- [HMCode](../entities/hmcode.md) — Non-linear matter power spectrum and baryonic feedback model (`HMCode2020`).
- [BAHAMAS](../entities/bahamas.md), [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), [Horizon-AGN](../entities/horizon-agn.md), **C-OWLS** (`entities/c-owls`, candidate) — Cosmological hydrodynamical simulation suites.
- [CosmoSIS](../entities/cosmosis.md) — Inference framework acknowledged for pipeline support.

## Concepts Covered
- [S8 Tension](../concepts/s8-tension.md) — Central problem investigated: whether non-linear power suppression reconciles weak lensing $S_8$ with *Planck*.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Two-point shear statistics ($\xi_{\pm}$ and COSEBIs) whose signal-to-noise is dominated by non-linear scales.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Primary astrophysical mechanism evaluated as a potential source of non-linear power spectrum suppression.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Linear-scale ($0.01 \lesssim k \lesssim 0.1\,h\,\mathrm{Mpc}^{-1}$) growth-rate probe $f\sigma_8$ used to test deviations from $\Lambda\mathrm{CDM}$.
- [CMB Lensing](../concepts/cmb-lensing.md) — High-redshift ($z \sim 2$) gravitational lensing probe consistent with *Planck* TTTEEE.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Distance-scale probe combined with RSD and Type Ia supernovae.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic noted as affecting $S_8$ at the $1$–$2\%$ level.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibration advances noted as unlikely to explain a $7$–$9\%$ $S_8$ discrepancy.

## Limitations & Caveats
- KiDS-1000 weak lensing data alone cannot simultaneously constrain cosmological parameters and the `HMCode2020` baryonic feedback parameter $\Theta_{\mathrm{AGN}}$[^raw].
- Crude combination of KiDS-1000 and DES Y3 $S_8$ estimates is invalid due to differing modelling frameworks, cosmological priors, angular scale cuts, neutrino mass treatments, and intrinsic alignment models[^raw].
- Existing RSD measurements cannot yet decisively distinguish between *Planck* and weak lensing $S_8$ amplitudes, and methodological differences (e.g., classical consensus vs. EFTofLSS prior-volume effects or eBOSS ELG selection biases) shift inferred $f\sigma_8$ or $\sigma_8$ by $\sim 1$–$2\sigma$[^raw].
- Hydrodynamical simulations cannot model subgrid feedback processes (black hole growth, magnetic fields, jets, cosmic rays) *ab initio*, and calibrating feedback on local ($z \sim 0.1$) group/cluster gas fractions may not extrapolate reliably to $z \sim 0.5$–$1$[^raw].
- If strong baryonic feedback extending to $k \sim 0.2\,h\,\mathrm{Mpc}^{-1}$ is ruled out, resolving the $S_8$ tension via non-linear suppression would require speculative new dark-sector physics (such as light axionic dark matter)[^raw].

## Key Figures
- `S8xOm_allexperiments.pdf` — 68% and 95% constraints in the $S_8$–$\Omega_{\mathrm{m}}$ plane comparing KiDS-1000 ($\xi_{\pm}$ and COSEBIs), DES Y3 $\Lambda\mathrm{CDM}$-optimised $\xi_{\pm}$, *Planck* TTTEEE (with and without Plens), BOSS EFTofLSS, RSD+BAO+SN, and *Planck* lensing+BAO[^raw].
- `fsigma8vz.pdf` — Measurements of $f\sigma_8(z)$ from low-$z$ SN/cosmic flows, SDSS MGS, BOSS/eBOSS consensus, ShapeFit, and eBOSS ELG EFT compared with *Planck* base $\Lambda\mathrm{CDM}$ $1\sigma$ and $2\sigma$ bands[^raw].
- `KiDS_TAGN.pdf` — Posteriors involving the `HMCode2020` baryonic feedback parameter $\Theta_{\mathrm{AGN}}$ for KiDS-1000[^raw].
- `KiDS_Amod.pdf` — Additional KiDS-1000 $A_{\mathrm{mod}}$ model figure in the raw directory (caption not in provided excerpt)[^raw].
- `KiDS_Amod_COSonly.pdf` — Additional KiDS-1000 COSEBI-only $A_{\mathrm{mod}}$ figure in the raw directory (caption not in provided excerpt)[^raw].
- `KiDS_hm20cosebis_linNL.pdf` — Additional KiDS-1000 `HMCode2020` COSEBI linear/non-linear figure in the raw directory (caption not in provided excerpt)[^raw].
- `KiDS_sk.pdf` — Additional KiDS-1000 scale/suppression figure in the raw directory (caption not in provided excerpt)[^raw].
- `databfxires_XIPLlin.pdf` — Additional $\xi_{\pm}$ data/residual figure in the raw directory (caption not in provided excerpt)[^raw].
- `pgcosebi_cosebi.pdf` — Additional COSEBI figure in the raw directory (caption not in provided excerpt)[^raw].

[^raw]: Amon, Alexandra (2022). "A non-linear solution to the S<SUB>8</SUB> tension?." 2022MNRAS.516.5355A.
