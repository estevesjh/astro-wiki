---
type: Source
title: "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters"
description: "Weak gravitational lensing mass calibration of 2,201 eRASS1-selected galaxy clusters and groups over $0.1 < z < 0.8$ using DES Year 3 shear and photo-z data, establishing the X-ray count rate–halo mass relation for eRASS1 cosmology."
tags: ["cluster-cosmology", "weak-lensing", "xray-selection", "author-selection"]
author_selection: true
aliases: ["Grandis2024", "2024A&A...687A.178G", "2402.08455"]
bibcode: "2024A&A...687A.178G"
arxiv: "2402.08455"
doi: "10.48550/arXiv.2402.08455"
year: 2024
first_author: "Grandis, S."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:21:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...687A.178G"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...687A.178G"
    title: "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters"
    author: "human:grandis"
    last_modified: "2024-01-01T00:00:00Z"
---

# Grandis (2024): The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters

## Summary

Grandis et al. (2024) present the weak gravitational lensing (WL) mass calibration of the primary galaxy cluster and group cosmology sample from the first SRG/eROSITA All-Sky Survey ([eROSITA](../entities/erosita.md), eRASS1) using shape and photometric redshift data from the first three years of the Dark Energy Survey ([DES Year 3](../entities/des-y3.md)). Out of 5,263 extended X-ray clusters in the eRASS1 cosmology catalog confirmed over $12,791\,\mathrm{deg}^2$ of DESI Legacy Survey DR9/DR10 imaging, 2,201 systems fall within the $4,143\,\mathrm{deg}^2$ DES Y3 footprint across $0.1 < z < 0.8$ (with median redshift $\bar{z} \approx 0.32$ and median mass $\bar{M}_{500c} \approx 1.5 \times 10^{14}\,h^{-1}M_\odot$).[^raw]

To extract unbiased cluster masses from cosmic-shear-calibrated source galaxies (`METACALIBRATION` shapes and `SOM-PZ` redshift distributions), the authors construct lens-redshift-dependent weighted sums of the DES Y3 tomographic source bins and empirically calibrate cluster member contamination using both effective source number density profiles and `DNF`/`BPZ` photometric redshift estimators. The individual tangential reduced shear profiles are forward-modeled using a Bayesian population likelihood that accounts for the eRASS1 X-ray selection function, AGN/false-detection contamination via a mixture model, and instrumental and astrophysical systematics.[^raw]

To anchor the mapping between true halo mass $M_{500c}$ and the fitted WL mass $M_{\rm WL}$, the pipeline is calibrated against $\mathcal{O}(1000)$ synthetic shear profile realizations built from TNG300 hydrodynamical surface mass density maps, [Magneticum Pathfinder](../entities/magneticum.md) X-ray miscentering offsets, and DES Y3 source/noise properties. This calibration demonstrates that baryonic/hydrodynamical modeling uncertainties impose a $\sim 2\%$ systematic floor at low lens redshifts ($z < 0.6$), whereas DES photometric redshift calibration uncertainties dominate at higher redshifts ($z > 0.6$).[^raw]

## Key Claims & Measurements

- **Sample Overlap & Detection Significance:** Across the $4,143\,\mathrm{deg}^2$ DES Y3 footprint, 2,201 eRASS1 cosmology clusters ($\mathtt{EXT\_LIKE} > 6$, $\mathtt{DET\_LIKE} > 12$, $0.1 < z < 0.8$) yield a raw WL signal-to-noise ratio of $92$, reduced to $65$ after applying radial scale cuts.[^raw]
- **X-ray Count Rate–Mass Scaling Relation:** At pivot mass $M_0 = 3 \times 10^{14}\,h^{-1}M_\odot$ and pivot redshift $z_0 = 0.35$ in the $0.2\text{--}2.3\,\mathrm{keV}$ band, the count rate–mass amplitude $\ln A_{\rm X}$ is calibrated to $\sim 4.5\%$ statistical precision, with mass slope $B_{\rm X} = 1.48 \pm 0.08$, redshift evolution $C_{\rm X} = 0.82 \pm 0.28$, and intrinsic log-normal scatter $\sigma_{\ln CR|M} = 0.32 \pm 0.04$.[^raw]
- **Systematics Budget:** Multiplicative shear calibration bias ($m = -0.0063 \pm 0.0091$) contributes $0.9\%$ mass uncertainty, photometric redshift calibration contributes $1.2\%$, X-ray miscentering ($\sigma_{\rm mis} \approx 0.05\text{--}0.10\,h^{-1}\mathrm{Mpc}$, governed by the eROSITA PSF HEW $\approx 26^{\prime\prime}$) contributes $< 1.0\%$, and hydrodynamical baryonic feedback sets a $\lesssim 2\%$ systematic floor at $z < 0.6$.[^raw]
- **Cross-Shear & Selection Response Validation:** Azimuthally averaged cross-shear profiles $g_\times(R)$ are statistically consistent with zero across redshift and richness bins, and selection-induced shear response corrections are found to be negligible relative to photo-$z$ and shape calibration uncertainties.[^raw]
- **Cosmic Shear Survey Synergy:** The analysis demonstrates that wide-field optical shape catalogs calibrated for cosmic shear can calibrate cluster number counts to percent-level precision, paving the way for cluster cosmology with [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), and [Roman](../entities/roman.md).[^raw]

## Key Equations & Formalism

- **Tangential Reduced Shear and Critical Surface Mass Density:**
  $$g_\text{t}(\boldsymbol{\theta}) = \frac{\gamma_\text{t}(\mathbf{x})}{1 - \kappa(\mathbf{x})}, \qquad \Sigma_\text{crit,ls}^{-1} = \frac{4\pi G}{c^2}\frac{D_\text{l}}{D_\text{s}}\max\left[0, D_\text{ls}\right]$$
  where $\gamma_\text{t}$ is the tangential shear, $\kappa = \Sigma_\text{crit}^{-1}\Sigma$ is the convergence, and $D_\text{l}$, $D_\text{s}$, and $D_\text{ls}$ are the angular diameter distances to the lens, to the source, and between lens and source, respectively.[^raw]
- **Stacked Excess Surface Mass Density Estimator:**
  $$\widehat{\Delta\Sigma}(R) = \frac{\sum_{j}\sum_{i \in \text{bin}} w_i e_{t,ij}}{\sum_{j}\sum_{i \in \text{bin}} w_i \langle \Sigma_{\rm crit}^{-1} \rangle_{ij} \langle R_\gamma \rangle_i} \frac{1}{1+m}$$
  where $w_i$ is the inverse-variance shape weight, $e_{t,ij}$ is the tangential ellipticity, $\langle R_\gamma \rangle_i$ is the shear response, and $m$ is the multiplicative shear calibration bias.[^raw]
- **Miscentered Halo Surface Mass Density Model:**
  $$\Sigma(R \mid M, z) = (1 - f_{\rm mis})\Sigma_{\rm 1h}(R \mid M, z) + f_{\rm mis}\Sigma_{\rm mis}(R \mid M, z) + \Sigma_{\rm 2h}(R \mid M, z)$$
  where $\Sigma_{\rm 1h}$ is a truncated NFW profile, $\Sigma_{\rm 2h}$ is the linear-bias two-halo term, and $\Sigma_{\rm mis}$ convolves $\Sigma_{\rm 1h}$ with a Rayleigh miscentering distribution $P(R_{\rm mis}) = (R_{\rm mis}/\sigma_{\rm mis}^2)\exp(-R_{\rm mis}^2/2\sigma_{\rm mis}^2)$.[^raw]
- **X-ray Count Rate–Mass Scaling Relation:**
  $$\langle \ln CR \mid M_{500c}, z \rangle = \ln A_{\rm X} + B_{\rm X}\ln\left(\frac{M_{500c}}{M_0}\right) + C_{\rm X}\ln\left(\frac{E(z)}{E(z_0)}\right) - 2\ln\left(\frac{D_L(z)}{D_L(z_0)}\right)$$
  with pivot mass $M_0 = 3 \times 10^{14}\,h^{-1}M_\odot$, pivot redshift $z_0 = 0.35$, dimensionless Hubble parameter $E(z) = H(z)/H_0$, and luminosity distance $D_L(z)$.[^raw]
- **Unbinned Selection-Corrected Population Likelihood:**
  $$p(\boldsymbol{g}_j, CR_j \mid z_j, \boldsymbol{\theta}) = \frac{\int dM\,\frac{dn}{dM}(M, z_j)\,P(CR_j \mid M, z_j, \boldsymbol{\theta})\,\mathcal{L}_j(\boldsymbol{g}_j \mid M, z_j)}{\int dM\,\frac{dn}{dM}(M, z_j)\int d(CR)\,P(CR \mid M, z_j, \boldsymbol{\theta})\,P_{\rm det}(CR, z_j)}$$
  where $\frac{dn}{dM}$ is the halo mass function and $P_{\rm det}(CR, z_j)$ is the eRASS1 detection probability.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500c}$ | Spherical overdensity halo mass enclosing $500\rho_{\rm crit}(z)$ | $h^{-1}M_\odot$ |
| $M_{\rm WL}$ | Weak-lensing mass inferred from the 1-parameter shear profile fit | $h^{-1}M_\odot$ |
| $CR$ | eROSITA X-ray photon count rate in $0.2\text{--}2.3\,\mathrm{keV}$ | $\mathrm{counts\,s^{-1}}$ |
| $g_\text{t}(R)$ | Tangential reduced shear profile | dimensionless |
| $g_\times(R)$ | Cross-component (B-mode) reduced shear profile | dimensionless |
| $\Delta\Sigma(R)$ | Excess surface mass density $\bar{\Sigma}(<R) - \Sigma(R)$ | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Sigma_{\rm crit,ls}^{-1}$ | Inverse critical lensing surface mass density | $\mathrm{pc}^2\,h^{-1}M_\odot^{-1}$ |
| $\mathcal{R}$ / $R_\gamma$ | Shear response matrix / scalar response | dimensionless |
| $m$ | Multiplicative shear calibration bias | dimensionless |
| $B(R)$ | Cluster member contamination boost factor | dimensionless |
| $f_{\rm mis}$, $\sigma_{\rm mis}$ | Miscentered fraction and Rayleigh offset scale | dimensionless, $h^{-1}\mathrm{Mpc}$ |
| $A_{\rm X}, B_{\rm X}, C_{\rm X}$ | Amplitude, mass slope, and redshift evolution of $CR\text{--}M$ relation | dimensionless |
| $\sigma_{\ln CR|M}$ | Intrinsic log-normal scatter in count rate at fixed mass and redshift | dimensionless |

## Data, Mocks & Tools Used

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Primary X-ray cluster cosmology catalog ($5,263$ clusters total; $2,201$ in DES Y3) processed with [eSASS](../entities/esass.md).[^raw]
- [DES Year 3](../entities/des-y3.md) — `METACALIBRATION` weak-lensing shape catalog ($\sim 10^8$ galaxies over $4,143\,\mathrm{deg}^2$, $n_{\rm eff} \approx 5\text{--}6\,\mathrm{arcmin}^{-2}$) and `SOM-PZ` tomographic source redshift distributions ($1,000$ realizations).[^raw]
- **DESI Legacy Survey DR10** (`entities/desi-legacy-survey`, candidate) & [redMaPPer](../entities/redmapper.md) — Optical confirmation, richness $\lambda$, and photometric redshifts for eRASS1 cluster candidates.[^raw]
- **TNG300** (`entities/tng300`, candidate) & [Magneticum Pathfinder](../entities/magneticum.md) — Hydrodynamical simulations used to construct synthetic 2D surface mass density maps and X-ray miscentering offset distributions for WL mass bias calibration.[^raw]

## Entities Mentioned

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey providing the lens cluster sample.[^raw]
- [DES Year 3](../entities/des-y3.md) — Optical lensing survey providing source shapes and photometric redshifts.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical survey and collaboration.[^raw]
- [DES Year 1](../entities/des-y1.md) — Earlier DES cluster WL methodology benchmark.[^raw]
- [eSASS](../entities/esass.md) — eROSITA Science Analysis Software System used for X-ray data reduction.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder adapted for eRASS1 optical confirmation and richness estimation.[^raw]
- [Magneticum Pathfinder](../entities/magneticum.md) — Hydrodynamical simulation providing X-ray centroid miscentering priors.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter cluster survey whose DES Y3 WL methodology is closely followed.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical survey targeted by this cosmic-shear-to-cluster-WL methodology.[^raw]
- **TNG300** (`entities/tng300`, candidate) — Cosmological hydrodynamical simulation used for synthetic shear profiles.[^raw]
- **DESI Legacy Survey DR10** (`entities/desi-legacy-survey`, candidate) — Optical imaging used for eRASS1 cluster redshifts and richnesses.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Optical survey used in prior eFEDS and parallel eRASS1 WL mass calibrations.[^raw]
- [Euclid](../entities/euclid.md) & [Roman](../entities/roman.md) — Future wide-field optical/NIR lensing surveys.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Mass calibration of X-ray selected cluster counts for cosmological parameter inference.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Tangential reduced shear and $\Delta\Sigma(R)$ profiles around massive halos.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Analogous observable–mass scaling formalism applied here to X-ray count rate $P(CR \mid M, z)$.[^raw]
- [Miscentering](../concepts/miscentering.md) — Rayleigh-distributed X-ray centroid offsets relative to true halo centers.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — $dn/dM$ weighting in the selection-corrected Bayesian population likelihood.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-halo NFW + miscentering + two-halo surface mass density modeling.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray selection with optical weak-lensing mass calibration.[^raw]
- **Weak Lensing Mass Bias** (`concepts/weak-lensing-mass-bias`, candidate) — Simulation-calibrated relation between $M_{\rm WL}$ and true $M_{500c}$ including baryonic effects.[^raw]
- **Cluster Member Contamination** (`concepts/cluster-member-contamination`, candidate) — Radial boost factor $B(R)$ diluting the background lensing signal.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Hydrodynamical redistribution of cluster mass imposing a $\sim 2\%$ systematic floor at $z < 0.6$.[^raw]

## Limitations & Caveats

- **Hydrodynamical Modeling Floor:** At low lens redshifts ($z < 0.6$), uncertainties in baryonic feedback and hydrodynamical halo density profiles impose an irreducible $\sim 2\%$ systematic floor on WL mass calibration.[^raw]
- **High-Redshift Photo-$z$ Dominance:** At higher lens redshifts ($z > 0.6$), uncertainties in the DES Y3 source photometric redshift calibration (`SOM-PZ`) become the dominant systematic limitation.[^raw]
- **Low-Richness Contaminants:** A subset of low-richness systems at high apparent redshift are AGN or false-detection contaminants, requiring explicit marginalization via a mixture model in the population likelihood.[^raw]
- **Small-Scale Anomalies:** Anomalies in shear response and effective shape noise are observed at small cluster-centric distances, likely reflecting line-of-sight cluster-specific blending/crowding effects, though they are too small to bias the fiducial radial scale-cut analysis.[^raw]
- **Selection-Bias Degeneracy:** Marginalizing over the correlation coefficient between X-ray count rate and WL scatter makes the calibration robust to selection bias at the cost of broader parameter uncertainties on the scaling relation amplitude.[^raw]

## Key Figures

- `lens_sample.pdf` — Distribution of the 2,201 eRASS1 cosmology clusters in DES Y3 across redshift, richness, and X-ray count rate, with validation bin boundaries.[^raw]
- `raw_gt.pdf` — Raw tangential reduced shear profiles $g_\text{t}(R)$ binned in cluster redshift and richness.[^raw]
- `gx_chisquared.pdf` & `noise_scaled_gx.pdf` — Cross-shear (B-mode) null tests and noise-scaled $g_\times$ diagnostics confirming systematic control.[^raw]
- `obs_micentering.pdf` — Observational X-ray miscentering distribution used in the synthetic shear profile calibration.[^raw]
- `bWL_DES.pdf`, `bWL_HSC.pdf`, & `bWL_posterior.pdf` — Weak-lensing mass bias calibration and posteriors comparing DES Y3 and HSC benchmarks.[^raw]
- `MWLvsM.png` — Mapping between weak-lensing mass $M_{\rm WL}$ and true halo mass from synthetic shear simulations.[^raw]
- `SR_posterior.pdf` & `SR_DESvsFEDS.pdf` — Posterior constraints on the eRASS1 X-ray count rate–mass scaling relation and comparison with eFEDS/HSC results.[^raw]
- `fcl_posterior.pdf` & `goodness_of_fit_rate--alone.pdf` — Cluster member contamination posterior and population model goodness-of-fit diagnostics.[^raw]
- `Rsel_lambdaRzcl.pdf` & `Rsel_zcl.pdf` — Selection-induced shear response diagnostics as a function of richness, radius, and cluster redshift.[^raw]

[^raw]: Grandis, S. (2024). "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters." 2024A&A...687A.178G.
