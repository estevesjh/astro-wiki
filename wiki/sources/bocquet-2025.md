---
type: Source
title: "Multiprobe cosmology from the abundance of SPT clusters and DES galaxy clustering and weak lensing"
description: "Joint cosmological analysis combining 1,005 SZ-selected SPT galaxy clusters (with DES Y3 and HST weak-lensing mass calibration) and DES Y3 3x2pt galaxy clustering and weak lensing, accounting for shared lensing systematics via normalizing-flow importance sampling."
tags: ["cluster-cosmology", "3x2pt", "multi-probe", "author-selection"]
author_selection: true
aliases: ["Bocquet2025", "2025PhRvD.111f3533B", "2412.07765"]
bibcode: "2025PhRvD.111f3533B"
arxiv: "2412.07765"
doi: "10.1103/PhysRevD.111.063533"
year: 2025
first_author: "Bocquet, S."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.111f3533B"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.111f3533B"
    title: "Multiprobe cosmology from the abundance of SPT clusters and DES galaxy clustering and weak lensing"
    author: "human:bocquet"
    last_modified: "2025-01-01T00:00:00Z"
---

# Bocquet (2025): Multiprobe cosmology from the abundance of SPT clusters and DES galaxy clustering and weak lensing

## Summary
Bocquet et al. (2025) present a joint multiprobe cosmological analysis combining the abundance of galaxy clusters selected via the thermal Sunyaev-Zel'dovich (SZ) effect in South Pole Telescope (SPT) surveys with the three two-point correlation functions ($3\times 2\mathrm{pt}$) of galaxy positions and weak gravitational lensing from the Dark Energy Survey Year 3 (DES Y3).[^raw] The SPT sample comprises 1,005 confirmed clusters ($0.25 < z < 1.78$) across nearly $5,200~\mathrm{deg}^2$ ($3,567~\mathrm{deg}^2$ shared with DES), with weak-lensing mass calibration from 688 clusters in DES Y3 ($z < 0.95$) and 39 clusters in *Hubble* Space Telescope (HST) data ($0.6 < z < 1.7$).[^raw] The DES Y3 $3\times 2\mathrm{pt}$ dataset spans nearly $5,000~\mathrm{deg}^2$, combining cosmic shear ($\xi_\pm$) from 100 million source galaxies, galaxy clustering ($w$) from 10.7 million *MagLim* lens galaxies, and galaxy-galaxy lensing ($\gamma_{\rm t}$), supplemented by small-scale shear ratios.[^raw]

Because the two probes exhibit nearly orthogonal degeneracy directions in the $\Omega_{\rm m}$--$\sigma_8$ plane ($\sigma_8 \propto \Omega_{\rm m}^{-0.25}$ for SPT cluster abundance versus $\sigma_8 \propto \Omega_{\rm m}^{-0.50}$ for DES $3\times 2\mathrm{pt}$), combining them breaks individual parameter degeneracies and tightens cosmological constraints.[^raw] The authors demonstrate that the cosmological cross-covariance between the large-scale $3\times 2\mathrm{pt}$ correlation functions and the small-scale ($r < 3.2/(1+z)~h^{-1}\mathrm{Mpc}$) 1-halo cluster lensing profiles is negligible, while explicitly accounting for shared systematic uncertainties in the DES Y3 *metacalibration* shear and photometric redshift calibrations.[^raw] To combine the high-dimensional posteriors robustly, they train normalizing flows (`flowjax`) and perform importance sampling across the joint parameter space.[^raw]

## Key Claims & Measurements
- **Flat $\Lambda$CDM (SPT clusters + DES $3\times 2\mathrm{pt}$):** Marginalizing over remaining $\Lambda$CDM parameters (including $\sum m_\nu$) and 52 astrophysical modeling parameters yields $\Omega_{\rm m} = 0.300 \pm 0.017$ (a $47\%$ tightening on $\Omega_{\rm m}$), $\sigma_8 = 0.797 \pm 0.026$, $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5} = 0.796 \pm 0.013$ ($1.6\%$ precision), $\sigma_8(\Omega_{\rm m}/0.3)^{0.25} = 0.796 \pm 0.017$, and $h = 0.73 \pm 0.07$.[^raw]
- **Comparison with *Planck* primary CMB ($\Lambda$CDM):** The 95\% credibility region in the $\Omega_{\rm m}$--$\sigma_8$ plane from SPT + DES $3\times 2\mathrm{pt}$ is only $15\%$ wider than *Planck* 2018 (TT,TE,EE+lowE), with a probability to exceed (PTE) of $0.22$ ($1.2\sigma$) in 2D and $S_8$ lower than *Planck* at $1.6\sigma$.[^raw]
- **Individual probe constraints ($\Lambda$CDM):** SPT clusters alone give $\Omega_{\rm m} = 0.286 \pm 0.032$, $\sigma_8 = 0.817 \pm 0.026$, $S_8 = 0.795 \pm 0.029$; DES Y3 $3\times 2\mathrm{pt}$ alone gives $\Omega_{\rm m} = 0.339^{+0.032}_{-0.031}$, $\sigma_8 = 0.733^{+0.039}_{-0.049}$, $S_8 = 0.776 \pm 0.017$ (mutual 2D PTE $= 0.25$, $1.1\sigma$).[^raw]
- **Neutrino mass ($\Lambda$CDM + *Planck*):** Combining SPT clusters, DES $3\times 2\mathrm{pt}$, and *Planck* gives $\Omega_{\rm m} = 0.314 \pm 0.009$, $\sigma_8 = 0.791 \pm 0.013$, $S_8 = 0.809 \pm 0.009$, $h = 0.674 \pm 0.007$, and a mild preference for nonzero neutrino mass with $\sum m_\nu = 0.14^{+0.02}_{-0.07}~\mathrm{eV}$ ($95\%$ upper limit $\sum m_\nu < 0.25~\mathrm{eV}$).[^raw]
- **Flat $w$CDM:** SPT clusters + DES $3\times 2\mathrm{pt}$ yield $w = -1.15^{+0.23}_{-0.17}$, $\Omega_{\rm m} = 0.294 \pm 0.021$, $\sigma_8 = 0.793 \pm 0.023$, $S_8 = 0.784 \pm 0.019$; adding *Planck* gives $w = -1.20^{+0.15}_{-0.09}$ ($1.7\sigma$ from $w = -1$), $\Omega_{\rm m} = 0.284 \pm 0.018$, $\sigma_8 = 0.811 \pm 0.020$, $S_8 = 0.787 \pm 0.016$, and $\sum m_\nu < 0.50~\mathrm{eV}$ ($0.25^{+0.07}_{-0.19}~\mathrm{eV}$).[^raw]
- **Shared lensing systematics:** The shared DES Y3 source photo-$z$ calibration introduces an anti-correlation $\rho(b_{\rm WL}, \Delta z_{\rm s}^4) = -0.81$ between the cluster lensing mass bias $b_{\rm WL}$ and the mean redshift shift of the fourth tomographic source bin $\Delta z_{\rm s}^4$, though neglecting this correlation has negligible impact on the recovered cosmological constraints.[^raw]

## Key Equations & Formalism
- **DES Y3 $3\times 2\mathrm{pt}$ Gaussian likelihood:**
  $$\ln \mathcal{L}(\bm{d} \mid \vec{p}, \mathrm{M}) = -\frac{1}{2}\Bigl[\bm{d} - \bm{t}_{\mathrm{M}}(\vec{p})\Bigr]^{\mathrm{T}} \bm{\mathrm{C}}^{-1} \Bigl[\bm{d} - \bm{t}_{\mathrm{M}}(\vec{p})\Bigr] + \mathrm{const.}$$
  where $\bm{d}$ is the 471-point $3\times 2\mathrm{pt}$ + shear-ratio data vector, $\bm{t}_{\mathrm{M}}(\vec{p})$ is the theory prediction (using `halofit` and the TATT intrinsic alignment model) for parameters $\vec{p}$ (including 29 nuisance parameters), and $\bm{\mathrm{C}}$ is the analytic halo-model covariance matrix.[^raw]
- **SPT cluster abundance and weak-lensing mass-calibration likelihood:**
  $$\ln\mathcal{L}_{\rm cl}(\vec{p}) = \ln\mathrm{Poisson}\left(\{\xi_i, \lambda_i, z_i\} \;\Bigg|\; \frac{d^3 N(\vec{p})}{d\xi\,d\lambda\,dz}\right) + \sum_{i=1}^{N_{\rm cl}} \ln P\big(\lambda_i, \vec{g}_{{\rm t}, i} \;\big|\; \lambda_i > \lambda_{\rm min}(z_i),\, \xi_i, z_i, \vec{p}\big)$$
  where $\xi_i$ is the SZ detection significance, $\lambda_i$ is the optical richness above the purity threshold $\lambda_{\rm min}(z_i)$, $z_i$ is redshift, and $\vec{g}_{{\rm t}, i}$ is the radial tangential shear profile calibrated via the $M_{\rm WL}$--$M_{\rm halo}$ relation.[^raw]
- **$S_8$ parameter definition:**
  $$S_8 \equiv \sigma_8\left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the amplitude of linear matter fluctuations on $8~h^{-1}\mathrm{Mpc}$ scales and $\Omega_{\rm m}$ is the total matter density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8~h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $S_8$ | Lensing-optimized clustering amplitude, $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $h$ | Dimensionless Hubble parameter, $H_0 / (100~\mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $w$ | Constant dark energy equation-of-state parameter | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | eV |
| $\xi$ | SPT SZ cluster detection significance | dimensionless |
| $\lambda$ | Optical richness from MCMF cluster confirmation | dimensionless |
| $\lambda_{\rm min}(z)$ | Redshift-dependent richness threshold for $>98\%$ purity | dimensionless |
| $\vec{g}_{\rm t}$ | Cluster weak-lensing tangential shear profile | dimensionless |
| $b_{\rm WL}$ | Cluster weak-lensing mass-to-halo-mass bias parameter | dimensionless |
| $\Delta z_{\rm s}^b$ | Mean redshift bias of DES Y3 tomographic source bin $b \in \{1,2,3,4\}$ | dimensionless |
| $\xi_\pm^{ij}(\theta)$, $w^i(\theta)$, $\gamma_{\rm t}^{ij}(\theta)$ | Cosmic shear, galaxy clustering, and galaxy-galaxy lensing two-point functions | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — $3\times 2\mathrm{pt}$ data (100M *metacalibration* source galaxies, 10.7M *MagLim* lens galaxies) and weak-lensing shear profiles for 688 SPT clusters at $z < 0.95$.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) & [SPTpol](../entities/sptpol.md) — SPT-SZ ($2,500~\mathrm{deg}^2$), SPTpol ECS ($2,800~\mathrm{deg}^2$), and SPTpol 500d ($500~\mathrm{deg}^2$) SZ cluster catalogs yielding 1,005 confirmed clusters.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-redshift ($0.6 < z < 1.7$) weak-lensing mass calibration for 39 SPT clusters.[^raw]
- [Planck Collaboration](../entities/planck.md) — *Planck* 2018 primary CMB anisotropies (TT,TE,EE+lowE) combined in joint $\Lambda$CDM, $\sum m_\nu$, and $w$CDM runs.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical imaging survey providing lensing and clustering data.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the $3\times 2\mathrm{pt}$ data vector and cluster weak-lensing shapes.[^raw]
- [DES Year 1](../entities/des-y1.md) — Earlier multiprobe $6\times 2\mathrm{pt}+N$ optical cluster analysis contrasted in the introduction and summary.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter-wave CMB survey providing SZ-selected clusters.[^raw]
- [SPTpol](../entities/sptpol.md) — Polarization-sensitive SPT survey contributing SPTpol 500d and ECS clusters.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based weak-lensing follow-up for high-$z$ clusters.[^raw]
- [Planck Collaboration](../entities/planck.md) — Primary CMB anisotropy constraints and comparison baseline.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used in the complementary DES Y1 multiprobe analysis.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced for external BAO constraints in $w_0w_a$CDM outlook.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation optical survey for future multiprobe analyses.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological inference from the abundance of 1,005 SZ-selected clusters.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used in MCMF cluster confirmation and purity thresholding.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function linking halo abundance to cosmological parameters.[^raw]
- [Halo Model](../concepts/halo-model.md) — Analytic halo-model covariance for $3\times 2\mathrm{pt}$ and 1-halo restriction for cluster lensing.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Observable--mass scaling relations ($\zeta$--mass, $\lambda$--mass, $M_{\rm WL}$--$M_{\rm halo}$) in the hierarchical likelihood.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint SZ cluster abundance calibrated with DES Y3 and HST weak lensing.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Late-time $S_8 = 0.796 \pm 0.013$ measurement compared to *Planck* ($1.6\sigma$ lower).[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Small-scale tangential shear profiles $\vec{g}_{\rm t}$ used for cluster mass calibration.[^raw]

## Limitations & Caveats
- The joint analysis does not explore a time-varying dark energy equation of state ($w_0w_a$CDM) because the SPT Collaboration has not yet published a $w_0w_a$CDM cluster analysis.[^raw]
- Although shared lensing systematics ($\rho = -0.81$ between $b_{\rm WL}$ and $\Delta z_{\rm s}^4$) and cosmological cross-covariances are negligible at current statistical precision, future deeper surveys (SPT-3G, ACT, Simons Observatory, CMB-S4, DES Y6, *Euclid*, Rubin/LSST) probing lower halo masses will require full joint covariance modeling.[^raw]
- Normalizing-flow posterior reconstruction accurately reproduces well-constrained parameters ($\Omega_{\rm m}$, $\sigma_8$, and nuisance parameters) but is more challenging for weakly constrained parameters.[^raw]

## Key Figures
- `corr_GTC.pdf` (and `corr_GTC_sans.pdf`) — Impact of the shared DES Y3 source photo-$z$ correlation ($\rho = -0.81$ between $b_{\rm WL}$ and $\Delta z_{\rm s}^4$) on $\Omega_{\rm m}$ and $\sigma_8$ constraints.[^raw]
- `GSC_NF.pdf` (and `GSC_NF_sans.pdf`) — Comparison of original SPT and DES $\Lambda$CDM chains, normalizing-flow posteriors, and fiducial vs. inverse importance-sampling joint constraints.[^raw]
- `Omegam-S8_thiswork.pdf` / `Omegam-S8_ext.pdf` (and `sans_Omegam-S8_thiswork.pdf`, `sans_Omegam-S8_ext.pdf`) — Credibility contours in the $\Omega_{\rm m}$--$S_8$ plane for this work and combined with external datasets.[^raw]
- `Omegam-sigma8_equal_thiswork.pdf` / `Omegam-sigma8_equal_ext.pdf` (and `sans_Omegam-sigma8_equal_ext.pdf`) — Credibility contours in the $\Omega_{\rm m}$--$\sigma_8$ plane.[^raw]
- `neutrinomass.pdf` / `neutrinomass_2d.pdf` (and `neutrinomass_sans.pdf`, `neutrinomass_2d_sans.pdf`) — Constraints on the sum of neutrino masses $\sum m_\nu$.[^raw]

[^raw]: Bocquet, S. (2025). "Multiprobe cosmology from the abundance of SPT clusters and DES galaxy clustering and weak lensing." 2025PhRvD.111f3533B.
