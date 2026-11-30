---
type: Source
title: "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing"
description: "DES Year 3 3x2pt analysis combining galaxy clustering, galaxy-galaxy lensing, and cosmic shear to constrain LambdaCDM and wCDM cosmological parameters and test consistency with Planck CMB."
tags: ["cosmology", "weak-lensing", "galaxy-clustering", "author-selection"]
author_selection: true
aliases: ["2022PhRvD.105b3520A", "2105.13549"]
bibcode: "2022PhRvD.105b3520A"
arxiv: "2105.13549"
doi: "10.1103/PhysRevD.105.023520"
year: 2022
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.105b3520A"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.105b3520A"
    title: "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing"
    author: "human:abbott"
    last_modified: "2022-01-01T00:00:00Z"
---

# Abbott (2022): Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing

## Summary
This paper presents cosmological constraints from the Dark Energy Survey Year 3 (DES Y3) 3$\times$2pt analysis, combining galaxy clustering, galaxy--galaxy lensing ($\gamma_t$), and cosmic shear over a sky area approximately three times larger than DES Y1 (representing half of the final DES data set).[^raw] Relative to DES Y1, the analysis introduces major upgrades in PSF modeling, image simulations for shear and redshift calibration under blending and detection effects, deep-field multi-band and cross-clustering redshift inference, small-scale shear ratios, blinding, non-Limber and redshift-space distortion (RSD) modeling, mitigation of nonlocal $\gamma_t$ effects, and covariance validation.[^raw]

After unblinding, the collaboration revised the fiducial analysis plan by adopting the `MagLim` lens sample over `redMaGiC` (which exhibited a significant disagreement/decorrelation between clustering and lensing amplitudes across redshifts and angular scales) and dropping the two highest redshift bins of `MagLim` due to poor model fits.[^raw] The fiducial DES Y3 3$\times$2pt analysis achieves a factor of two improvement in statistical power in the $\sigma_8$--$\Omega_{\mathrm{m}}$ plane over DES Y1 and finds internal consistency between cosmic shear, galaxy clustering plus galaxy--galaxy lensing, and both lens samples.[^raw]

Within $\Lambda$CDM, DES Y3 3$\times$2pt constraints are consistent with external low-redshift probes (BAO, RSD, and SNe Ia) and with *Planck* CMB predictions.[^raw] Combining DES 3$\times$2pt with CMB, BAO, RSD, and SNe Ia yields tight constraints on $\Lambda$CDM, $w$CDM, the Hubble parameter $h$, and the sum of neutrino masses $\sum m_{\nu}$.[^raw]

## Key Claims & Measurements
- **Statistical improvement:** DES Y3 3$\times$2pt improves statistical power by a factor of two relative to DES Y1 3$\times$2pt in the marginalized $\sigma_8$--$\Omega_{\mathrm{m}}$ plane, covering roughly three times the sky area of DES Y1.[^raw]
- **Fiducial DES Y3 3$\times$2pt ($\Lambda$CDM):** $S_8 = 0.776^{+0.017}_{-0.017}$ (best-fit $0.776$) and $\Omega_{\mathrm{m}} = 0.339^{+0.032}_{-0.031}$ (best-fit $0.372$).[^raw]
- **Fiducial DES Y3 3$\times$2pt ($w$CDM):** $\Omega_{\mathrm{m}} = 0.352^{+0.035}_{-0.041}$ (best-fit $0.339$) and dark energy equation of state $w = -0.98^{+0.32}_{-0.20}$ (best-fit $-1.03$).[^raw]
- **Independent $h$ constraint (DES 3$\times$2pt + BAO + BBN):** $h = 0.676^{+0.009}_{-0.009}$ (best-fit $0.673$), consistent with *Planck*.[^raw]
- **Combined probes ($\Lambda$CDM; DES 3$\times$2pt + CMB + BAO + RSD + SNe Ia):** $S_8 = 0.812^{+0.008}_{-0.008}$ (best-fit $0.815$), $\Omega_{\mathrm{m}} = 0.306^{+0.004}_{-0.005}$ (best-fit $0.306$), $h = 0.680^{+0.004}_{-0.003}$ (best-fit $0.681$), and $\sum m_{\nu} < 0.13\ \mathrm{eV}$ (95% CL).[^raw]
- **Combined probes ($w$CDM; DES 3$\times$2pt + CMB + BAO + RSD + SNe Ia):** $\sigma_8 = 0.812^{+0.008}_{-0.008}$ (best-fit $0.804$), $\Omega_{\mathrm{m}} = 0.302^{+0.006}_{-0.006}$ (best-fit $0.298$), and $w = -1.031^{+0.030}_{-0.027}$ (best-fit $-1.00$).[^raw]
- **Low- vs. high-redshift consistency:** DES 3$\times$2pt, external BAO + RSD + SNe Ia, and *Planck* CMB are mutually consistent within $\Lambda$CDM.[^raw]

## Key Equations & Formalism
- Note: The provided text excerpt is truncated in the middle sections and does not include displayed mathematical equations; the summary below reflects only the formalism and parameters explicitly named in the available text.[^raw]
- **3$\times$2pt cosmological inference ($\Lambda$CDM and $w$CDM):** Joint modeling of galaxy clustering, galaxy--galaxy lensing tangential shear $\gamma_t$, and cosmic shear, incorporating non-Limber and redshift-space distortion (RSD) contributions to clustering, mitigation of nonlocal effects in $\gamma_t$, and image-simulation-calibrated shear and photometric redshift biases due to blending and detection.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Matter clustering amplitude parameter | dimensionless |
| $\sigma_8$ | Amplitude of linear matter fluctuations on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $\Omega_{\mathrm{m}}$ | Total matter density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $\sum m_{\nu}$ | Sum of neutrino masses | eV |
| $\gamma_t$ | Galaxy--galaxy lensing tangential shear | dimensionless |
| $z$ | Redshift | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — primary 3$\times$2pt photometric galaxy clustering, galaxy--galaxy lensing, and cosmic shear data set (plus DES deep-field multi-band data, `MagLim`, and `redMaGiC` lens samples)[^raw]
- [DES Year 1](../entities/des-y1.md) — baseline previous DES 3$\times$2pt analysis used for statistical power and pipeline comparisons[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — external CMB anisotropy data for consistency tests and joint cosmological constraints[^raw]

## Entities Mentioned
- [DES](../entities/des.md) — Dark Energy Survey collaboration and survey program
- [DES Year 3](../entities/des-y3.md) — Year 3 data release and 3$\times$2pt analysis
- [DES Year 1](../entities/des-y1.md) — Year 1 analysis compared for improvements
- [Planck Collaboration / CMB](../entities/planck.md) — CMB data set compared and combined with DES Y3
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV photometric survey referenced for future follow-up
- [Euclid Space Telescope](../entities/euclid.md) — Stage IV survey referenced for future follow-up
- [Nancy G. Roman Space Telescope](../entities/roman.md) — Stage IV survey referenced for future follow-up
- **SH0ES** (`entities/shoes`, candidate) — local $h$ measurement referenced in comparison with joint $h$ constraints

## Concepts Covered
- [S8 / sigma_8 cosmological tension across probes](../concepts/s8-tension.md) — tests low- vs. high-redshift $S_8$ consistency between DES Y3 3$\times$2pt and *Planck* CMB
- **3x2pt Galaxy Clustering and Weak Lensing** (`concepts/3x2pt`, candidate) — joint analysis of galaxy clustering, galaxy--galaxy lensing, and cosmic shear
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak lensing two-point correlation probe included in 3$\times$2pt
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — tangential shear $\gamma_t$ probe included in 3$\times$2pt
- **Photometric Redshift Calibration** (`concepts/photo-z-calibration`, candidate) — redshift inference combining deep fields, spectroscopy, cross-clustering, and shear ratios

## Limitations & Caveats
- **Unexplained lens-sample anomaly:** A significant disagreement between clustering and lensing amplitudes was found across all redshifts and angular scales in `redMaGiC`, and in the two highest redshift bins of `MagLim`; the underlying systematic or theoretical cause was not identified at the time of publication, requiring post-unblinding adoption of `MagLim` (with the two highest redshift bins dropped) as the fiducial sample.[^raw]
- **Blending and detection systematics:** Shear calibration and redshift inference in the presence of blending require ongoing improvement for DES Year 6 and Stage IV surveys.[^raw]
- **Redshift systematic floors:** Reducing systematic floors in photometric redshift inference remains an open challenge for future analyses.[^raw]

## Key Figures
- `cov.pdf` — covariance matrix figure from the raw directory[^raw]
- `des.pdf` — DES Y3 cosmological constraint figure from the raw directory[^raw]
- `extlcdm.pdf` — extended/external $\Lambda$CDM constraint figure from the raw directory[^raw]
- `extwcdm.pdf` — extended/external $w$CDM constraint figure from the raw directory[^raw]
- `fixednu.pdf` — fixed-neutrino-mass constraint figure from the raw directory[^raw]
- `galaxylensing.pdf` — galaxy--galaxy lensing / clustering figure from the raw directory[^raw]
- `gt.pdf` — tangential shear ($\gamma_t$) figure from the raw directory[^raw]
- `gt_rm.pdf` — tangential shear ($\gamma_t$) figure for `redMaGiC` from the raw directory[^raw]
- `h.pdf` — Hubble parameter ($h$) constraint figure from the raw directory[^raw]
- `iaeff_z_maglim_redmagic_3x2pt.pdf` — intrinsic alignment / redshift comparison for `MagLim` and `redMaGiC` 3$\times$2pt from the raw directory[^raw]
- `lcdm.pdf` — $\Lambda$CDM cosmological constraint figure from the raw directory[^raw]
- `lcdmalt.pdf` — alternative $\Lambda$CDM analysis figure from the raw directory[^raw]
- `lcdmalt2.pdf` — second alternative $\Lambda$CDM analysis figure from the raw directory[^raw]
- `lcdmcomp.pdf` — $\Lambda$CDM comparison figure from the raw directory[^raw]
- `lcdmtest.pdf` — $\Lambda$CDM consistency/test figure from the raw directory[^raw]

[^raw]: Abbott, T. M. C. (2022). "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing." 2022PhRvD.105b3520A.
