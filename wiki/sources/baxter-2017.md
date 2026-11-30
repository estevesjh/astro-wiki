---
type: Source
title: "The Halo Boundary of Galaxy Clusters in the SDSS"
description: "Investigates the physical halo boundary of SDSS redMaPPer galaxy clusters using projected galaxy density profiles, red-galaxy fraction transitions, miscentering-aware modeling, and an independent group catalog."
tags: ["cluster-cosmology", "splashback-radius", "galaxy-quenching"]
aliases: ["2017ApJ...841...18B", "1702.01722"]
bibcode: "2017ApJ...841...18B"
arxiv: "1702.01722"
doi: "10.3847/1538-4357/aa6ff0"
year: 2017
first_author: "Baxter, Eric"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...841...18B"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...841...18B"
    title: "The Halo Boundary of Galaxy Clusters in the SDSS"
    author: "human:baxter"
    last_modified: "2017-01-01T00:00:00Z"
---

# Baxter (2017): The Halo Boundary of Galaxy Clusters in the SDSS

## Summary
This paper tests whether galaxy clusters in the Sloan Digital Sky Survey ([SDSS](../entities/sdss.md)) exhibit a physical phase-space halo boundary separating "collapsed" (one-halo) material that has passed through at least one orbital pericenter from "infalling" (two-halo) material.[^raw] Using 8,649 [redMaPPer](../entities/redmapper.md) clusters ($20 < \lambda < 100$, $0.1 < z < 0.33$) and SDSS DR8 photometric galaxies, the authors measure the projected galaxy number density profile $\Sigma_g(R)$ via the Landy-Szalay estimator and fit a decomposed profile with a truncated Einasto collapsed term, a power-law infalling term, and halo [miscentering](../concepts/miscentering.md).[^raw]

Two complementary lines of evidence support a physical [splashback radius](../concepts/splashback-radius.md) $R_{\rm sp}$: first, the inferred collapsed (1-halo) component steepens abruptly to a logarithmic slope of about $-5$ over a narrow radial range near the transition to the infalling regime; second, the fraction of red galaxies shows an abrupt upturn that coincides with the inferred three-dimensional splashback radius $R_{\rm sp}^{3D}$.[^raw] To check against selection artifacts from [redMaPPer](../entities/redmapper.md) or $\langle R_{\rm mem} \rangle$ splits affected by [projection effects](../concepts/projection-effects.md), the authors avoid $\langle R_{\rm mem} \rangle$ splitting and repeat the profile slope measurement on an independent SDSS group catalog (Yang et al. 2007), recovering consistent steepening.[^raw] Finally, a Bayesian odds-ratio comparison between a truncated Einasto model and a pure Einasto model ($f_{\rm trans}=1$) shows that under weak priors the pure Einasto profile can nearly match the steepening, making model-comparison odds ratios an unreliable way to quantify splashback detection significance with current SDSS data.[^raw]

## Key Claims & Measurements
- **Sample size and selection:** 8,649 SDSS DR8 [redMaPPer](../entities/redmapper.md) clusters with richness $20 < \lambda < 100$ and redshift $0.1 < z < 0.33$, cross-correlated with photometric galaxies having $i < 21.0$ (extinction-corrected, magnitude error $< 0.1$) and absolute magnitude $M_i - 5\log(h) < -19.43$.[^raw]
- **Radial and redshift binning:** Projected galaxy density $\Sigma_g(R)$ is measured in 15 comoving radial bins from $0.1$ to $10.0\,h^{-1}\,{\rm Mpc}$ across $\Delta z = 0.05$ cluster redshift bins, with covariance estimated from 100 jackknife subregions assuming flat $\Lambda$CDM ($h = 0.7$, $\Omega_M = 0.3$).[^raw]
- **Steepening of the 1-halo profile:** Near the steepest slope of the total profile, the decomposed collapsed (1-halo) component reaches a logarithmic slope of approximately $-5$ over a narrow range of radius, significantly steeper than a standard NFW-like profile.[^raw]
- **Red-fraction transition:** Splitting SDSS galaxies into upper and lower quartiles of rest-frame $g-r$ color reveals an abrupt increase in the red galaxy fraction moving inward across the inferred 3D splashback radius $R_{\rm sp}^{3D}$, consistent with [Galaxy Quenching](../concepts/galaxy-quenching.md) after pericenter passage.[^raw]
- **Independent catalog check:** Galaxy density profiles around Yang et al. (2007) SDSS groups prefer similar transition-region slopes as the [redMaPPer](../entities/redmapper.md) clusters, disfavoring a pure [redMaPPer](../entities/redmapper.md) selection artifact.[^raw]
- **Model-comparison limitation:** Computing a Bayesian odds ratio between the Diemer & Kravtsov (2014) truncated Einasto model and a pure Einasto model ($f_{\rm trans} = 1$) with miscentering included does not robustly isolate the splashback feature when parameter priors are weak.[^raw]

## Key Equations & Formalism
- **Decomposed 3D halo density profile** (Diemer & Kravtsov 2014):
  $$\rho(r) = \rho^{\rm coll}(r) + \rho^{\rm infall}(r), \qquad \rho^{\rm coll}(r) = \rho^{\rm Ein}(r) f_{\rm trans}(r)$$
  where $\rho^{\rm coll}(r)$ describes collapsed (1-halo) material and $\rho^{\rm infall}(r)$ describes infalling (2-halo) material.[^raw]
- **Einasto, transition, and power-law infall terms**:
  $$\rho^{\rm Ein}(r) = \rho_s \exp\left(-\frac{2}{\alpha}\left[\left(\frac{r}{r_s}\right)^{\alpha} - 1\right]\right), \qquad f_{\rm trans}(r) = \left[1 + \left(\frac{r}{r_t}\right)^{\beta}\right]^{-\gamma/\beta}, \qquad \rho^{\rm infall}(r) = \rho_0 \left(\frac{r}{r_0}\right)^{-s_e}$$
  where $r_0 = 1.5\,h^{-1}\,{\rm Mpc}$ is fixed, leaving eight free parameters ($\rho_s, r_s, \alpha, r_t, \beta, \gamma, \rho_0, s_e$) applied to the galaxy number density $\rho_g(r)$.[^raw]
- **Generalized NFW (gNFW) alternative for the collapsed profile**:
  $$\rho_{\rm gNFW}(r) = \frac{\rho_i}{\left(\frac{r}{r_s}\right)^{\alpha_{\rm gNFW}} \left(1 + \frac{r}{r_s}\right)^{3-\alpha_{\rm gNFW}}}$$
  where $\rho_i$ is the normalization and $\alpha_{\rm gNFW}$ controls the inner profile shape.[^raw]
- **Line-of-sight projection to surface density**:
  $$\Sigma(R) = \int_{-h_{\rm max}}^{h_{\rm max}} dh \, \rho\left(\sqrt{R^2 + h^2}\right)$$
  where $R$ is the projected comoving cluster-centric distance and $h_{\rm max} = 40\,h^{-1}\,{\rm Mpc}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $R$ | Projected comoving cluster-centric distance | $h^{-1}\,{\rm Mpc}$ |
| $r$ | Three-dimensional comoving cluster-centric distance | $h^{-1}\,{\rm Mpc}$ |
| $\Sigma_g(R)$ | Projected galaxy number density profile | $h^2\,{\rm Mpc}^{-2}$ |
| $\rho_g(r)$ | Three-dimensional galaxy number density profile | $h^3\,{\rm Mpc}^{-3}$ |
| $\rho^{\rm coll}(r)$ | Collapsed (one-halo) density profile component | density / number density |
| $\rho^{\rm infall}(r)$ | Infalling (two-halo) power-law density profile component | density / number density |
| $f_{\rm trans}(r)$ | Multiplicative steepening/truncation function | dimensionless |
| $r_t$ | Characteristic truncation radius in $f_{\rm trans}(r)$ | $h^{-1}\,{\rm Mpc}$ |
| $R_{\rm sp}^{3D}$ | Three-dimensional splashback radius | $h^{-1}\,{\rm Mpc}$ |
| $h_{\rm max}$ | Line-of-sight integration bound ($40\,h^{-1}\,{\rm Mpc}$) | $h^{-1}\,{\rm Mpc}$ |
| $\langle R_{\rm mem} \rangle$ | Membership-weighted mean projected member radius | $h^{-1}\,{\rm Mpc}$ |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — SDSS DR8 photometric galaxy catalog ($i < 21.0$, rest-frame $g-r$ colors from `absMagG` and `absMagR`) and SDSS-derived group catalog (Yang et al. 2007).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster catalog (8,649 clusters, $20 < \lambda < 100$, $0.1 < z < 0.33$) and associated cluster randoms.[^raw]

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Primary photometric galaxy and cluster dataset used for all measurements.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm supplying the main cluster and random catalogs.[^raw]
- [DES](../entities/des.md) — Highlighted as an upcoming survey for higher-precision splashback and weak-lensing measurements.[^raw]
- [KiDS](../entities/kids.md) — Highlighted as an upcoming survey for splashback and weak-lensing studies.[^raw]
- [HSC](../entities/hsc.md) — Highlighted as an upcoming survey for splashback and weak-lensing studies.[^raw]
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Highlighted as a future survey for constraining splashback models.[^raw]

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Physical phase-space halo boundary associated with the second-turnaround caustic and abrupt profile steepening.[^raw]
- [Halo Model](../concepts/halo-model.md) — Decomposition into collapsed (one-halo) and infalling (two-halo) components.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Baseline profile and generalized NFW (gNFW) alternative tested against the truncated Einasto model.[^raw]
- [Miscentering](../concepts/miscentering.md) — Systematic offset of cluster centers incorporated into the density profile modeling.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection smearing of the 3D splashback caustic and contamination of $\langle R_{\rm mem} \rangle$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to select the $20 < \lambda < 100$ cluster sample.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Tested by cross-checking the transition-region slope against the independent Yang et al. (2007) group catalog.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Physical interpretation of the abrupt red-fraction upturn inside $R_{\rm sp}^{3D}$ after cluster passage.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Discussed as a lower-S/N direct mass-profile probe in prior SDSS studies and upcoming surveys.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Bayesian odds ratio used to compare truncated and pure Einasto models.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — 100-region jackknife resampling for $\Sigma_g(R)$ covariance.[^raw]

## Limitations & Caveats
- **Projected observables and galaxy bias:** Observations measure projected galaxy number density $\Sigma_g(R)$ rather than 3D dark matter density $\rho(r)$, so projection smears the caustic and the galaxy-to-matter bias relation introduces modeling uncertainty.[^raw]
- **Weak-prior degeneracy in model comparison:** With weak parameter priors, a pure Einasto profile ($f_{\rm trans} = 1$) can nearly reproduce the steepening of the truncated model, preventing a definitive Bayesian odds-ratio detection.[^raw]
- **Stacking and selection effects:** Stacking across mass, redshift, and accretion rate broadens the splashback feature, and optical cluster finders remain in principle susceptible to spatially dependent selection effects despite the Yang et al. (2007) cross-check.[^raw]
- **No $\langle R_{\rm mem} \rangle$ split or $R_{\rm sp}$ accretion-rate calibration:** Because $\langle R_{\rm mem} \rangle$ is contaminated by projection effects (Zu et al. 2016), this work does not split by $\langle R_{\rm mem} \rangle$ or analyze the absolute location of $R_{\rm sp}$ in detail.[^raw]

## Key Figures
- `plot_logderiv_onehalo.pdf` — Logarithmic derivative of the collapsed (1-halo) profile component showing steepening to a slope of approximately $-5$ near the transition region.[^raw]
- `plot_modelcomponents_full_sdss.pdf` — Decomposition of the full SDSS cluster galaxy density profile into collapsed and infalling model components.[^raw]
- `plot_param_dist_multid.pdf` — Multi-dimensional posterior parameter distributions from fitting the halo boundary profile model.[^raw]
- `plot_redfraction.pdf` — Projected red-galaxy fraction around SDSS clusters showing an abrupt upturn coincident with the inferred $R_{\rm sp}^{3D}$ band.[^raw]
- `plot_sigmag_group.pdf` — Projected galaxy density profile $\Sigma_g(R)$ measured around the independent Yang et al. (2007) group catalog.[^raw]
- `plot_sigmag_redfraction_v2.pdf` — Joint comparison of projected galaxy density profiles and red-galaxy fraction across cluster-centric radius.[^raw]
- `plot_slopedist_v2.pdf` — Posterior distribution of the logarithmic slope in the infalling-to-collapsed transition region for the SDSS redMaPPer sample.[^raw]
- `plot_slopedist_y07_v2.pdf` — Posterior distribution of the transition-region logarithmic slope for the Yang et al. (2007) group catalog compared with redMaPPer.[^raw]

[^raw]: Baxter, Eric (2017). "The Halo Boundary of Galaxy Clusters in the SDSS." 2017ApJ...841...18B.
