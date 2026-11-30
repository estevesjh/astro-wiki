---
type: Source
title: "SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets"
description: "Foundational Bayesian hierarchical population modeling framework and empirical weak-lensing mass calibration of SPT galaxy clusters using DES Year 3 and HST data."
tags: ["cluster-cosmology", "weak-lensing", "multiwavelength-calibration", "author-selection"]
author_selection: true
aliases: ["Bocquet2024", "2024PhRvD.110h3509B", "2310.12213"]
bibcode: "2024PhRvD.110h3509B"
arxiv: "2310.12213"
doi: "10.48550/arXiv.2310.12213"
year: 2024
first_author: "Bocquet, S."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024PhRvD.110h3509B"
sources:
  - id: "raw"
    resource: "../../raw/2024PhRvD.110h3509B"
    title: "SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets"
    author: "human:bocquet"
    last_modified: "2024-01-01T00:00:00Z"
---

# Bocquet (2024): SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets

## Summary
This paper establishes the Bayesian hierarchical population modeling framework and empirical weak-lensing mass calibration for galaxy clusters detected across three South Pole Telescope (SPT) millimeter-wave surveys: SPT-SZ ($2500\,\mathrm{deg}^2$), SPTpol Extended Cluster Survey (ECS, $2800\,\mathrm{deg}^2$), and SPTpol 500d ($500\,\mathrm{deg}^2$).[^raw] Covering nearly $5200\,\mathrm{deg}^2$ in total, the combined sample contains $1005$ confirmed galaxy clusters spanning $0.25 < z < 1.78$ with a median redshift of $z \approx 0.6$.[^raw] Optical confirmation and richness measurements over the $3567\,\mathrm{deg}^2$ overlap with the Dark Energy Survey (DES) are performed with the Multicomponent Matched Filter (MCMF) algorithm, transitioning to WISE mid-IR confirmation at $z > 1.1$ and targeted optical/IR follow-up (PISCO, *Spitzer*/IRAC) outside the DES footprint.[^raw]

Empirical mass calibration is anchored by two complementary weak-lensing datasets: tangential shear profiles $g_{\rm t}(r)$ for 288 clusters at $0.25 < z < 1.3$ from the DES Year 3 (DES Y3) *metacalibration* shape catalog, and deep space-based imaging for 39 high-redshift clusters at $0.6 < z < 1.7$ from the Hubble Space Telescope (HST-39).[^raw] The hierarchical likelihood jointly models observable–mass scaling relations, scatter covariances, cluster member contamination, and miscentering distributions calibrated from SZ–optical offsets.[^raw] Companion systematic checks validate tomographic DES Y3 source-bin redshift cuts via lensing-efficiency ratios, test the inclusion of 70 Chandra X-ray centroids in the miscentering model, and demonstrate that sample variance is sub-dominant to Poisson shot noise across all redshifts.[^raw]

## Key Claims & Measurements
- The combined SPT cluster sample comprises $1005$ confirmed clusters over nearly $5200\,\mathrm{deg}^2$ ($0.25 < z < 1.78$, median $z \approx 0.6$), combining SPT-SZ ($2500\,\mathrm{deg}^2$, $\sim 18\,\mu\mathrm{K}\text{-arcmin}$ at 150 GHz), SPTpol ECS ($2800\,\mathrm{deg}^2$, $\sim 30\text{--}40\,\mu\mathrm{K}\text{-arcmin}$), and SPTpol 500d ($500\,\mathrm{deg}^2$, $\sim 5\text{--}6\,\mu\mathrm{K}\text{-arcmin}$).[^raw]
- Dual SZ and MCMF optical selection achieves $>98\%$ catalog purity in the $3567\,\mathrm{deg}^2$ DES overlap using significance thresholds $\xi_{\rm cut} = 4.25$ (SPTpol 500d), $4.50$ (SPT-SZ), and $5.00$ (SPTpol ECS), richness $\lambda \ge \lambda_{\rm min}(z)$, and $z \ge 0.25$ (with $\xi \ge 5.0$ and $z \ge 0.25$ outside DES).[^raw]
- Weak-lensing mass calibration incorporates 288 clusters with DES Y3 *metacalibration* tangential shear profiles ($0.25 < z < 1.3$) and 39 high-redshift clusters with HST weak-lensing measurements ($0.6 < z < 1.7$).[^raw]
- Lensing efficiency ratios $\langle \Sigma_{\rm crit}^{-1} \rangle$ between consecutive DES Y3 tomographic source bins invert at high lens redshift (bin 1 exceeds bin 2 at $z \sim 1.1$, rising from $z \sim 0.5$; bin 2 exceeds bin 3 at $z \sim 0.9$, rising from $z \sim 0.6$), motivating the stricter requirement to use each source bin only for lenses below its median source redshift.[^raw]
- Incorporating 70 Chandra X-ray centroids into a joint SZ–optical–X-ray miscentering fit yields $\rho_{\rm SZ} = 0.90\,(>0.50)$, $\sigma_{\mathrm{SZ},0} = 0.004^{+0.001}_{-0.004}\,h^{-1}\mathrm{Mpc}$, $\sigma_{\mathrm{SZ},1} = 0.065^{+0.014}_{-0.065}\,h^{-1}\mathrm{Mpc}$, $\kappa_{\rm SPT} = 0.80^{+0.14}_{-0.12}$; $\rho_{\rm opt} = 0.81 \pm 0.03$, $\sigma_{\mathrm{opt},0} = 0.016^{+0.009}_{-0.005}\,h^{-1}\mathrm{Mpc}$, $\sigma_{\mathrm{opt},1} = 0.118 \pm 0.011\,h^{-1}\mathrm{Mpc}$; and $\rho_{\rm X} = 0.80\,(>0.50)$, $\sigma_{\mathrm{X},0} = 0.018^{+0.010}_{-0.005}\,h^{-1}\mathrm{Mpc}$, $\sigma_{\mathrm{X},1} = 0.056\,(<0.248)\,h^{-1}\mathrm{Mpc}$ (68% credible intervals, 95% for one-sided limits).[^raw]
- Sample variance in cluster abundance is smaller than Poisson shot noise at all redshifts even in the deepest SPTpol 500d field ($z > 0.25$, $\xi > 4.25$) and is neglected in the likelihood.[^raw]

## Key Equations & Formalism
- Dual selection function inside and outside the DES footprint:
  $$\Theta_{\rm sel, DES} = \Theta(\xi \ge \xi_{\rm cut}) \times \Theta(\lambda \ge \lambda_{\rm min}(z)) \times \Theta(z \ge 0.25), \qquad \Theta_{\rm sel, noDES} = \Theta(\xi \ge 5.0) \times \Theta(z \ge 0.25)$$
  where $\xi$ is the raw SPT SZ detection significance, $\lambda$ is the MCMF optical richness, and $\lambda_{\rm min}(z)$ is the redshift-dependent confirmation threshold.[^raw]
- Logarithmic halo mass relative to the pivot mass $M_0 = 3\times 10^{14}\,h^{-1}\mathrm{M}_\odot$:
  $$\mu \equiv \ln\left(\frac{M_{200c}}{3\times 10^{14}\,h^{-1}\mathrm{M}_\odot}\right)$$
  where $M_{200c}$ is the halo mass enclosed within $200\rho_{\rm crit}(z)$.[^raw]
- SZ significance–mass scaling relation and noise-bias mapping:
  $$\langle\ln\zeta\rangle = \ln A_{\rm SZ} + B_{\rm SZ}\,\mu + C_{\rm SZ}\ln\left(\frac{E(z)}{E(0.6)}\right), \qquad P(\xi \mid \zeta) = \mathcal{N}\left(\sqrt{\zeta^2 + 3},\, 1\right)$$
  where $\zeta$ is the unbiased SZ significance, $(A_{\rm SZ}, B_{\rm SZ}, C_{\rm SZ})$ parameterize normalization, mass slope, and redshift evolution, and $E(z) \equiv H(z)/H_0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | Raw SPT SZ detection significance | dimensionless |
| $\zeta$ | Unbiased (de-noised) SPT SZ detection significance | dimensionless |
| $\lambda$ | MCMF optical richness (or $\lambda_{\rm WISE}$ in mid-IR) | dimensionless |
| $\lambda_{\rm min}(z)$ | Redshift-dependent optical confirmation threshold | dimensionless |
| $M_{200c}$ | Halo mass enclosed within $200\rho_{\rm crit}(z)$ | $h^{-1}\mathrm{M}_\odot$ |
| $\mu$ | Logarithmic mass relative to $3\times 10^{14}\,h^{-1}\mathrm{M}_\odot$ | dimensionless |
| $g_{\rm t}(r)$ | Tangential reduced weak-lensing shear profile | dimensionless |
| $\langle\Sigma_{\rm crit}^{-1}\rangle$ | Mean inverse critical surface mass density (lensing efficiency) | inverse surface mass density |
| $\rho_{\rm SZ}, \rho_{\rm opt}, \rho_{\rm X}$ | Well-centered cluster fractions (SZ, optical, X-ray) | dimensionless |
| $\sigma_{\mathrm{SZ},0}, \sigma_{\mathrm{SZ},1}$ | Well-centered and miscentered SZ offset scale radii | $h^{-1}\mathrm{Mpc}$ |
| $\sigma_{\mathrm{opt},0}, \sigma_{\mathrm{opt},1}$ | Well-centered and miscentered optical offset scale radii | $h^{-1}\mathrm{Mpc}$ |
| $\kappa_{\rm SPT}$ | Scaling factor for SPT positional uncertainty | dimensionless |
| $\gamma_{\rm ECS}$ | Free SZ normalization parameter for SPTpol ECS | dimensionless |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $2500\,\mathrm{deg}^2$ millimeter-wave SZ cluster survey[^raw]
- [SPTpol](../entities/sptpol.md) — SPTpol ECS ($2800\,\mathrm{deg}^2$) and SPTpol 500d ($500\,\mathrm{deg}^2$) SZ cluster surveys[^raw]
- [DES Year 3](../entities/des-y3.md) — *metacalibration* weak-lensing shape catalog for 288 clusters at $0.25 < z < 1.3$[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — HST-39 weak-lensing imaging for 39 high-redshift clusters at $0.6 < z < 1.7$[^raw]
- [MCMF](../entities/mcmf.md) — Multicomponent Matched Filter optical confirmation and richness $\lambda$ estimation over the DES footprint[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — 70 X-ray cluster centroids used to test joint SZ–optical–X-ray miscentering[^raw]
- [WISE](../entities/wise.md), **PISCO** (`entities/pisco`, candidate), and [Spitzer/IRAC](../entities/spitzer.md) — high-redshift ($z > 1.1$) and non-DES optical/IR confirmation[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — primary $2500\,\mathrm{deg}^2$ SZ survey[^raw]
- [SPTpol](../entities/sptpol.md) — SPTpol ECS and SPTpol 500d SZ surveys[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — $3567\,\mathrm{deg}^2$ optical footprint for cluster confirmation[^raw]
- [DES Year 3](../entities/des-y3.md) — weak-lensing shape catalog and tomographic source bins[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — high-redshift weak-lensing calibration sample (HST-39)[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray centroid dataset for miscentering cross-checks[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — hierarchical Bayesian population modeling for cluster abundance[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint SZ, optical/IR richness, and weak-lensing mass calibration[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — cluster tangential shear $g_{\rm t}(r)$ and lensing efficiency $\langle\Sigma_{\rm crit}^{-1}\rangle$ modeling[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — observable–mass scaling relations and scatter covariances[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — MCMF richness $\lambda$ and redshift-dependent confirmation threshold $\lambda_{\rm min}(z)$[^raw]
- [Miscentering](../concepts/miscentering.md) — SZ–optical and SZ–optical–X-ray offset distributions[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — dual SZ + optical selection function $\Theta_{\rm sel, DES}$[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — theoretical mass-function baseline for abundance modeling[^raw]

## Limitations & Caveats
- DES Y3 tomographic source bins were originally defined and calibrated for the 3x2pt analysis rather than cluster lensing; at high lens redshifts ($z \gtrsim 0.9\text{--}1.1$), lensing efficiency ratios invert, requiring each bin to be restricted to lenses below its median source redshift.[^raw]
- The joint SZ–optical–X-ray miscentering model in Appendix B assumes independent offset distributions across wavelengths, which is unrealistic for SZ and X-ray centers that both trace the intracluster medium; consequently, baseline cluster lensing uses the more conservative SZ–optical calibration.[^raw]
- Sample variance in cluster abundance is neglected after verifying in Appendix C (assuming a circular footprint) that Poisson shot noise dominates at all redshifts even in the deepest SPTpol 500d field.[^raw]
- In SPTpol ECS, detector linearity variations under high atmospheric loading at low elevation require sampling an additional free normalization parameter $\gamma_{\rm ECS}$.[^raw]

## Key Figures
- `GTC_mock.pdf` — Parameter constraint contours from mock-data validation of the population pipeline.[^raw]
- `N_source.pdf` — Source galaxy counts across lens and tomographic source bins.[^raw]
- `clmemcont.pdf` — Cluster member contamination profile and correction.[^raw]
- `invSigmacrit_ratio.pdf` — Ratio of lensing efficiencies $\Sigma_{\rm crit}^{-1}$ between consecutive DES Y3 tomographic source bins as a function of lens redshift.[^raw]
- `lambda_min.pdf` — Redshift-dependent MCMF richness threshold $\lambda_{\rm min}(z)$ for cluster confirmation.[^raw]
- `lensingbiasscatter.pdf` — Weak-lensing mass bias and scatter calibration.[^raw]
- `map_smap.pdf` — Sky footprint map of the SPT and DES survey overlap.[^raw]
- `miscenter.pdf` — Baseline SZ–optical miscentering distribution constraints.[^raw]
- `miscenter_GTC.pdf` — Joint 68% and 95% credible contours comparing SZ–optical and SZ–optical–X-ray miscentering parameters.[^raw]
- `miscenter_sim.pdf` — Simulation-based characterization of cluster miscentering.[^raw]
- `miscenter_validation.pdf` — Validation of the miscentering model.[^raw]
- `sample_var.pdf` — Contributions of sample variance and Poisson shot noise to the total cluster abundance uncertainty in SPTpol 500d.[^raw]
- `shear_profiles.pdf` — Stacked DES Y3 tangential shear profiles $g_{\rm t}(r)$.[^raw]
- `source_bins.pdf` — Redshift distributions of the DES Y3 tomographic source bins.[^raw]

[^raw]: Bocquet, S. (2024). "SPT clusters with DES and HST weak lensing. I. Cluster lensing and Bayesian population modeling of multiwavelength cluster datasets." 2024PhRvD.110h3509B.
