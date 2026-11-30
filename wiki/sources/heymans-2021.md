---
type: Source
title: "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints"
description: "Joint 3x2pt flat-LambdaCDM cosmological analysis combining KiDS-1000 cosmic shear, BOSS full-shape anisotropic galaxy clustering, and KiDS-BOSS-2dFLenS galaxy-galaxy lensing."
tags: ["cosmology", "cosmic-shear", "3x2pt"]
aliases: ["2021A&A...646A.140H", "2007.15632"]
bibcode: "2021A&A...646A.140H"
arxiv: "2007.15632"
doi: "10.1051/0004-6361/202039063"
year: 2021
first_author: "Heymans, Catherine"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...646A.140H"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...646A.140H"
    title: "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints"
    author: "human:heymans"
    last_modified: "2021-01-01T00:00:00Z"
---

# Heymans (2021): KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints

## Summary
This paper presents a joint cosmological analysis in flat $\Lambda$CDM combining three two-point probes ($3\times2\mathrm{pt}$): weak gravitational lensing (cosmic shear) from the fourth data release of the Kilo-Degree Survey (KiDS-1000), anisotropic redshift-space galaxy clustering from the Baryon Oscillation Spectroscopic Survey (BOSS DR12), and galaxy-galaxy lensing from the overlap between KiDS-1000, BOSS, and the 2-degree Field Lensing Survey (2dFLenS).[^raw] Combining these probes breaks individual-probe parameter degeneracies and allows astrophysical and observational systematics—including intrinsic alignments, non-linear galaxy bias, shear calibration, and photometric redshift uncertainties—to be self-calibrated and marginalized over through nuisance parameters.[^raw]

Building on the KiDS-1000 companion series, the analysis uses nine-band optical-to-near-infrared ($ugriZYJHK_{\mathrm{s}}$) KiDS+VIKING imaging over $1006\,\mathrm{deg}^2$ ($777\,\mathrm{deg}^2$ effective area after masking) with self-organising map (SOM) redshift calibration validated by spectroscopic-photometric clustering cross-correlations, image-simulation-based shear calibration, and variable-depth mock validation.[^raw] For galaxy clustering, it incorporates the full BOSS area ($9329\,\mathrm{deg}^2$) using full-shape anisotropic clustering measurements that capture both redshift-space distortions and baryon acoustic oscillations, paired with a non-linear evolving galaxy bias model from renormalised perturbation theory.[^raw]

The joint $3\times2\mathrm{pt}$ analysis constrains the structure growth parameter $S_8 = \sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ to a precision comparable to full-sky *Planck* cosmic microwave background (CMB) observations, while recovering a lower $S_8$ amplitude driven by a lower matter fluctuation amplitude $\sigma_8$.[^raw] Across multiple statistical tension metrics—spanning single-parameter $S_8$ offsets and full multi-dimensional posterior comparisons—the KiDS-1000 $3\times2\mathrm{pt}$ constraints differ from *Planck* at the $\sim 2\sigma$ to $\sim 3\sigma$ level.[^raw]

## Key Claims & Measurements
- **Matter fluctuation amplitude ($\sigma_8$):** The joint $3\times2\mathrm{pt}$ analysis constrains $\sigma_8 = 0.760^{+0.021}_{-0.023}$ in flat $\Lambda$CDM, more than twice as constraining on $\sigma_8$ as previous $3\times2\mathrm{pt}$ analyses.[^raw]
- **Structure growth parameter ($S_8$):** The $3\times2\mathrm{pt}$ constraint on $S_8 = \sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ achieves the same overall precision as *Planck* CMB observations, with a lower recovered amplitude (corresponding to a $\sim 3\,\sigma$ offset in the marginalized $S_8$ posterior).[^raw]
- **Multi-dimensional tension with *Planck*:** Quantifying consistency across the full parameter space yields a KiDS-1000–*Planck* tension of $1.8 \pm 0.1\,\sigma$ from the Bayes-factor-based suspiciousness statistic ($p = 0.08 \pm 0.02$), $2.1\,\sigma$ from $Q_{\rm DMAP}$, and $1.9\,\sigma$ from $Q_{\rm UDM}$ ($\sim 2\,\sigma$ overall, diluted relative to $S_8$ alone by parameters to which KiDS is insensitive).[^raw]
- **Survey footprints and lens densities:** KiDS-1000 spans $1006\,\mathrm{deg}^2$ ($777\,\mathrm{deg}^2$ effective area) across five tomographic source bins in $0.1 < z_{\rm B} \leq 1.2$, with mean $r$-band seeing of $0.7\,\mathrm{arcsec}$.[^raw] It overlaps BOSS DR12 over $409\,\mathrm{deg}^2$ in the equatorial stripe (effective lens density $0.031\,\mathrm{arcmin}^{-2}$) and 2dFLenS over $425\,\mathrm{deg}^2$ in the southern stripe (effective lens density $0.012\,\mathrm{arcmin}^{-2}$).[^raw]
- **Cosmic shear B-mode null test:** Tomographic KiDS-1000 cosmic shear B-mode band powers are consistent with zero both for the full data vector and for each tomographic bin pair individually.[^raw]

## Key Equations & Formalism
- **Cosmic shear angular power spectrum decomposition:**
  $$C^{(ij)}_{\epsilon \epsilon}(\ell) = C^{(ij)}_{\rm GG}(\ell) + C^{(ij)}_{\rm GI}(\ell) + C^{(ij)}_{\rm IG}(\ell) + C^{(ij)}_{\rm II}(\ell)$$
  where $i, j$ index the five tomographic source bins, $\mathrm{G}$ denotes gravitational lensing shear, and $\mathrm{I}$ denotes intrinsic galaxy alignments.[^raw]
- **Limber-approximated projection integral:**
  $$C^{(ij)}_{\rm ab}(\ell) = \int^{\chi_{\rm hor}}_0 \mathrm{d}\chi\; \frac{W^{(i)}_{\rm a}(\chi)\; W^{(j)}_{\rm b}(\chi)}{f^2_{\rm K}(\chi)}\; P_{\rm m, nl}\left(\frac{\ell + 1/2}{f_{\rm K}(\chi)}, z(\chi)\right)$$
  where $\mathrm{a}, \mathrm{b} \in \{\mathrm{I}, \mathrm{G}\}$, $\chi$ is the comoving radial distance out to the horizon $\chi_{\rm hor}$, $f_{\rm K}(\chi)$ is the comoving angular diameter distance, $W^{(i)}_{\rm a}(\chi)$ is the survey-depth and intrinsic-alignment weight function (using the non-linear alignment, NLA, model), and $P_{\rm m, nl}$ is the non-linear matter power spectrum.[^raw]
- **Structure growth parameter:**
  $$S_8 = \sigma_8 \sqrt{\Omega_{\rm m}/0.3}$$
  where $\sigma_8$ is the matter fluctuation amplitude and $\Omega_{\rm m}$ is the present-day matter density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Structure growth parameter, $\sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | Root-mean-square linear matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $C^{(ij)}_{\epsilon\epsilon}(\ell)$ | Observed cosmic shear angular power spectrum between tomographic bins $i$ and $j$ | dimensionless |
| $C^{(ij)}_{\rm GG}(\ell), C^{(ij)}_{\rm GI}(\ell), C^{(ij)}_{\rm IG}(\ell), C^{(ij)}_{\rm II}(\ell)$ | Gravitational-lensing ($\mathrm{G}$) and intrinsic-alignment ($\mathrm{I}$) power spectrum components | dimensionless |
| $\ell$ | Angular multipole | dimensionless |
| $\chi$ | Comoving radial distance (up to horizon $\chi_{\rm hor}$) | $\mathrm{Mpc}$ |
| $f_{\rm K}(\chi)$ | Comoving angular diameter distance | $\mathrm{Mpc}$ |
| $W^{(i)}_{\rm a}(\chi)$ | Lensing or intrinsic-alignment projection weight function for tomographic bin $i$ | $\mathrm{Mpc}^{-1}$ |
| $P_{\rm m, nl}(k, z)$ | Non-linear matter power spectrum | $\mathrm{Mpc}^3$ |
| $z_{\rm B}$ | Photometric redshift point estimate | dimensionless |
| $Q_{\rm DMAP}, Q_{\rm UDM}$ | Goodness-of-fit and posterior-difference dataset consistency metrics | dimensionless |

## Data, Mocks & Tools Used
- [KiDS](../entities/kids.md) — Fourth data release (KiDS-1000) weak lensing shear catalogue in five tomographic bins ($0.1 < z_{\rm B} \leq 1.2$), paired with near-infrared [VIKING](../entities/viking.md) imaging.[^raw]
- [BOSS](../entities/boss.md) — DR12 LRG spectroscopic sample ($1.2\,\mathrm{million}$ galaxies, $0.2 < z < 0.9$, $9329\,\mathrm{deg}^2$) providing full-shape anisotropic clustering measurements and $409\,\mathrm{deg}^2$ of equatorial galaxy-galaxy lensing lenses.[^raw]
- [2dFLenS](../entities/2dflens.md) — Spectroscopic LRG sample ($731\,\mathrm{deg}^2$ total, $70\,000$ galaxies at $z < 0.9$) providing $425\,\mathrm{deg}^2$ of southern galaxy-galaxy lensing lenses overlapping KiDS-1000.[^raw]
- [CosmoSIS](../entities/cosmosis.md) and [TreeCorr](../entities/treecorr.md) — Core cosmological likelihood/inference and two-point correlation measurement software packages.[^raw]

## Entities Mentioned
- [KiDS](../entities/kids.md) — Primary weak lensing imaging survey (KiDS-1000 / DR4).[^raw]
- [VIKING](../entities/viking.md) — Near-infrared ($ZYJHK_{\mathrm{s}}$) partner survey to KiDS.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic LRG survey for anisotropic clustering and equatorial lenses.[^raw]
- [SDSS](../entities/sdss.md) — Parent survey (SDSS-III) of BOSS.[^raw]
- [2dFLenS](../entities/2dflens.md) — AAT spectroscopic survey providing BOSS-like southern lenses.[^raw]
- [Planck](../entities/planck.md) — CMB reference dataset for flat $\Lambda$CDM tension comparisons.[^raw]
- [DES](../entities/des.md) / [DES Y1](../entities/des-y1.md) — Concurrent Stage-III weak lensing survey with prior $3\times2\mathrm{pt}$ results.[^raw]
- [HSC](../entities/hsc.md) — Concurrent Stage-III weak lensing survey.[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic survey used in an earlier KiDS+GAMA multi-probe analysis.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Earlier large-scale weak lensing survey noting low-$S_8$ preference.[^raw]
- [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) ([LSST DESC](../entities/lsst-desc.md)), [DESI](../entities/desi.md), [Nancy Grace Roman Space Telescope](../entities/roman.md), and [4MOST](../entities/4most.md) — Next-generation imaging and spectroscopic surveys motivating future $6\times2\mathrm{pt}$ analyses.[^raw]
- [CosmoSIS](../entities/cosmosis.md) and [TreeCorr](../entities/treecorr.md) — Analysis software packages.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic cosmic shear angular power spectra $C_{\epsilon\epsilon}(\ell)$ and B-mode null tests.[^raw]
- [Weak Lensing / Galaxy-Galaxy Lensing](../concepts/weak-lensing-deltasigma.md) — Cross-correlation of KiDS-1000 source shapes with BOSS and 2dFLenS spectroscopic lenses.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) and [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Full-shape anisotropic BOSS clustering probe with non-linear evolving galaxy bias.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — NLA model contributions ($C_{\rm GI}$, $C_{\rm IG}$, $C_{\rm II}$) to cosmic shear.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Nine-band SOM redshift calibration and clustering cross-correlation validation.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Comparison of low-redshift $S_8$ and $\sigma_8$ constraints against *Planck* CMB predictions across multiple tension metrics.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Theoretical systematic marginalized in the analysis and noted as a key requirement for future $6\times2\mathrm{pt}$ studies.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) and [Bayesian Inference](../concepts/bayesian-inference.md) — Analytical covariance matrices, nuisance-parameter marginalization, and Bayes-factor tension metrics.[^raw]

## Limitations & Caveats
- The main analysis restricts cosmological inference to the flat $\Lambda$CDM model; extensions (varying dark energy, neutrino mass, spatial curvature, and modified gravity) are deferred to a companion paper.[^raw]
- Photometric galaxies poorly represented in the spectroscopic calibration sample in nine-band colour-magnitude space are excluded by the SOM to form the calibrated `gold` sample.[^raw]
- Advancing from the current $3\times2\mathrm{pt}$ framework (using spectroscopic lenses only) to a joint $6\times2\mathrm{pt}$ analysis with photometric lenses will require improved modelling of highly non-linear galaxy bias, baryonic feedback, intrinsic alignments, flexible redshift distributions, and $6\times2\mathrm{pt}$ covariances.[^raw]

## Key Figures
- `Pkk_K1000_2Dbins_v2_goldclasses_Flag_SOM_Fid_C.pdf` — KiDS-1000 tomographic cosmic shear E-mode band powers compared with the best-fit $3\times2\mathrm{pt}$ model and B-mode null-test band powers consistent with zero.[^raw]
- `Pgk_K1000_2Dbins_v2_goldclasses_Flag_SOM_Fid_C.pdf` — KiDS-1000 galaxy-galaxy lensing band powers.[^raw]
- `BOSS_Sanchez_wedges.pdf` — BOSS DR12 anisotropic galaxy clustering wedges.[^raw]
- `corr_paper_wedge+aPneE+aPeeE_obs_tot_theory.pdf` — Combined $3\times2\mathrm{pt}$ data vector and best-fit theory comparison.[^raw]
- `S8_comparison_blindC.pdf` — Comparison of $S_8$ constraints across probes and surveys.[^raw]
- `omegam_sigma8_h_blind_C.pdf` — Marginalized posterior contours in the $\Omega_{\rm m}$–$\sigma_8$–$h$ parameter space.[^raw]
- `omegam_sigma8_s8_ns_h_a_baryon_a_ia_b1l_b1h_blind_C.pdf` — Multi-parameter posterior distributions including cosmological and nuisance parameters.[^raw]
- `omegam_sigma8_survey_comparison.pdf` — Comparison of $\Omega_{\rm m}$–$\sigma_8$ constraints across weak lensing surveys.[^raw]
- `blind_C_EE_nE_w_systematics_chains.pdf` — Sensitivity and systematics chain comparison across probes.[^raw]
- `GC_ns_prior.pdf` — Galaxy clustering $n_{\rm s}$ prior sensitivity check.[^raw]

[^raw]: Heymans, Catherine (2021). "KiDS-1000 Cosmology: Multi-probe weak gravitational lensing and spectroscopic galaxy clustering constraints." 2021A&A...646A.140H.
