---
type: Source
title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
description: "Combined cosmological analysis of Dark Energy Survey Year 3 galaxy clustering and weak lensing with CMB lensing from SPT and Planck, including prior specifications and systematic robustness tests."
tags: ["cosmology", "cmb-lensing", "des-y3"]
aliases: ["2023PhRvD.107b3531A", "2206.10824"]
bibcode: "2023PhRvD.107b3531A"
arxiv: "2206.10824"
doi: "10.48550/arXiv.2206.10824"
year: 2023
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PhRvD.107b3531A"
sources:
  - id: "raw"
    resource: "../../raw/2023PhRvD.107b3531A"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
    author: "human:abbott"
    last_modified: "2023-01-01T00:00:00Z"
---

# Abbott (2023): Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints

## Summary
This paper presents the joint cosmological analysis combining [DES Year 3](../entities/des-y3.md) optical galaxy clustering and weak lensing data with cosmic microwave background (CMB) lensing measurements from the South Pole Telescope (SPT) and [Planck Collaboration / CMB](../entities/planck.md) in a combined 5x2pt (and 6x2pt) framework.[^raw] The fiducial lens galaxy sample consists of the first four redshift bins of the **MagLim** (`entities/maglim`, candidate) sample, paired with four source galaxy redshift bins calibrated using [MetaCalibration](../entities/metacalibration.md), while two higher-redshift **MagLim** (`entities/maglim`, candidate) bins and a five-bin [redMaGiC](../entities/redmagic.md) sample are excluded from the fiducial baseline.[^raw]

In the provided source excerpt (conclusions and Appendices A–C; the middle sections of the manuscript were truncated), the analysis establishes the parameter priors for $\Lambda$CDM cosmology, Tidal Alignment and Tidal Torquing (TATT) intrinsic alignments, galaxy bias, magnification, multiplicative shear bias, and photometric redshift uncertainties.[^raw] Systematic robustness tests in the appendices demonstrate that adopting a nonlinear galaxy bias model to include smaller angular scales tightens constraints on $S_8$ and $\Omega_{\rm m}$ by roughly 10%, while switching to **Hyperrank** (`entities/hyperrank`, candidate) redshift-distribution sampling or the simpler Nonlinear Alignment (NLA) intrinsic alignment model produces minimal shifts relative to the baseline results.[^raw] Looking ahead, cross-correlations among next-generation surveys such as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Nancy Grace Roman Space Telescope](../entities/roman.md), [Euclid](../entities/euclid.md), [Simons Observatory](../entities/simons-observatory.md), and [CMB-S4](../entities/cmb-s4.md) are highlighted as key probes for resolving any potential [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) and stress-testing $\Lambda$CDM.[^raw]

## Key Claims & Measurements
- **Nonlinear galaxy bias precision gain:** Adopting a nonlinear galaxy bias model to fit smaller angular scales in the 5x2pt data vector improves the precision of the $S_8$ constraint by roughly $10\%$, and improves the precision of both $\Omega_{\rm m}$ and $S_8$ constraints by roughly $10\%$ relative to the linear-bias baseline.[^raw]
- **Alternative redshift calibration:** Replacing the baseline shift-and-stretch source redshift parameterization with **Hyperrank** (`entities/hyperrank`, candidate) posterior realizations yields only a small shift in $S_8$, well within the baseline uncertainties.[^raw]
- **Intrinsic alignment model sensitivity:** Replacing the baseline TATT intrinsic alignment model with the more restrictive NLA model produces minimal changes to the 5x2pt parameter constraints.[^raw]
- **Cosmological priors:** Flat uniform priors are adopted for $\Omega_{\rm m} \in [0.1, 0.9]$, $A_{\rm s}\times 10^9 \in [0.5, 5.0]$, $n_{\rm s} \in [0.87, 1.07]$, $\Omega_{\rm b} \in [0.03, 0.07]$, $h \in [0.55, 0.91]$, and $\Omega_{\nu} h^2 \times 10^4 \in [6.0, 64.4]$.[^raw]
- **Fiducial vs. non-fiducial lens samples:** The fiducial lens sample uses the first 4 bins of **MagLim** (`entities/maglim`, candidate) with linear bias priors $b^{1\cdots 4} \sim \mathcal{U}[0.8, 3.0]$ (or $b_1^{1\cdots 4} \sim \mathcal{U}[0.67, 3.0]$, $b_2^{1\cdots 4} \sim \mathcal{U}[-4.2, 4.2]$ for nonlinear bias) and fixed magnification coefficients $C_{\rm l}^{1\cdots 4} = \{0.42, 0.3, 1.76, 1.94\}$; **MagLim** bins 5–6 and the 5-bin [redMaGiC](../entities/redmagic.md) sample are not part of the fiducial analysis.[^raw]
- **Source shear and photo-$z$ priors:** [MetaCalibration](../entities/metacalibration.md) multiplicative shear bias priors $m^{1\cdots 4} \times 10^3$ are Gaussian: $\mathcal{N}[-6.0, 9.1]$, $\mathcal{N}[-20.0, 7.8]$, $\mathcal{N}[-24.0, 7.6]$, and $\mathcal{N}[-37.0, 7.6]$, with source photo-$z$ shift priors $\Delta_z^{1\cdots 4} \times 10^2$ centered at zero with widths $1.8, 1.5, 1.1, 1.7$.[^raw]

## Key Equations & Formalism
*(Note: The main-text modeling equations were in the truncated middle sections of the provided source; below are the exact mathematical parameter limits and prior specifications present in the provided text.)*

- **NLA limit of the TATT intrinsic alignment model:**
  $$a_2 = \eta_2 = b_{\rm ta} = 0$$
  where the five-parameter TATT model ($a_1, a_2, \eta_1, \eta_2, b_{\rm ta}$) reduces to the nonlinear alignment (NLA) model when the quadratic tidal-torquing amplitude $a_2$, its redshift evolution $\eta_2$, and the density-weighting bias $b_{\rm ta}$ vanish.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $A_{\rm s}$ | Primordial scalar power spectrum amplitude | dimensionless ($\times 10^9$ in prior table) |
| $n_{\rm s}$ | Scalar spectral index | dimensionless |
| $\Omega_{\rm b}$ | Baryon density parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\ {\rm km\,s^{-1}\,Mpc^{-1}})$ |
| $\Omega_{\nu} h^2$ | Physical neutrino density parameter | dimensionless ($\times 10^4$ in prior table) |
| $S_8$ | Lensing amplitude parameter | $\sigma_8 (\Omega_{\rm m}/0.3)^{0.5}$ (standard DES convention) |
| $a_1, a_2$ | TATT linear and quadratic intrinsic alignment amplitudes | dimensionless |
| $\eta_1, \eta_2$ | TATT intrinsic alignment redshift-evolution exponents | dimensionless |
| $b_{\rm ta}$ | TATT tidal alignment density-weighting bias | dimensionless |
| $b^i$ | Linear galaxy bias in lens bin $i$ | dimensionless |
| $b_1^i, b_2^i$ | Nonlinear galaxy bias parameters in lens bin $i$ | dimensionless |
| $C_{\rm l}^i$ | Lens magnification coefficient in bin $i$ | dimensionless |
| $\Delta_z^i, \sigma_z^i$ | Photometric redshift shift and stretch parameters in bin $i$ | dimensionless ($\Delta_z^i$ scaled by $10^2$ or $10^{-2}$ in Table 1) |
| $m^i$ | Multiplicative shear calibration bias in source bin $i$ | dimensionless ($\times 10^3$ in prior table) |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — optical galaxy clustering and weak-lensing shear data using **MagLim** (`entities/maglim`, candidate) (fiducial 4 bins) and [MetaCalibration](../entities/metacalibration.md) (4 source bins), plus [redMaGiC](../entities/redmagic.md) as a non-fiducial lens sample.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB lensing data combined with SPT in the joint 5x2pt/6x2pt analysis.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SPT CMB lensing data combined with DES Y3 and Planck.[^raw]
- **Hyperrank** (`entities/hyperrank`, candidate) — alternative photometric redshift posterior sampling method tested in Appendix C.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — collaboration and survey providing the Y3 galaxy and shear catalogs.[^raw]
- [DES Year 3](../entities/des-y3.md) — primary optical survey dataset analyzed in this work.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — CMB experiment providing CMB lensing measurements.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — space-based CMB experiment providing CMB lensing measurements.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future optical survey noted for next-generation cross-correlation studies.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — future space telescope noted for cross-correlation studies.[^raw]
- [Euclid](../entities/euclid.md) — ESA space mission noted for future cross-correlation studies.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — future CMB observatory noted for cross-correlation studies.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — future Stage-4 CMB experiment noted for cross-correlation studies.[^raw]
- **MagLim** (`entities/maglim`, candidate) — fiducial lens galaxy sample (first 4 of 6 tomographic bins).[^raw]
- [redMaGiC](../entities/redmagic.md) — alternative lens galaxy sample listed in Appendix A priors (not in fiducial analysis).[^raw]
- [MetaCalibration](../entities/metacalibration.md) — weak-lensing source galaxy shear catalog and calibration method.[^raw]
- **Hyperrank** (`entities/hyperrank`, candidate) — alternative source redshift uncertainty sampling method.[^raw]

## Concepts Covered
- [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) — motivating cosmological tension addressed by combining DES Y3 with CMB lensing and future cross-correlations.[^raw]
- **Multi-Probe Cross-Correlation (3x2pt / 5x2pt / 6x2pt)** (`concepts/multi-probe-cross-correlation`, candidate) — joint analysis of galaxy clustering, cosmic shear, galaxy-galaxy lensing, and CMB lensing cross-correlations.[^raw]
- **CMB Lensing** (`concepts/cmb-lensing`, candidate) — gravitational lensing of the CMB from SPT and Planck combined with DES Y3 probes.[^raw]
- **Linear and Nonlinear Galaxy Bias** (`concepts/galaxy-bias`, candidate) — galaxy-matter bias modeling ($b^i$ vs. $b_1^i, b_2^i$) and its impact on angular scale cuts and $S_8, \Omega_{\rm m}$ precision.[^raw]
- [Intrinsic Alignments (TATT / NLA)](../concepts/intrinsic-alignments.md) — astrophysical shear contamination modeled with TATT and tested against the NLA limit.[^raw]
- **Photometric Redshift Calibration** (`concepts/photo-z-calibration`, candidate) — parameterization of $n(z)$ uncertainties via shift/stretch ($\Delta_z, \sigma_z$) vs. **Hyperrank** (`entities/hyperrank`, candidate) posterior sampling.[^raw]

## Limitations & Caveats
- **Linear galaxy bias breakdown:** Linear galaxy bias breaks down on small angular scales, requiring scale cuts in the baseline galaxy-CMB lensing (`nk`) correlation; extending to nonlinear galaxy bias introduces additional free parameters ($b_1, b_2$) that partially offset the gain from smaller scales.[^raw]
- **Excluded high-redshift lens bins and alternative lens sample:** Bins 5 and 6 of **MagLim** (`entities/maglim`, candidate) and the [redMaGiC](../entities/redmagic.md) sample are excluded from the fiducial analysis.[^raw]
- **Excerpt truncation:** Because the middle sections of the paper were truncated in the provided source text, full numerical cosmological parameter posteriors (e.g., central values and uncertainties on $S_8$ and $\Omega_{\rm m}$) and main-text likelihood equations are not directly observable in this excerpt.[^raw]

## Key Figures
- `5x2_nlb_hyperrank.pdf` — compares 5x2pt parameter constraints using a nonlinear galaxy bias model (grey) against the linear-bias baseline (teal).[^raw]
- `5x2_IA_photoz.pdf` — compares baseline 5x2pt constraints (teal) against **Hyperrank** (`entities/hyperrank`, candidate) source redshift calibration (grey dashed) and the NLA intrinsic alignment model (grey solid).[^raw]
- `3x2_5x2_freem.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `3x2_5x2_freem2.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `5x2_kk_6x2.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `S8_bars.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `X_maglim.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `X_redmagic.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `lensingonly_vs_5x2.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `maglim_wcdm.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `nkgk_3x2_5x2.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `nofz_data.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `nogallensing_vs_5x2.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `other3x2_vs_3x2.pdf` — figure present in raw directory (caption in truncated main text).[^raw]
- `redmagic_wcdm.pdf` — figure present in raw directory (caption in truncated main text).[^raw]

[^raw]: Abbott, T. M. C. (2023). "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints." 2023PhRvD.107b3531A.
