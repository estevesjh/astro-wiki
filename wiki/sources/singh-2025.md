---
type: Source
title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
description: "Demonstrates approximate self-similarity in simulated and observed galaxy cluster matter profiles and introduces a Bayesian weak-lensing mass calibration method using average rescaled profiles and cluster mass posteriors for 698 SPT×DES clusters."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2025A&A...695A..49S", "2407.10961"]
bibcode: "2025A&A...695A..49S"
arxiv: "2407.10961"
doi: "10.1051/0004-6361/202451516"
year: 2025
first_author: "Singh, A."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...695A..49S"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...695A..49S"
    title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
    author: "human:singh"
    last_modified: "2025-01-01T00:00:00Z"
---

# Singh (2025): Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors

## Summary
This paper investigates the self-similarity of galaxy cluster excess surface mass density profiles $\Delta\Sigma(R)$ in hydrodynamical simulations and weak gravitational lensing (WL) observations, and exploits this regularity to develop a new Bayesian WL mass calibration method.[^raw] Rescaling individual cluster profiles by $R_\mathrm{200c}$ and the critical density $\rho_\mathrm{crit}(z)$ to form $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c}) = \Delta\Sigma(R/R_\mathrm{200c}) / (R_\mathrm{200c}\rho_\mathrm{crit})$ substantially reduces variation across cluster mass and redshift, enabling high signal-to-noise ratio (S/N) average matter profiles that are largely independent of the cluster sample's mass and redshift distribution.[^raw]

Applying this self-similarity, the authors construct a Bayesian mass calibration likelihood that uses cluster mass posteriors $P(M_\mathrm{200c} \mid \hat\zeta, \hat\lambda, z)$ to simultaneously constrain the richness–mass ($\lambda$–$M$–$z$) and thermal Sunyaev-Zel'dovich effect (tSZE) detection significance–mass ($\zeta$–$M$–$z$) scaling relations from average rescaled matter profiles.[^raw] The method is validated on mock datasets and applied to 698 SPT tSZE-selected, MCMF optically confirmed clusters ($0.25 < z < 0.94$) overlapping the Dark Energy Survey Year 3 (DES Y3) WL footprint, yielding observable-mass relation constraints consistent with cluster-by-cluster WL calibration without relying on the underlying halo mass function.[^raw]

## Key Claims & Measurements
- **Sample size and footprint:** Analyzes 698 tSZE-selected, MCMF-confirmed galaxy clusters at $0.25 < z < 0.94$ drawn from SPT-SZ ($2,500\,\mathrm{deg}^2$, $\hat\zeta > 4.5$), SPTpol ECS ($2,770\,\mathrm{deg}^2$, $\hat\zeta > 5$), and SPTpol-500d ($500\,\mathrm{deg}^2$, $\hat\zeta > 4.25$) overlapping the DES Y3 shape catalog ($\sim 100$ million galaxies over $4,143\,\mathrm{deg}^2$, source density $5\text{--}6\,\mathrm{arcmin}^{-2}$).[^raw]
- **Contamination control:** The redshift-dependent MCMF richness threshold $\hat\lambda_\mathrm{min}(z)$ maintains a contamination fraction of $<2\%$ across the confirmed cluster sample.[^raw]
- **Self-similarity in hydrodynamical simulations:** In *Magneticum* Box1 and IllustrisTNG300-1, rescaling matter profiles to $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ reduces the RMS/fractional variation with redshift by a factor of $\approx 6$ and with mass by a factor of $\approx 23$ (down to $\approx 1\%$ fractional variation with mass) compared to unscaled $\Delta\Sigma(R)$.[^raw]
- **Redshift trend constraints:** No statistically significant redshift evolution is found in either observable–mass relation, with richness redshift-trend parameter $-0.349 \pm 0.690$ and tSZE $\zeta$ redshift-trend parameter $0.045 \pm 1.054$ (68% credible intervals).[^raw]
- **Consistency with cluster-by-cluster and X-ray calibrations:** The simultaneous $\lambda$–$M$–$z$ and $\zeta$–$M$–$z$ constraints agree with the cluster-by-cluster SPT$\times$DES cosmological analysis of Bocquet et al. (2024) and the eFEDS X-ray extent-selected HSC WL analysis of Chiu et al. (2023), indicating that DES WL mass constraints are not significantly biased by inclusion of the halo mass function.[^raw]
- **Observable-mass relation validation:** Mock-sample tests show no significant discrepancy for the $\zeta$–mass relation, confirming the power-law form and scatter model; for the $\lambda$–mass relation, the high-redshift bin exhibits a $\sim 3\sigma$ tension that may indicate redshift dependence in the intrinsic scatter.[^raw]
- **High-S/N stacked matter profile:** Combining all 698 SPT+MCMF clusters yields an average rescaled matter profile extending to $6\,R/R_\mathrm{200c}$ that deviates from zero at $\mathrm{S/N} \sim 36$ and agrees with $\Lambda$CDM hydrodynamical simulations within current uncertainties.[^raw]

## Key Equations & Formalism
- **Reduced shear and ensemble ellipticity estimator:**
  $$g = \frac{\gamma}{1 - \kappa}, \qquad \langle g \rangle = \langle R_\gamma \rangle^{-1} \langle e \rangle$$
  where $\gamma$ is the weak-lensing shear, $\kappa$ is the convergence, $e$ is the measured source ellipticity, and $R_\gamma$ is the shear response.[^raw]
- **Excess surface mass density and observed reduced-shear estimator:**
  $$\Delta\Sigma(R) = \Sigma_\mathrm{crit}\,\gamma_\mathrm{t}(R) = \langle \Sigma(<R) \rangle - \Sigma(R), \qquad \Delta\Sigma_\mathrm{reduced}(R) = \Sigma_\mathrm{crit}\,g_\mathrm{t}(R)$$
  where $\gamma_\mathrm{t}(R)$ and $g_\mathrm{t}(R)$ are the tangential shear and tangential reduced shear at projected radius $R$, and $\Sigma(R)$ is the projected surface mass density.[^raw]
- **Critical surface mass density and average lensing efficiency:**
  $$\Sigma_\mathrm{crit}(z_\mathrm{s}, z_\mathrm{l}) = \frac{c^2}{4\pi G}\frac{D_\mathrm{s}}{D_\mathrm{l} D_\mathrm{ls}}, \qquad \Sigma_\mathrm{crit}^{-1}(z_\mathrm{l}) = \int \mathrm{d}z_\mathrm{s}\, P(z_\mathrm{s})\,\Sigma_\mathrm{crit}^{-1}(z_\mathrm{s}, z_\mathrm{l})$$
  where $z_\mathrm{s}$ and $z_\mathrm{l}$ are source and lens redshifts, $D_\mathrm{s}, D_\mathrm{l}, D_\mathrm{ls}$ are angular diameter distances, $P(z_\mathrm{s})$ is the source redshift distribution, and $\Sigma_\mathrm{crit}^{-1} = 0$ for $z_\mathrm{s} \leq z_\mathrm{l}$.[^raw]
- **Rescaled self-similar matter profile:**
  $$\widetilde{\Delta\Sigma}\left(\frac{R}{R_\mathrm{200c}}\right) = \frac{\Delta\Sigma(R/R_\mathrm{200c})}{R_\mathrm{200c}\,\rho_\mathrm{crit}(z)}$$
  where $R_\mathrm{200c}$ is the cluster radius enclosing $200\,\rho_\mathrm{crit}(z)$ and $\rho_\mathrm{crit}(z)$ is the critical density of the Universe at the cluster redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Excess surface mass density (cluster matter profile) | $M_\odot\,\mathrm{pc}^{-2}$ / physical or comoving per fiducial $\Omega_\mathrm{m}=0.3, h=0.7$ |
| $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ | Rescaled excess surface mass density, $\Delta\Sigma / (R_\mathrm{200c}\rho_\mathrm{crit})$ | dimensionless |
| $M_\mathrm{200c}$ | Spherical overdensity mass within $200\,\rho_\mathrm{crit}(z)$ | $M_\odot$ or $h^{-1}M_\odot$ |
| $R_\mathrm{200c}$ | Cluster radius enclosing $200\,\rho_\mathrm{crit}(z)$ | $\mathrm{Mpc}$ or $h^{-1}\mathrm{Mpc}$ |
| $\rho_\mathrm{crit}(z)$ | Critical density of the Universe at redshift $z$ | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\Sigma_\mathrm{crit}(z_\mathrm{s}, z_\mathrm{l})$ | Critical surface mass density for lensing | $M_\odot\,\mathrm{pc}^{-2}$ |
| $g, \gamma, \kappa$ | Reduced shear, shear, and convergence | dimensionless |
| $R_\gamma$ | Metacalibration shear response | dimensionless |
| $\hat\zeta$ | Observed tSZE detection significance | dimensionless |
| $\hat\lambda$ | Observed MCMF optical richness | dimensionless |
| $\hat\lambda_\mathrm{min}(z)$ | Redshift-dependent MCMF richness selection threshold | dimensionless |
| $P(M_\mathrm{200c} \mid \hat\zeta, \hat\lambda, z)$ | Individual cluster mass posterior given tSZE and optical observables | $M_\odot^{-1}$ |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Shape catalog (\textsc{Metacalibration}, $r,i,z$ bands, $\sim 100$M galaxies over $4,143\,\mathrm{deg}^2$) and SOMPZ tomographic source redshift distributions (bins 2–4) with DNF photo-$z$ for cluster member contamination.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — $2,500\,\mathrm{deg}^2$ mm-wave cluster catalog ($\hat\zeta > 4.5$) combined with [SPTpol](../entities/sptpol.md) ECS and SPTpol-500d.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter optical confirmation tool providing $\hat\lambda$, redshifts, and $<2\%$ contamination selection.[^raw]
- [Magneticum](../entities/magneticum.md) — Box1 ($896\,h^{-1}\mathrm{Mpc}$, $2\times 1526^3$ particles, WMAP7 cosmology) used at $z_\mathrm{snap} = 0.01, 0.25, 0.47, 0.78, 0.96$ for self-similarity and hydrodynamical profile modeling.[^raw]
- [IllustrisTNG300-1](../entities/illustristng.md) — $205\,h^{-1}\mathrm{Mpc}$ box ($2\times 2500^3$ resolution elements, Planck2015 cosmology) used at $z_\mathrm{snap} \in \{0.01, 0.24, 0.42, 0.64, 0.95\}$ for halos with $M_\mathrm{200c} > 3\times 10^{13}\,h^{-1}M_\odot$.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical imaging survey providing weak-lensing data via DECam at the Blanco 4m telescope.
- [DES Year 3](../entities/des-y3.md) — Weak-lensing shear catalog and SOMPZ/DNF photometric redshift dataset.
- [SPT-SZ](../entities/spt-sz.md) — $2,500\,\mathrm{deg}^2$ tSZE cluster survey component of the SPT sample.
- [SPTpol](../entities/sptpol.md) — SPTpol ECS ($2,770\,\mathrm{deg}^2$) and SPTpol-500d ($500\,\mathrm{deg}^2$) tSZE cluster surveys.
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamical simulation suite (Box1) for cluster matter profiles.
- [IllustrisTNG](../entities/illustristng.md) — Cosmological hydrodynamical simulation suite (TNG300-1).
- [Planck](../entities/planck.md) — Source of the Planck2015 $\Lambda$CDM cosmology used in IllustrisTNG300-1 and earlier CMB cluster cosmology comparisons.

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Primary observable $\Delta\Sigma(R)$ and its rescaled counterpart $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Simultaneous calibration and posterior-based validation of $\lambda$–$M$–$z$ and $\zeta$–$M$–$z$ scaling relations.
- [Cluster Richness](../concepts/cluster-richness.md) — MCMF optical richness $\hat\lambda$ used for cluster confirmation, contamination control, and mass posteriors.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint tSZE ($\zeta$) and optical ($\lambda$) observable-mass calibration using DES weak lensing.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological context for abundance-independent WL mass calibration and consistency checks with SPT$\times$DES cosmology.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Explicitly excluded from the rescaled-profile mass calibration likelihood, allowing a test of HMF-induced bias in joint cluster-abundance analyses.

## Limitations & Caveats
- The redshift range is restricted to $0.25 < z < 0.94$ ($z < 0.95$): below $z = 0.25$, SPT matched filtering removes large angular scales overlapping the cluster tSZE signal; above $z = 0.95$, DES WL depth and systematics limit lensing measurements.[^raw]
- The hydrodynamical model average rescaled profile $\widetilde{\Delta\Sigma}(R/R_\mathrm{200c})$ accounts for small residual redshift trends while assuming perfect self-similarity with mass.[^raw]
- While the $\zeta$–mass power-law form and scatter pass mock validation, the $\lambda$–mass relation shows a $\sim 3\sigma$ tension in the high-redshift bin, suggesting a possible redshift dependence in its intrinsic scatter not captured by the baseline constant-scatter model.[^raw]
- The analysis fixes a flat $\Lambda$CDM background cosmology ($\Omega_\mathrm{m} = 0.3, h = 0.7$) for distance and critical-density conversions.[^raw]

## Key Figures
- `Pz_redshift.pdf` — DES Y3 lensing source redshift distributions $P(z_\mathrm{s})$ for tomographic bins 2 through 4 with $2\sigma$ uncertainty bands.[^raw]
- `fs_ds_redshift_mass_version1.pdf` — Fractional variation of cluster matter profiles across redshift and mass bins comparing unscaled and rescaled profiles.[^raw]
- `TNG_Mag_redshift_0.42_0.47.pdf` — Comparison of IllustrisTNG300-1 ($z=0.42$) and Magneticum ($z=0.47$) cluster matter profiles.[^raw]
- `TNG_Mag_redshift_0.64_0.78.pdf` — Comparison of IllustrisTNG300-1 ($z=0.64$) and Magneticum ($z=0.78$) cluster matter profiles.[^raw]
- `cmc_all_tomo_bins_1.pdf` — Cluster member contamination across DES Y3 tomographic source bins.[^raw]
- `SPT_stacked_mass_Sebastian_posterior.pdf` — Stacked rescaled matter profiles binned by mass using cluster mass posteriors.[^raw]
- `SPT_stacked_mass_Sebastian_posterior_non_rescaled.pdf` — Unscaled stacked matter profiles $\Delta\Sigma(R)$ binned by mass using cluster mass posteriors.[^raw]
- `SPT_stacked_redshift_Sebastian_posterior.pdf` — Stacked rescaled matter profiles binned by redshift using cluster mass posteriors.[^raw]
- `SPT_stacked_redshift_Sebastian_posterior_non_rescaled.pdf` — Unscaled stacked matter profiles $\Delta\Sigma(R)$ binned by redshift using cluster mass posteriors.[^raw]
- `SPT_profile_validation.pdf` — Validation of the SPT average rescaled cluster matter profile.[^raw]
- `bins_robustness_SPT.pdf` — Robustness of SPT observable-mass calibration across binning choices.[^raw]
- `SPT_analysis_Adi_Sebastian_comp.pdf` — Comparison of observable-mass constraints with the cluster-by-cluster SPT$\times$DES analysis of Bocquet et al. (2024).[^raw]
- `Chiu_Adi_comparison_lam_mass.pdf` — Best-fit $\lambda$–mass relation at pivot mass and redshift compared to Chiu et al. (2023).[^raw]
- `Chiu_Adi_comparison_lam_redshift.pdf` — Best-fit $\lambda$–redshift relation at pivot mass and redshift compared to Chiu et al. (2023).[^raw]

[^raw]: Singh, A. (2025). "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors." 2025A&A...695A..49S.
