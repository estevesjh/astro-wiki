---
type: Source
title: "Dark Energy Survey Year 3 results: Cosmology from combined galaxy clustering and lensing validation on cosmological simulations"
description: "Validates the DES Y3 3x2pt cosmological analysis pipeline, modeling choices, and photometric redshift calibration methodology on the Buzzard cosmological simulation suite."
tags: ["cosmology", "weak-lensing", "galaxy-clustering", "des-y3", "buzzard"]
aliases: ["2022PhRvD.105l3520D", "2105.13547"]
bibcode: "2022PhRvD.105l3520D"
arxiv: "2105.13547"
doi: "10.1103/PhysRevD.105.123520"
year: 2022
first_author: "DeRose, J."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.105l3520D"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.105l3520D"
    title: "Dark Energy Survey Year 3 results: Cosmology from combined galaxy clustering and lensing validation on cosmological simulations"
    author: "human:derose"
    last_modified: "2022-01-01T00:00:00Z"
---

# DeRose (2022): Dark Energy Survey Year 3 results: Cosmology from combined galaxy clustering and lensing validation on cosmological simulations

## Summary
This paper validates the Dark Energy Survey Year 3 (DES Y3) $3\times 2$-point ($3\times 2\mathrm{pt}$) analysis choices using a tailored suite of cosmological simulations (Buzzard v2.0).[^raw] The simulations are shown to reproduce key properties of the DES Y3 data, including photometric redshift and magnitude distributions as well as the relevant two-point galaxy clustering and weak lensing statistics.[^raw]

Using these simulated surveys, the authors demonstrate that the DES Y3 $3\times 2\mathrm{pt}$ theoretical model accurately recovers the true input cosmology when assuming true redshift distributions, establishing robustness to uncertainties in non-linear matter power spectrum modeling, non-linear galaxy bias, and higher-order lensing corrections.[^raw] Furthermore, they validate the full photometric redshift calibration pipeline—combining deep-field photometry and spectroscopy (SOMPZ and 3sDIR), clustering cross-correlations against redMaGiC and BOSS/eBOSS reference samples, and small-scale galaxy–galaxy lensing shear ratios—showing that it recovers unbiased cosmological constraints in the presence of realistic photo-$z$ uncertainties.[^raw]

## Key Claims & Measurements
- The Buzzard simulations accurately reproduce DES Y3 photometric redshift distributions, magnitude distributions, and two-point clustering and weak lensing statistics.[^raw]
- The DES Y3 $3\times 2\mathrm{pt}$ model recovers the true input cosmology on simulated surveys, proving robust to non-linear matter power spectrum, non-linear galaxy bias, and higher-order lensing uncertainties.[^raw]
- Across $300$ Buzzard deep-field realizations (drawing $10^4$ samples per realization), the 3sDIR method matches SOMPZ in expected mean redshift $\bar{z}$, with a pull distribution between individual 3sDIR $\bar{z}$ samples and fiducial SOMPZ $\bar{z}$ close to a zero-mean, unit-variance Gaussian.[^raw]
- Clustering redshift calibration uses two complementary reference samples: redMaGiC galaxies across the full DES Y3 footprint and spectroscopic BOSS/eBOSS galaxies overlapping $\sim 700\ \mathrm{deg}^2$ of the footprint.[^raw]
- The shear-ratio likelihood uses $9$ scale-averaged galaxy–galaxy lensing ratios constructed from $3$ lens redshift bins (excluding the $2$ highest of the $5$ DES Y3 lens bins) and $4$ source redshift bins.[^raw]
- Survey geometry approximations in the analytical Gaussian + non-Gaussian covariance model underestimate key cosmological parameter uncertainties by $\sim 3\text{--}4\%$ and increase maximum-likelihood $\chi^2$ values by $\sim 4\%$ on average.[^raw]
- Analytical marginalization over enclosed mass parameters $B^i$ is performed using a broad Gaussian prior width of $\sigma_{B^i} = 10000$ for all lens bins $i$.[^raw]
- An implementation error in Buzzard redshift-space distortions ($z_{\mathrm{obs}} = z_{\mathrm{cos}} + v_{\mathrm{LOS}}/c$ missing the $(1+z)$ factor) is corrected in the Kaiser model via $f \rightarrow f/(1+z)$; leaving it uncorrected changes the $w(\theta)$ $\chi^2$ by only $2.1$ with negligible impact on posteriors.[^raw]

## Key Equations & Formalism
- **Mean Redshift from 3sDIR Samples**:
  $$\bar{z}^{i} = \sum_z z f^{i}_z, \qquad \bar{z}^{\mathrm{3sDIR}} \equiv \langle \bar{z}^{i} \rangle$$
  where $f^{i}_{zc}$ are the $10^4$ Dirichlet-sampled color-redshift distribution coefficients in each deep-field realization.[^raw]
- **Sherman–Morrison Analytical Marginalization over Enclosed Mass**:
  $$N^{-1} = C^{-1} U (I + U^{T} C^{-1} U)^{-1} U^{T} C^{-1}$$
  where $C^{-1}$ is the inverse covariance matrix without the enclosed-mass contribution, $I$ is the identity matrix, and $U$ is an $N_d \times N_{\mathrm{lens}}$ matrix with $i$th column $\sigma_{B^i}\vec{t}^i$, where $t^i_a = \beta_{ij}\theta_a$ if the lens redshift bin for data-vector element $a$ is $i$ (and $0$ otherwise), for source bin $j$ and angular separation $\theta_a$.[^raw]
- **Redshift-Space Distortion Velocity Mapping (Buzzard Bug & Correction)**:
  $$z_{\mathrm{obs}} = z_{\mathrm{cos}} + (1 + z)\frac{v_{\mathrm{LOS}}}{c} \quad (\text{true}), \qquad z_{\mathrm{obs}} = z_{\mathrm{cos}} + \frac{v_{\mathrm{LOS}}}{c} \quad (\text{Buzzard implementation})$$
  where $z_{\mathrm{cos}}$ is the cosmological redshift and $v_{\mathrm{LOS}}$ is the line-of-sight velocity; compensated in the Kaiser RSD model by rescaling the linear growth rate $f \rightarrow f / (1 + z)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n(z)$ | Source or lens galaxy redshift distribution | dimensionless |
| $f^{i}_{zc}$ | 3sDIR sampled redshift-color probability coefficients | dimensionless |
| $\bar{z}^{i}$ | Mean redshift of the $i$th $n(z)$ sample | dimensionless |
| $w(\theta)$ | Angular galaxy clustering two-point correlation function | dimensionless |
| $\gamma_t(\theta)$ | Tangential shear (galaxy–galaxy lensing) | dimensionless |
| $C^{-1}$ | Inverse covariance matrix without enclosed-mass marginalization | data-vector units$^{-2}$ |
| $N^{-1}$ | Analytically marginalized inverse covariance matrix | data-vector units$^{-2}$ |
| $B^i$ | Enclosed mass nuisance parameter for lens bin $i$ | $\sigma_{B^i} = 10000$ |
| $\theta_a$ | Angular separation of data-vector element $a$ | angular units |
| $z_{\mathrm{obs}}$ | Observed redshift including peculiar velocity | dimensionless |
| $z_{\mathrm{cos}}$ | Pure cosmological redshift | dimensionless |
| $v_{\mathrm{LOS}}$ | Line-of-sight peculiar velocity | $\mathrm{km\,s^{-1}}$ |
| $f$ | Linear structure growth rate | dimensionless |

## Data, Mocks & Tools Used
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — tailored cosmological simulation suite (Buzzard v2.0, including 300 deep-field realizations) used to validate the DES Y3 $3\times 2\mathrm{pt}$ analysis and photo-$z$ calibration.[^raw]
- [DES Year 3](../entities/des-y3.md) — target survey configuration (footprint, depth, source/lens samples, and $3\times 2\mathrm{pt}$ + shear-ratio data vectors) emulated in the simulations.[^raw]
- [redMaGiC](../entities/redmagic.md) — luminous red galaxy sample with high-quality photo-$z$ estimates used as a full-footprint clustering-redshift reference sample.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic galaxy samples overlapping $\sim 700\ \mathrm{deg}^2$ of DES Y3 used for higher-redshift clustering-redshift calibration.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — parent survey collaboration.[^raw]
- [DES Year 3](../entities/des-y3.md) — Year 3 cosmological analysis being validated.[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — primary validation simulation suite.[^raw]
- [redMaGiC](../entities/redmagic.md) — photo-$z$ reference galaxy sample for clustering redshifts.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic reference samples for clustering redshifts.[^raw]

## Concepts Covered
- [Cosmic shear](../concepts/cosmic-shear.md) — cosmic shear two-point correlations ($\xi_{\pm}$) included in the $3\times 2\mathrm{pt}$ data vector.[^raw]
- [Photometric redshifts](../concepts/photometric-redshifts.md) — $n(z)$ shape uncertainty propagation via SOMPZ, 3sDIR, clustering redshifts, and shear ratios.[^raw]
- [Intrinsic alignments](../concepts/intrinsic-alignments.md) — modeled and jointly constrained with redshift uncertainties in the shear-ratio and $3\times 2\mathrm{pt}$ likelihoods.[^raw]
- [Covariance estimation](../concepts/covariance-estimation.md) — Gaussian + non-Gaussian + super-sample covariance modeling and Sherman–Morrison enclosed-mass marginalization.[^raw]
- [Redshift-space distortions](../concepts/redshift-space-distortions.md) — Kaiser RSD modeling in $w(\theta)$ and $\gamma_t$, including correction for the Buzzard $(1+z)$ velocity bug.[^raw]

## Limitations & Caveats
- Survey geometry approximations in the analytical covariance matrix underestimate cosmological parameter uncertainties by $\sim 3\text{--}4\%$ and inflate maximum-likelihood $\chi^2$ by $\sim 4\%$ on average.[^raw]
- Shear-ratio measurements exclude the two highest-redshift DES Y3 lens bins because they add little signal-to-noise and suffer stronger lens magnification, and exclude angular scales already in $3\times 2\mathrm{pt}$ or where the intrinsic alignment model is invalid.[^raw]
- Clustering-redshift mean-$z$ cross-checks exclude the tails of the $n(z)$ distributions to mitigate magnification effects, while the full likelihood marginalizes over a flexible source galaxy clustering bias evolution model.[^raw]
- Buzzard v2.0 omitted the $(1+z)$ factor in the peculiar-velocity redshift-space distortion formula, requiring a $f \rightarrow f/(1+z)$ rescaling in the theoretical RSD model rather than regenerating the simulations.[^raw]

## Key Figures
- `buzzard20_desy3_redsequence_mean_scatter_comparison.pdf` — comparison of red-sequence mean and scatter between Buzzard v2.0 and DES Y3 data.[^raw]
- `buzzard_w_shift_scat_y3_redshift_samp_allcolor_comp_trans.pdf` — comparison of redshift distribution shift and scatter across color/redshift samples in Buzzard and DES Y3.[^raw]
- `nm_metacal_redmagic_comparison_transpose.pdf` — comparison of Metacalibration source and redMaGiC lens sample number counts.[^raw]
- `nz_summary.pdf` — summary of the tomographic redshift distributions $n(z)$.[^raw]
- `wt.pdf` — galaxy clustering angular correlation function $w(\theta)$ measurements.[^raw]
- `wt_sim_model.pdf` — comparison of simulated $w(\theta)$ measurements against the theoretical model.[^raw]
- `gt.pdf` — galaxy–galaxy lensing tangential shear $\gamma_t(\theta)$ measurements.[^raw]
- `gt_sim_model.pdf` — comparison of simulated $\gamma_t(\theta)$ measurements against the theoretical model.[^raw]
- `xipm.pdf` — cosmic shear two-point correlation functions $\xi_{\pm}(\theta)$.[^raw]
- `xipm_sim_model.pdf` — comparison of simulated $\xi_{\pm}(\theta)$ measurements against the theoretical model.[^raw]
- `conf_bcd_lcdm_filled.pdf` — cosmological parameter confidence contours in $\Lambda\mathrm{CDM}$.[^raw]
- `conf_bcd_wcdm_om_w_filled.pdf` — cosmological parameter confidence contours in $w\mathrm{CDM}$ ($\Omega_m$–$w$).[^raw]

[^raw]: DeRose, J. (2022). "Dark Energy Survey Year 3 results: Cosmology from combined galaxy clustering and lensing validation on cosmological simulations." 2022PhRvD.105l3520D.
