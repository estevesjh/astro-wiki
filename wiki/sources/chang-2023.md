---
type: Source
title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. II. Cross-correlation measurements and cosmological constraints"
description: "Joint cross-correlation analysis of DES Year 3 galaxy clustering and cosmic shear with SPT and Planck CMB lensing, including systematics validation across MagLim and redMaGiC lens samples."
tags: ["cosmology", "cmb-lensing", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2023PhRvD.107b3530C", "2203.12440"]
bibcode: "2023PhRvD.107b3530C"
arxiv: "2203.12440"
doi: "10.48550/arXiv.2203.12440"
year: 2023
first_author: "Chang, C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.107b3530C"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.107b3530C"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. II. Cross-correlation measurements and cosmological constraints"
    author: "human:chang"
    last_modified: "2023-01-01T00:00:00Z"
---

# Chang (2023): Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. II. Cross-correlation measurements and cosmological constraints

## Summary
This paper presents a joint cross-correlation analysis combining [DES Year 3](../entities/des-y3.md) galaxy clustering and cosmic shear data with cosmic microwave background (CMB) lensing maps from [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Planck Collaboration / CMB](../entities/planck.md).[^raw] The analysis measures galaxy density–CMB lensing and tangential shear–CMB lensing correlations across two sky patches: the SPT+Planck patch ($\mathrm{Dec.} < -40^{\circ}$) and the Planck patch ($\mathrm{Dec.} > -39.5^{\circ}$), separated by a $0.5^{\circ}$ gap to avoid large-scale structure correlations across the boundary.[^raw]

In the provided text excerpt (covering the systematics validation and `redMaGiC` appendix; the main body was truncated), the authors evaluate potential observational systematics across four tomographic source bins and two lens samples (`MagLim` as fiducial and `redMaGiC`).[^raw] Null tests—including survey-property cross-correlations, cross-shear ($\langle \gamma_{\times} \kappa_{\rm CMB} \rangle$), lens-weight impact, point-source inpainting versus masking, and external cosmic infrared background (CIB) cross-correlations—show no significant systematic contamination, passing all unblinding criteria ($p > 0.01$) for both lens samples.[^raw]

## Key Claims & Measurements
- **Survey-property systematics ($X^{f}_{\mathcal{S}}$) in galaxy–CMB lensing:** Potential systematic contamination is 1–2 orders of magnitude smaller than statistical uncertainties, with all probability-to-exceed (PTE) values above the $0.01$ concern threshold (largest cross-correlations appear in the SPT+Planck patch, particularly with extinction).[^raw]
- **Survey-property systematics ($X^{f}_{\mathcal{S}}$) in shear–CMB lensing:** Contamination is $>2$ orders of magnitude below statistical errors, with $\chi^{2}/\mathrm{dof}$ ranging from $0.12$ to $0.41$ ($\mathrm{PTE} = 0.86$–$0.99$) across tomographic bins 1–4 in SPT+Planck and $0.04$ to $0.27$ ($\mathrm{PTE} = 0.98$–$0.99$) in Planck.[^raw]
- **Cross-shear null test ($\langle \gamma_{\times} \kappa_{\rm CMB} \rangle$):** Consistent with zero across all tomographic bins and patches, with $\chi^{2}/\mathrm{dof}$ (PTE) values of $1.11$ ($0.34$), $1.18$ ($0.29$), $0.60$ ($0.75$), and $1.91$ ($0.07$) in SPT+Planck bins 1–4, and $1.15$ ($0.31$), $1.28$ ($0.23$), $1.16$ ($0.31$), and $1.12$ ($0.33$) in Planck bins 1–4.[^raw]
- **Lens systematic weights impact:** Comparing weighted and unweighted galaxy–CMB lensing measurements for the fiducial `MagLim` sample after scale cuts yields $\Delta \chi^{2} = 1.23$, corresponding to a $0.02\sigma$ shift in the $\Omega_{\rm m}$–$S_{8}$ plane (at fixed galaxy bias), with the largest weight effects in the two highest-redshift bins.[^raw]
- **Point-source inpainting vs. masking:** Inpainting point sources with $6.4 < F < 200\text{ mJy}$ in the high-resolution SPT+Planck temperature leg (covering roughly $3.6\%$ of the map) while leaving the tSZ-cleaned Planck `SMICAnosz` leg untouched produces no coherent bias relative to masking all sources down to $6.4\text{ mJy}$, introducing only $0.25\sigma$ and $0.50\sigma$ scatter across angular scales for galaxy–CMB lensing and shear–CMB lensing, respectively.[^raw]
- **CIB cross-correlation consistency:** Using the Lenz et al. (2019) CIB map as an external LSS tracer yields $\chi^{2}/\nu = 24.28/20$ ($\mathrm{PTE} = 0.23$) between Planck North and Planck South, and $\chi^{2}/\nu = 23.9/20$ ($\mathrm{PTE} = 0.25$) between SPT+Planck and Planck South.[^raw]
- **`redMaGiC` unblinding checks:** The `redMaGiC` joint analysis passes all systematics tests, achieves $p > 0.01$ consistency between Planck and SPT+Planck constraints, and has a fiducial unblinded chain goodness-of-fit $p$-value $> 0.01$.[^raw]

## Key Equations & Formalism
- **Cross-shear null correlation** (obtained by replacing tangential ellipticity $e_{t}$ with the $45^{\circ}$-rotated component $e_{\times}$):
  $$\langle \gamma_{\times} \kappa_{\rm CMB} \rangle = 0$$
  where $\gamma_{\times}$ is the cross-component of cosmic shear and $\kappa_{\rm CMB}$ is the CMB lensing convergence.[^raw]
- **Systematics diagnostic statistic** (evaluated across survey property maps $\mathcal{S}$, including extinction and PSF model errors $q$ and $w$, as shown in the provided appendix excerpt; main-body two-point estimator equations were in the truncated portion):
  $$X^{f}_{\mathcal{S}}$$
  where $f$ labels the cross-correlation data vector and $\mathcal{S}$ denotes a spatial survey property map.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\kappa_{\rm CMB}$ | CMB lensing convergence | dimensionless |
| $\gamma_{\times}$ | Cross-component of galaxy shear ($45^{\circ}$ rotated) | dimensionless |
| $e_{t}, e_{\times}$ | Tangential and cross components of corrected galaxy ellipticity | dimensionless |
| $\delta_{g}$ | Lens galaxy overdensity | dimensionless |
| $\eta^{\delta_{g}}$ | Lens galaxy systematic weights | dimensionless |
| $X^{f}_{\mathcal{S}}$ | Systematics diagnostic statistic for data vector $f$ and survey property $\mathcal{S}$ | dimensionless |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $S_{8}$ | Structure growth amplitude parameter | dimensionless |
| $F$ | Point-source flux density | mJy |
| $q, w$ | PSF model error survey-property maps | dimensionless |
| $\chi^{2}/\nu$ | Chi-squared per degree of freedom | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — source shear catalog (4 tomographic bins) and `MagLim` / `redMaGiC` lens galaxy samples.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — high-resolution CMB temperature map combined with Planck for the $\mathrm{Dec.} < -40^{\circ}$ lensing reconstruction.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB lensing map ($\mathrm{Dec.} > -39.5^{\circ}$), `SMICAnosz` tSZ-cleaned temperature map, and external CIB map comparison.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent optical imaging survey.[^raw]
- [DES Year 3](../entities/des-y3.md) — Year 3 galaxy clustering (`MagLim`, `redMaGiC`) and cosmic shear datasets.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — ground-based CMB experiment contributing high-resolution temperature data in the southern patch.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — space-based CMB mission providing full-sky lensing and tSZ-cleaned temperature maps.[^raw]

## Concepts Covered
- [S8 / sigma8 Cosmological Tension](../concepts/s8-tension.md) — cosmological constraints evaluated in the $\Omega_{\rm m}$–$S_{8}$ plane (weight sensitivity tested as a $0.02\sigma$ shift).[^raw]
- [PSF, brighter-fatter effect, and focal-plane sensor systematics](../concepts/psf-and-sensor-effects.md) — PSF model error maps ($q$, $w$) audited via the $X^{f}_{\mathcal{S}}$ systematics diagnostic.[^raw]

## Limitations & Caveats
- The provided source excerpt is truncated between the author list and the systematics appendix, so main-body cosmological parameter constraints and full likelihood equations are not present in this excerpt.[^raw]
- In the CIB–$\kappa_{\rm CMB}$ consistency test at $545\text{ GHz}$, galactic dust emission is non-negligible and residuals may remain in the CIB maps.[^raw]
- The CIB–$\kappa_{\rm CMB}$ cross-correlation is most sensitive to redshifts higher than those probed by DES galaxies, though it remains a useful check against spatially varying $\kappa_{\rm CMB}$ biases.[^raw]
- Survey-property fluctuations are larger in the SPT+Planck patch because part of the footprint lies close to the Galactic plane or the Large Magellanic Cloud (LMC).[^raw]

## Key Figures
- `NK_RM_datavec.pdf` — Galaxy density–CMB lensing cross-correlation data vector for the `redMaGiC` lens sample.[^raw]
- `clki_sptS_planckN_planckS.pdf` — Cross-correlation between the CIB and Planck North, Planck South, and SPT+Planck CMB lensing maps.[^raw]
- `GK_maglim_datavec.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `NK_maglim_datavec.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `S8_bars.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `X_nk_maglim.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `X_nk_redmagic.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `cov_lognorm_vs_jk_comp.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `nofz_data.pdf` — Extracted figure from the raw directory (caption in truncated main text).[^raw]
- `fig8.pdf`, `fig9.pdf`, `fig10.pdf`, `fig11.pdf`, `fig12.pdf`, `fig13.pdf` — Extracted figures from the raw directory (captions in truncated main text).[^raw]

[^raw]: Chang, C. (2023). "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. II. Cross-correlation measurements and cosmological constraints." 2023PhRvD.107b3530C.
