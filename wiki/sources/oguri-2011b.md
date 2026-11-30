---
type: Source
title: "Combining cluster observables and stacked weak lensing to probe dark energy: Self-calibration of systematic uncertainties"
description: "Develops a Fourier-space joint framework combining cluster number counts, cluster clustering, and stacked weak lensing from a single background source galaxy population to self-calibrate source redshift uncertainties and cluster mass-observable relations for dark energy and primordial non-Gaussianity constraints."
tags: ["cluster-cosmology", "weak-lensing", "self-calibration", "author-selection"]
author_selection: true
aliases: ["2011PhRvD..83b3008O", "1010.0744"]
bibcode: "2011PhRvD..83b3008O"
arxiv: "1010.0744"
doi: "10.48550/arXiv.1010.0744"
year: 2011
first_author: "Oguri, Masamune"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011PhRvD..83b3008O"
sources:
  - id: "raw"
    resource: "../../raw/2011PhRvD..83b3008O"
    title: "Combining cluster observables and stacked weak lensing to probe dark energy: Self-calibration of systematic uncertainties"
    author: "human:oguri"
    last_modified: "2011-01-01T00:00:00Z"
---

# Oguri (2011): Combining cluster observables and stacked weak lensing to probe dark energy: Self-calibration of systematic uncertainties

## Summary

Oguri & Takada (2011) present a joint cosmological analysis framework that combines galaxy cluster observables (number counts and cluster-cluster power spectra) with stacked weak lensing measurements (cluster-shear cross-correlations) from wide-field optical imaging surveys.[^raw] A central challenge in cluster cosmology is calibrating the mass-observable scaling relation, while weak lensing tomography suffers from stringent photometric redshift calibration requirements for background source galaxies.[^raw] By using a *single* population of background source galaxies located behind all clusters in the catalog ($z_s > z_{s,{\rm min}}$), the source redshift dependence enters all cluster redshift slices solely through a single global factor, $\langle \chi(z_s)^{-1} \rangle$, enabling the relative amplitudes of stacked lensing signals across cluster redshift slices to self-calibrate the mean source redshift while small-scale stacked lensing directly calibrates the mean cluster mass in each redshift and mass bin.[^raw]

To evaluate cosmological forecasts efficiently, the authors formulate all cluster and lensing observables and their covariances in Fourier space using the halo model, decomposing the cluster-shear power spectrum $C^{{\rm h}\kappa}_{i(b)}(\ell)$ into 1-halo and 2-halo terms.[^raw] They further derive an exact analytic Fourier-space expression for the effect of cluster off-centering on the azimuthally averaged convergence profile, showing that an angular offset $\theta_{\rm off}$ multiplies the halo convergence profile $\tilde{\kappa}_M(\ell)$ by the zeroth-order Bessel function $J_0(\ell\theta_{\rm off})$.[^raw] Using Fisher matrix forecasts for upcoming wide-field surveys covering more than a few thousand square degrees (such as Subaru HSC, DES, and LSST), they demonstrate that adding stacked weak lensing improves marginalized cosmological parameter errors by up to a factor of $\sim 2$ and boosts the dark energy figure of merit (FoM) by a factor of $\sim 4$ without requiring external priors on systematic nuisance parameters.[^raw]

## Key Claims & Measurements

- **Dark energy figure of merit (FoM) improvement:** Adding stacked weak lensing signals to cluster number counts and cluster clustering improves the dark energy FoM by a factor of $\sim 4$ and reduces marginalized errors on individual cosmological parameters by up to a factor of $\sim 2$, without assuming priors on nuisance parameters modeling systematic uncertainties.[^raw]
- **Self-calibration of source redshift uncertainty:** Using a single background source galaxy population ($z_s > z_{s,{\rm min}}$) allows the mean source redshift $z_m$ to be self-calibrated to an accuracy of $\sigma(z_m) \sim 0.1$ in redshift.[^raw]
- **Self-calibration of cluster mass bias:** Stacked lensing self-calibrates the mean cluster mass in each redshift and mass bin to an accuracy of $\sigma(\ln M_{\rm bias}) \sim 0.05\text{--}0.1$ (5--10%).[^raw]
- **Primordial non-Gaussianity constraint:** Clustering of massive clusters in the joint experiment constrains the primordial non-Gaussianity parameter to $\sigma(f_{\rm NL}) \lesssim 10$.[^raw]
- **Fiducial cosmological model:** The forecasts adopt a flat $\Lambda$CDM cosmology from 7-year WMAP observations with $\Omega_M = 0.266$, $\Omega_b = 0.04479$, $\Omega_{\rm DE} = 0.734$, $w_0 = -1$, $w_a = 0$, $h = 0.710$, $n_s = 0.963$, and $\sigma_8 = 0.801$, with a conservative maximum multipole $\ell_{\rm max} = 10^4$ to mitigate central-galaxy, non-weak-shear, and magnification-bias systematics.[^raw]

## Key Equations & Formalism

- **Stacked tangential shear profile for a single background source population:**
  $$\langle\gamma_+\rangle(\theta; z_l) = 4\pi G (1+z_l)^{-1}\chi_l \left[1 - \chi_l \left\langle \frac{1}{\chi(z_s)} \right\rangle \right] \langle\Delta\Sigma(\chi_l\theta, z_l)\rangle$$
  where $\chi_l \equiv \chi(z_l)$ is the comoving angular diameter distance to the cluster lens at redshift $z_l$, $\langle\Delta\Sigma(\chi_l\theta, z_l)\rangle$ is the average excess surface mass density profile around clusters at $z_l$, and $\langle\chi(z_s)^{-1}\rangle$ is the inverse comoving distance averaged over the normalized source redshift distribution $dp/dz_s$ above $z_{s,{\rm min}}$.[^raw]

- **Source-averaged inverse comoving distance:**
  $$\left\langle\frac{1}{\chi(z_s)}\right\rangle \equiv \left[\int_{z_{s,{\rm min}}}^{\infty}\!dz_s~\frac{dp}{dz_s} \frac{1}{\chi(z_s)}\right]\left[\int_{z_{s,{\rm min}}}^{\infty}\!dz_s~\frac{dp}{dz_s}\right]^{-1}$$
  where $z_{s,{\rm min}}$ is the minimum redshift defining the single background source sample.[^raw]

- **Dark energy equation of state and linear growth equation:**
  $$H^2(a) = H_0^2\left[\Omega_M a^{-3} + \Omega_{\rm DE} a^{-3(1+w_0+w_a)} e^{-3w_a(1-a)}\right]$$
  $$\frac{d^2G}{d\ln a^2} + \left[\frac{5}{2} - \frac{3}{2}w(a)\Omega_{\rm DE}(a)\right]\frac{dG}{d\ln a} + \frac{3}{2}\left[1-w(a)\right]\Omega_{\rm DE}(a)G = 0$$
  where $w(a) = w_0 + (1-a)w_a$ and $G(a) \equiv D(a)/a$ is the normalized linear growth factor with $G(a)=1$ and $dG/d\ln a = 0$ at $a \ll 1$.[^raw]

- **Fourier-space off-centered halo convergence profile:**
  $$\tilde{\kappa}_{M,{\rm off}}(\ell) = \tilde{\kappa}_M(\ell) J_0(\ell\theta_{\rm off})$$
  where $\theta_{\rm off} = |\bmf{\theta}_0|$ is the angular offset from the true cluster center, $\tilde{\kappa}_M(\ell)$ is the centered halo convergence Fourier transform, and $J_0$ is the zeroth-order Bessel function; the corresponding real-space tangential shear is $\gamma_+(\theta) = \int \frac{\ell\,d\ell}{2\pi}\tilde{\kappa}_{M,{\rm off}}(\ell)J_2(\ell\theta)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\langle\gamma_+\rangle(\theta; z_l)$ | Stacked tangential shear profile around clusters at $z_l$ | dimensionless |
| $\Delta\Sigma(\chi_l\theta, z_l)$ | Excess surface mass density profile | $M_\odot\,{\rm pc}^{-2}$ (or $c=1$ natural units) |
| $\chi(z)$ | Comoving angular diameter distance | ${\rm Mpc}$ ($c=1$) |
| $z_m$ | Mean redshift of the background source galaxy distribution | dimensionless |
| $M$ | Halo mass | $h^{-1}M_\odot$ |
| $M_{\rm obs}$ | Cluster mass observable | observable units / $h^{-1}M_\odot$ |
| $M_{\rm bias}$ | Halo mass bias parameter | dimensionless |
| $\sigma_{\ln M}$ | Logarithmic scatter in the mass-observable relation | dimensionless |
| $dn/dM$ | Halo mass function | $h^3\,{\rm Mpc}^{-3}\,(h^{-1}M_\odot)^{-1}$ |
| $b_h(M)$ | Linear halo bias | dimensionless |
| $C^{\rm hh}_{i(bb')}(\ell)$ | Cluster-cluster angular power spectrum in redshift bin $i$ | dimensionless |
| $C^{{\rm h}\kappa}_{i(b)}(\ell)$ | Cluster-shear cross-power spectrum (1-halo + 2-halo) | dimensionless |
| $\tilde{\kappa}_{M,{\rm off}}(\ell)$ | Fourier-space halo convergence profile with centering offset | dimensionless |
| $\theta_{\rm off}$ | Cluster centering offset angle | arcmin / rad |
| $f_{\rm NL}$ | Primordial non-Gaussianity amplitude parameter | dimensionless |

## Data, Mocks & Tools Used

- Analytical halo-model and Fisher matrix forecasting framework evaluated against a fiducial 7-year [WMAP](../entities/wmap.md) flat $\Lambda$CDM cosmology, motivated by upcoming wide-field optical and SZ surveys including [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [Dark Energy Survey (DES)](../entities/des.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md), **South Pole Telescope (SPT)** (`entities/spt`, candidate), and [Planck Collaboration / CMB](../entities/planck.md).[^raw]

## Entities Mentioned

- [Dark Energy Task Force (DETF)](../entities/detf.md) — source of the dark energy figure of merit (FoM) benchmark and cluster cosmology context.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — upcoming wide-field optical imaging survey overlapping with SPT.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming wide-field optical imaging survey (referred to as Large Synoptic Survey Telescope, LSST).[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — all-sky SZ/CMB survey complementary to optical cluster surveys.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Subaru wide-field optical imaging survey overlapping with ACT.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ survey overlapping with HSC.[^raw]
- **South Pole Telescope (SPT)** (`entities/spt`, candidate) — SZ survey overlapping with DES.[^raw]
- [WMAP](../entities/wmap.md) — 7-year CMB observations providing the fiducial cosmological parameters.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — joint constraints on dark energy ($w_0, w_a$) and primordial non-Gaussianity ($f_{\rm NL}$) from cluster abundance, clustering, and lensing.[^raw]
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — stacked tangential shear $\langle\gamma_+\rangle(\theta; z_l)$ probing cluster mass profiles at small scales and halo-matter cross-correlations at large scales.[^raw]
- [Mass-Observable / Richness-Mass Scaling Relation](../concepts/mass-richness-relation.md) — self-calibrated via small-scale stacked weak lensing (1-halo term) and cluster clustering.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — modeled analytically in Fourier space via $\tilde{\kappa}_{M,{\rm off}}(\ell) = \tilde{\kappa}_M(\ell)J_0(\ell\theta_{\rm off})$ and marginalized in Fisher forecasts.[^raw]
- [Halo Model](../concepts/halo-model.md) — used to compute 1-halo and 2-halo terms of $C^{{\rm h}\kappa}(\ell)$ and power spectrum covariances in Fourier space.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — $dn/dM$ entering cluster number counts $n_{i(b)}$ and cluster-lensing predictions.[^raw]
- [Cluster Optical Richness](../concepts/cluster-richness.md) — discussed as a primary optical cluster mass observable alongside X-ray and SZ observables.[^raw]
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — discussed as a future extension combining optical imaging with overlapping SZ power spectra (HSC+ACT, DES+SPT, Planck).[^raw]

## Limitations & Caveats

- **Secure cluster redshifts:** The method assumes clusters have accurate spectroscopic or photometric redshifts and that the background source galaxy sample does not overlap in redshift with the cluster sample ($z_s > z_{s,{\rm min}}$).[^raw]
- **Theoretical mass function and bias uncertainties:** Uncertainties in the theoretical halo mass function $dn/dM$ and halo bias $b_h(M)$ are noted as potentially important and not explored in detail in this work.[^raw]
- **Small-scale lensing systematics:** Effects of central galaxies, non-weak shear, and magnification bias on stacked cluster weak lensing are mitigated only approximately via a conservative multipole cut $\ell_{\rm max} = 10^4$, requiring more careful modeling in practical analyses.[^raw]

## Key Figures

- `fig1.eps` — Conceptual flow-chart of the joint cluster-observable and stacked weak lensing self-calibration method.[^raw]
- `fig2.eps` — Schematic of the single background source galaxy population setup behind all cluster redshift bins, lensing weight function $W^\kappa(z)$, and cluster counts.[^raw]
- `fig3.eps` — Sensitivity of $\langle\gamma_+\rangle(\theta)$ at $\theta = 10'$ to mean source redshift $z_m$ and dark energy parameters ($w_0, w_a$), and scale dependence breaking the degeneracy between $\Delta z_m$ and cluster mass shifts.[^raw]
- `fig17.eps` — Effect of cluster off-centering ($\theta_{\rm off} = 0, 0.1', 1'$) on the convergence profile, tangential shear profile, and Fourier-space convergence for a $M = 10^{15}\,h^{-1}M_\odot$ cluster at $z = 0.5$.[^raw]
- `fig4.eps`, `fig5.eps`, `fig6.eps`, `fig7.eps`, `fig10.eps`, `fig11.eps`, `fig12.eps`, `fig13.eps`, `fig14.eps`, `fig15.eps`, `fig16.eps` — Additional figures present in the raw directory (captions omitted in the truncated source excerpt).[^raw]

[^raw]: Oguri, Masamune (2011). "Combining cluster observables and stacked weak lensing to probe dark energy: Self-calibration of systematic uncertainties." 2011PhRvD..83b3008O.
