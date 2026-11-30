---
type: Source
title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
description: "Flagship DES Y1 cluster cosmology analysis combining 6,464 redMaPPer cluster counts and stacked weak-lensing mass calibration over 1,451 deg^2, finding S_8 = 0.650 +/- 0.037 and exposing optical cluster selection bias."
tags: ["cluster-cosmology", "des-y1", "weak-lensing", "s8-tension", "selection-bias", "author-selection"]
author_selection: true
aliases: ["DESCollab2020", "2020PhRvD.102b3509A", "2002.11124"]
bibcode: "2020PhRvD.102b3509A"
arxiv: "2002.11124"
doi: "10.48550/arXiv.2002.11124"
year: 2020
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:28:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020PhRvD.102b3509A"
sources:
  - id: "raw"
    resource: "../../raw/2020PhRvD.102b3509A"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott"
    last_modified: "2020-01-01T00:00:00Z"
---

# Abbott (2020): Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing

## Summary
This paper presents the primary cosmological constraints from the Dark Energy Survey Year 1 (DES Y1) galaxy cluster program across an effective unmasked footprint of $1,451\,\mathrm{deg}^2$.[^raw] The analysis jointly forward-models cluster abundances—comprising $6,464$ optically selected `redMaPPer` ($v6.4.17$) clusters with richness $\lambda \ge 20$ and photometric redshift $z_\lambda \in [0.20, 0.65]$—alongside stacked weak-lensing mass estimates calibrated from $\sim 26$ million background galaxies over $R \in [0.20, 3.2]\,h^{-1}\mathrm{Mpc}$ under a flat $\Lambda\mathrm{CDM} + \sum m_\nu$ cosmology.[^raw]

Upon unblinding, the DES Y1 cluster analysis yielded an unexpectedly low matter density $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$ and low $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.650 \pm 0.037$, creating a $2.4\sigma$ ($2.9\sigma$ in $S_8$) tension with DES Y1 $3\times2\mathrm{pt}$ and a $4.0\sigma$ tension in $S_8$ ($6.7\sigma$ in the $\sigma_8\text{--}\Omega_{\rm m}$ plane) with *Planck* 2018 CMB measurements.[^raw] Although the unblinded model achieves an acceptable internal goodness of fit ($\chi^2 = 22.33$ for $\nu_{\rm eff} = 18.65$, $\mathrm{PTE} = 0.25$), post-unblinding investigations revealed that `redMaPPer` selection induces a $\approx 10\text{--}25\%$ boost in the stacked mass density profile $\bar{\Sigma}(R)$ in Buzzard simulations, lowering derived weak-lensing masses by $\sim 20\text{--}30\%$ and establishing optical selection bias as a central systematic in cluster cosmology.[^raw]

## Key Claims & Measurements
- **Cluster Sample & Data Vector:** $6,464$ `redMaPPer` clusters ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$) over $1,451\,\mathrm{deg}^2$ ($3,428$ in $z \in [0.20, 0.35]$, $2,437$ in $[0.35, 0.50]$, and $599$ in $[0.50, 0.65]$), binned into a 24-element data vector of 12 cluster counts $\mathbf{N}$ and 12 mean weak-lensing masses $\mathbf{M}_{\rm WL}$ across 3 redshift bins and 4 richness bins ($\lambda \in [20, 30), [30, 45), [45, 60), \ge 60$).[^raw]
- **Fiducial Cosmological Constraints ($\Lambda\mathrm{CDM} + \sum m_\nu$):** $\Omega_{\rm m} = 0.179^{+0.031}_{-0.038}$, $\sigma_8 = 0.85^{+0.04}_{-0.06}$, and $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.650 \pm 0.037$, with $\ln(10^{10} A_s) = 4.21 \pm 0.51$ and $h = 0.744 \pm 0.075$.[^raw]
- **Richness–Mass Relation Posteriors:** Characteristic satellite mass $\log M_1 = 12.37 \pm 0.11\,[h^{-1}M_\odot]$, power-law slope $\alpha = 0.748 \pm 0.045$, redshift evolution index $\epsilon = -0.07 \pm 0.28$, and intrinsic scatter $\sigma_{\rm intr} < 0.325$ (95% CL).[^raw]
- **Goodness of Fit:** The unblinded reference model yields $\chi^2 = 22.33$ for $\nu_{\rm eff} = 18.65$ effective degrees of freedom ($\mathrm{PTE} = 0.25$), improved from the blinded best fit of $\chi^2/\nu_{\rm eff} = 38.35/18.65$.[^raw]
- **Cosmological Tensions:** $2.4\sigma$ in parameter space ($2.9\sigma$ in $S_8$) with DES Y1 $3\times2\mathrm{pt}$ ($S_8 = 0.782 \pm 0.027$), $4.0\sigma$ in $S_8$ ($6.7\sigma$ in $\sigma_8\text{--}\Omega_{\rm m}$) with *Planck* 2018 ($S_8 = 0.832 \pm 0.013$), and $>3.5\sigma$ with BAO + SN Ia.[^raw]
- **Miscentering & Weak-Lensing Calibration:** X-ray follow-up sets a centered fraction $f_{\rm cen} = 0.78 \pm 0.11$ and miscentering scale $R_{\rm mis} \approx 0.22\,h^{-1}\mathrm{Mpc}$; weak-lensing profiles use $\sim 26$ million galaxies ($n_{\rm eff} \approx 5.5\,\mathrm{arcmin}^{-2}$) across $0.20\,h^{-1}\mathrm{Mpc} \le R \le 3.2\,h^{-1}\mathrm{Mpc}$.[^raw]
- **Optical Selection Effect Bias:** Across 12 Y1-like Buzzard light-cones, `redMaPPer`-selected clusters exhibit a $\approx 10\text{--}25\%$ higher stacked $\bar{\Sigma}(R)$ than mass- and redshift-matched random halos, lowering recovered weak-lensing masses by $\sim 20\text{--}30\%$, shifting $\sigma_8$ downward by $\sim 2\sigma$, and relaxing the $S_8$ posterior by $\sim 18\%$.[^raw]

## Key Equations & Formalism
- **Forward-Modeled Cluster Abundance:**
  $$\langle N_{ij} \rangle = \int dz^{\mathrm{tr}} \, \frac{dV}{dz^{\mathrm{tr}} d\Omega} \, \Omega(z^{\mathrm{tr}}) \int dM \, \frac{dn(M, z^{\mathrm{tr}})}{dM} \int_{\Delta\lambda_i^{\mathrm{ob}}} d\lambda^{\mathrm{ob}} \, P(\lambda^{\mathrm{ob}} \mid M, z^{\mathrm{tr}}) \int_{\Delta z_j^{\mathrm{ob}}} dz^{\mathrm{ob}} \, P(z^{\mathrm{ob}} \mid z^{\mathrm{tr}})$$
  where $\Omega(z^{\mathrm{tr}})$ is the survey mask area, $dn/dM$ is the Tinker et al. (2008) halo mass function, and $P(\lambda^{\mathrm{ob}} \mid M, z^{\mathrm{tr}})$ maps true halo mass to observed richness.[^raw]
- **Intrinsic Satellite Richness–Mass Relation:**
  $$\left\langle\lambda^{\mathrm{sat}} \mid M, z\right\rangle = \left(\frac{M - M_{\min}}{M_1 - M_{\min}}\right)^\alpha \left(\frac{1+z}{1+z_*}\right)^\epsilon$$
  where $M_{\min}$ is the minimum halo mass threshold, $M_1$ is the characteristic mass for one satellite, $\alpha$ is the richness–mass slope, $\epsilon$ is the redshift evolution index, and $z_* = 0.35$ is the pivot redshift.[^raw]
- **Line-of-Sight Projection Kernel:**
  $$P(\lambda^{\mathrm{ob}} \mid \lambda^{\mathrm{tr}}) = (1 - f_{\mathrm{proj}})\,\mathcal{N}(\lambda^{\mathrm{ob}} \mid \lambda^{\mathrm{tr}}, \sigma_{\mathrm{phot}}^2) + f_{\mathrm{proj}} \, \tau_{\mathrm{proj}} \mathrm{e}^{-\tau_{\mathrm{proj}}(\lambda^{\mathrm{ob}} - \lambda^{\mathrm{tr}})}$$
  where $f_{\mathrm{proj}}$ is the projected fraction, $\sigma_{\mathrm{phot}}$ is photometric noise scatter, and $\tau_{\mathrm{proj}}$ governs the exponential projection tail.[^raw]
- **Multiplicative Selection Effect Bias Factor:**
  $$\mathcal{B}^{\rm Sel. Eff.}(R) = \frac{\bar{\Sigma}(R)^{\lambda{\rm -Sel}}}{\bar{\Sigma}(R)^{\rm RND-Sel}}$$
  comparing the stacked dark-matter surface density profile of `redMaPPer`-selected clusters to randomly selected halos matched in mass and redshift, with added systematic mass uncertainty $\sigma^{\rm Sel.Eff.} = |M^{\rm new} - M^{\rm old}|/2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ / $\lambda^{\mathrm{ob}}$ | Observed `redMaPPer` optical richness | dimensionless |
| $\lambda^{\mathrm{tr}}$ | True cluster richness prior to projection | dimensionless |
| $z_\lambda$ / $z^{\mathrm{ob}}$ | Cluster photometric redshift | dimensionless |
| $M$ / $M_{200m}$ | Halo mass within $200\times$ mean matter density | $h^{-1}M_\odot$ |
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\bar{\Sigma}(R)$ | Azimuthally averaged stacked surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\mathcal{B}^{\rm Sel. Eff.}(R)$ | Multiplicative weak-lensing selection bias factor | dimensionless |
| $\Omega_{\rm m}$ | Present-day mean matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $S_8$ | Cluster normalization parameter $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $M_1, \alpha, \epsilon$ | Richness–mass pivot mass, slope, and redshift index | $h^{-1}M_\odot$, dimensionless |
| $\sigma_{\rm intr}$ | Intrinsic log-normal scatter in richness at fixed mass | dimensionless |
| $f_{\rm cen}, R_{\rm mis}$ | Properly centered cluster fraction and miscentering scale | dimensionless, $h^{-1}\mathrm{Mpc}$ |
| $R_{\rm perc}$ | `redMaPPer` percolation radius $1.5(\lambda/100)^{0.20}$ | $h^{-1}\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — Provides the $1,451\,\mathrm{deg}^2$ `Gold` MOF galaxy catalog, `Metacalibration` and `ngmix` weak-lensing shape catalogs, and $3\times2\mathrm{pt}$ comparison posteriors.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Version $v6.4.17$ optical cluster finder used to construct the $6,464$-cluster catalog ($\lambda \ge 20$, $z_\lambda \in [0.20, 0.65]$).[^raw]
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — 12 Y1-like light-cones used to calibrate the multiplicative selection effect bias $\mathcal{B}^{\rm Sel. Eff.}(R)$ and validate the cosmology pipeline.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) — High-resolution X-ray follow-up used to calibrate cluster miscentering ($f_{\rm cen} = 0.78 \pm 0.11$, $R_{\rm mis} \approx 0.22\,h^{-1}\mathrm{Mpc}$).[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent survey and collaboration conducting the Y1 cluster and $3\times2\mathrm{pt}$ analyses.
- [DES Year 1](../entities/des-y1.md) — Primary observational dataset ($1,451\,\mathrm{deg}^2$).
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finding algorithm ($v6.4.17$).
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — Synthetic light-cones for selection-bias calibration and pipeline validation.
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB reference ($S_8 = 0.832 \pm 0.013$) in $4.0\sigma$ tension in $S_8$.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of synthetic galaxy injection projection-kernel calibration alongside Buzzard.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray centering reference.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray centering reference.

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Joint forward-modeled likelihood of cluster abundances and stacked weak-lensing masses.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — `redMaPPer` richness $\lambda \ge 20$ used for cluster selection and binning.
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Stacked $\Delta\Sigma(R)$ profiles over $0.20\text{--}3.2\,h^{-1}\mathrm{Mpc}$ used to calibrate $\langle M_{200m}\rangle$.
- [Optical cluster selection bias (b_sel / DeltaSigma boost)](../concepts/optical-selection-bias.md) — $\approx 10\text{--}25\%$ boost in $\bar{\Sigma}(R)$ for richness-selected halos in Buzzard, lowering derived masses by $\sim 20\text{--}30\%$.
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Modeled via $P(\lambda^{\mathrm{ob}} \mid \lambda^{\mathrm{tr}})$ and identified as a driver of selection bias alongside triaxiality.
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Modeled with $f_{\rm cen} = 0.78 \pm 0.11$ and $R_{\rm mis} \approx 0.22\,h^{-1}\mathrm{Mpc}$ in the lensing profile.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Parameterized via $(M_1, \alpha, \epsilon, \sigma_{\rm intr})$ and tested against mass- and redshift-dependent extensions.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function with amplitude ($q$) and slope ($s$) calibration nuisance parameters.
- [Cluster finder percolation / masking and blending](../concepts/percolation.md) — Percolation radius $R_{\rm perc} = 1.5(\lambda/100)^{0.20}\,h^{-1}\mathrm{Mpc}$ applied during cluster selection.
- [S_8 / sigma_8 cosmological tension across probes](../concepts/s8-tension.md) — $2.9\sigma$ ($S_8$) tension with DES Y1 $3\times2\mathrm{pt}$ and $4.0\sigma$ ($S_8$) tension with *Planck* 2018.

## Limitations & Caveats
- **Post-Unblinding Selection-Bias Calibration:** The $\mathcal{B}^{\rm Sel. Eff.}(R)$ correction was completed post-unblinding using 12 Buzzard light-cones, which are known to underestimate cluster richness at fixed mass; because the correction relies on relative profile ratios at matched mass, the authors argue it is insensitive to this offset, though they assign a conservative systematic error $\sigma^{\rm Sel.Eff.} = |M^{\rm new} - M^{\rm old}|/2$ and note further validation on independent mocks is needed.[^raw]
- **Unresolved Physical Origin & Residual Tension:** Controlling for halo orientation and the projection proxy $\sigma_z$ reduces the selection bias by $\sim 50\text{--}100\%$ depending on bin and radius, but the selection-bias correction still leaves the $2.4\sigma$ ($2.9\sigma$ in $S_8$) DES $3\times2\mathrm{pt}$ and $4.0\sigma$ ($S_8$) *Planck* tensions largely intact.[^raw]
- **Minor Post-Unblinding Pipeline Bugs:** Two data-processing bugs were identified post-unblinding (a wrong sign in the projection-effect correction from the Y1 weak-lensing mass paper and implementing $\langle\ln M\mid\lambda\rangle$ instead of $\ln\langle M\mid\lambda\rangle$), though fixing them had only a minor impact on cosmological posteriors.[^raw]

## Key Figures
- `Sel_eff_mass_vs_McClintock18.pdf` — Comparison of weak-lensing masses with and without the selection effect bias correction, showing a $20\text{--}30\%$ downward mass shift and $50\text{--}60\%$ larger error budget.[^raw]
- `DESY1Mock_test.pdf` — Pipeline validation triangle plot showing $68\%$ and $95\%$ confidence contours on Buzzard mock data recovering the input cosmology.[^raw]
- `S8s_comparison_sel_eff_corr_err_2sig.pdf` — Comparison of $S_8$ constraints including selection effect corrections and uncertainties.[^raw]
- `DESY1_NC_vs_WL_only_3x2cosmo_v3.pdf` — Comparison of DES Y1 cluster abundance and weak-lensing constraints against $3\times2\mathrm{pt}$ cosmology.[^raw]

[^raw]: Abbott, T. M. C. (2020). "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing." 2020PhRvD.102b3509A.
